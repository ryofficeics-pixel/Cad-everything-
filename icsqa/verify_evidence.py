"""Verify that a QA output folder is intact and belongs to one build/run (stale or edited evidence -> exit 1).

    python -m icsqa.verify_evidence output/qa
Checks: every file listed in EVIDENCE_MANIFEST.json exists with the same sha256; no unlisted files; run_id equals
CAD_QA_RESULT.json; the DXF/PDF hashes recorded by the run equal BUILD_MANIFEST.json outputs (when present), and
every output of that build (DXF, DWG, PDF, 3D) still exists beside the DXF with its recorded sha256.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from icsqa.core import sha256


def verify(out: Path) -> list[str]:
    out = Path(out)
    errs = []
    mp = out / "EVIDENCE_MANIFEST.json"
    if not mp.is_file():
        return ["EVIDENCE_MANIFEST.json missing"]
    m = json.loads(mp.read_text())
    listed = m.get("files_sha256", {})
    for rel, h in listed.items():
        f = out / rel
        if not f.is_file():
            errs.append(f"missing: {rel}")
        elif sha256(f) != h:
            errs.append(f"modified: {rel}")
    extra = {str(p.relative_to(out)) for p in out.rglob("*") if p.is_file()} - set(listed) - {"EVIDENCE_MANIFEST.json"}
    errs += [f"not part of this run (stale/unlisted): {x}" for x in sorted(extra)]
    rp = out / "CAD_QA_RESULT.json"
    if rp.is_file():
        r = json.loads(rp.read_text())
        if r.get("run_id") != m.get("run_id"):
            errs.append(f"run_id mismatch: result {r.get('run_id')} vs manifest {m.get('run_id')}")
        dxf = Path(r.get("file", ""))
        bm = dxf.parent / "BUILD_MANIFEST.json"
        if bm.is_file():
            b = json.loads(bm.read_text())
            want = {Path(k).name: v for k, v in b.get("outputs_sha256", {}).items()}
            for p, h in m.get("inputs_sha256", {}).items():
                if want.get(Path(p).name) != h:
                    errs.append(f"{Path(p).name} QA'd is not the output of build {b.get('build_id')}")
            if b.get("build_id") != m.get("build_id"):
                errs.append(f"build_id mismatch: evidence {m.get('build_id')} vs build {b.get('build_id')}")
            if m.get("build_outputs_sha256") and m["build_outputs_sha256"] != b.get("outputs_sha256"):
                errs.append("evidence records other build outputs than BUILD_MANIFEST.json")
            for k, h in b.get("outputs_sha256", {}).items():     # DXF, DWG, PDF, 3D: one build, unchanged
                f = dxf.parent / Path(k).name
                if not f.is_file():
                    errs.append(f"build output missing: {Path(k).name}")
                elif sha256(f) != h:
                    errs.append(f"build output changed since build {b.get('build_id')}: {Path(k).name}")
    return errs


def main(argv):
    errs = verify(Path(argv[1]))
    for e in errs:
        print("FAIL", e)
    print("EVIDENCE OK" if not errs else f"EVIDENCE INVALID ({len(errs)} problems)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
