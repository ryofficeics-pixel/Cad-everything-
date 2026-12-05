"""CAD_VISUAL_QA - Visual QA on the issued PDF (raster + text layer) and annotated evidence images.

Checks: page count/size vs DXF layouts (VIS-001), ink in margin band / page edge = clipping (VIS-002),
solid black blobs from dense hatch (VIS-003), drawing numbers on PDF pages vs layout order (VIS-004).
Evidence: one PNG per sheet with findings, red boxes + rule ids at the finding locations.
Without a PDF, VIS-* are NOT_CHECKED (never PASS). Usage: python -m icsqa.CAD_VISUAL_QA file.dxf file.pdf
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

from icsqa.collect import Drawing, load
from icsqa.core import Check, Finding, Rules

M = "CAD_VISUAL_QA"
MM_PT = 72 / 25.4


def F(R: Rules, rid, msg, ev, **kw) -> Finding:
    kw.setdefault("category", R.cat(rid))
    kw.setdefault("severity", R.sev(rid))
    return Finding(rid, kw.pop("severity"), msg, ev, method=R.by_id[rid]["method"], **kw)


def _solid_boxes(d: Drawing, layout: str):
    """Paper boxes of solid-fill hatches/solids on a layout (intentional poche, excluded from VIS-003)."""
    from ezdxf import bbox
    out = []
    ps = d.doc.layouts.get(layout)
    for e in ps.query("HATCH SOLID"):
        if e.dxftype() == "SOLID" or e.dxf.solid_fill:
            b = bbox.extents([e], fast=True)
            if b.has_data:
                out.append((b.extmin.x, b.extmin.y, b.extmax.x, b.extmax.y))
    vps = [v for v in d.vps if v.layout == layout]
    if vps:
        for e in d.doc.modelspace().query("HATCH SOLID"):
            if not (e.dxftype() == "SOLID" or e.dxf.solid_fill):
                continue
            b = bbox.extents([e], fast=True)
            if not b.has_data:
                continue
            for v in vps:
                if v.contains(b.center.x, b.center.y):
                    p0, p1 = v.to_paper(b.extmin.x, b.extmin.y), v.to_paper(b.extmax.x, b.extmax.y)
                    out.append((p0[0], p0[1], p1[0], p1[1]))
    return out


def run(d: Drawing, R: Rules, pdf: Path | None, dpi: int = 50) -> list[Check]:
    checks = [R.check(r, M) for r in ("VIS-001", "VIS-002", "VIS-003", "VIS-004", "VIS-005", "VIS-006", "VIS-007")]
    if pdf is None or not Path(pdf).is_file():
        return [c.skip("no PDF supplied/found; visual checks not executed") for c in checks]
    try:
        import numpy as np
        import pymupdf
    except ImportError as ex:
        return [c.skip(f"dependency missing: {ex}") for c in checks]
    P = R.rules["params"]
    pw, ph = P["paper_mm"]
    fx0, fy0, fx1, fy1 = P["frame_mm"]
    band = P["edge_band_mm"]
    doc = pymupdf.open(pdf)
    names = [lay.name for lay in d.layouts]
    o = {k: [] for k in range(1, 8)}
    if doc.page_count != len(names):
        o[1].append(F(R, "VIS-001", f"PDF has {doc.page_count} pages, DXF has {len(names)} layouts",
                      f"{Path(pdf).name} page_count", space="pdf"))
    k = dpi / 25.4
    has_text = any(pg.get_text().strip() for pg in doc)
    for i, page in enumerate(doc):
        lay = names[i] if i < len(names) else f"page{i + 1}"
        wmm, hmm = page.rect.width / MM_PT, page.rect.height / MM_PT
        if abs(wmm - pw) > 1.5 or abs(hmm - ph) > 1.5:
            o[1].append(F(R, "VIS-001", f"page {i + 1} is {wmm:.0f}x{hmm:.0f} mm, expected {pw}x{ph}",
                          f"PDF mediabox {page.rect}", layout=lay, space="pdf"))
        txt = page.get_text()
        if has_text and i < len(names) and names[i] not in txt:
            found = [n for n in names if n in txt]
            o[4].append(F(R, "VIS-004", f"page {i + 1} does not carry '{names[i]}'"
                          + (f" (shows {found[0]})" if found else ""), "PDF text layer search", layout=lay, space="pdf"))
        pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
        a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
        ink = a < 160

        def win(x0, y0, x1, y1):          # paper mm (y up) -> pixel slice
            r0, r1 = int((ph - y1) * k), int((ph - y0) * k)
            c0, c1 = int(x0 * k), int(x1 * k)
            return ink[max(r0, 0):max(r1, 0), max(c0, 0):max(c1, 0)]
        # VIS-002: ink outside border (1 mm tolerance for the border line itself) and in the page edge band
        t = 1.0
        zones = {"left margin": (0, 0, fx0 - t, ph), "right margin": (fx1 + t, 0, pw, ph),
                 "bottom margin": (0, 0, pw, fy0 - t), "top margin": (0, fy1 + t, pw, ph)}
        for zname, z in zones.items():
            w = win(*z)
            n = int(w.sum())
            if n > 3:
                ys, xs = np.nonzero(w)
                bx0 = z[0] + xs.min() / k
                by1 = z[3] - ys.min() / k
                bx1 = z[0] + xs.max() / k
                by0 = z[3] - ys.max() / k
                edge = bx0 < band or by0 < band or bx1 > pw - band or by1 > ph - band
                o[2].append(F(R, "VIS-002", f"ink in {zname}" + (" reaching page edge (clipped)" if edge else ""),
                              f"{n} dark px @ {dpi} dpi in mm box ({bx0:.1f},{by0:.1f})-({bx1:.1f},{by1:.1f})",
                              layout=lay, space="paper", xy=(bx0, by0), bbox=(bx0, by0, bx1, by1)))
        # VIS-003: dark blobs in 10 mm cells, excluding intentional solid fills and the title block strip
        solids = _solid_boxes(d, lay) if i < len(names) else []
        cell = 10
        for cx in range(int(fx0), int(fx1) - cell, cell):
            if cx > fx1 - 82:          # title block strip (right side) carries logo/solid bars
                continue
            for cy in range(int(fy0), int(fy1) - cell, cell):
                w = win(cx, cy, cx + cell, cy + cell)
                if w.size and w.mean() > P["blob_dark_ratio"]:
                    mx, my = cx + cell / 2, cy + cell / 2
                    if any(b[0] - 1 <= mx <= b[2] + 1 and b[1] - 1 <= my <= b[3] + 1 for b in solids):
                        continue
                    o[3].append(F(R, "VIS-003", f"{w.mean() * 100:.0f}% ink in 10 mm cell (not a solid fill)",
                                  f"raster {dpi} dpi; cell ({cx},{cy})", layout=lay, space="paper",
                                  xy=(cx, cy), bbox=(cx, cy, cx + cell, cy + cell)))
        # VIS-005: the PDF must actually show every text of its layout (a renderer can drop text silently)
        if i < len(names):
            k2 = 100 / 25.4
            pix2 = page.get_pixmap(dpi=100, colorspace=pymupdf.csGRAY)
            a2 = np.frombuffer(pix2.samples, dtype=np.uint8).reshape(pix2.height, pix2.width) < 200
            miss = []
            for t in (t for t in d.texts if t.layout == lay and t.text.strip()):
                x0, y0, x1, y1 = t.box
                r0, r1 = int((ph - y1) * k2), int((ph - y0) * k2) + 1
                c0, c1 = int(x0 * k2), int(x1 * k2) + 1
                w = a2[max(r0, 0):max(r1, 0), max(c0, 0):max(c1, 0)]
                if w.size and w.mean() < 0.01:
                    miss.append(t)
            for t in miss[:25]:
                o[5].append(F(R, "VIS-005", f"text missing in PDF: '{t.text[:40]}' ({t.kind})",
                              f"no ink @100 dpi in its paper box {tuple(round(v, 1) for v in t.box)}",
                              layout=lay, handle=t.handle, space="paper", xy=t.box[:2], bbox=t.box))
            if len(miss) > 25:
                o[5].append(F(R, "VIS-005", f"{len(miss) - 25} more texts missing in PDF", "see above",
                              layout=lay, space="paper"))
        # VIS-006: actual plotted stroke widths read from the PDF vectors (not from DXF properties)
        if i < len(names):
            ws, thin = Counter(), None
            for dr in page.get_drawings():
                w = dr.get("width")
                if dr.get("type") not in ("s", "fs") or not w:
                    continue
                wm = round(w / MM_PT, 2)
                ws[wm] += 1
                if wm < P["min_plot_lw_mm"] - 0.005 and thin is None:
                    thin = dr["rect"]
            n_thin = sum(n for wm, n in ws.items() if wm < P["min_plot_lw_mm"] - 0.005)
            if n_thin:
                bx = (thin.x0 / MM_PT, ph - thin.y1 / MM_PT, thin.x1 / MM_PT, ph - thin.y0 / MM_PT)
                o[6].append(F(R, "VIS-006", f"{n_thin} strokes plot thinner than {P['min_plot_lw_mm']} mm",
                              f"PDF stroke widths mm:count {sorted(ws.items())}", layout=lay, space="paper",
                              xy=bx[:2], bbox=bx))
            if sum(ws.values()) >= 200 and len(ws) < P["min_lw_classes"]:      # real drawings only
                o[6].append(F(R, "VIS-006", f"only {len(ws)} plotted lineweight classes (hierarchy weak)",
                              f"PDF stroke widths mm:count {sorted(ws.items())}", layout=lay, space="paper"))
    for kk, c in zip(range(1, 7), checks):
        c.done(o[kk], note=f"{Path(pdf).name}, {doc.page_count} pages @ {dpi} dpi")
    rc = _renderer_compare(R, pdf, doc, names, ph)
    if rc is None:
        checks[6].skip("pdftoppm (poppler) not installed: no independent renderer comparison")
    else:
        checks[6].done(rc, note=f"poppler pdftoppm vs MuPDF, {doc.page_count} pages @ 100 dpi, 5 mm cells")
    if not has_text:
        ocr = _ocr_numbers(d, R, doc, names, ph)
        if ocr is None:
            checks[3].skip("PDF has no text layer (text drawn as vectors) and OCR unavailable (no tesseract or no "
                           "drawing-number text in the DXF); page numbers not verified")
        else:
            checks[3].done(ocr, note=f"tesseract OCR of the title-block drawing number on {min(doc.page_count, len(names))} pages")
    return checks


def _dilate(m, r):
    import numpy as np
    p = np.pad(m, r)
    o = np.zeros_like(m)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            o |= p[r + dy:r + dy + m.shape[0], r + dx:r + dx + m.shape[1]]
    return o


def ink_diff(ga, gb, ph, dpi=100):
    """Cells (x0 mm, top y mm, px) where clear ink (<150) of one 8-bit grey render has no trace (<245) in the other
    within 3 px; 5 mm cells with >= 15 px; outermost 2 px ignored (page-edge rounding)."""
    h, w = min(ga.shape[0], gb.shape[0]), min(ga.shape[1], gb.shape[1])
    ga, gb = ga[:h, :w], gb[:h, :w]
    only = ((ga < 150) & ~_dilate(gb < 245, 3)) | ((gb < 150) & ~_dilate(ga < 245, 3))
    only[:2, :] = only[-2:, :] = False
    only[:, :2] = only[:, -2:] = False
    C = round(5 * dpi / 25.4)
    res = []
    for y in range(0, h, C):
        for x in range(0, w, C):
            n = int(only[y:y + C, x:x + C].sum())
            if n >= 15:
                res.append((x / dpi * 25.4, ph - y / dpi * 25.4, n))
    return res


def _renderer_compare(R: Rules, pdf, doc, names, ph) -> list[Finding] | None:
    """VIS-007: render every page with poppler (independent code base) and MuPDF; ink that exists in only one
    renderer (beyond 1.8 mm antialias/stroke tolerance, >= 15 px per 5 mm cell) means renderer-dependent content."""
    import shutil
    import subprocess
    import tempfile
    import numpy as np
    import pymupdf
    from PIL import Image
    if not shutil.which("pdftoppm"):
        return None
    out = []
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-r", "100", "-gray", "-png", str(pdf), f"{td}/p"], check=True, timeout=600)
        files = sorted(Path(td).glob("p-*.png"))
        for i, pg in enumerate(doc):
            if i >= len(files):
                out.append(F(R, "VIS-007", f"page {i + 1} missing in poppler render", "pdftoppm page count",
                             layout=names[i] if i < len(names) else "Model", space="paper"))
                continue
            pix = pg.get_pixmap(dpi=100, colorspace=pymupdf.csGRAY)
            ga = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
            gb = np.array(Image.open(files[i]).convert("L"))
            for x0, y1, n in ink_diff(ga, gb, ph):
                out.append(F(R, "VIS-007", f"ink differs between poppler and MuPDF ({n} px)",
                             f"page {i + 1} cell @100 dpi", layout=names[i] if i < len(names) else "Model",
                             space="paper", xy=(x0, y1 - 5), bbox=(x0, y1 - 5.08, x0 + 5.08, y1)))
    return out


def _canon(s: str) -> str:
    s = "".join(ch for ch in s.upper() if ch.isalnum())
    return s.translate(str.maketrans("OILSZB", "011528"))      # OCR homoglyphs (O/0, I/1, S/5, Z/2, B/8)


def _ocr_numbers(d: Drawing, R: Rules, doc, names, ph) -> list[Finding] | None:
    """VIS-004 by OCR: render the box of the drawing-number text at 400 dpi and read it back with tesseract.
    Confirms the printed number and the page order; None when tesseract is not installed."""
    import difflib
    import shutil
    import subprocess
    import pymupdf
    if not shutil.which("tesseract"):
        return None
    out = []
    if not any(t.text.strip() == t.layout for t in d.texts):
        return None                                   # set carries no drawing-number text at all: cannot verify
    for i, lay in enumerate(names[:doc.page_count]):
        c = [t for t in d.texts if t.layout == lay and t.text.strip() == lay]
        if not c:
            out.append(F(R, "VIS-004", f"layout has no title-block text '{lay}'", "DXF text search", layout=lay,
                         space="paper"))
            continue
        x0, y0, x1, y1 = c[0].box
        clip = pymupdf.Rect((x0 - 1) * MM_PT, (ph - y1 - 1) * MM_PT, (x1 + 1) * MM_PT, (ph - y0 + 1) * MM_PT)
        import io
        from PIL import Image, ImageOps
        raw = doc[i].get_pixmap(dpi=300, clip=clip, colorspace=pymupdf.csGRAY).tobytes("png")
        buf = io.BytesIO()                            # tesseract needs a white margin round the glyphs
        ImageOps.expand(Image.open(io.BytesIO(raw)), border=30, fill=255).save(buf, "PNG")
        png = buf.getvalue()
        r = subprocess.run(["tesseract", "stdin", "stdout", "--psm", "7"], input=png, capture_output=True, timeout=60)
        got = r.stdout.decode(errors="replace").strip()
        ratio = difflib.SequenceMatcher(None, _canon(got), _canon(lay)).ratio()
        if ratio < 0.9:
            out.append(F(R, "VIS-004", f"page {i + 1}: OCR reads '{got}', expected '{lay}' (match {ratio:.2f})",
                         f"tesseract psm7 @300 dpi of paper box {tuple(round(v, 1) for v in c[0].box)}",
                         layout=lay, space="paper", xy=(x0, y0), bbox=(x0, y0, x1, y1)))
    return out


def evidence(pdf: Path | None, d: Drawing, findings: list[Finding], out_dir: Path, dpi: int = 110) -> dict[str, str]:
    """Annotated PNG per layout that has findings with a paper bbox. Returns {layout: png path}."""
    if pdf is None or not Path(pdf).is_file():
        return {}
    import pymupdf
    names = [lay.name for lay in d.layouts]
    by = {}
    for f in findings:
        if f.severity in ("LOW", "INFO"):          # keep images legible; LOW/INFO listed in tables only
            continue
        box = f.bbox
        if box is None and f.space == "model" and f.xy:
            hits = [v for v in d.vps if v.layout == f.layout and v.contains(*f.xy)] or \
                   [v for v in d.vps if v.contains(*f.xy)]
            if hits:
                px, py = hits[0].to_paper(*f.xy)
                box, f.layout = (px - 3, py - 3, px + 3, py + 3), hits[0].layout
        if box and f.layout in names:
            by.setdefault(f.layout, []).append((f, box))
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(pdf)
    res = {}
    col = {"CRITICAL": (0.8, 0, 0.6), "HIGH": (1, 0, 0), "MEDIUM": (1, 0.5, 0), "LOW": (0, 0.4, 1), "INFO": (0.4, 0.4, 0.4)}
    for lay, items in by.items():
        i = names.index(lay)
        if i >= doc.page_count:
            continue
        one = pymupdf.open()
        one.insert_pdf(doc, from_page=i, to_page=i)
        pg = one[0]
        H = pg.rect.height
        for n, (f, b) in enumerate(items[:60], 1):
            r = pymupdf.Rect(b[0] * MM_PT - 2, H - b[3] * MM_PT - 2, b[2] * MM_PT + 2, H - b[1] * MM_PT + 2)
            pg.draw_rect(r, color=col[f.severity], width=1.2)
            pg.insert_text((r.x0, r.y0 - 1.5), f"{n}:{f.rule}", fontsize=6, color=col[f.severity])
            f.fix = f.fix or ""
            f.evidence += f" [img {lay}.png #{n}]"
        p = out_dir / f"{lay}.png"
        pg.get_pixmap(dpi=dpi).save(p)
        res[lay] = str(p)
    return res


def main(argv):
    R = Rules()
    d = load(argv[1])
    for c in run(d, R, Path(argv[2]) if len(argv) > 2 else None):
        print(f"{c.rule:8} {c.status:11} {len(c.findings):4}  {c.title}  {c.note}")
        for f in c.findings[:4]:
            print(f"           - [{f.severity}] {f.location()}: {f.message}")


if __name__ == "__main__":
    main(sys.argv)
