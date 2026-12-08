"""Model space 1:1 + A3 paper space layouts (ICS-ENG-CAD-STD-001 + Amendment A1).

Drawing code keeps working in "sheet units" (paper mm x 100, the old 1:100 composition units).
The Sheet maps every call:

* inside a view (xf set):  model = M + (X - ox) / k      -> real-size geometry in model space,
  sheet-unit sizes (text, ticks, bubbles, hatch scale) divided by k, so they print at their
  intended paper size through a viewport at scale 1 : (100 / k);
* outside a view (xf None): paper = (X - fx) / 100      -> paper space, millimetres.

After a sheet is drawn, one viewport per view is created around the view's model extents.
"""
from __future__ import annotations

import math
import os
from dataclasses import dataclass, field
from pathlib import Path

import ezdxf
from ezdxf.enums import TextEntityAlignment as TA

A3W, A3H = 42000, 29700          # sheet units (paper mm x 100)
MODEL_DX = 1_000_000             # model-space spacing between sheets
VIEW_DX = 120_000                # model-space spacing between views of one sheet
FONT = "arial.ttf"
TXT = 250                        # 2.5 mm

# ------------------------------------------------------------------ layers (ISO 13567 style names)
# old name -> (new name, ACI colour per office CTB, linetype, lineweight 1/100 mm, plot)
LAYER_MAP = {
    "A-GRID": ("A-GRID", 4, "CENTER", 25), "S-COLS": ("S-COL", 5, "CONTINUOUS", 50),
    "A-WALL": ("A-WALL-CUT", 5, "CONTINUOUS", 50), "A-WIND": ("A-WINDOW", 3, "CONTINUOUS", 35),
    "A-DOOR": ("A-DOOR", 3, "CONTINUOUS", 35), "A-STAIR": ("A-STAIR", 3, "CONTINUOUS", 35),
    "A-PARK": ("A-FURN-PARK", 1, "CONTINUOUS", 18), "A-ROOF": ("A-ROOF-HID", 2, "DASHED", 25),
    "A-DIMS": ("A-DIMS", 2, "CONTINUOUS", 0), "A-TEXT": ("A-TEXT", 7, "CONTINUOUS", 0),   # 0.00 mm: STD A3
    "A-FRAME": ("G-BORDER", 5, "CONTINUOUS", 50),
    "V-CUT": ("A-CUT", 5, "CONTINUOUS", 50), "V-SEEN": ("A-VIS", 3, "CONTINUOUS", 35),
    "V-THIN": ("A-VIS-FINE", 1, "CONTINUOUS", 18), "V-HIDDEN": ("A-HID", 2, "DASHED", 25),
    "V-HATCH": ("A-HATCH", 8, "CONTINUOUS", 13), "V-GROUND": ("A-GRND", 5, "CONTINUOUS", 70),
    "V-GLASS": ("A-GLAZ", 4, "CONTINUOUS", 25), "V-ROOF": ("A-ROOF", 3, "CONTINUOUS", 35),
    "V-ANNO": ("A-ANNO", 2, "CONTINUOUS", 0), "V-SYMB": ("A-SYMB", 2, "CONTINUOUS", 0), "V-PPL": ("A-FURN-PPL", 8, "CONTINUOUS", 18), "S-BEAM": ("S-BEAM-HID", 2, "DASHED", 35),
    "S-REBAR": ("S-REBAR", 6, "CONTINUOUS", 35), "S-FOUND": ("S-FOUND", 3, "CONTINUOUS", 35),
    "S-STEEL": ("S-STEEL", 5, "CONTINUOUS", 50), "M-ELEC": ("E-POWER", 2, "CONTINUOUS", 25),
    "M-HVAC": ("M-HVAC", 2, "CONTINUOUS", 25), "M-FIRE": ("FP-DEVICE", 2, "CONTINUOUS", 25),
    "M-TRAY": ("E-CABLE", 2, "DASHED", 25), "M-GRP": ("E-LTGRP", 1, "DASHED", 18), "BASE": ("X-BASE", 8, "CONTINUOUS", 13),
    "G-TITLE": ("G-TITLE", 7, "CONTINUOUS", 25), "G-VPORT": ("G-VPORT", 8, "CONTINUOUS", 13),
}


_FONTS: dict = {}


def text_width(s: str, h: float) -> float:
    from ezdxf.fonts import fonts
    f = _FONTS.get(h)
    if f is None:
        f = _FONTS[h] = fonts.make_font(FONT, h)
    return f.text_width(s)


def ensure_fonts():
    """Arial is the office font; on Linux the metric-compatible Liberation Sans stands in for it."""
    from ezdxf.fonts import fonts
    if fonts.find_font_face(FONT).filename == FONT:
        return
    d = Path.home() / ".fonts"
    d.mkdir(exist_ok=True)
    for name, src in (("arial.ttf", "LiberationSans-Regular.ttf"), ("arialbd.ttf", "LiberationSans-Bold.ttf")):
        p = d / name
        if not p.exists():
            os.symlink(f"/usr/share/fonts/truetype/liberation/{src}", p)
    fonts.build_system_font_cache()


def setup(doc):
    doc.units = ezdxf.units.MM
    doc.header["$INSUNITS"] = 4
    doc.header["$LUNITS"] = 2
    doc.header["$LUPREC"] = 0
    doc.header["$LTSCALE"] = 4          # PSLTSCALE 1: dashes sized in paper mm -> DASHED 5.1 / 1.0 mm at every
    doc.header["$PSLTSCALE"] = 1        # viewport scale, in CAD and in the ezdxf PDF (which always behaves so)
    doc.styles.new("ISO", dxfattribs={"font": FONT})
    for old, (new, color, lt, lw) in LAYER_MAP.items():
        if old not in doc.layers:
            lay = doc.layers.add(old, color=color, linetype=lt)
            lay.dxf.lineweight = lw
    doc.layers.get("G-VPORT").dxf.plot = 0
    # one dimension style, values at 1:100 in sheet units (2.5 mm text, 2.5 mm tick,
    # 1.0 mm offset, 1.5 mm overshoot, 1.0 mm gap); dimscale scales it per viewport
    doc.dimstyles.new("ICS", dxfattribs={
        "dimtxt": 250, "dimtsz": 125, "dimasz": 250, "dimexo": 100, "dimexe": 150,
        "dimgap": 100, "dimdec": 0, "dimtad": 1, "dimtxsty": "ISO", "dimclrd": 256, "dimclre": 256,
        "dimclrt": 256, "dimtih": 0, "dimtoh": 0, "dimlwd": 0, "dimlwe": 0,
    })


def finalize_layers(doc):
    for old, (new, color, lt, lw) in LAYER_MAP.items():
        if old in doc.layers and old != new:
            doc.layers.get(old).rename(new)
        if new in doc.layers:
            lay = doc.layers.get(new)
            lay.color, lay.dxf.linetype, lay.dxf.lineweight = color, lt, lw


# owner (legacy) layers imported with the owner DWG -> ICS layer table (§15); found by icsqa LAY-001/003
OWNER_LAYER_MAP = {"KOLOM-BAJA": ("S-COL-STEEL", 5, 50), "DINDING": ("A-WALL-CUT", None, None),
                   "ARSIRAN": ("A-HATCH", None, None), "KOLOM BETON": ("S-COL", None, None),
                   "TEKS DAN DIMENSI": ("A-ANNO", None, None), "KUSEN PINTU DAN JENDELA": ("A-DOOR", None, None)}


def normalize_owner_layers(doc):
    """Move entities from legacy owner layers (and model-space layer 0) onto ICS layers, then drop the legacy
    layers. Block definitions keep layer 0 (allowed for block construction, §15.3)."""
    spaces = [lay for lay in doc.layouts] + [b for b in doc.blocks if not b.block_record.is_any_layout]
    for old, (new, color, lw) in OWNER_LAYER_MAP.items():
        if old not in doc.layers:
            continue
        if new not in doc.layers:
            doc.layers.add(new, color=color or 7, lineweight=lw or 25)
        for sp in spaces:
            for e in sp:
                if e.dxf.layer == old:
                    # owner "text & dimension" layer: its linework is arrows/walking lines = symbols, not leaders
                    e.dxf.layer = "A-SYMB" if new == "A-ANNO" and e.dxftype() in ("LINE", "LWPOLYLINE",
                                                                                   "POLYLINE", "ARC", "CIRCLE") else new
        doc.layers.remove(old)
    for e in doc.modelspace():
        if e.dxf.layer == "0":
            e.dxf.layer = "X-BASE"
    # STD A3: annotation plots at 0.00 mm -> drop per-entity lineweight overrides carried in from the owner DWG
    anno = ("A-DIMS", "A-TEXT", "A-ANNO", "A-SYMB")
    for sp in spaces:
        for e in sp:
            if (e.dxftype() in ("DIMENSION", "LEADER", "MULTILEADER") or e.dxf.layer in anno) \
                    and e.dxf.hasattr("lineweight") and e.dxf.lineweight not in (-1, 0):
                e.dxf.lineweight = -1
    # STD §6.3: owner per-entity ltscale tuned for the old $LTSCALE -> rescale so dashes stay visible (LAY-007)
    for e in doc.modelspace():
        if e.dxf.hasattr("ltscale") and e.dxf.ltscale > 20 \
                and e.dxf.get("linetype", "BYLAYER").upper() not in ("BYLAYER", "CONTINUOUS"):
            e.dxf.ltscale = 6


@dataclass
class XF:
    ox: float
    oy: float
    k: float
    M: tuple
    box: list = field(default_factory=lambda: [math.inf, math.inf, -math.inf, -math.inf])

    @property
    def scale(self):                         # denominator N of 1:N
        return round(100 / self.k, 3)

    def grow(self, x, y):
        b = self.box
        b[0], b[1], b[2], b[3] = min(b[0], x), min(b[1], y), max(b[2], x), max(b[3], y)


class Sheet:
    def __init__(self, doc, layout, idx: int, fx: float, fy: float, plan: bool = False):
        self.doc, self.ps, self.model = doc, layout, doc.modelspace()
        self.fx, self.fy = fx, fy
        self.base = (idx * MODEL_DX, 0.0)
        self.xfs: list[XF] = []
        self.xf: XF | None = None
        self.default = self.xf_for(0, 0, 1) if plan else None

    # -------------------------------------------------- transforms
    def xf_for(self, ox, oy, k) -> XF:
        for x in self.xfs:
            if (x.ox, x.oy, x.k) == (ox, oy, k):
                return x
        x = XF(ox, oy, k, (self.base[0] + len(self.xfs) * VIEW_DX, self.base[1]))
        self.xfs.append(x)
        return x

    @property
    def cur(self) -> XF | None:
        return self.xf or self.default

    @property
    def f(self):                             # sheet-unit length -> target length
        c = self.cur
        return 1 / c.k if c else 0.01

    @property
    def msp(self):
        return self.model if self.cur else self.ps

    def p(self, x, y, track=True):
        c = self.cur
        if c:
            q = (c.M[0] + (x - c.ox) / c.k, c.M[1] + (y - c.oy) / c.k)
            if track:
                c.grow(*q)
            return q
        return ((x - self.fx) / 100, (y - self.fy) / 100)

    def paper(self):
        """Context: draw in paper space even on plan sheets (title block, view titles)."""
        sheet = self

        class _C:
            def __enter__(self):
                self.saved = (sheet.xf, sheet.default)
                sheet.xf, sheet.default = None, None

            def __exit__(self, *a):
                sheet.xf, sheet.default = self.saved
        return _C()

    def _attr(self, layer, **kw):
        a = {"layer": layer, "ltscale": 1.0, **kw}
        if "const_width" in a:
            a["const_width"] *= self.f
        return a

    # -------------------------------------------------- primitives (sheet units)
    def line(self, a, b, layer, **kw):
        self.msp.add_line(self.p(*a), self.p(*b), dxfattribs=self._attr(layer, **kw))

    def poly(self, pts, layer, closed=True, **kw):
        cw = kw.pop("const_width", None)
        e = self.msp.add_lwpolyline([self.p(*q) for q in pts], close=closed, dxfattribs=self._attr(layer, **kw))
        if cw:
            e.dxf.const_width = cw * self.f

    def rect(self, x0, y0, x1, y1, layer, **kw):
        if layer == "A-ROOF":
            pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
            for a, b in zip(pts, pts[1:]):
                self.line(a, b, layer)
            return
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], layer, **kw)

    def solid_rect(self, x0, y0, x1, y1, layer):
        self.rect(x0, y0, x1, y1, layer)
        self.hatch([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "SOLID", layer)

    def hatch(self, pts, pattern, layer="V-HATCH", angle=0.0, scale=30, holes=()):
        h = self.msp.add_hatch(color=256, dxfattribs={"layer": layer})
        if pattern == "SOLID":
            h.set_solid_fill(color=256)
        else:
            h.set_pattern_fill(pattern, scale=scale * self.f, angle=angle)
        h.paths.add_polyline_path([self.p(*q) for q in pts], is_closed=True)
        for hole in holes:
            h.paths.add_polyline_path([self.p(*q) for q in hole], is_closed=True)

    def text(self, s, x, y, h=TXT, layer="A-TEXT", align=TA.MIDDLE_CENTER, rot=0):
        h = max(h, 180)                     # §7.2 minimum 1.8 mm
        hh = h * self.f
        t = self.msp.add_text(s, height=hh, rotation=rot, dxfattribs={"layer": layer, "style": "ISO"})
        t.set_placement(self.p(x, y), align=align)
        if self.cur:                        # grow view extents by the text box
            w = text_width(s, h) * 1.03
            hx = {TA.MIDDLE_LEFT: (0, w), TA.TOP_LEFT: (0, w), TA.BOTTOM_LEFT: (0, w), TA.LEFT: (0, w),
                  TA.MIDDLE_RIGHT: (-w, 0), TA.BOTTOM_RIGHT: (-w, 0), TA.TOP_RIGHT: (-w, 0)}.get(align, (-w / 2, w / 2))
            for dx in hx:
                for dy in (-h * 0.8, h * 0.8):
                    if rot % 180 == 90:
                        self.p(x - dy, y + dx)
                    else:
                        self.p(x + dx, y + dy)

    def circle(self, x, y, r, layer, fill=False):
        c = self.p(x, y)
        rr = r * self.f
        self.msp.add_circle(c, rr, dxfattribs=self._attr(layer))
        if self.cur:
            self.p(x - r, y - r), self.p(x + r, y + r)
        if fill:
            h = self.msp.add_hatch(color=256, dxfattribs={"layer": layer})
            h.set_solid_fill(color=256)
            h.paths.add_edge_path().add_arc(c, rr, 0, 360)

    def arc(self, x, y, r, a0, a1, layer):
        self.msp.add_arc(self.p(x, y), r * self.f, a0, a1, dxfattribs=self._attr(layer))
        if self.cur:
            self.p(x - r, y - r), self.p(x + r, y + r)

    def insert(self, name, x, y, scale=1.0, layer="BASE", **kw):
        e = self.msp.add_blockref(name, self.p(x, y), dxfattribs={"layer": layer, **kw})
        e.dxf.xscale = e.dxf.yscale = scale * self.f
        return e

    def dim(self, a, b, base, angle=0):
        d = self.msp.add_linear_dim(base=self.p(*base), p1=self.p(*a), p2=self.p(*b), angle=angle,
                                    dimstyle="ICS", override={"dimscale": self.f},
                                    dxfattribs={"layer": "A-DIMS"})
        d.render()
        self._last_dim = d.dimension
        if self.cur:   # text above the dimension line
            bx, by = base
            if angle == 0:
                self.p(bx, by + 500)
            else:
                self.p(bx - 500, by)

    def arrow(self, a, b, layer, size=300):
        self.line(a, b, layer)
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        for s in (+1, -1):
            q = (b[0] - size * math.cos(ang + s * 0.4), b[1] - size * math.sin(ang + s * 0.4))
            self.line(b, q, layer)

    # -------------------------------------------------- viewports
    def make_viewports(self, margin=150):
        """One viewport per view; margin in sheet units (1.5 mm)."""
        for x in self.xfs:
            b = x.box
            if b[0] == math.inf:
                continue
            m = margin / x.k                                 # model units
            x0, y0, x1, y1 = b[0] - m, b[1] - m, b[2] + m, b[3] + m
            # model -> sheet -> paper
            sx0, sy0 = x.ox + x.k * (x0 - x.M[0]), x.oy + x.k * (y0 - x.M[1])
            sx1, sy1 = x.ox + x.k * (x1 - x.M[0]), x.oy + x.k * (y1 - x.M[1])
            px0, py0 = (sx0 - self.fx) / 100, (sy0 - self.fy) / 100
            px1, py1 = (sx1 - self.fx) / 100, (sy1 - self.fy) / 100
            vp = self.ps.add_viewport(center=((px0 + px1) / 2, (py0 + py1) / 2), size=(px1 - px0, py1 - py0),
                                      view_center_point=((x0 + x1) / 2, (y0 + y1) / 2), view_height=y1 - y0,
                                      dxfattribs={"layer": "G-VPORT"})
            vp.dxf.status = 2
            x.paper_box = (px0, py0, px1, py1)

    paper_at = paper


# ------------------------------------------------------------------ title block (paper space, sheet units)
TB_W = 8000                     # 80 mm title strip at the right


def scale_label(sheet: Sheet):
    sc = sorted({x.scale for x in sheet.xfs if x.box[0] != math.inf})
    if not sc:
        return "NTS"
    if len(sc) == 1:
        return f"1 : {sc[0]:g}"
    return "AS SHOWN"


def draw_vector_logo(space, png: Path, x0: float, y0: float, width: float):
    """Logo as solid true-colour HATCHes (traced once, cached JSON; see logo_vector), defined once as block
    LOGO-<name> in unit width and inserted on layer G-LOGO with scale = width."""
    from pkscad.logo_vector import load_or_trace
    doc = space.doc
    if "G-LOGO" not in doc.layers:
        doc.layers.add("G-LOGO", color=7, lineweight=13)
    name = "LOGO-" + png.stem.upper()
    if name not in doc.blocks:
        blk = doc.blocks.new(name)
        for sh in load_or_trace(png)["shapes"]:
            h = blk.add_hatch(color=256, dxfattribs={"layer": "G-LOGO"})
            h.rgb = tuple(sh["rgb"])
            h.paths.add_polyline_path([tuple(q) for q in sh["outer"]], is_closed=True, flags=1)
            for hole in sh["holes"]:
                h.paths.add_polyline_path([tuple(q) for q in hole], is_closed=True, flags=0)
    space.add_blockref(name, (x0, y0), dxfattribs={"layer": "G-LOGO", "xscale": width, "yscale": width})


def draw_frame(s: Sheet, p: dict, title: str, sheet_no: str, notes, n: int, total: int, discipline: str):
    """A3 border (binding 20 mm, others 10 mm) + title block per §3.4 / ISO 7200."""
    with s.paper():
        x0, y0 = s.fx, s.fy
        w, h = A3W, A3H
        s.rect(x0, y0, x0 + w, y0 + h, "G-VPORT")           # trim (not plotted) -> page extents
        bx0, by0, bx1, by1 = x0 + 2000, y0 + 1000, x0 + w - 1000, y0 + h - 1000
        s.rect(bx0, by0, bx1, by1, "A-FRAME")
        t0, t1 = bx1 - TB_W, bx1
        s.line((t0, by0), (t0, by1), "A-FRAME")
        L = t0 + 200

        def hline(y):
            s.line((t0, y), (t1, y), "G-TITLE")

        def cap(txt, x, y):
            s.text(txt, x, y, h=180, layer="G-TITLE", align=TA.TOP_LEFT)

        def val(txt, x, y, hh=250):
            s.text(txt, x, y, h=hh, layer="G-TITLE", align=TA.TOP_LEFT)

        y = by1
        # logo + contractor
        if p.get("logo"):
            logo = Path(p.get("logo_root", ".")) / p["logo"]
            wi, hi = p.get("logo_px", (2688, 694))
            lw = 5600
            lh = lw * hi / wi
            x0, y0 = s.p((t0 + t1 - lw) / 2, y - 250 - lh)
            if p.get("logo_mode", "vector") == "vector":
                draw_vector_logo(s.ps, logo, x0, y0, lw / 100)
            else:                                  # raster IMAGE = external file reference
                s.doc.set_raster_variables(frame=0)
                idef = s.doc.add_image_def(filename=logo.name, size_in_pixel=(wi, hi))
                s.ps.add_image(idef, insert=(x0, y0), size_in_units=(lw / 100, lh / 100),
                               dxfattribs={"layer": "G-TITLE"})
            y -= 250 + lh
        s.text(p.get("contractor", ""), (t0 + t1) / 2, y - 300, h=180, layer="G-TITLE")
        y -= 600
        hline(y)
        cap("PROYEK", L, y - 150)
        val(p["name"], L, y - 450, 220)
        cap("LOKASI: " + p.get("location", "TBD"), L, y - 850)
        y -= 1250
        hline(y)
        cap("PEMILIK / KLIEN", L, y - 150)
        val(p["owner"], L, y - 450, 220)
        y -= 900
        hline(y)
        # notes
        cap("CATATAN", L, y - 150)
        yy = y - 500
        for line in notes:
            s.text(line, L, yy, h=180, layer="G-TITLE", align=TA.TOP_LEFT)
            yy -= 300
        # lower block, bottom-up
        yb = by0
        rows = []
        mid = (t0 + t1) / 2
        # sheet no / total
        hline(yb + 1300)
        cap("NO. GAMBAR", L, yb + 1150)
        s.text(sheet_no, L, yb + 200, h=450, layer="G-TITLE", align=TA.BOTTOM_LEFT)
        s.line((t1 - 2200, yb), (t1 - 2200, yb + 1300), "G-TITLE")
        cap("LEMBAR", t1 - 2000, yb + 1150)
        s.text(f"{n} / {total}", t1 - 1100, yb + 350, h=300, layer="G-TITLE", align=TA.BOTTOM_CENTER)
        y2 = yb + 1300
        # status / revision
        hline(y2 + 900)
        cap("STATUS", L, y2 + 750)
        val(p.get("status", "IFA"), L, y2 + 450)
        s.line((mid, y2), (mid, y2 + 900), "G-TITLE")
        cap("REVISI", mid + 200, y2 + 750)
        val(p.get("rev", "00"), mid + 200, y2 + 450)
        y2 += 900
        # drawn / checked / approved
        hline(y2 + 900)
        c3 = (t1 - t0) / 3
        for i, (k, v) in enumerate((("DIGAMBAR", p.get("drawn", "")), ("DIPERIKSA", p.get("checked", "")),
                                    ("DISETUJUI", p.get("approved", "")))):
            xx = t0 + i * c3
            if i:
                s.line((xx, y2), (xx, y2 + 900), "G-TITLE")
            cap(k, xx + 200, y2 + 750)
            val(v, xx + 200, y2 + 450)
        y2 += 900
        # scale / sheet size / date
        hline(y2 + 900)
        cap("SKALA", L, y2 + 750)
        val(scale_label(s), L, y2 + 450)
        s.line((t0 + c3, y2), (t0 + c3, y2 + 900), "G-TITLE")
        cap("KERTAS", t0 + c3 + 200, y2 + 750)
        val("A3", t0 + c3 + 200, y2 + 450)
        s.line((t0 + 2 * c3, y2), (t0 + 2 * c3, y2 + 900), "G-TITLE")
        cap("TANGGAL", t0 + 2 * c3 + 200, y2 + 750)
        val(p["date"], t0 + 2 * c3 + 200, y2 + 450, 200)
        y2 += 900
        # title
        hline(y2 + 1500)
        cap("JUDUL GAMBAR", L, y2 + 1350)
        val(title, L, y2 + 950, 350 if len(title) <= 22 else 280)
        y2 += 1500
        hline(y2 + 900)
        cap("DISIPLIN", L, y2 + 750)
        val(discipline, L, y2 + 450)
        cap("KODE PROYEK: " + p.get("code", ""), mid, y2 + 750)
        s.text("Ref: " + p.get("ref", ""), L, y2 + 1150, h=180, layer="G-TITLE", align=TA.BOTTOM_LEFT)
        s.notes_bottom = yy                       # for QC: notes must stay above the lower block
        s.lower_top = y2 + 1500
        return bx0, by0, t0, by1                 # drawing area


def fit_sheet(s: Sheet, warn=print):
    """Shift every paper-space entity (viewports included) so the composition stays inside the drawing
    area (border minus title strip, 1.5 mm clearance). Reports compositions larger than the area."""
    from ezdxf import bbox as _bb
    from ezdxf.math import Vec3
    ax0, ay0 = 20 + 1.5, 10 + 1.5
    ax1, ay1 = 410 - TB_W / 100 - 1.5, 287 - 1.5
    ents = list(s.ps)
    vps = [e for e in ents if e.dxftype() == "VIEWPORT" and e.dxf.status != 1]
    others = [e for e in ents if e.dxftype() != "VIEWPORT"]
    xs, ys = [], []
    for vp in vps:
        c, w, h = vp.dxf.center, vp.dxf.width, vp.dxf.height
        xs += [c.x - w / 2, c.x + w / 2]
        ys += [c.y - h / 2, c.y + h / 2]
    if others:
        b = _bb.extents(others, fast=True)
        if b.has_data:
            xs += [b.extmin.x, b.extmax.x]
            ys += [b.extmin.y, b.extmax.y]
    if not xs:
        return

    def shift(lo, hi, a0, a1, axis):
        if hi - lo > a1 - a0:
            warn(f"{getattr(s, 'no', '?')}: composition {hi - lo:.0f} mm > area {a1 - a0:.0f} mm ({axis})")
            return (a0 + a1) / 2 - (lo + hi) / 2
        if lo < a0:
            return a0 - lo
        if hi > a1:
            return a1 - hi
        return 0.0
    dx = shift(min(xs), max(xs), ax0, ax1, "x")
    dy = shift(min(ys), max(ys), ay0, ay1, "y")
    if not (dx or dy):
        return
    for vp in vps:
        vp.dxf.center = Vec3(vp.dxf.center) + (dx, dy, 0)
    for e in others:
        e.translate(dx, dy, 0)
