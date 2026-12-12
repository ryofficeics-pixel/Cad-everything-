"""3D massa fasad (aksonometri sederhana, pandang dari barat laut)."""
import math
from matplotlib.patches import Polygon
from .geometry import *
from .draw import new_page, FS, fmt

SC = 9.0                      # mm per m
A = math.radians(22)
CA, SA = math.cos(A), math.sin(A)
CX, CY = 148.0, 85.0          # titik layar untuk (0,0,0)


def P(x, y, z):
    return (CX + (-x * CA + y * SA) * SC, CY + z * SC + (x * SA + y * CA) * SC * 0.5)


def quad(ax, pts, fc, ec="#222", lw=0.5, z=2):
    ax.add_patch(Polygon([P(*p) for p in pts], closed=True, fc=fc, ec=ec, lw=lw, zorder=z))


def box(ax, x0, x1, y0, y1, z0, z1, top="#eee", north="#f2e2c6", west="#d9c4a0", z=2):
    quad(ax, [(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], west, z=z)      # sisi barat
    quad(ax, [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], north, z=z)     # sisi utara
    quad(ax, [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top, z=z)       # atas


def windows(ax, face, z0, n_from, n_to, zc, fc="#7ec8e3"):
    for i in range(n_from, n_to):
        y = Y_SLOT0 + PITCH * i
        if face == "W":
            quad(ax, [(X0, y + 0.5, zc), (X0, y + 1.7, zc), (X0, y + 1.7, zc + 1.2), (X0, y + 0.5, zc + 1.2)], fc, lw=0.3, z=6)


def draw_iso(L):
    notes = [f"Tinggi bangunan {fmt(3 * FLOOR_H)} m", "(3 lantai x 3,6 m).", "Tower air: ASUMSI,", "tinggi ±5,5 m di atas rooftop.",
             "Massa sederhana, bukan", "gambar fasad detail."]
    fig, ax = new_page("3D FASAD (MASSA SEDERHANA)", "KOS-A-105", "TANPA SKALA", notes)
    H = FLOOR_H
    quad(ax, [(0, 0, 0), (PLOT_W, 0, 0), (PLOT_W, PLOT_L, 0), (0, PLOT_L, 0)], "#e9efe3", ec="#999", z=1)
    # blok belakang L1 (lobby, jaga, servis, tangga)
    box(ax, X0, X1, 20.4, Y_END, 0, H, top="#ddd", north="#e8d8bb", west="#cdbb98", z=2)
    # kolom L1
    for c in sorted(L.columns, key=lambda c: (c.x * SA + c.y * CA)):
        if c.y > 20.0: continue
        box(ax, c.x, c.x + c.w, c.y, c.y + c.h, 0, H, top="#666", north="#999", west="#777", z=3)
    # lantai 2 (selubung penuh), lantai 3 (zona kamar), rooftop
    box(ax, X0, X1, Y_UP, Y_END, H, 2 * H, top="#d8d8d8", north="#f4e4c4", west="#dcc7a0", z=4)
    box(ax, X0, X1, Y_UP, Y_ROOF, 2 * H, 3 * H, top="#c9c9c9", north="#f4e4c4", west="#dcc7a0", z=5)
    box(ax, X0 - 0.3, X1 + 0.3, Y_UP - 0.3, Y_ROOF + 0.3, 3 * H, 3 * H + 0.2, top="#8a8a8a", north="#777", west="#666", z=6)  # atap
    # lantai rooftop: pagar 1,1 m di sisi barat
    quad(ax, [(X0, Y_ROOF, 2 * H), (X0, Y_END, 2 * H), (X0, Y_END, 2 * H + 1.1), (X0, Y_ROOF, 2 * H + 1.1)], "#cfd8c4", z=6)
    # tower air (kaki + tangki)
    tx0, tx1, ty0, ty1 = 4.6, 7.0, 26.4, 28.8
    for (px, py) in [(tx0, ty0), (tx1 - 0.2, ty0), (tx0, ty1 - 0.2), (tx1 - 0.2, ty1 - 0.2)]:
        box(ax, px, px + 0.2, py, py + 0.2, 2 * H, 2 * H + 4.0, top="#555", north="#777", west="#666", z=7)
    box(ax, tx0, tx1, ty0, ty1, 2 * H + 4.0, 2 * H + 5.5, top="#9fb5d6", north="#7f9cc6", west="#6e8bb5", z=8)
    # jendela: sisi barat per kamar + pita kaca fasad utara
    windows(ax, "W", H, 0, 8, H + 1.0)
    windows(ax, "W", 2 * H, 1, 5, 2 * H + 1.0)
    quad(ax, [(1.5, Y_UP, H + 0.9), (11.7, Y_UP, H + 0.9), (11.7, Y_UP, 2 * H - 0.6), (1.5, Y_UP, 2 * H - 0.6)], "#7ec8e3", lw=0.3, z=6)
    quad(ax, [(1.5, Y_UP, 2 * H + 0.9), (11.7, Y_UP, 2 * H + 0.9), (11.7, Y_UP, 3 * H - 0.6), (1.5, Y_UP, 3 * H - 0.6)], "#7ec8e3", lw=0.3, z=6)
    ax.text(*P(6.6, 0.0, 0.0), "JALAN (UTARA)", fontsize=FS, ha="center", va="top")
    ax.text(*P(PLOT_W + 0.4, 2.0, 0.0), "L1 parkir terbuka", fontsize=FS, ha="left")
    # tinggi total
    ax.plot(*zip(P(0.0, Y_UP, 0), P(0.0, Y_UP, 3 * H)), lw=0.5, color="#036", zorder=9)
    ax.text(P(0.0, Y_UP, 1.5 * H)[0] - 2, P(0.0, Y_UP, 1.5 * H)[1], f"{fmt(3 * H)} m", fontsize=FS + 1, ha="right", rotation=90, color="#036")
    return fig
