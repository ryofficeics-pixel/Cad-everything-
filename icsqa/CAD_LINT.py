"""CAD_LINT - Rule Engine: parser health, sheet/title block/scale, layers, lineweights, linetypes, text, references.

Deterministic only. Reads the DXF; never writes it. Usage: python -m icsqa.CAD_LINT file.dxf
"""
from __future__ import annotations

import fnmatch
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from icsqa.collect import Drawing, layout_texts, load
from icsqa.core import Check, Finding, Rules, anchor, pairs_overlapping

M = "CAD_LINT"
DRAW_TYPES = "LINE LWPOLYLINE POLYLINE CIRCLE ARC HATCH TEXT MTEXT INSERT DIMENSION SOLID ELLIPSE SPLINE LEADER MULTILEADER"


def F(R: Rules, rid, msg, ev, **kw) -> Finding:
    kw.setdefault("category", R.cat(rid))
    kw.setdefault("severity", R.sev(rid))
    return Finding(rid, kw.pop("severity"), msg, ev, method=R.by_id[rid]["method"], **kw)


# ------------------------------------------------------------------ parser
def par_checks(d: Drawing, R: Rules):
    doc = d.doc
    c = R.check("PAR-001", M)
    errs = list(getattr(d.audit, "errors", []) or [])
    fixes = list(getattr(d.audit, "fixes", []) or [])
    c.done([F(R, "PAR-001", f"{len(errs)} unrecoverable DXF structure errors", "; ".join(
        str(e.message) for e in errs[:5]), severity="CRITICAL")] if errs else [], note=f"auditor fixes in memory only: {len(fixes)}")
    yield c

    c = R.check("PAR-002", M)
    u = doc.header.get("$INSUNITS", 0)
    c.done([] if u == 4 else [F(R, "PAR-002", f"$INSUNITS={u}, expected 4 (mm)", f"header $INSUNITS={u}")])
    yield c

    c = R.check("PAR-003", M)
    px = [e for lay in doc.layouts for e in lay if e.dxftype() in ("ACAD_PROXY_ENTITY",)]
    c.done([F(R, "PAR-003", f"{len(px)} proxy entities", f"handles {[e.dxf.handle for e in px[:5]]}")] if px else [])
    yield c

    c = R.check("PAR-004", M)
    out = []
    for b in doc.blocks:
        if b.block.dxf.get("flags", 0) & 12:
            p = Path(b.block.dxf.get("xref_path", ""))
            cand = [p, d.path.parent / p, d.path.parent / p.name]
            if not any(q.is_file() for q in cand if str(q)):
                out.append(F(R, "PAR-004", f"XREF '{b.name}' not found", f"xref_path='{p}' searched: "
                             + ", ".join(str(q) for q in cand)))
    c.done(out, note=f"{sum(1 for b in doc.blocks if b.block.dxf.get('flags', 0) & 12)} xrefs")
    yield c

    c = R.check("PAR-005", M)
    out = []
    names = {b.name for b in doc.blocks}
    for lay in doc.layouts:
        for e in lay.query("INSERT"):
            if e.dxf.name not in names:
                out.append(F(R, "PAR-005", f"INSERT references undefined block '{e.dxf.name}'",
                             f"INSERT name={e.dxf.name} not in BLOCKS table", layout=lay.name, handle=e.dxf.handle,
                             xy=e.dxf.insert, space="model" if lay.name == "Model" else "paper"))
    from ezdxf.audit import AuditError
    for fx in list(getattr(d.audit, "fixes", []) or []):
        if fx.code in (AuditError.UNDEFINED_BLOCK, AuditError.UNDEFINED_BLOCK_NAME):
            out.append(F(R, "PAR-005", "INSERT of undefined block removed by auditor on load",
                         f"auditor: {fx.message}"))
    c.done(out)
    yield c


# ------------------------------------------------------------------ sheet / title block
def _label_values(texts, labels: dict[str, list[str]]):
    """Map title-block field -> value text, by the nearest non-label text right of / below each label."""
    lab_of = {}
    for t in texts:
        k = t.text.strip().upper()
        for f, opts in labels.items():
            if k in [o.upper() for o in opts]:
                lab_of[id(t)] = f
    vals = {}
    for t in texts:
        f = lab_of.get(id(t))
        if not f or f in vals:
            continue
        best, bd = None, 1e9
        lx, ly = t.box[0], t.box[1]
        for u in texts:
            if u is t or id(u) in lab_of:
                continue
            dx, dy = u.box[0] - lx, ly - u.box[1]
            if -2 <= dx <= 60 and -1 <= dy <= 12 and (dx + 3 * dy) < bd:      # below or right, same cell
                best, bd = u, dx + 3 * dy
        vals[f] = best.text.strip() if best else ""
    return vals


def sheet_checks(d: Drawing, R: Rules):
    P = R.rules["params"]
    pw, ph = P["paper_mm"]
    fx0, fy0, fx1, fy1 = P["frame_mm"]
    labels = P["title_labels"]
    c1, c2, c3, c4, c5, c6, c7, c8 = (R.check(r, M) for r in
                                      ("SHT-001", "SHT-002", "SHT-003", "SHT-004", "SHT-005", "SHT-006", "SHT-007", "SHT-008"))
    o = {k: [] for k in range(1, 9)}
    numbers, sheets = Counter(), []
    total_layouts = len(d.layouts)
    for ps in d.layouts:
        n = ps.name
        w, h = ps.dxf.get("paper_width", 0), ps.dxf.get("paper_height", 0)
        if (round(w), round(h)) != (pw, ph):
            o[1].append(F(R, "SHT-001", f"paper {w:g}x{h:g} mm, expected {pw}x{ph}", f"layout {n} page setup",
                          layout=n))
        T = layout_texts(d, n, None)
        for t in T:
            b = t.box
            if b[0] < fx0 - 0.1 or b[1] < fy0 - 0.1 or b[2] > fx1 + 0.1 or b[3] > fy1 + 0.1:
                o[2].append(F(R, "SHT-002", f"text outside border: '{t.text[:40]}'",
                              f"paper box {tuple(round(v, 1) for v in b)} vs frame {P['frame_mm']}", layout=n,
                              handle=t.handle, xy=t.xy, space=t.space, bbox=b))
        for v in [v for v in d.vps if v.layout == n]:
            b = v.paper_box()
            if b[0] < fx0 - 0.1 or b[1] < fy0 - 0.1 or b[2] > fx1 + 0.1 or b[3] > fy1 + 0.1:
                o[2].append(F(R, "SHT-002", f"viewport outside border (1:{v.denom:g})",
                              f"viewport paper box {tuple(round(x, 1) for x in b)}", layout=n, handle=v.handle,
                              xy=(v.cx, v.cy), space="paper", bbox=b))
        vals = _label_values(layout_texts(d, n, "paper"), labels)
        miss = [f for f in labels if not vals.get(f)]
        if miss:
            o[3].append(F(R, "SHT-003", f"title block fields missing/empty: {', '.join(miss)}",
                          f"labels searched: {', '.join(labels[f][0] for f in miss)}", layout=n))
        num = vals.get("number", "")
        if num:
            numbers[num] += 1
            if not re.match(P["number_regex"], num):
                o[4].append(F(R, "SHT-004", f"drawing number '{num}' not PROJECT-DISC-NNN", f"regex {P['number_regex']}",
                              layout=n))
            if num != n:
                o[4].append(F(R, "SHT-004", f"drawing number '{num}' != layout name '{n}'", "title block vs layout tab",
                              layout=n))
        st = vals.get("status", "")
        if st and st not in P["statuses"]:
            o[6].append(F(R, "SHT-006", f"status '{st}' not in {P['statuses']}", "title block STATUS", layout=n))
        rv = vals.get("revision", "")
        if rv and not re.match(P["revision_regex"], rv, re.I):
            o[6].append(F(R, "SHT-006", f"revision '{rv}' malformed", f"regex {P['revision_regex']}", layout=n))
        sh = vals.get("sheet", "")
        m = re.match(r"^\s*(\d+)\s*/\s*(\d+)\s*$", sh)
        if sh and not m:
            o[5].append(F(R, "SHT-005", f"sheet field '{sh}' not 'n / N'", "title block LEMBAR/SHEET", layout=n))
        elif m:
            sheets.append((n, int(m.group(1)), int(m.group(2))))
        # scales
        vps = [v for v in d.vps if v.layout == n]
        denoms = set()
        alltxt = " ".join(t.text for t in layout_texts(d, n, "paper")).replace(" ", "")
        for v in vps:
            dn = v.denom
            near = min(P["preferred_scales"], key=lambda s: abs(s - dn) / s)
            if abs(near - dn) / near > P["scale_tol"]:
                o[7].append(F(R, "SHT-007", f"viewport scale 1:{dn:.2f} is not a preferred scale",
                              f"view_height/height = {v.vh:.1f}/{v.h:.2f}; nearest 1:{near}", layout=n,
                              handle=v.handle, xy=(v.cx, v.cy), space="paper", bbox=v.paper_box()))
                continue
            denoms.add(near)
            if f"1:{near}" not in alltxt:
                o[8].append(F(R, "SHT-008", f"scale 1:{near} of viewport not stated on sheet",
                              f"no text '1 : {near}' / '1:{near}' in layout", layout=n, handle=v.handle,
                              xy=(v.cx, v.cy), space="paper", bbox=v.paper_box()))
        sc = vals.get("scale", "").upper().replace(" ", "")
        if len(denoms) > 1 and sc and "ASSHOWN" not in sc and "TERTERA" not in sc:
            o[8].append(F(R, "SHT-008", f"mixed scales {sorted(denoms)} but title block scale '{vals.get('scale')}'",
                          "expected AS SHOWN (A1)", layout=n))
        if len(denoms) == 1 and sc and "ASSHOWN" not in sc and f"1:{next(iter(denoms))}" not in sc:
            o[8].append(F(R, "SHT-008", f"title block scale '{vals.get('scale')}' != viewport 1:{next(iter(denoms))}",
                          "title block vs viewport", layout=n))
    for num, k in numbers.items():
        if k > 1:
            o[4].append(F(R, "SHT-004", f"drawing number '{num}' used on {k} layouts", "title block numbers"))
    if sheets:
        tots = {t for _, _, t in sheets}
        idx = Counter(i for _, i, _ in sheets)
        if len(tots) > 1 or (tots and next(iter(tots)) != total_layouts):
            o[5].append(F(R, "SHT-005", f"sheet totals {sorted(tots)} vs {total_layouts} layouts", "LEMBAR n / N"))
        for i, k in idx.items():
            if k > 1:
                o[5].append(F(R, "SHT-005", f"sheet index {i} used {k} times", "LEMBAR n / N"))
    for k, c in zip(range(1, 9), (c1, c2, c3, c4, c5, c6, c7, c8)):
        yield c.done(o[k])


# ------------------------------------------------------------------ layers / lineweight / linetype / colour
def _cls(LS, name):
    for cl in LS["classes"]:
        if fnmatch.fnmatchcase(name, cl["match"]):
            return cl
    return None


def layer_checks(d: Drawing, R: Rules):
    LS, doc = R.layers, d.doc
    used = Counter()
    for lay in doc.layouts:
        for e in lay.query(DRAW_TYPES):
            used[e.dxf.layer] += 1
    for b in doc.blocks:
        if b.block_record.is_any_layout:
            continue
        for e in b:
            used[e.dxf.layer] += 0          # referenced in blocks: not unused, not counted

    c = R.check("LAY-001", M)
    rx = re.compile(LS["name_regex"])
    bad = [ly.dxf.name for ly in doc.layers if ly.dxf.name not in LS["exempt"] and not rx.match(ly.dxf.name)]
    c.done([F(R, "LAY-001", f"layer '{n}' violates DISCIPLINE-ELEMENT naming", f"regex {LS['name_regex']}; "
              f"{used.get(n, 0)} entities") for n in bad])
    yield c

    c = R.check("LAY-002", M)
    out = []
    for lay in doc.layouts:
        ents = [e for e in lay.query(DRAW_TYPES) if e.dxf.layer == "0"]
        if ents:
            e = ents[0]
            xy = anchor(e)
            out.append(F(R, "LAY-002", f"{len(ents)} entities on layer 0 in {lay.name}",
                         f"types {dict(Counter(x.dxftype() for x in ents))}; first #{e.dxf.handle}", layout=lay.name,
                         handle=e.dxf.handle, xy=xy[:2] if xy is not None else None,
                         space="model" if lay.name == "Model" else "paper"))
    yield c.done(out)

    c3, c5 = R.check("LAY-003", M), R.check("LAY-005", M)
    o3, o5 = [], []
    for ly in doc.layers:
        n = ly.dxf.name
        if n in LS["exempt"]:
            continue
        lw, lt = ly.dxf.lineweight, ly.dxf.linetype.upper()
        cl = _cls(LS, n)
        if lw not in LS["approved_lineweights"]:
            o3.append(F(R, "LAY-003", f"layer '{n}' lineweight {lw} not in ISO office palette",
                        f"lineweight={lw} (1/100 mm; negative = default/ByBlock)"))
        elif cl and lw not in cl["lw"]:
            o3.append(F(R, "LAY-003", f"layer '{n}' lineweight {lw/100:.2f} mm, class '{cl['match']}' wants "
                        f"{[x/100 for x in cl['lw']]}", "CAD_LAYER_STANDARD.yaml classes"))
        if cl and lt not in cl["lt"]:
            o5.append(F(R, "LAY-005", f"layer '{n}' linetype {lt}, class '{cl['match']}' wants {cl['lt']}",
                        "CAD_LAYER_STANDARD.yaml classes"))
    yield c3.done(o3)

    c = R.check("LAY-004", M)
    cnt, first, lyr = Counter(), {}, defaultdict(set)
    exempt = set(R.param("bylayer_exempt_layers", []) or [])
    for lay in doc.layouts:
        for e in lay.query(DRAW_TYPES):
            if e.dxf.layer in exempt:
                continue
            for prop, dflt in (("color", 256), ("lineweight", -1), ("linetype", "BYLAYER")):
                v = e.dxf.get(prop, dflt)
                if (v.upper() if isinstance(v, str) else v) != dflt:
                    k = (lay.name, prop)
                    cnt[k] += 1
                    first.setdefault(k, e)
                    lyr[k].add(e.dxf.layer)
    out = []
    for (ln, prop), k in cnt.items():
        e = first[(ln, prop)]
        # an explicit property is a drafting-standard deviation, not a geometric defect; whether it is intended
        # (e.g. a highlight colour) is a human call -> needs_review; the count itself is certain
        lys = sorted(lyr[(ln, prop)])
        out.append(F(R, "LAY-004", f"{k} entities with explicit {prop} in {ln} (layers {', '.join(lys[:5])})",
                     f"first #{e.dxf.handle} {e.dxftype()} {prop}={e.dxf.get(prop)}", layout=ln, handle=e.dxf.handle,
                     layer=", ".join(lys[:5]), tolerance=0.0, confidence="high", classification="needs_review"))
    yield c.done(out)
    yield c5.done(o5)

    yield from linetype_print_check(d, R)

    c = R.check("LAY-006", M)
    unused = [ly.dxf.name for ly in doc.layers if ly.dxf.name not in LS["exempt"] and ly.dxf.name not in used]
    yield c.done([F(R, "LAY-006", f"{len(unused)} unused layers", ", ".join(unused[:20]))] if unused else [])


# ------------------------------------------------------------------ text
def text_checks(d: Drawing, R: Rules):
    P = R.rules["params"]
    c = R.check("TXT-001", M)
    small = [t for t in d.texts if t.h < P["min_text_mm"] - 1e-3]
    yield c.done([F(R, "TXT-001", f"printed text {t.h:.2f} mm < {P['min_text_mm']}: '{t.text[:40]}'",
                    f"{t.kind} height through {'viewport' if t.space == 'model' else 'paper'} = {t.h:.3f} mm",
                    layout=t.layout, handle=t.handle, xy=t.xy, space=t.space, bbox=t.box) for t in small],
                 note=f"{len(d.texts)} printed text instances")

    c = R.check("TXT-002", M)
    used = {t.style for t in d.texts}
    out = []
    for st in d.doc.styles:
        if st.dxf.name not in used:
            continue
        font = Path(st.dxf.get("font", "")).stem.lower().replace(" ", "").replace("-regular", "")
        if not any(font.startswith(a) for a in P["approved_fonts"]):
            out.append(F(R, "TXT-002", f"style '{st.dxf.name}' uses font '{st.dxf.font}'",
                         f"approved: {P['approved_fonts']}"))
    yield c.done(out, note="only styles referenced by printed text")

    # TXT-006: the font the renderer really uses (substitution) and glyph coverage of every printed character
    c = R.check("TXT-006", M)
    out = []
    try:
        from ezdxf.fonts import fonts
        fm = fonts.font_manager
        chars = {}
        for t in d.texts:
            chars.setdefault(t.style, set()).update(ch for ch in t.text if not ch.isspace() and ch != "|")
        metric_ok = {"arial": "liberation sans", "helvetica": "liberation sans", "times": "liberation serif",
                     "timesnewroman": "liberation serif", "couriernew": "liberation mono"}
        for st in d.doc.styles:
            name = st.dxf.name
            if name not in chars:
                continue
            fname = st.dxf.get("font", "") or "txt"
            stem = Path(fname).stem.lower().replace(" ", "").replace("-regular", "")
            if Path(fname).suffix.lower() in ("", ".shx"):
                out.append(F(R, "TXT-006", f"style '{name}' uses SHX/shape font '{fname}': not verifiable here",
                             "SHX fonts need native CAD (NAT-001)", severity="INFO"))
                continue
            face = fm.get_font_face(fname)
            fam = (face.family or "").lower()
            if not fm.has_font(fname) or (stem.split("-")[0] not in fam.replace(" ", "") and
                                          metric_ok.get(stem.split("-")[0]) != fam):
                out.append(F(R, "TXT-006", f"style '{name}': font '{fname}' not available, renderer substitutes "
                             f"'{face.family}' (different metrics)", f"ezdxf font manager -> {face.filename}",
                             severity="MEDIUM"))
            elif metric_ok.get(stem.split("-")[0]) == fam:
                out.append(F(R, "TXT-006", f"style '{name}': '{fname}' rendered with metric-compatible '{face.family}'",
                             "same advance widths; glyph shapes differ slightly", severity="INFO"))
            cmap = fm.get_ttf_font(face.filename).getBestCmap()
            miss = sorted(ch for ch in chars[name] if ord(ch) not in cmap)
            if miss:
                out.append(F(R, "TXT-006", f"style '{name}': glyphs missing in '{face.family}': {''.join(miss)[:40]}",
                             f"cmap of {face.filename} lacks U+{', U+'.join('%04X' % ord(ch) for ch in miss[:8])}",
                             severity="HIGH"))
        yield c.done(out, note=f"{len(chars)} styles, {sum(len(v) for v in chars.values())} distinct characters")
    except Exception as ex:  # noqa: BLE001
        yield c.skip(f"font inspection failed: {ex}")

    # XSH-001: title-block texts shared by >= 80 % of sheets must be on every sheet (rev, status, names, project)
    c = R.check("XSH-001", M)
    out = []
    names = [lay.name for lay in d.layouts]
    tb = {n: {t.text.strip() for t in d.texts if t.layout == n and t.space == "paper"} for n in names}
    if len(names) >= 3:
        from collections import Counter as _C
        cnt = _C(x for v in tb.values() for x in v)
        common = {x for x, k in cnt.items() if k >= 0.8 * len(names) and k < len(names)}
        for n in names:
            miss = sorted(x for x in common if x not in tb[n])
            if miss:
                out.append(F(R, "XSH-001", f"{len(miss)} set-wide title-block entries missing: {miss[:4]}",
                             f"present on >= 80 % of {len(names)} sheets", layout=n, space="paper"))
    yield c.done(out, note=f"{len(names)} sheets compared")

    c = R.check("TXT-003", M)
    out = []
    by = {}
    for t in d.texts:
        if t.kind != "dim":
            by.setdefault(t.layout, []).append(t)
    for ln, T in by.items():
        for i, j in pairs_overlapping([t.box for t in T], P["text_overlap_tol_mm"]):
            a, b = T[i], T[j]
            if a.handle == b.handle:
                continue
            bb = (min(a.box[0], b.box[0]), min(a.box[1], b.box[1]), max(a.box[2], b.box[2]), max(a.box[3], b.box[3]))
            out.append(F(R, "TXT-003", f"text overlap '{a.text[:30]}' / '{b.text[:30]}'",
                         f"paper boxes {tuple(round(v, 1) for v in a.box)} & {tuple(round(v, 1) for v in b.box)}",
                         layout=ln, handle=a.handle, xy=a.xy, space=a.space, bbox=bb))
    yield c.done(out)

    c = R.check("TXT-004", M)
    u = d.model_text_unseen
    yield c.done([F(R, "TXT-004", f"{len(u)} model-space texts not visible in any viewport",
                    "; ".join(f"#{h} '{t[:20]}' @({x:.0f},{y:.0f})" for h, t, (x, y) in u[:8]))] if u else [])

    c = R.check("TXT-005", M)
    st = [t for t in d.texts if abs(t.width_factor - 1.0) > 0.01]
    yield c.done([F(R, "TXT-005", f"stretched text (width {t.width_factor:.2f}) '{t.text[:30]}'", "TEXT width factor",
                    layout=t.layout, handle=t.handle, xy=t.xy, space=t.space, bbox=t.box) for t in st])


# ------------------------------------------------------------------ dimension style, references
def dimstyle_check(d: Drawing, R: Rules):
    c = R.check("DIM-003", M)
    ok = set(R.dims["approved_dimstyles"])
    cnt = Counter()
    for lay in d.doc.layouts:
        for e in lay.query("DIMENSION"):
            cnt[e.dxf.get("dimstyle", "Standard")] += 1
    yield c.done([F(R, "DIM-003", f"{k} dimensions use non-approved style '{s}'", f"approved {sorted(ok)}")
                  for s, k in cnt.items() if s not in ok], note=f"{sum(cnt.values())} dimensions")


def reference_check(d: Drawing, R: Rules):
    c = R.check("CRD-001", M)
    P = R.rules["params"]
    names = {lay.name for lay in d.layouts}
    proj = Counter(n.split("-")[0] for n in names if "-" in n)
    if not proj:
        yield c.skip("no PROJECT-DISC-NNN layout names; cannot resolve references")
        return
    code = proj.most_common(1)[0][0]
    rx = re.compile(r"\b((?:" + re.escape(code) + r"-)?(?:A|S|C|M|E|P|FP|L|G|ME)-\d{3})\b")
    out, seen = [], set()
    for t in d.texts:
        for m in rx.findall(t.text):
            ref = m if m.startswith(code + "-") else f"{code}-{m}"
            if ref not in names and (t.layout, ref) not in seen:
                seen.add((t.layout, ref))
                out.append(F(R, "CRD-001", f"reference to {ref} but no such sheet in set", f"text '{t.text[:50]}'",
                             layout=t.layout, handle=t.handle, xy=t.xy, space=t.space, bbox=t.box))
    _ = P
    yield c.done(out)


# ------------------------------------------------------------------ annotation lineweight (STD A3)
ANNO_LAYERS = ("*-DIMS*", "*-TEXT*", "*-ANNO*", "*-LDR*", "*-LEADER*")
ANNO_TYPES = {"DIMENSION", "LEADER", "MULTILEADER"}


def _eff_lw(doc, e, v=None):
    """Plotted lineweight of an entity value: ByLayer/ByBlock resolve to the layer; DEFAULT (-3) stays -3."""
    v = e.dxf.get("lineweight", -1) if v is None else v
    if v in (-1, -2):
        lay = doc.layers.get(e.dxf.layer) if e.dxf.layer in doc.layers else None
        return lay.dxf.lineweight if lay is not None else -3
    return v


def anno_lineweight_check(d: Drawing, R: Rules):
    """Dimension lines, extension lines, leaders and annotation linework must plot at 0.00 mm (DXF value 0)."""
    from ezdxf.entities import DimStyleOverride
    doc = d.doc
    pats = list(ANNO_LAYERS) + list(R.param("leader_layers", []) or [])
    c = R.check("DIM-008", M)
    bad = Counter()
    first = {}
    for lay in doc.layouts:
        for e in lay.query(DRAW_TYPES):
            t = e.dxftype()
            on_anno = any(fnmatch.fnmatchcase(e.dxf.layer, p) for p in pats)
            if t in ("TEXT", "MTEXT", "INSERT", "HATCH") or not (on_anno or t in ANNO_TYPES):
                continue
            vals = [("line", _eff_lw(doc, e))]
            if t == "DIMENSION":
                ov = DimStyleOverride(e)
                for k in ("dimlwd", "dimlwe"):
                    raw = ov.get(k, -2)
                    vals.append((k, _eff_lw(doc, e) if raw in (-1, -2) else raw))
            for what, v in vals:
                if v != 0:
                    k = (lay.name, t, what, v)
                    bad[k] += 1
                    first.setdefault(k, e)
    out = []
    for (ln, t, what, v), n in sorted(bad.items()):
        e = first[(ln, t, what, v)]
        mm = "DEFAULT" if v == -3 else f"{v / 100:.2f} mm"
        out.append(F(R, "DIM-008", f"{n} {t} ({what}) in {ln} plot at {mm}, required 0.00 mm",
                     f"first #{e.dxf.handle} layer {e.dxf.layer}; dimstyle {e.dxf.dimstyle if t == 'DIMENSION' else '-'}",
                     layout=ln, handle=e.dxf.handle, space="model" if ln == "Model" else "paper"))
    yield c.done(out)


def linetype_print_check(d: Drawing, R: Rules):
    """LAY-007 (STD-001 §6.3): a non-continuous linetype must plot as visible dashes at its viewport scale.
    printed length = pattern element x $LTSCALE x entity ltscale / viewport scale ($PSLTSCALE 0, model space)."""
    from icsqa.core import vps_at
    c = R.check("LAY-007", M)
    doc = d.doc
    lts = doc.header.get("$LTSCALE", 1.0)
    psl = doc.header.get("$PSLTSCALE", 1)
    pat = {}
    for lt in doc.linetypes:
        el = [t.value for t in lt.pattern_tags.tags if t.code == 49]
        gaps = [-x for x in el if x < 0]
        if gaps:
            pat[lt.dxf.name.upper()] = (max(abs(x) for x in el), min(gaps))
    groups = Counter()
    ev = {}
    for e in doc.modelspace():
        lt = e.dxf.get("linetype", "BYLAYER").upper()
        if lt == "BYLAYER":
            ly = doc.layers.get(e.dxf.layer) if doc.layers.has_entry(e.dxf.layer) else None
            lt = ly.dxf.linetype.upper() if ly is not None else "CONTINUOUS"
        if lt not in pat:
            continue
        try:
            p = e.dxf.start if e.dxf.hasattr("start") else (e.dxf.center if e.dxf.hasattr("center") else None)
            if p is None and e.dxftype() == "LWPOLYLINE":
                p = e.get_points("xy")[0]
        except Exception:                                    # noqa: BLE001
            p = None
        if p is None:
            continue
        v = vps_at(d.vps, p[0], p[1])
        if not v:
            continue
        k = lts * e.dxf.get("ltscale", 1.0) * (1.0 if psl else v[0].scale)   # scale = paper mm per model unit
        dmax, gmin = pat[lt]
        bad = []
        if gmin * k < 0.5:
            bad.append(f"gap {gmin * k:.2f} mm < 0.5")
        if dmax * k > 30:
            bad.append(f"dash {dmax * k:.0f} mm > 30")
        if bad:
            key = (v[0].layout, e.dxf.layer, lt, "; ".join(bad))
            groups[key] += 1
            ev.setdefault(key, e.dxf.handle)
    out = [F(R, "LAY-007", f"{n} {lt} entities on {ly} plot without visible dashes ({why})",
             f"$LTSCALE {lts}, viewport scale applied; first handle #{ev[(lay, ly, lt, why)]}", layout=lay,
             handle=ev[(lay, ly, lt, why)]) for (lay, ly, lt, why), n in groups.items()]
    if not psl and any(
            (e.dxf.get("linetype", "BYLAYER").upper() in pat) or
            (doc.layers.has_entry(e.dxf.layer) and doc.layers.get(e.dxf.layer).dxf.linetype.upper() in pat)
            for e in doc.modelspace()):
        out.append(F(R, "LAY-007", "$PSLTSCALE 0 with dashed linetypes in viewports",
                     "the PDF plot (ezdxf) always scales model linetypes per viewport (PSLTSCALE 1): dashes "
                     "will not match the DWG plot", layout="Model"))
    yield c.done(out)


def run(d: Drawing, R: Rules) -> list[Check]:
    out = []
    for gen in (par_checks, sheet_checks, layer_checks, text_checks, dimstyle_check, anno_lineweight_check,
                reference_check):
        out += list(gen(d, R))
    return out


def main(argv):
    R = Rules()
    d = load(argv[1])
    for c in run(d, R):
        print(f"{c.rule:8} {c.status:11} {len(c.findings):4}  {c.title}")
        for f in c.findings[:3]:
            print(f"           - [{f.severity}] {f.location()}: {f.message}")


if __name__ == "__main__":
    main(sys.argv)
