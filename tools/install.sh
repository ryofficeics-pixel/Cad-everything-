#!/usr/bin/env bash
# Install the exact toolchain. No fallbacks: any failure stops the script.
#  - Python deps: requirements.lock (full pinned set, installed without resolver) + pip check
#  - tesseract-ocr (VIS-004 OCR), poppler-utils (VIS-007 second renderer): system packages, must be present
#  - fonts-liberation (Liberation Sans = Arial metrics; TXT-006 flags any other substitute)
#  - cadcraft-cli (DWG<->DXF) built from a pinned upstream commit (Rust >= 1.95)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CADCRAFT_REV="0fcbe92a4544f78426b80b46c4968b6e72b5a6de"
pip install --quiet --no-deps -r "$ROOT/requirements.lock"
pip check
bash "$ROOT/tools/fonts.sh"
for t in tesseract pdftoppm; do
  command -v "$t" >/dev/null || { echo "ERROR: $t missing (apt-get install tesseract-ocr poppler-utils)"; exit 1; }
done
if ! command -v cadcraft-cli >/dev/null; then
  CC_DIR="${CADCRAFT_DIR:-$HOME/cadcraft}"
  [ -d "$CC_DIR/.git" ] || git clone https://github.com/storytold/cadcraft "$CC_DIR"
  git -C "$CC_DIR" fetch --quiet origin "$CADCRAFT_REV" || true
  git -C "$CC_DIR" checkout --quiet "$CADCRAFT_REV"
  cargo install --locked --path "$CC_DIR/apps/cadcraft-cli"
fi
cadcraft-cli --version
