"""Delivery-readiness facts that need a native CAD application to fully verify (NAT-001), gathered as far as this
environment honestly can. Nothing here passes NAT-001: every item states the method that produced it.

- plot_styles: CTB/STB style sheet and plotter config referenced by each layout (read from the DXF; the files and
  the actual plot are NOT checked: needs AutoCAD/BricsCAD).
- fonts: text styles using SHX fonts (rendered only by native CAD) vs TrueType fonts.
- xrefs: external references (also PAR-004).
- dwg_roundtrip: the delivered DWG converted back to DXF with cadcraft-cli and compared with the DXF (layouts,
  layers, entity counts per layout). Automated, open-source; NOT a native DWG validation.
"""
from __future__ import annotations

import shutil
import subprocess
import tempfile
from collections import Counter
from pathlib import Path


def plot_styles(doc) -> dict:
    out = {}
    for lay in doc.layouts:
        if lay.name == "Model":
            continue
        d = lay.dxf_layout.dxf
        out[lay.name] = {"style_sheet": d.get("current_style_sheet") or None,
                         "plotter": d.get("plot_configuration_file") or None}
    sheets = sorted({v["style_sheet"] for v in out.values() if v["style_sheet"]})
    return {"layouts": out, "style_sheets": sheets,
            "status": "NOT_CHECKED (style sheet files and native plot need AutoCAD/BricsCAD)"
                      + ("" if sheets else "; no CTB/STB assigned: native plot uses the plotter default")}


def fonts(doc) -> dict:
    shx = sorted({s.dxf.font for s in doc.styles if str(s.dxf.font).lower().endswith(".shx")
                  or "." not in str(s.dxf.font)})
    return {"shx_or_bare": shx, "status": "NOT_CHECKED (SHX glyphs render only in native CAD)" if shx
            else "no SHX fonts referenced (TrueType only; TXT-006 checks substitution)"}


def xrefs(doc) -> list[str]:
    return sorted(b.name for b in doc.blocks if b.block.dxf.flags & 4)


def _summary(doc) -> dict:
    return {"layouts": sorted(lay.name for lay in doc.layouts),
            "layers": sorted(ly.dxf.name for ly in doc.layers),
            "entities": {lay.name: len(lay) for lay in doc.layouts}}


def dwg_roundtrip(dxf_doc, dwg: Path) -> dict:
    m = "automated (cadcraft-cli DWG->DXF + ezdxf); not native CAD"
    if not dwg.is_file():
        return {"status": "NOT_CHECKED", "method": m, "note": f"{dwg.name} not present"}
    if not shutil.which("cadcraft-cli"):
        return {"status": "NOT_CHECKED", "method": m, "note": "cadcraft-cli not on PATH"}
    import ezdxf
    with tempfile.TemporaryDirectory() as td:
        back = Path(td) / "back.dxf"
        r = subprocess.run(["cadcraft-cli", "convert", str(dwg), str(back)], capture_output=True, text=True,
                           timeout=600)
        if r.returncode != 0 or not back.is_file():
            return {"status": "FAIL", "method": m, "note": f"DWG could not be read back: {r.stderr.strip()[:200]}"}
        try:
            got = _summary(ezdxf.readfile(back))
        except Exception as ex:  # noqa: BLE001
            return {"status": "FAIL", "method": m, "note": f"read-back DXF unreadable: {ex}"}
    want = _summary(dxf_doc)
    diffs = []
    if set(want["layouts"]) != set(got["layouts"]):
        diffs.append(f"layouts differ: missing {sorted(set(want['layouts']) - set(got['layouts']))[:5]}")
    miss = sorted(set(want["layers"]) - set(got["layers"]))
    if miss:
        diffs.append(f"{len(miss)} layers lost: {miss[:5]}")
    ent = Counter()
    for k, n in want["entities"].items():
        if got["entities"].get(k, 0) < n:
            ent[k] = n - got["entities"].get(k, 0)
    if ent:
        diffs.append(f"entities lost in {len(ent)} layouts: {dict(ent.most_common(5))}")
    return {"status": "FAIL" if diffs else "PASS", "method": m, "note": "; ".join(diffs) or
            f"{len(want['layouts'])} layouts, {len(want['layers'])} layers, entity counts preserved",
            "dxf": {"layouts": len(want["layouts"]), "entities": sum(want["entities"].values())},
            "dwg_readback": {"layouts": len(got["layouts"]), "entities": sum(got["entities"].values())}}


def run(doc, dxf: Path) -> dict:
    return {"plot_styles": plot_styles(doc), "fonts": fonts(doc), "xrefs": xrefs(doc),
            "dwg_roundtrip": dwg_roundtrip(doc, dxf.with_suffix(".dwg")),
            "native_cad": "NOT_CHECKED: no AutoCAD/BricsCAD here (NAT-001 needs a signed human disposition)"}
