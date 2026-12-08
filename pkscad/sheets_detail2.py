"""Enlarged construction details (redrawn from general building practice, not copied from any source):
A-503 kusen aluminium, A-504 lantai / plint / plafon / manhole, S-505 prinsip penulangan.
Values not given by the RAB are marked ASUMSI; reinforcement must be verified by a structural engineer."""
from __future__ import annotations

from ezdxf.enums import TextEntityAlignment as TA

from pkscad import model as M
from pkscad.paper import Sheet
from pkscad.views import View, view_title

L = TA.MIDDLE_LEFT
FR_W, FR_D = 101.6, 44.5          # kusen aluminium 4" (101.6 x 44.5)
H = 180                           # note text 1.8 mm


def brk_h(v: View, u0, u1, z):
    """Horizontal break line (zig-zag) from u0 to u1 at z."""
    m = (u0 + u1) / 2
    d = (u1 - u0) * 0.08
    v.poly([(u0 - 10, z), (m - d, z), (m - d / 2, z + d), (m + d / 2, z - d), (m + d, z), (u1 + 10, z)], "V-THIN")


def brk_v(v: View, u, z0, z1):
    m = (z0 + z1) / 2
    d = (z1 - z0) * 0.08
    v.poly([(u, z0 - 10), (u, m - d), (u + d, m - d / 2), (u - d, m + d / 2), (u, m + d), (u, z1 + 10)], "V-THIN")


def notes(s: Sheet, x, y, rows, gap=400):
    for i, t in enumerate(rows):
        s.text(t, x, y - i * gap, h=H, align=L)


def sealant(v: View, u, z, r=5):
    v.circle(u, z, r, "V-SEEN")                                       # backer rod
    v.hatch([(u - r, z + r), (u + r, z + r), (u + r, z + r + 4), (u - r, z + r + 4)], "SOLID")


# ===================================================================== A-503
def _wall_planes(v: View, z0, z1, hatch=True):
    """Hebel 100 + plester/aci 25 each side; u=0 outside face, u=150 inside face."""
    if hatch:
        v.cut_rect(25, z0, 125, z1, "ANSI37")
    v.rect(0, z0, 25, z1, "V-SEEN")
    v.rect(125, z0, 150, z1, "V-SEEN")


def window_head(v: View):
    z_lat = 10                                                        # 10 mm joint above the frame
    v.cut_rect(25, z_lat, 125, z_lat + 150, "AR-CONC")                # balok latei 10x15
    for u in (50, 100):
        v.circle(u, z_lat + 35, 5, "S-REBAR", fill=True)
    v.rect(38, z_lat + 22, 112, z_lat + 135, "S-REBAR")
    v.cut_rect(25, z_lat + 150, 125, 300, "ANSI37")
    v.rect(0, z_lat, 25, 300, "V-SEEN")
    v.rect(125, z_lat, 150, 300, "V-SEEN")
    brk_h(v, 0, 150, 300)
    v.rect(0, z_lat - 0, 24, z_lat + 0.5, "V-THIN")
    v.rect(8, z_lat, 16, z_lat + 10, "V-CUT")                         # alur tetesan pada plester
    # frame + sash + glass
    v.rect(24, -FR_D, 24 + FR_W, 0, "V-CUT")
    v.rect(30, -FR_D + 6, 24 + FR_W - 6, -6, "V-THIN")
    v.rect(40, -95, 110, -FR_D, "V-CUT")                              # daun jendela (sash)
    v.rect(70, -95, 80, -80, "V-SEEN")                                # karet kaca
    v.line((75, -80), (75, -200), "V-GLASS")
    v.line((72.5, -200), (72.5, -80), "V-GLASS")
    brk_h(v, 30, 120, -200)
    sealant(v, 14, 2)
    sealant(v, 136, 2)
    for at, z, t in (((100, 120), 260, "Hebel 10 cm, plester + aci 25 mm, cat"),
                     ((75, 60), 180, "Balok latei 10x15, 2D10, Ø8-200"),
                     ((136, 6), 30, "Backer rod Ø10 + sealant silikon (dalam & luar)"),
                     ((60, -20), -60, "Kusen aluminium 4\" (101.6 x 44.5)"),
                     ((105, -70), -120, "Daun jendela casement, karet EPDM"),
                     ((75, -150), -180, "Kaca bening 5 mm")):
        v.label(t, at, (230, z), h=H)
    v.label("Alur tetesan (drip) 8x10 pada plester", (12, 15), (12, 340), h=H)
    v.dim((24, -FR_D), (24, 0), -50, vertical=True)
    v.text("LUAR", -40, -150, h=200)
    v.text("DALAM", 190, -150, h=200)


def window_sill(v: View):
    _wall_planes(v, -300, -40)
    v.cut_rect(25, -40, 125, -10, "AR-CONC")                          # rollag / meja beton tipis
    v.cut_poly([(0, -40), (0, -14), (24, -10), (24, -14), (-35, -20), (-35, -32), (-24, -32), (-24, -40)],
               "AR-SAND")                                             # sloope plester + alur tetesan

    v.rect(125, -40, 165, -10, "V-SEEN")                              # meja jendela dalam (plester + keramik)
    brk_h(v, 0, 150, -300)
    v.rect(24, 0, 24 + FR_W, FR_D, "V-CUT")
    v.rect(30, 6, 24 + FR_W - 6, FR_D - 6, "V-THIN")
    for u in (34, 44):
        v.rect(u, 0, u + 6, 3, "V-SEEN")                              # weep hole
    v.rect(40, FR_D, 110, 95, "V-CUT")
    v.rect(70, 80, 80, 95, "V-SEEN")
    v.line((75, 95), (75, 200), "V-GLASS")
    v.line((72.5, 95), (72.5, 200), "V-GLASS")
    brk_h(v, 30, 120, 200)
    sealant(v, 14, -14, r=4)
    sealant(v, 136, -9, r=4)
    v.dim_chain([(-35, -300), (0, -300), (25, -300), (125, -300), (150, -300)], -40, total=False)
    for at, z, t in (((75, 150), 170, "Kaca bening 5 mm, karet EPDM"),
                     ((60, 20), 70, "Ambang kusen alum. + lubang drainase (weep hole)"),
                     ((140, -20), -10, "Meja jendela dalam: plester + keramik"),
                     ((136, -5), -70, "Backer rod + sealant silikon"),
                     ((75, -25), -130, "Meja beton tipis 3 cm (rollag) di atas hebel"),
                     ((100, -150), -250, "Hebel 10 cm, plester + aci, cat"),
                     ((-15, -17), 120, "Sloope plester miring 10%, overstek 35 mm"),
                     ((-29, -36), -190, "Alur tetesan 8x11")):
        v.label(t, at, (230, z), h=H)
    v.text("LUAR", -40, 150, h=200)
    v.text("DALAM", 190, 150, h=200)


def sill_compact(v: View):
    """Revised ambang detail for A-401 (same construction as A-503 detail B, shorter notes)."""
    _wall_planes(v, -120, -40)
    v.cut_rect(25, -40, 125, -10, "AR-CONC")
    v.cut_poly([(0, -40), (0, -14), (24, -10), (24, -14), (-35, -20), (-35, -32), (-24, -32), (-24, -40)], "AR-SAND")
    v.rect(125, -40, 165, -10, "V-SEEN")
    brk_h(v, 0, 150, -120)
    v.rect(24, 0, 24 + FR_W, FR_D, "V-CUT")
    v.rect(30, 6, 24 + FR_W - 6, FR_D - 6, "V-THIN")
    for u in (34, 44):
        v.rect(u, 0, u + 6, 3, "V-SEEN")
    v.rect(40, FR_D, 110, 95, "V-CUT")
    v.line((75, 95), (75, 150), "V-GLASS")
    v.line((72.5, 95), (72.5, 150), "V-GLASS")
    brk_h(v, 30, 120, 150)
    sealant(v, 14, -14, r=4)
    sealant(v, 136, -9, r=4)
    v.dim_chain([(-35, -120), (0, -120), (150, -120)], -50, total=False)
    for at, z, t in (((75, 130), 130, "Kaca 5 mm, karet EPDM"),
                     ((60, 20), 70, "Kusen alum. 4\" + weep hole"),
                     ((-15, -17), 20, "Sloope miring 10% + alur tetesan"),
                     ((136, -5), -30, "Backer rod + sealant"),
                     ((75, -25), -80, "Rollag beton 3 cm"),
                     ((100, -100), -120, "Hebel + plester/aci")):
        v.label(t, at, (230, z), h=H)


def window_jamb(v: View):
    """Plan: u along the wall (opening starts at u=10), v across the wall (0 = outside face)."""
    v.cut_rect(-150, 0, 0, 150, "AR-CONC")                            # kolom praktis KP 15x15
    for u, w in ((-112, 38), (-38, 38), (-112, 112), (-38, 112)):
        v.circle(u, w, 5, "S-REBAR", fill=True)
    brk_v(v, -150, 0, 150)
    v.rect(10, 24, 10 + FR_D, 24 + FR_W, "V-CUT")
    v.rect(16, 30, 10 + FR_D - 6, 24 + FR_W - 6, "V-THIN")
    v.rect(10 + FR_D, 40, 10 + FR_D + 50, 110, "V-CUT")              # sash
    v.line((10 + FR_D + 50, 75), (300, 75), "V-GLASS")
    v.line((10 + FR_D + 50, 72.5), (300, 72.5), "V-GLASS")
    brk_v(v, 300, 30, 120)
    for w in (12, 138):
        sealant(v, 5, w - 5, r=4)
    v.dim((-150, 0), (0, 0), -60)
    v.dim((10, 0), (10 + FR_D, 0), -60)
    v.label("Kolom praktis KP 15x15, 4D10 (E.24)", (-75, 75), (-75, 250), h=H)
    for at, w, t in (((5, 140), 190, "Sealant + backer rod keliling"),
                     ((30, 100), 130, "Kusen alum. 4\", sekrup + fisher @400"),
                     ((80, 60), 60, "Engsel friction stay, handle + kunci"),
                     ((200, 75), -20, "Kaca bening 5 mm")):
        v.label(t, at, (330, w), h=H)
    v.text("LUAR", 220, -40, h=200)
    v.text("DALAM", 220, 190, h=200)


def hebel_anchor(v: View):
    """Elevation: hebel courses 600x200 against column K1, anchors every 2 courses."""
    v.cut_rect(-350, 0, 0, 1000, "AR-CONC")
    for z in range(0, 1000, 200):
        off = 0 if (z // 200) % 2 == 0 else 300
        v.line((0, z), (1200, z), "V-SEEN")
        for u in range(-off + 600, 1200, 600):
            if u > 0:
                v.line((u, z), (u, z + 200), "V-SEEN")
    v.rect(0, 0, 1200, 1000, "V-CUT")
    brk_v(v, 1200, 0, 1000)
    for z in (400, 800):
        v.line((-200, z), (200, z), "S-REBAR")
        v.circle(-200, z, 6, "S-REBAR", fill=True)
    v.dim((1300, 0), (1300, 400), 80, vertical=True)
    v.dim((1300, 400), (1300, 800), 80, vertical=True)
    v.dim((-200, 1000), (0, 1000), 80)
    v.dim((0, 1000), (200, 1000), 80)
    v.label("Angkur Ø10 L=400 tiap 2 lapis - ASUMSI", (150, 800), (500, 1350), h=H)
    v.label("Kolom K1 35x35", (-175, 300), (-450, 150), h=H)
    v.label("Hebel 600x200x100, perekat mortar instan", (900, 300), (700, -200), h=H)


def window_details(s: Sheet):
    window_head(View(s, 3700, 21000, 20))
    view_title(s, 6500, 16300, "DETAIL A - KEPALA KUSEN JENDELA W01", "1:5", w=8000)
    window_sill(View(s, 3700, 10600, 20))
    view_title(s, 6500, 2700, "DETAIL B - AMBANG JENDELA W01", "1:5", w=8000)
    window_jamb(View(s, 18800, 21500, 20))
    view_title(s, 21500, 19300, "DETAIL C - KUSEN TEGAK JENDELA (DENAH)", "1:5", w=8000)
    hebel_anchor(View(s, 19500, 9500, 5))
    view_title(s, 21500, 7600, "DETAIL D - ANGKUR HEBEL KE KOLOM", "1:20", w=8000)
    notes(s, 16500, 5900, [
        "CATATAN:",
        "1. Kusen pintu D02/D03: kepala & kusen tegak = detail A & C; tanpa ambang (rata lantai).",
        "2. Angkur hebel: 200 mm dibor + epoxy ke kolom, 200 mm di nat; ukuran lubang cek di lapangan.",
        "3. Sealant silikon netral; backer rod polyethylene Ø10.",
        "4. Detail ini prinsip pelaksanaan; ASUMSI perlu konfirmasi owner/konsultan.",
    ], gap=380)


# ===================================================================== A-504
def plint(v: View):
    v.cut_rect(0, -175, 350, -40, "AR-CONC")                          # dak t=13,5 (+ spesi)
    brk_v(v, 350, -175, 0)
    v.rect(150, -40, 350, -10, "V-THIN")                              # spesi 30
    v.hatch([(150, -40), (350, -40), (350, -10), (150, -10)], "AR-SAND")
    v.rect(153, -10, 350, 0, "V-CUT")                                 # keramik 10 mm, nat 3 mm
    v.cut_rect(25, -40, 125, 400, "ANSI37")
    v.rect(0, -40, 25, 400, "V-SEEN")
    v.rect(125, 92, 150, 400, "V-SEEN")                              # plester di atas plint
    v.rect(125, 0, 140, 80, "V-THIN")                                # perekat plint
    v.rect(140, 2, 150, 80, "V-CUT")                                 # plint keramik 10 mm, rata dinding
    v.rect(144, 80, 150, 86, "V-THIN")                              # alur / tali air 6x6
    v.rect(125, 86, 150, 92, "V-SEEN")                              # plaster stop
    brk_h(v, 0, 150, 400)
    v.dim((400, 0), (400, 80), 40, vertical=True)
    v.dim((400, -40), (400, 0), 40, vertical=True)
    for at, z, t in (((75, 250), 380, "Hebel 10 cm"),
                     ((140, 300), 320, "Plester + aci 25 mm, cat (E.27-E.29)"),
                     ((147, 86), 230, "Tali air (alur) 6x6 mm + plaster stop"),
                     ((145, 50), 140, "Plint keramik h=80 (E.39), rata dinding"),
                     ((300, -5), 50, "Keramik 60x60 (E.38), nat 3 mm"),
                     ((300, -25), -50, "Spesi 1:4 tebal 30 mm - ASUMSI"),
                     ((300, -100), -150, "Dak t=13,5 cm (S-502)")):
        v.label(t, at, (480, z), h=H)


def floor_junction(v: View):
    """Keramik baru Lt2 bertemu lantai bangunan lama: steel inlay sebagai garis pemisah."""
    v.cut_rect(-350, -175, 0, -40, "ANSI31")                          # plat lama
    v.cut_rect(0, -175, 350, -40, "AR-CONC")                          # plat baru
    for z in (-120, -70):
        v.line((-150, z), (150, z), "S-REBAR")
    v.rect(-350, -40, -3, -10, "V-THIN")
    v.rect(3, -40, 350, -10, "V-THIN")
    v.hatch([(3, -40), (350, -40), (350, -10), (3, -10)], "AR-SAND")
    v.rect(-350, -10, -6, 0, "V-CUT")
    v.rect(6, -10, 350, 0, "V-CUT")
    v.cut_rect(-2.5, -50, 2.5, 0, "SOLID")                            # steel inlay 5/50
    brk_v(v, -350, -175, 0)
    brk_v(v, 350, -175, 0)
    v.dim((300, -175), (300, -40), 30, vertical=True)
    for at, z, t in (((0, -25), 160, "Steel inlay (stainless) 5x50 - ASUMSI"),
                     ((250, -5), 90, "Keramik baru 60x60 (E.38)"),
                     ((-250, -5), 20, "Finishing lantai lama (cek elevasi)"),
                     ((100, -120), -220, "Angkur kimia D10 @300 (S-504) - ASUMSI"),
                     ((250, -100), -290, "Dak baru t=13,5 cm"),
                     ((-250, -100), -360, "Plat bangunan lama (eksisting)")):
        v.label(t, at, (400, z), h=H)


def ceiling_shadowline(v: View):
    _wall_planes(v, -200, 450)
    brk_h(v, 0, 150, 450)
    brk_h(v, 0, 150, -200)
    v.poly([(150, 40), (150, -12), (175, -12)], "V-CUT")             # profil shadowline L
    v.rect(160, 0, 450, 12, "V-CUT")                                  # papan akustik
    brk_v(v, 450, 0, 12)
    v.rect(170, 12, 450, 52, "V-SEEN")                                # hollow 20x40 memanjang
    v.cut_rect(300, 52, 340, 92, "SOLID")                             # hollow 40x40 induk (potongan)
    v.line((320, 92), (320, 440), "V-SEEN")                           # rod Ø6
    v.rect(310, 92, 330, 130, "V-THIN")                               # klip penggantung
    brk_h(v, 280, 360, 440)
    for at, z, t in (((320, 300), 400, "Penggantung rod Ø6 + klip @1200, ke gording - ASUMSI"),
                     ((75, 360), 320, "Dinding hebel + plester"),
                     ((320, 72), 240, "Rangka hollow galv. 40x40 (induk) @1200"),
                     ((400, 32), 160, "Rangka hollow 20x40 @600"),
                     ((400, 6), 80, "Papan plafon akustik 60x120 (E.37)"),
                     ((150, 20), 0, "Profil L alum. 20x20 di dinding - ASUMSI"),
                     ((155, 6), -80, "Celah shadowline 10 mm")):
        v.label(t, at, (520, z), h=H)


def manhole(v: View):
    for a, b in ((-550, -320), (320, 550)):
        v.rect(a, 0, b, 12, "V-CUT")
        v.rect(a, 12, b, 52, "V-SEEN")
    v.rect(-320, 12, -300, 52, "V-CUT")                               # hollow 20x40 bingkai bukaan
    v.rect(300, 12, 320, 52, "V-CUT")
    v.poly([(-300, 30), (-300, 0), (-280, 0)], "V-SEEN")              # siku penumpu panel
    v.poly([(300, 30), (300, 0), (280, 0)], "V-SEEN")
    v.rect(-295, 0, 295, 12, "V-CUT")                                 # panel akses (lepas)
    v.rect(-295, 12, 295, 32, "V-THIN")
    for u in (-450, 450):
        v.line((u, 52), (u, 380), "V-SEEN")
        brk_h(v, u - 40, u + 40, 380)
    brk_v(v, -550, 0, 52)
    brk_v(v, 550, 0, 52)
    v.dim((-300, -60), (300, -60), -40)
    v.text("BUKAAN 600 x 600 (A-105)", 0, -200, h=200)
    for at, z, t in (((450, 250), 340, "Penggantung rod Ø6 @1200 - ASUMSI"),
                     ((310, 40), 220, "Bingkai hollow 20x40 keliling"),
                     ((290, 15), 100, "Siku alum. 20x20 penumpu panel"),
                     ((100, 6), -20, "Panel akses lepas (papan sama)")):
        v.label(t, at, (620, z), h=H)


def finish_details(s: Sheet):
    plint(View(s, 3000, 20500, 20))
    view_title(s, 9000, 16400, "DETAIL E - PLINT KERAMIK", "1:5", w=7000)
    ceiling_shadowline(View(s, 19000, 21000, 10))
    view_title(s, 25000, 16400, "DETAIL F - PLAFON SHADOWLINE", "1:10", w=7000)
    floor_junction(View(s, 7000, 10500, 10))
    view_title(s, 9000, 5800, "DETAIL G - PERTEMUAN LANTAI BARU & LAMA", "1:10", w=8000)
    manhole(View(s, 24500, 10500, 5))
    view_title(s, 25000, 5800, "DETAIL H - MANHOLE PLAFON 600x600", "1:20", w=7000)
    notes(s, 2600, 3300, [
        "CATATAN: plint pada semua dinding berkeramik (A-104); shadowline pada keliling plafon hall & ruang (A-105).",
        "Steel inlay di batas lantai lama-baru dan tiap ±6 m sebagai garis kontrol retak - ASUMSI.",
    ], gap=380)


# ===================================================================== S-505
def column_hooks(v: View):
    b, c = 350, 30
    v.cut_rect(0, 0, b, b, "AR-CONC")
    v.rect(c, c, b - c, b - c, "S-REBAR")
    cs = c + 8 + 6.5
    for i in range(4):
        t = cs + i * (b - 2 * cs) / 3
        for x, y in ((t, cs), (t, b - cs), (cs, t), (b - cs, t)):
            v.circle(x, y, 6.5, "S-REBAR", fill=True)
    # 135° hooks at the top-left corner, extension 6d >= 75
    v.line((c, b - c), (c + 75 * 0.707 + 10, b - c - 75 * 0.707 - 10), "S-REBAR")
    v.line((c + 8, b - c), (c + 8 + 75 * 0.707 + 10, b - c - 75 * 0.707 - 10), "S-REBAR")
    v.dim((0, 0), (b, 0), -60)
    v.dim((b, 0), (b, b), 60, vertical=True)
    v.dim((0, b - c), (0, b), -60, vertical=True)
    v.label("Kait 135°, panjang 6d ≥ 75 mm", (c + 40, b - c - 40), (-60, b + 120), h=H)
    v.label("Sengkang Ø10-100 / Ø10-150 (E.16), kait selang-seling", (b - c, b / 2), (b + 120, b + 40), h=H)
    v.label("Tulangan utama 12D13 (E.16)", (b - cs, cs), (b + 120, 60), h=H)
    v.label("Selimut 30 mm", (b - 15, b / 3), (b + 120, -60), h=H)


def std_hooks(v: View):
    d = 13
    # 90°: 12d extension
    v.poly([(0, 400), (0, 0), (12 * d + 4 * d, 0)], "S-REBAR")
    v.dim((0, -40), (16 * d, -40), -30)
    v.text("KAIT 90° : 12d (D13 = 156)", 100, -170, h=H)
    # 180°: 4d >= 65
    ox = 330
    import math
    r = 2 * d                                                         # bend Ø4d for D13 (ASUMSI tampilan)
    arc = [(ox + r - r * math.cos(math.radians(t)), 60 - r * math.sin(math.radians(t))) for t in range(0, 181, 15)]
    v.poly([(ox, 400), (ox, 60)] + arc + [(ox + 2 * r, 60 + 65)], "S-REBAR")
    v.text("KAIT 180° : 4d ≥ 65", ox + 26, 470, h=H)
    # 135° stirrup: 6d >= 75
    ox = 500
    v.poly([(ox + 60, 240), (ox, 300), (ox + 300, 300), (ox + 300, 0), (ox, 0), (ox, 285), (ox + 60, 225)],
           "S-REBAR")                                                 # both 135° hooks at the same corner
    v.text("KAIT SENGKANG 135° : 6d ≥ 75", ox + 150, 380, h=H)


def beam_long(v: View):
    Lb = 5800
    for x in (0, Lb):
        v.rect(x - 175, -600, x + 175, 1050, "V-SEEN")
    v.rect(175, 0, Lb - 175, 500, "V-CUT")
    v.line((0, 1050), (Lb, 1050), "V-THIN")
    brk_h(v, -175, 175, -600)
    brk_h(v, Lb - 175, Lb + 175, -600)
    top, bot = 500 - 45, 45
    v.poly([(-120, top - 200), (-120, top), (Lb + 120, top), (Lb + 120, top - 200)], "S-REBAR")   # 2D16 menerus
    v.poly([(-100, bot + 200), (-100, bot), (Lb + 100, bot), (Lb + 100, bot + 200)], "S-REBAR")   # 2D16 menerus
    for x0, x1 in ((-90, Lb / 4), (3 * Lb / 4, Lb + 90)):
        for dz in (25, 70):
            v.line((x0, top - dz), (x1, top - dz), "S-REBAR")         # +2D16 atas tumpuan
    for dz in (25, 70):
        v.line((Lb / 4 - 300, bot + dz), (3 * Lb / 4 + 300, bot + dz), "S-REBAR")   # +2D16 bawah lapangan
    for x in [225] + list(range(375, Lb - 175, 150)):
        v.line((x, bot - 10), (x, top + 10), "S-REBAR")
    for x in (Lb / 4, 3 * Lb / 4):
        v.line((x, -250), (x, 700), "V-HIDDEN")
    v.dim_chain([(0, -400), (Lb / 4, -400), (3 * Lb / 4, -400), (Lb, -400)], -150)
    v.dim((175, 0), (225, 0), -120)
    for x, t in ((Lb / 8, "TUMPUAN L/4"), (Lb / 2, "LAPANGAN L/2"), (7 * Lb / 8, "TUMPUAN L/4")):
        v.text(t, x, 750, h=200)
    for at, to, t in (((1200, top - 25), (1200, 1640), "B: atas 2D16 menerus + 2D16 tambahan tumpuan s/d L/4 (= 4D16, E.19)"),
                      ((2550, bot + 25), (2550, 1420), "C: bawah 2D16 menerus + 2D16 tambahan lapangan (= 4D16, E.19)"),
                      ((975, 225), (975, -250), "A: sengkang Ø10-100 tumpuan, Ø10-150 lapangan (E.19); pertama 50 mm dari kolom"),
                      ((-120, top - 150), (600, 1860), "Kait 90° 12d ke dalam kolom tepi"),
                      ((3450, top), (3450, 1200), "Sambungan lewatan 40d: atas di lapangan, bawah di tumpuan")):
        v.label(t, at, to, h=H)


def slab_two_way(v: View):
    Lx, Ly = 4000, 3200
    for pts in ([(-100, -100), (Lx + 100, -100), (Lx + 100, 100), (-100, 100)],
                [(-100, Ly - 100), (Lx + 100, Ly - 100), (Lx + 100, Ly + 100), (-100, Ly + 100)]):
        v.poly(pts, "V-HIDDEN", closed=True)
    for u in (0, Lx):
        v.poly([(u - 100, 100), (u - 100, Ly - 100)], "V-HIDDEN")
        v.poly([(u + 100, 100), (u + 100, Ly - 100)], "V-HIDDEN")
    for y in range(250, Ly, 500):                                     # tulangan bawah (digambar @500 skematik)
        v.line((150, y), (Lx - 150, y), "S-REBAR")
    for x in range(250, Lx, 500):
        v.line((x, 150), (x, Ly - 150), "S-REBAR")
    q = Lx / 4
    for y in (700, Ly - 700):                                         # tulangan atas tumpuan Lx/4
        v.poly([(-60, y - 60), (-60, y), (q, y), (q, y - 60)], "S-REBAR")
        v.poly([(Lx + 60, y - 60), (Lx + 60, y), (Lx - q, y), (Lx - q, y - 60)], "S-REBAR")
    for x in (900, Lx - 900):
        v.poly([(x - 60, -60), (x, -60), (x, q), (x - 60, q)], "S-REBAR")
        v.poly([(x - 60, Ly + 60), (x, Ly + 60), (x, Ly - q), (x - 60, Ly - q)], "S-REBAR")
    v.dim((0, -400), (q, -400), -100)
    v.dim((Lx - q, -400), (Lx, -400), -100)
    v.text("Lx/4", q / 2, -900, h=H)
    v.text("Lx/4", Lx - q / 2, -900, h=H)
    v.text("Lx pendek, Ly panjang (panel: S-102)", Lx / 2, -1300, h=H)
    v.text("Arah Lx di lapis terluar", Lx / 2, -1700, h=H)
    v.label("Bawah D10-200 dua arah (E.21)", (2250, Ly - 150), (2250, Ly + 500), h=H)
    v.label("Atas D10-200 dua arah (E.21)", (900, Ly - 200), (900, Ly + 900), h=H)


def rebar_principles(s: Sheet):
    column_hooks(View(s, 3500, 22500, 10))
    view_title(s, 7200, 19700, "DETAIL KAIT SENGKANG K1", "1:10", w=6000)
    std_hooks(View(s, 13800, 23000, 10))
    view_title(s, 17800, 20200, "KAIT STANDAR (SNI 2847)", "1:10", w=6000)
    slab_two_way(View(s, 22500, 22300, 0.8))
    view_title(s, 25000, 19700, "PLAT 2 ARAH (DENAH)", "1:125", w=5500)
    beam_long(View(s, 2300, 8000, 4))
    view_title(s, 14000, 4500, "BALOK INDUK 25x50 MEMANJANG - PRINSIP TULANGAN (BENTANG 5800)", "1:25", w=9000)
    notes(s, 1800, 3300, [
        "CATATAN: jumlah & diameter tulangan sesuai RAB (S-501). Kerapatan sengkang tumpuan, panjang penyaluran",
        "dan lewatan WAJIB diverifikasi ahli struktur (SNI 2847/1726) sebelum pelaksanaan. Gambar ini prinsip, bukan hitungan.",
    ], gap=380)
