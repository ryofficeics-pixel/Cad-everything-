"""Gambar PDF A3: denah tapak, denah gudang, tampak depan, tampak samping, potongan. Satuan kertas = mm."""
import math, sys, itertools
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Polygon, Rectangle, Circle, Arc
import ezdxf
from ezdxf import path as ezpath
import design as D

plt.rcParams.update({"font.family": "Liberation Sans", "pdf.fonttype": 42, "hatch.linewidth": 0.25, "axes.unicode_minus": False})
DWG_DXF = sys.argv[1]; OUT = sys.argv[2]; LOGO = sys.argv[3] if len(sys.argv) > 3 else None
MM = 72 / 25.4
S_T, S_V, S_M, S_S = 20, 14, 10, 7.2          # judul 5.0 mm, view 3.5, umum 2.5, suplemen 1.8
BLUE = "#b9d3ee"; CONC = "#d9d9d9"; HEB = "#ece3d3"; SOIL = "#e8dcc6"
P = D.P; SL = math.radians(P["SLOPE"]); RISE = P["L"] / 2 * math.tan(SL); FFL = P["FFL"]; EAVE = FFL + P["H"]; RIDGE = EAVE + RISE
bsel = D.design(); SC, SR = bsel[1], bsel[2]
TOTAL = 5; REGISTRY = []

class Sheet:
    def __init__(self, no, title, scale, disc, idx):
        self.fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4)); self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, 420); self.ax.set_ylim(0, 297); self.ax.axis("off"); self.texts = []
        self.no, self.title, self.scale, self.disc, self.idx = no, title, scale, disc, idx
        self.frame()
    def ln(self, x0, y0, x1, y1, lw=0.25, ls="-", c="k", z=3):
        self.ax.plot([x0, x1], [y0, y1], color=c, lw=lw * MM, ls=ls, solid_capstyle="butt", zorder=z)
    def pl(self, pts, lw=0.25, ls="-", c="k", z=3, close=False):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        if close: xs.append(xs[0]); ys.append(ys[0])
        self.ax.plot(xs, ys, color=c, lw=lw * MM, ls=ls, solid_capstyle="butt", solid_joinstyle="miter", zorder=z)
    def poly(self, pts, fc="none", lw=0.25, hatch=None, ec="k", z=2):
        self.ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw * MM, hatch=hatch, zorder=z))
    def rect(self, x, y, w, h, **k): self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **k)
    def circ(self, x, y, r, lw=0.25, fc="none", z=4): self.ax.add_patch(Circle((x, y), r, fc=fc, ec="k", lw=lw * MM, zorder=z))
    def tx(self, x, y, s, sz=S_M, ha="left", va="center", rot=0, bold=False, z=6):
        t = self.ax.text(x, y, s, fontsize=sz, ha=ha, va=va, rotation=rot, fontweight="bold" if bold else "normal", zorder=z, linespacing=1.15)
        self.texts.append(t); return t
    def frame(self):
        self.rect(20, 10, 390, 277, lw=0.7, z=5); self.rect(5, 5, 410, 287, lw=0.25, z=5)
        x0, y0 = 230, 10
        self.rect(x0, y0, 180, 48, lw=0.5, z=5)
        for yy in (22, 34, 46): self.ln(x0, yy, x0 + 180, yy, 0.35)
        self.ln(x0 + 110, 34, x0 + 110, 46, 0.35)
        if LOGO:
            img = plt.imread(LOGO); self.ax.imshow(img, extent=(x0 + 2, x0 + 34, 47.2, 47.2 + 32 * img.shape[0] / img.shape[1]), aspect="auto", zorder=6)
        self.tx(x0 + 38, 52, "PT. SOLUSI TEKNOLOGI KONSTRUKSI", S_M, bold=True)
        self.tx(x0 + 2, 43.5, "PROYEK: GUDANG 30 x 60 m, PKS SEMARANG", S_M, bold=True)
        self.tx(x0 + 2, 38.2, "Klien: PKS (nama file DWG owner) | Lokasi: Semarang", S_S)
        self.tx(x0 + 112, 43.6, "Digambar : Claude Code (AI)", S_S); self.tx(x0 + 112, 40.6, "Diperiksa : - (belum)", S_S); self.tx(x0 + 112, 37.6, "Disetujui : - (belum)", S_S)
        self.tx(x0 + 2, 28, self.title, S_V, bold=True); self.tx(x0 + 134, 28, self.no, S_V, bold=True)
        self.ln(x0 + 130, 22, x0 + 130, 34, 0.35)
        cells = [("SKALA", self.scale), ("UKURAN", "A3"), ("TANGGAL", "10-12-2026"), ("REV", "00"), ("STATUS", "WIP"), ("LEMBAR", f"{self.idx}/{TOTAL}")]
        wd = [32, 22, 36, 20, 30, 40]; xx = x0
        for (lab, val), w in zip(cells, wd):
            self.tx(xx + 1.5, 19.5, lab, S_S); self.tx(xx + 1.5, 14, val, S_M, bold=True)
            if xx > x0: self.ln(xx, 10, xx, 22, 0.35)
            xx += w
        self.tx(x0, 61, "ESTIMASI AWAL - BUKAN UNTUK KONSTRUKSI. Struktur belum diperiksa/disetujui ahli. ASUMSI ditandai.", S_S, bold=True)
        self.tx(x0, 64.6, f"Disiplin: {self.disc} | Standar: ICS-ENG-CAD-STD-001 Rev00 + A1 | Satuan: mm", S_S)
    def vtitle(self, x, y, t, sc):
        self.tx(x, y, t, S_V, bold=True); self.tx(x, y - 5.5, f"SKALA {sc}", S_M)
    # ---- dimensi
    def tick(self, x, y):
        self.ln(x - 1, y - 1, x + 1, y + 1, 0.35)
    def dim_h(self, xs, y, labels, ext_to=None, up=True, tsz=S_M):
        """xs: koordinat kertas titik ukur (berurutan); labels per segmen; ext_to: y dari mana garis ekstensi mulai"""
        for x in xs:
            if ext_to is not None:
                sgn = 1 if y > ext_to else -1
                self.ln(x, ext_to + sgn * 1.0, x, y + sgn * 1.5, 0.18)
            self.tick(x, y)
        self.ln(xs[0], y, xs[-1], y, 0.25)
        for a, b, l in zip(xs[:-1], xs[1:], labels):
            self.tx((a + b) / 2, y + (1.6 if up else -1.8), l, tsz, ha="center", va="bottom" if up else "top")
    def dim_v(self, ys, x, labels, ext_to=None, tsz=S_M, side=1):
        for y in ys:
            if ext_to is not None:
                sgn = 1 if x > ext_to else -1
                self.ln(ext_to + sgn * 1.0, y, x + sgn * 1.5, y, 0.18)
            self.tick(x, y)
        self.ln(x, ys[0], x, ys[-1], 0.25)
        for a, b, l in zip(ys[:-1], ys[1:], labels):
            self.tx(x - 1.6 * side, (a + b) / 2, l, tsz, ha="center", va="bottom" if side == 1 else "top", rot=90)
    def level(self, x, y, txt, left=False, size=S_M, ln_len=None):
        d = -1 if left else 1
        n = ln_len if ln_len is not None else len(txt) * 2.0 + 6
        self.poly([(x, y), (x - 1.6, y + 2.4), (x + 1.6, y + 2.4)], fc="k", lw=0.18, z=5)
        self.ln(x - 1.6 * d, y, x + d * n, y, 0.18)
        self.tx(x + 2.4 * d, y + 0.7, txt, size, ha="left" if not left else "right", va="bottom")
    def bubble(self, x, y, t, r=3.5, sz=S_M):
        self.circ(x, y, r, 0.35, "w"); self.tx(x, y, t, sz, ha="center", va="center", bold=True)
    def tag(self, x, y, n):
        self.circ(x, y, 2.3, 0.25, "w"); self.tx(x, y, str(n), S_S, ha="center", bold=True)
    def save(self, pdf):
        # QC: tabrakan teks-teks
        self.fig.canvas.draw(); r = self.fig.canvas.get_renderer(); bb = []
        for t in self.texts:
            if t.get_text().strip(): bb.append((t, t.get_window_extent(r)))
        bad = []
        for (a, ba), (b, bb_) in itertools.combinations(bb, 2):
            if ba.overlaps(bb_):
                ox = min(ba.x1, bb_.x1) - max(ba.x0, bb_.x0); oy = min(ba.y1, bb_.y1) - max(ba.y0, bb_.y0)
                if ox > 1.0 and oy > 1.0: bad.append((a.get_text()[:25], b.get_text()[:25]))
        REGISTRY.append((self.no, bad))
        pdf.savefig(self.fig); self.fig.savefig(OUT.replace(".pdf", f"_{self.no}.png"), dpi=110); plt.close(self.fig)

# ---------------- util geometri ----------------
def load_dxf():
    d = ezdxf.readfile(DWG_DXF); out = []
    def walk(e, depth=0):
        t = e.dxftype()
        if t == "INSERT":
            if e.dxf.name != "Truck" or depth > 2: return
            for v in e.virtual_entities(): walk(v, depth + 1)
        elif t in ("LINE", "ARC", "CIRCLE", "LWPOLYLINE", "POLYLINE", "ELLIPSE"):
            try:
                p = ezpath.make_path(e); out.append((e.dxf.layer, [(v.x, v.y) for v in p.flattening(40)]))
            except Exception: pass
    for e in d.modelspace(): walk(e)
    return out

# ====================== A-101 DENAH TAPAK ======================
def sheet_site(pdf, ents):
    s = Sheet("A-101", "DENAH TAPAK & PROFIL KEMIRINGAN", "1:500", "Arsitektur / Sipil", 1)
    k = 2.0; ox = 30 + 2 * k; oy = 20 + 30 * k
    X = lambda x: ox + x * k; Y = lambda y: oy + y * k
    cx, cy = 158540, 236574
    for lay, pts in ents:
        if len(pts) < 2: continue
        xs = [(p[0] - cx) / 1000 for p in pts]; ys = [(p[1] - cy) / 1000 for p in pts]
        if max(xs) > 36 or min(xs) < -3 or max(ys) > 63 or min(ys) < -31: continue
        s.pl([(X(a), Y(b)) for a, b in zip(xs, ys)], 0.13, c="#666666", z=2)
    outer = [(183568, 298074), (157022, 298074), (157049, 208020), (191358, 209531), (189890, 298074), (183568, 298074)]
    inner = [(183568, 296574), (158522, 296574), (158548, 209587), (189834, 210965), (188414, 296574)]
    s.pl([(X((a - cx) / 1000), Y((b - cy) / 1000)) for a, b in outer], 0.5, ls=(0, (6, 2, 1, 2)))
    s.pl([(X((a - cx) / 1000), Y((b - cy) / 1000)) for a, b in inner], 0.35, ls="--", close=True)
    s.rect(X(0), Y(0), 30 * k, 60 * k, lw=0.7, fc="#f4f4f4", z=3)
    s.rect(X(0), Y(-2.4), 27 * k, 2.4 * k, lw=0.5, fc=CONC, z=3)
    s.poly([(X(27), Y(-2.4)), (X(30), Y(-2.4)), (X(30), Y(0)), (X(27), Y(0))], lw=0.35, hatch="////", z=3)
    s.tx(X(15), Y(40), "GUDANG UTAMA 30 x 60 m", S_M, ha="center", bold=True)
    s.tx(X(15), Y(36), "FFL +0.70", S_M, ha="center")
    # tag bernomor + keterangan di kanan
    tags = {1: (X(15), Y(50)), 2: (X(13), Y(-1.2)), 3: (X(9), Y(-5.5)), 4: (X(22.2), Y(-9)), 5: (X(28.2), Y(-22.5)),
            6: (X(3), Y(-20.7)), 7: (X(19.3), Y(-23.4)), 8: (X(22.6), Y(-19.4)), 9: (X(9.5), Y(-23.5)), 10: (X(33.6), Y(30)), 11: (X(14), Y(-14.5))}
    for n, (a, b) in tags.items(): s.tag(a, b, n)
    s.ln(X(33.6) - 2.3, Y(30), X(30.4), Y(30), 0.18, z=3); s.circ(X(30.4), Y(30), 0.5, 0.1, "k", z=4)
    s.rect(X(8.9), Y(-24.1), 1.2 * k, 1.2 * k, lw=0.35, fc="w", z=3)
    s.circ(X(21.0), Y(-22.2), 1.0, 0.35, "w", z=3)
    key = ["1  GUDANG UTAMA 30 x 60 m, IWF, atap pelana galvalum 0.30 biru, FFL +0.70",
           "2  LOADING DOCK 27.0 x 2.4 m +0.70; ramp/tangga dock (segitiga hatch, DWG)",
           "3  8 BAY MOBIL 2.4 x 6 m (DWG)", "4  2 BAY TRUK 3 x 10 m (DWG)", "5  AKSES MASUK + RAMP (DWG)",
           "6  GUDANG BOTOL 6 x 12 m, T=4 m, FFL +0.30 (DWG; hebel+spandek, baja ringan)",
           "7  BLOK MUSHOLA + TOILET + POS JAGA, dak beton +3.00 (DWG: plafon 3 m)",
           "8  TANDON ATAS 2 x 1,100 L di atas dak toilet (ASUMSI)", "9  SEPTIC TANK 4.5 m3 + SUMUR RESAPAN (ASUMSI)",
           "10 U-DITCH 40x50 KELILING + penghubung ke saluran (ASUMSI)", "11 HALAMAN COR BETON 0.00 -> +0.60 (landai +-2.3 %)"]
    for i, t in enumerate(key): s.tx(108, 200 - i * 6.2, t, S_M)
    s.dim_v([Y(0), Y(60)], 26, ["60000"], ext_to=X(0), side=1)
    s.dim_h([X(0), X(30)], Y(64.2), ["30000"], ext_to=Y(60))
    s.tx(X(-1.6), Y(-29.6), "JALAN +/-0.00", S_S, va="center")
    s.vtitle(30, 240, "DENAH TAPAK", "1:500")
    # --- profil memanjang
    px0, py0 = 140, 232; pk = 2.0; vk = 20.0
    PX = lambda y: px0 + (y + 30) * pk; PY = lambda z: py0 + z * vk
    s.pl([(PX(-28.5), PY(0)), (PX(-2.4), PY(0.60)), (PX(-2.4), PY(0.70)), (PX(60), PY(0.70)), (PX(60), PY(0))], 0.7)
    s.ln(PX(-28.5), PY(0), PX(60), PY(0), 0.25, "--")
    s.pl([(PX(0), PY(0.70)), (PX(0), PY(0.70) + 12), (PX(60), PY(0.70) + 12), (PX(60), PY(0.70))], 0.18, ls="--")
    s.tx(PX(30), PY(0.70) + 14.5, "gudang, tinggi sisi 6.0 m (siluet)", S_S, ha="center")
    s.level(PX(-28.5), PY(0) - 0.0, "+/-0.00 jalan", left=True)
    s.level(PX(-2.4), PY(0.60) + 1.8, "+0.60 halaman", left=True)
    s.level(PX(10), PY(0.70), "+0.70 FFL/dock", left=False)
    s.dim_h([PX(-28.5), PX(-2.4), PX(0), PX(60)], py0 - 5, ["26100", "", "60000"], ext_to=py0 - 1)
    s.tx(PX(-1.2), py0 - 9.5, "2400", S_S, ha="center")
    s.vtitle(px0, 270, "PROFIL KEMIRINGAN TAPAK", "H 1:500 ; V 1:50 (terdistorsi)")
    notes = ["CATATAN",
             "1. Geometri dari DWG owner 'PKS Semarang'. Orientasi mengikuti DWG; arah utara tidak tercantum.",
             "2. Tinggi sisi gudang 6.0 m dari FFL +0.70. Atap pelana 10 deg (ASUMSI).",
             "3. Halaman cor landai 0.00 (jalan) -> +0.60 (muka dock) -> dock & gudang +0.70.",
             "4. Elevasi gudang botol/musholla/toilet/pos jaga mengikuti DWG owner.",
             "5. Dinding kiri & belakang berimpit garis dalam lahan; sisa 1.5 m ke batas lahan.",
             "6. Posisi tandon, septic, U-ditch = ASUMSI, koordinasi dengan sanitasi."]
    for i, t in enumerate(notes): s.tx(108, 126 - i * 6.2 if False else 118 - i * 6.2, t, S_M, bold=(i == 0))
    s.save(pdf)

# ====================== A-102 DENAH GUDANG ======================
def sheet_plan(pdf):
    s = Sheet("A-102", "DENAH GUDANG, PENERANGAN & SAKLAR", "1:200", "Arsitektur / Listrik", 2)
    k = 5.0; X0, Y0 = 37.0, 72.0
    T = lambda xl, yl: (X0 + (yl + 6.4) * k, Y0 + (30 - xl) * k)
    def R(xl0, yl0, xl1, yl1, **kw):
        a = T(xl0, yl0); b = T(xl1, yl1); s.rect(min(a[0], b[0]), min(a[1], b[1]), abs(a[0] - b[0]), abs(a[1] - b[1]), **kw)
    def Lm(xl0, yl0, xl1, yl1, **kw):
        a = T(xl0, yl0); b = T(xl1, yl1); s.ln(a[0], a[1], b[0], b[1], **kw)
    # apron / dock
    R(0, -2.4, 27, 0, lw=0.5, fc=CONC, z=2)
    a = [T(27, -2.4), T(30, -2.4), T(30, 0), T(27, 0)]; s.poly(a, lw=0.35, hatch="////", z=2)
    # slab joints
    for xl in (6, 12, 18, 24): Lm(xl, 0, xl, 60, lw=0.13, ls=(0, (6, 3)), c="#888888", z=2)
    for yl in (6, 12, 18, 24, 36, 42, 48, 54): Lm(0, yl, 30, yl, lw=0.13, ls=(0, (6, 3)), c="#888888", z=2)
    # dinding
    R(0, 0, 30, 60, lw=0.7, fc="none", z=4); R(0.15, 0.15, 29.85, 59.85, lw=0.25, fc="none", z=4)
    # kolom portal + kolom angin
    for yl in range(0, 61, 6):
        for xl in (0, 30):
            xa = xl - 0.25 if xl == 0 else xl - 0.25
            R(xl - 0.25, yl - 0.1, xl + 0.25, yl + 0.1, fc="k", lw=0.1, z=5) if False else R(max(xl - 0.5, -0.0) if xl == 0 else xl - 0.5, yl - 0.1, 0.5 if xl == 0 else xl, yl + 0.1, fc="k", lw=0.1, z=5)
    for yl in (0, 60):
        for xl in (6, 12, 18, 24): R(xl - 0.075, yl - 0.15 if yl == 0 else yl - 0.15, xl + 0.075, yl + 0.15, fc="k", lw=0.1, z=5)
    # pintu (bukaan pada dinding depan yl=0 dan belakang yl=60)
    def gap(yl, x0, x1):
        a = T(x0, yl); b = T(x1, yl); s.rect(a[0] - 0.9, min(a[1], b[1]), 1.8, abs(a[1] - b[1]), fc="w", lw=0.0, z=6)
    doors = [("PB1", 2.5, 3.5, 0), ("RD1", 7.5, 10.5, 0), ("RD2", 13.5, 16.5, 0), ("RD3", 19.5, 22.5, 0), ("PD1", 2.5, 3.6, 60), ("PD2", 26.4, 27.5, 60)]
    for nm, x0, x1, yl in doors:
        gap(yl, x0, x1)
        if nm.startswith("RD"):
            Lm(x0, yl + 0.0, x1, yl + 0.0, lw=0.5, ls=(0, (3, 1.5)), z=7)
        else:
            a = T(x0, yl); b = T(x1, yl); w = abs(a[1] - b[1]); sgn = 1 if yl == 0 else -1
            s.ln(a[0], a[1], a[0] + sgn * w, a[1], 0.35, z=7)
            s.ax.add_patch(Arc((a[0], a[1]), 2 * w, 2 * w, theta1=(0 if sgn == 1 else 180), theta2=(90 if sgn == 1 else 270), lw=0.18 * MM, zorder=7))
    # lampu 50 + sirkuit
    for i, yl in enumerate(range(3, 60, 6)):
        Lm(3, yl, 27, yl, lw=0.13, ls=(0, (4, 2)), z=3)
        for xl in (3, 9, 15, 21, 27):
            p = T(xl, yl); s.circ(*p, 1.9, 0.35, "w", z=5); s.ln(p[0] - 1.9, p[1], p[0] + 1.9, p[1], 0.25, z=6); s.ln(p[0], p[1] - 1.9, p[0], p[1] + 1.9, 0.25, z=6)
        p = T(3, yl + (1.7 if yl < 57 else -1.7)); s.tx(p[0], p[1], f"L{i+1}", S_S, ha="center", bold=True)
    # saklar, panel, EXIT, 3P pada strip depan
    def sym_sq(xl, yl, t, w=2.6):
        p = T(xl, yl); s.rect(p[0] - w / 2, p[1] - w / 2, w, w, fc="w", lw=0.35, z=6); s.tx(p[0], p[1], t, S_S, ha="center", bold=True, z=7)
    p = T(0.9, 0.9); s.rect(p[0] - 1.6, p[1] - 3.0, 3.2, 6.0, fc="#999999", lw=0.35, z=6); 
    sym_sq(4.6, 1.0, "S1"); sym_sq(4.6, 59.0, "S2")
    sym_sq(12.0, 1.0, "3P"); sym_sq(18.0, 1.0, "3P")
    sym_sq(1.9, 1.0, "EX"); sym_sq(1.9, 59.0, "EX"); sym_sq(25.4, 59.0, "EX")
    # stop kontak, emergency, apar sepanjang dinding samping
    for yl in (6, 18, 30, 42, 54):
        for xl in (1.3, 28.7):
            p = T(xl, yl); s.circ(*p, 1.2, 0.35, "w", z=6); s.ln(p[0] - 1.2, p[1], p[0] + 1.2, p[1], 0.25, z=6)
    for yl in (12, 24, 36, 48):
        for xl in (1.3, 28.7):
            p = T(xl, yl); s.poly([(p[0] - 1.4, p[1] - 1.2), (p[0] + 1.4, p[1] - 1.2), (p[0], p[1] + 1.6)], fc="w", lw=0.35, z=6)
    for yl in (15, 27, 39, 51, 58):
        for xl in (1.3, 28.7):
            p = T(xl, yl); s.circ(*p, 1.2, 0.35, "k", z=6)
    # penanda potongan A-A (yl=30) & tampak
    a = T(-4, 30); b = T(34, 30); s.ln(a[0], a[1], b[0], b[1], 0.5, ls=(0, (8, 2, 1, 2)), z=7)
    for (xx, yy), sg in ((a, 1), (b, -1)):
        s.poly([(xx + 4, yy), (xx + 4 + 3, yy + sg * 1.5 * 0 + 0), (xx + 4, yy + sg * 4)], fc="k", lw=0.1, z=7) if False else None
        s.bubble(xx, yy + (4.5 if sg == 1 else -4.5), "X", 3.0)
    s.tx(T(-4, 30)[0] + 5, T(-4, 30)[1] + 6.5, "POTONGAN A-A (A-301)", S_S) if False else None
    # grid
    for i, yl in enumerate(range(0, 61, 6)):
        p = T(-3.2, yl); s.bubble(p[0], p[1], str(i + 1), 3.2); q = T(-0.3, yl); r_ = T(-1.7, yl); s.ln(p[0], p[1] - 3.2, q[0], q[1], 0.13, ls=(0, (6, 2, 1, 2)))
    for nm, xl in (("A", 0), ("B", 30)):
        p = T(xl, 63.6); s.bubble(p[0], p[1], nm, 3.2); q = T(xl, 60.5); r_ = T(xl, 62.0)
    # dimensi
    ys = [T(0, yl)[0] for yl in range(0, 61, 6)]
    s.dim_h(ys, T(-8, 0)[1] if False else T(-6.2, 0)[1] + 0, [f"6000"] * 10, ext_to=T(-3.5, 0)[1]) if False else None
    s.dim_h(ys, T(-6.0, 0)[1], ["6000"] * 10, ext_to=T(-3.0, 0)[1] - 0)
    s.dim_h([ys[0], ys[-1]], T(-8.6, 0)[1], ["60000"], ext_to=T(-3.0, 0)[1])
    xs = [T(xl, 0)[1] for xl in (30, 21, 15, 9, 3, 0)]
    s.dim_v(xs[::-1] if False else [T(xl, 0)[1] for xl in (30, 21, 15, 9, 3, 0)][::-1], 29, ["3000", "6000", "6000", "6000", "9000"][::-1] if False else ["3000", "6000", "6000", "6000", "9000"], ext_to=T(0, 0)[0] - 8.5 + 0) if False else None
    ypos = [T(xl, 0)[1] for xl in (30, 21, 15, 9, 3, 0)]
    # pada gambar xl turun ke atas -> urutan ypos naik; chain dari xl=0 (atas) ke xl=30
    ypos = sorted(ypos)
    s.dim_v(ypos, 30, ["9000", "6000", "6000", "6000", "3000"], ext_to=T(0, -2.4)[0] - 0.5)
    s.tx(T(12, -4.6)[0] - 0, T(12, -4.6)[1], "HALAMAN +0.60", S_S, ha="center", rot=90) if False else None
    s.tx(T(23.6, -1.2)[0], T(23.6, -1.2)[1], "DOCK +0.70", S_S, ha="center", va="center", rot=90)
    s.tx(T(12, -4.4)[0], T(12, -4.4)[1], "HALAMAN +0.60", S_S, ha="center", va="center", rot=90)
    s.tx(T(15, 30)[0] + 50 if False else T(14.4, 33.6)[0], T(14.4, 33.6)[1], "FFL +0.70", S_M, ha="left", bold=True)
    s.vtitle(37, 282, "DENAH GUDANG (lantai, penerangan, saklar)", "1:200")
    s.tx(110, 277, "Depan (dock) di kiri; denah diputar 90 derajat dari DWG; as A = atas, B = bawah. Potongan X-X di as 6.", S_S)
    # penanda tampak
    p = T(18, -4.6); s.poly([(p[0] + 7, p[1]), (p[0] + 3, p[1] + 2), (p[0] + 3, p[1] - 2)], fc="k", lw=0.1, z=7); s.tx(p[0] - 9, p[1], "A-201", S_S, ha="left")
    p = T(32.4, 15); s.poly([(p[0], p[1] + 3), (p[0] - 2, p[1] - 1), (p[0] + 2, p[1] - 1)], fc="k", lw=0.1, z=7); s.tx(p[0], p[1] - 4.5, "A-202", S_S, ha="center")
    # legenda
    lg = [("lamp", "Lampu highbay LED 100 W IP65 (50 bh); 1 baris = 1 sirkuit L1-L10, 5 lampu"),
          ("sw", "S1: bank saklar 5-gang IP55 (L1-L5) dekat PB1 ; S2: (L6-L10) dekat PD1"),
          ("sk", "Stop kontak 16 A IP55 pada kolom (10 bh)"), ("3p", "Stop kontak industri 3P+N+E 32 A (2 bh, dock)"),
          ("em", "Lampu emergency LED 3 jam (8 bh)"), ("ex", "Lampu EXIT (3 bh)"), ("ap", "APAR powder ABC 6 kg (10 bh)"),
          ("lp", "Panel LP-1 / MDP (dekat PB1) ; garis putus = sambungan sirkuit")]
    for i, (kind, t) in enumerate(lg):
        col = i // 4; yy = 40 - (i % 4) * 7.0; xx = 27 + col * 100
        if kind == "lamp": s.circ(xx + 2, yy, 1.9, 0.35, "w"); s.ln(xx, yy, xx + 4, yy, 0.25); s.ln(xx + 2, yy - 2, xx + 2, yy + 2, 0.25)
        elif kind in ("sw", "3p", "ex"): s.rect(xx, yy - 1.3, 2.6, 2.6, fc="w", lw=0.35); s.tx(xx + 1.3, yy, {"sw": "S", "3p": "3P", "ex": "EX"}[kind], 6, ha="center", bold=True)
        elif kind == "sk": s.circ(xx + 1.2, yy, 1.2, 0.35, "w"); s.ln(xx, yy, xx + 2.4, yy, 0.25)
        elif kind == "em": s.poly([(xx, yy - 1.2), (xx + 2.8, yy - 1.2), (xx + 1.4, yy + 1.6)], fc="w", lw=0.35)
        elif kind == "ap": s.circ(xx + 1.2, yy, 1.2, 0.35, "k")
        else: s.rect(xx, yy - 2.0, 3.0, 4.0, fc="#999999", lw=0.35)
        s.tx(xx + 6, yy, t, S_S if i in (0,) else S_S)
    s.tx(27, 12.8, "PINTU: PB1 1.0x2.1 ; RD1-RD3 rolling door 3.0x3.5 ; PD1-PD2 pintu darurat 1.1x2.1 (ASUMSI posisi). Lux rata-rata +-200 (min 100).", S_S)
    # tanda tampak (bawah)
    p = T(33.5, 18)
    s.save(pdf)

# ====================== util elevasi ======================
TAN = math.tan(SL)
def zroof(x): return EAVE + min(x, 30 - x) * TAN

def spandek_poly(s, X, Y, xs, z0, z1fn, fc, rib=0.5):
    pts = [(X(xs[0]), Y(z0))] + [(X(x), Y(z1fn(x))) for x in xs] + [(X(xs[-1]), Y(z0))]
    s.poly([(X(xs[0]), Y(z0)), (X(xs[-1]), Y(z0))] + [(X(x), Y(z1fn(x))) for x in reversed(xs)], fc=fc, lw=0.35, z=3)

# ====================== A-201 TAMPAK DEPAN ======================
def sheet_front(pdf):
    s = Sheet("A-201", "TAMPAK DEPAN", "1:100", "Arsitektur", 3)
    k = 10.0; X0, Y0 = 35.0, 130.0
    X = lambda x: X0 + x * k; Y = lambda z: Y0 + z * k
    s.ln(X(-1.0), Y(0), X(31.5), Y(0), 0.7)
    s.rect(X(0), Y(0), 27 * k, 0.7 * k, fc=CONC, lw=0.35, z=2)                 # dock
    s.poly([(X(27), Y(0.7)), (X(30), Y(0)), (X(27), Y(0))], lw=0.35, hatch="////", z=2)
    s.rect(X(0), Y(0.7), 30 * k, 2.0 * k, fc=HEB, lw=0.35, z=2)                 # hebel
    xs = [0] + [i * 0.5 for i in range(1, 60)] + [30]
    s.poly([(X(0), Y(2.7)), (X(30), Y(2.7))] + [(X(x), Y(zroof(x))) for x in reversed(xs)], fc=BLUE, lw=0.35, z=2)
    for i in range(1, 60):
        x = i * 0.5; s.ln(X(x), Y(2.7), X(x), Y(zroof(x)), 0.09, c="#6a8aa8", z=2)
    # pintu
    for nm, c, w, h in (("RD1", 9, 3.0, 3.5), ("RD2", 15, 3.0, 3.5), ("RD3", 21, 3.0, 3.5), ("PB1", 3, 1.0, 2.1)):
        s.rect(X(c - w / 2), Y(0.7), w * k, h * k, fc="w", lw=0.5, z=4)
        if nm.startswith("RD"):
            for j in range(1, int(h / 0.3)): s.ln(X(c - w / 2), Y(0.7 + j * 0.3), X(c + w / 2), Y(0.7 + j * 0.3), 0.09, z=4)
        s.tx(X(c), Y(0.7 + h) + 3.0, nm, S_M, ha="center", bold=True)
    # atap + fascia
    rl = [(X(-0.5), Y(EAVE - 0.5 * TAN))] + [(X(x), Y(zroof(x))) for x in (15,)] + [(X(30.5), Y(EAVE - 0.5 * TAN))]
    s.pl(rl, 0.7, z=5)
    s.pl([(a, b - 2.2) for a, b in rl], 0.35, z=5)
    s.ln(rl[0][0], rl[0][1], rl[0][0], rl[0][1] - 2.2, 0.35); s.ln(rl[-1][0], rl[-1][1], rl[-1][0], rl[-1][1] - 2.2, 0.35)
    s.rect(X(15) - 0.8, Y(RIDGE), 1.6, 4, fc="w", lw=0.25, z=5); s.circ(X(15), Y(RIDGE) + 7, 3.0, 0.35, "w", z=5)
    s.tx(X(22.5), Y(zroof(22.5)) + 5.5, "10 deg", S_M, ha="center", rot=-math.degrees(SL))
    # tag nomor
    for n, (a, b) in {1: (X(25), Y(7.2)), 2: (X(25), Y(4.9)), 3: (X(25), Y(1.8)), 4: (X(28.5), Y(3.5)), 5: (X(5.5), Y(0.35)), 6: (X(8), Y(RIDGE - 0.6))}.items():
        pass
    s.tag(X(26.5), Y(6.0), 1); s.tag(X(26.5), Y(1.7), 2); s.tag(X(6.2), Y(2.2), 3); s.tag(X(24.5), Y(0.35), 4)
    # dimensi
    pos = [0, 3, 9, 15, 21, 30]
    s.dim_h([X(p) for p in pos], Y(0) - 13, ["3000", "6000", "6000", "6000", "9000"], ext_to=Y(0) - 1, up=False)
    s.dim_h([X(0), X(30)], Y(0) - 25, ["30000"], ext_to=Y(0) - 1, up=False)
    s.dim_v([Y(0), Y(0.7), Y(EAVE), Y(RIDGE)], X(33.0), ["700", "6000", "2645"], ext_to=X(30.8), side=1)
    for z, t in ((0, "+/-0.00"), (0.7, "+0.70"), (EAVE, "+6.70"), (RIDGE, "+9.35")): s.level(X(35.2), Y(z), t, False, ln_len=len(t) * 2.0 + 3)
    s.vtitle(35, 250, "TAMPAK DEPAN", "1:100")
    key = ["KETERANGAN", "1  Atap & dinding atas: spandek galvalum 0.30 mm BIRU (gable)", "2  Dinding hebel 10 cm s.d. +2.70, plester + cat",
           "3  RD1-RD3 rolling door 3.0 x 3.5 m ; PB1 pintu besi 1.0 x 2.1 m (ASUMSI posisi)", "4  Dock +0.70 (27.0 x 2.4 m), ramp/tangga dock di ujung kanan",
           "Kolom angin end wall IWF 300x150 tiap 6 m berada di balik cladding.", "Turbine ventilator di bubungan; kemiringan atap 10 deg (ASUMSI)."]
    for i, t in enumerate(key): s.tx(25, 62 - i * 6.2 + 12, t, S_M, bold=(i == 0))
    s.save(pdf)

# ====================== A-202 TAMPAK SAMPING ======================
def sheet_side(pdf):
    s = Sheet("A-202", "TAMPAK SAMPING KANAN", "1:200", "Arsitektur", 4)
    k = 5.0; X0, Y0 = 40.0, 140.0
    X = lambda y: X0 + y * k; Y = lambda z: Y0 + z * k
    s.ln(X(-4), Y(0), X(62), Y(0), 0.7)
    s.rect(X(-2.4), Y(0), 2.4 * k, 0.7 * k, fc=CONC, lw=0.35, z=2)
    s.rect(X(0), Y(0.7), 60 * k, 2.0 * k, fc=HEB, lw=0.35, z=2)
    s.rect(X(0), Y(2.7), 60 * k, 4.0 * k, fc=BLUE, lw=0.35, z=2)
    for i in range(1, 60): s.ln(X(i), Y(2.7), X(i), Y(EAVE), 0.09, c="#6a8aa8", z=2)
    s.rect(X(-0.5), Y(EAVE - 0.5 * TAN), 61 * k, (RIDGE - EAVE + 0.5 * TAN) * k, fc="#d8e6f4", lw=0.5, z=3)
    for i in range(0, 61): s.ln(X(i), Y(EAVE), X(i), Y(RIDGE), 0.09, c="#6a8aa8", z=3)
    for y0 in (14.5, 44.5): s.rect(X(y0), Y(EAVE), 1.0 * k, (RIDGE - EAVE) * k, fc="w", hatch="xxx", lw=0.35, z=4)
    s.ln(X(-0.5), Y(EAVE - 0.5 * TAN), X(60.5), Y(EAVE - 0.5 * TAN), 0.7, z=5)   # talang/eave
    for i in range(10):
        y = 3 + 6 * i; s.rect(X(y) - 0.6, Y(RIDGE), 1.2, 3, fc="w", lw=0.25, z=5); s.circ(X(y), Y(RIDGE) + 5.2, 2.2, 0.35, "w", z=5)
    for y in (0, 12, 24, 36, 48, 60): s.ln(X(y), Y(EAVE - 0.5 * TAN), X(y), Y(0.3), 0.35, z=5)
    for i, y in enumerate(range(0, 61, 6)):
        s.bubble(X(y), Y(RIDGE) + 14, str(i + 1), 3.2); s.ln(X(y), Y(RIDGE) + 10.8, X(y), Y(RIDGE) + 8.5, 0.13, ls=(0, (6, 2, 1, 2)))
    s.dim_h([X(y) for y in range(0, 61, 6)], Y(0) - 13, ["6000"] * 10, ext_to=Y(0) - 1, up=False)
    s.dim_h([X(0), X(60)], Y(0) - 25, ["60000"], ext_to=Y(0) - 1, up=False)
    s.dim_v([Y(0.7), Y(EAVE), Y(RIDGE)], X(63.5), ["6000", "2645"], ext_to=X(60.6), side=1)
    s.level(X(66.5), Y(0) - 1.0, "+/-0.00", False, ln_len=17); s.level(X(66.5), Y(0.7) + 1.8, "+0.70", False, ln_len=17); s.level(X(66.5), Y(EAVE), "+6.70", False, ln_len=17); s.level(X(66.5), Y(RIDGE), "+9.35", False, ln_len=17)
    s.tag(X(30), Y(1.8), 1); s.tag(X(30), Y(4.9), 2); s.tag(X(8), Y(RIDGE - 1.3), 3); s.tag(X(14), Y(EAVE) - 4.5, 4)
    s.tag(X(45), Y(EAVE) - 5.5, 5); s.tag(X(-1.2), Y(0.35) + 6, 6)
    s.vtitle(40, 245, "TAMPAK SAMPING KANAN (sisi x = 30 m menurut DWG)", "1:200")
    key = ["KETERANGAN", "1  Dinding hebel 10 cm s.d. +2.70", "2  Dinding spandek galvalum 0.30 mm BIRU s.d. +6.70",
           "3  Atap spandek galvalum 0.30 BIRU + turbine ventilator 10 bh pada bubungan", "4  Talang galvalum + pipa tegak 4 inci (6 titik per sisi)",
           "5  Strip atap transparan fiberglass (3 % area atap)", "6  Dock +0.70 (27.0 x 2.4 m) di muka gudang",
           "Tidak ada bukaan pada sisi samping; pintu darurat PD1-PD2 di dinding belakang (A-102)."]
    for i, t in enumerate(key): s.tx(25, 62 - i * 6.2 + 12, t, S_M, bold=(i == 0))
    s.save(pdf)

# ====================== A-301 POTONGAN A-A ======================
def sheet_section(pdf):
    s = Sheet("A-301", "POTONGAN X-X (portal + kemiringan atap)", "1:100", "Arsitektur / Struktur", 5)
    k = 10.0; X0, Y0 = 38.0, 150.0
    X = lambda x: X0 + x * k; Y = lambda z: Y0 + z * k
    # tanah & urugan
    s.poly([(X(-1.5), Y(-1.8)), (X(32.0), Y(-1.8)), (X(32.0), Y(0)), (X(-1.5), Y(0))], fc=SOIL, hatch="////", lw=0.18, z=1)
    s.ln(X(-1.5), Y(0), X(32.0), Y(0), 0.35)
    s.rect(X(-0.5), Y(0), 31, 0.45 * k, fc="#f1ead9", hatch="....", lw=0.18, z=2)
    s.rect(X(-0.5), Y(0.45), 31, 0.10 * k, fc="#cfcfcf", hatch="xx", lw=0.18, z=2)
    s.rect(X(0), Y(0.55), 30 * k, 0.15 * k, fc="#a8a8a8", lw=0.35, z=3)
    s.ln(X(0), Y(0.62), X(30), Y(0.62), 0.13, ls=(0, (3, 1)), z=4)
    # pondasi
    for fx, px in ((-0.5, 0.0), (29.0, 29.5)):
        s.rect(X(fx), Y(-1.5), 1.5 * k, 0.4 * k, fc=CONC, hatch="..", lw=0.35, z=3)
        s.rect(X(px), Y(-1.1), 0.5 * k, 1.8 * k, fc=CONC, hatch="..", lw=0.35, z=3)
    s.rect(X(1.0), Y(-1.1), 28 * k, 0.4 * k, fc=CONC, hatch="..", lw=0.35, z=3)
    for bx in (-0.05, 29.45): s.rect(X(bx), Y(0.7), 0.6 * k, 0.25, fc="k", lw=0.1, z=5)
    # dinding
    for sx, d in ((0, -1), (30, 1)):
        s.rect(X(sx) if d == 1 else X(-0.12), Y(0.7), 0.12 * k, 2.0 * k, fc=HEB, hatch="//", lw=0.25, z=4)
        xo = X(sx + d * 0.12)
        s.ln(xo, Y(2.7), xo, Y(EAVE), 0.5, z=4)
        for gz in (3.2, 4.7, 6.2): s.rect(min(X(sx), X(sx + d * 0.1)), Y(gz) - 0.4, 1.0, 0.8, fc="k", lw=0.1, z=5)
    # portal (kontur tunggal)
    s_ = TAN; zt = lambda x: zroof(x) - 0.20; zb = lambda x: zt(x) - 0.6 / math.cos(SL)
    pts = [(0, 0.7), (0, zt(0)), (15, zt(15)), (30, zt(30)), (30, 0.7), (29.5, 0.7), (29.5, zb(29.5)), (15, zb(15)), (0.5, zb(0.5)), (0.5, 0.7)]
    s.poly([(X(a), Y(b)) for a, b in pts], fc="#7a7a7a", lw=0.7, z=5)
    # atap
    rl = [(X(-0.5), Y(EAVE - 0.5 * TAN)), (X(15), Y(RIDGE)), (X(30.5), Y(EAVE - 0.5 * TAN))]
    s.pl(rl, 0.5, z=6); s.pl([(a, b - 0.5) for a, b in rl], 0.13, ls=(0, (3, 1)), z=6)
    i = 0
    while True:
        xr = 1.2 * i * math.cos(SL) - 0.0
        if xr > 15.0: break
        for xx in (xr, 30 - xr):
            s.rect(X(xx) - 0.7, Y(zroof(xx)) - 2.0, 1.4, 1.5, fc="k", lw=0.1, z=6)
        i += 1
    for sx, d in ((0, -1), (30, 1)):
        gx = X(sx + d * 0.5); s.rect(gx - 1.5, Y(EAVE - 0.5 * TAN) - 3.4, 3.0, 3.0, fc="w", lw=0.35, z=6)
        s.ln(gx, Y(EAVE - 0.5 * TAN) - 3.4, gx, Y(0.3), 0.35, z=6)
    # tag (kiri)
    leads = [(1, (1.9, 3.5), (0.5, 3.5)), (2, (6.0, 6.0), (6.0, zb(6.0))), (3, (11, 9.6), (11, zroof(11))),
             (4, (-1.2, 8.0), (-0.6, EAVE - 0.5 * TAN - 0.3)), (5, (-1.2, 1.7), (-0.12, 1.7)), (6, (-1.2, 4.7), (-0.12, 4.7)),
             (7, (5, 1.9), (5, 0.66)), (8, (-1.2, 0.62), (-0.5, 0.25)), (9, (-1.2, -1.3), (-0.5, -1.3)), (10, (12, -0.35), (12, -0.7)),
             (11, (1.9, 1.05), (0.5, 0.74))]
    for n, (tx_, tz), (lx, lz) in leads:
        s.ln(X(tx_), Y(tz), X(lx), Y(lz), 0.18, z=7); s.circ(X(lx), Y(lz), 0.5, 0.1, "k", z=7); s.tag(X(tx_), Y(tz), n)
    # dimensi & level
    s.dim_h([X(0), X(15), X(30)], Y(RIDGE) + 14, ["15000", "15000"], ext_to=Y(RIDGE) + 3.5)
    s.dim_h([X(0), X(30)], Y(-1.8) - 7, ["30000"], ext_to=Y(-1.8) - 1, up=False)
    s.dim_v([Y(-1.5), Y(0), Y(0.7), Y(EAVE), Y(RIDGE)], X(33.2), ["1500", "700", "6000", "2645"], ext_to=X(30.8), side=1)
    for z, t in ((-1.5, "-1.50"), (0, "+/-0.00"), (0.7, "+0.70"), (EAVE, "+6.70"), (RIDGE, "+9.35")):
        s.level(X(35.4), Y(z), t, False, ln_len=len(t) * 2.0 + 4)
    s.tx(X(15), Y(zb(15)) - 9, "kemiringan atap 10 deg", S_M, ha="center")
    s.vtitle(35, 273, "POTONGAN X-X (portal tipikal)", "1:100")
    key = ["KETERANGAN", f"1  Kolom {SC['name']} BJ37", f"2  Rafter {SR['name']} BJ37 (hasil analisa pendahuluan)",
           "3  Atap spandek galvalum 0.30 BIRU + foil + gording C150x50x20x3.2 @1.2 m", "4  Talang galvalum + pipa tegak 4 inci",
           "5  Hebel 10 cm s.d. +2.70", "6  Spandek galvalum 0.30 BIRU + girt C100x50x20x2.3 @1.5 m",
           "7  Lantai beton K-300 t=150 + wiremesh M8-150 + plastik", "8  Sirtu padat t=100 + urugan tanah padat t=450 s.d. +0.70",
           "9  Telapak 1.5 x 1.5 x 0.4 + pedestal 0.5 x 0.5 (K-300)", "10 Sloof pengikat 25/40 (menahan thrust portal)", "11 Base plate + angkur M24 x4"]
    for i, t in enumerate(key): s.tx(25, 120 - i * 6.2, t, S_M, bold=(i == 0))
    data = ["DATA PENDAHULUAN (ASUMSI, wajib ditinjau ahli struktur)", "Bentang 30 m, jarak portal 6 m, 11 portal; sisi 6.0 m; atap 10 deg",
            "DL 0.30 + LL 0.58 kN/m2; angin q 0.50 kN/m2; BJ37 (fy 240)", "Mu maks +-430 kN.m; H terfaktor +-72 kN; V +-116 kN"]
    for i, t in enumerate(data): s.tx(232, 112 - i * 6.2, t, S_S if i else S_M, bold=(i == 0))
    s.save(pdf)

if __name__ == "__main__":
    ents = load_dxf()
    with PdfPages(OUT) as pdf:
        sheet_site(pdf, ents); sheet_plan(pdf); sheet_front(pdf); sheet_side(pdf); sheet_section(pdf)
    for no, bad in REGISTRY: print(no, "tabrakan teks:", bad if bad else "0")
