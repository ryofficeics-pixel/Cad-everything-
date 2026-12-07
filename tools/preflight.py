"""Fast pre-check of new/changed sheets BEFORE the full build (one-pass workflow, see CLAUDE.md).

    python tools/preflight.py A-503,S-505 [--spec specs/gudang2_pks.yaml] [--out /tmp/pf]

Builds only those sheets (~10 s, no DWG), runs the QA gate on them (~5 s) and lists every finding that would
block the full set, per sheet. Artefacts of a partial build are filtered out and said so: SHT-005 (sheet total vs
layouts), XSH-001 (set-wide title-block consistency) and CRD-001 references to sheets that exist in the full set. Sheet previews for your own visual check:
<out>/qa/previews/*.png. Exit 1 if anything blocking is left. This is NOT a release check: run the full build +
gate afterwards (tools/build_all.sh); it never authorises anything.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("sheets", help="comma-separated sheet numbers, e.g. A-503,S-505")
    ap.add_argument("--spec", default="specs/gudang2_pks.yaml")
    ap.add_argument("--out", default="/tmp/preflight")
    a = ap.parse_args(argv)
    out = Path(a.out)
    py = sys.executable
    r = subprocess.run([py, "-m", "pkscad.drawset", a.spec, str(out), a.sheets], cwd=ROOT, capture_output=True, text=True)
    warn = [ln for ln in (r.stdout + r.stderr).splitlines() if "composition > area" in ln or "WARN" in ln.upper()]
    if r.returncode != 0:
        print(r.stdout[-2000:], r.stderr[-3000:])
        return 1
    dxf = next(out.glob("*-partial.dxf"))
    subprocess.run([py, "-m", "icsqa.CAD_DELIVERY_GATE", str(dxf), "--pdf", str(dxf.with_suffix(".pdf")), "--out",
                    str(out / "qa"), "--target", "WIP", "--report-only"], cwd=ROOT, capture_output=True, text=True)
    res = json.loads((out / "qa" / "CAD_QA_RESULT.json").read_text())
    import yaml
    from icsqa.core import Rules
    R = Rules()
    spec = yaml.safe_load((ROOT / a.spec).read_text())
    from pkscad.drawset import sheet_list
    code = spec["project"].get("code", "PKS2")
    full = {f"{code}-{no}" for no, *_ in sheet_list(spec, (ROOT / a.spec).parent.parent)}
    block, skipped = [], 0
    for c in res["checks"]:
        for f in c["findings"]:
            if c["rule"] in ("SHT-005", "XSH-001") or (c["rule"] == "CRD-001" and any(n in f["message"] for n in full)):
                skipped += 1
                continue
            g = R.gate(c["rule"]) if c["rule"] in R.by_id else "mandatory"
            if f["severity"] in ("CRITICAL", "HIGH", "MEDIUM") or (g == "mandatory" and f["severity"] != "INFO") \
                    or c["rule"].startswith("HVA-"):
                block.append((f["layout"], c["rule"], f["severity"], f["message"][:110], f.get("evidence", "")[:80]))
    for w in warn:
        block.append(("-", "LAYOUT", "HIGH", w.strip()[:110], "composition larger than the sheet area"))
    for b in sorted(block):
        print("BLOCKING", *b, sep=" | ")
    tol = sum(len(c["findings"]) for c in res["checks"] if c["rule"] in R.by_id and R.gate(c["rule"]) == "tolerated")
    print(f"preflight {a.sheets}: {len(block)} blocking, {tol} tolerated (LOW, review), {skipped} partial-build "
          f"artefacts ignored; previews: {out / 'qa' / 'previews'}")
    return 1 if block else 0


if __name__ == "__main__":
    sys.exit(main())
