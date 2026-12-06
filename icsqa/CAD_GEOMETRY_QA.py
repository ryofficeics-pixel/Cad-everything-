"""CAD_GEOMETRY_QA - Geometry Analyzer: dimension truth vs geometry, dimension collisions, duplicates,
overlaps, zero-length, hatch density, cross-discipline clash candidates, missing dimensions.

Deterministic; reads only. Usage: python -m icsqa.CAD_GEOMETRY_QA file.dxf
"""
from __future__ import annotations

import math
import re
import sys
from collections import defaultdict

from icsqa.collect import Drawing, load
from icsqa.core import Check, Finding, Rules, pairs_overlapping, vps_at

M = "CAD_GEOMETRY_QA"


def F(R: Rules, rid, msg, ev, **kw) -> Finding:
    kw.setdefault("category", R.cat(rid))
    kw.setdefault("severity", R.sev(rid))
    return Finding(rid, kw.pop("severity"), msg, ev, method=R.by_id[rid]["method"], **kw)


def _sheet(d: Drawing, x, y) -> str:
    """Sheet(s) whose viewports show model point (x, y), for per-sheet classification."""
    lays = sorted({v.layout for v in vps_at(d.vps, x, y)})
    return lays[0] if len(lays) == 1 else (", ".join(lays) if lays else "Model (not shown on any sheet)")


def _paper(d: Drawing, x, y):
    """First viewport showing model point (x, y) -> (layout, paper xy, scale) or None."""
    v = vps_at(d.vps, x, y)
    if not v:
        return None
    return v[0].layout, v[0].to_paper(x, y), v[0].scale


# ------------------------------------------------------------------ segments of model geometry
def segments(msp):
    """(handle, layer, (x1, y1, x2, y2)) for LINE and LWPOLYLINE segments in model space."""
    for e in msp.query("LINE"):
        s, t = e.dxf.start, e.dxf.end
        yield e.dxf.handle, e.dxf.layer, (s.x, s.y, t.x, t.y)
    for e in msp.query("LWPOLYLINE"):
        pts = [(p[0], p[1]) for p in e.get_points("xy")]
        if e.closed and len(pts) > 2:
            pts.append(pts[0])
        for a, b in zip(pts, pts[1:]):
            yield e.dxf.handle, e.dxf.layer, (a[0], a[1], b[0], b[1])


def seg_sig(e) -> tuple:
    """What makes two coincident segments the *same* drawing line: layer, linetype, colour, lineweight.
    Coincident segments that differ in any of these may be intentional (other discipline, hidden vs cut line)."""
    return (e.dxf.layer, str(e.dxf.get("linetype", "BYLAYER")).upper(), e.dxf.get("color", 256),
            e.dxf.get("lineweight", -1))


def _norm(seg, q):
    x1, y1, x2, y2 = (round(v / q) * q for v in seg)
    return (x1, y1, x2, y2) if (x1, y1) <= (x2, y2) else (x2, y2, x1, y1)


def geometry_checks(d: Drawing, R: Rules):
    P = R.rules["params"]
    q = P["dup_tol"]
    msp = d.doc.modelspace()
    segs = list(segments(msp))

    # GEO-003 zero length
    c = R.check("GEO-003", M)
    z = [(h, ly, s) for h, ly, s in segs if math.hypot(s[2] - s[0], s[3] - s[1]) < 1e-6]
    zc = [e for e in msp.query("CIRCLE ARC") if e.dxf.radius < 1e-6]
    # zero-length geometry prints nothing (or a dot) and has no intent: probable defect, high confidence
    out = [F(R, "GEO-003", f"zero-length segment on {ly} [{_sheet(d, s[0], s[1])}]",
             f"start=end=({s[0]:.1f},{s[1]:.1f})", handle=h, xy=s[:2], layer=ly, tolerance=1e-6,
             confidence="high", classification="probable_defect") for h, ly, s in z[:50]]
    out += [F(R, "GEO-003", f"zero-radius {e.dxftype()} [{_sheet(d, e.dxf.center.x, e.dxf.center.y)}]", "radius 0",
              handle=e.dxf.handle, xy=e.dxf.center, layer=e.dxf.layer, tolerance=1e-6, confidence="high",
              classification="probable_defect") for e in zc[:20]]
    yield c.done(out, note=f"{len(segs)} segments scanned")

    # GEO-001 exact duplicates of the SAME drawing line (same layer/linetype/colour/lineweight)
    # GEO-006 coincident segments that differ in layer/linetype/colour/lineweight -> MANUAL_REVIEW (may be intended)
    db = d.doc.entitydb
    sig = {}
    for h, _, _ in segs:
        if h not in sig:
            e = db.get(h)
            sig[h] = seg_sig(e) if e is not None else ("?",)
    groups = defaultdict(list)
    for h, ly, s in segs:
        if math.hypot(s[2] - s[0], s[3] - s[1]) >= 1e-6:
            groups[_norm(s, q)].append((h, ly))
    same, cross = [], []
    for k, v in groups.items():
        if len(v) < 2:
            continue
        by = defaultdict(list)
        for h, ly in v:
            by[sig[h]].append((h, ly))
        for vv in by.values():
            if len(vv) > 1:
                same.append((k, vv))
        if len(by) > 1:
            cross.append((k, v))
    c = R.check("GEO-001", M)
    out = [F(R, "GEO-001", f"{len(v)}x duplicate segment ({v[0][1]})",
             f"handles {[h for h, _ in v][:6]} endpoints ({k[0]:.0f},{k[1]:.0f})-({k[2]:.0f},{k[3]:.0f})",
             handle=v[0][0], xy=k[:2]) for k, v in same[:200]]
    yield c.done(out, note=f"{len(same)} same-line duplicate groups (tol {q} mm)" + (" (first 200 listed)" if len(same) > 200 else ""))
    c = R.check("GEO-006", M)
    out = [F(R, "GEO-006", f"coincident segments on different layer/linetype: {sorted({str(sig[h][:2]) for h, _ in v})}",
             f"handles {[h for h, _ in v][:6]} endpoints ({k[0]:.0f},{k[1]:.0f})-({k[2]:.0f},{k[3]:.0f})",
             handle=v[0][0], xy=k[:2]) for k, v in cross[:200]]
    c.done(out, note=f"{len(cross)} cross-layer coincident groups; not modified by cleanup; human review")
    if cross:
        c.status = "MANUAL_REVIEW"
    yield c

    # GEO-002 collinear partial overlaps (same line, intervals overlap, not identical)
    c = R.check("GEO-002", M)
    lines = defaultdict(list)
    for h, ly, s in segs:
        L = math.hypot(s[2] - s[0], s[3] - s[1])
        if L < 1e-6:
            continue
        ang = math.atan2(s[3] - s[1], s[2] - s[0]) % math.pi
        nx, ny = -math.sin(ang), math.cos(ang)
        off = s[0] * nx + s[1] * ny
        ux, uy = math.cos(ang), math.sin(ang)
        t1, t2 = sorted((s[0] * ux + s[1] * uy, s[2] * ux + s[3] * uy))
        lines[(round(ang, 4), round(off / q))].append((t1, t2, h, ly, s))
    out = []
    for key, iv in lines.items():
        if len(iv) < 2:
            continue
        iv.sort()
        for a, b in zip(iv, iv[1:]):
            ov = min(a[1], b[1]) - b[0]
            same = abs(a[0] - b[0]) < q and abs(a[1] - b[1]) < q
            if ov > q and not same and a[2] != b[2]:
                # same layer/linetype/colour/lineweight = the same line drawn twice in part: probable defect.
                # A different signature (e.g. hidden over cut, other discipline) is likely intentional.
                same_sig = sig.get(a[2]) == sig.get(b[2])
                cont = min(a[1] - a[0], b[1] - b[0]) - ov < q      # one segment lies inside the other
                cls = ("probable_defect" if same_sig else "likely_intentional")
                conf = ("high" if cont else "medium") if same_sig else "medium"
                out.append(F(R, "GEO-002", f"collinear overlap {ov:.0f} mm ({a[3]} / {b[3]}) "
                             f"[{_sheet(d, *b[4][:2])}] {cls}",
                             f"handles {a[2]}, {b[2]}; signatures {'equal' if same_sig else 'differ'}; "
                             f"{'contained' if cont else 'partial'}; tol {q} mm", handle=a[2], xy=b[4][:2],
                             layer=a[3] if a[3] == b[3] else f"{a[3]} / {b[3]}", tolerance=q, confidence=conf,
                             classification=cls))
            if len(out) >= 200:
                break
    yield c.done(out)

    # GEO-004 hatch density (printed spacing)
    c = R.check("GEO-004", M)
    out = []
    lim = P["hatch_min_spacing_mm"]
    for lay in d.doc.layouts:
        for e in lay.query("HATCH"):
            if e.dxf.solid_fill or not e.pattern or not e.pattern.lines:
                continue
            sp = min((abs(ln.offset.x * -math.sin(math.radians(ln.angle)) + ln.offset.y * math.cos(math.radians(ln.angle)))
                      for ln in e.pattern.lines), default=0)
            if sp <= 0:
                continue
            from ezdxf import bbox
            bx = bbox.extents([e], fast=True)
            if not bx.has_data:
                continue
            cx, cy = bx.center.x, bx.center.y
            if lay.name == "Model":
                hits = vps_at(d.vps, cx, cy)
                if not hits:
                    continue
                printed, where = sp * hits[0].scale, hits[0].layout
            else:
                printed, where = sp, lay.name
            if printed < lim:
                out.append(F(R, "GEO-004", f"hatch '{e.dxf.pattern_name}' prints {printed:.2f} mm spacing (< {lim})",
                             f"pattern spacing {sp:.2f} model units; layout {where}", layout=where, handle=e.dxf.handle,
                             xy=(cx, cy), space="model" if lay.name == "Model" else "paper"))
    yield c.done(out)

    # GEO-005 cross-discipline clash candidates (closed outlines intersecting)
    c = R.check("GEO-005", M)
    try:
        from shapely import Polygon
        from shapely.strtree import STRtree
    except ImportError:
        yield c.skip("shapely not installed")
        return
    polys = []
    for e in msp.query("LWPOLYLINE CIRCLE"):
        disc = e.dxf.layer.split("-")[0]
        if not any(disc in pair for pair in P["clash_pairs"]):
            continue
        try:
            if e.dxftype() == "CIRCLE":
                from shapely import Point
                g = Point(e.dxf.center.x, e.dxf.center.y).buffer(e.dxf.radius, 8)
            elif e.closed and len(e) > 2:
                g = Polygon([(p[0], p[1]) for p in e.get_points("xy")])
            else:
                continue
            if g.is_valid and g.area > 1:
                polys.append((disc, e.dxf.handle, e.dxf.layer, g))
        except Exception:  # noqa: BLE001
            continue
    out = []
    if polys:
        tree = STRtree([g for *_, g in polys])
        pairs = {tuple(sorted(p)) for p in P["clash_pairs"]}
        ia, ib = tree.query([g for *_, g in polys], predicate="intersects")
        for i, j in zip(ia.tolist(), ib.tolist()):
            if i >= j:
                continue
            a, b = polys[i], polys[j]
            if tuple(sorted((a[0], b[0]))) not in pairs or a[0] == b[0]:
                continue
            inter = a[3].intersection(b[3])
            if inter.area > 1.0:
                ct = inter.centroid
                out.append(F(R, "GEO-005", f"clash candidate {a[2]} x {b[2]} ({inter.area/1e6:.4f} m2)",
                             f"handles {a[1]} & {b[1]} overlap area {inter.area:.0f} mm2", handle=a[1],
                             xy=(ct.x, ct.y), fix="Confirm with discipline coordinator; geometry overlap only"))
    yield c.done(out, note=f"{len(polys)} closed outlines in disciplines {sorted({p[0] for p in polys})}")


# ------------------------------------------------------------------ dimensions
def _num(text: str):
    t = text.replace("<>", "").strip()
    m = re.fullmatch(r"[^\d\-]*(-?\d+(?:[.,]\d+)?)\s*(mm)?[^\d]*", t)
    return float(m.group(1).replace(",", ".")) if m else None


def dimension_checks(d: Drawing, R: Rules):
    P = R.rules["params"]
    msp = d.doc.modelspace()
    dims = list(msp.query("DIMENSION"))

    # DIM-001 override text vs measured
    c = R.check("DIM-001", M)
    out, n_over = [], 0
    for e in dims:
        t = e.dxf.get("text", "")
        if t in ("", "<>") or "<>" in t:
            continue
        n_over += 1
        try:
            meas = e.get_measurement()
        except Exception:  # noqa: BLE001
            continue
        if not isinstance(meas, (int, float)):
            continue
        lfac = e.dxf.get("dimlfac", 1.0) if e.dxf.hasattr("dimlfac") else 1.0
        meas *= lfac
        v = _num(t)
        if v is None:
            out.append(F(R, "DIM-001", f"dimension text '{t}' replaces measured {meas:.0f} (non-numeric)",
                         f"measured {meas:.2f}", handle=e.dxf.handle, xy=e.dxf.defpoint, severity="MEDIUM"))
        elif abs(v - meas) > P["dim_value_tol"] and abs(v * 1000 - meas) > P["dim_value_tol"]:
            out.append(F(R, "DIM-001", f"dimension says {t} but geometry measures {meas:.1f}",
                         f"override text '{t}' vs get_measurement()={meas:.3f}", handle=e.dxf.handle,
                         xy=e.dxf.defpoint, fix="Remove override; fix geometry or dimension endpoints"))
    yield c.done(out, note=f"{len(dims)} dims, {n_over} with override text")

    # DIM-002 defpoints on geometry
    c = R.check("DIM-002", M)
    tol = P["dim_defpoint_tol"]
    grid = defaultdict(list)
    for _, _, s in segments(msp):
        for x, y in ((s[0], s[1]), (s[2], s[3])):
            grid[(round(x / tol), round(y / tol))].append((x, y))
    for e in msp.query("CIRCLE"):
        x, y = e.dxf.center.x, e.dxf.center.y
        grid[(round(x / tol), round(y / tol))].append((x, y))
    for e in msp.query("INSERT"):
        x, y = e.dxf.insert.x, e.dxf.insert.y
        grid[(round(x / tol), round(y / tol))].append((x, y))

    def on_geo(x, y):
        gx, gy = round(x / tol), round(y / tol)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for px, py in grid.get((gx + i, gy + j), ()):
                    if math.hypot(px - x, py - y) <= tol:
                        return True
        return False

    from shapely import LineString, Point
    from shapely.strtree import STRtree
    seg_geoms = [LineString([(s[0], s[1]), (s[2], s[3])]) for _, _, s in segments(msp)
                 if math.hypot(s[2] - s[0], s[3] - s[1]) > 1e-6]
    for ins in msp.query("INSERT"):          # block geometry (depth 1): dims often snap to block edges
        try:
            for v in ins.virtual_entities():
                if v.dxftype() == "LINE":
                    a, b = v.dxf.start, v.dxf.end
                    if (b - a).magnitude > 1e-6:
                        seg_geoms.append(LineString([(a.x, a.y), (b.x, b.y)]))
                elif v.dxftype() == "LWPOLYLINE":
                    pts = [(q[0], q[1]) for q in v.get_points("xy")]
                    if v.closed and len(pts) > 2:
                        pts.append(pts[0])
                    if len(pts) > 1:
                        seg_geoms.append(LineString(pts))
        except Exception:  # noqa: BLE001
            continue

    seg_tree = STRtree(seg_geoms) if seg_geoms else None

    def on_line(x, y):          # point lies on a segment (dims to mid-segment points, e.g. wall faces)
        if seg_tree is None:
            return False
        return len(seg_tree.query(Point(x, y).buffer(tol), predicate="intersects")) > 0

    def _gap(x, y):             # distance to the nearest drawn segment (inf when nothing is drawn)
        if seg_tree is None:
            return float("inf")
        p = Point(x, y)
        i = seg_tree.nearest(p)
        return float(seg_geoms[i].distance(p)) if i is not None else float("inf")

    out, checked = [], 0
    for e in dims:
        if e.dimtype not in (0, 1):
            continue
        checked += 1
        free = [(k, e.dxf.get(k)) for k in ("defpoint2", "defpoint3") if e.dxf.hasattr(k)]
        bad = [(k, p) for k, p in free if not on_geo(p.x, p.y) and not on_line(p.x, p.y)]
        if bad:
            gap = min(_gap(p.x, p.y) for _, p in bad)
            # near miss (<= 3x tol): snap error, real but cosmetic; far: dimension to a grid/axis/reference that
            # is not drawn as geometry here (often intentional) -> needs review, low confidence of a defect
            cls, conf = (("snap_error", "high") if gap <= 3 * tol else ("needs_review", "low"))
            out.append(F(R, "DIM-002", f"dimension endpoint(s) not on any vertex ({len(bad)}/2) "
                         f"[{_sheet(d, bad[0][1].x, bad[0][1].y)}] {cls}",
                         "; ".join(f"{k}=({p.x:.0f},{p.y:.0f})" for k, p in bad) + f"; nearest geometry "
                         f"{gap:.1f} mm; tol {tol} mm", handle=e.dxf.handle, xy=bad[0][1], layer=e.dxf.layer,
                         tolerance=tol, confidence=conf, classification=cls,
                         fix="Snap dimension to construction reference point (§8.1.6)"))
    yield c.done(out, note=f"{checked} linear dims; endpoint must lie within {tol} mm of a vertex or segment")

    # dimension printed geometry (text box + dim line) via virtual entities
    recs = []
    for e in dims:
        try:
            ve = list(e.virtual_entities())
        except Exception:  # noqa: BLE001
            continue
        txt = [v for v in ve if v.dxftype() == "MTEXT"]
        lns = [v for v in ve if v.dxftype() == "LINE"]
        recs.append((e, txt, lns))

    # DIM-004 dimension text vs other text (printed)
    c = R.check("DIM-004", M)
    out = []
    by = defaultdict(list)
    for t in d.texts:
        by[t.layout].append(t)
    for ln, T in by.items():
        boxes = [t.box for t in T]
        for i, j in pairs_overlapping(boxes, P["text_overlap_tol_mm"]):
            a, b = T[i], T[j]
            if "dim" not in (a.kind, b.kind) or a.handle == b.handle:
                continue
            bb = (min(a.box[0], b.box[0]), min(a.box[1], b.box[1]), max(a.box[2], b.box[2]), max(a.box[3], b.box[3]))
            out.append(F(R, "DIM-004", f"dimension text collides: '{a.text[:25]}' / '{b.text[:25]}'",
                         f"paper boxes overlap in {ln}", layout=ln, handle=a.handle, xy=a.xy, space=a.space, bbox=bb))
    yield c.done(out)

    # DIM-005 dimension lines crossing each other (model space, different dims)
    c = R.check("DIM-005", M)
    dl, owner = [], []
    for e, _, lns in recs:
        if not lns:
            continue
        main = max(lns, key=lambda v: (v.dxf.end - v.dxf.start).magnitude)     # dimension line
        dl.append(LineString([(main.dxf.start.x, main.dxf.start.y), (main.dxf.end.x, main.dxf.end.y)]))
        owner.append(e)
    out = []
    if dl:
        tree = STRtree(dl)
        ia, ib = tree.query(dl, predicate="crosses")
        for i, j in zip(ia.tolist(), ib.tolist()):
            if i < j:
                p = dl[i].intersection(dl[j])
                if p.geom_type == "Point":
                    out.append(F(R, "DIM-005", "dimension lines cross",
                                 f"dims #{owner[i].dxf.handle} & #{owner[j].dxf.handle} at ({p.x:.0f},{p.y:.0f})",
                                 handle=owner[i].dxf.handle, xy=(p.x, p.y)))
    yield c.done(out)

    # DIM-006 duplicate dimensions (same measured points)
    c = R.check("DIM-006", M)
    seen = defaultdict(list)
    for e in dims:
        if e.dimtype not in (0, 1):
            continue
        ks = []
        for k in ("defpoint2", "defpoint3"):
            if e.dxf.hasattr(k):
                p = e.dxf.get(k)
                ks.append((round(p.x), round(p.y)))
        if len(ks) == 2:
            seen[tuple(sorted(ks))].append(e.dxf.handle)
    out = [F(R, "DIM-006", f"{len(v)} dimensions on the same two points", f"handles {v}; points {k}", handle=v[0],
             xy=k[0]) for k, v in seen.items() if len(v) > 1]
    yield c.done(out)

    # DIM-007 views that need dimensions but show none
    c = R.check("DIM-007", M)
    need, exempt = [w.upper() for w in R.dims["missing_dims"]["require_words"]], [
        w.upper() for w in R.dims["missing_dims"]["exempt_words"]]
    dim_pts = [(e.dxf.defpoint.x, e.dxf.defpoint.y) for e in dims]
    out = []
    for v in d.vps:
        # view title = nearest paper text below the viewport box
        x0, y0, x1, y1 = v.paper_box()
        cand = [t for t in d.texts if t.layout == v.layout and t.space == "paper" and x0 - 5 <= (t.box[0] + t.box[2]) / 2
                <= x1 + 5 and y0 - 25 <= t.box[1] <= y0 + 5 and t.h >= 3.0]
        if not cand:          # smaller view titles inside / just below the viewport
            cand = [t for t in d.texts if t.layout == v.layout and t.space == "paper" and x0 - 5 <= t.box[0] <= x1
                    and y0 - 15 <= t.box[1] <= y1 and t.h >= 2.5 and ("1:" in t.text.replace(" ", "") or "SKALA" in
                                                                       t.text.upper() or "DETAIL" in t.text.upper())]
        title = max(cand, key=lambda t: (t.h, -abs(t.box[1] - y0))).text.upper() if cand else ""
        if not title:
            continue          # cannot classify the view -> not judged here (AI-002 / human)
        if any(w in title for w in exempt) or not any(w in title for w in need):
            continue
        if not any(v.contains(x, y) for x, y in dim_pts):
            out.append(F(R, "DIM-007", f"view '{title[:40]}' (1:{v.denom:.0f}) shows no dimensions",
                         f"0 DIMENSION entities inside viewport model window {tuple(round(a) for a in v.model_box())}",
                         layout=v.layout, handle=v.handle, xy=(v.cx, v.cy), space="paper", bbox=v.paper_box()))
    yield c.done(out, note="keyword heuristic on view titles; detail completeness itself is AI-001/human")


def run(d: Drawing, R: Rules) -> list[Check]:
    return list(geometry_checks(d, R)) + list(dimension_checks(d, R))


def main(argv):
    R = Rules()
    d = load(argv[1])
    for c in run(d, R):
        print(f"{c.rule:8} {c.status:11} {len(c.findings):4}  {c.title}  {c.note}")
        for f in c.findings[:3]:
            print(f"           - [{f.severity}] {f.location()}: {f.message}")


if __name__ == "__main__":
    main(sys.argv)
