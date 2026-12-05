"""Drawing primitives for views placed on A3 sheets.

A View maps real coordinates (u, v) in mm to sheet units: P = origin + k * (mx*u, v).
Sheets are composed at 1:100 (1 sheet unit = 1 mm real at 1:100), so k = 100/scale:
1:100 -> 1, 1:50 -> 2, 1:20 -> 5, 1:150 -> 2/3. Text heights are given in sheet units.
"""
from __future__ import annotations

from ezdxf.enums import TextEntityAlignment as TA

from pkscad.plans import Sheet

HATCH_SCALE = {"ANSI31": 40, "ANSI32": 40, "ANSI37": 40, "AR-CONC": 2.5, "EARTH": 35, "AR-SAND": 2.5,
               "STEEL": 25, "BRICK": 25, "AR-B816": 1.5, "NET": 40, "GRAVEL": 15}

EXTRA_LAYERS = {
    # name: (color, linetype, lineweight 1/100 mm)
    "V-CUT": (7, "CONTINUOUS", 50), "V-SEEN": (7, "CONTINUOUS", 25), "V-THIN": (8, "CONTINUOUS", 13),
    "V-HIDDEN": (8, "DASHED", 13), "V-HATCH": (8, "CONTINUOUS", 9), "V-GROUND": (7, "CONTINUOUS", 70),
    "V-GLASS": (4, "CONTINUOUS", 13), "V-ROOF": (7, "CONTINUOUS", 35), "V-ANNO": (7, "CONTINUOUS", 18),
    "S-BEAM": (7, "DASHED", 25), "S-REBAR": (1, "CONTINUOUS", 35), "S-FOUND": (7, "CONTINUOUS", 35),
    "M-ELEC": (1, "CONTINUOUS", 25), "M-HVAC": (5, "CONTINUOUS", 25), "M-FIRE": (1, "CONTINUOUS", 25),
    "M-TRAY": (6, "DASHED", 25), "BASE": (8, "CONTINUOUS", 13),
}


def add_layers(doc):
    for name, (color, lt, lw) in EXTRA_LAYERS.items():
        if name not in doc.layers:
            lay = doc.layers.add(name, color=color, linetype=lt)
            lay.dxf.lineweight = lw


class View:
    def __init__(self, s: Sheet, ox: float, oy: float, k: float = 1.0, mx: int = 1):
        self.s, self.ox, self.oy, self.k, self.mx = s, ox, oy, k, mx

    # -- coordinates
    def P(self, u, v):
        return (self.ox + self.k * self.mx * u, self.oy + self.k * v)

    # -- geometry
    def line(self, a, b, layer="V-SEEN"):
        self.s.line(self.P(*a), self.P(*b), layer)

    def poly(self, pts, layer="V-SEEN", closed=False):
        self.s.poly([self.P(*p) for p in pts], layer, closed=closed)

    def rect(self, u0, v0, u1, v1, layer="V-SEEN"):
        self.poly([(u0, v0), (u1, v0), (u1, v1), (u0, v1)], layer, closed=True)

    def hatch(self, pts, pattern="ANSI31", layer="V-HATCH", angle=0.0, scale=None):
        h = self.s.msp.add_hatch(color=256, dxfattribs={"layer": layer})
        if pattern == "SOLID":
            h.set_solid_fill(color=256)
        else:
            h.set_pattern_fill(pattern, scale=scale or HATCH_SCALE.get(pattern, 30), angle=angle)
        h.paths.add_polyline_path([self.s.p(*self.P(*p)) for p in pts], is_closed=True)

    def cut_rect(self, u0, v0, u1, v1, pattern="ANSI31", outline="V-CUT"):
        pts = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        self.hatch(pts, pattern)
        self.poly(pts, outline, closed=True)

    def cut_poly(self, pts, pattern="ANSI31", outline="V-CUT"):
        self.hatch(pts, pattern)
        self.poly(pts, outline, closed=True)

    def circle(self, u, v, r, layer="V-SEEN", fill=False):
        c = self.P(u, v)
        self.s.circle(c[0], c[1], r * self.k, layer)
        if fill:
            h = self.s.msp.add_hatch(color=256, dxfattribs={"layer": layer})
            h.set_solid_fill(color=256)
            h.paths.add_edge_path().add_arc(self.s.p(*c), r * self.k, 0, 360)

    # -- annotation (h in sheet units)
    def text(self, txt, u, v, h=220, align=TA.MIDDLE_CENTER, rot=0, layer="A-TEXT"):
        x, y = self.P(u, v)
        self.s.text(txt, x, y, h=h, align=align, rot=rot, layer=layer)

    def dim(self, a, b, offset, vertical=False):
        """Dimension between real points a, b; offset in real mm from the measured points."""
        pa, pb = self.P(*a), self.P(*b)
        if vertical:
            base = (pa[0] + self.mx * offset * self.k, pa[1])
            ang = 90
        else:
            base = (pa[0], pa[1] + offset * self.k)
            ang = 0
        d = self.s.msp.add_linear_dim(base=self.s.p(*base), p1=self.s.p(*pa), p2=self.s.p(*pb), angle=ang,
                                      dimstyle="PKS100", override={"dimlfac": 1 / self.k},
                                      dxfattribs={"layer": "A-DIMS"})
        d.render()

    def dim_chain(self, pts, offset, vertical=False, total=True):
        for a, b in zip(pts, pts[1:]):
            self.dim(a, b, offset, vertical)
        if total and len(pts) > 2:
            self.dim(pts[0], pts[-1], offset + (800 if offset >= 0 else -800) / self.k, vertical)

    def level(self, u, v, label, side=1, layer="A-TEXT"):
        """Level mark: triangle on the line at (u, v), label to the side (+1 right / -1 left on sheet)."""
        x, y = self.P(u, v)
        t = 180
        self.s.poly([(x, y), (x - t, y + t * 1.2), (x + t, y + t * 1.2)], layer, closed=True)
        self.s.line((x - side * 100, y), (x + side * 1600, y), layer)
        self.s.text(label, x + side * 350, y + 320, h=200, align=TA.MIDDLE_LEFT if side > 0 else TA.MIDDLE_RIGHT,
                    layer=layer)

    def label(self, txt, at, to, h=180):
        """Leader note: arrow at real point `at`, text at real point `to`."""
        a, b = self.P(*at), self.P(*to)
        self.s.line(a, b, "V-ANNO")
        self.s.circle(a[0], a[1], 35, "V-ANNO")
        right = b[0] >= a[0]
        tail = (b[0] + (600 if right else -600), b[1])
        self.s.line(b, tail, "V-ANNO")
        self.s.text(txt, tail[0] + (80 if right else -80), b[1], h=h,
                    align=TA.MIDDLE_LEFT if right else TA.MIDDLE_RIGHT)

    def bubble(self, lab, u, v, r=400):
        x, y = self.P(u, v)
        self.s.circle(x, y, r, "A-GRID")
        self.s.text(lab, x, y, h=330, layer="A-GRID")

    def grid_line_v(self, u, v0, v1, lab, at_bottom=True):
        self.line((u, v0), (u, v1), "A-GRID")
        self.bubble(lab, u, (v0 - 400 / self.k) if at_bottom else (v1 + 400 / self.k))


def view_title(s: Sheet, x, y, title, scale, w=7000):
    s.text(title, x, y, h=380)
    s.line((x - w / 2, y - 300), (x + w / 2, y - 300), "A-TEXT")
    s.text(f"SKALA {scale}", x, y - 600, h=200)
