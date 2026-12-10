#!/usr/bin/env bash
# Pakai: bash gudang30x60/build.sh "<PKS Semarang.dwg>"   (DWG owner tidak ikut repo)
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"; W=$(mktemp -d)
cp "$1" "$W/pks.dwg"; cadcraft-cli convert "$W/pks.dwg" "$W/pks.dxf"
cd "$D"
python3 rab.py "$W/rab_raw.xlsx"
(cd "$W" && soffice --headless --convert-to xlsx --outdir lo rab_raw.xlsx >/dev/null 2>&1)   # hitung ulang -> nilai tersimpan
cp "$W/lo/rab_raw.xlsx" "$D/output/RAB_Gudang_30x60_PKS_Semarang.xlsx"
python3 draw.py "$W/pks.dxf" "$W/gambar.pdf" "$D/../assets/logo/stk.png"
cp "$W/gambar.pdf" "$D/output/Gambar_Gudang_30x60_PKS_Semarang.pdf"
