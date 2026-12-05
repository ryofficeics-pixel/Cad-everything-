"""Anti-slop engine tests: every seeded defect is found (no false negatives), clean / near-miss drawings
raise nothing above INFO (no false positives), unsupported checks are NOT_CHECKED, sources stay unchanged."""
from __future__ import annotations

import json
import time
from pathlib import Path

import pytest
import yaml

from icsqa import CAD_DELIVERY_GATE, CAD_GEOMETRY_QA, CAD_LINT, CAD_VISUAL_HARD, CAD_VISUAL_QA
from icsqa.collect import load
from icsqa.core import Finding, Rules, sha256
from icsqa.tests.make_fixtures import build

R = Rules()


@pytest.fixture(scope="session")
def fx(tmp_path_factory):
    out = tmp_path_factory.mktemp("fx")
    build(out)
    return out


def run_all(fx, name, pdf=True):
    d = load(fx / f"{name}.dxf")
    p = fx / f"{name}.pdf"
    return (CAD_LINT.run(d, R) + CAD_GEOMETRY_QA.run(d, R) + CAD_VISUAL_HARD.run(d, R)
            + CAD_VISUAL_QA.run(d, R, p if pdf and p.exists() else None))


def found(checks, rule, sev=None):
    return [f for c in checks if c.rule == rule for f in c.findings if sev is None or f.severity == sev]


def above_info(checks):
    return [(c.rule, f.message) for c in checks for f in c.findings if f.severity != "INFO"]


# ------------------------------------------------------------------ false positives
@pytest.mark.parametrize("name", ["clean", "near_miss", "ok_hatch"])
def test_no_false_positives(fx, name):
    assert above_info(run_all(fx, name)) == []


# ------------------------------------------------------------------ false negatives (seeded defects)
@pytest.mark.parametrize("name,rule,sev", [
    ("overlap_dims", "DIM-004", "HIGH"),
    ("overlap_dims", "TXT-003", "HIGH"),
    ("overlap_dims", "DIM-006", "MEDIUM"),
    ("wrong_dim_value", "DIM-001", "HIGH"),
    ("missing_dims", "DIM-007", "MEDIUM"),
    ("wrong_layers", "LAY-001", "MEDIUM"),
    ("wrong_layers", "LAY-002", "MEDIUM"),
    ("wrong_layers", "LAY-003", "MEDIUM"),
    ("wrong_layers", "LAY-004", "LOW"),
    ("duplicates", "GEO-001", "MEDIUM"),
    ("duplicates", "GEO-002", "LOW"),
    ("duplicates", "GEO-003", "LOW"),
    ("missing_refs", "PAR-004", "HIGH"),
    ("missing_refs", "PAR-005", "CRITICAL"),
    ("wrong_scale", "SHT-007", "HIGH"),
    ("dense_hatch", "GEO-004", "MEDIUM"),
    ("dense_hatch", "VIS-003", "MEDIUM"),
    ("pdf_clipping", "SHT-002", "HIGH"),
    ("pdf_clipping", "VIS-002", "HIGH"),
    ("clash", "GEO-005", "HIGH"),
    ("leader_text", "HVA-001", "HIGH"),
    ("leader_cross", "HVA-002", "HIGH"),
    ("leader_dim", "HVA-004", "HIGH"),
    ("dim_title", "HVA-003", "HIGH"),
    ("text_touch", "HVA-006", "MEDIUM"),
    ("leader_void", "HVA-007", "MEDIUM"),
    ("thick_dims", "DIM-008", "HIGH"),
    ("thick_dims", "LAY-003", "MEDIUM"),
])
def test_seeded_defect_detected(fx, name, rule, sev):
    fs = found(run_all(fx, name), rule, sev)
    assert fs, f"{rule} not raised on {name}"
    for f in fs:                                    # every finding carries location + evidence
        assert f.evidence and (f.layout or f.handle)


def test_dim_value_evidence_is_measured(fx):
    f = found(run_all(fx, "wrong_dim_value"), "DIM-001")[0]
    assert "4000" in f.message and "5000" in f.message


def test_clash_is_engineering(fx):
    f = found(run_all(fx, "clash"), "GEO-005")[0]
    assert f.category == "engineering"


# ------------------------------------------------------------------ anti-slop contract
def test_visual_not_checked_without_pdf(fx):
    cs = run_all(fx, "clean", pdf=False)
    vis = [c for c in cs if c.rule.startswith("VIS-")]
    assert vis and all(c.status == "NOT_CHECKED" for c in vis)


def test_finding_requires_evidence():
    with pytest.raises(ValueError):
        Finding("X", "HIGH", "msg", "")


def test_gate_clean_not_full_pass_without_humans(fx, tmp_path):
    res = CAD_DELIVERY_GATE.run(fx / "clean.dxf", fx / "clean.pdf", tmp_path / "q")
    assert res["verdict"] in ("PASS", "CONDITIONAL PASS")
    assert res["ifc_release"] == "BLOCKED"            # no human approvals recorded
    assert res["source_unchanged"] is True
    hum = [c for c in res["checks"] if c["rule"].startswith("HUM-")]
    assert hum and all(c["status"] == "MANUAL_REVIEW" for c in hum)
    md = (tmp_path / "q" / "CAD_QA_REPORT.md").read_text()
    assert "PASS does not equal engineering approval" in md


def test_hardcore_blocks_release(fx, tmp_path):
    res = CAD_DELIVERY_GATE.run(fx / "text_touch.dxf", fx / "text_touch.pdf", tmp_path / "q")
    assert res["hardcore_visual_audit"] == "FAIL" and res["verdict"] == "FAIL" and res["release"] == "BLOCKED"
    res = CAD_DELIVERY_GATE.run(fx / "clean.dxf", fx / "clean.pdf", tmp_path / "q2")
    assert res["hardcore_visual_audit"] == "PASS" and res["release"] == "BLOCKED"     # HUM-004 not recorded
    assert res["review_tiles"] == 6


def test_gate_fail_blocks(fx, tmp_path):
    res = CAD_DELIVERY_GATE.run(fx / "pdf_clipping.dxf", fx / "pdf_clipping.pdf", tmp_path / "q")
    assert res["verdict"] == "FAIL" and res["ifc_release"] == "BLOCKED"
    assert (tmp_path / "q" / "evidence" / "TST-A-101.png").is_file()


def test_gate_medium_conditional(fx, tmp_path):
    res = CAD_DELIVERY_GATE.run(fx / "missing_dims.dxf", fx / "missing_dims.pdf", tmp_path / "q")
    assert res["verdict"] == "CONDITIONAL PASS"


def test_source_files_untouched(fx, tmp_path):
    p = fx / "overlap_dims.dxf"
    h = sha256(p)
    CAD_DELIVERY_GATE.run(p, fx / "overlap_dims.pdf", tmp_path / "q")
    assert sha256(p) == h


def test_human_approval_only_from_file(fx, tmp_path):
    ap = tmp_path / "approvals.yaml"
    ap.write_text(yaml.safe_dump({"approvals": [
        {"rule": r, "name": "Agung", "role": "Approver", "date": "2026-12-05", "decision": "APPROVED"}
        for r in ("HUM-001", "HUM-002", "HUM-003", "HUM-004")]}))
    res = CAD_DELIVERY_GATE.run(fx / "clean.dxf", fx / "clean.pdf", tmp_path / "q", "IFC", ap)
    hum = {c["rule"]: c["status"] for c in res["checks"] if c["rule"].startswith("HUM-")}
    assert set(hum.values()) == {"PASS"}
    # IFC still blocked while any automated check is NOT_CHECKED (e.g. VIS-004 without PDF text layer)
    if res["verdict"] != "PASS":
        assert res["ifc_release"] == "BLOCKED"


def test_ai_findings_capped_and_never_pass(fx, tmp_path):
    ai = tmp_path / "ai.json"
    ai.write_text(json.dumps({"findings": [
        {"rule": "AI-001", "severity": "CRITICAL", "message": "detail lacks bolt spec", "evidence": "S-503 detail B"},
        {"rule": "AI-001", "severity": "HIGH", "message": "no evidence given", "evidence": ""}]}))
    res = CAD_DELIVERY_GATE.run(fx / "clean.dxf", fx / "clean.pdf", tmp_path / "q", ai_json=ai)
    c = next(c for c in res["checks"] if c["rule"] == "AI-001")
    assert c["status"] == "MANUAL_REVIEW"
    assert [f["severity"] for f in c["findings"]] == ["MEDIUM"]      # capped; evidence-less one dropped


# ------------------------------------------------------------------ large drawing
def test_large_drawing_performance(fx):
    t = time.time()
    cs = run_all(fx, "large", pdf=False)
    assert time.time() - t < 30
    assert not found(cs, "GEO-001")           # 50k distinct lines -> no duplicates reported


# ------------------------------------------------------------------ visual QA extensions
def test_thin_plot_lines_detected(fx):
    assert found(run_all(fx, "thin_lines"), "VIS-006", "MEDIUM")
    assert not found(run_all(fx, "clean"), "VIS-006")


def test_ocr_reads_drawing_number(fx):
    import shutil
    c = next(c for c in run_all(fx, "clean") if c.rule == "VIS-004")
    if shutil.which("tesseract"):
        assert c.status == "PASS", [f.message for f in c.findings]
    else:
        assert c.status == "NOT_CHECKED"


def test_score_caps_hide_nothing():
    from icsqa.core import Check
    def chk(sev, n):
        c = Check("X", "t", "m", "deterministic")
        return c.done([Finding("X", sev, "m", "e") for _ in range(n)])
    assert CAD_DELIVERY_GATE.score([chk("HIGH", 1)]) <= 69
    assert CAD_DELIVERY_GATE.score([chk("CRITICAL", 1)]) <= 49
    assert CAD_DELIVERY_GATE.score([chk("MEDIUM", 1)]) <= 89
    assert CAD_DELIVERY_GATE.score([chk("LOW", 3)]) == 97            # every finding counts
    assert CAD_DELIVERY_GATE.score([chk("LOW", 50)]) == 96           # one rule capped at 4x worst weight


def test_cleanup_explodes_shared_polyline_edges():
    import ezdxf
    from pkscad.cleanup import dedupe_lines
    doc = ezdxf.new()
    m = doc.modelspace()
    m.add_lwpolyline([(0, 0), (100, 0), (100, 50), (0, 50)], close=True)
    m.add_lwpolyline([(100, 0), (200, 0), (200, 50), (100, 50)], close=True)      # shares x=100 edge
    m.add_lwpolyline([(0, 100), (100, 100)], format="xyb", dxfattribs={})
    log = dedupe_lines(doc, log=lambda *_: None)
    assert any(a["action"] == "explode_polyline" for a in log)
    segs = [s for _, _, s in CAD_GEOMETRY_QA.segments(m)]
    keys = [CAD_GEOMETRY_QA._norm(s, 0.5) for s in segs]
    assert len(keys) == len(set(keys))                                          # no duplicate left


def test_gate_run_manifest_and_stale_evidence(fx, tmp_path):
    q = tmp_path / "q"
    (q / "evidence").mkdir(parents=True)
    (q / "evidence" / "STALE.png").write_bytes(b"old")
    res = CAD_DELIVERY_GATE.run(fx / "clean.dxf", fx / "clean.pdf", q)
    assert not (q / "evidence" / "STALE.png").exists()
    ev = json.loads((q / "EVIDENCE_MANIFEST.json").read_text())
    assert ev["run_id"] == res["run_id"] and "CAD_QA_RESULT.json" in ev["files_sha256"]
    assert res["previews"] == 1 and res["coverage"]["checks_total"] > 0


def test_gate_fails_when_files_do_not_match_build(fx, tmp_path):
    import shutil
    w = tmp_path / "b"
    w.mkdir()
    for ext in ("dxf", "pdf"):
        shutil.copy2(fx / f"clean.{ext}", w / f"clean.{ext}")
    (w / "BUILD_MANIFEST.json").write_text(json.dumps({"build_id": "B-x", "outputs_sha256": {"clean.dxf": "0" * 64}}))
    res = CAD_DELIVERY_GATE.run(w / "clean.dxf", w / "clean.pdf", tmp_path / "q")
    assert res["verdict"] == "FAIL" and res["release"] == "BLOCKED" and res["build_link"].startswith("FAIL")
