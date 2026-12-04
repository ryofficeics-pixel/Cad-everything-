#!/usr/bin/env bash
# Install toolchain: Python libs (ezdxf, matplotlib, pyyaml) + CADCraft CLI (storytold/cadcraft, Rust >= 1.95).
set -euo pipefail
pip install --quiet ezdxf matplotlib pyyaml
CC_DIR="${CADCRAFT_DIR:-$HOME/cadcraft}"
if ! command -v cadcraft-cli >/dev/null; then
  [ -d "$CC_DIR/.git" ] || git clone --depth 1 https://github.com/storytold/cadcraft "$CC_DIR"
  cargo install --locked --path "$CC_DIR/apps/cadcraft-cli"
fi
cadcraft-cli --version || true
