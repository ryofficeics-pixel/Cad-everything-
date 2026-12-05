"""A-601 axonometric (isometric from South-West, above) with hidden lines removed."""
from __future__ import annotations

import math

from shapely.geometry import LineString, MultiLineString, Polygon
from shapely.ops import unary_union

from pkscad import model3d as D
from pkscad.paper import Sheet
from pkscad.views import View, view_title

_EL = math.radians(25)        # dimetric: isometric (35.3°) made the 30° stair flights project flat
_F = (math.cos(_EL) / math.sqrt(2), -math.cos(_EL) / math.sqrt(2), -math.sin(_EL))   # from SW (x-, y+) above
_R = (-1 / math.sqrt(2), -1 / math.sqrt(2), 0.0)


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


_U = _cross(_R, _F)


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def proj(p):
    return (_dot(p, _R), _dot(p, _U))


def visible_edges():
    items = []
    for pts, kind in D.faces():
        if _dot(D.normal(pts), _F) >= -1e-9:
            continue
        depth = sum(_dot(p, _F) for p in pts) / len(pts)
        items.append((depth, [proj(p) for p in pts], kind))
    items.sort(key=lambda t: t[0])                       # nearest first
    covered = None
    out = []
    for _, poly2, kind in items:
        ring = poly2 + [poly2[0]]
        edges = MultiLineString([(a, b) for a, b in zip(ring, ring[1:]) if a != b])
        vis = edges if covered is None else edges.difference(covered)
        if not vis.is_empty:
            out.append((vis, kind))
        pg = Polygon(poly2)
        if pg.is_valid and pg.area > 1:
            covered = pg if covered is None else unary_union([covered, pg])
    return out


def _lines(g):
    if g.is_empty:
        return []
    if isinstance(g, LineString):
        return [list(g.coords)]
    if hasattr(g, "geoms"):
        r = []
        for x in g.geoms:
            r += _lines(x)
        return r
    return []


def axonometric(s: Sheet):
    k = 0.8                                              # 1:125
    edges = visible_edges()
    us = [c[0] for g, _ in edges for ln in _lines(g) for c in ln]
    vs = [c[1] for g, _ in edges for ln in _lines(g) for c in ln]
    uc, vc = (min(us) + max(us)) / 2, (min(vs) + max(vs)) / 2
    v = View(s, 16000 - k * uc, 15500 - k * vc, k)
    lay = {"roof": "V-ROOF", "wall": "V-SEEN", "col": "V-SEEN", "slab": "V-SEEN", "stair": "V-SEEN",
           "open": "V-THIN"}
    for g, kind in edges:
        for ln in _lines(g):
            v.poly(ln, lay[kind])
    view_title(s, 16000, 2600, "AKSONOMETRI (DIMETRI) - DILIHAT DARI BARAT DAYA", "1:125", w=14000)
    s.text("Massa sederhana: kolom Lt1, plat Lt2, dinding Lt2, atap, tangga baja. Model 3D: PKS2-3D-REV00.dae/.obj",
           16000, 1550, h=200)
