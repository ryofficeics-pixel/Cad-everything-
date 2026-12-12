"""Helper gambar A3 (mm). Plan digambar 1:100 -> 10 mm per meter, utara di atas."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from matplotlib import font_manager

plt.rcParams["font.family"] = ["Liberation Sans", "DejaVu Sans"]  # alias Arial

PW, PH = 297.0, 420.0
MIN_FONT_PT = 1.8 * 72 / 25.4
K = 10.0           # mm per m (1:100)
OX, TOP = 30.0, 395.0
FS = 6.5           # pt, >= MIN


def fmt(v, d=1):
    return f"{v:.{d}f}".replace(".", ",")


def M(x, y):
    return OX + x * K, TOP - y * K


def new_page(title, no, scale, notes=()):
    fig = plt.figure(figsize=(PW / 25.4, PH / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, PW); ax.set_ylim(0, PH); ax.axis("off")
    ax.add_patch(Rectangle((10, 10), PW - 20, PH - 20, fill=False, lw=1.2))
    ax.add_patch(Rectangle((10, 10), PW - 20, 44, fill=False, lw=0.8))
    cells = [("PROYEK", "KOS 3 LANTAI — SEMARANG"), ("LAHAN", "13,2 x 30,0 m, hadap Utara"),
             ("JUDUL", title), ("NO. GAMBAR", no), ("SKALA", scale),
             ("TANGGAL", "12-12-2026"), ("STATUS", "KONSEP — bukan gambar kerja"), ("DIGAMBAR", "Claude (AI)"),
             ("DIPERIKSA", "— (belum ada)"), ("DISETUJUI", "— (belum ada)")]
    cw = (PW - 20) / 5
    for i, (k, v) in enumerate(cells):
        cx, cy = 10 + (i % 5) * cw, 32 if i < 5 else 10
        ax.add_patch(Rectangle((cx, cy), cw, 22, fill=False, lw=0.4))
        ax.text(cx + 2, cy + 20, k, fontsize=FS, color="#555", va="top")
        ax.text(cx + 2, cy + 15, v, fontsize=FS + 0.5, weight="bold", va="top", wrap=True)
    ny = 325
    for n in notes:
        ax.text(175, ny, n, fontsize=FS, va="top"); ny -= 4.5
    ax.text(14, 57, "Gambar konsep. Bukan persetujuan struktur/hukum.", fontsize=FS, va="bottom")
    return fig, ax


def rect(ax, r, fc="none", ec="k", lw=0.5, z=2, ls="-", alpha=1):
    x, y = M(r.x, r.y + r.h)
    ax.add_patch(Rectangle((x, y), r.w * K, r.h * K, fc=fc, ec=ec, lw=lw, zorder=z, ls=ls, alpha=alpha))


def text(ax, x, y, s, fs=FS, **kw):
    px, py = M(x, y)
    kw.setdefault("ha", "center"); kw.setdefault("va", "center")
    return ax.text(px, py, s, fontsize=fs, zorder=9, **kw)


def dim_h(ax, x1, x2, y, off, label, fs=FS, above=False):
    """dimensi horizontal, garis di y+off (meter, off positif = ke bawah/selatan)."""
    yy = y + off
    (a, b), (c, d) = M(x1, yy), M(x2, yy)
    ax.plot([a, c], [b, d], lw=0.4, color="#036", zorder=8)
    for xv in (x1, x2):
        p, q = M(xv, y); r_, s_ = M(xv, yy)
        ax.plot([p, r_], [q, s_], lw=0.3, color="#036", zorder=8)
        ax.plot([r_ - 0.8, r_ + 0.8], [s_ - 0.8, s_ + 0.8], lw=0.6, color="#036", zorder=8)
    if above:
        ax.text((a + c) / 2, b + 0.6, label, fontsize=fs, ha="center", va="bottom", color="#036", zorder=9)
    else:
        ax.text((a + c) / 2, b - 1.2, label, fontsize=fs, ha="center", va="top", color="#036", zorder=9)


def dim_v(ax, y1, y2, x, off, label, fs=FS):
    """dimensi vertikal, garis di x+off (off negatif = ke kiri/barat)."""
    xx = x + off
    (a, b), (c, d) = M(xx, y1), M(xx, y2)
    ax.plot([a, c], [b, d], lw=0.4, color="#036", zorder=8)
    for yv in (y1, y2):
        p, q = M(x, yv); r_, s_ = M(xx, yv)
        ax.plot([p, r_], [q, s_], lw=0.3, color="#036", zorder=8)
        ax.plot([r_ - 0.8, r_ + 0.8], [s_ - 0.8, s_ + 0.8], lw=0.6, color="#036", zorder=8)
    ax.text(a - 1.2, (b + d) / 2, label, fontsize=fs, ha="right", va="center", rotation=90, color="#036", zorder=9)


def view_title(ax, x_mm, y_mm, s):
    ax.text(x_mm, y_mm, s, fontsize=FS + 2.5, weight="bold", zorder=9)
    ax.plot([x_mm, x_mm + 85], [y_mm - 1.5, y_mm - 1.5], lw=0.8, color="k")
