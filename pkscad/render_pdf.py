"""Render each A3 frame of a DXF to one PDF page at true 1:100 (ezdxf + matplotlib).

Usage: python -m pkscad.render_pdf output/denah.dxf output/denah.pdf
"""
from __future__ import annotations

import sys

import ezdxf
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from ezdxf.addons.drawing import Frontend, RenderContext  # noqa: E402
from ezdxf.addons.drawing.config import BackgroundPolicy, ColorPolicy, Configuration, LinePolicy  # noqa: E402
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402

from pkscad.plans import frames  # noqa: E402

MM = 1 / 25.4


def render(dxf_path: str, pdf_path: str, frame_list=None):
    import os
    from pathlib import Path
    dxf_path, pdf_path = str(Path(dxf_path).resolve()), str(Path(pdf_path).resolve())
    cwd = os.getcwd()
    os.chdir(Path(dxf_path).parent)        # raster images are referenced beside the DXF
    try:
        _render(dxf_path, pdf_path, frame_list)
    finally:
        os.chdir(cwd)


def _render(dxf_path, pdf_path, frame_list):
    doc = ezdxf.readfile(dxf_path)
    msp = doc.modelspace()
    cfg = Configuration(background_policy=BackgroundPolicy.WHITE, color_policy=ColorPolicy.BLACK,
                        line_policy=LinePolicy.ACCURATE, min_lineweight=0.18)
    with PdfPages(pdf_path) as pdf:
        for x0, y0, x1, y1 in (frame_list or frames()):
            fig = plt.figure(figsize=(420 * MM, 297 * MM))
            ax = fig.add_axes((0, 0, 1, 1))
            ctx = RenderContext(doc)
            Frontend(ctx, MatplotlibBackend(ax), config=cfg).draw_layout(
                msp, finalize=False,
                filter_func=lambda e, x0=x0, x1=x1: _inside(e, x0, x1))
            ax.set_xlim(x0, x1)
            ax.set_ylim(y0, y1)
            ax.set_aspect("equal")
            ax.axis("off")
            pdf.savefig(fig)
            plt.close(fig)
    print(pdf_path)


def _inside(e, x0, x1) -> bool:
    try:
        from ezdxf import bbox
        b = bbox.extents([e])
        return b.has_data and x0 - 1 <= b.extmin.x and b.extmax.x <= x1 + 1
    except Exception:
        return True


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
