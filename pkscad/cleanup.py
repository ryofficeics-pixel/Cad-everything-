"""Geometry hygiene on our generated copy (STD-001 §22): drop zero-length and exactly duplicated segments.

- Duplicate / zero-length LINEs are deleted (the heaviest layer is kept).
- A straight, zero-width LWPOLYLINE that shares a segment with another polyline is exploded into LINEs on the
  same layer, and the now-duplicate LINE is deleted (OVERKILL equivalent). Polylines with bulges or width are
  never touched.
Every action is logged (returned as a list for BUILD_MANIFEST.json). It is reversible: the set is generated from
source, and `python -m pkscad.drawset SPEC OUT --no-cleanup` builds without it. Owner source files are not touched.
"""
from __future__ import annotations

import math
from collections import defaultdict

from icsqa.CAD_GEOMETRY_QA import _norm, segments
from icsqa.core import Rules


def _plain(e) -> bool:
    return e.dxftype() == "LWPOLYLINE" and all(abs(p[2]) < 1e-9 and abs(p[3]) < 1e-9 and abs(p[4]) < 1e-9
                                              for p in e.get_points("xyseb"))


def _groups(msp, q):
    groups, zero = defaultdict(list), []
    for h, ly, s in segments(msp):
        if math.hypot(s[2] - s[0], s[3] - s[1]) < 1e-6:
            zero.append(h)
            continue
        groups[_norm(s, q)].append((h, ly))
    return groups, zero


def dedupe_lines(doc, log=print):
    msp = doc.modelspace()
    q = Rules().rules["params"]["dup_tol"]
    actions = []

    def lw(layer):
        ly = doc.layers.get(layer) if doc.layers.has_entry(layer) else None
        return ly.dxf.lineweight if ly is not None else -3

    # 1. explode plain polylines that take part in a polyline-polyline duplicate (keep the first/heaviest one)
    groups, _ = _groups(msp, q)
    polys = {e.dxf.handle: e for e in msp.query("LWPOLYLINE")}
    explode = set()
    for v in groups.values():
        ph = [(h, ly) for h, ly in v if h in polys]
        if len(v) < 2 or len(ph) < 2 or len(ph) < len(v):
            continue
        ph.sort(key=lambda t: lw(t[1]), reverse=True)
        explode.update(h for h, _ in ph[1:] if _plain(polys[h]))
    for h in sorted(explode):
        e = polys[h]
        n, layer = len(list(e.virtual_entities())), e.dxf.layer
        e.explode()
        actions.append({"action": "explode_polyline", "handle": h, "layer": layer, "segments": n})
    # 2. delete zero-length and duplicate LINEs
    groups, zero = _groups(msp, q)
    lines = {e.dxf.handle: e for e in msp.query("LINE")}
    drop = {h for h in zero if h in lines}
    for v in groups.values():
        if len(v) < 2:
            continue
        ln = [(h, ly) for h, ly in v if h in lines]
        if not ln:
            continue
        keep_poly = len(ln) < len(v)
        ln.sort(key=lambda t: lw(t[1]), reverse=True)  # keep the heaviest layer
        drop.update(h for h, _ in (ln if keep_poly else ln[1:]))
    for h in sorted(drop):
        e = lines[h]
        s, t = e.dxf.start, e.dxf.end
        actions.append({"action": "delete_line", "handle": h, "layer": e.dxf.layer,
                        "start": [round(s.x, 1), round(s.y, 1)], "end": [round(t.x, 1), round(t.y, 1)]})
        msp.delete_entity(e)
    log(f"cleanup: {len(explode)} polylines exploded, {len(drop)} zero-length/duplicate LINEs removed")
    return actions
