import sys
from matplotlib.backends.backend_pdf import PdfPages
from .geometry import build_layout
from .sheets import floor_plan, rooftop_plan
from .iso import draw_iso


def figures(L=None):
    L = L or build_layout()
    return [floor_plan(L, 1), floor_plan(L, 2), floor_plan(L, 3), rooftop_plan(L), draw_iso(L)]


def build(path):
    with PdfPages(path, metadata={"Title": "Kos 3 Lantai Semarang - Konsep", "Author": "Claude (AI)"}) as pdf:
        for f in figures():
            pdf.savefig(f)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "output/kos/KOS-3LT.pdf")
