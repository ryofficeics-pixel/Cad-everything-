"""Automatic declutter before release (STD-001 A2): move leader notes to collision-free positions and mask text
that sits on linework, using the same printed-space geometry as the icsqa hardcore visual audit.

1. Leader notes (dot + leader + horizontal tail + text, as drawn by View.label) whose leader/tail/text collide
   with other text, dimensions, other leaders or too much linework are moved: the target point (dot) never moves,
   only the elbow/text, searched on a polar grid in paper mm and scored with the HVA rules.
2. Text still crossed by drawing linework gets a WIPEOUT mask (0.7 mm halo, frame off) drawn after the linework
   and before the text (SORTENTSTABLE), the normal CAD text-mask. Dimension lines through text are NOT masked:
   those stay HVA-003 findings for a person to fix.
Nothing is hidden from the audit: icsqa re-checks the result, and masks are honoured only when the draw order
really puts the mask between the line and the text.
"""
from __future__ import annotations

import math
from collections import defaultdict

from ezdxf.enums import TextEntityAlignment as TA
from shapely import LineString, Point, box
from shapely.strtree import STRtree

from icsqa.CAD_VISUAL_HARD import _shrink, collect_hatches, collect_paper_segments
from icsqa.collect import from_doc
from icsqa.core import Rules

INSET, CLEAR, MARGIN = 0.0, 1.0, 1.5           # mm printed (INSET = icsqa hva_text_inset_mm)
RADII = (5, 7, 9, 12, 15, 19, 24, 30, 38)       # mm printed
ANGLES = range(0, 360, 10)
HALO = 0.7


def _to_model(v, px, py):
    s = v.scale
    return (v.vcx + (px - v.cx) / s, v.vcy + (py - v.cy) / s)


def _near(p, q, tol):
    return abs(p[0] - q[0]) <= tol and abs(p[1] - q[1]) <= tol


def find_labels(doc):
    """[(dot, leader LINE, tail LINE, TEXT)] for View.label style notes in model space."""
    msp = doc.modelspace()
    anno = [e for e in msp if e.dxf.layer == "A-ANNO"]
    lines = [e for e in anno if e.dxftype() == "LINE"]
    texts = [e for e in msp.query("TEXT")]
    out = []
    for c in (e for e in anno if e.dxftype() == "CIRCLE" and e.dxf.radius < 100):
        a = (c.dxf.center.x, c.dxf.center.y)
        tol = max(1.0, c.dxf.radius * 0.05)
        for L in lines:
            s, e = (L.dxf.start.x, L.dxf.start.y), (L.dxf.end.x, L.dxf.end.y)
            if _near(s, a, tol):
                b = e
            elif _near(e, a, tol):
                b = s
            else:
                continue
            tail = None
            for T in lines:
                if T is L:
                    continue
                ts, te = (T.dxf.start.x, T.dxf.start.y), (T.dxf.end.x, T.dxf.end.y)
                if _near(ts, b, tol) and abs(te[1] - ts[1]) < tol:
                    tail = (T, te)
                    break
            if tail is None:
                continue
            T, te = tail
            right = te[0] >= b[0]
            best, bd = None, 1e18
            for t in texts:
                al, p, _ = t.get_placement()
                if al not in (TA.MIDDLE_LEFT, TA.MIDDLE_RIGHT) or abs(p[1] - te[1]) > tol * 4:
                    continue
                dx = (p[0] - te[0]) if right else (te[0] - p[0])
                if 0 <= dx < abs(te[0] - b[0]) and dx < bd:
                    best, bd = t, dx
            if best is not None:
                out.append({"dot": c, "lead": L, "tail": T, "text": best, "a": a, "b": b, "te": te, "gap": bd})
            break
    return out


class Field:
    """Printed-space obstacles of one layout; moved labels override their old geometry."""

    def __init__(self, segs, texts, hatches=()):
        self.hat = [g for g, _, _ in hatches]
        self.ht = STRtree(self.hat) if self.hat else None
        self.segs = segs
        self.texts = texts
        self.tg = STRtree([g for _, _, g in segs]) if segs else None
        self.tb = [box(*_shrink(t.box, INSET)) for t in texts]
        self.tt = STRtree(self.tb) if self.tb else None
        self.dead = set()                   # handles whose original geometry no longer exists
        self.extra = []                     # (cls, handle, geometry) of moved labels ("text" = box)

    def cost(self, own, lead, tail, tbox, vbox):
        v = 0.0
        if not box(*vbox).contains(tbox) or not box(*vbox).contains(tail):
            return 1e6
        grown = tbox.buffer(CLEAR, join_style=2)
        lt = [lead, tail]
        if self.ht is not None:                         # text on a hatch pattern is unreadable
            for j in self.ht.query(tbox, predicate="intersects").tolist():
                if self.hat[j].intersection(tbox).area > 0.3:
                    v += 80
        if self.tg is not None:
            for j in self.tg.query(grown, predicate="intersects").tolist():
                cls, h, g = self.segs[j]
                if h in own or h in self.dead:
                    continue
                v += 100 if cls in ("dim", "leader") else 60
            for line in lt:
                n = 0
                for j in self.tg.query(line, predicate="intersects").tolist():
                    cls, h, g = self.segs[j]
                    if h in own or h in self.dead:
                        continue
                    p = line.intersection(g)
                    if p.is_empty:
                        continue
                    if cls in ("dim", "leader"):
                        if line is lead and p.distance(Point(lead.coords[0])) < 0.3:
                            continue                # shares the target point
                        v += 100
                    elif p.geom_type == "Point" and p.distance(Point(lead.coords[0])) > 1.0:
                        n += 1
                v += (100 + n) if n > 3 else 3 * n
        if self.tt is not None:
            for j in self.tt.query(tbox.buffer(CLEAR + INSET + 0.15, join_style=2), predicate="intersects").tolist():
                t = self.texts[j]
                if t.handle not in own and t.handle not in self.dead:
                    v += 100
            for line in lt:
                for j in self.tt.query(line, predicate="intersects").tolist():
                    t = self.texts[j]
                    if t.handle not in own and t.handle not in self.dead:
                        v += 100
        for cls, h, g in self.extra:
            if h in own:
                continue
            if cls == "text":
                if g.intersects(grown):
                    v += 100
                if g.intersects(lead) or g.intersects(tail):
                    v += 100
            else:
                if g.intersects(grown):
                    v += 100
                for line in lt:
                    p = line.intersection(g)
                    if not p.is_empty and p.distance(Point(lead.coords[0])) > 0.3:
                        v += 100
        return v


def _geom(a, b, side, w, hh, gap, tl):
    te = (b[0] + side * tl, b[1])
    x0 = te[0] + gap if side > 0 else te[0] - gap - w
    return LineString([a, b]), LineString([b, te]), box(x0, b[1] - hh / 2, x0 + w, b[1] + hh / 2), te


def relocate_labels(doc, R=None, log=print):
    R = R or Rules()
    d = from_doc(doc)
    segs, _, _ = collect_paper_segments(d, R)
    hats = collect_hatches(d, R)
    by_t = defaultdict(list)
    for t in d.texts:
        by_t[t.layout].append(t)
    fields = {}
    moved = 0
    labels = find_labels(doc)
    work = []
    for lab in labels:
        v = next((v for v in d.vps if v.contains(*lab["a"])), None)
        if v is None:
            continue
        pt = next((t for t in by_t[v.layout] if t.handle == lab["text"].dxf.handle), None)
        if pt is None:
            continue
        f = fields.get(v.layout) or fields.setdefault(v.layout, Field(segs.get(v.layout, []), by_t[v.layout],
                                                                         hats.get(v.layout, [])))
        a, b, te = v.to_paper(*lab["a"]), v.to_paper(*lab["b"]), v.to_paper(*lab["te"])
        side = 1 if te[0] >= b[0] else -1
        w, hh = pt.box[2] - pt.box[0], pt.box[3] - pt.box[1]
        gap, tl = lab["gap"] * v.scale, abs(te[0] - b[0])
        own = {lab[k].dxf.handle for k in ("dot", "lead", "tail", "text")}
        pb = v.paper_box()
        vbox = (pb[0] + MARGIN, pb[1] + MARGIN, pb[2] - MARGIN, pb[3] - MARGIN)
        lead, tail, tb, _ = _geom(a, b, side, w, hh, gap, tl)
        c0 = f.cost(own, lead, tail, tb, vbox)
        work.append((c0, lab, v, f, a, b, side, w, hh, gap, tl, own, vbox))
    work.sort(key=lambda x: -x[0])
    for c0, lab, v, f, a, b, side, w, hh, gap, tl, own, vbox in work:
        lead, tail, tb, _ = _geom(a, b, side, w, hh, gap, tl)
        c0 = f.cost(own, lead, tail, tb, vbox)          # neighbours may have moved
        if c0 < 1:
            continue
        best = (c0, None)
        for r in RADII:
            for ang in ANGLES:
                nb = (a[0] + r * math.cos(math.radians(ang)), a[1] + r * math.sin(math.radians(ang)))
                for sd in (1, -1):
                    if (nb[0] - a[0]) * sd < -1:   # tail points back over the leader
                        continue
                    L2, T2, B2, te2 = _geom(a, nb, sd, w, hh, gap, tl)
                    c = f.cost(own, L2, T2, B2, vbox) + 0.15 * r
                    if c < best[0]:
                        best = (c, (nb, sd, L2, T2, B2, te2))
            if best[1] is not None and best[0] < 0.15 * r + 1:
                break                               # clean spot at this radius: shortest wins
        if best[1] is None:
            log(f"declutter: no better spot for '{lab['text'].dxf.text}' ({v.layout}, cost {c0:.0f})")
            continue
        nb, sd, L2, T2, B2, te2 = best[1]
        mb, mte = _to_model(v, *nb), _to_model(v, *te2)
        L = lab["lead"]
        if _near((L.dxf.start.x, L.dxf.start.y), lab["a"], 1e-6 + 1):
            L.dxf.end = mb
        else:
            L.dxf.start = mb
        lab["tail"].dxf.start, lab["tail"].dxf.end = mb, mte
        g = lab["gap"]
        lab["text"].set_placement((mte[0] + sd * g, mte[1]), align=TA.MIDDLE_LEFT if sd > 0 else TA.MIDDLE_RIGHT)
        f.dead |= own - {lab["dot"].dxf.handle}
        hl, ht, hx = lab["lead"].dxf.handle, lab["tail"].dxf.handle, lab["text"].dxf.handle
        f.extra += [("leader", hl, L2), ("leader", ht, T2), ("text", hx, B2)]
        moved += 1
    return moved, len(labels)


def mask_texts(doc, R=None):
    """WIPEOUT behind text that drawing linework still crosses; text re-ordered above its mask."""
    R = R or Rules()
    d = from_doc(doc)
    segs, _, model = collect_paper_segments(d, R)
    hats = collect_hatches(d, R)
    doc.set_wipeout_variables(frame=0)
    msp = doc.modelspace()
    order = {"model": {}, **{ps.name: {} for ps in d.layouts}}
    done = set()
    n = 0
    for lay in [ps.name for ps in d.layouts]:
        S = [(h, g) for cls, h, g in segs.get(lay, []) if cls == "line"]
        S += [(h, g) for g, h, _ in hats.get(lay, [])]       # hatch areas: text on pattern gets a mask too
        if not S:
            continue
        tree = STRtree([g for _, g in S])
        for t in (t for t in d.texts if t.layout == lay):
            if t.kind == "attrib" or (t.handle, lay) in done:
                continue
            tb = box(*_shrink(t.box, INSET))
            hits = [S[j][0] for j in tree.query(tb, predicate="intersects").tolist()
                    if S[j][0] != t.handle and (S[j][1].geom_type == "LineString" or S[j][1].intersection(tb).area > 0.3)]
            if not hits:
                continue
            x0, y0, x1, y1 = t.box[0] - HALO, t.box[1] - HALO, t.box[2] + HALO, t.box[3] + HALO
            if t.space == "model":
                v = next(v for v in d.vps if v.layout == lay and v.contains(*t.xy))
                pts = [_to_model(v, x, y) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
                msp.add_wipeout(pts, dxfattribs={"layer": "A-TEXT"})
                order["model"][t.handle] = None
            else:
                ps = doc.layouts.get(lay)
                ps.add_wipeout([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], dxfattribs={"layer": "A-TEXT"})
                order[lay][t.handle] = None
            done.add((t.handle, lay))
            n += 1
    for key, m in order.items():
        if not m:
            continue
        sp = msp if key == "model" else doc.layouts.get(key)
        cur = dict(sp.get_redraw_order())
        for h in m:
            e = doc.entitydb[h]
            sp.entity_space.remove(e)               # storage order: viewport regen draws in this order
            sp.entity_space.add(e)
            cur[h] = doc.entitydb.next_handle()     # SORTENTSTABLE: AutoCAD draw order, after every mask
        sp.set_redraw_order(cur)
    return n


def declutter(doc, log=print):
    R = Rules()
    tot = 0
    for _ in range(3):
        moved, nl = relocate_labels(doc, R, log)
        tot += moved
        if not moved:
            break
    nm = mask_texts(doc, R)
    log(f"declutter: {nl} leader notes, {tot} moves, {nm} text masks")
