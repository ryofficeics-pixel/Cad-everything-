"""Render paper-space layouts (A3) to PDF / PNG with the ezdxf PyMuPDF backend (monochrome plot)."""
from __future__ import annotations

import os
from contextlib import contextmanager
from pathlib import Path

from ezdxf.addons.drawing import Frontend, RenderContext, layout
from ezdxf.addons.drawing.config import ColorPolicy, Configuration, LineweightPolicy
from ezdxf.addons.drawing.pymupdf import PyMuPdfBackend

# monochrome plot (everything black) except the vector logo on G-LOGO, which keeps its true colours
MIN_LW_MM = 0.13                       # ISO 128 thinnest plotted line; checked on the PDF by VIS-006
CFG = Configuration(color_policy=ColorPolicy.COLOR, lineweight_policy=LineweightPolicy.ABSOLUTE,
                    min_lineweight=MIN_LW_MM * 300 / 25.4)   # ezdxf unit: 1/300 inch
COLOR_LAYERS = {"G-LOGO"}


def _mono_except_logo(entity, props):
    if entity.dxf.layer in COLOR_LAYERS and getattr(entity, "rgb", None):
        props.color = "#%02x%02x%02x" % tuple(entity.rgb)
    else:
        props.color = "#000000"


@contextmanager
def cwd(path):
    old = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)


def _backend(doc, ps):
    be = PyMuPdfBackend()
    fe = Frontend(RenderContext(doc), be, config=CFG)
    fe.push_property_override_function(_mono_except_logo)
    fe.draw_layout(ps, finalize=True)
    return be, layout.Page.from_dxf_layout(ps)


def render_pdf(doc, names, pdf_path, img_dir):
    import pymupdf
    out = pymupdf.open()
    with cwd(img_dir):
        for n in names:
            be, page = _backend(doc, doc.layouts.get(n))
            out.insert_pdf(pymupdf.open("pdf", be.get_pdf_bytes(page)))
    out.save(str(pdf_path), garbage=4, deflate=True, deflate_images=True)  # logo raster was stored raw (5.6 MB/page)


def render_png(doc, name, png_path, img_dir, dpi=100):
    with cwd(img_dir):
        be, page = _backend(doc, doc.layouts.get(name))
        Path(png_path).write_bytes(be.get_pixmap_bytes(page, fmt="png", dpi=dpi))
