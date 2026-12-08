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


def stale_owner(e, bb, bx, by):
    """True for owner entities that rev 8 replaces (our copy only; the owner DWG is never modified):
    both old stairs (S and N), all window symbols and the N emergency door.  bb = bbox in sheet coords."""
    t = e.dxftype()
    if t == "DIMENSION":
        return False
    if t == "INSERT":
        n = e.dxf.name
        if "JENDELA" in n:
            return True
        if "PINTU" in n and abs(e.dxf.insert.x - bx - 17250) < 100:
            return True
    x0, x1, y0, y1 = bb.extmin.x - bx, bb.extmax.x - bx, bb.extmin.y - by, bb.extmax.y - by
    if x0 >= 17405 and y0 >= 6000 and y1 <= 15300:                 # tangga Utara (di luar dinding)
        return True
    if -1100 <= x0 <= 0 and x1 <= 60 and y0 >= 2300 and y1 <= 15300:   # tangga Selatan lama
        return True
    return False


def drop_stale(ents, container, bx, by):
    keep = []
    for e in list(ents):
        try:
            bb = bbox.extents([e])
        except Exception:
            keep.append(e)
            continue
        if bb.has_data and stale_owner(e, bb, bx, by):
            container.delete_entity(e)
        else:
            keep.append(e)
    return keep


def fix_owner_dims(s: Sheet, idx: int, ents):
    """Owner dimensions of the removed stairs are deleted; Lt2 chain east of the building returns to the Lt1 x."""
    from ezdxf.math import Vec3
    ox = s.p(0, 0)[0]
    gone = []
    for e in ents:
        if e.dxftype() != "DIMENSION":
            continue
        m = round(e.get_measurement())
        xs = [e.dxf.defpoint2.x - ox, e.dxf.defpoint3.x - ox]
        if idx == 1 and ((min(xs) < -900 and max(xs) <= 100) or (min(xs) >= 17390 and m in (1000, 1500, 3300))):
            gone.append(e)
        elif idx == 1 and e.dxf.defpoint.x - ox >= 19000:
            d = e.dxf.defpoint
            e.dxf.defpoint = Vec3(d.x - 2209, d.y, d.z)
            rerender_dim(e, 1)
    for e in gone:
        s.model.delete_entity(e)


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
        new = drop_stale(new, msp, bx, by)
        for e in new:
            if e.dxftype() == "DIMENSION":
                e.dxf.dimstyle = "ICS"
                e.discard_xdata("ACAD")
                rerender_dim(e, 1)
        fix_owner_dims(s, idx, new)
        new = [e for e in new if e.is_alive]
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


def stair_plan(s: Sheet, floor: int):
    """Tangga darurat Selatan (rev 8, satu-satunya): 2 flight x 14 tanjakan 175, antrede 270, bordes tengah 1000,
    bordes Lt2 di depan pintu D01. Lt1: flight 1 solid, sisanya di atas (garis putus); Lt2: seluruhnya solid."""
    from pkscad import model as M
    from pkscad.views import View
    st = M.STAIRS["S"]
    x0, x1 = st["x"]
    up = "A-STAIR" if floor == 2 else "A-ROOF"
    f1, f2, land, bor = st["f1"], st["f2"], st["land"], st["bordes"]
    s.rect(x0, f1[0], x1, f1[1], "A-STAIR")
    for i in range(1, M.N_RISER - 1):
        s.line((x0, f1[0] + i * M.TREAD), (x1, f1[0] + i * M.TREAD), "A-STAIR")
    s.rect(x0, land[0], x1, land[1], up)
    s.rect(x0, f2[0], x1, f2[1], up)
    for i in range(1, M.N_RISER - 1):
        s.line((x0, f2[0] + i * M.TREAD), (x1, f2[0] + i * M.TREAD), up)
    s.rect(x0, bor[0], x1, bor[1], up)
    s.line((st["rail_x"], f1[0]), (st["rail_x"], bor[1]), "A-STAIR")
    xc = (x0 + x1) / 2
    s.arrow((xc, f1[0] + 150), (xc, f1[1] - 150), "A-STAIR", size=250)
    if floor == 2:
        s.arrow((xc, f2[0] + 150), (xc, f2[1] - 150), "A-STAIR", size=250)
    s.text("NAIK" if floor == 1 else "TURUN", xc, f1[0] - 300, h=200)
    s.text("TANGGA DARURAT", st["rail_x"] - 2400, (f1[0] + bor[1]) / 2, h=200, rot=90)
    v = View(s, 0, 0)
    ys = [f1[0], f1[1], land[1], f2[1], bor[1]]
    for a, b in zip(ys, ys[1:]):
        v.dim((x0, a), (x0, b), -1500, vertical=True)
    v.dim((x0, bor[1]), (x1, bor[1]), 500)


def lt1_extra(s: Sheet):
    callouts(s)
    stair_plan(s, 1)
    s.text("AREA LUAR - RUANG LAIN", 2900, -3300, h=250)
    s.text("(BUKAN LINGKUP)", 2900, -3800, h=250)


def lt2_extra(s: Sheet):
    from pkscad import model as M
    callouts(s)
    stair_plan(s, 2)
    for wall, a, c, kind in M.OPENINGS:
        m = (a + c) / 2
        if kind.startswith("W"):                     # W01: kusen di atas dinding, tag di luar (U) / dalam (S, B)
            if wall == "N":
                s.rect(17250, a, 17400, c, "A-WIND")
                s.line((17325, a), (17325, c), "A-WIND")
                s.text(kind, 17690, m, h=180, layer="A-SYMB")
            elif wall == "S":
                s.rect(50, a, 200, c, "A-WIND")
                s.line((125, a), (125, c), "A-WIND")
                s.text(kind, 480, m, h=180, layer="A-SYMB")
            else:
                s.rect(a, 15154, c, 15304, "A-WIND")
                s.line((a, 15229), (c, 15229), "A-WIND")
                s.text(kind, m, 14850, h=180, layer="A-SYMB")
            continue
        pos = {"S": (900, m), "R1": (m, -350), "R2": (m, -350)}[wall]
        s.circle(pos[0], pos[1], 330, "A-SYMB")
        s.text(kind, pos[0], pos[1], h=180, layer="A-SYMB")
    s.text("VOID", 5262, -1000, h=200, rot=90)
    s.text("(atap transparan)", 5562, -1400, h=180, rot=90)
