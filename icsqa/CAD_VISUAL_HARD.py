"""CAD_VISUAL_HARD - "hardcore visual audit": collisions in PRINTED space (paper mm, per sheet).

Every model segment is clipped to each viewport window and transformed to paper; paper-space linework is used as is.
Classes: leader (top-level entities on leader_layers + LEADER/MULTILEADER; block content is linework), dimension line/extension (DIMENSION virtual LINEs),
linework (everything else except hatch fills), text boxes (font metrics, all printed text incl. dimension text).

HVA-001 leader crosses text (not its own)          HVA-002 leaders cross each other
HVA-003 dimension/extension line crosses text       HVA-004 leader crosses dimension/extension line
HVA-005 linework crosses text                       HVA-006 text clearance < min (touching)
HVA-007 leader start in empty space (not on a line, hatch or face closed within 50 mm on 4 sides)
                                                             HVA-008 text clipped by viewport edge
HVA-009 leader through > N lines                    HVA-010 text on a hatch pattern (unless WIPEOUT-masked)
Usage: python -m icsqa.CAD_VISUAL_HARD file.dxf
"""
from __future__ import annotations

import fnmatch
import math
import sys
from collections import defaultdict

from shapely import LineString, Point, Polygon, box
from shapely.strtree import STRtree

from icsqa.collect import Drawing, load
from icsqa.core import Check, Finding, Rules

M = "CAD_VISUAL_HARD"


def F(R: Rules, rid, msg, ev, **kw) -> Finding:
    kw.setdefault("category", R.cat(rid))
    kw.setdefault("severity", R.sev(rid))
    return Finding(rid, kw.pop("severity"), msg, ev, method=R.by_id[rid]["method"], **kw)


def _is_leader_layer(layer, pats):
    return any(fnmatch.fnmatchcase(layer, p) for p in pats)


def _segs_of(e):
    """Yield ((x1, y1), (x2, y2)) of an entity's linework: LINE, LWPOLYLINE, LEADER, ARC, CIRCLE, ELLIPSE, SPLINE, POLYLINE."""
    t = e.dxftype()
    if t == "LINE":
        yield (e.dxf.start.x, e.dxf.start.y), (e.dxf.end.x, e.dxf.end.y)
    elif t == "LWPOLYLINE":
        pts = [(p[0], p[1]) for p in e.get_points("xy")]
        if e.closed and len(pts) > 2:
            pts.append(pts[0])
        yield from zip(pts, pts[1:])
    elif t == "LEADER":
        pts = [(v.x, v.y) for v in e.vertices]
        yield from zip(pts, pts[1:])
    elif t in ("SPLINE", "ELLIPSE", "POLYLINE", "CIRCLE"):
        try:                                    # curves flattened to <= 5 drawing units chord error
            from ezdxf import path as _path
            pts = [(v.x, v.y) for v in _path.make_path(e).flattening(5.0)]
            yield from zip(pts, pts[1:])
        except Exception:  # noqa: BLE001
            return
    elif t == "ARC":
        c, r = e.dxf.center, e.dxf.radius
        a0, a1 = math.radians(e.dxf.start_angle), math.radians(e.dxf.end_angle)
        if a1 < a0:
            a1 += 2 * math.pi
        n = max(2, int((a1 - a0) / 0.2))
        pts = [(c.x + r * math.cos(a0 + (a1 - a0) * i / n), c.y + r * math.sin(a0 + (a1 - a0) * i / n))
               for i in range(n + 1)]
        yield from zip(pts, pts[1:])


def collect_paper_segments(d: Drawing, R: Rules):
    """{layout: [(cls, handle, LineString paper)]}, cls in leader|dim|line. Plus leader start dots."""
    P = R.rules["params"]
    lpats = P.get("leader_layers", ["*-ANNO*"])
    model = []           # (cls, handle, (a, b))
    dots = []            # (handle, (x, y)) leader start markers in model
    msp = d.doc.modelspace()
    for e in msp:
        t = e.dxftype()
        if t == "DIMENSION":
            try:
                for v in e.virtual_entities():
                    for a, b in _segs_of(v):
                        model.append(("dim", e.dxf.handle, (a, b)))
            except Exception:  # noqa: BLE001
                pass
        elif t == "INSERT":
            try:
                for v in flat_insert(e):
                    if v.dxftype() in ("LINE", "LWPOLYLINE", "ARC", "SPLINE", "ELLIPSE", "POLYLINE", "CIRCLE"):
                        cls = "line"            # block content (symbols, base drawing, stair arrows) is linework
                        for a, b in _segs_of(v):
                            model.append((cls, e.dxf.handle, (a, b)))
            except Exception:  # noqa: BLE001
                pass
        elif t == "CIRCLE" and _is_leader_layer(e.dxf.layer, lpats) and e.dxf.radius < 100:
            dots.append((e.dxf.handle, (e.dxf.center.x, e.dxf.center.y)))     # leader start dot, not linework
        elif t in ("LINE", "LWPOLYLINE", "ARC", "LEADER", "SPLINE", "ELLIPSE", "POLYLINE", "CIRCLE"):
            cls = "leader" if (t == "LEADER" or _is_leader_layer(e.dxf.layer, lpats)) else "line"
            for a, b in _segs_of(e):
                model.append((cls, e.dxf.handle, (a, b)))
    out = defaultdict(list)
    geoms = [LineString(s) for _, _, s in model]
    tree = STRtree(geoms) if geoms else None
    for v in d.vps:
        if tree is None:
            break
        mb = box(*v.model_box())
        for i in tree.query(mb, predicate="intersects").tolist():
            cls, h, _ = model[i]
            g = geoms[i].intersection(mb)
            if g.is_empty or g.length == 0:
                continue
            parts = list(g.geoms) if hasattr(g, "geoms") else [g]
            for p in parts:
                if p.geom_type != "LineString":
                    continue
                pp = [v.to_paper(x, y) for x, y in p.coords]
                out[v.layout].append((cls, h, LineString(pp)))
    for ps in d.layouts:
        for e in ps:
            t = e.dxftype()
            if t in ("LINE", "LWPOLYLINE", "ARC", "LEADER", "SPLINE", "ELLIPSE", "POLYLINE", "CIRCLE"):
                cls = "leader" if (t == "LEADER" or _is_leader_layer(e.dxf.layer, lpats)) else "line"
                if e.dxf.layer in P.get("hva_ignore_layers", []):
                    continue
                for a, b in _segs_of(e):
                    out[ps.name].append((cls, e.dxf.handle, LineString([a, b])))
            elif t == "DIMENSION":
                for vv in e.virtual_entities():
                    for a, b in _segs_of(vv):
                        out[ps.name].append(("dim", e.dxf.handle, LineString([a, b])))
    return out, dots, model


class _Order:
    """Draw order of one space: storage position (what viewport regen uses) AND SORTENTSTABLE / handle order
    (what AutoCAD uses when draw order is set). A mask counts only if both orders agree."""

    def __init__(self, space):
        self.m = {h: int(sh, 16) for h, sh in space.get_redraw_order()}
        self.pos = {e.dxf.handle: i for i, e in enumerate(space)}

    def __call__(self, h):
        return _Key(self.pos.get(h, -1), self.m.get(h, int(h, 16)))


class _Key(tuple):
    def __new__(cls, pos, srt):
        return super().__new__(cls, (pos, srt))

    def __lt__(self, o):
        return self[0] < o[0] and self[1] < o[1]

    def __gt__(self, o):
        return self[0] > o[0] and self[1] > o[1]


def draw_order(space):
    return _Order(space)


def collect_masks(d: Drawing):
    """WIPEOUT text masks per layout: [(polygon paper, regen order, space)]."""
    out = defaultdict(list)
    msp = d.doc.modelspace()
    om = draw_order(msp)
    for e in msp.query("WIPEOUT"):
        pts = [(v.x, v.y) for v in e.boundary_path_wcs()]
        cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        for v in d.vps:
            if v.contains(cx, cy):
                out[v.layout].append((Polygon([v.to_paper(*p) for p in pts]), om(e.dxf.handle), "model"))
    for ps in d.layouts:
        op = draw_order(ps)
        for e in ps.query("WIPEOUT"):
            out[ps.name].append((Polygon([(v.x, v.y) for v in e.boundary_path_wcs()]), op(e.dxf.handle), "paper"))
    return out


def flat_insert(e, depth=0):
    """Virtual entities of an INSERT with nested INSERTs exploded (owner base plans nest walls in blocks)."""
    for v in e.virtual_entities():
        if v.dxftype() == "INSERT" and depth < 6:
            try:
                yield from flat_insert(v, depth + 1)
            except Exception:  # noqa: BLE001
                continue
        else:
            yield v


def collect_hatches(d: Drawing, R: Rules):
    """Pattern (non-solid) hatch areas per layout in paper mm: [(polygon, handle, space)]."""
    from ezdxf import path as _path
    from shapely import Polygon as _P, make_valid
    from shapely.ops import unary_union
    ign = set(R.param("hva_ignore_layers", []) or []) | {"G-LOGO"}
    out = defaultdict(list)

    def polys(e):
        rings = []
        for p in _path.from_hatch(e):
            pts = [(v.x, v.y) for v in p.flattening(1.0)]
            if len(pts) >= 3:
                rings.append(_P(pts))
        if not rings:
            return None
        g = None
        for r in sorted(rings, key=lambda r: -abs(r.area)):     # even-odd: holes inside outer rings
            r = make_valid(r)
            g = r if g is None else (g.difference(r) if g.contains(r) else unary_union([g, r]))
        return g

    def all_hatches():
        msp = d.doc.modelspace()
        yield from msp.query("HATCH")
        for ins in msp.query("INSERT"):
            try:
                for v in flat_insert(ins):
                    if v.dxftype() == "HATCH":
                        v.dxf.handle = ins.dxf.handle          # virtual: report against its INSERT
                        yield v
            except Exception:  # noqa: BLE001
                continue

    for e in all_hatches():
        if e.dxf.solid_fill or e.dxf.layer in ign:
            continue
        g = polys(e)
        if g is None or g.is_empty:
            continue
        for v in d.vps:
            mb = box(*v.model_box())
            if not g.intersects(mb):
                continue
            gi = g.intersection(mb)
            from shapely import affinity
            gp = affinity.affine_transform(gi, [v.scale, 0, 0, v.scale, v.cx - v.vcx * v.scale,
                                                v.cy - v.vcy * v.scale])
            out[v.layout].append((gp, e.dxf.handle, "model"))
    for ps in d.layouts:
        for e in ps.query("HATCH"):
            if e.dxf.solid_fill or e.dxf.layer in ign:
                continue
            g = polys(e)
            if g is not None and not g.is_empty:
                out[ps.name].append((g, e.dxf.handle, "paper"))
    return out


def _shrink(b, m):
    return (b[0] + m, b[1] + m, b[2] - m, b[3] - m)


def run(d: Drawing, R: Rules) -> list[Check]:
    P = R.rules["params"]
    cs = {r: R.check(r, M) for r in ("HVA-001", "HVA-002", "HVA-003", "HVA-004", "HVA-005", "HVA-006", "HVA-007",
                                     "HVA-008", "HVA-009", "HVA-010")}
    o = defaultdict(list)
    segs, dots, model = collect_paper_segments(d, R)
    masks = collect_masks(d)
    hatches = collect_hatches(d, R)
    model_h = {h for _, h, _ in model}
    om = draw_order(d.doc.modelspace())
    pom = {ps.name: draw_order(ps) for ps in d.layouts}

    def masked(lay, seg_h, t, seg_model=None):
        """True if a WIPEOUT drawn after the segment and before the text covers the text box (line hidden)."""
        tb = box(*_shrink(t.box, inset))
        seg_model = (seg_h in model_h) if seg_model is None else seg_model
        for poly, mo, msp_ in masks.get(lay, ()):
            if not poly.contains(tb):
                continue
            t_after = (t.space == "paper" and msp_ == "model") or \
                (t.space == msp_ and (om if msp_ == "model" else pom[lay])(t.handle) > mo)
            if not t_after:
                continue
            if msp_ == "paper" and seg_model:
                return True
            if (msp_ == "model") == seg_model and (om if seg_model else pom[lay])(seg_h) < mo:
                return True
        return False
    inset = P.get("hva_text_inset_mm", 0.25)        # tolerance: graze of glyph box edges is not a crossing
    attach = P.get("hva_attach_mm", 1.5)            # leader end this close to a text box = its own text
    clear = P.get("hva_text_clearance_mm", 1.0)
    by_layout_text = defaultdict(list)
    for t in d.texts:
        by_layout_text[t.layout].append(t)
    for lay in [x.name for x in d.layouts]:
        T = by_layout_text.get(lay, [])
        S = segs.get(lay, [])
        tb = [box(*_shrink(t.box, inset)) for t in T]
        ttree = STRtree(tb) if tb else None
        seen = set()
        ent_len = defaultdict(float)                     # printed length per entity (curves come as many chords)
        for _, h, g in S:
            ent_len[h] += g.length
        # --- segments vs text
        if ttree is not None:
            for cls, h, g in S:
                for j in ttree.query(g, predicate="intersects").tolist():
                    t = T[j]
                    if t.handle == h:                   # dimension's own text / block's own text
                        continue
                    b = box(*t.box)
                    a, z = Point(g.coords[0]), Point(g.coords[-1])
                    if cls == "leader" and (a.distance(b) <= attach or z.distance(b) <= attach):
                        continue                        # leader attached to this text
                    if cls == "line" and t.kind in ("text", "mtext", "attrib") and ent_len[h] < 1.0:
                        continue                        # tiny symbol (tick, dot) under a tag: whole entity < 1 mm
                    rid = {"leader": "HVA-001", "dim": "HVA-003", "line": "HVA-005"}[cls]
                    if cls != "leader" and masks.get(lay) and masked(lay, h, t):
                        continue                        # hidden behind the text's WIPEOUT mask
                    key = (rid, h, t.handle, round(t.box[0]), round(t.box[1]))
                    if key in seen:
                        continue
                    seen.add(key)
                    o[rid].append(F(R, rid, f"{cls} crosses text '{t.text[:35]}'",
                                    f"{cls} #{h} through text box {tuple(round(v, 1) for v in t.box)} (paper mm)",
                                    layout=lay, handle=h, xy=t.xy, space=t.space, bbox=t.box))
        # --- text on a hatch pattern (pattern lines run through the glyphs) unless masked
        hmin = P.get("hva_hatch_overlap_mm2", 0.5)
        for hg, hh_, hsp in hatches.get(lay, ()):
            for j in (ttree.query(hg, predicate="intersects").tolist() if ttree is not None else []):
                t = T[j]
                ov = hg.intersection(box(*_shrink(t.box, inset))).area
                if ov < hmin or (masks.get(lay) and masked(lay, hh_, t, hsp == "model")):
                    continue
                o["HVA-010"].append(F(R, "HVA-010", f"text on hatch pattern: '{t.text[:35]}'",
                                      f"hatch #{hh_} under {ov:.1f} mm² of text box {tuple(round(v, 1) for v in t.box)}",
                                      layout=lay, handle=t.handle, xy=t.xy, space=t.space, bbox=t.box))
        # --- leader vs leader, leader vs dim
        L = [(h, g) for cls, h, g in S if cls == "leader"]
        D = [(h, g) for cls, h, g in S if cls == "dim"]
        if L:
            lg = [g for _, g in L]
            ltree = STRtree(lg)
            for i, (h, g) in enumerate(L):
                for j in ltree.query(g, predicate="crosses").tolist():
                    if j <= i or L[j][0] == h:
                        continue
                    p = g.intersection(lg[j])
                    if p.geom_type != "Point":
                        continue
                    ends = [Point(c) for c in (g.coords[0], g.coords[-1], lg[j].coords[0], lg[j].coords[-1])]
                    if min(e.distance(p) for e in ends) < 0.3:
                        continue                        # touching at a shared end = same leader chain
                    o["HVA-002"].append(F(R, "HVA-002", "leaders cross each other",
                                          f"#{h} x #{L[j][0]} at paper ({p.x:.1f},{p.y:.1f})", layout=lay, handle=h,
                                          xy=(p.x, p.y), space="paper", bbox=(p.x - 2, p.y - 2, p.x + 2, p.y + 2)))
            if D:
                dtree = STRtree([g for _, g in D])
                for h, g in L:
                    for j in dtree.query(g, predicate="crosses").tolist():
                        p = g.intersection(D[j][1])
                        if p.geom_type != "Point":
                            continue
                        o["HVA-004"].append(F(R, "HVA-004", "leader crosses dimension/extension line",
                                              f"leader #{h} x dim #{D[j][0]} at paper ({p.x:.1f},{p.y:.1f})",
                                              layout=lay, handle=h, xy=(p.x, p.y), space="paper",
                                              bbox=(p.x - 2, p.y - 2, p.x + 2, p.y + 2)))
        # --- leader cutting through drawing linework
        maxc = P.get("hva_leader_max_crossings", 3)
        W = [g for cls, _, g in S if cls == "line"]
        if L and W:
            wtree = STRtree(W)
            per, first = defaultdict(int), {}
            for h, g in L:                              # one leader may be several segments (polyline)
                start = Point(g.coords[0])
                first.setdefault(h, g.coords[0])
                for j in wtree.query(g, predicate="crosses").tolist():
                    p = g.intersection(W[j])
                    if p.geom_type == "Point" and p.distance(start) > 1.0:
                        per[h] += 1
            for h, n in per.items():
                if n > maxc:
                    a = first[h]
                    o["HVA-009"].append(F(R, "HVA-009", f"leader cuts through {n} drawing lines",
                                          f"leader #{h} crosses {n} linework segments (max {maxc})", layout=lay,
                                          handle=h, xy=a, space="paper", bbox=(a[0] - 2, a[1] - 2, a[0] + 2, a[1] + 2)))
        # --- text clearance (touching but not overlapping; overlaps are TXT-003/DIM-004)
        if T:
            grown = [box(t.box[0] - clear / 2, t.box[1] - clear / 2, t.box[2] + clear / 2, t.box[3] + clear / 2) for t in T]
            gtree = STRtree(grown)
            for i, t in enumerate(T):
                for j in gtree.query(grown[i], predicate="intersects").tolist():
                    if j <= i or T[j].handle == t.handle:
                        continue
                    u = T[j]
                    if box(*t.box).intersects(box(*u.box)) and box(*t.box).intersection(box(*u.box)).area > 0.05:
                        continue                        # real overlap -> already TXT-003 / DIM-004
                    gap = box(*t.box).distance(box(*u.box))
                    if gap < clear:
                        # same-line continuation of one note (left/right neighbours on a baseline) is fine
                        if abs(t.box[1] - u.box[1]) < 0.2 and abs(t.h - u.h) < 0.05 and gap > 0.3:
                            continue
                        bb = (min(t.box[0], u.box[0]), min(t.box[1], u.box[1]), max(t.box[2], u.box[2]),
                              max(t.box[3], u.box[3]))
                        o["HVA-006"].append(F(R, "HVA-006", f"text clearance {gap:.2f} mm: '{t.text[:25]}' / '{u.text[:25]}'",
                                              f"min {clear} mm", layout=lay, handle=t.handle, xy=t.xy, space=t.space,
                                              bbox=bb))
    # --- leader start at empty space (model space)
    tol_print = P.get("hva_leader_target_mm", 1.0)
    geo = [LineString(s) for cls, _, s in model if cls in ("line",)]
    from ezdxf import bbox as _bb
    for e in d.doc.modelspace().query("HATCH"):
        try:
            b = _bb.extents([e], fast=True)
            if b.has_data:
                geo.append(box(b.extmin.x, b.extmin.y, b.extmax.x, b.extmax.y).boundary)
                geo.append(box(b.extmin.x, b.extmin.y, b.extmax.x, b.extmax.y))
        except Exception:  # noqa: BLE001
            pass
    objs = []                                           # closed outlines thin in one direction (members, plates)
    lp = P.get("leader_layers", ["*-ANNO*"])
    for e in d.doc.modelspace().query("LWPOLYLINE CIRCLE"):
        if _is_leader_layer(e.dxf.layer, lp):
            continue                                    # the leader's own dot is not a target
        try:
            if e.dxftype() == "CIRCLE":
                objs.append(Point(e.dxf.center.x, e.dxf.center.y).buffer(e.dxf.radius))
            elif len(e) >= 3 and (e.closed or e[0][:2] == e[-1][:2]):
                objs.append(Polygon([(p[0], p[1]) for p in e.get_points("xy")]))
        except Exception:  # noqa: BLE001
            pass
    otree = STRtree(objs) if objs else None
    gtree = STRtree(geo) if geo else None
    face_trees = {}
    reach = P.get("hva_face_reach_mm", 50)
    def _on_object(v, x, y):
        if gtree is not None and len(gtree.query(Point(x, y).buffer(tol_print / v.scale), predicate="intersects")):
            return True
        if otree is not None:
            lim = P.get("hva_object_max_mm", 60) / v.scale
            if any(min(objs[j].bounds[2] - objs[j].bounds[0], objs[j].bounds[3] - objs[j].bounds[1]) <= lim
                   for j in otree.query(Point(x, y), predicate="within").tolist()):
                return True
        px, py = v.to_paper(x, y)                       # on a face: inside a hatch, or linework on all 4 sides
        if any(g.contains(Point(px, py)) for g, _, _ in hatches.get(v.layout, ())):
            return True
        if v.layout not in face_trees:
            W_ = [g for cls, _, g in segs.get(v.layout, []) if cls == "line"]
            face_trees[v.layout] = STRtree(W_) if W_ else None
        ft = face_trees[v.layout]
        return ft is not None and all(
            len(ft.query(LineString([(px, py), (px + dx * reach, py + dy * reach)]), predicate="intersects"))
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))

    for h, (x, y) in dots:
        vps = [v for v in d.vps if v.contains(x, y)]
        if not vps or any(_on_object(v, x, y) for v in vps):
            continue
        v = vps[0]
        px, py = v.to_paper(x, y)
        o["HVA-007"].append(F(R, "HVA-007", "leader points at empty space",
                              f"leader start #{h}: no line within {tol_print} mm, not in a hatch or a face closed "
                              f"within {reach} mm on 4 sides (printed)", layout=v.layout, handle=h, xy=(x, y),
                              space="model", bbox=(px - 2, py - 2, px + 2, py + 2)))
    # --- text clipped by viewport edge
    for t in d.texts:
        if t.space != "model":
            continue
        for v in d.vps:
            if v.layout != t.layout:
                continue
            pb = v.paper_box()
            inside_c = pb[0] <= (t.box[0] + t.box[2]) / 2 <= pb[2] and pb[1] <= (t.box[1] + t.box[3]) / 2 <= pb[3]
            if inside_c and (t.box[0] < pb[0] - 0.05 or t.box[2] > pb[2] + 0.05 or t.box[1] < pb[1] - 0.05
                             or t.box[3] > pb[3] + 0.05):
                o["HVA-008"].append(F(R, "HVA-008", f"text clipped by viewport edge: '{t.text[:35]}'",
                                      f"text box {tuple(round(a, 1) for a in t.box)} vs viewport {tuple(round(a, 1) for a in pb)}",
                                      layout=t.layout, handle=t.handle, xy=t.xy, space="model", bbox=t.box))
                break
    # --- text crossing / outside the sheet border (frame_mm, 1 mm inside)
    fx0, fy0, fx1, fy1 = R.rules["params"]["frame_mm"]
    for t in d.texts:
        b = t.box
        if b[0] < fx0 + 1 or b[1] < fy0 + 1 or b[2] > fx1 - 1 or b[3] > fy1 - 1:
            o["HVA-008"].append(F(R, "HVA-008", f"text on/outside the sheet border: '{t.text[:35]}'",
                                  f"text box {tuple(round(a, 1) for a in b)} vs border {(fx0, fy0, fx1, fy1)} (1 mm inside)",
                                  layout=t.layout, handle=t.handle, xy=t.xy, space=t.space, bbox=b))
    return [c.done(o[r]) for r, c in cs.items()]


def main(argv):
    R = Rules()
    d = load(argv[1])
    for c in run(d, R):
        per = defaultdict(int)
        for f in c.findings:
            per[f.layout] += 1
        print(f"{c.rule:8} {c.status:11} {len(c.findings):4}  {c.title}  {dict(per)}")
        for f in c.findings[:4]:
            print(f"           - [{f.severity}] {f.location()}: {f.message}")


if __name__ == "__main__":
    main(sys.argv)
