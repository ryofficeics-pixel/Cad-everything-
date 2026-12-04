#!/usr/bin/env bash
# Spec YAML -> DXF (ezdxf) -> PDF A3 1:100. Optional CADCraft check/convert if installed.
set -euo pipefail
SPEC="${1:-specs/pks_semarang_add1.yaml}"; OUT="${2:-output}"
python -m pkscad.plans "$SPEC" "$OUT"
python -m pkscad.render_pdf "$OUT/denah.dxf" "$OUT/denah.pdf"
if command -v cadcraft-cli >/dev/null; then
  cadcraft-cli info "$OUT/denah.dxf" > "$OUT/denah.info.json"
  cadcraft-cli convert "$OUT/denah.dxf" "$OUT/denah.dwg"
fi
