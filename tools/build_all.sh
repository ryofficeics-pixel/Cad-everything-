#!/usr/bin/env bash
# One reproducible run: build all sheets from source (DXF + PDF + 3D, DWG if cadcraft-cli exists),
# write BUILD_MANIFEST.json, then run the full QA gate (wipes previous QA evidence first) and the tests.
set -euo pipefail
SPEC="${1:-specs/gudang2_pks.yaml}"; OUT="${2:-output}"
python -m pkscad.drawset "$SPEC" "$OUT"
python -m icsqa.CAD_DELIVERY_GATE "$OUT/PKS2-SET-REV00.dxf" --pdf "$OUT/PKS2-SET-REV00.pdf" --out "$OUT/qa" || rc=$?
python -m pytest -q
exit "${rc:-0}"
