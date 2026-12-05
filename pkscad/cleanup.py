"""Geometry hygiene on our generated copy (STD-001 §22): drop zero-length and exactly duplicated LINEs.
Only LINE entities are removed; polylines are never edited. Owner source files are not touched."""
from __future__ import annotations

import math
from collections import defaultdict

from icsqa.CAD_GEOMETRY_QA import _norm, segments
from icsqa.core import Rules


def dedupe_lines(doc, log=print):
    msp = doc.modelspace()
    q = Rules().rules["params"]["dup_tol"]

    def lw(layer):
        ly = doc.layers.get(layer) if doc.layers.has_entry(layer) else None
        return ly.dxf.lineweight if ly is not None else -3

    lines = {e.dxf.handle: e for e in msp.query("LINE")}
    groups = defaultdict(list)
    zero = []
    for h, ly, s in segments(msp):
        if math.hypot(s[2] - s[0], s[3] - s[1]) < 1e-6:
            if h in lines:
                zero.append(h)
            continue
        groups[_norm(s, q)].append((h, ly))
    drop = set(zero)
    for v in groups.values():
        if len(v) < 2:
            continue
        ln = [(h, ly) for h, ly in v if h in lines]
        if not ln:
            continue                                   # polyline-only duplicates: left as they are
        keep_poly = len(ln) < len(v)
        ln.sort(key=lambda t: lw(t[1]), reverse=True)  # keep the heaviest layer
        drop.update(h for h, _ in (ln if keep_poly else ln[1:]))
    for h in drop:
        msp.delete_entity(lines[h])
    log(f"cleanup: {len(zero)} zero-length, {len(drop) - len(zero)} duplicate LINEs removed")
    return len(drop)
