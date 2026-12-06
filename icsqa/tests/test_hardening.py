"""Release-gate hardening: gate classes, exit codes, provenance, approval binding/revocation, per-sheet human
review, cleanup audit/rollback, geometry classification. Negative and adversarial cases for each."""
from __future__ import annotations

import copy
import json
import shutil
from collections import Counter
from datetime import datetime, timedelta, timezone

import ezdxf
import pytest
import yaml

from icsqa import CAD_DELIVERY_GATE as G
from icsqa import approvals as A
from icsqa.collect import from_doc
from icsqa.core import Check, Finding, Rules, sha256
from icsqa.tests.make_fixtures import base
from icsqa.tests.test_gate_security import NOW, ctx, env, full, needs_ssh, rec, run  # noqa: F401
from icsqa.verify_evidence import verify

R = Rules()
OK = dict(source_unchanged=True, build_link="PASS", source_drift=[], built_dirty=False, registry="COMMITTED",
          stale=None, build_set=[], origin="ci", official=True)


def chk(rid, status, *sev):
    c = Check(rid, rid, "t", R.by_id[rid]["method"] if rid in R.by_id else "deterministic", status)
    c.findings = [Finding(rid, s, "x", "ev") for s in sev]
    return c


def hva_ok():
    return [chk("HVA-001", "PASS")]


# ------------------------------------------------------------------ P0.1 gate classes
def test_gate_classes_explicit_and_fail_safe():
    assert R.gate("GEO-002") == "tolerated" and R.gate("LAY-006") == "informational"
    assert R.gate("TXT-003") == "mandatory" and R.gate("HUM-004") == "mandatory"
    r2 = Rules()
    r2.by_id["XYZ-1"] = {"id": "XYZ-1", "severity": "LOW", "method": "deterministic"}   # LOW without gate:
    assert r2.gate("XYZ-1") == "mandatory"                                                 # fail-safe default
    r2.by_id["XYZ-1"]["gate"] = "ignore-me"
    with pytest.raises(ValueError):
        r2.gate("XYZ-1")


@pytest.mark.parametrize("sev", ["LOW", "MEDIUM"])
def test_mandatory_fail_never_pass_even_with_low_findings(sev):
    v, *_, gate = G.verdict([chk("TXT-003", "FAIL", sev)] + hva_ok(), "WIP", R)
    assert v == "FAIL" and gate["blockers"][0].startswith("TXT-003 FAIL (mandatory")


def test_tolerated_fail_is_conditional_and_listed():
    v, *_, gate = G.verdict([chk("GEO-002", "FAIL", "LOW", "LOW"), chk("TXT-003", "PASS")] + hva_ok(), "IFA", R)
    assert v == "CONDITIONAL PASS" and gate["tolerated"] == [{"rule": "GEO-002", "findings": 2}]
    assert gate["blockers"] == []


def test_informational_never_changes_verdict():
    c = chk("LAY-006", "PASS", "INFO")
    v, *_, gate = G.verdict([c] + hva_ok(), "IFA", R)
    assert v == "PASS" and gate["informational"] == [{"rule": "LAY-006", "findings": 1}]


def test_pass_only_when_every_mandatory_passes():
    v, *_ = G.verdict([chk("TXT-003", "PASS"), chk("DIM-007", "PASS")] + hva_ok(), "IFA", R)
    assert v == "PASS"
    v, *_ = G.verdict([chk("TXT-003", "PASS"), chk("DIM-007", "FAIL", "MEDIUM")] + hva_ok(), "IFA", R)
    assert v == "FAIL"


def test_high_in_tolerated_rule_still_fails():
    v, *_ = G.verdict([chk("GEO-002", "FAIL", "HIGH")] + hva_ok(), "WIP", R)
    assert v == "FAIL"


def test_mandatory_fail_blocks_every_target_above_wip():
    cs = [chk("TXT-003", "FAIL", "LOW")] + hva_ok()
    v, sev, _, _, hc, gate = G.verdict(cs, "IFA", R)
    for t in ("IFR", "IFA", "IFC", "ASB"):
        assert any(b.startswith("QA verdict FAIL") for b in G.release_blockers(t, cs, sev, hc, OK, gate)), t
    assert not any("QA verdict" in b for b in G.release_blockers("WIP", cs, sev, hc, OK, gate))


# ------------------------------------------------------------------ P0.2 exit codes
def test_exit_codes(env, tmp_path):
    d, p = env["bdir"] / "clean.dxf", env["bdir"] / "clean.pdf"
    base_args = [str(d), "--pdf", str(p), "--out"]
    assert G.main(base_args + [str(tmp_path / "w"), "--target", "WIP"]) == 0
    assert G.main(base_args + [str(tmp_path / "a"), "--target", "IFA"]) == 3          # blocked -> non-zero
    assert G.main(base_args + [str(tmp_path / "c"), "--target", "IFC"]) == 3
    assert G.main(base_args + [str(tmp_path / "r"), "--target", "IFA", "--report-only"]) == 0
    r = json.loads((tmp_path / "r" / "CAD_QA_RESULT.json").read_text())
    assert r["release"] == "BLOCKED"                                                    # report-only authorises nothing


def test_exit_code_verdict_fail(tmp_path):
    from icsqa.tests.make_fixtures import build
    build(tmp_path / "fx", ["pdf_clipping"])
    a = [str(tmp_path / "fx" / "pdf_clipping.dxf"), "--pdf", str(tmp_path / "fx" / "pdf_clipping.pdf"), "--out"]
    assert G.main(a + [str(tmp_path / "q"), "--target", "WIP"]) == 2
    assert G.main(a + [str(tmp_path / "q2"), "--target", "WIP", "--report-only"]) == 0


# ------------------------------------------------------------------ P0.3 provenance
def _copy(env, tmp_path, **bm_over):
    b = tmp_path / "b"
    shutil.copytree(env["bdir"], b)
    bm = dict(copy.deepcopy(env["bm"]), **bm_over)
    (b / "BUILD_MANIFEST.json").write_text(json.dumps(bm))
    return b, bm


SCEN = {
    "stale": (dict(git={"source_dirty": False, "commit": "0" * 40}), "stale build manifest"),
    "dirty": (dict(git={"source_dirty": True, "commit": None}), "uncommitted source"),
    "no_commit": (dict(git={"source_dirty": False}), "build commit not recorded"),
}


@pytest.mark.parametrize("name", list(SCEN))
@pytest.mark.parametrize("target", ["WIP", "IFR", "IFA", "IFC", "ASB"])
def test_provenance_scenarios_per_target(env, tmp_path, name, target):
    over, msg = SCEN[name]
    b, _ = _copy(env, tmp_path, **over)
    res = G.run(b / "clean.dxf", b / "clean.pdf", tmp_path / "q", target)
    hit = any(msg in x for x in res["release_blockers"])
    assert hit == (target != "WIP"), (target, res["release_blockers"])


def test_hash_mismatch_of_any_build_output_blocks(env, tmp_path):
    b, bm = _copy(env, tmp_path)
    bm["outputs_sha256"]["clean.dwg"] = "0" * 64                 # DWG of the build missing / not this build
    (b / "BUILD_MANIFEST.json").write_text(json.dumps(bm))
    res = G.run(b / "clean.dxf", b / "clean.pdf", tmp_path / "q", "IFA")
    assert any("build set mixed/incomplete" in x and "clean.dwg missing" in x for x in res["release_blockers"])
    assert any("build output missing: clean.dwg" in e for e in verify(tmp_path / "q"))
    (b / "clean.dwg").write_bytes(b"other build")
    res = G.run(b / "clean.dxf", b / "clean.pdf", tmp_path / "q2", "IFA")
    assert any("clean.dwg hash differs" in x for x in res["release_blockers"])


def test_pdf_swapped_after_build_fails(env, tmp_path):
    b, _ = _copy(env, tmp_path)
    (b / "clean.pdf").write_bytes((b / "clean.pdf").read_bytes() + b"\n%tamper")
    res = G.run(b / "clean.dxf", b / "clean.pdf", tmp_path / "q", "WIP")
    assert res["verdict"] == "FAIL" and res["release"] == "BLOCKED"


def test_ci_claim_is_not_official_outside_that_ci_run(env, tmp_path, monkeypatch):
    b, _ = _copy(env, tmp_path, origin="ci", official=True, ci={"run_id": "42"})
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    res = G.run(b / "clean.dxf", b / "clean.pdf", tmp_path / "q", "IFC")
    assert res["integrity"]["official"] is False                  # hand-edited "origin: ci" proves nothing
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.setenv("GITHUB_RUN_ID", "43")                       # another CI run
    res = G.run(b / "clean.dxf", b / "clean.pdf", tmp_path / "q2", "IFC")
    assert res["integrity"]["official"] is False
    monkeypatch.setenv("GITHUB_RUN_ID", "42")
    res = G.run(b / "clean.dxf", b / "clean.pdf", tmp_path / "q3", "IFC")
    assert res["integrity"]["official"] is True
    assert not any("provenance not official" in x for x in res["release_blockers"])


def test_manifest_origin_local_is_never_official(monkeypatch):
    from pkscad import manifest as M
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    assert M.origin() == {"origin": "local", "ci": None}
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.setenv("GITHUB_RUN_ID", "7")
    assert M.origin()["origin"] == "ci" and M.origin()["ci"]["run_id"] == "7"


def test_evidence_manifest_binds_build_outputs(env, tmp_path):
    run(env, [], "WIP", tmp=tmp_path / "q", ai=False)
    m = json.loads((tmp_path / "q" / "EVIDENCE_MANIFEST.json").read_text())
    assert m["build_id"] == "B-TEST-1" and m["build_outputs_sha256"] == env["bm"]["outputs_sha256"]
    assert m["build_origin"] == "local" and m["build_official"] is False and m["target"] == "WIP"


# ------------------------------------------------------------------ P1.4 approvals
@needs_ssh
@pytest.mark.parametrize("over,why", [
    ({"pdf_sha256": "0" * 64}, "pdf_sha256"),
    ({"evidence_sha256": "0" * 64}, "evidence_sha256 does not match"),
    ({"approval_id": ""}, "approval_id missing"),
    ({"expires": "2026-12-05T11:00:00+00:00"}, "approval expired"),
    ({"expires": "soon"}, "expires not ISO"),
])
def test_approval_bound_to_pdf_evidence_and_expiry(env, over, why):
    ok, bad = A.validate([rec(env, "HUM-002", **over)], ctx(env), A.load_registry(env["reg"]), NOW)
    assert not ok and why in bad[0][1], bad


@needs_ssh
def test_approval_needs_verified_reviewed_evidence(env):
    ok, bad = A.validate([rec(env, "HUM-002")], ctx(env, evidence_sha256=None), A.load_registry(env["reg"]), NOW)
    assert not ok and "reviewed evidence manifest not supplied" in bad[0][1]


@needs_ssh
def test_revoked_approval_and_revoked_or_expired_signer(env, tmp_path):
    r = rec(env, "HUM-002")
    reg = A.load_registry(env["reg"])
    assert A.validate([r], ctx(env), reg, NOW)[0]                         # control: valid
    reg2 = dict(reg, revoked_approvals=[{"approval_id": r["approval_id"], "reason": "error found on S-501"}])
    ok, bad = A.validate([r], ctx(env), reg2, NOW)
    assert not ok and "revoked: error found on S-501" in bad[0][1]
    reg3 = dict(reg, signers=[dict(reg["signers"][0], revoked=True, revoked_reason="left the company")])
    ok, bad = A.validate([r], ctx(env), reg3, NOW)
    assert not ok and "signer revoked" in bad[0][1]
    reg4 = dict(reg, signers=[dict(reg["signers"][0], valid_until="2026-12-05T11:00:00+00:00")])
    ok, bad = A.validate([r], ctx(env), reg4, NOW)                       # signed before, checked after expiry
    assert not ok and "signer authorisation expired" in bad[0][1]


@needs_ssh
def test_duplicate_approval_id_rejected(env):
    r1 = rec(env, "HUM-002")
    r2 = rec(env, "HUM-004", approval_id=r1["approval_id"])
    ok, bad = A.validate([r1, r2], ctx(env), A.load_registry(env["reg"]), NOW)
    assert list(ok) == ["HUM-002"] and "duplicate approval_id" in bad[0][1]


@needs_ssh
def test_tampered_reviewed_evidence_voids_approvals(env, tmp_path):
    rv = tmp_path / "rv"
    shutil.copytree(env["rev"], rv)
    (rv / "CAD_QA_REPORT.md").write_text("edited")
    res = run(env, full(env), "IFA", tmp=tmp_path / "q", reviewed=rv)
    assert res["reviewed_evidence"]["status"].startswith("REJECTED") and res["approvals"]["valid"] == 0
    assert res["release"] == "BLOCKED"
    res = run(env, full(env), "IFA", tmp=tmp_path / "q2", reviewed=None)
    assert res["approvals"]["valid"] == 0 and res["release"] == "BLOCKED"


@needs_ssh
def test_revoked_approval_blocks_release_end_to_end(env, tmp_path):
    recs = full(env)
    res = run(env, recs, "IFA", tmp=tmp_path / "ok")
    assert res["release"] == "ALLOWED", res["release_blockers"]          # control
    reg = yaml.safe_load(env["reg"].read_text())
    hum4 = next(r for r in recs if r["rule"] == "HUM-004")
    reg["revoked_approvals"] = [{"approval_id": hum4["approval_id"], "reason": "sheet A-101 wrong"}]
    rp = tmp_path / "reg.yaml"
    rp.write_text(yaml.safe_dump(reg))
    res = run(env, recs, "IFA", tmp=tmp_path / "rv", registry=rp)
    assert res["release"] == "BLOCKED" and any(x.startswith("HUM-004") for x in res["release_blockers"])


@needs_ssh
def test_per_sheet_human_review_tracking(env, tmp_path):
    res = run(env, [], "WIP", tmp=tmp_path / "q0", ai=False)
    assert res["per_sheet"]["TST-A-101"]["human_visual_review"].startswith("PENDING")
    assert res["coverage"]["sheets_human_signed_off"] == 0 and res["per_sheet"]["TST-A-101"]["native_cad"] == "NOT_CHECKED"
    res = run(env, [rec(env, "HUM-004", scope=["TST-A-101"])], "WIP", tmp=tmp_path / "q1", ai=False)
    assert res["per_sheet"]["TST-A-101"]["human_visual_review"].startswith("SIGNED: Test Signer")
    assert res["coverage"]["sheets_human_signed_off"] == 1


def test_coverage_counts_only_sheets_with_a_pdf_page(env, tmp_path):
    res = G.run(env["bdir"] / "clean.dxf", None, tmp_path / "q", "WIP")
    assert res["coverage"]["sheets_auto_inspected"] == 0              # no PDF -> no visual inspection claimed
    assert res["coverage"]["sheets_native_cad_checked"] == 0


# ------------------------------------------------------------------ P1.6 cleanup audit / rollback
def _dup_doc():
    doc = ezdxf.new()
    m = doc.modelspace()
    m.add_line((0, 0), (100, 0), dxfattribs={"layer": "A"})
    m.add_line((100, 0), (0, 0), dxfattribs={"layer": "A"})            # same-signature duplicate
    m.add_line((5, 5), (5, 5), dxfattribs={"layer": "A"})              # zero length
    m.add_lwpolyline([(0, 50), (100, 50), (100, 80)], dxfattribs={"layer": "B"})
    m.add_lwpolyline([(0, 50), (100, 50)], dxfattribs={"layer": "B"})  # duplicates a segment of the first
    return doc


def test_cleanup_log_identity_hashes_and_verification():
    from pkscad.cleanup import dedupe_lines, verify as vfy
    doc = _dup_doc()
    log = dedupe_lines(doc, log=lambda *_: None)
    assert [a["id"] for a in log] == [f"C{i:04d}" for i in range(1, len(log) + 1)]
    for a in log:
        assert a["handle"] and a["type"] and a["layer"] and a["reason"] and len(a["before_sha256"]) == 64
        assert ("after_sha256" in a) and (a["after_sha256"] is None) == (a["action"] == "delete_line")
    assert vfy(doc, log) == []


def test_cleanup_verification_detects_lost_geometry():
    from pkscad.cleanup import dedupe_lines, verify as vfy
    doc = _dup_doc()
    log = dedupe_lines(doc, log=lambda *_: None)
    m = doc.modelspace()
    for e in list(m.query('LINE[layer=="A"]')):                         # sabotage: remove the kept line too
        m.delete_entity(e)
    assert any("no longer drawn" in x for x in vfy(doc, log))


def test_rollback_single_correction_and_all():
    from pkscad.cleanup import dedupe_lines, rollback
    doc = _dup_doc()
    m = doc.modelspace()
    n0 = len(m)
    log = dedupe_lines(doc, log=lambda *_: None)
    zero = next(a for a in log if a["reason"] == "zero-length")
    n1 = len(m)
    assert rollback(doc, log, {zero["id"]}) == [zero["id"]] and len(m) == n1 + 1
    rest = [a for a in log if a["id"] != zero["id"]]
    assert set(rollback(doc, rest)) == {a["id"] for a in rest}
    assert sorted(e.dxftype() for e in m) == sorted(["LINE"] * 3 + ["LWPOLYLINE"] * 2) and len(m) == n0


def test_rollback_refuses_tampered_log():
    from pkscad.cleanup import dedupe_lines, rollback
    doc = _dup_doc()
    log = dedupe_lines(doc, log=lambda *_: None)
    a = next(x for x in log if x["action"] == "delete_line")
    a["end"] = [999, 999]                                                # log edited after the fact
    with pytest.raises(RuntimeError):
        rollback(doc, log, {a["id"]})


# ------------------------------------------------------------------ P1.5 geometry classification (fixtures)
def _geo(doc):
    from icsqa import CAD_GEOMETRY_QA
    return {c.rule: c for c in CAD_GEOMETRY_QA.run(from_doc(doc), R)}


def test_geo002_same_signature_overlap_is_probable_defect():
    doc, msp, _ = base()
    msp.add_line((1000, 1000), (3000, 1000), dxfattribs={"layer": "A-WALL-CUT"})
    msp.add_line((2000, 1000), (4000, 1000), dxfattribs={"layer": "A-WALL-CUT"})
    f = [x for x in _geo(doc)["GEO-002"].findings if "A-WALL-CUT / A-WALL-CUT" in x.message]
    assert f and f[0].classification == "probable_defect" and f[0].tolerance == R.param("dup_tol")
    assert f[0].layer == "A-WALL-CUT" and f[0].confidence in ("high", "medium") and "TST-A-101" in f[0].message


def test_geo002_hidden_over_cut_is_likely_intentional_not_deleted():
    """Regression fixture: a hidden (dashed) line partly over a cut line on another layer is intentional."""
    doc, msp, _ = base()
    if "A-HIDDEN" not in doc.layers:
        doc.layers.add("A-HIDDEN", linetype="DASHED")
    msp.add_line((1000, 2000), (3000, 2000), dxfattribs={"layer": "A-WALL-CUT"})
    msp.add_line((2000, 2000), (4000, 2000), dxfattribs={"layer": "A-HIDDEN"})
    f = [x for x in _geo(doc)["GEO-002"].findings if "A-HIDDEN" in x.message]
    assert f and f[0].classification == "likely_intentional"
    from pkscad.cleanup import dedupe_lines
    n = len(msp)
    dedupe_lines(doc, log=lambda *_: None)
    assert len(msp) == n                                                # never blindly deleted


def test_geo003_zero_length_classified():
    doc, msp, _ = base()
    msp.add_line((1500, 1500), (1500, 1500), dxfattribs={"layer": "A-WALL-CUT"})
    f = _geo(doc)["GEO-003"].findings
    assert f and f[0].classification == "probable_defect" and f[0].confidence == "high" and f[0].layer == "A-WALL-CUT"


def test_dim002_near_miss_vs_far_reference():
    doc, msp, _ = base()
    msp.add_line((1000, 1000), (3000, 1000), dxfattribs={"layer": "A-WALL-CUT"})
    msp.add_linear_dim(base=(1000, 800), p1=(1000, 1008), p2=(3000, 1000), dxfattribs={"layer": "A-DIMS"}).render()
    msp.add_linear_dim(base=(1000, 600), p1=(1000, 300), p2=(3000, 1000), dxfattribs={"layer": "A-DIMS"}).render()
    fs = _geo(doc)["DIM-002"].findings
    cls = sorted(f.classification for f in fs)
    assert cls == ["needs_review", "snap_error"], [(f.message, f.evidence) for f in fs]
    assert all(f.tolerance == R.param("dim_defpoint_tol") and f.layer == "A-DIMS" for f in fs)


def test_lay004_lists_layers_and_needs_review():
    from icsqa import CAD_LINT
    doc, msp, _ = base()
    msp.add_line((1000, 1000), (2000, 1000), dxfattribs={"layer": "A-WALL-CUT", "color": 1})
    f = [x for c in CAD_LINT.run(from_doc(doc), R) if c.rule == "LAY-004" for x in c.findings]
    assert f and f[0].classification == "needs_review" and "A-WALL-CUT" in f[0].layer


# ------------------------------------------------------------------ P2.8 delivery checks
def test_delivery_checks_report_native_as_not_checked(env, tmp_path):
    res = run(env, [], "WIP", tmp=tmp_path / "q", ai=False)
    dc = res["delivery_checks"]
    assert dc["native_cad"].startswith("NOT_CHECKED") and dc["dwg_roundtrip"]["status"] == "NOT_CHECKED"
    assert "NOT_CHECKED" in dc["plot_styles"]["status"]
    nat = next(c for c in res["checks"] if c["rule"] == "NAT-001")
    assert nat["status"] == "NOT_CHECKED"


def test_dwg_roundtrip_fail_blocks_above_wip():
    integ = dict(OK, dwg_roundtrip="FAIL")
    assert any("round-trip" in b for b in G.release_blockers("IFA", [], Counter(), True, integ))
    assert not any("round-trip" in b for b in G.release_blockers("WIP", [], Counter(), True, integ))
