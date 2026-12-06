#!/usr/bin/env bash
# One reproducible run: build all sheets from committed source (DXF + PDF + DWG + 3D, BUILD_MANIFEST.json),
# run the QA gate (wipes previous QA evidence first), verify the evidence manifest, run the tests.
# Exit code = the gate's: 0 target ALLOWED, 2 verdict FAIL, 3 target BLOCKED. A local build is never official
# (origin=local): IFC/ASB can only be authorised by the CI run that built the set.
set -euo pipefail
SPEC="${1:-specs/gudang2_pks.yaml}"; OUT="${2:-output}"; TARGET="${3:-IFA}"
python -m pkscad.drawset "$SPEC" "$OUT"
rc=0
python -m icsqa.CAD_DELIVERY_GATE "$OUT/PKS2-SET-REV00.dxf" --pdf "$OUT/PKS2-SET-REV00.pdf" --out "$OUT/qa" --target "$TARGET" || rc=$?
python -m icsqa.verify_evidence "$OUT/qa"
python -m pytest -q icsqa/tests
exit "$rc"
