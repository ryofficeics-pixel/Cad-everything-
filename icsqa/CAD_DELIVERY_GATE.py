"""CAD_DELIVERY_GATE - orchestrates the QA run, decides PASS / CONDITIONAL PASS / FAIL and release per target.

    python -m icsqa.CAD_DELIVERY_GATE SET.dxf [--pdf SET.pdf] [--out DIR] [--target WIP|IFR|IFA|IFC|ASB]
        [--approvals approvals.yaml] [--reviewed-evidence QA_DIR] [--ai-findings ai.json] [--report-only]

Exit codes (QA execution success is NOT release authorisation):
  0 = release ALLOWED at --target;  2 = verdict FAIL;  3 = target BLOCKED;  other = execution error.
  --report-only always exits 0 after writing the report and never authorises anything.

Guarantees:
- Source files are hashed, copied to a work dir and only the copies are read; hashes are re-checked at the end.
  Nothing is ever written back.
- Every rule has a gate class (CAD_RULES.yaml `gate:`): a FAIL of a MANDATORY rule always makes the verdict FAIL;
  only rules explicitly marked `tolerated` can give CONDITIONAL PASS; informational rules never count.
- Checks that did not run are NOT_CHECKED and cap the verdict at CONDITIONAL PASS. CRITICAL/HIGH => FAIL.
- Provenance: files under test must be the outputs of the BUILD_MANIFEST beside them (whole set hash-checked).
  IFR+ need a clean, non-stale build; IFC/ASB need a build that is official (made and gated in the same CI run).
- Human-approval rules (HUM-*) are satisfied only by signed records bound to the DXF, PDF and reviewed evidence
  manifest hashes (approvals.py); the engine and any AI never write them.
- AI findings are advisory: severity capped at MEDIUM, they can never turn a check into PASS.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from datetime import date
from pathlib import Path

import yaml

from icsqa import CAD_GEOMETRY_QA, CAD_LINT, CAD_VISUAL_HARD, CAD_VISUAL_QA
from icsqa import approvals as A
from icsqa.collect import load
from icsqa.core import SEV_WEIGHT, SEVERITIES, Check, Finding, Rules, sha256

DISCLAIMER = ("PASS does not equal engineering approval. IFC release requires authorized human technical approval "
              "(ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).")


def make_tiles(pdf: Path, out: Path, dpi: int = 200, nx: int = 3, ny: int = 2) -> list[str]:
    """Zoomed review tiles (3x2 per sheet, 200 dpi) for the mandatory human/AI visual inspection (HUM-004).
    Reads the PDF only."""
    import pymupdf
    out.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(pdf)
    paths = []
    for i, pg in enumerate(doc):
        W, H = pg.rect.width, pg.rect.height
        for a in range(nx):
            for b in range(ny):
                r = pymupdf.Rect(W * a / nx - 10, H * b / ny - 10, W * (a + 1) / nx + 10, H * (b + 1) / ny + 10) & pg.rect
                p = out / f"p{i + 1:02d}_{b}{a}.png"
                pg.get_pixmap(dpi=dpi, clip=r).save(p)
                paths.append(str(p))
    return paths


def disciplines(sheets: list) -> set:
    """Discipline codes of PROJECT-DISC-NNN[-REVxx] sheet numbers, general (G) excluded."""
    out = set()
    for n in sheets:
        parts = n.split("-")
        if len(parts) >= 3:
            out.add(parts[1])
    return out - {"G", ""}


HUMAN_RULES = ("HUM-001", "HUM-002", "HUM-003", "HUM-004", "CRD-002")


def read_approvals(approvals: Path | None) -> list:
    if not approvals or not Path(approvals).is_file():
        return []
    data = yaml.safe_load(Path(approvals).read_text()) or {}
    recs = data.get("approvals", []) if isinstance(data, dict) else []
    return recs if isinstance(recs, list) else []


def human_checks(R: Rules, valid: dict, rejected: list, sheets: list, multi_disc: bool) -> list[Check]:
    """HUM-001..004 and CRD-002 pass only on signed, validated records covering every sheet (approvals.py)."""
    out = []
    for rid in HUMAN_RULES:
        c = R.check(rid, "CAD_DELIVERY_GATE")
        recs = valid.get(rid, [])
        why = [w for r, w in rejected if isinstance(r, dict) and r.get("rule") == rid]
        if recs and A.covers_all(recs, sheets):
            c.status = "PASS"
            c.note = "signed: " + "; ".join(f"{r['name']} ({r['role']}) {r['date']}" for r in recs)
        elif rid == "CRD-002" and not multi_disc:
            c.status, c.note = "PASS", "single-discipline set: no cross-discipline coordination required"
        else:
            msg = "no valid signed approval"
            if recs:
                msg = "signed approvals do not cover every sheet"
            if why:
                msg += "; rejected: " + "; ".join(sorted(set(why)))[:300]
            c.manual(msg + (" (coordination REQUIRED: multi-discipline set)" if rid == "CRD-002" else ""))
        out.append(c)
    return out


def ai_checks(R: Rules, ai_json: Path | None) -> list[Check]:
    out = []
    data = json.loads(ai_json.read_text()) if ai_json and ai_json.is_file() else None
    for rid in ("AI-001", "AI-002"):
        c = R.check(rid, "AI_REVIEWER")
        if data is None:
            out.append(c.skip("no AI review supplied (see CAD_REVIEWER.md); not executed"))
            continue
        fs = []
        for f in data.get("findings", []):
            if f.get("rule") != rid:
                continue
            sev = f.get("severity", "LOW").upper()
            sev = sev if sev in ("MEDIUM", "LOW", "INFO") else "MEDIUM"      # cap: AI cannot raise HIGH/CRITICAL
            if not f.get("evidence"):
                continue                                                     # no evidence -> discarded
            fs.append(Finding(rid, sev, f"[AI advisory] {f.get('message', '')}", f["evidence"],
                              layout=f.get("layout", "Model"), category=R.cat(rid), method="ai"))
        c.findings = fs
        c.status = "MANUAL_REVIEW"   # AI never passes a check; a signed human disposition is needed
        c.note = f"{len(fs)} advisory findings; signed human disposition required"
        out.append(c)
    return out


def native_check(R: Rules) -> Check:
    return R.check("NAT-001", "CAD_DELIVERY_GATE").skip(
        "no AutoCAD/BricsCAD in this environment: native DWG plot, CTB/STB and SHX fonts not verified")


def apply_dispositions(checks: list[Check], valid: dict, sheets: list):
    """A NOT_CHECKED / MANUAL_REVIEW check (other than HUM/CRD) becomes PASS only by a signed human disposition."""
    for c in checks:
        if c.rule in HUMAN_RULES or c.status not in ("NOT_CHECKED", "MANUAL_REVIEW"):
            continue
        if c.rule.startswith("AI-") and c.status == "NOT_CHECKED":
            continue                                  # an AI review that never ran cannot be signed off
        recs = valid.get(c.rule, [])
        if recs and A.covers_all(recs, sheets):
            c.status = "PASS"
            c.note += " | human disposition signed: " + "; ".join(f"{r['name']} ({r['role']}) {r['date']}" for r in recs)


TARGET_HUMAN = {"WIP": (), "IFR": ("HUM-004",), "IFA": ("HUM-004", "HUM-002"),
                "IFC": ("HUM-001", "HUM-002", "HUM-003", "HUM-004", "CRD-002"),
                "ASB": ("HUM-001", "HUM-002", "HUM-003", "HUM-004", "CRD-002")}


def release_blockers(target: str, checks: list[Check], sev, hardcore: bool, integrity: dict,
                     gate: dict | None = None) -> list[str]:
    """Explicit list of what blocks release at `target`; empty list = allowed. `gate` is verdict()'s gate dict:
    its blockers (mandatory FAILs) block every target above WIP."""
    b = []
    g = integrity.get
    if not integrity["source_unchanged"]:
        b.append("files under test changed during the QA run")
    if integrity["build_link"].startswith("FAIL"):
        b.append("files under test are not the outputs recorded in BUILD_MANIFEST.json")
    elif target != "WIP" and not integrity["build_link"].startswith("PASS"):
        b.append("no BUILD_MANIFEST.json: build provenance unknown")
    if integrity["source_drift"]:
        b.append("inputs changed since the build: " + ", ".join(integrity["source_drift"][:5]))
    if target != "WIP":
        if integrity["built_dirty"]:
            b.append("build made from uncommitted source code (dirty manifest is never official evidence)")
        if g("stale"):
            b.append(f"stale build manifest: {g('stale')}")
        if g("build_set"):
            b.append("build set mixed/incomplete (outputs differ from BUILD_MANIFEST): " + ", ".join(g("build_set")[:5]))
        if g("dwg_roundtrip") == "FAIL":
            b.append("delivered DWG does not round-trip to the DXF (layouts/layers/entities lost)")
        if gate and gate.get("blockers"):
            b.append("QA verdict FAIL: " + "; ".join(gate["blockers"][:5]))
    if target in ("IFC", "ASB"):
        if not g("official"):
            b.append(f"build provenance not official (origin={g('origin', 'unknown')}; IFC/ASB need a clean build "
                     "made and gated in the same CI run)")
        if integrity["registry"] != "COMMITTED":
            b.append(f"signer registry not the committed one ({integrity['registry']})")
    if sev["CRITICAL"]:
        b.append(f"{sev['CRITICAL']} CRITICAL findings")
    if target != "WIP":
        if sev["HIGH"]:
            b.append(f"{sev['HIGH']} HIGH findings")
        if not hardcore:
            b.append("hardcore visual audit (HVA) not clean")
    if target in ("IFC", "ASB") and sev["MEDIUM"]:
        b.append(f"{sev['MEDIUM']} MEDIUM findings")
    by = {c.rule: c for c in checks}
    for rid in TARGET_HUMAN[target]:
        c = by.get(rid)
        if c is None or c.status != "PASS":
            b.append(f"{rid} not satisfied ({c.note[:80] if c else 'missing'})")
    if target in ("IFC", "ASB"):
        for c in checks:
            if c.rule not in TARGET_HUMAN[target] and c.status in ("NOT_CHECKED", "MANUAL_REVIEW"):
                b.append(f"{c.rule} {c.status} without signed disposition")
    return b


def provenance(bm: dict | None, h0: dict, bdir: Path) -> dict:
    """Bind the files under test to one build: hashes of every recorded output, input drift, the build commit and
    where it was built. A manifest that claims CI origin is official only when this gate runs in that same CI run
    (GITHUB_RUN_ID equal); a local or edited manifest can never be official evidence."""
    import os
    from pkscad.manifest import sha256 as _sha
    p = dict(build_link="NOT_CHECKED (no BUILD_MANIFEST.json beside the DXF)", source_drift=[], build_set=[],
             stale=None, origin=None, official=False, built_dirty=True, build_commit=None)
    if not bm:
        return p
    want = {Path(k).name: v for k, v in bm.get("outputs_sha256", {}).items()}
    ok = bool(h0) and all(want.get(Path(f).name) == h for f, h in h0.items())
    p["build_link"] = "PASS (files under test are the build's outputs)" if ok else "FAIL (files differ from BUILD_MANIFEST)"
    for name, h in want.items():
        f = bdir / name
        if not f.is_file():
            p["build_set"].append(f"{name} missing")
        elif _sha(f) != h:
            p["build_set"].append(f"{name} hash differs")
    root = Path(__file__).resolve().parent.parent
    for rel, h in bm.get("inputs_sha256", {}).items():
        fp = root / rel
        if not fp.is_file() or _sha(fp) != h:
            p["source_drift"].append(rel)
    gitm = bm.get("git") or {}
    p["built_dirty"] = bool(gitm.get("source_dirty", True))
    p["build_commit"] = c = gitm.get("commit")
    if not c:
        p["stale"] = "build commit not recorded"
    else:
        r = subprocess.run(["git", "merge-base", "--is-ancestor", c, "HEAD"], cwd=root, capture_output=True)
        if r.returncode != 0:
            p["stale"] = f"build commit {c[:12]} is not in this checkout's history"
    ci = bm.get("ci") or {}
    p["origin"] = bm.get("origin", "local")
    here = os.environ.get("GITHUB_RUN_ID") if os.environ.get("GITHUB_ACTIONS") == "true" else None
    p["official"] = bool(p["origin"] == "ci" and bm.get("official") is True and here and str(ci.get("run_id")) == here
                         and not p["built_dirty"] and ok and not p["build_set"] and not p["source_drift"])
    return p


def score(checks: list[Check]) -> int:
    """Quality index 0-100. Every finding counts (C25/H10/M3/L1/I0); one rule's total is capped at 4x its worst
    weight so a single noisy rule cannot zero the index. Caps: any CRITICAL -> <= 49, any HIGH -> <= 69, any
    MEDIUM -> <= 89, so a good-looking number can never hide a blocking defect. Counts are always reported."""
    pen, worst = 0, set()
    for c in checks:
        if c.findings:
            ws = [SEV_WEIGHT[f.severity] for f in c.findings]
            pen += min(sum(ws), 4 * max(ws))
            worst.update(f.severity for f in c.findings)
    sc = max(0, 100 - pen)
    for sev, cap in (("CRITICAL", 49), ("HIGH", 69), ("MEDIUM", 89)):
        if sev in worst:
            sc = min(sc, cap)
    return sc


def coverage(checks: list[Check], d, findings, valid: dict | None = None, pdf: Path | None = None) -> dict:
    n = len(checks)
    ran = [c for c in checks if c.status in ("PASS", "FAIL")]
    by = {}
    for m in ("deterministic", "visual", "native", "ai", "human"):
        cs = [c for c in checks if c.method == m]
        by[m] = {"total": len(cs), "executed": sum(c.status in ("PASS", "FAIL") for c in cs),
                 "not_checked": sum(c.status == "NOT_CHECKED" for c in cs),
                 "manual_review": sum(c.status == "MANUAL_REVIEW" for c in cs)}
    sheets = [lay.name for lay in d.layouts] if d else []
    vis = [c for c in checks if c.method == "visual" and c.status in ("PASS", "FAIL")]
    pages = 0
    if vis and pdf:                         # a sheet counts as visually inspected only if its PDF page exists
        import pymupdf
        with pymupdf.open(pdf) as doc:
            pages = min(doc.page_count, len(sheets))
    signed = sum(bool(human_review(n, valid)[1]) for n in sheets)
    return {"checks_total": n, "checks_executed": len(ran),
            "checks_executed_pct": round(100 * len(ran) / n, 1) if n else 0.0,
            "sheets_total": len(sheets), "sheets_auto_inspected": pages,
            "sheets_auto_inspected_pct": round(100 * pages / len(sheets), 1) if sheets else 0.0,
            "sheets_native_cad_checked": 0, "sheets_human_signed_off": signed, "by_method": by,
            "levels": "automated deterministic + automated visual (PDF raster) executed here; native CAD: NOT "
                      "CHECKED; AI: advisory only; human: per sheet via signed HUM-004"}


def human_review(sheet: str, valid: dict | None) -> tuple[str, bool]:
    """Per-sheet human visual review state from validated HUM-004 records."""
    recs = [r for r in (valid or {}).get("HUM-004", []) if r.get("scope") == "ALL" or sheet in (r.get("scope") or [])]
    if not recs:
        return "PENDING (HUM-004 signed review required)", False
    return "SIGNED: " + "; ".join(f"{r['name']} ({r['role']}) {r['date']} [{r.get('approval_id')}]" for r in recs), True


def per_sheet(d, findings, valid: dict | None = None) -> dict:
    names = [lay.name for lay in d.layouts] if d else []
    res = {n: {s: 0 for s in SEVERITIES} for n in names}
    other = {s: 0 for s in SEVERITIES}
    for f in findings:
        lays = [f.layout] if f.layout in res else []
        if not lays and f.space == "model" and f.xy and d:          # map model-space findings through viewports
            lays = sorted({v.layout for v in d.vps if v.contains(*f.xy)})
        for lay in lays or [None]:
            (res[lay] if lay in res else other)[f.severity] += 1
    for n, c in res.items():
        c["auto_status"] = "FAIL" if (c["CRITICAL"] or c["HIGH"]) else (
            "CONDITIONAL" if c["MEDIUM"] else ("PASS, LOW open" if c["LOW"] else "PASS"))
        c["human_visual_review"] = human_review(n, valid)[0]
        c["native_cad"] = "NOT_CHECKED"
    res["(model space, outside every viewport)"] = other
    return res


def previews_and_crops(pdf: Path | None, d, findings, out: Path) -> tuple[list[str], list[dict]]:
    """Full-sheet previews (100 dpi) of every page, plus a 300 dpi annotated crop of every CRITICAL/HIGH/MEDIUM
    finding that has a paper location (first 200). Images come from the PDF under test only."""
    if not pdf or not d:
        return [], []
    import pymupdf
    from icsqa.CAD_VISUAL_QA import MM_PT
    doc = pymupdf.open(pdf)
    names = [lay.name for lay in d.layouts]
    (out / "previews").mkdir(parents=True, exist_ok=True)
    prev = []
    for i, pg in enumerate(doc):
        p = out / "previews" / f"{i + 1:02d}_{names[i] if i < len(names) else 'page'}.png"
        pg.get_pixmap(dpi=100).save(p)
        prev.append(str(p))
    crops = []
    (out / "crops").mkdir(parents=True, exist_ok=True)
    col = {"CRITICAL": (0.8, 0, 0.6), "HIGH": (1, 0, 0), "MEDIUM": (1, 0.5, 0)}
    k = 0
    for f in findings:
        if f.severity not in col or k >= 200:
            continue
        box, lay = f.bbox, f.layout
        if box is None and f.space == "model" and f.xy:
            hits = [v for v in d.vps if v.layout == f.layout and v.contains(*f.xy)] or \
                   [v for v in d.vps if v.contains(*f.xy)]
            if hits:
                px, py = hits[0].to_paper(*f.xy)
                box, lay = (px - 2, py - 2, px + 2, py + 2), hits[0].layout
        if not box or lay not in names or names.index(lay) >= doc.page_count:
            continue
        k += 1
        one = pymupdf.open()
        one.insert_pdf(doc, from_page=names.index(lay), to_page=names.index(lay))
        pg = one[0]
        H = pg.rect.height
        r = pymupdf.Rect(box[0] * MM_PT - 2, H - box[3] * MM_PT - 2, box[2] * MM_PT + 2, H - box[1] * MM_PT + 2)
        pg.draw_rect(r, color=col[f.severity], width=0.8)
        clip = pymupdf.Rect(r.x0 - 40, r.y0 - 40, r.x1 + 40, r.y1 + 40) & pg.rect
        p = out / "crops" / f"{k:03d}_{f.rule}_{lay}.png"
        pg.get_pixmap(dpi=300, clip=clip).save(p)
        f.evidence += f" [crop {p.name}]"
        crops.append({"file": str(p), "rule": f.rule, "sheet": lay, "severity": f.severity, "bbox_mm": box})
    return prev, crops


def verdict(checks: list[Check], target: str, R: Rules | None = None):
    """Automated QA verdict. Rule class (R.gate), rule status and finding severity are kept separate:
    - FAIL  if any MANDATORY rule has status FAIL, any CRITICAL/HIGH finding exists, or the hardcore visual audit
            (HVA-*) is not clean. A mandatory FAIL can never yield PASS or CONDITIONAL PASS.
    - CONDITIONAL PASS only for explicitly permitted exceptions: a FAIL of a rule marked `gate: tolerated`,
            a MEDIUM finding in such a rule, or a deterministic/visual rule that could not run (NOT_CHECKED).
    - PASS  only when every mandatory check passed and nothing tolerated is open.
    Informational rules never change the verdict. Human/native/AI rules are judged per release target
    (release_blockers), never here. Returns (verdict, sev, not_checked, ifc_ok, hardcore, gate)."""
    R = R or Rules()
    allf = [f for c in checks for f in c.findings]
    sev = Counter(f.severity for f in allf)
    cls = {c.rule: (R.gate(c.rule) if c.rule in R.by_id else "mandatory") for c in checks}
    not_checked = [c for c in checks if c.status == "NOT_CHECKED" and c.method in ("deterministic", "visual")]
    mand_fail = [c for c in checks if c.status == "FAIL" and cls[c.rule] == "mandatory"]
    tol_fail = [c for c in checks if c.status == "FAIL" and cls[c.rule] == "tolerated"]
    info = [c for c in checks if c.findings and cls[c.rule] == "informational"]
    hva = [c for c in checks if c.rule.startswith("HVA-")]
    hardcore = bool(hva) and all(c.status == "PASS" and not c.findings for c in hva)
    blockers = [f"{c.rule} FAIL (mandatory, {len(c.findings)} findings: "
                f"{dict(Counter(f.severity for f in c.findings))})" for c in mand_fail]
    hi = [c.rule for c in checks if any(f.severity in ("CRITICAL", "HIGH") for f in c.findings)]
    if hi:
        blockers.append(f"CRITICAL/HIGH findings in {sorted(set(hi))}")
    if not hardcore:
        blockers.append("hardcore visual audit (HVA-*) not clean")
    if blockers:
        v = "FAIL"
    elif tol_fail or sev["MEDIUM"] or not_checked:
        v = "CONDITIONAL PASS"
    else:
        v = "PASS"
    hum = [c for c in checks if c.rule.startswith("HUM-")]
    ifc_ok = v == "PASS" and hardcore and all(c.status == "PASS" for c in hum)
    gate = dict(blockers=blockers,
                tolerated=[dict(rule=c.rule, findings=len(c.findings)) for c in tol_fail],
                informational=[dict(rule=c.rule, findings=len(c.findings)) for c in info],
                not_checked=[c.rule for c in not_checked],
                classes={k: v_ for k, v_ in sorted(cls.items())})
    return v, sev, not_checked, ifc_ok, hardcore, gate


def run(dxf: Path, pdf: Path | None, out: Path, target: str = "IFA", approvals: Path | None = None,
        ai_json: Path | None = None, R: Rules | None = None, registry: Path | None = None, now_utc=None,
        reviewed_evidence: Path | None = None):
    """`reviewed_evidence`: QA folder of an earlier run of the SAME build that the signers reviewed; approvals are
    bound to the sha256 of its EVIDENCE_MANIFEST.json. `registry` is for tests only (the CLI always uses icsqa/AUTHORIZED_SIGNERS.yaml); a non-committed registry
    can never authorise IFC/ASB."""
    R = R or Rules()
    if target not in TARGET_HUMAN:
        raise ValueError(f"unknown target {target}")
    from pkscad.manifest import files_hash, git_state, now, sha256 as _sha, tool_versions
    import uuid
    for sub in ("evidence", "tiles", "previews", "crops"):          # no stale evidence from an earlier run
        shutil.rmtree(out / sub, ignore_errors=True)
    for f in ("CAD_QA_RESULT.json", "CAD_QA_REPORT.md", "EVIDENCE_MANIFEST.json"):
        (out / f).unlink(missing_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    started = now()
    run_id = f"QA-{started.replace(':', '').replace('-', '')[:15]}-{uuid.uuid4().hex[:6]}"
    src = [p for p in (dxf, pdf) if p and p.is_file()]
    h0 = {str(p): sha256(p) for p in src}
    work = Path(tempfile.mkdtemp(prefix="icsqa_"))
    wdxf = work / dxf.name
    shutil.copy2(dxf, wdxf)
    wpdf = None
    if pdf and pdf.is_file():
        wpdf = work / pdf.name
        shutil.copy2(pdf, wpdf)
    checks: list[Check] = []
    try:
        d = load(wdxf)
    except Exception as ex:  # noqa: BLE001
        c = R.check("PAR-001", "CAD_PARSER")
        c.done([Finding("PAR-001", "CRITICAL", f"file could not be parsed: {ex}", repr(ex))])
        checks = [c] + [R.check(r["id"], "-").skip("parser failed") for r in R.rules["rules"] if r["id"] != "PAR-001"]
        d = None
    if d is not None:
        checks += CAD_LINT.run(d, R)
        checks += CAD_GEOMETRY_QA.run(d, R)
        checks += CAD_VISUAL_HARD.run(d, R)
        checks += CAD_VISUAL_QA.run(d, R, wpdf)
        checks += ai_checks(R, ai_json)
        checks.append(native_check(R))
    # never PASS a disabled rule silently
    for c in checks:
        if not R.enabled(c.rule):
            c.skip("rule disabled in CAD_RULES.yaml")
    # build provenance: the files under test must be the outputs recorded in BUILD_MANIFEST.json beside the DXF
    bm_path = dxf.parent / "BUILD_MANIFEST.json"
    bm = json.loads(bm_path.read_text()) if bm_path.is_file() else None
    prov = provenance(bm, h0, dxf.parent)
    link, drift = prov["build_link"], prov["source_drift"]
    ev_sha, ev_note = None, "not supplied"
    if reviewed_evidence:
        from icsqa.verify_evidence import verify as _verify
        rd = Path(reviewed_evidence)
        errs = ["must not be the --out folder of this run"] if rd.resolve() == out.resolve() else _verify(rd)
        if not errs:
            m = json.loads((rd / "EVIDENCE_MANIFEST.json").read_text())
            if not bm or m.get("build_id") != bm.get("build_id"):
                errs.append(f"build_id {m.get('build_id')} is not the build under test")
            elif sorted(m.get("inputs_sha256", {}).values()) != sorted(h0.values()):
                errs.append("reviewed evidence is of other DXF/PDF files")
        ev_note = "REJECTED: " + "; ".join(errs[:3]) if errs else "VERIFIED"
        ev_sha = None if errs else _sha(rd / "EVIDENCE_MANIFEST.json")
    sheets = [lay.name for lay in d.layouts] if d else []
    multi_disc = len(disciplines(sheets)) > 1
    reg_path = Path(registry) if registry else A.REGISTRY
    reg = A.load_registry(reg_path)
    ctx = dict(revision=(bm or {}).get("revision"), build_id=(bm or {}).get("build_id"),
               dxf_sha256=h0.get(str(dxf)), pdf_sha256=h0.get(str(pdf)) if pdf else None,
               evidence_sha256=ev_sha, sheets=sheets)
    valid, rejected = A.validate(read_approvals(approvals), ctx, reg, now_utc)
    if d is not None:
        checks += human_checks(R, valid, rejected, sheets, multi_disc)
        apply_dispositions(checks, valid, sheets)
    reg_state, reg_commit = "NON-STANDARD (test/override registry)", None
    if reg_path.resolve() == A.REGISTRY.resolve():
        r = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", str(A.REGISTRY)], cwd=A.HERE, capture_output=True)
        reg_state = "COMMITTED" if r.returncode == 0 else "MODIFIED (differs from git HEAD)"
        r = subprocess.run(["git", "log", "-1", "--format=%H|%an|%cI|%s", "--", str(A.REGISTRY)], cwd=A.HERE,
                           capture_output=True, text=True)
        reg_commit = r.stdout.strip() or None       # who last changed the registry, traceable in git
    imgs = CAD_VISUAL_QA.evidence(wpdf, d, [f for c in checks for f in c.findings], out / "evidence") if d else {}
    wpdf_keep = pdf if pdf and pdf.is_file() else None
    h1 = {p: sha256(Path(p)) for p in h0}
    intact = h0 == h1
    shutil.rmtree(work, ignore_errors=True)
    v, sev, nc, _ifc, hardcore, gate = verdict(checks, target, R)
    if link.startswith("FAIL") or not intact:
        v = "FAIL"
        gate["blockers"].append("files under test changed during the run or are not the build's outputs")
    from icsqa import delivery_checks
    delivery = delivery_checks.run(d.doc, dxf) if d is not None else {}
    integ = dict(dwg_roundtrip=delivery.get("dwg_roundtrip", {}).get("status"), source_unchanged=intact, build_link=link, source_drift=drift, built_dirty=prov["built_dirty"],
                 registry=reg_state, stale=prov["stale"], build_set=prov["build_set"], origin=prov["origin"],
                 official=prov["official"], build_commit=prov["build_commit"])
    blockers = release_blockers(target, checks, sev, hardcore, integ, gate)
    ifc_block = release_blockers("IFC", checks, sev, hardcore, integ, gate)
    release = "ALLOWED" if not blockers else "BLOCKED"
    tiles = make_tiles(wpdf_keep, out / "tiles") if wpdf_keep else []
    allf = [f for c in checks for f in c.findings]
    prev, crops = previews_and_crops(wpdf_keep, d, allf, out)
    rules_hash = {n: _sha(Path(R_dir) / n) for R_dir in [Path(__file__).parent]
                  for n in ("CAD_RULES.yaml", "CAD_LAYER_STANDARD.yaml", "CAD_DIMENSION_RULES.yaml")}
    cov = coverage(checks, d, allf, valid, wpdf_keep)
    res = dict(run_id=run_id, started_utc=started, git=git_state(), tools=tool_versions(),
               rules_sha256=rules_hash, build_id=bm.get("build_id") if bm else None, build_link=link,
               integrity=integ, release_blockers=blockers, ifc_blockers=ifc_block, gate=gate,
               signer_registry=dict(path=str(reg_path), sha256=_sha(reg_path) if reg_path.is_file() else None,
                                    state=reg_state, signers=len(reg["signers"]), last_commit=reg_commit,
                                    revoked_approvals=len(reg.get("revoked_approvals") or [])),
               reviewed_evidence=dict(path=str(reviewed_evidence) if reviewed_evidence else None, sha256=ev_sha,
                                      status=ev_note),
               approvals=dict(valid=sum(len(v) for v in valid.values()),
                              rejected=[dict(rule=r.get("rule") if isinstance(r, dict) else None,
                                             signer=r.get("signer") if isinstance(r, dict) else None, reason=w)
                                        for r, w in rejected]),
               multi_discipline=multi_disc, delivery_checks=delivery,
               coverage=cov, per_sheet=per_sheet(d, allf, valid), finding_count=len(allf),
               file=str(dxf), pdf=str(pdf) if pdf else None, date=str(date.today()), target=target, verdict=v,
               hardcore_visual_audit="PASS" if hardcore else "FAIL", release=release, review_tiles=len(tiles),
               ifc_release="AUTHORISED (all IFC criteria met, signed approvals verified)" if not ifc_block else "BLOCKED",
               score=score(checks), severity_counts={s: sev.get(s, 0) for s in SEVERITIES},
               source_hashes=h0, source_unchanged=intact, seconds=round(time.time() - t0, 1),
               evidence_images=imgs, disclaimer=DISCLAIMER,
               checks=[dict(rule=c.rule, title=c.title, module=c.module, method=c.method, status=c.status,
                            note=c.note, findings=[f.as_dict() for f in c.findings]) for c in checks])
    res["previews"], res["crops"] = len(prev), len(crops)
    res["finished_utc"] = now()
    (out / "CAD_QA_RESULT.json").write_text(json.dumps(res, indent=1, default=str))
    (out / "CAD_QA_REPORT.md").write_text(report_md(res, checks))
    ev = sorted(p for p in out.rglob("*") if p.is_file() and p.name != "EVIDENCE_MANIFEST.json")
    (out / "EVIDENCE_MANIFEST.json").write_text(json.dumps(
        {"run_id": run_id, "build_id": res["build_id"], "git_commit": res["git"]["commit"],
         "source_dirty": res["git"]["source_dirty"], "created_utc": res["finished_utc"],
         "build_origin": prov["origin"], "build_official": prov["official"], "build_commit": prov["build_commit"],
         "build_outputs_sha256": (bm or {}).get("outputs_sha256", {}), "target": target, "verdict": v,
         "release": release,
         "inputs_sha256": h0, "rules_sha256": rules_hash, "file_count": len(ev),
         "files_sha256": {str(p.relative_to(out)): _sha(p) for p in ev}}, indent=1))
    return res


ACTION = {
    "SHT-002": "Move/resize the viewport or text inside the frame (fit_sheet).",
    "TXT-003": "Relocate one of the labels / leaders; never shrink below 1.8 mm.",
    "LAY-001": "Map legacy layers to the ICS layer table (CAD_LAYER_STANDARD.yaml).",
    "LAY-003": "Set layer lineweight to the class value in CAD_LAYER_STANDARD.yaml.",
    "LAY-002": "Move entities from layer 0 to their discipline layer.",
    "LAY-004": "Set colour/lineweight/linetype to ByLayer.",
    "GEO-001": "Delete the duplicate (OVERKILL on a copy, then inspect).",
    "GEO-002": "Merge/trim overlapping collinear segments.",
    "GEO-003": "Delete zero-length geometry.",
    "GEO-004": "Increase hatch scale so printed spacing >= 0.8 mm or use a solid/other pattern.",
    "GEO-005": "Discipline coordinator to confirm/resolve the clash; engineering decision.",
    "DIM-001": "Remove text override and correct geometry; written value must equal geometry.",
    "DIM-002": "Re-snap the dimension to the construction reference point.",
    "DIM-007": "Add the governing dimensions to the view.",
    "VIS-002": "Content clipped/outside margin: fix layout, re-plot.",
}


def report_md(res, checks: list[Check]) -> str:
    L = [f"# CAD QA REPORT — {Path(res['file']).name}", "",
         f"Date {res['date']} · target status **{res['target']}** · engine icsqa (ICS-ENG-CAD-STD-001 Rev00 + A1)", "",
         f"## VERDICT: **{res['verdict']}**  ·  Score {res['score']}/100  ·  IFC release: **{res['ifc_release']}**", "",
         f"## HARDCORE VISUAL AUDIT (A2): **{res['hardcore_visual_audit']}**  ·  RELEASE (any issue): **{res['release']}**",
         "", "> A2: no sheet may be released (IFR/IFA/IFC) until every HVA rule has zero findings AND HUM-004 "
         f"(human visual audit of each sheet at print size, {res['review_tiles']} zoom tiles in `tiles/`) is recorded.", "",
         f"> {res['disclaimer']}", "",
         "| CRITICAL | HIGH | MEDIUM | LOW | INFO |", "|---:|---:|---:|---:|---:|",
         "| " + " | ".join(str(res["severity_counts"][s]) for s in SEVERITIES) + " |", "",
         f"Run **{res['run_id']}** · build **{res['build_id']}** ({res['build_link']}) · commit "
         f"`{(res['git']['commit'] or '?')[:12]}`{' (+uncommitted source changes)' if res['git']['source_dirty'] else ''} · "
         f"started {res['started_utc']}", "",
         f"Findings: **{res['finding_count']}** · checks executed {res['coverage']['checks_executed']}/"
         f"{res['coverage']['checks_total']} ({res['coverage']['checks_executed_pct']}%) · sheets auto-inspected "
         f"{res['coverage']['sheets_auto_inspected']}/{res['coverage']['sheets_total']} · sheets human-signed-off "
         f"{res['coverage']['sheets_human_signed_off']}/{res['coverage']['sheets_total']} · previews {res.get('previews', 0)}"
         f" · finding crops {res.get('crops', 0)}", "",
         "> Score = quality index (all findings counted, capped per rule; CRITICAL caps it at 49, HIGH at 69, MEDIUM at 89). "
         "It is not an approval and never overrides the counts above.", "",
         f"Source files unchanged after run: **{'YES' if res['source_unchanged'] else 'NO — INVESTIGATE'}** "
         f"(sha256 before/after; engine works on copies; no automated fixes applied). Run time {res['seconds']} s.", ""]
    # coverage
    st = Counter((c.method, c.status) for c in checks)
    meth = ["deterministic", "visual", "native", "ai", "human"]
    L += ["## Coverage (automated vs manual)", "", "| Method | PASS | FAIL | NOT_CHECKED | MANUAL_REVIEW |", "|---|---:|---:|---:|---:|"]
    for m in meth:
        L.append(f"| {m} | " + " | ".join(str(st.get((m, s), 0)) for s in ("PASS", "FAIL", "NOT_CHECKED", "MANUAL_REVIEW")) + " |")
    L.append("")
    L += ["## Per-sheet result — automated, native CAD and human levels kept separate", "",
          "| Sheet | CRIT | HIGH | MED | LOW | INFO | Automated | Native CAD | Human (HUM-004) |",
          "|---|---:|---:|---:|---:|---:|---|---|---|"]
    for n, c in res["per_sheet"].items():
        L.append(f"| {n} | " + " | ".join(str(c[s]) for s in SEVERITIES) +
                 f" | {c.get('auto_status', '-')} | {c.get('native_cad', '-')} | {c.get('human_visual_review', '-')} |")
    L.append("")
    gt = res.get("gate", {})
    L += ["## Gate classes (rule status, separated)", "",
          f"- Mandatory FAILs (each forces verdict FAIL): {len(gt.get('blockers', []))}"]
    L += [f"  - {x}" for x in gt.get("blockers", [])]
    L += [f"- Tolerated (explicitly permitted exceptions, cap at CONDITIONAL PASS): "
          + (", ".join(f"{t['rule']} ({t['findings']})" for t in gt.get("tolerated", [])) or "none"),
          f"- Informational (no effect): " + (", ".join(f"{t['rule']} ({t['findings']})" for t in gt.get("informational", [])) or "none"),
          f"- Deterministic/visual NOT_CHECKED: {', '.join(gt.get('not_checked', [])) or 'none'}", ""]
    it = res.get("integrity", {})
    dc = res.get("delivery_checks", {})
    L += ["## Build provenance", "",
          f"- origin **{it.get('origin')}**, official **{it.get('official')}**, build commit `{(it.get('build_commit') or '?')[:12]}`, "
          f"built from dirty source: {it.get('built_dirty')}, stale: {it.get('stale') or 'no'}",
          f"- whole build set (DXF/DWG/PDF/3D) hash-checked: {'; '.join(it.get('build_set') or []) or 'all outputs match BUILD_MANIFEST'}",
          f"- reviewed evidence for approvals: {res.get('reviewed_evidence', {}).get('status')}", "",
          "## Native-CAD / delivery readiness (automated facts; native CAD NOT CHECKED)", "",
          f"- DWG round-trip: {dc.get('dwg_roundtrip', {}).get('status')} — {dc.get('dwg_roundtrip', {}).get('note')} "
          f"[{dc.get('dwg_roundtrip', {}).get('method')}]",
          f"- CTB/STB: {dc.get('plot_styles', {}).get('style_sheets') or 'none assigned'} — {dc.get('plot_styles', {}).get('status')}",
          f"- SHX fonts: {dc.get('fonts', {}).get('shx_or_bare')} — {dc.get('fonts', {}).get('status')}",
          f"- XREFs: {dc.get('xrefs') or 'none'}", f"- {dc.get('native_cad')}", ""]
    L += [f"## Release decision — target {res['target']}: **{res['release']}**", ""]
    L += [f"- BLOCKER: {x}" for x in res["release_blockers"]] or ["- no blocker for this target"]
    L += ["", f"IFC criteria: **{res['ifc_release']}** ({len(res['ifc_blockers'])} blockers)", ""]
    L += [f"- {x}" for x in res["ifc_blockers"][:40]]
    rj = res["approvals"]["rejected"]
    L += ["", f"Signer registry: {res['signer_registry']['state']}, {res['signer_registry']['signers']} signers, "
          f"sha256 `{(res['signer_registry']['sha256'] or '')[:12]}`. Approvals accepted: {res['approvals']['valid']}, "
          f"rejected: {len(rj)}.", ""]
    L += [f"- rejected {x['rule']} by {x['signer']}: {x['reason']}" for x in rj[:30]]
    L.append("")
    # check table
    L += ["## Checks", "", "| Rule | Status | # | Title | Note |", "|---|---|---:|---|---|"]
    for c in checks:
        L.append(f"| {c.rule} | {c.status} | {len(c.findings)} | {c.title} | {c.note} |")
    L.append("")
    allf = [f for c in checks for f in c.findings]
    for cat, head in (("drafting", "Drafting findings"), ("engineering", "Engineering / coordination findings (qualified human decides)")):
        fs = [f for f in allf if f.category == cat]
        L += [f"## {head}", ""]
        if not fs:
            L += ["None.", ""]
            continue
        for s in SEVERITIES:
            grp = [f for f in fs if f.severity == s]
            if not grp:
                continue
            L += [f"### {s} ({len(grp)})", "", "| # | Rule | Location | Finding | Evidence | Action |", "|---:|---|---|---|---|---|"]
            for i, f in enumerate(grp[:80], 1):
                act = f.fix or ACTION.get(f.rule, "")
                L.append(f"| {i} | {f.rule} | {f.location()} | {f.message.replace('|', '/')} | "
                         f"{f.evidence.replace('|', '/')[:160]} | {act} |")
            if len(grp) > 80:
                L.append(f"| … | | | {len(grp) - 80} more in CAD_QA_RESULT.json | | |")
            L.append("")
    if res["evidence_images"]:
        L += ["## Annotated visual evidence", ""]
        for lay, p in res["evidence_images"].items():
            L.append(f"- {lay}: `evidence/{Path(p).name}`")
        L.append("")
    nc = [c for c in checks if c.status in ("NOT_CHECKED", "MANUAL_REVIEW")]
    L += ["## Not checked automatically / requires a human", ""]
    L += [f"- **{c.rule}** {c.title} — {c.status}: {c.note}" for c in nc] or ["- none"]
    L += ["", "## Release conditions", "",
          "- CRITICAL/HIGH = 0 required for IFC. MEDIUM must be corrected or formally accepted.",
          "- HUM-001/002/003 must be recorded by authorised persons in an approvals file; this engine and AI never record them.",
          f"- {res['disclaimer']}", ""]
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("dxf", type=Path)
    ap.add_argument("--pdf", type=Path)
    ap.add_argument("--out", type=Path, default=Path("qa_out"))
    ap.add_argument("--target", default="IFA", choices=["WIP", "IFR", "IFA", "IFC", "ASB"])
    ap.add_argument("--approvals", type=Path)
    ap.add_argument("--ai-findings", type=Path)
    ap.add_argument("--reviewed-evidence", type=Path, help="QA folder of the same build that the signers reviewed")
    ap.add_argument("--report-only", action="store_true",
                    help="write the report and exit 0 even if the target is blocked (never authorises release)")
    a = ap.parse_args(argv)
    res = run(a.dxf, a.pdf, a.out, a.target, a.approvals, a.ai_findings, reviewed_evidence=a.reviewed_evidence)
    print(f"VERDICT {res['verdict']}  HARDCORE {res['hardcore_visual_audit']}  RELEASE {res['release']}  "
          f"score {res['score']}  IFC {res['ifc_release']}  {res['severity_counts']}  "
          f"source_unchanged={res['source_unchanged']}  -> {a.out / 'CAD_QA_REPORT.md'}")
    for b in res["release_blockers"]:
        print(f"BLOCKER [{a.target}] {b}")
    print(DISCLAIMER)
    code = 2 if res["verdict"] == "FAIL" else (3 if res["release"] != "ALLOWED" else 0)
    if a.report_only:
        print(f"REPORT ONLY: exit 0 instead of {code}; this run does NOT authorise release at {a.target}")
        return 0
    return code


if __name__ == "__main__":
    sys.exit(main())
