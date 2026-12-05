"""Seeded test drawings for the anti-slop engine. Each fixture = a clean A3 sheet + one injected defect.

python -m icsqa.tests.make_fixtures OUT_DIR   -> OUT_DIR/<name>.dxf (+ .pdf)
"""
from __future__ import annotations

import sys
from pathlib import Path

import ezdxf

K = 100                      # 1:100 plan
VP_C, VP_W, VP_H = (150, 150), 250, 180
LAYERS = {"A-WALL-CUT": (50, "CONTINUOUS"), "A-DIMS": (0, "CONTINUOUS"), "A-TEXT": (0, "CONTINUOUS"),
          "A-HATCH": (13, "CONTINUOUS"), "G-BORDER": (50, "CONTINUOUS"), "G-TITLE": (25, "CONTINUOUS"),
          "G-VPORT": (13, "CONTINUOUS"), "A-ANNO": (0, "CONTINUOUS"), "S-COL": (50, "CONTINUOUS"), "M-DUCT": (25, "CONTINUOUS")}


def base(number="TST-A-101", title="DENAH", vp_scale=100, dims=True, scale_text=True):
    doc = ezdxf.new("R2018", setup=True)
    doc.units = ezdxf.units.MM
    doc.header["$INSUNITS"] = 4
    doc.styles.add("ICS", font="arial.ttf")
    for n, (lw, lt) in LAYERS.items():
        doc.layers.add(n, lineweight=lw, linetype=lt)
    ds = doc.dimstyles.new("ICS")
    ds.dxf.dimtxt, ds.dxf.dimasz, ds.dxf.dimexo, ds.dxf.dimexe, ds.dxf.dimgap = 2.5, 2.5, 1.0, 1.5, 1.0
    ds.dxf.dimscale, ds.dxf.dimtxsty, ds.dxf.dimdec = K, "ICS", 0
    ds.dxf.dimlwd, ds.dxf.dimlwe = 0, 0
    msp = doc.modelspace()
    # plan: 10 x 6 m room
    msp.add_lwpolyline([(0, 0), (10000, 0), (10000, 6000), (0, 6000)], close=True, dxfattribs={"layer": "A-WALL-CUT"})
    msp.add_lwpolyline([(150, 150), (9850, 150), (9850, 5850), (150, 5850)], close=True,
                       dxfattribs={"layer": "A-WALL-CUT"})
    msp.add_text("RUANG", height=300, dxfattribs={"layer": "A-TEXT", "style": "ICS"}).set_placement(
        (5000, 3000), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
    if dims:
        msp.add_linear_dim(base=(0, -1500), p1=(0, 0), p2=(10000, 0), dimstyle="ICS",
                           dxfattribs={"layer": "A-DIMS"}).render()
        msp.add_linear_dim(base=(-1500, 0), p1=(0, 0), p2=(0, 6000), angle=90, dimstyle="ICS",
                           dxfattribs={"layer": "A-DIMS"}).render()
    # layout
    ps = doc.layouts.new(number)
    for lay in list(doc.layouts):
        if lay.name not in ("Model", number):
            doc.layouts.delete(lay.name)
    ps.page_setup(size=(420, 297), margins=(0, 0, 0, 0), units="mm")
    ps.add_lwpolyline([(20, 10), (410, 10), (410, 287), (20, 287)], close=True, dxfattribs={"layer": "G-BORDER"})
    ps.add_line((328, 10), (328, 287), dxfattribs={"layer": "G-BORDER"})
    vh = VP_H * vp_scale
    ps.add_viewport(center=VP_C, size=(VP_W, VP_H), view_center_point=(5000, 2500), view_height=vh,
                    dxfattribs={"layer": "G-VPORT"})

    def T(s, x, y, h=2.5, lay="G-TITLE"):
        ps.add_text(s, height=h, dxfattribs={"layer": lay, "style": "ICS"}).set_placement((x, y))
    T(title, 120, 50, 3.5, "A-TEXT")
    if scale_text:
        T(f"SKALA 1 : {vp_scale}", 120, 44, 2.5, "A-TEXT")
    rows = [("PROYEK", "TEST PROJECT"), ("PEMILIK / KLIEN", "TEST OWNER"), ("DISIPLIN", "ARSITEKTUR"),
            ("JUDUL GAMBAR", title), ("SKALA", f"1 : {vp_scale}"), ("KERTAS", "A3"), ("TANGGAL", "05-12-2026"),
            ("DIGAMBAR", "Putra"), ("DIPERIKSA", "Rian"), ("DISETUJUI", "Agung"), ("STATUS", "IFA"),
            ("REVISI", "00"), ("NO. GAMBAR", number), ("LEMBAR", "1 / 1")]
    y = 270
    for lab, val in rows:
        T(lab, 333, y, 2.0)
        T(val, 333, y - 4.5, 2.5)
        y -= 18.5
    return doc, msp, ps


def render_pdf(doc, pdf: Path, min_lw_mm: float | None = 0.13):
    """Same plot settings as production (pkscad.render_layouts: min plotted line 0.13 mm) unless min_lw_mm=None."""
    import pymupdf
    from ezdxf.addons.drawing import Frontend, RenderContext, layout
    from ezdxf.addons.drawing.config import ColorPolicy, Configuration, LineweightPolicy
    from ezdxf.addons.drawing.pymupdf import PyMuPdfBackend
    out = pymupdf.open()
    for ps in doc.layouts:
        if ps.name == "Model":
            continue
        be = PyMuPdfBackend()
        cfg = Configuration(color_policy=ColorPolicy.BLACK, lineweight_policy=LineweightPolicy.ABSOLUTE,
                            min_lineweight=min_lw_mm * 300 / 25.4 if min_lw_mm else None)
        Frontend(RenderContext(doc), be, config=cfg).draw_layout(ps, finalize=True)
        from ezdxf.math import BoundingBox2d
        page = layout.Page(420, 297, layout.Units.mm, margins=layout.Margins.all(0))
        pdf_bytes = be.get_pdf_bytes(page, settings=layout.Settings(fit_page=False, scale=1.0),
                                     render_box=BoundingBox2d([(0, 0), (420, 297)]))   # absolute paper placement
        out.insert_pdf(pymupdf.open("pdf", pdf_bytes))
    out.save(str(pdf), garbage=4, deflate=True)


# ------------------------------------------------------------------ defects
def f_clean(d, m, p):
    pass


def f_overlap_dims(d, m, p):
    m.add_linear_dim(base=(0, -1500), p1=(0, 0), p2=(10000, 0), dimstyle="ICS", text="<>",
                     dxfattribs={"layer": "A-DIMS"}).render()             # duplicate dim on top of the first
    m.add_text("CATATAN DIM", height=250, dxfattribs={"layer": "A-TEXT", "style": "ICS"}).set_placement(
        (4600, -1450))                                                     # text across dimension text
    m.add_text("RUANG ARSIP", height=300, dxfattribs={"layer": "A-TEXT", "style": "ICS"}).set_placement(
        (4300, 2900))                                                      # overlaps "RUANG"


def f_wrong_dim_value(d, m, p):
    m.add_linear_dim(base=(0, 7500), p1=(0, 6000), p2=(4000, 6000), dimstyle="ICS", text="5000",
                     dxfattribs={"layer": "A-DIMS"}).render()


def f_missing_dims(d, m, p):
    pass                       # built with dims=False


def f_wrong_layers(d, m, p):
    d.layers.add("WALLS", lineweight=9)
    m.add_line((0, 3000), (10000, 3000), dxfattribs={"layer": "WALLS"})
    m.add_line((5000, 0), (5000, 6000), dxfattribs={"layer": "0"})
    m.add_circle((2000, 2000), 300, dxfattribs={"layer": "A-WALL-CUT", "color": 1, "lineweight": 70})
    d.layers.get("A-DIMS").dxf.lineweight = 70


def f_duplicates(d, m, p):
    m.add_line((0, 0), (10000, 0), dxfattribs={"layer": "A-WALL-CUT"})             # duplicate of polyline edge
    m.add_line((2000, 6000), (12000, 6000), dxfattribs={"layer": "A-WALL-CUT"})    # collinear partial overlap
    m.add_line((3000, 3000), (3000, 3000), dxfattribs={"layer": "A-WALL-CUT"})     # zero length


def f_missing_refs(d, m, p):
    d.add_xref_def("C:/nowhere/site.dwg", "XREF_SITE")
    m.add_blockref("XREF_SITE", (0, 0), dxfattribs={"layer": "A-WALL-CUT"})
    d.blocks.new("TMPBLK").add_line((0, 0), (100, 0))
    m.add_blockref("TMPBLK", (1000, 1000), dxfattribs={"layer": "A-WALL-CUT"}).dxf.name = "NO_SUCH_BLOCK"


def f_wrong_scale(d, m, p):
    pass                       # built with vp_scale=37, scale_text=False


def f_dense_hatch(d, m, p):
    h = m.add_hatch(color=256, dxfattribs={"layer": "A-HATCH"})
    h.set_pattern_fill("ANSI31", color=256, scale=0.5)                  # 3.175*0.5 mm model -> 0.016 mm printed at 1:100
    h.paths.add_polyline_path([(1000, 1000), (4000, 1000), (4000, 4000), (1000, 4000)], is_closed=True)


def f_ok_hatch(d, m, p):
    h = m.add_hatch(color=256, dxfattribs={"layer": "A-HATCH"})
    h.set_pattern_fill("ANSI31", color=256, scale=40)                   # 127 mm model -> 1.27 mm printed: OK
    h.paths.add_polyline_path([(1000, 1000), (4000, 1000), (4000, 4000), (1000, 4000)], is_closed=True)


def f_pdf_clipping(d, m, p):
    p.add_text("TEKS TERPOTONG DI TEPI", height=2.5, dxfattribs={"layer": "G-TITLE", "style": "ICS"}).set_placement((3, 150))
    p.add_viewport(center=(30, 260), size=(40, 60), view_center_point=(5000, 2500), view_height=6000,
                   dxfattribs={"layer": "G-VPORT"})


def f_clash(d, m, p):
    m.add_lwpolyline([(4800, 2800), (5200, 2800), (5200, 3200), (4800, 3200)], close=True, dxfattribs={"layer": "S-COL"})
    m.add_lwpolyline([(4000, 2900), (8000, 2900), (8000, 3100), (4000, 3100)], close=True, dxfattribs={"layer": "M-DUCT"})


def f_near_miss(d, m, p):
    """False-positive guards: things close to a rule limit that must NOT be reported."""
    m.add_text("TEPAT", height=250, dxfattribs={"layer": "A-TEXT", "style": "ICS"}).set_placement((5000, 3400),
               align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)   # 0.5 mm printed gap above "RUANG"
    m.add_linear_dim(base=(0, 7500), p1=(0, 6000), p2=(4000, 6000), dimstyle="ICS", text="4000",
                     dxfattribs={"layer": "A-DIMS"}).render()            # override equals geometry
    m.add_lwpolyline([(6000, 1000), (6400, 1000), (6400, 1400), (6000, 1400)], close=True, dxfattribs={"layer": "S-COL"})
    m.add_lwpolyline([(6500, 1000), (8000, 1000), (8000, 1200), (6500, 1200)], close=True, dxfattribs={"layer": "M-DUCT"})


def _leader(m, a, b, txt):
    m.add_line(a, b, dxfattribs={"layer": "A-ANNO"})
    m.add_circle(a, 35, dxfattribs={"layer": "A-ANNO"})
    m.add_line(b, (b[0] + 600, b[1]), dxfattribs={"layer": "A-ANNO"})
    m.add_text(txt, height=180, dxfattribs={"layer": "A-TEXT", "style": "ICS"}).set_placement(
        (b[0] + 680, b[1]), align=ezdxf.enums.TextEntityAlignment.MIDDLE_LEFT)


def f_leader_text(d, m, p):
    _leader(m, (2000, 150), (8000, 5850), "LABEL MELINTAS TEKS")       # passes through "RUANG" at (5000, 3000)


def f_leader_cross(d, m, p):
    _leader(m, (150, 1000), (3500, 4500), "LABEL SATU")
    _leader(m, (150, 4500), (3500, 1000), "LABEL DUA")


def f_leader_dim(d, m, p):
    _leader(m, (3000, 0), (3600, -2600), "LABEL MEMOTONG DIMENSI")    # crosses dimension line at y=-1500


def f_dim_title(d, m, p):
    p.add_text("JUDUL TERCORET", height=3.5, dxfattribs={"layer": "A-TEXT", "style": "ICS"}).set_placement(
        (130, 110), align=ezdxf.enums.TextEntityAlignment.MIDDLE_LEFT)   # on the plotted dimension line (y=110)


def f_text_touch(d, m, p):
    m.add_text("NEMPEL", height=250, dxfattribs={"layer": "A-TEXT", "style": "ICS"}).set_placement(
        (5000, 3200), align=ezdxf.enums.TextEntityAlignment.BOTTOM_CENTER)   # 0.5 mm above "RUANG"


def f_leader_void(d, m, p):
    _leader(m, (13000, 4500), (11000, 7000), "MENUNJUK RUANG KOSONG")  # start dot in open space east of the room


def f_thick_dims(d, m, p):
    d.layers.get("A-DIMS").dxf.lineweight = 25                      # layer too heavy
    d.dimstyles.get("ICS").dxf.dimlwd = 25                          # dimstyle too heavy
    m.add_line((0, 7000), (3000, 7000), dxfattribs={"layer": "A-ANNO", "lineweight": 35})   # entity override


def f_large(d, m, p):
    for i in range(50000):
        y = 100 + (i % 500) * 11.0
        x = 200 + (i // 500) * 95.0
        m.add_line((x, y), (x + 80, y), dxfattribs={"layer": "A-WALL-CUT"})
    for i in range(2000):
        m.add_text(f"T{i}", height=40, dxfattribs={"layer": "A-TEXT", "style": "ICS"}).set_placement(
            (20000 + (i % 40) * 600, -5000 - (i // 40) * 600))


FIXTURES = {
    "clean": (f_clean, {}),
    "overlap_dims": (f_overlap_dims, {}),
    "wrong_dim_value": (f_wrong_dim_value, {}),
    "missing_dims": (f_missing_dims, {"dims": False}),
    "wrong_layers": (f_wrong_layers, {}),
    "duplicates": (f_duplicates, {}),
    "missing_refs": (f_missing_refs, {}),
    "wrong_scale": (f_wrong_scale, {"vp_scale": 37, "scale_text": False}),
    "dense_hatch": (f_dense_hatch, {}),
    "ok_hatch": (f_ok_hatch, {}),
    "pdf_clipping": (f_pdf_clipping, {}),
    "clash": (f_clash, {}),
    "near_miss": (f_near_miss, {}),
    "leader_text": (f_leader_text, {}),
    "leader_cross": (f_leader_cross, {}),
    "leader_dim": (f_leader_dim, {}),
    "dim_title": (f_dim_title, {}),
    "text_touch": (f_text_touch, {}),
    "leader_void": (f_leader_void, {}),
    "thick_dims": (f_thick_dims, {}),
    "large": (f_large, {}),
    "thin_lines": (f_clean, {}),          # clean sheet plotted without the 0.13 mm minimum -> VIS-006
}


def build(out: Path, names=None, pdf=True):
    out.mkdir(parents=True, exist_ok=True)
    made = {}
    for n, (fn, kw) in FIXTURES.items():
        if names and n not in names:
            continue
        doc, msp, ps = base(**kw)
        fn(doc, msp, ps)
        p = out / f"{n}.dxf"
        doc.saveas(p)
        if pdf and n not in ("large", "missing_refs"):
            render_pdf(doc, out / f"{n}.pdf", None if n == "thin_lines" else 0.13)
        made[n] = p
    return made


if __name__ == "__main__":
    print(build(Path(sys.argv[1] if len(sys.argv) > 1 else "fixtures")))
