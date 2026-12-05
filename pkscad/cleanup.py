"""Geometry hygiene on our generated copy (STD-001 §22): drop zero-length and exactly duplicated segments.

Safety policy: only the SAME drawing line drawn twice is removed — identical layer, linetype, colour and
lineweight (`seg_sig`). Coincident segments that differ in any of these (other discipline, hidden vs cut line,
annotation over geometry) are never modified; QA reports them as GEO-006 MANUAL_REVIEW. Never decided by
lineweight alone.
- Zero-length LINEs and same-signature duplicate LINEs are deleted (the oldest handle is kept; a polyline wins).
- A straight, zero-width LWPOLYLINE sharing a segment with a same-signature polyline is exploded into LINEs on the
  same layer, then the duplicate LINE is deleted. Polylines with bulges or width are never touched.
Every action is logged (returned as a list for BUILD_MANIFEST.json). It is reversible: the set is generated from
source, and `python -m pkscad.drawset SPEC OUT --no-cleanup` builds without it. Owner source files are not touched.
"""
from __future__ import annotations

import math
from collections import defaultdict

from icsqa.CAD_GEOMETRY_QA import _norm, seg_sig, segments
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
    db = doc.entitydb
    actions = []

    def sig(h):
        e = db.get(h)
        return seg_sig(e) if e is not None else None

    # 1. explode plain polylines that duplicate a segment of a same-signature polyline (keep the oldest)
    groups, _ = _groups(msp, q)
    polys = {e.dxf.handle: e for e in msp.query("LWPOLYLINE")}
    explode = set()
    skipped = 0
    for v in groups.values():
        if len(v) < 2:
            continue
        by = defaultdict(list)
        for h, _ in v:
            by[sig(h)].append(h)
        skipped += len(by) > 1
        for hs in by.values():
            ph = sorted((h for h in hs if h in polys), key=lambda h: int(h, 16))
            if len(ph) >= 2 and len(ph) == len(hs):
                explode.update(h for h in ph[1:] if _plain(polys[h]))
    for h in sorted(explode):
        e = polys[h]
        n, layer = len(list(e.virtual_entities())), e.dxf.layer
        e.explode()
        actions.append({"action": "explode_polyline", "handle": h, "layer": layer, "segments": n,
                        "reason": "segment duplicated by a same-layer/linetype/colour/lineweight polyline"})
    # 2. delete zero-length LINEs and same-signature duplicate LINEs
    groups, zero = _groups(msp, q)
    lines = {e.dxf.handle: e for e in msp.query("LINE")}
    drop = {h for h in zero if h in lines}
    for v in groups.values():
        if len(v) < 2:
            continue
        by = defaultdict(list)
        for h, _ in v:
            by[sig(h)].append(h)
        for hs in by.values():
            ln = sorted((h for h in hs if h in lines), key=lambda h: int(h, 16))
            if not ln or len(hs) < 2:
                continue
            drop.update(ln if len(ln) < len(hs) else ln[1:])    # keep the polyline, else the oldest LINE
    for h in sorted(drop):
        e = lines[h]
        s, t = e.dxf.start, e.dxf.end
        actions.append({"action": "delete_line", "handle": h, "layer": e.dxf.layer,
                        "linetype": e.dxf.get("linetype", "BYLAYER"), "color": e.dxf.get("color", 256),
                        "start": [round(s.x, 3), round(s.y, 3)], "end": [round(t.x, 3), round(t.y, 3)],
                        "reason": "zero-length" if h in zero else "same-signature duplicate"})
        msp.delete_entity(e)
    log(f"cleanup: {len(explode)} polylines exploded, {len(drop)} zero-length/duplicate LINEs removed, "
        f"{skipped} cross-layer coincident groups left for review (GEO-006)")
    return actions


def restore_deleted(doc, actions) -> int:
    """Undo the LINE deletions of a cleanup log on a document (exploded polylines stay as equivalent LINEs)."""
    msp = doc.modelspace()
    n = 0
    for a in actions:
        if a.get("action") == "delete_line":
            msp.add_line(a["start"], a["end"], dxfattribs={"layer": a["layer"], "linetype": a.get("linetype", "BYLAYER"),
                                                           "color": a.get("color", 256)})
            n += 1
    return n
