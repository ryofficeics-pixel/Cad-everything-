"""Architectural detail sheets: sampul, tangga, pintu/jendela, potongan dinding."""
from __future__ import annotations

from ezdxf.enums import TextEntityAlignment as TA

from pkscad import model as M
from pkscad import sheets_arch as SA
from pkscad.plans import Sheet
from pkscad.views import View, view_title

L = TA.MIDDLE_LEFT


def lines(s: Sheet, x, y, rows, h=190, gap=420, layer="A-TEXT"):
    for i, t in enumerate(rows):
        s.text(t, x, y - i * gap, h=h, align=L, layer=layer)


def table(s: Sheet, x, y, cols, rows, rh=520, h=170):
    """cols: [(header, width)]; rows: list of tuples."""
    W = sum(w for _, w in cols)
    n = len(rows) + 1
    s.rect(x, y - n * rh, x + W, y, "V-SEEN")
    for i in range(1, n):
        s.line((x, y - i * rh), (x + W, y - i * rh), "V-SEEN" if i == 1 else "V-THIN")
    cx = x
    for j, (head, w) in enumerate(cols):
        if j:
            s.line((cx, y), (cx, y - n * rh), "V-THIN")
        s.text(head, cx + 120, y - rh / 2, h=h, align=L)
        for i, r in enumerate(rows, 1):
            s.text(str(r[j]), cx + 120, y - i * rh - rh / 2, h=h, align=L)
        cx += w


# ===================================================================== G-001
def cover(s: Sheet):
    from pkscad.drawset import sheet_list
    s.text("GAMBAR KERJA (DED) - DRAFT", 17500, 27000, h=450)
    s.text("GUDANG 2 PKS - PERLUASAN (ADD 1)", 17500, 25900, h=700)
    s.text("Lt.1 Parkir  |  Lt.2 Hall / Ruang Meeting", 17500, 24900, h=300)
    s.line((4000, 24300), (31000, 24300), "V-CUT")
    s.text("DAFTAR GAMBAR", 3000, 23400, h=320, align=L)
    rows = [("G-001", "SAMPUL & DAFTAR GAMBAR"), ("A-101", "DENAH LANTAI 1 (PARKIR)"),
            ("A-102", "DENAH LANTAI 2 (HALL)")] + [(no, t) for no, t, *_ in sheet_list()[1:]]
    table(s, 3000, 22900, [("NO.", 1600), ("JUDUL", 9400)], rows, rh=470, h=165)
    x2 = 16500
    s.text("SPESIFIKASI UMUM (RAB Q-STK-020X26 rev 6)", x2, 23400, h=320, align=L)
    spec = [
        "STRUKTUR",
        "- Beton K300 (fc' 25 MPa): kolom, balok, plat, sloof,",
        "  footplat; kolom praktis K250",
        f"- Besi {M.SPEC['besi']}",
        "- K1 35x35 (12D13), K2 15x20 (6D13), KP 15x15 (4D10)",
        "- B1 20x45, B2 15x25, plat t=12 cm, RB 15x20",
        "- Footplat 100x100x20 D13-150, galian -1.50",
        "- Sloof S1 15x40, S2 15x20",
        "ARSITEKTUR",
        "- Dinding hebel 10 cm, plester + aci, cat (E.27-E.29)",
        "- Jendela aluminium 60x150 kaca 5 mm (E.30)",
        "- Lantai Lt2 keramik 60x60 (E.38); Lt1 aspal (E.60)",
        "- Plafon akustik 60x120, rangka hollow (E.37) +8.00",
        "- Atap uPVC 2 lapis, rangka CNP/kanal C (E.34-E.35)",
        "- Tangga darurat baja 2 unit (Barat Daya & Barat Laut)",
        "MEKANIKAL / ELEKTRIKAL",
        "- Lampu LED panel, saklar, stop kontak (E.4x)",
        "- AC split 2 PK & 1 PK, smoke detector, MCFA",
        "- Panel SDP Lt1 - lihat ME-101 / ME-102",
    ]
    for i, t in enumerate(spec):
        bold = not t.startswith(("-", " "))
        s.text(t, x2, 22700 - i * 440, h=210 if bold else 180, align=L)
    s.text("LEGENDA SINGKATAN", x2, 13700, h=260, align=L)
    lines(s, x2, 13200, ["ASUMSI = usulan perencana, perlu konfirmasi owner/struktur",
                         "E.xx = kode item RAB;  FFL = finish floor level",
                         "KK = kuda-kuda;  RB = ring balok;  KP = kolom praktis",
                         "MCFA = master control fire alarm;  SDP = sub distribution panel",
                         "RWP = rain water pipe"], h=175, gap=400)
    s.text("PERHATIAN", x2, 10600, h=260, align=L)
    lines(s, x2, 10100, ["1. Gambar ini DRAFT untuk approval, bukan untuk pelaksanaan.",
                         "2. Ukuran dicek di lapangan sebelum fabrikasi/pengecoran.",
                         "3. Struktur (terutama kantilever annex & kuda-kuda) wajib",
                         "   dihitung ulang oleh ahli struktur bersertifikat.",
                         "4. Elevasi mengikuti kesepakatan: Lt2 +4.20, plafon +8.00,",
                         "   ring balok +8.20 (DWG owner FFL +4.00 diabaikan).",
                         "5. Pertanyaan terbuka: lihat daftar Q pada transmittal."], h=175, gap=400)


# ===================================================================== A-501
def stair_detail(s: Sheet):
    st = M.STAIRS["S"]
    y0, y1 = st["f1"][0], st["bordes"][1]
    k = 1.5                                  # 1:75 fits the full run (12.9 m) on A3
    v = View(s, 17000 - k * (y0 + y1) / 2, 16800, k)
    SA.stair_side(v, "S")
    SA.ground(v, y0 - 1200, y1 + 600)
    for (ya, yb) in (st["land"], st["bordes"]):
        for y in (ya, yb):
            v.rect(y - 300, -400, y + 300, -200, "V-HIDDEN")
    v.line((y1, M.FFL2), (y1, M.RING_TOP), "V-CUT")
    v.text("DINDING SELATAN BANGUNAN", y1 + 250, 6000, h=170, rot=90)
    v.dim_chain([(st["f1"][0], 0), (st["f1"][1], 0), (st["land"][1], 0), (st["f2"][1], 0), (y1, 0)], -700 / k)
    v.dim((y0 - 600, 0), (y0 - 600, M.LANDING_Z), -300, vertical=True)
    v.dim((y0 - 600, M.LANDING_Z), (y0 - 600, M.FFL2), -300, vertical=True)
    for z, lab in ((0, "±0.00"), (M.LANDING_Z, "+2.10 BORDES"), (M.FFL2, "+4.20 LT.2")):
        v.level(y1 + 600, z, lab)
    v.label("Anak tangga plat bordes 3 mm + siku 40x40, 12 x 175/300", (3500, 900), (3700, 4600))
    v.label("Ibu tangga UNP150 / CNP150 x2 - ASUMSI", (4300, 1200), (4300, -1750))
    v.label("Railing pipa Ø1.5\" h=1000, tiang Ø1.5\" jarak ≤1100", (8000, 3700 + M.RAIL_H), (8600, 6400))
    v.label("Kolom penyangga hollow 100x100x4 / WF - ASUMSI", (st["land"][0], 1000), (6000, 2800))
    v.label("Pondasi setempat 60x60, lihat S-101", (st["land"][1], -300), (11000, -1750))
    view_title(s, 17000, 13700, "POTONGAN MEMANJANG TANGGA DARURAT (TIPIKAL Barat Daya / Barat Laut)", "1:75",
               w=17000)

    # ---- plan 1:75 (stair runs left->right on sheet)
    v = View(s, 17000 - k * (y0 + y1) / 2, 10900, k)
    x0, x1 = st["x"]
    xc = (x0 + x1) / 2

    def P(y, x):
        return (y, x - xc)
    v.poly([P(y0, x0), P(y1, x0), P(y1, x1), P(y0, x1)], "V-SEEN", closed=True)
    for fl in (st["f1"], st["f2"]):
        for i in range(M.N_RISER + 1):
            y = fl[0] + i * M.TREAD
            if y <= fl[1]:
                v.line(P(y, x0), P(y, x1), "V-THIN")
    for y in (st["land"][0], st["land"][1], st["bordes"][0]):
        v.line(P(y, x0), P(y, x1), "V-SEEN")
    v.line(P(y0, x0 - 50), P(y1, x0 - 50), "V-CUT")
    v.line(P(st["f1"][0] + 150, xc), P(st["f2"][1] - 150, xc), "V-ANNO")
    v.poly([P(st["f2"][1] - 400, xc - 150), P(st["f2"][1] - 150, xc), P(st["f2"][1] - 400, xc + 150)], "V-ANNO")
    v.text("NAIK", (st["f1"][0] + 900), 120 / k + 0, h=150)
    v.text("BORDES +2.10", sum(st["land"]) / 2, 0, h=140)
    v.text("BORDES +4.20", sum(st["bordes"]) / 2, 0, h=170)
    v.line(P(y1, x1 + 50), P(y1, x1 + 400), "V-CUT")
    v.dim(P(y0, x0), P(y0, x1), -400, vertical=True)
    v.dim_chain([P(st["f1"][0], x0), P(st["f1"][1], x0), P(st["land"][1], x0), P(st["f2"][1], x0), P(y1, x0)],
                -700)
    view_title(s, 17000, 7700, "DENAH TANGGA DARURAT", "1:75", w=8000)

    # ---- detail anak tangga & railing 1:20 (k = 5)
    v = View(s, 3500, 2300, 5)
    for i in range(3):
        y, z = i * 300, i * 175
        v.poly([(y, z), (y, z + 175), (y + 300, z + 175)], "V-CUT")
        v.rect(y, z + 175 - 3, y + 330, z + 175, "V-CUT")
        v.poly([(y + 300, z + 175 - 3), (y + 300, z + 175 - 40), (y + 296, z + 175 - 40)], "V-SEEN")
    v.line((0, -40), (900, 525 - 40), "V-SEEN")
    v.line((0, -190), (900, 525 - 190), "V-SEEN")
    v.dim((0, 0), (300, 0), -260)
    v.dim((1000, 175), (1000, 350), 100, vertical=True)
    s.text("DETAIL ANAK TANGGA 1:20", 6000, 6400, h=240)
    lines(s, 9300, 5200, ["Plat bordes 3 mm, siku 40x40x4", "Ibu tangga CNP150 (ASUMSI)",
                          "Las penuh, cat dasar zinc chromate", "+ cat akhir 2 lapis",
                          "Optrede 175, antrede 300 (2R+A=650)"], h=170, gap=380)
    v = View(s, 22500, 1300, 5)
    v.line((0, 0), (0, 1000), "V-CUT")
    v.line((-24, 0), (-24, 1000), "V-SEEN")
    v.line((24, 0), (24, 1000), "V-SEEN")
    v.rect(-400, 976, 600, 1024, "V-SEEN")
    v.line((-400, 500), (600, 500), "V-SEEN")
    v.line((-400, 120), (600, 120), "V-SEEN")
    v.rect(-100, -10, 100, 0, "V-CUT")
    v.dim((600, 0), (600, 1000), 150, vertical=True)
    s.text("DETAIL RAILING 1:20", 23000, 7000, h=240)
    lines(s, 27500, 5200, ["Pipa GIP Ø1.5\" top rail", "Rail tengah Ø1\" (2 baris)",
                           "Base plate 200x200x8,", "angkur 4 x M12"], h=170, gap=380)


# ===================================================================== A-502
TYPES = [
    # code, w, h, desc, material, qty, location
    ("J1", 600, 1500, "Jendela casement 1 daun", "Kusen aluminium 4\", kaca 5 mm", 5, "Hall Lt2 S/W/N"),
    ("J2", 1218, 1500, "Jendela 2 daun", "Kusen aluminium 4\", kaca 5 mm", 1, "Ruang 1 (Timur)"),
    ("P1", 1000, 2300, "Pintu darurat 1 daun", "Pintu besi tahan api, panic bar - ASUMSI", 2, "Akses tangga darurat"),
    ("P2", 1207, 2300, "Pintu 1.5 daun", "Kusen alum., daun panel/kaca - ASUMSI", 1, "Ruang 1"),
    ("P3", 900, 2300, "Pintu 1 daun", "Kusen alum., daun panel/kaca - ASUMSI", 1, "Ruang 2"),
]


def frame_elev(v: View, w, h, kind):
    f = 100 if kind[0] == "J" else 60
    v.rect(0, 0, w, h, "V-CUT")
    v.rect(f / 2 + 0, f / 2 if kind[0] == "J" else 0, w - f / 2, h - f / 2, "V-SEEN")
    if kind[0] == "J":
        leaves = 1 if w < 900 else 2
        lw = (w - f) / leaves
        for i in range(leaves):
            a = f / 2 + i * lw
            v.rect(a + 20, f / 2 + 20, a + lw - 20, h - f / 2 - 20, "V-THIN")
            hinge = a + 20 if i == 0 else a + lw - 20
            far = a + lw - 20 if i == 0 else a + 20
            v.poly([(far, f / 2 + 20), (hinge, h / 2), (far, h - f / 2 - 20)], "V-HIDDEN")
            for t in (0.3, 0.55):
                v.line((a + lw * t, h * 0.6), (a + lw * (t + 0.2), h * 0.75), "V-GLASS")
    else:
        lw = (w - f) if w < 1100 else (w - f) * 0.67
        v.rect(f / 2, 0, f / 2 + lw, h - f / 2, "V-THIN")
        if w >= 1100:
            v.rect(f / 2 + lw, 0, w - f / 2, h - f / 2, "V-THIN")
        v.poly([(f / 2 + lw, 0), (f / 2, (h - f / 2) / 2), (f / 2 + lw, h - f / 2)], "V-HIDDEN")
        v.rect(f / 2 + lw - 150, 950, f / 2 + lw - 60, 1100, "V-SEEN")
        if kind == "P1":
            v.rect(f / 2 + 80, 950, f / 2 + lw - 80, 1010, "V-SEEN")
        else:
            v.rect(f / 2 + 150, 1100, f / 2 + lw - 150, h - 300, "V-THIN")


def door_window_schedule(s: Sheet):
    k = 5
    x = 2500
    base = 15000
    for code, w, h, *_ in TYPES:
        v = View(s, x, base + (M.SILL - M.FFL2) * k if code[0] == "J" else base, k)
        frame_elev(v, w, h, code)
        v.dim((0, h), (w, h), 120)
        v.dim((w, 0), (w, h), 120, vertical=True)
        if code[0] == "J":
            v2 = View(s, x, base, k)
            v2.line((-100, 0), (w + 100, 0), "V-GROUND")
            v2.dim((-150, 0), (-150, M.SILL - M.FFL2), -150, vertical=True)
        else:
            v.line((-100, 0), (w + 100, 0), "V-GROUND")
        s.text(code, x + k * w / 2, base - 900, h=380)
        s.circle(x + k * w / 2, base - 900, 550, "A-TEXT")
        x += k * w + 1200
    s.text("TAMPAK KUSEN (dilihat dari dalam) - SKALA 1:20", 17000, 28500, h=280)
    rows = [(c, f"{w} x {h}", d, m, q, loc, "+0.90" if c[0] == "J" else "±0.00")
            for c, w, h, d, m, q, loc in TYPES]
    table(s, 2500, 12900, [("KODE", 1300), ("UKURAN (mm)", 2400), ("TIPE", 3700), ("BAHAN", 6400),
                           ("JML", 1000), ("LOKASI", 3600), ("AMBANG", 1500)], rows, rh=560)
    lines(s, 2500, 9300, [
        "CATATAN:",
        "1. Ukuran = lubang kusen (DWG owner); cek ulang di lapangan sebelum fabrikasi.",
        "2. Jumlah jendela di DWG owner = 5 bh J1 + 1 bh J2; RAB E.30 perlu disesuaikan (lihat Q).",
        "3. Ambang jendela +0.90 dari FFL Lt2 (+5.10); tinggi pintu 2300.",
        "4. Aksesoris: engsel, handle, kunci, grendel, sealant sekeliling kusen.",
        "5. Pintu darurat P1 membuka ke arah luar (tangga), dilengkapi door closer.",
    ], h=180, gap=430)
    # detail ambang jendela 1:5 (k=20)
    v = View(s, 25000, 3300, 20)
    v.cut_rect(0, 0, 100, 150, "ANSI37")
    v.cut_rect(0, 250, 100, 300, "ANSI37")
    v.rect(0, 150, 100, 250, "V-CUT")
    v.line((50, 160), (50, 240), "V-GLASS")
    v.poly([(-15, 0), (-15, 150), (0, 150)], "V-SEEN")
    v.poly([(100, 150), (130, 140), (130, 0)], "V-SEEN")
    v.text("Kusen alum. 4\"", 200, 200, h=150, align=L)
    v.text("Kaca 5 mm", 200, 150, h=150, align=L)
    v.text("Hebel + plester", 200, 50, h=150, align=L)
    v.text("Meja jendela miring 10%", 200, 100, h=150, align=L)
    s.text("DETAIL AMBANG 1:5", 27000, 1700, h=220)


# ===================================================================== A-503
def wall_detail(s: Sheet):
    k = 2
    v = View(s, 6500, 6200, k)
    u0, u1 = -1600, 2300
    # earth & footing
    SA.pavement(v, 175, u1)
    v.line((u0, 0), (-175, 0), "V-GROUND")
    v.hatch([(u0, -1700), (u1, -1700), (u1, -200), (175, -200), (175, M.FP_TOP), (500, M.FP_TOP),
             (500, M.FP_BOT), (550, M.LK_BOT), (-550, M.LK_BOT), (-500, M.FP_BOT), (-500, M.FP_TOP),
             (-175, M.FP_TOP), (-175, 0), (u0, 0)], "EARTH", scale=20)
    v.cut_rect(-550, M.LK_BOT, 550, M.FP_BOT, "SOLID")
    v.cut_rect(-500, M.FP_BOT, 500, M.FP_TOP, "AR-CONC")
    v.cut_rect(-75, M.S1_BOT, 75, M.S1_TOP, "AR-CONC")
    v.rect(-175, M.FP_TOP, 175, M.B1_BOT, "V-SEEN")
    v.text("KOLOM K1 (di belakang)", 0, 1800, h=150, rot=90)
    # beam, slab, floor
    v.cut_rect(-100, M.B1_BOT, 100, M.SLAB_TOP, "AR-CONC")
    v.cut_rect(100, M.SLAB_BOT, u1, M.SLAB_TOP, "AR-CONC")
    v.rect(200, M.SLAB_TOP, u1, M.FFL2, "V-SEEN")
    v.line((u1, M.B1_BOT - 200), (u1, M.FFL2 + 200), "V-THIN")
    # wall lt2 with window
    wa, wb = M.WALL_S
    v.cut_rect(wa, M.SLAB_TOP, wb, M.SILL, "ANSI37")
    v.rect(wa, M.SILL, wb, M.SILL + M.WIN_H, "V-CUT")
    v.line(((wa + wb) / 2, M.SILL + 50), ((wa + wb) / 2, M.SILL + M.WIN_H - 50), "V-GLASS")
    v.cut_rect(wa, M.SILL + M.WIN_H, wb, M.RING_BOT, "ANSI37")
    v.cut_rect(wa - 0, M.SILL + M.WIN_H, wb, M.SILL + M.WIN_H + 150, "AR-CONC")
    v.cut_rect(wa, M.RING_BOT, wb, M.RING_TOP, "AR-CONC")
    # plafon
    v.line((wb, M.PLAFON), (u1, M.PLAFON), "V-CUT")
    v.line((wb, M.PLAFON + 15), (u1, M.PLAFON + 15), "V-SEEN")
    for x in (600, 1800):
        v.line((x, M.PLAFON + 15), (x, M.rafter_bot(x) - 0), "V-THIN")
    # roof
    xs = [M.ROOF_X0, u1]
    v.poly([(x, M.roof_top(x)) for x in xs] + [(x, M.rafter_bot(x)) for x in xs[::-1]], "V-SEEN", closed=True)
    v.rect(wa, M.RING_TOP, u1, M.RING_TOP + M.CHORD, "V-SEEN")
    v.poly([(x, M.roof_top(x) + M.ROOFING) for x in xs], "V-ROOF")
    for x in (-300, 700, 1700):
        z = M.roof_top(x)
        v.rect(x - 40, z, x + 40, z + 120, "V-SEEN")
    xe = M.ROOF_X0
    v.rect(xe - 25, M.rafter_bot(xe) - 50, xe, M.roof_top(xe) + 100, "V-CUT")
    # levels & dims
    for z, lab in ((0, "±0.00"), (M.FFL2, "+4.20 LT.2"), (M.PLAFON, "+8.00 PLAFON"),
                   (M.RING_TOP, "+8.20 RING"), (M.FP_BOT, "-1.50")):
        v.level(u1 + 300, z, lab)
    v.dim_chain([(u0 + 200, 0), (u0 + 200, M.FFL2), (u0 + 200, M.SILL), (u0 + 200, M.SILL + M.WIN_H),
                 (u0 + 200, M.RING_TOP)], -200, vertical=True)
    v.dim((M.ROOF_X0, M.EAVE + 400), (0, M.EAVE + 400), 200)
    # leaders (text to the right of the section)
    tx = u1 + 2400
    notes = [
        ((-200, M.roof_top(-200) + M.ROOFING), M.EAVE + 700, "Atap uPVC 2 lapis, gording C75 @1000 (E.35)"),
        ((xe, M.EAVE), M.EAVE + 200, "Listplank GRC 20 cm + talang - ASUMSI"),
        ((1200, M.RING_TOP + 100), M.RING_TOP - 100, "Kuda-kuda CNP200 (E.34), angkur ke RB"),
        (((wa + wb) / 2, M.RING_TOP - 100), M.RING_TOP - 500, "Ring balok 15x20, 4D10 Ø8-200"),
        ((1200, M.PLAFON), M.PLAFON - 900, "Plafon akustik 60x120, rangka hollow, +8.00"),
        ((wa, M.SILL + M.WIN_H + 75), M.SILL + M.WIN_H + 200, "Balok latei 10x15, 2D10"),
        (((wa + wb) / 2, M.SILL + 700), M.SILL + 700, "Jendela J1 kusen alum. 4\", kaca 5 mm"),
        ((wa, M.SILL - 400), M.SILL - 500, "Hebel 10 cm, plester+aci, cat (E.27-E.29)"),
        ((1200, M.FFL2), M.FFL2 + 150, "Keramik 60x60 + spesi (E.38)"),
        ((1200, M.SLAB_TOP - 60), M.SLAB_TOP - 400, "Plat t=12 cm, D10-250 / Ø8-250"),
        ((0, M.B1_BOT + 200), M.B1_BOT - 500, "Balok B1 20x45"),
        ((1200, -25), 400, "Aspal hotmix 5 cm (E.60)"),
        ((1200, -120), -400, "Base sirtu/agregat 15 cm, dipadatkan"),
        ((0, M.S1_TOP - 200), -1000, "Sloof S1 15x40"),
        ((300, M.FP_TOP - 100), M.FP_TOP - 300, "Footplat FP1 100x100x20"),
        ((300, M.LK_BOT + 25), M.LK_BOT - 300, "Lantai kerja 5 cm"),
    ]
    for at, zt, txt in notes:
        v.label(txt, at, (tx, zt), h=170)
    view_title(s, 8000, 1700, "POTONGAN DINDING SELATAN", "1:50", w=8000)

    # ---- detail A: tumpuan kuda-kuda di ring balok 1:10 (k=10)
    v = View(s, 24000, 18500, 10)
    v.cut_rect(0, -300, 150, 0, "ANSI37")
    v.cut_rect(0, 0, 150, 200, "AR-CONC")
    for x, z in ((35, 35), (115, 35), (35, 165), (115, 165)):
        v.circle(x, z, 5, "S-REBAR", fill=True)
    v.rect(-20, 200, 300, 210, "V-CUT")
    v.rect(-20, 210, 300, 410, "V-SEEN")
    v.line((20, 210), (20, 410), "V-THIN")
    for x in (40, 110):
        v.line((x, 210), (x, 60), "S-REBAR")
    v.label("Base plate 10 mm + 2 angkur M12", (100, 205), (400, 520), h=170)
    v.label("Kuda-kuda CNP200 (bottom chord)", (200, 300), (400, 330), h=170)
    v.label("Ring balok 15x20, 4D10", (75, 100), (400, 80), h=170)
    v.label("Dinding hebel 10 cm", (75, -200), (400, -200), h=170)
    s.text("DETAIL A - TUMPUAN KUDA-KUDA 1:10", 26500, 13200, h=230)

    # ---- detail B: hubungan plat - dinding Lt2 1:10
    v = View(s, 24000, 6500, 10)
    v.cut_rect(-100, -450, 100, -120, "AR-CONC")
    v.cut_rect(-100, -120, 300, 0, "AR-CONC")
    v.cut_rect(50, 0, 200, 450, "ANSI37")
    v.rect(200, 0, 300, 50, "V-SEEN")
    v.rect(-100, -450, 300, 0, "V-CUT")
    v.line((125, -100), (125, 120), "S-REBAR")
    v.label("Stek Ø8 tiap 600 ke dinding/KP", (125, 80), (380, 360), h=170)
    v.label("Keramik + spesi, plint 10 cm", (250, 40), (380, 120), h=170)
    v.label("Plat t=12 cm", (250, -60), (380, -150), h=170)
    v.label("Balok B1 20x45 (tepi)", (0, -300), (380, -380), h=170)
    v.label("Waterproofing coating tepi plat 30 cm - ASUMSI", (-100, -20), (-150, 300), h=170)
    s.text("DETAIL B - TEPI PLAT & DINDING LT.2 1:10", 26500, 1700, h=230)
