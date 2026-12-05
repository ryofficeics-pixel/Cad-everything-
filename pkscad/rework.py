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
        import shutil
        if not shutil.which("cadcraft-cli"):
            raise SystemExit(f"ERROR: owner source {path.name} is DWG and cadcraft-cli is not on PATH "
                             "(tools/install.sh builds the pinned version); cannot convert DWG->DXF")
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
        ov.update({"dimscale": dimscale, "dimtxt": 250, "dimasz": 250, "dimtsz": 125, "dimexo": 100,
                   "dimexe": 150, "dimgap": 100, "dimtad": 1, "dimtxsty": "ISO", "dimtih": 0, "dimtoh": 0})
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


def fix_owner_dims(s: Sheet, idx: int, ents):
    """Owner dimensions that collide with the new stairs (our copy only; the owner DWG is not touched)."""
    from ezdxf.math import Vec3
    from pkscad import model as M
    x0n, x1n = M.STAIRS["N"]["x"]
    ox = s.p(0, 0)[0]
    for e in ents:
        if e.dxftype() != "DIMENSION" or abs(e.dxf.get("angle", 0) % 180 - 90) > 1:
            continue
        lx = e.dxf.defpoint.x - ox                       # dimension line x in plan coordinates
        if idx == 0 and lx > x0n - 200:                  # Lt1: east chain runs over stair N -> same x as Lt2
            d = e.dxf.defpoint
            e.dxf.defpoint = Vec3(d.x + 2209, d.y, d.z)
            rerender_dim(e, 1)
        elif idx == 1 and abs(e.get_measurement() - 1000) < 2 and x1n < lx < x1n + 1500:
            ov = e.override()                            # landing "1000": text left of its dimension line, between
            p = e.dxf.defpoint3                          # the ticks (below would sit on the collinear 3300 dim)
            ov.set_location((e.dxf.defpoint.x - 230, (e.dxf.defpoint2.y + p.y) / 2), leader=False)
            ov.render()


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
                e.dxf.dimstyle = "ICS"
                e.discard_xdata("ACAD")
                rerender_dim(e, 1)
        fix_owner_dims(s, idx, new)
        b = bbox.extents(new)
        s.cur.grow(b.extmin.x, b.extmin.y)
        s.cur.grow(b.extmax.x, b.extmax.y)
        grid_bubbles(s, spec["grid"])
        for lab in sh.get("labels", []):
            for k, line in enumerate(lab["lines"]):
                s.text(line, lab["at"][0], lab["at"][1] - k * lab.get("h", 300) * 1.75,
                       h=lab.get("h", 300) * (1.25 if k == 0 else 1.0))
        north_arrow(s, *sh["north_at"], spec["north_angle"])
        if extra:
            extra(s)
        fx0, fy0 = sh["frame"]
        from pkscad.views import view_title
        view_title(s, 2300, fy0 + 2300, sh["title"], "1 : 100", w=8000)
    return draw


_SRC: dict = {}

L_ = TA.MIDDLE_LEFT


def section_mark(s: Sheet, x, y, letter, ref, direction):
    """Section end symbol: circle (letter / sheet), arrow toward the viewing direction (dx, dy).
    r = 520: the 7 mm wide sheet ref (h 1.8 mm) at y-200 needs a chord >= 7.4 mm (HVA-005 clearance)."""
    r = 520
    dx, dy = direction
    s.circle(x, y, r, "A-SYMB")
    s.line((x - r, y), (x + r, y), "A-SYMB")
    s.text(letter, x, y + 210, h=250, layer="A-SYMB")
    s.text(ref, x, y - 200, h=180, layer="A-SYMB")
    tip = (x + dx * (r + 450), y + dy * (r + 450))
    b1 = (x + dx * r - dy * 300, y + dy * r + dx * 300)
    b2 = (x + dx * r + dy * 300, y + dy * r - dx * 300)
    s.poly([tip, b1, b2], "A-SYMB", closed=True)
    s.hatch([tip, b1, b2], "SOLID", "A-SYMB")


def callouts(s: Sheet):
    # potongan A-A: memotong y=9300, pandang ke Barat (atas)
    for x in (-3500, 23700):                    # west mark clear of the grid B bubble
        s.line((x - 700 if x > 0 else x + 700, 9300), (x + 1500 if x < 0 else x - 1500, 9300), "V-CUT", )
        section_mark(s, x, 9300 + 0, "A", "A-301", (0, 1))
    # potongan B-B: x=8650, pandang ke Utara (kanan)
    for y in (-6000, 19300):                    # south mark clear of the owner's 2800 dimension
        s.line((8650, y + 550 if y < 0 else y - 700), (8650, y + 1000 if y < 0 else y - 1500), "V-CUT")
        section_mark(s, 8650, y, "B", "A-302", (1, 0))
    # tampak
    for (x, y), ref, d in (((14350, 19300), "A-201", (0, -1)), ((14350, -2600), "A-202", (0, 1)),
                           ((23700, 7500), "A-203", (-1, 0)), ((-5000, 7500), "A-204", (1, 0))):
        r = 450
        s.circle(x, y, r, "A-SYMB")
        s.text(ref, x, y, h=180, layer="A-SYMB")
        tip = (x + d[0] * (r + 400), y + d[1] * (r + 400))       # arrow outside the circle: ref text stays clear
        s.poly([tip, (x + d[0] * r - d[1] * 300, y + d[1] * r + d[0] * 300),
                (x + d[0] * r + d[1] * 300, y + d[1] * r - d[0] * 300)], "A-SYMB", closed=True)


def lt1_extra(s: Sheet):
    from pkscad import model as M
    callouts(s)
    for st in M.STAIRS.values():
        x0, x1 = st["x"]
        for i in range(M.N_RISER + 1):
            y = st["f1"][0] + i * M.TREAD
            s.line((x0, y), (x1, y), "A-STAIR")
        y0, y1 = st["f1"]
        s.rect(x0, y0, x1, y1, "A-STAIR")
        s.rect(x0, st["land"][0], x1, st["land"][1], "A-ROOF")      # bordes di atas (garis putus)
        xc = (x0 + x1) / 2
        s.arrow((xc, y0 + 150), (xc, y1 - 150), "A-STAIR", size=250)
        s.text("NAIK", xc, y0 - 300, h=200)
    s.text("AREA LUAR - RUANG LAIN", 2900, -3300, h=250)
    s.text("(BUKAN LINGKUP)", 2900, -3800, h=250)


def lt2_extra(s: Sheet):
    from pkscad import model as M
    callouts(s)
    for wall, a, c, kind in M.OPENINGS:
        m = (a + c) / 2
        pos = {"S": (900, m), "N": (16200, m), "W": (m, 14100), "R1N": (4000, m),
               "R1": (m, -350), "R2": (m, -350)}[wall]
        if kind.startswith("W"):
            s.rect(pos[0] - 420, pos[1] - 180, pos[0] + 420, pos[1] + 180, "A-SYMB")
        else:
            s.circle(pos[0], pos[1], 330, "A-SYMB")
        s.text(kind, pos[0], pos[1], h=180, layer="A-SYMB")
    for wall, a, c in M.NEW_OPENINGS:          # usulan tambahan: kusen digambar di atas dinding
        if wall == "W":
            s.rect(a, 15154, c, 15304, "A-WIND")
            s.line((a, 15229), (c, 15229), "A-WIND")
        else:
            s.rect(17250, a, 17400, c, "A-WIND")
            s.line((17325, a), (17325, c), "A-WIND")
    s.text("VOID", 5262, -1000, h=200, rot=90)
    s.text("(atap transparan)", 5562, -1400, h=180, rot=90)

