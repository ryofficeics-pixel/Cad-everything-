"""Generate DXF floor plans (Lt1 parkir, Lt2 ruang serbaguna) from a YAML spec.

Usage: python -m pkscad.plans specs/pks_semarang_add1.yaml output/
Writes <out>/denah.dxf (both sheets, A3 frames at 1:100 in model space, units mm).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import ezdxf
import yaml
from ezdxf.enums import TextEntityAlignment as TA

SCALE = 100                      # 1:100
A3 = (420 * SCALE, 297 * SCALE)  # model units (mm)
TXT = 2.5 * SCALE                # 2.5 mm on paper
SHEET_DX = 50000                 # offset of sheet 2 in model space

LAYERS = {
    "A-GRID": (1, "CENTER"), "S-COLS": (7, "CONTINUOUS"), "A-WALL": (7, "CONTINUOUS"),
    "A-WIND": (4, "CONTINUOUS"), "A-DOOR": (3, "CONTINUOUS"), "A-STAIR": (6, "CONTINUOUS"),
    "A-PARK": (2, "CONTINUOUS"), "A-ROOF": (8, "DASHED"), "A-DIMS": (5, "CONTINUOUS"),
    "A-TEXT": (7, "CONTINUOUS"), "A-FRAME": (7, "CONTINUOUS"),
}


class Sheet:
    def __init__(self, msp, ox: float):
        self.msp, self.ox = msp, ox

    def p(self, x, y):
        return (x + self.ox, y)

    def line(self, a, b, layer, **kw):
        self.msp.add_line(self.p(*a), self.p(*b), dxfattribs={"layer": layer, **kw})

    def poly(self, pts, layer, closed=True, **kw):
        self.msp.add_lwpolyline([self.p(*q) for q in pts], close=closed,
                                dxfattribs={"layer": layer, **kw})

    def rect(self, x0, y0, x1, y1, layer, **kw):
        if layer == "A-ROOF":          # LINEs so the dashed linetype plots in every viewer
            pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
            for a, b in zip(pts, pts[1:]):
                self.line(a, b, layer)
            return
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], layer, **kw)

    def solid_rect(self, x0, y0, x1, y1, layer):
        self.rect(x0, y0, x1, y1, layer)
        h = self.msp.add_hatch(color=256, dxfattribs={"layer": layer})
        h.paths.add_polyline_path([self.p(x0, y0), self.p(x1, y0), self.p(x1, y1), self.p(x0, y1)])

    def text(self, s, x, y, h=TXT, layer="A-TEXT", align=TA.MIDDLE_CENTER, rot=0):
        s = s.replace("Ø", "ϕ").replace("ø", "ϕ")   # renderer fills Ø holes; ϕ is safe
        t = self.msp.add_text(s, height=h, rotation=rot, dxfattribs={"layer": layer, "style": "PKS"})
        t.set_placement(self.p(x, y), align=align)

    def circle(self, x, y, r, layer):
        self.msp.add_circle(self.p(x, y), r, dxfattribs={"layer": layer})

    def arc(self, x, y, r, a0, a1, layer):
        self.msp.add_arc(self.p(x, y), r, a0, a1, dxfattribs={"layer": layer})

    def dim(self, a, b, base, angle=0):
        d = self.msp.add_linear_dim(base=self.p(*base), p1=self.p(*a), p2=self.p(*b), angle=angle,
                                    dimstyle="PKS100", dxfattribs={"layer": "A-DIMS"})
        d.render()

    def arrow(self, a, b, layer, size=300):
        self.line(a, b, layer)
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        for s in (+1, -1):
            q = (b[0] - size * math.cos(ang + s * 0.4), b[1] - size * math.sin(ang + s * 0.4))
            self.line(b, q, layer)


def setup(doc):
    doc.units = ezdxf.units.MM
    doc.header["$LTSCALE"] = 4
    doc.header["$PSLTSCALE"] = 1
    doc.styles.new("PKS", dxfattribs={"font": "DejaVuSans.ttf"})
    for name, (color, lt) in LAYERS.items():
        doc.layers.add(name, color=color, linetype=lt)
    doc.dimstyles.new("PKS100", dxfattribs={
        "dimtxt": TXT, "dimtsz": 120, "dimasz": 120, "dimexo": 150, "dimexe": 150,
        "dimgap": 80, "dimdec": 0, "dimtad": 1, "dimtxsty": "PKS", "dimclrd": 5, "dimclre": 5,
        "dimclrt": 7, "dimtih": 0, "dimtoh": 0,
    })


# ---------------------------------------------------------------- common parts

def draw_grid(s: Sheet, g):
    xs, ys = g["x"]["pos"], g["y"]["pos"]
    ext, r = 2500, 400
    for lab, x in zip(g["x"]["labels"], xs):
        s.line((x, ys[0] - ext), (x, ys[-1] + 700), "A-GRID")
        s.circle(x, ys[0] - ext - r, r, "A-GRID")
        s.text(lab, x, ys[0] - ext - r, h=350, layer="A-GRID")
    for lab, y in zip(g["y"]["labels"], ys):
        s.line((xs[0] - ext, y), (xs[-1] + 700, y), "A-GRID")
        s.circle(xs[0] - ext - r, y, r, "A-GRID")
        s.text(lab, xs[0] - ext - r, y, h=350, layer="A-GRID")


def draw_dims(s: Sheet, g, east_x):
    xs, ys = g["x"]["pos"], g["y"]["pos"]
    top = ys[-1]
    for a, b in zip(xs, xs[1:]):
        s.dim((a, top), (b, top), (0, top + 1200))
    s.dim((xs[0], top), (xs[-1], top), (0, top + 2000))
    for a, b in zip(ys, ys[1:]):
        s.dim((east_x, a), (east_x, b), (east_x + 1200, 0), angle=90)
    s.dim((east_x, ys[0]), (east_x, ys[-1]), (east_x + 2000, 0), angle=90)


def draw_columns(s: Sheet, g, c, rotate_on_y_walls=True):
    xs, ys = g["x"]["pos"], g["y"]["pos"]
    for x in xs:
        for y in ys:
            b, h = c["b"], c["h"]
            if rotate_on_y_walls and x in (xs[0], xs[-1]) and y not in (ys[0], ys[-1]):
                b, h = h, b            # long side along the wall
            if b != h and y in (ys[0], ys[-1]):
                b, h = max(b, h), min(b, h)
            s.solid_rect(x - b / 2, y - h / 2, x + b / 2, y + h / 2, "S-COLS")


def stair_geom(sp, g, south: bool):
    """Return dict of rectangles for one U-stair outside the east wall."""
    x_wall = g["x"]["pos"][-1] + 175 + 25         # outer face of Lt1 column + gap
    w, gap, tr, n, land = sp["width"], sp["gap"], sp["tread"], sp["risers_per_flight"], sp["landing"]
    run = (n - 1) * tr
    xi0, xi1 = x_wall, x_wall + w                  # inner flight (next to wall), arrives Lt2
    xo0, xo1 = xi1 + gap, xi1 + gap + w            # outer flight, starts at ground
    y_mid0 = 300                                   # mid landing at the building end
    y_f0, y_f1 = y_mid0 + land, y_mid0 + land + run
    y_top1 = y_f1 + land
    geo = {"mid": (xi0, y_mid0, xo1, y_f0), "fi": (xi0, y_f0, xi1, y_f1), "fo": (xo0, y_f0, xo1, y_f1),
           "top": (xi0, y_f1, xi1, y_top1), "door_y": (y_f1 + y_top1) / 2, "x_wall": x_wall,
           "n": n, "tr": tr}
    if not south:                                  # mirror about building mid-height
        ymax = g["y"]["pos"][-1]
        for k in ("mid", "fi", "fo", "top"):
            x0, y0, x1, y1 = geo[k]
            geo[k] = (x0, ymax - y1, x1, ymax - y0)
        geo["door_y"] = ymax - geo["door_y"]
        geo["sgn"] = -1
    else:
        geo["sgn"] = 1
    return geo


def draw_stair(s: Sheet, geo, floor: int):
    L = "A-STAIR"
    for k in ("mid", "fi", "fo", "top"):
        s.rect(*geo[k], L)
    for k in ("fi", "fo"):
        x0, y0, x1, y1 = geo[k]
        for i in range(1, geo["n"] - 1):
            y = y0 + i * geo["tr"]
            s.line((x0, y), (x1, y), L)
    # walking line: up outer flight towards mid landing, then inner flight to top landing
    fo, fi, mid = geo["fo"], geo["fi"], geo["mid"]
    cxo, cxi = (fo[0] + fo[2]) / 2, (fi[0] + fi[2]) / 2
    sgn = geo["sgn"]
    yo_start = fo[3] if sgn > 0 else fo[1]
    ymid = (mid[1] + mid[3]) / 2
    yi_end = fi[3] if sgn > 0 else fi[1]
    s.line((cxo, yo_start), (cxo, ymid), L)
    s.line((cxo, ymid), (cxi, ymid), L)
    s.arrow((cxi, ymid), (cxi, yi_end), L, size=250)
    s.circle(cxo, yo_start - sgn * 150, 80, L)
    label = "NAIK" if floor == 1 else "TURUN"
    s.text(label, cxo, yo_start + sgn * 350, h=200)
    s.text("TANGGA DARURAT", fo[2] + 450, (fo[1] + fo[3]) / 2, h=200, rot=90)


def draw_north(s: Sheet, x, y):
    s.circle(x, y, 700, "A-TEXT")
    s.poly([(x, y + 700), (x - 250, y - 400), (x, y - 150), (x + 250, y - 400)], "A-TEXT")
    s.text("U", x, y + 1050, h=350)


def draw_frame(s: Sheet, p, title, sheet_no, notes, x0, y0):
    w, h = A3
    s.rect(x0, y0, x0 + w, y0 + h, "A-FRAME")
    m = 10 * SCALE
    s.rect(x0 + 2 * m, y0 + m / 2, x0 + w - m / 2, y0 + h - m / 2, "A-FRAME", const_width=50)
    tbx0, tbx1 = x0 + w - m / 2 - 8500, x0 + w - m / 2
    yb, yt = y0 + m / 2, y0 + h - m / 2
    s.line((tbx0, yb), (tbx0, yt), "A-FRAME")
    rows = [
        (yt - 2200, [("PROYEK", 180), (p["name"], 230)]),
        (yt - 3800, [("PEMILIK", 180), (p["owner"], 230)]),
        (yb + 13300, [("CATATAN", 200)] + [(n, 170) for n in notes]),
        (yb + 7500, [("JUDUL GAMBAR", 180), (title, 400)]),
        (yb + 5000, [("SKALA / KERTAS", 180), ("1 : 100  /  A3", 300)]),
        (yb + 3200, [("TANGGAL", 180), (p["date"], 250)]),
        (yb + 1900, [("NO. GAMBAR", 180), (sheet_no, 350)]),
    ]
    for ytop, items in rows:
        s.line((tbx0, ytop), (tbx1, ytop), "A-FRAME")
        yy = ytop - 350
        for txt, hh in items:
            s.text(txt, tbx0 + 250, yy, h=hh, align=TA.TOP_LEFT)
            yy -= hh * 1.75
    s.text(p["status"], tbx1 - 250, yb + 400, h=200, align=TA.BOTTOM_RIGHT)
    if p.get("logo"):                      # company logo in the top slot of the title block
        logo = Path(p["logo"])
        w_img, h_img = p.get("logo_px", (2688, 694))
        lw = 5800
        lh = lw * h_img / w_img
        doc = s.msp.doc
        doc.set_raster_variables(frame=0)
        idef = doc.add_image_def(filename=logo.name, size_in_pixel=(w_img, h_img))  # beside the DXF
        s.msp.add_image(idef, insert=s.p((tbx0 + tbx1 - lw) / 2, yt - 900 - lh / 2), size_in_units=(lw, lh),
                        dxfattribs={"layer": "A-FRAME"})
    if p.get("contractor"):
        s.text(p["contractor"], (tbx0 + tbx1) / 2, yt - 1950, h=180)
    s.text("Ref: " + p["ref"], tbx0 + 250, yt - 5000, h=170, align=TA.TOP_LEFT)


# ---------------------------------------------------------------- floors

def floor1(s: Sheet, spec):
    g, pk = spec["grid"], spec["parking"]
    xs, ys = g["x"]["pos"], g["y"]["pos"]
    draw_grid(s, g)
    # outline of building (slab edge above, dashed)
    c = spec["columns"]["lt1"]["b"] / 2
    s.rect(xs[0] - c, ys[0] - c, xs[-1] + c, ys[-1] + c, "A-ROOF")
    draw_columns(s, g, spec["columns"]["lt1"], rotate_on_y_walls=False)
    # parking stalls, two rows facing the central aisle
    sw, sl, sb = pk["stall_w"], pk["stall_l"], pk["setback"]
    n = int((xs[-1] - xs[0]) // sw)
    rows = [(ys[0] + sb, ys[0] + sb + sl), (ys[-1] - sb - sl, ys[-1] - sb)]
    k = 1
    for y0, y1 in rows:
        for i in range(n):
            x0 = xs[0] + i * sw
            s.rect(x0, y0, x0 + sw, y1, "A-PARK")
            s.text(f"P{k}", x0 + sw / 2, (y0 + y1) / 2, h=300)
            k += 1
    aisle0, aisle1 = rows[0][1], rows[1][0]
    ymid = (aisle0 + aisle1) / 2
    s.text(f"JALUR SIRKULASI  {aisle1 - aisle0:.0f}", (xs[0] + xs[-1]) / 2, ymid + 600, h=250)
    s.arrow((xs[-1] - 3000, ymid), (xs[0] + 2000, ymid), "A-PARK")
    s.arrow((xs[0] - 2000, ymid - 300), (xs[0] + 500, ymid - 300), "A-PARK")
    s.text("MASUK / KELUAR", xs[0] - 1200, ymid + 300, h=220)
    s.text(f"{k - 1} SRP @ {sw}x{sl}", (xs[0] + xs[-1]) / 2, ymid - 700, h=220)
    s.text("AREA PARKIR  ±0.00  (ASPAL)", (xs[0] + xs[-1]) / 2, ymid - 1300, h=250)
    for south in (True, False):
        draw_stair(s, stair_geom(spec["stairs"], g, south), 1)
    draw_dims(s, g, east_x=xs[-1] + 3400)


def floor2(s: Sheet, spec):
    g, w = spec["grid"], spec["walls_lt2"]
    xs, ys = g["x"]["pos"], g["y"]["pos"]
    t = w["thk"] / 2
    draw_grid(s, g)
    sp = spec["stairs"]
    geos = [stair_geom(sp, g, south) for south in (True, False)]
    # wall outline with openings: windows (gaps drawn with 3 lines) and doors on east wall
    s.rect(xs[0] - t, ys[0] - t, xs[-1] + t, ys[-1] + t, "A-WALL")
    s.rect(xs[0] + t, ys[0] + t, xs[-1] - t, ys[-1] - t, "A-WALL")
    win = spec["windows_lt2"]
    ww = win["width"]
    for item in win["items"]:
        for a in item["at"]:
            if item["side"] in ("north", "south"):
                y = ys[-1] if item["side"] == "north" else ys[0]
                s.rect(a - ww / 2, y - t, a + ww / 2, y + t, "A-WIND")
                s.line((a - ww / 2, y), (a + ww / 2, y), "A-WIND")
            else:
                x = xs[0] if item["side"] == "west" else xs[-1]
                s.rect(x - t, a - ww / 2, x + t, a + ww / 2, "A-WIND")
                s.line((x, a - ww / 2), (x, a + ww / 2), "A-WIND")
    dw = sp["door_w"]
    for geo in geos:
        y = geo["door_y"]
        x = xs[-1]
        s.rect(x - t, y - dw / 2, x + t, y + dw / 2, "A-DOOR")
        # door leaf swinging outward (east) onto the landing, hinge at the building-end jamb
        hinge = y - dw / 2 if geo["sgn"] > 0 else y + dw / 2
        s.line((x + t, hinge), (x + t + dw, hinge), "A-DOOR")
        a0, a1 = (0, 90) if geo["sgn"] > 0 else (270, 360)
        s.arc(x + t, hinge, dw, a0, a1, "A-DOOR")
        s.text("PD", x - 600, y, h=200)
    draw_columns(s, g, spec["columns"]["lt2"])
    for geo in geos:
        draw_stair(s, geo, 2)
    # roof outline + ridge
    r = spec["roof"]
    o = r["overhang"]
    s.rect(xs[0] - o, ys[0] - o, xs[-1] + o, ys[-1] + o, "A-ROOF")
    ymid = (ys[0] + ys[-1]) / 2
    s.line((xs[0] - o, ymid), (xs[-1] + o, ymid), "A-ROOF")
    s.text("BUBUNGAN ATAP PELANA (garis putus = tepi atap)", (xs[0] + xs[-1]) / 2, ymid + 300, h=200)
    for d in (+1, -1):
        s.arrow(((xs[0] + xs[-1]) / 2 + 3500, ymid + d * 700), ((xs[0] + xs[-1]) / 2 + 3500, ymid + d * 3500),
                "A-ROOF")
        s.text(f"air jatuh  i={r['slope_deg']}° (asumsi)", (xs[0] + xs[-1]) / 2 + 3500 + 300,
               ymid + d * 2100, h=180, align=TA.MIDDLE_LEFT)
    s.text("RUANG SERBAGUNA / MEETING", (xs[0] + xs[-1]) / 2, ys[0] + 3400, h=350)
    area = (xs[-1] - xs[0]) * (ys[-1] - ys[0]) / 1e6
    s.text(f"±{area:.0f} m²   +4.20   plafon +8.00", (xs[0] + xs[-1]) / 2, ys[0] + 2700, h=230)
    draw_dims(s, g, east_x=xs[-1] + 3400)


NOTES_COMMON = [
    "1. Satuan mm, ukuran as ke as.",
    "2. Elevasi: Lt1 ±0.00, Lt2 +4.20,",
    "   plafon +8.00, ring balok +8.20.",
    "3. Kolom Lt1 35x35 (RAB E.15),",
    "   kolom Lt2 15x20 (RAB E.22).",
    "4. Bangunan berdiri sendiri; hadap",
    "   Barat. Koneksi oleh owner.",
    "5. Atap pelana, bubungan B-T, air",
    "   jatuh ke U & S. Kemiringan &",
    "   overstek = ASUMSI (cek lagi).",
    "6. Tangga darurat baja 2 unit di",
    "   luar sisi Timur (RAB E.59).",
]


def build(spec: dict) -> ezdxf.document.Drawing:
    doc = ezdxf.new("R2018", setup=True)
    setup(doc)
    msp = doc.modelspace()
    p = spec["project"]
    fx0, fy0 = -5500, -6000
    for i, (title, no, fn, extra) in enumerate([
        ("DENAH LANTAI 1 - PARKIR", "A-101", floor1,
         ["7. Parkir 12 SRP 2.5x5.0; jalur 7.0", "   (bersih antar muka kolom 5.65)."]),
        ("DENAH LANTAI 2", "A-102", floor2,
         ["7. Layout Lt2 kosong (open plan).", "8. Jendela 9 bh 60x150 (RAB E.30).",
          "   PD = pintu darurat (RAB E.39)."]),
    ]):
        s = Sheet(msp, i * SHEET_DX)
        fn(s, spec)
        s.text(title, 7500, -4100, h=500)
        s.line((7500 - 3800, -4500), (7500 + 3800, -4500), "A-TEXT")
        s.text("SKALA 1 : 100", 7500, -4900, h=250)
        draw_north(s, 23500, 19500)
        draw_frame(s, p, title, no, NOTES_COMMON + extra, fx0, fy0)
    return doc


def frames(spec=None):
    """Model-space windows (x0, y0, x1, y1) of each A3 sheet."""
    fx0, fy0 = -5500, -6000
    return [(fx0 + i * SHEET_DX, fy0, fx0 + i * SHEET_DX + A3[0], fy0 + A3[1]) for i in range(2)]


def main(argv):
    spec = yaml.safe_load(Path(argv[1]).read_text())
    out = Path(argv[2])
    out.mkdir(parents=True, exist_ok=True)
    doc = build(spec)
    path = out / "denah.dxf"
    doc.saveas(path)
    print(path)


if __name__ == "__main__":
    main(sys.argv)
