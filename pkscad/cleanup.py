"""Geometry hygiene on our generated copy (STD-001 §22): drop zero-length and exactly duplicated segments.

Safety policy: only the SAME drawing line drawn twice is removed — identical layer, linetype, colour and
lineweight (`seg_sig`). Coincident segments that differ in any of these (other discipline, hidden vs cut line,
annotation over geometry) are never modified; QA reports them as GEO-006 MANUAL_REVIEW. Never decided by
lineweight alone.
- Zero-length LINEs and same-signature duplicate LINEs are deleted (the oldest handle is kept; a polyline wins).
- A straight, zero-width LWPOLYLINE sharing a segment with a same-signature polyline is exploded into LINEs on the
  same layer, then the duplicate LINE is deleted. Polylines with bulges or width are never touched.
Every action is logged (returned as a list for BUILD_MANIFEST.json) with an id, the entity identity (handle, type,
layer, linetype, colour, lineweight), the reason, and sha256 of the entity geometry before and after. Each action can
be rolled back on its own (`rollback(doc, actions, ids)`), and `verify(doc, actions)` proves after the fact that
every removed line is still drawn by a same-signature segment and every exploded polyline by its LINEs. The whole
pass is also skipped by `python -m pkscad.drawset SPEC OUT --no-cleanup`. Only the generated in-memory document is
changed; owner source files (source/) are never opened for writing. The plotted result is the PDF of the cleaned
DXF, checked by the QA gate's visual rules.
"""
from __future__ import annotations

import hashlib
import json
import math
from collections import defaultdict

from icsqa.CAD_GEOMETRY_QA import _norm, seg_sig, segments
from icsqa.core import Rules


def _attrs(e) -> dict:
    return {"layer": e.dxf.layer, "linetype": e.dxf.get("linetype", "BYLAYER"), "color": e.dxf.get("color", 256),
            "lineweight": e.dxf.get("lineweight", -1)}


def geom_hash(e) -> str:
    """sha256 of an entity's identity-relevant content: type, signature attributes and rounded coordinates."""
    if e.dxftype() == "LINE":
        s, t = e.dxf.start, e.dxf.end
        g = [[round(s.x, 3), round(s.y, 3)], [round(t.x, 3), round(t.y, 3)]]
    else:
        g = [[round(v, 3) for v in p] for p in e.get_points("xyseb")] + [bool(e.closed)]
    return hashlib.sha256(json.dumps([e.dxftype(), _attrs(e), g], sort_keys=True).encode()).hexdigest()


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
        rec = {"action": "explode_polyline", "handle": h, "type": "LWPOLYLINE", **_attrs(e),
               "points": [[round(v, 6) for v in p] for p in e.get_points("xyseb")], "closed": bool(e.closed),
               "before_sha256": geom_hash(e),
               "reason": "segment duplicated by a same-layer/linetype/colour/lineweight polyline"}
        new = e.explode()
        rec["new_handles"] = [x.dxf.handle for x in new]
        rec["segments"] = len(new)
        rec["after_sha256"] = hashlib.sha256("".join(sorted(geom_hash(x) for x in new)).encode()).hexdigest()
        actions.append(rec)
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
        actions.append({"action": "delete_line", "handle": h, "type": "LINE", **_attrs(e),
                        "start": [round(s.x, 6), round(s.y, 6)], "end": [round(t.x, 6), round(t.y, 6)],
                        "before_sha256": geom_hash(e), "after_sha256": None,
                        "reason": "zero-length" if h in zero else "same-signature duplicate"})
        msp.delete_entity(e)
    for i, a in enumerate(actions, 1):
        a["id"] = f"C{i:04d}"
    log(f"cleanup: {len(explode)} polylines exploded, {len(drop)} zero-length/duplicate LINEs removed, "
        f"{skipped} cross-layer coincident groups left for review (GEO-006)")
    return actions


def rollback(doc, actions, ids=None) -> list[str]:
    """Undo the cleanup actions whose id is in `ids` (all when None), newest first. A deleted LINE is re-added with
    its full signature (its new handle is written to the action as restored_handle); an exploded polyline is rebuilt
    from its logged points and its LINEs (including re-added ones) are removed. Returns
    the ids rolled back; an action whose rebuilt geometry hash differs from before_sha256 raises."""
    msp = doc.modelspace()
    db = doc.entitydb
    done = []
    for a in reversed(actions):
        if ids is not None and a.get("id") not in ids:
            continue
        att = {k: a[k] for k in ("layer", "linetype", "color", "lineweight") if k in a}
        if a["action"] == "delete_line":
            e = msp.add_line(a["start"], a["end"], dxfattribs=att)
            a["restored_handle"] = e.dxf.handle          # an exploded segment re-added here is removed with it
        elif a["action"] == "explode_polyline":
            back = {x["handle"]: x.get("restored_handle") for x in actions if x.get("restored_handle")}
            for h in a.get("new_handles", []):
                x = db.get(back.get(h) or h)
                if x is not None and x.is_alive:
                    msp.delete_entity(x)
            e = msp.add_lwpolyline(a["points"], format="xyseb", close=a["closed"], dxfattribs=att)
        else:
            continue
        if a.get("before_sha256") and geom_hash(e) != a["before_sha256"]:
            raise RuntimeError(f"rollback of {a.get('id')} did not restore the original geometry")
        done.append(a.get("id"))
    return done


def restore_deleted(doc, actions) -> int:
    """Backward-compatible: undo every LINE deletion of a cleanup log."""
    return len(rollback(doc, [a for a in actions if a.get("action") == "delete_line"]))


def verify(doc, actions) -> list[str]:
    """Post-cleanup proof that nothing visible was lost: every same-signature duplicate that was deleted is still
    drawn by a remaining segment with the same signature and endpoints (within dup_tol), and every exploded polyline
    segment exists as a LINE. Zero-length lines need no replacement. Returns the problems (empty = verified)."""
    msp = doc.modelspace()
    q = Rules().rules["params"]["dup_tol"]
    db = doc.entitydb
    have = defaultdict(set)
    for h, _, sg in segments(msp):
        e = db.get(h)
        if e is not None:
            have[_norm(sg, q)].add(seg_sig(e))
    bad = []
    for a in actions:
        if a["action"] == "delete_line" and a["reason"] != "zero-length":
            k = _norm((*a["start"], *a["end"]), q)
            sig = (a["layer"], str(a["linetype"]).upper(), a["color"], a["lineweight"])
            if sig not in have.get(k, ()):
                bad.append(f"{a['id']} {a['handle']}: deleted line no longer drawn by a same-signature segment")
        elif a["action"] == "explode_polyline":
            missing = [h for h in a.get("new_handles", []) if db.get(h) is None or not db.get(h).is_alive]
            gone = [h for h in missing if not any(x.get("id") != a["id"] and x.get("handle") == h for x in actions)]
            if gone:
                bad.append(f"{a['id']} {a['handle']}: exploded segments missing {gone[:3]}")
    return bad
