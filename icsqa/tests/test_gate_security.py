"""Adversarial tests: every way of faking or replaying an approval, or of QA-ing files that are not the build's
outputs, must leave release BLOCKED. Plus cleanup safety and the new visual/geometry coverage."""
from __future__ import annotations

import json
import shutil
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

import ezdxf
import numpy as np
import pytest
import yaml

from icsqa import CAD_DELIVERY_GATE as G
from icsqa import CAD_LINT, CAD_VISUAL_HARD
from icsqa import approvals as A
from icsqa.collect import from_doc
from icsqa.core import Rules, sha256
from icsqa.tests.make_fixtures import base, build
from icsqa.verify_evidence import verify

R = Rules()
NOW = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)
needs_ssh = pytest.mark.skipif(not shutil.which("ssh-keygen"), reason="ssh-keygen not installed")


@pytest.fixture(scope="module")
def env(tmp_path_factory):
    """A build folder (clean fixture + BUILD_MANIFEST), a signer key pair and a test registry."""
    t = tmp_path_factory.mktemp("sec")
    fx = t / "fx"
    build(fx, ["clean"])
    bdir = t / "build"
    bdir.mkdir()
    for ext in ("dxf", "pdf"):
        shutil.copy2(fx / f"clean.{ext}", bdir / f"clean.{ext}")
    head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    bm = {"build_id": "B-TEST-1", "revision": "00", "git": {"source_dirty": False, "commit": head},
          "outputs_sha256": {f"clean.{e}": sha256(bdir / f"clean.{e}") for e in ("dxf", "pdf")},
          "inputs_sha256": {}}
    (bdir / "BUILD_MANIFEST.json").write_text(json.dumps(bm))
    keys = {}
    if shutil.which("ssh-keygen"):
        for k in ("signer", "attacker"):
            subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", k, "-f", str(t / k)], check=True)
            keys[k] = t / k
    reg = t / "signers.yaml"
    pol = A.load_registry()["policy"]
    reg.write_text(yaml.safe_dump({"policy": pol, "signers": [{
        "id": "S01", "name": "Test Signer", "valid_until": "2027-12-31",
        "roles": ["Structural Engineer", "Checker", "Approver", "Discipline Coordinator", "CAD Manager"],
        "rules": ["*"], "public_key": (t / "signer.pub").read_text().strip() if keys else ""}]}))
    rev = t / "reviewed"                   # the QA run of this build that the signers looked at
    G.run(bdir / "clean.dxf", bdir / "clean.pdf", rev, "WIP")
    return dict(t=t, bdir=bdir, bm=bm, keys=keys, reg=reg, rev=rev, ev=sha256(rev / "EVIDENCE_MANIFEST.json"))


_N = iter(range(1, 10 ** 6))


def ctx(env, **over):
    c = dict(revision="00", build_id="B-TEST-1", dxf_sha256=sha256(env["bdir"] / "clean.dxf"),
             pdf_sha256=sha256(env["bdir"] / "clean.pdf"), evidence_sha256=env["ev"], sheets=["TST-A-101"])
    c.update(over)
    return c


ROLE = {"HUM-001": "Structural Engineer", "HUM-002": "Checker", "HUM-003": "Approver", "HUM-004": "Checker",
        "CRD-002": "Discipline Coordinator", "AI-001": "Checker", "AI-002": "Checker", "NAT-001": "CAD Manager"}


def rec(env, rule, key="signer", **over):
    r = {"rule": rule, "signer": "S01", "name": "Test Signer", "role": ROLE.get(rule, "Checker"),
         "decision": "APPROVED", "date": "2026-12-05T10:00:00+00:00", "revision": "00", "build_id": "B-TEST-1",
         "dxf_sha256": sha256(env["bdir"] / "clean.dxf"), "scope": "ALL", "approval_id": f"AP-{next(_N):04d}",
         "pdf_sha256": sha256(env["bdir"] / "clean.pdf"), "evidence_sha256": env["ev"]}
    r.update({k: v for k, v in over.items() if not k.startswith("_")})
    s = subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(env["keys"][key]), "-n", A.NS],
                       input=A.message(r), capture_output=True, check=True)
    r["signature"] = s.stdout.decode()
    for k, v in over.items():
        if k.startswith("_"):
            r[k[1:]] = v                       # tamper AFTER signing
    return r


def run(env, recs, target="IFC", tmp=None, ai=True, **kw):
    ap = env["t"] / "ap.yaml"
    ap.write_text(yaml.safe_dump({"approvals": recs}))
    aij = None
    if ai:
        aij = env["t"] / "ai.json"
        aij.write_text(json.dumps({"findings": []}))
    out = Path(tmp or env["t"] / "q")
    return G.run(env["bdir"] / "clean.dxf", env["bdir"] / "clean.pdf", out, target, ap, aij,
                 registry=kw.get("registry", env["reg"]), now_utc=kw.get("now", NOW),
                 reviewed_evidence=kw.get("reviewed", env["rev"]))


def full(env):
    return [rec(env, r) for r in ("HUM-001", "HUM-002", "HUM-003", "HUM-004", "AI-001", "AI-002", "NAT-001")]


# ------------------------------------------------------------------ positive control
@needs_ssh
def test_signed_complete_set_meets_every_criterion_except_test_registry(env, tmp_path):
    res = run(env, full(env), tmp=tmp_path / "q")
    assert res["approvals"]["valid"] == 7, res["approvals"]["rejected"]
    hum = {c["rule"]: c["status"] for c in res["checks"] if c["rule"].startswith(("HUM", "CRD", "NAT", "AI"))}
    assert set(hum.values()) == {"PASS"}, hum
    # remaining IFC blockers: local (non-CI) provenance and the non-committed (test) signer registry
    assert len(res["ifc_blockers"]) == 2, res["ifc_blockers"]
    assert res["ifc_blockers"][0].startswith("build provenance not official (origin=local")
    assert res["ifc_blockers"][1] == "signer registry not the committed one (NON-STANDARD (test/override registry))"
    assert res["ifc_release"] == "BLOCKED"
    res = run(env, full(env), "IFA", tmp=tmp_path / "q2")
    assert res["release"] == "ALLOWED", res["release_blockers"]


# ------------------------------------------------------------------ bypass attempts
def test_unsigned_yaml_cannot_approve(env, tmp_path):
    recs = [{"rule": r, "signer": "S01", "name": "Test Signer", "role": ROLE[r], "decision": "APPROVED",
             "date": "2026-12-05", "revision": "00", "build_id": "B-TEST-1", "scope": "ALL",
             "dxf_sha256": sha256(env["bdir"] / "clean.dxf")} for r in ("HUM-001", "HUM-002", "HUM-003", "HUM-004")]
    res = run(env, recs, tmp=tmp_path / "q")
    assert res["approvals"]["valid"] == 0
    assert all(c["status"] == "MANUAL_REVIEW" for c in res["checks"] if c["rule"].startswith("HUM-"))
    assert res["release"] == "BLOCKED" and res["ifc_release"] == "BLOCKED"


@needs_ssh
@pytest.mark.parametrize("over,why", [
    ({"_date": "2026-12-04T10:00:00+00:00"}, "signature does not verify"),          # edited after signing
    ({"_role": "Approver"}, "role"),                                              # edited after signing
    ({"build_id": "B-OTHER"}, "build_id"),                                        # approval of another build
    ({"revision": "01"}, "revision"),
    ({"dxf_sha256": "0" * 64}, "dxf_sha256"),                                     # file changed after approval
    ({"date": "2026-10-01T10:00:00+00:00"}, "expired"),
    ({"date": "2026-12-09T10:00:00+00:00"}, "future"),
    ({"decision": "REJECTED"}, "not APPROVED"),
    ({"name": "Someone Else"}, "name"),
    ({"signer": "S99"}, "registry"),
    ({"role": "Checker"}, "not authorised for HUM-001"),                          # wrong role for the rule
    ({"scope": ["NOT-A-SHEET"]}, "scope"),
    ({"date": "yesterday"}, "ISO"),
])
def test_tampered_or_mismatched_approval_rejected(env, over, why):
    r = rec(env, "HUM-001", **over)
    ok, bad = A.validate([r], ctx(env), A.load_registry(env["reg"]), NOW)
    assert not ok and bad and why in bad[0][1], bad


@needs_ssh
def test_signature_from_unregistered_key_rejected(env):
    r = rec(env, "HUM-003", key="attacker")              # attacker signs in the name of S01
    ok, bad = A.validate([r], ctx(env), A.load_registry(env["reg"]), NOW)
    assert not ok and "signature does not verify" in bad[0][1]


@needs_ssh
def test_no_ssh_keygen_means_nothing_accepted(env, monkeypatch):
    r = rec(env, "HUM-002")
    monkeypatch.setattr(A.shutil, "which", lambda _: None)
    ok, bad = A.validate([r], ctx(env), A.load_registry(env["reg"]), NOW)
    assert not ok and "ssh-keygen" in bad[0][1]


def test_committed_registry_has_no_signers():
    assert A.load_registry()["signers"] == []            # nobody can approve until real signers are registered


def test_repo_registry_blocks_ifc_without_signers(env, tmp_path):
    res = run(env, [], tmp=tmp_path / "q", registry=None)
    assert res["ifc_release"] == "BLOCKED" and res["signer_registry"]["signers"] == 0


def test_partial_scope_does_not_cover_set():
    assert not A.covers_all([{"scope": ["A-101"]}], ["A-101", "A-102"])
    assert A.covers_all([{"scope": ["A-101"]}, {"scope": ["A-102"]}], ["A-101", "A-102"])


def test_crd002_mandatory_for_multi_discipline():
    cs = G.human_checks(R, {}, [], ["P-A-101", "P-S-101"], multi_disc=True)
    crd = next(c for c in cs if c.rule == "CRD-002")
    assert crd.status == "MANUAL_REVIEW" and "REQUIRED" in crd.note
    from collections import Counter
    b = G.release_blockers("IFC", cs, Counter(), True, dict(source_unchanged=True, build_link="PASS", source_drift=[],
                                                           built_dirty=False, registry="COMMITTED"))
    assert any(x.startswith("CRD-002") for x in b)


@pytest.mark.parametrize("target,blocked_by", [
    ("WIP", []), ("IFR", ["HUM-004"]), ("IFA", ["HUM-004", "HUM-002"]),
    ("IFC", ["HUM-001", "HUM-002", "HUM-003", "HUM-004"]), ("ASB", ["HUM-001", "HUM-003"])])
def test_target_specific_criteria(target, blocked_by):
    from collections import Counter
    cs = G.human_checks(R, {}, [], ["P-A-101"], multi_disc=False)
    b = G.release_blockers(target, cs, Counter(), True, dict(source_unchanged=True, build_link="PASS",
                                                             source_drift=[], built_dirty=False, registry="COMMITTED"))
    for rid in blocked_by:
        assert any(x.startswith(rid) for x in b), (target, b)
    if target == "WIP":
        assert b == []


def test_wip_tolerates_high_but_ifr_does_not():
    from collections import Counter
    integ = dict(source_unchanged=True, build_link="NOT_CHECKED", source_drift=[], built_dirty=True, registry="X")
    assert G.release_blockers("WIP", [], Counter(HIGH=2), False, integ) == []
    b = G.release_blockers("IFR", [], Counter(HIGH=2), False, integ)
    assert any("HIGH" in x for x in b) and any("BUILD_MANIFEST" in x for x in b)
    b = G.release_blockers("WIP", [], Counter(CRITICAL=1), True, integ)
    assert any("CRITICAL" in x for x in b)


# ------------------------------------------------------------------ integrity
def test_source_drift_blocks(env, tmp_path):
    b = tmp_path / "b"
    shutil.copytree(env["bdir"], b)
    bm = dict(env["bm"], inputs_sha256={"README.md": "0" * 64})
    (b / "BUILD_MANIFEST.json").write_text(json.dumps(bm))
    res = G.run(b / "clean.dxf", b / "clean.pdf", tmp_path / "q", "WIP")
    assert res["release"] == "BLOCKED" and any("inputs changed" in x for x in res["release_blockers"])


def test_dirty_build_blocks_every_target_above_wip(env, tmp_path):
    from collections import Counter
    integ = dict(source_unchanged=True, build_link="PASS", source_drift=[], built_dirty=True, registry="COMMITTED")
    for t in ("IFR", "IFA", "IFC", "ASB"):
        assert any("uncommitted" in x for x in G.release_blockers(t, [], Counter(), True, integ)), t
    assert not any("uncommitted" in x for x in G.release_blockers("WIP", [], Counter(), True, integ))


def test_evidence_tamper_and_stale_files_detected(env, tmp_path):
    out = tmp_path / "q"
    run(env, [], "WIP", tmp=out, ai=False)
    assert verify(out) == []
    (out / "previews" / "STALE.png").write_bytes(b"x")
    assert any("stale" in e for e in verify(out))
    (out / "previews" / "STALE.png").unlink()
    rep = out / "CAD_QA_REPORT.md"
    rep.write_text(rep.read_text() + "\nedited")
    assert any("modified" in e for e in verify(out))


# ------------------------------------------------------------------ cleanup safety
def test_cleanup_keeps_cross_layer_and_linetype_overlaps():
    from pkscad.cleanup import dedupe_lines, restore_deleted
    doc = ezdxf.new()
    doc.layers.add("A-WALL")
    doc.layers.add("S-COL")
    m = doc.modelspace()
    m.add_line((0, 0), (100, 0), dxfattribs={"layer": "A-WALL"})
    m.add_line((0, 0), (100, 0), dxfattribs={"layer": "S-COL"})                       # other discipline
    m.add_line((0, 10), (100, 10), dxfattribs={"layer": "A-WALL"})
    m.add_line((0, 10), (100, 10), dxfattribs={"layer": "A-WALL", "linetype": "DASHED"})  # hidden vs visible
    m.add_line((0, 20), (100, 20), dxfattribs={"layer": "A-WALL"})
    m.add_line((100, 20), (0, 20), dxfattribs={"layer": "A-WALL"})                    # true duplicate
    log = dedupe_lines(doc, log=lambda *_: None)
    assert [a["action"] for a in log] == ["delete_line"] and len(m.query("LINE")) == 5
    assert restore_deleted(doc, log) == 1 and len(m.query("LINE")) == 6


def test_geo006_reports_cross_layer_overlap_for_review():
    doc, msp, ps = base()
    msp.add_line((1000, 1000), (3000, 1000), dxfattribs={"layer": "A-WALL-CUT"})
    msp.add_line((1000, 1000), (3000, 1000), dxfattribs={"layer": "S-COL"})
    from icsqa import CAD_GEOMETRY_QA
    cs = {c.rule: c for c in CAD_GEOMETRY_QA.run(from_doc(doc), R)}
    assert cs["GEO-006"].status == "MANUAL_REVIEW" and cs["GEO-006"].findings
    assert not cs["GEO-001"].findings


# ------------------------------------------------------------------ visual / geometry coverage
def _txt_doc(extra):
    doc, msp, ps = base()
    t = msp.add_text("LABEL", height=250, dxfattribs={"layer": "A-TEXT", "style": "ICS"})
    t.set_placement((5000, 3000))
    extra(doc, msp)
    return from_doc(doc)


@pytest.mark.parametrize("kind", ["spline", "ellipse", "polyline", "circle"])
def test_curves_crossing_text_detected(kind):
    def add(doc, m):
        if kind == "spline":
            m.add_spline([(4500, 2800), (5600, 3150), (6500, 3300)], dxfattribs={"layer": "A-WALL-CUT"})
        elif kind == "ellipse":
            m.add_ellipse((5400, 3100), major_axis=(900, 0), ratio=0.3, dxfattribs={"layer": "A-WALL-CUT"})
        elif kind == "polyline":
            m.add_polyline2d([(4500, 3100), (6500, 3150)], dxfattribs={"layer": "A-WALL-CUT"})
        else:
            m.add_circle((5400, 3600), 420, dxfattribs={"layer": "A-WALL-CUT"})    # arc cuts the glyphs
    d = _txt_doc(add)
    f = [x for c in CAD_VISUAL_HARD.run(d, R) if c.rule == "HVA-005" for x in c.findings]
    assert f, kind


def test_mtext_multiline_box_and_width_factor():
    def add(doc, m):
        mt = m.add_mtext("LINE ONE\\PLINE TWO\\PLINE THREE", dxfattribs={"layer": "A-TEXT", "char_height": 250})
        mt.set_location((2000, 2000))
        w = m.add_text("WIDE", height=250, dxfattribs={"layer": "A-TEXT", "width": 2.0})
        w.set_placement((2000, 4000))
        n = m.add_text("WIDE", height=250, dxfattribs={"layer": "A-TEXT"})
        n.set_placement((2000, 5000))
    d = _txt_doc(add)
    mt = next(t for t in d.texts if "LINE ONE" in t.text)
    assert mt.box[3] - mt.box[1] > 2.5 * 2.5          # 3 lines of 2.5 mm printed text
    wide, norm = [t for t in d.texts if t.text == "WIDE"]
    assert (wide.box[2] - wide.box[0]) == pytest.approx(2 * (norm.box[2] - norm.box[0]), rel=0.02)


def test_nested_insert_attributes_collected():
    doc, msp, ps = base()
    inner = doc.blocks.new("INNER")
    inner.add_attdef("TAG", (0, 0), dxfattribs={"height": 250})
    inner.add_text("INNER-TXT", height=250).set_placement((0, -400))
    outer = doc.blocks.new("OUTER")
    outer.add_blockref("INNER", (0, 0)).add_attrib("TAG", "NESTED-ATTR", (0, 0), dxfattribs={"height": 250})
    msp.add_blockref("OUTER", (3000, 2000))
    d = from_doc(doc)
    got = {t.text for t in d.texts}
    assert "INNER-TXT" in got and "NESTED-ATTR" in got


def test_missing_glyph_detected():
    doc, msp, ps = base()
    msp.add_text("D ⌀ 20 ☃", height=250, dxfattribs={"layer": "A-TEXT", "style": "ICS"}).set_placement((2000, 2000))
    f = [x for c in CAD_LINT.run(from_doc(doc), R) if c.rule == "TXT-006" for x in c.findings if x.severity == "HIGH"]
    assert f and "☃" in f[0].message


def test_renderer_ink_diff_finds_missing_block():
    from icsqa.CAD_VISUAL_QA import ink_diff
    a = np.full((400, 400), 255, np.uint8)
    b = a.copy()
    a[100:140, 100:140] = 0                            # ink only in renderer A
    assert ink_diff(a, b, 101.6)
    b[100:140, 100:140] = 0
    assert ink_diff(a, b, 101.6) == []


def test_discipline_parsing_of_real_sheet_numbers():
    assert G.disciplines(["PKS2-G-001", "PKS2-A-101", "PKS2-S-101", "PKS2-ME-101"]) == {"A", "S", "ME"}
    assert G.disciplines(["TST-A-101"]) == {"A"}
