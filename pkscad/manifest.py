"""Build / evidence manifests: tie every output and every QA artefact to one commit, inputs and tool versions."""
from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_state() -> dict:
    def g(*a):
        r = subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else None
    dirty = g("status", "--porcelain", "--untracked-files=no", "--", "pkscad", "icsqa", "specs", "source")
    return {"commit": g("rev-parse", "HEAD"), "branch": g("rev-parse", "--abbrev-ref", "HEAD"),
            "source_dirty": bool(dirty), "dirty_files": dirty.splitlines() if dirty else []}


def tool_versions() -> dict:
    v = {"python": platform.python_version()}
    for mod in ("ezdxf", "pymupdf", "shapely", "numpy", "matplotlib", "yaml"):
        try:
            v[mod] = getattr(__import__(mod), "__version__", None) or getattr(__import__(mod), "VersionBind", None)
        except Exception:  # noqa: BLE001
            v[mod] = None
    try:
        r = subprocess.run(["tesseract", "--version"], capture_output=True, text=True)
        v["tesseract"] = (r.stdout or r.stderr).splitlines()[0]
    except Exception:  # noqa: BLE001
        v["tesseract"] = None
    return v


def files_hash(paths) -> dict:
    return {str(Path(p).resolve().relative_to(ROOT) if Path(p).resolve().is_relative_to(ROOT) else p): sha256(Path(p))
            for p in paths if Path(p).is_file()}


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def write_build_manifest(path: Path, spec: Path, outputs, sheets, cleanup_log, extra) -> dict:
    inputs = [spec] + sorted(p for p in (ROOT / "source").rglob("*") if p.is_file()) + \
        sorted((ROOT / "pkscad").glob("*.py"))
    m = {"build_id": f"B-{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-{uuid.uuid4().hex[:6]}",
         "created_utc": now(), "git": git_state(), "tools": tool_versions(),
         "inputs_sha256": files_hash(inputs), "outputs_sha256": files_hash(outputs),
         "sheets": list(sheets), "sheet_count": len(sheets),
         "automated_corrections": {"count": len(cleanup_log), "reversible_by": "rebuild with --no-cleanup",
                                   "log": cleanup_log},
         **extra}
    path.write_text(json.dumps(m, indent=1))
    return m
