"""Steel & connection details: S-503 kuda-kuda, S-504 tangga baja & annex, M-501 bracket ODU & RWP."""
from __future__ import annotations

import math

from ezdxf.enums import TextEntityAlignment as TA

from pkscad import model as M
from pkscad import sheets_arch as SA
from pkscad.paper import Sheet
from pkscad.views import View, view_title

L = TA.MIDDLE_LEFT
H = 200          # label text 2.0 mm (supplementary notes in detail views)


def note_block(s: Sheet, x, y, rows, h=200, gap=340):
    for i, t in enumerate(rows):
        s.text(t, x, y - i * gap, h=h, align=L)


def bolt(v: View, u, w, r=8):
    v.circle(u, w, r, "S-STEEL")


def cnp_section(v: View, u, w, hgt, b, t=3, rot=False):
    """C channel cross-section, web at u, flanges to +u (rot: flanges to -u)."""
    s = -1 if rot else 1
    pts = [(u, w), (u + s * b, w), (u + s * b, w + 20), (u + s * (b - t), w + 20), (u + s * (b - t), w + t),
           (u + s * t, w + t), (u + s * t, w + hgt - t), (u + s * (b - t), w + hgt - t), (u + s * (b - t), w + hgt - 20),
           (u + s * b, w + hgt - 20), (u + s * b, w + hgt), (u, w + hgt)]
    v.cut_poly(pts, "SOLID")


def concrete(v: View, u0, w0, u1, w1):
    v.cut_rect(u0, w0, u1, w1, "AR-CONC")


# ===================================================================== S-503
def truss_details(s: Sheet):
    k = 100 / 75
    x0, x1 = M.ROOF_X0, M.ROOF_X1
    v = View(s, 16000 - k * (x0 + x1) / 2, 20000 - k * M.RING_TOP, k)
    SA.truss_elev(v)
    for x in (M.GX[0], M.GX[-1]):
        v.cut_rect(x - 75, M.RING_BOT, x + 75, M.RING_TOP, "AR-CONC")
        v.line((x, M.RING_BOT - 600), (x, M.RING_BOT), "V-HIDDEN")
    v.dim_chain([(x, M.RING_BOT - 400) for x in (M.ROOF_X0, M.GX[0], M.RIDGE_X, M.GX[-1], M.ROOF_X1)], -900)
    v.dim((M.GX[-1] + 900, M.RING_TOP), (M.GX[-1] + 900, M.RIDGE_TOP), 900, vertical=True)
    for x, lab in ((M.GX[0], "A"), (M.RIDGE_X, "B"), (6000, "C")):
        z = M.roof_top(x) if lab != "A" else M.RING_TOP + 100
        v.circle(x, z, 450, "V-SYMB")
        v.text(lab, *((x - 800, z - 400) if lab == "A" else (x + 600, z + 500)), h=250)   # A: clear of the eave
    v.label("Top chord CNP200x75x20x2.3 (E.34)", (3000, M.roof_top(3000) - 100), (3500, M.RIDGE_TOP + 900), h=H)
    v.label("Bottom chord CNP200", (12500, M.RING_TOP + 100), (13000, M.RING_TOP - 600), h=H)
    xn = M.truss_nodes()[3]
    v.label("Diagonal / vertikal CNP100 (ASUMSI)", (xn, M.RING_TOP + M.CHORD + 400), (11500, M.RIDGE_TOP + 900), h=H)
    v.label("Gording C75 @1000 (E.35)", (14500, M.roof_top(14500) + 80), (16500, M.RIDGE_TOP + 300), h=H)
    view_title(s, 16000, 16300, "KUDA-KUDA KK1 BENTANG 17.2 m (TIPIKAL AS D, C, B, A)", "1:75", w=14000)

    # --- detail A: tumpuan pada ring balok (1:20)
    k = 5
    v = View(s, 4500, 11000, k)
    concrete(v, -75, -400, 75, 0)
    v.cut_rect(-75, -550, 75, -400, "AR-B816")
    v.cut_rect(-110, 0, 110, 10, "SOLID")
    for u in (-45, 45):
        v.line((u, 10), (u, -300), "S-STEEL")
        v.line((u - 20, -300), (u + 20, -300), "S-STEEL")
    v.rect(-110, 10, 650, 210, "V-SEEN")
    v.line((-110, 30), (650, 30), "V-THIN")
    v.line((-110, 190), (650, 190), "V-THIN")
    ts = M.TS
    hb = 200 / math.cos(math.radians(M.SLOPE_S))
    v.poly([(-450, 210 - 450 * ts), (650, 210 + 650 * ts)], "V-SEEN")
    v.poly([(-450, 210 + hb - 450 * ts), (650, 210 + hb + 650 * ts)], "V-SEEN")
    v.poly([(-90, 15), (380, 15), (380, 210 + 380 * ts + hb - 10), (-90, 210 - 90 * ts + hb - 10)], "V-HIDDEN", True)
    for u, w in ((60, 110), (220, 110), (60, 300), (220, 345)):
        bolt(v, u, w)
    v.label("Pelat buhul t=6", (380, 300), (700, 650), h=H)
    v.label("Baut M12, 4 bh", (220, 110), (700, 350), h=H)
    v.label("Base plate 220x150x10", (100, 5), (700, 50), h=H)
    v.label("Angkur 2 M12 L=300", (45, -200), (700, -250), h=H)
    v.label("Ring balok 15x20", (0, -300), (700, -450), h=H)
    # dimensions above the plate: below it their extension lines would cut every leader to the ring/anchors
    v.dim((-45, 10), (45, 10), 750)                                  # anchor spacing (icsqa DIM-007)
    v.dim((-110, 10), (110, 10), 950)                                # base plate width
    view_title(s, 4500, 6300, "DETAIL A - TUMPUAN KK1", "1:20", w=6500)

    # --- detail B: puncak (1:20)
    v = View(s, 15500, 12000, k)
    tn = M.TN
    hn = 200 / math.cos(math.radians(M.SLOPE_N))
    v.poly([(-600, -600 * ts), (0, 0), (600, -600 * tn)], "V-SEEN")
    v.poly([(-600, -hb - 600 * ts), (0, -max(hb, hn)), (600, -hn - 600 * tn)], "V-SEEN")
    v.rect(-50, -750, 50, -max(hb, hn), "V-SEEN")
    v.poly([(-300, -300 * ts - hb + 10), (0, -10), (300, -300 * tn - hn + 10), (120, -700), (-120, -700)],
           "V-HIDDEN", True)
    for u, w in ((-150, -180), (150, -200), (0, -400), (0, -580)):
        bolt(v, u, w)
    v.rect(-250, 0, 250, 40, "V-SEEN")
    v.label("Nok uPVC", (100, 40), (650, 300), h=H)
    v.label("Buhul t=6, baut M12", (120, -600), (650, -450), h=H)
    v.label("King post CNP100", (50, -700), (650, -750), h=H)
    v.dim((-120, -700), (120, -700), -200)                           # buhul bottom edge (icsqa DIM-007)
    v.dim((-250, 40), (250, 40), 200)                                # nok cap
    view_title(s, 15500, 6300, "DETAIL B - PUNCAK KK1", "1:20", w=6500)

    # --- detail C: gording (1:10), drawn along the top chord
    v = View(s, 25000, 10500, k)
    v.rect(-400, 0, 400, 200, "V-SEEN")
    v.line((-400, 180), (400, 180), "V-THIN")
    cnp_section(v, -40, 205, 75, 35)
    v.poly([(-40, 205), (-40, 255), (-95, 255), (-95, 205)], "S-STEEL", True)      # siku 50x50
    bolt(v, -70, 230)
    w = 285
    pts = []
    for i in range(17):
        u = -400 + i * 50
        pts.append((u, w + (12 if i % 2 else 0)))
    v.poly(pts, "V-ROOF")
    v.label("Atap uPVC 2 lapis", (200, w + 6), (450, 650), h=H)
    v.label("Gording C75x35", (0, 240), (450, 400), h=H)
    v.label("Siku 50x50 + M10", (-70, 230), (450, 150), h=H)
    v.label("Top chord CNP200", (-300, 100), (450, -100), h=H)
    view_title(s, 25000, 6300, "DETAIL C - GORDING", "1:20", w=6000)
    note_block(s, 2400, 4600, ["Profil baja ringan sesuai RAB E.34/E.35; dimensi buhul & baut = ASUMSI.",
                               "Bentang 17.2 m tanpa kolom tengah: wajib dihitung ahli struktur / supplier.",
                               "Ikatan angin & trekstang dipasang tiap 2 trave (ASUMSI)."], h=220, gap=380)


# ===================================================================== S-504
def keynotes(s: Sheet, v: View, items, x, y):
    """Numbered tags at real points of view v; legend lines at sheet (x, y)."""
    for n, (at, tag, txt) in enumerate(items, 1):
        v.line(at, tag, "V-ANNO")
        a = v.P(*tag)
        s.circle(a[0], a[1], 220, "A-SYMB")
        s.text(str(n), a[0], a[1], h=200, layer="A-SYMB")
        s.text(f"{n}  {txt}", x, y - (n - 1) * 330, h=200, align=L)


def stair_annex_details(s: Sheet):
    # 1 base plate on Lt1 floor (1:20)
    v = View(s, 5050, 22225, 5)
    v.cut_rect(-300, -200, 600, -50, "AR-SAND")
    v.cut_rect(-300, -50, 600, 0, "AR-CONC")
    v.cut_rect(-150, 0, 250, 12, "SOLID")
    for u in (-80, 180):
        v.line((u, 12), (u, -150), "S-STEEL")
    ang = math.atan2(M.RISER, M.TREAD)
    for u0 in (-50, 100):
        v.line((u0, 12), (u0 + 600 * math.cos(ang), 12 + 600 * math.sin(ang)), "V-SEEN")
    keynotes(s, v, [((350, 200), (450, 480), "Ibu tangga CNP150 x2 (ASUMSI)"),
                    ((100, 6), (-200, 250), "Base plate 400x200x12"),
                    ((180, -100), (450, -300), "Dynabolt M12 L=100, 4 bh"),
                    ((-200, -120), (-250, -350), "Lantai parkir eks. (aspal + sirtu)")], 2600, 17700)
    view_title(s, 5800, 18800, "1. TUMPUAN BAWAH (LANTAI LT.1)", "1:20", w=7000)

    # 2 bordes +2.10 bracket to K1 (1:25)
    v = View(s, 13660, 22700, 4)
    v.cut_rect(-175, -600, 175, 500, "AR-CONC")
    v.cut_rect(175, -150, 190, 150, "SOLID")
    v.rect(190, -75, 1200, 75, "V-SEEN")
    v.poly([(190, -75), (190, -400), (500, -75)], "V-SEEN", True)
    v.rect(900, 75, 1500, 225, "V-SEEN")
    for w in (-100, 100):
        bolt(v, 250, w, 10)
    keynotes(s, v, [((183, 100), (450, 400), "Angkur kimia M12 L=150, 4 bh"),
                    ((700, -75), (700, -400), "Bracket CNP150 + pengaku t=8"),
                    ((1200, 225), (1300, 450), "Rangka bordes tengah CNP150"),
                    ((0, -400), (-400, -500), "Kolom K1 35x35")], 12600, 17700)
    view_title(s, 16300, 18800, "2. BRACKET BORDES TENGAH +2.45 KE K1", "1:25", w=7000)

    # 3 top to Lt2 edge beam (1:20)
    v = View(s, 26800, 23470, 5)
    concrete(v, 0, -500, 250, 0)
    concrete(v, 250, -135, 500, 0)
    v.cut_rect(-10, -300, 0, 0, "SOLID")
    v.poly([(-10, -100), (-110, -100), (-110, -110), (-10, -110)], "S-STEEL", True)
    for w in (-60, -230):
        v.line((0, w), (120, w), "S-STEEL")
    v.rect(-500, -100, -110, 50, "V-SEEN")
    v.rect(-500, 50, -110, 62, "V-SEEN")
    keynotes(s, v, [((-5, -230), (-250, -380), "Pelat 300x200x10 + angkur kimia M12"),
                    ((-60, -105), (-350, -200), "Siku 100x100x10 dudukan"),
                    ((-300, 56), (-300, 260), "Rangka bordes Lt2 + plat 3 mm"),
                    ((100, -300), (350, -380), "Balok tepi B1 25x50")], 23100, 17700)
    view_title(s, 26500, 18800, "3. TUMPUAN ATAS (BALOK TEPI LT.2)", "1:20", w=7000)

    # 4 anak tangga & railing (1:25)
    v = View(s, 14000, 8700, 4)
    for i in range(3):
        u, w = i * 270, i * 175
        v.poly([(u, w), (u, w + 175), (u + 270, w + 175)], "V-CUT")
        v.rect(u, w + 172, u + 300, w + 175, "V-CUT")
    v.line((0, -40), (810, 525 - 40), "V-SEEN")
    v.line((0, -190), (810, 525 - 190), "V-SEEN")
    for u in (150, 750):
        w = u * 175 / 270 + 175
        v.line((u, w), (u, w + 1000), "V-SEEN")
    v.line((0, 1175 - 90), (810, 1650 - 90), "V-SEEN")
    v.line((0, 175 + 500), (810, 650 + 500), "V-THIN")
    v.dim((0, 0), (270, 0), -300)
    v.dim((1000, 350), (1000, 525), 120, vertical=True)
    v.dim((1100, 700), (1100, 1700), 120, vertical=True)
    keynotes(s, v, [((450, 1350), (300, 1650), "Pipa GIP Ø1.5\" top rail, rail tengah Ø1\""),
                    ((450, 350), (650, 100), "Plat bordes 3 mm + siku 40x40x4")], 12600, 5500)
    view_title(s, 16300, 6600, "4. ANAK TANGGA & RAILING", "1:25", w=7000)

    # 5 annex edge beam B4 to existing building (1:20)
    v = View(s, 26550, 12000, 5)
    v.cut_rect(-400, -700, 0, 300, "ANSI31")
    concrete(v, 0, -300, 150, 0)
    concrete(v, 150, -120, 500, 0)
    for w in (-70, -230):
        v.line((-250, w), (110, w), "S-REBAR")
        v.circle(110, w, 7, "S-REBAR", fill=True)
    keynotes(s, v, [((-200, 100), (-250, 380), "Struktur bangunan lama (eksisting)"),
                    ((-150, -70), (-250, -500), "Angkur kimia D13 L=250 epoxy, @300"),
                    ((75, -250), (300, -500), "Balok tepi B4 15x30 (ASUMSI)"),
                    ((400, -60), (400, 250), "Dak annex t=13,5 cm")], 23100, 5500)
    view_title(s, 26200, 6600, "5. SAMBUNGAN ANNEX KE BANGUNAN LAMA", "1:20", w=7500)
    note_block(s, 2600, 13000, ["CATATAN:",
                                "Tangga baja tanpa tiang & pondasi.",
                                "Profil & angkur = ASUMSI;",
                                "wajib dicek ahli struktur.",
                                "Uji tarik angkur kimia",
                                "sebelum pembebanan.",
                                "Lokasi: lihat A-501 / S-102."], h=200, gap=340)


# ===================================================================== M-501
def odu_rwp_details(s: Sheet):
    k = 5
    v = View(s, 8500, 17000, k)
    concrete(v, -900, 0, 900, 120)                                        # plat Lt2
    concrete(v, -1100, -330, -900, 120)                                   # balok B1
    for u in (-600, 600):
        v.rect(u - 25, -700, u + 25, 0, "S-STEEL")                       # hanger siku 50x50
        v.line((u - 25, -5), (u - 25, 60), "S-STEEL")
    v.rect(-700, -750, 700, -700, "S-STEEL")                              # dudukan siku
    v.rect(-450, -1300, 450, -750, "V-SEEN")                             # ODU (tampak)
    v.circle(-80, -1025, 210, "V-THIN")
    v.rect(-500, -760, 500, -750, "V-THIN")
    v.line((450, -900), (900, -900), "M-HVAC")
    v.line((900, -900), (900, -100), "M-HVAC")
    v.label("Plat lantai Lt2", (300, 60), (1100, 450), h=H)
    v.label("Hanger siku 50x50x5 + dynabolt M10", (600, -350), (1100, -150), h=H)
    v.label("Dudukan siku 50x50x5", (650, -725), (1100, -500), h=H)
    v.label("ODU AC + karet peredam", (300, -1100), (1100, -850), h=H)
    v.label("Pipa refrigeran + drain ke Lt2", (900, -600), (1100, -1200), h=H)
    view_title(s, 9500, 9000, "1. BRACKET GANTUNG ODU DI BAWAH PLAT LT.2", "1:20", w=10000)
    note_block(s, 3000, 7200, ["Posisi ODU: lihat ME-102 (parkiran Lt1).",
                               "Bawah ODU min. +2.40 dari lantai parkir.",
                               "Jumlah ODU = jumlah AC Lt2, dibagi rata."], h=200, gap=330)
    # 2 talang & RWP (1:10)
    v = View(s, 27000, 21500, k)
    v.poly([(-200, 0), (-200, -200), (100, -200), (150, 0)], "V-CUT")
    v.line((-400, 70), (300, 70 - 700 * M.TS), "V-ROOF")
    v.line((-50, -200), (-50, -350), "V-CUT")
    v.line((40, -200), (40, -350), "V-CUT")
    v.rect(-50, -1300, 40, -350, "V-SEEN")
    for w in (-600, -1100):
        v.rect(-90, w - 15, 80, w + 15, "S-STEEL")
        v.line((80, w), (230, w), "S-STEEL")
    v.cut_rect(230, -1400, 500, 100, "AR-CONC")
    v.label("Talang galvalum 0.4 mm", (-150, -100), (-900, 300), h=H)
    v.label("RWP PVC Ø3\" (AW)", (0, -800), (-900, -800), h=H)
    v.label("Klem @1500 ke kolom", (-50, -1100), (-900, -1300), h=H)
    v.label("Atap uPVC", (200, 70 - 600 * M.TS), (600, 400), h=H)
    view_title(s, 27000, 13500, "2. TALANG & PIPA AIR HUJAN", "1:20", w=7000)
