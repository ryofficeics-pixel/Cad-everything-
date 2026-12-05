"""QC of the drawing set DXF against ICS-ENG-CAD-STD-001 (+A1): sheet size, frame, text height, text overlaps,
layers. Usage: python -m pkscad.qc output/PKS2-SET-REV00.dxf [report.md]
"""
from __future__ import annotations

import sys
from pathlib import Path

import ezdxf
from ezdxf.fonts import fonts
from ezdxf.math import Vec2

MIN_H = 1.8 - 1e-3
AREA = (20, 10, 410, 287)          # inside border (mm)

_font_cache: dict = {}


def text_box(text: str, h: float, ins: Vec2, align: str, rot: float):
    f = _font_cache.setdefault(round(h, 3), fonts.make_font("arial.ttf", h))
    w = f.text_width(text)
    horiz = align.split("_")[-1]
    ax = {"LEFT": 0.0, "CENTER": 0.5, "MIDDLE": 0.5, "RIGHT": 1.0}.get(horiz, 0.0)
    if align == "MIDDLE":
        ax = 0.5
    ay = 0.0 if ("BOTTOM" in align or align in ("LEFT", "CENTER", "RIGHT", "ALIGNED", "FIT")) else (
        1.0 if "TOP" in align else 0.5)
    if rot % 180 == 90:
        x0, y0 = ins.x - (1 - ay) * h, ins.y - ax * w
        return (x0, y0, x0 + h, y0 + w)
    x0, y0 = ins.x - ax * w, ins.y - ay * h
    return (x0, y0, x0 + w, y0 + h)


def overlap(a, b, shrink=0.15):
    return (min(a[2], b[2]) - max(a[0], b[0]) > shrink and min(a[3], b[3]) - max(a[1], b[1]) > shrink)


def texts_of_layout(doc, ps):
    """Yield (text, paper_h, paper_box) for paper TEXT and model TEXT seen through viewports."""
    out = []
    for e in ps.query("TEXT"):
        al, ins, _ = e.get_placement()
        ins = Vec2(ins)
        out.append((e.dxf.text, e.dxf.height, text_box(e.dxf.text, e.dxf.height, ins, al.name,
                                                       e.dxf.rotation), "paper"))
    msp = doc.modelspace()
    for vp in ps.query("VIEWPORT"):
        if vp.dxf.status == 1:
            continue
        sc = vp.dxf.height / vp.dxf.view_height
        vc, pc = Vec2(vp.dxf.view_center_point), Vec2(vp.dxf.center)
        hw, hh = vp.dxf.width / 2 / sc, vp.dxf.height / 2 / sc
        for e in msp.query("TEXT"):
            al, p, _ = e.get_placement()
            p = Vec2(p)
            if abs(p.x - vc.x) <= hw and abs(p.y - vc.y) <= hh:
                pp = pc + (p - vc) * sc
                h = e.dxf.height * sc
                out.append((e.dxf.text, h, text_box(e.dxf.text, h, pp, al.name, e.dxf.rotation), "model"))
    return out


def run(dxf_path: str):
    doc = ezdxf.readfile(dxf_path)
    rep, total_bad = [], 0
    for ps in doc.layouts:
        if ps.name == "Model":
            continue
        issues = []
        lim = ps.dxf.limmax if ps.dxf.hasattr("limmax") else None
        if ps.dxf.paper_width and (round(ps.dxf.paper_width), round(ps.dxf.paper_height)) not in ((420, 297),):
            issues.append(f"paper {ps.dxf.paper_width}x{ps.dxf.paper_height} != A3")
        T = texts_of_layout(doc, ps)
        small = [t for t in T if t[1] < MIN_H and t[0].strip()]
        if small:
            issues.append(f"{len(small)} text < 1.8 mm, e.g. '{small[0][0]}' {small[0][1]:.2f} mm")
        out = [t for t in T if t[0].strip() and (t[2][0] < AREA[0] - 0.1 or t[2][1] < AREA[1] - 0.1
                                                  or t[2][2] > AREA[2] + 0.1 or t[2][3] > AREA[3] + 0.1)]
        if out:
            issues.append(f"{len(out)} text outside border, e.g. '{out[0][0]}'")
        pairs = []
        for i in range(len(T)):
            for j in range(i + 1, len(T)):
                if T[i][0].strip() and T[j][0].strip() and overlap(T[i][2], T[j][2]):
                    pairs.append((T[i][0], T[j][0]))
        if pairs:
            issues.append(f"{len(pairs)} overlapping text pairs: " + "; ".join(f"'{a}'/'{b}'" for a, b in pairs[:4]))
        for vp in ps.query("VIEWPORT"):
            if vp.dxf.status == 1:
                continue
            c, w, h = vp.dxf.center, vp.dxf.width, vp.dxf.height
            if c.x - w / 2 < AREA[0] - 0.1 or c.y - h / 2 < AREA[1] - 0.1 or c.x + w / 2 > 330.1 or c.y + h / 2 > 287.1:
                issues.append("viewport outside drawing area")
                break
        total_bad += bool(issues)
        rep.append((ps.name, len(T), issues))
    on0 = len(doc.modelspace().query('*[layer=="0"]'))
    no_lw = [ly.dxf.name for ly in doc.layers if ly.dxf.lineweight < 0 and ly.dxf.name not in ("0", "Defpoints")]
    lines = ["# QC REPORT - " + Path(dxf_path).name, "",
             "Cek otomatis: kertas A3, teks >= 1.8 mm (tinggi cetak), teks & viewport di dalam frame, "
             "tumpang-tindih teks, layer.", "",
             "| Lembar | Teks | Status |", "|---|---:|---|"]
    for name, n, iss in rep:
        lines.append(f"| {name} | {n} | {'OK' if not iss else '<br>'.join(iss)} |")
    lines += ["", f"Entitas modelspace di layer 0: {on0}",
              f"Layer tanpa lineweight eksplisit: {', '.join(no_lw) if no_lw else '-'}",
              f"Lembar dengan temuan: {total_bad} / {len(rep)}"]
    return "\n".join(lines), total_bad


def main(argv):
    txt, bad = run(argv[1])
    out = Path(argv[2]) if len(argv) > 2 else Path(argv[1]).with_name("QC_REPORT.md")
    out.write_text(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main(sys.argv)
