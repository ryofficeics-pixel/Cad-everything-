"""Re-sheet an owner's DWG/DXF floor plans onto A3 1:100 sheets with grid, levels and notes.

Owner geometry (walls, columns, stairs, doors, cars, dimensions) is copied unchanged; only the
room labels are replaced so the levels follow the spec.

Usage: python -m pkscad.rework specs/gudang2_pks.yaml output/
Needs: cadcraft-cli on PATH when the source is .dwg (converted to DXF first).
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

import ezdxf
import yaml
from ezdxf import bbox
from ezdxf.addons import Importer
from ezdxf.enums import TextEntityAlignment as TA
from ezdxf.math import Matrix44

from pkscad.paper import A3W, A3H, Sheet

A3 = (A3W, A3H)

SHEET_DX = 60000


def load_source(path: Path) -> ezdxf.document.Drawing:
    if path.suffix.lower() == ".dwg":
        tmp = Path(tempfile.mkdtemp()) / (path.stem + ".dxf")
        subprocess.run(["cadcraft-cli", "convert", str(path), str(tmp)], check=True,
                       stdout=subprocess.DEVNULL)
        path = tmp
    return ezdxf.readfile(path)


def pick(src, region, skip_layers, skip_texts):
    x0, y0, x1, y1 = region
    out = []
    for e in src.modelspace():
        if e.dxf.layer in skip_layers or e.dxftype() in ("IMAGE", "WIPEOUT"):
            continue
        if e.dxftype() == "MTEXT" and any(t in e.plain_text() for t in skip_texts):
            continue
        b = bbox.extents([e])
        if b.has_data and x0 <= b.extmin.x and b.extmax.x <= x1 and y0 <= b.extmin.y and b.extmax.y <= y1:
            out.append(e)
    return out


def rerender_dim(dim, dimscale):
    """DWG->DXF conversion can drop the dimension geometry block: rebuild it at sheet scale."""
    import math
    if dim.dxf.dimtype & 0x0F == 1:          # aligned -> rotated, snapped to 0/90 deg
        a, b = dim.dxf.defpoint2, dim.dxf.defpoint3
        ang = math.degrees(math.atan2(b.y - a.y, b.x - a.x))
        dim.dxf.angle = round(ang / 90) * 90 % 180
        dim.dxf.dimtype = dim.dxf.dimtype & ~0x0F
    try:
        ov = dim.override()
        ov.set_dxf_attrib("dimscale", dimscale) if hasattr(ov, "set_dxf_attrib") else ov.update({"dimscale": dimscale})
        ov.commit()
        dim.render()
    except Exception as exc:  # keep going; a missing dim is reported, not fatal
        print(f"warning: dimension {dim.dxf.handle} not rendered: {exc}", file=sys.stderr)


def grid_bubbles(s: Sheet, g, ext=(5000, 4200)):
    """x-axis bubbles above the plan, y-axis bubbles left of it (clear of owner dims)."""
    xs, ys = g["x"]["pos"], g["y"]["pos"]
    r = 400
    for lab, x in zip(g["x"]["labels"], xs):
        y = ys[-1] + ext[1]
        s.line((x, y - r), (x, ys[0]), "A-GRID")
        s.circle(x, y, r, "A-GRID")
        s.text(lab, x, y, h=350, layer="A-GRID")
    for lab, y in zip(g["y"]["labels"], ys):
        x = xs[0] - ext[0]
        s.line((x + r, y), (xs[-1], y), "A-GRID")
        s.circle(x, y, r, "A-GRID")
        s.text(lab, x, y, h=350, layer="A-GRID")


def north_arrow(s: Sheet, x, y, angle_deg):
    import math
    a = math.radians(angle_deg)

    def rot(px, py):
        return (x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a))
    s.circle(x, y, 700, "A-TEXT")
    s.poly([rot(0, 700), rot(-250, -400), rot(0, -150), rot(250, -400)], "A-TEXT")
    tx, ty = rot(0, 1100)
    s.text("U", tx, ty, h=350)


def owner_plan(spec: dict, root: Path, idx: int, extra=None):
    """Sheet function: owner's DWG plan (region of sheet idx) at 1:1 in model space + grid, labels, title."""
    sh = spec["sheets"][idx]

    def draw(s: Sheet):
        if "doc" not in _SRC:
            _SRC["doc"] = load_source(root / spec["source"])
        src = _SRC["doc"]
        msp = s.model
        before = set(e.dxf.handle for e in msp)
        imp = Importer(src, s.doc)
        imp.import_entities(pick(src, sh["region"], set(spec["skip_layers"]), spec["skip_texts"]), msp)
        imp.finalize()
        gx, gy = sh["origin"]
        bx, by = s.p(0, 0)
        m = Matrix44.translate(bx - gx, by - gy, 0)
        new = [e for e in msp if e.dxf.handle not in before]
        for e in new:
            e.transform(m)
            if e.dxftype() == "DIMENSION":
                rerender_dim(e, spec.get("dimscale", 25))
        b = bbox.extents(new)
        s.cur.grow(b.extmin.x, b.extmin.y)
        s.cur.grow(b.extmax.x, b.extmax.y)
        grid_bubbles(s, spec["grid"])
        for lab in sh.get("labels", []):
            for k, line in enumerate(lab["lines"]):
                s.text(line, lab["at"][0], lab["at"][1] - k * lab.get("h", 300) * 1.6,
                       h=lab.get("h", 300) * (1.25 if k == 0 else 1.0))
        north_arrow(s, *sh["north_at"], spec["north_angle"])
        if extra:
            extra(s)
        fx0, fy0 = sh["frame"]
        from pkscad.views import view_title
        view_title(s, fx0 + (A3[0] - 9000) / 2, fy0 + 2300, sh["title"], "1 : 100", w=8000)
    return draw


_SRC: dict = {}
