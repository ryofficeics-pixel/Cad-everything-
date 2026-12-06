"""Structural sheets: denah pondasi, balok/plat, kolom Lt2/ring/kuda-kuda, detail penulangan."""
from __future__ import annotations

from ezdxf.enums import TextEntityAlignment as TA

from pkscad import model as M
from pkscad.paper import Sheet
from pkscad.sheets_me import GRID, grid_dims
from pkscad.rework import grid_bubbles
from pkscad.views import View, view_title


def tag(v: View, txt, x, y, h=170, rot=0):
    v.text(txt, x, y, h=h, rot=rot)


def double(v: View, a, b, w, layer):
    """Beam/sloof drawn as two parallel lines of width w between points a, b (axis-aligned)."""
    (x0, y0), (x1, y1) = a, b
    if abs(y0 - y1) < 1:
        v.line((x0, y0 - w / 2), (x1, y1 - w / 2), layer)
        v.line((x0, y0 + w / 2), (x1, y1 + w / 2), layer)
    else:
        v.line((x0 - w / 2, y0), (x1 - w / 2, y1), layer)
        v.line((x0 + w / 2, y0), (x1 + w / 2, y1), layer)


def col(v: View, x, y, b, h, pattern="SOLID"):
    v.cut_rect(x - b / 2, y - h / 2, x + b / 2, y + h / 2, pattern)



# ---------------------------------------------------------------- plans
def foundation_plan(s: Sheet):
    grid_bubbles(s, GRID)
    v = View(s, 0, 0)
    for x in (M.GX[0], M.GX[-1]):
        double(v, (x, 0), (x, 15000), 150, "V-SEEN")
    for y in (M.GY[0], M.GY[-1]):
        double(v, (0, y), (17200, y), 150, "V-SEEN")
    for x in M.GX[1:-1]:
        double(v, (x, 0), (x, 15000), 150, "V-THIN")
    for y in M.GY[1:-1]:
        double(v, (0, y), (17200, y), 150, "V-THIN")
    for x, y in M.K1_AT:
        v.rect(x - 550, y - 550, x + 550, y + 550, "V-HIDDEN")
        v.rect(x - 500, y - 500, x + 500, y + 500, "S-FOUND")
        col(v, x, y, *M.K1)
        tag(v, "FP1", x + 750, y - 750, h=150)
    for y in (2500, 12500):
        tag(v, "S1 15x40", -450, y, rot=90)
        tag(v, "S1 15x40", 17650, y, rot=90)
    for x in (2900, 14350):
        tag(v, "S1 15x40", x, 450)
        tag(v, "S1 15x40", x, 15450)
    tag(v, "S2 15x20", 8650, 5300)
    tag(v, "S2 15x20", 5500, 7500, rot=90)
    grid_dims(v)
    v.text("FP1 = footplat 100x100x20, D13-150 dua arah, K300, dasar -1.50 (E.11/E.12)", 12000, -1300, h=170,
           align=TA.MIDDLE_LEFT)
    v.text("S1 = sloof 15x40 keliling (E.13);  S2 = sloof tarik 15x20 as dalam (E.14); atas sloof -0.20",
           12000, -1800, h=170, align=TA.MIDDLE_LEFT)
    v.text("Tangga baja tanpa pondasi (base plate di lantai Lt1, lihat S-504).", 12000, -2300, h=180,
           align=TA.MIDDLE_LEFT)
    v.text("Lantai kerja 5 cm (E.10), pemadatan dasar (E.11). Detail: S-502", 12000, -2800, h=180,
           align=TA.MIDDLE_LEFT)


B2_X = [2900, 8650, 14350]
B2_Y = [2500, 7500, 12500]
B3 = [(125, -2771), (4625, -2771), (5925, -2771), (7325, -3771), (10125, -3771)]


def beam_plan(s: Sheet):
    grid_bubbles(s, GRID)
    v = View(s, 0, 0)
    for x in M.GX:
        double(v, (x, 0), (x, 15000), 200, "S-BEAM")
    for y in M.GY:
        double(v, (0, y), (17200, y), 200, "S-BEAM")
    for x in B2_X:
        double(v, (x, 0), (x, 15000), 150, "S-BEAM")
    for y in B2_Y:
        double(v, (0, y), (17200, y), 150, "S-BEAM")
    for x, y1 in B3:
        double(v, (x, 0), (x, y1), 200, "S-BEAM")
    for (xa, xb, y) in ((125, 4625, -2771), (5925, 7325, -2771), (7325, 10125, -3771)):
        double(v, (xa, y), (xb, y), 150, "S-BEAM")
    for x, y in M.K1_AT:
        col(v, x, y, *M.K1)
    for (xa, xb), (ya, yb) in ((M.NOTCH, (-2846, 0)), ((6000, 7250), (-2696, 154))):
        v.rect(xa, ya, xb, yb, "V-SEEN")
        v.line((xa, ya), (xb, yb), "V-SEEN")
        v.line((xa, yb), (xb, ya), "V-SEEN")
    v.text("VOID", sum(M.NOTCH) / 2, -1400, h=150, rot=90)
    v.text("SHAFT", 6625, -1300, h=150, rot=90)
    for i in range(3):
        for j in range(3):
            cx, cy = (M.GX[i] + M.GX[i + 1]) / 2, (M.GY[j] + M.GY[j + 1]) / 2
            tag(v, "PL t=12", cx - 1450, cy - 1250, h=150)
    tag(v, "PL t=12", 2400, -1400, h=150)
    tag(v, "PL t=12", 8700, -2000, h=150)
    tag(v, "B1 20x45", 2900, 15350)
    tag(v, "B1 20x45", -500, 7500, rot=90)
    tag(v, "B2 15x25", 4300, 2800)
    tag(v, "B2 15x25", 3200, 9000, rot=90)
    tag(v, "B3", 400, -1400, rot=90)
    tag(v, "B3", 9800, -1900, rot=90)  # clear of notes (icsqa TXT-003)
    tag(v, "B4", 2400, -3100)
    tag(v, "B4", 8700, -4100)
    grid_dims(v)
    notes = [
        "Top plat +4.15 (FFL +4.20 setelah keramik).  PL = plat t=12 cm, D10-250 bawah, Ø8-250 atas, dua arah (E.20)",
        "B1 20x45 semua as (E.18);  B2 15x25 tengah bentang dua arah (E.19)",
        "B3 = balok annex 20x45 dari B1 ke B4; B4 = balok tepi 15x30 menempel bangunan lama (angkur kimia, S-504) - ASUMSI",
        "Garis putus = balok di bawah plat. Detail: S-501 / S-502",
    ]
    for i, t in enumerate(notes):
        v.text(t, 10300, -1200 - i * 500, h=180, align=TA.MIDDLE_LEFT)


def kp_positions():
    """Kolom praktis on Lt2 walls: opening jambs + max 3.0 m spacing between K2/KP."""
    pts = []

    def fill(fixed, coord, axis):
        fixed = sorted(set(round(f) for f in fixed))
        out = []
        for a, b in zip(fixed, fixed[1:]):
            n = int((b - a - 1) // 3000)
            out += [a + (b - a) * (i + 1) / (n + 1) for i in range(n)]
        return [(coord, c) if axis == "y" else (c, coord) for c in out + fixed]

    def jambs(wall):
        return [e for w, a, b, k in M.OPENINGS if w == wall for e in (a, b)]
    pts += fill(M.GY + jambs("S") + [-2771], 125, "y")
    pts += fill(M.GY + jambs("N"), 17325, "y")
    pts += fill(M.GX + jambs("W"), 15229, "x")
    pts += fill([10125, 11500, 17200], 229, "x")
    k2 = {(round(x), round(y)) for x, y in M.K2_AT}
    return [(x, y) for x, y in pts if all(abs(x - a) + abs(y - b) > 400 for a, b in k2)]


def ring_truss_plan(s: Sheet):
    grid_bubbles(s, GRID)
    v = View(s, 0, 0)
    rb = [((125, -2771), (125, 15229)), ((17325, 229), (17325, 15229)), ((125, 15229), (17325, 15229)),
          ((10125, 229), (17325, 229)), ((125, -2771), (4625, -2771)), ((4650, -2771), (4650, 229)),
          ((5925, -2771), (5925, 0)), ((5925, -2771), (7325, -2771)), ((7325, -3771), (7325, 229)),
          ((7325, -3771), (10125, -3771)), ((10125, -3771), (10125, 229))]
    for a, b in rb:
        double(v, a, b, 150, "V-SEEN")
    for x, y in M.K2_AT:
        b, h = (M.K2[0], M.K2[1]) if x in (M.GX[0], M.GX[-1]) else (M.K2[1], M.K2[0])
        col(v, x + (125 if x == 0 else -125 if x == 17200 else 0),
            y + (229 if y == 0 else 229 if y == 15000 else 0), b, h)
    for x, y in kp_positions() + M.KP_ANNEX:
        col(v, x, y, *M.KP, pattern="ANSI31")
    for y in M.KK1_Y:
        v.line((0, y), (17200, y), "S-REBAR")
        tag(v, "KK1", 15800, y + 300)
    for y in M.KK2_Y:
        v.line((0, y), (M.RIDGE_X, y), "S-REBAR")
        tag(v, "KK2", 2000, y + 300)
    v.line((M.RIDGE_X, -3846), (M.RIDGE_X, 15229), "V-HIDDEN")
    tag(v, "NOK", M.RIDGE_X + 300, 9000, rot=90)
    grid_dims(v)
    notes = [
        "K2 kolom Lt2 15x20, 6D13 Ø8-150 (E.22) - keliling saja (DWG owner: tanpa kolom tengah)",
        "KP kolom praktis 15x15 4D10 Ø8-200 K250 (E.23) di kusen & maks. 3.0 m;  RB ring balok 15x20 4D10 Ø8-200 (E.24)",
        "KK1 kuda-kuda rangka CNP200 bentang 17.2 m tiap as (E.34);  KK2 rangka miring annex - profil ASUMSI",
        "Sopi-sopi Barat & Timur: KP + ring miring 4D10 (E.25).  Top RB +8.20",
    ]
    for i, t in enumerate(notes):
        v.text(t, 10300, -1200 - i * 500, h=180, align=TA.MIDDLE_LEFT)


# ---------------------------------------------------------------- sections (1:20)
def bars_row(n, y, b, c, d):
    if n == 1:
        return [(b / 2, y)]
    return [(c + d / 2 + i * (b - 2 * c - d) / (n - 1), y) for i in range(n)]


def rc_section(s: Sheet, ox, oy, name, b, h, rows, stirrup, notes, cover=30, k=10):
    """rows: list of (n, dia, 'top'|'bot'|'mid'|'side')"""
    v = View(s, ox - k * b / 2, oy, k)
    v.cut_rect(0, 0, b, h, "AR-CONC")
    c = cover
    v.rect(c, c, b - c, h - c, "S-REBAR")
    v.line((c, h - c), (c + 60, h - c - 60), "S-REBAR")
    v.line((c + 25, h - c), (c + 85, h - c - 60), "S-REBAR")
    cs = c + 8
    for n, d, pos in rows:
        if pos == "top":
            pts = bars_row(n, h - cs - d / 2, b, cs, d)
        elif pos == "bot":
            pts = bars_row(n, cs + d / 2, b, cs, d)
        elif pos == "mid":
            pts = [(cs + d / 2, h / 2), (b - cs - d / 2, h / 2)]
        else:          # perimeter for columns: n bars evenly on 4 faces
            side = n // 4 + 1
            pts = []
            for i in range(side):
                t = cs + d / 2 + i * (b - 2 * cs - d) / (side - 1)
                u = cs + d / 2 + i * (h - 2 * cs - d) / (side - 1)
                pts += [(t, cs + d / 2), (t, h - cs - d / 2), (cs + d / 2, u), (b - cs - d / 2, u)]
            pts = list({(round(x, 1), round(y, 1)) for x, y in pts})
        for x, y in pts:
            v.circle(x, y, d / 2, "S-REBAR", fill=True)
    v.dim((0, 0), (b, 0), -60)
    v.dim((b, 0), (b, h), 60, vertical=True)
    yy = -230
    v.text(name, b / 2, yy, h=260)
    for i, t in enumerate(notes + [f"Sengkang {stirrup}", f"Selimut {cover} mm"]):
        v.text(t, b / 2, yy - 70 - i * 45, h=170)


def rebar_details(s: Sheet):
    r1 = 21000
    rc_section(s, 4000, r1, "K1 35x35", 350, 350, [(12, 13, "perim")], "Ø8-150", ["12 D13 (E.15)"])
    rc_section(s, 10500, r1, "K2 15x20", 150, 200, [(3, 13, "top"), (3, 13, "bot")], "Ø8-150",
               ["6 D13 (E.22)"])
    rc_section(s, 16000, r1, "KP 15x15", 150, 150, [(2, 10, "top"), (2, 10, "bot")], "Ø8-200",
               ["4 D10, K250 (E.23)"], cover=25)
    rc_section(s, 21500, r1, "RB 15x20", 150, 200, [(2, 10, "top"), (2, 10, "bot")], "Ø8-200",
               ["4 D10 (E.24/E.25)"], cover=25)
    rc_section(s, 27500, r1, "B4 15x30 ASUMSI", 150, 300, [(3, 13, "top"), (3, 13, "bot")], "Ø8-150",
               ["3D13 atas / 3D13 bawah"])
    r2 = 10300
    rc_section(s, 3500, r2, "B1 TUMPUAN", 200, 450, [(4, 16, "top"), (3, 16, "bot"), (2, 10, "mid")], "Ø10-150",
               ["4D16 atas, 3D16 bawah", "2D10 tengah (E.18)"])
    rc_section(s, 8700, r2, "B1 LAPANGAN", 200, 450, [(3, 16, "top"), (4, 16, "bot"), (2, 10, "mid")],
               "Ø10-150", ["3D16 atas, 4D16 bawah", "2D10 tengah (E.18)"])
    rc_section(s, 13900, r2, "B3 BALOK ANNEX", 200, 450, [(4, 16, "top"), (3, 16, "bot"), (2, 10, "mid")],
               "Ø10-100", ["= B1 tumpuan, ASUMSI", "PERLU HITUNGAN"])
    rc_section(s, 18900, r2, "B2 15x25", 150, 250, [(3, 13, "top"), (3, 13, "bot")], "Ø8-150",
               ["3D13 atas / 3D13 bawah (E.19)"])
    rc_section(s, 23700, r2, "S1 15x40", 150, 400, [(3, 13, "top"), (3, 13, "bot"), (2, 8, "mid")], "Ø8-150",
               ["3D13 / 3D13, 2Ø8 tengah (E.13)"], cover=40)
    rc_section(s, 28600, r2, "S2 15x20", 150, 200, [(2, 13, "top"), (2, 13, "bot")], "Ø8-150",
               ["2D13 / 2D13 (E.14)"], cover=40)
    # memanjang B1 (1:50)
    v = View(s, 4000, 3700, 2)
    L = 5800
    v.rect(-175, -300, 175, 650, "V-SEEN")
    v.rect(L - 175, -300, L + 175, 650, "V-SEEN")
    v.rect(175, 0, L - 175, 450, "V-CUT")
    v.line((175, 450 - 45), (L - 175, 450 - 45), "S-REBAR")
    v.line((175, 45), (L - 175, 45), "S-REBAR")
    for x in range(225, L - 174, 150):                     # Ø10-150 sepanjang bentang (RAB E.18), pertama 50 dari muka
        v.line((x, 45), (x, 405), "S-REBAR")
    v.line((175, 450 - 70), (L / 4, 450 - 70), "S-REBAR")           # +1D16 atas tumpuan (4D16)
    v.line((3 * L / 4, 450 - 70), (L - 175, 450 - 70), "S-REBAR")
    v.line((L / 4 - 300, 70), (3 * L / 4 + 300, 70), "S-REBAR")     # +1D16 bawah lapangan (4D16)
    v.line((L / 4, -120), (L / 4, 570), "V-HIDDEN")
    v.line((3 * L / 4, -120), (3 * L / 4, 570), "V-HIDDEN")
    v.dim((0, 0), (L / 4, 0), -350)
    v.dim((L / 4, 0), (3 * L / 4, 0), -350)
    v.dim((3 * L / 4, 0), (L, 0), -350)
    v.text("TUMPUAN L/4", L / 8, 800, h=150)
    v.text("LAPANGAN", L / 2, 800, h=150)
    v.text("TUMPUAN L/4", 7 * L / 8, 800, h=150)
    view_title(s, 9800, 1900, "DETAIL MEMANJANG B1 (BENTANG 5800)", "1:50", w=8000)
    s.text("Sambungan lewatan 40d: atas di lapangan, bawah di tumpuan.", 18500, 4600, h=200,
           align=TA.MIDDLE_LEFT)
    s.text("Kait sengkang 135°, panjang 6d (min. 75 mm).", 18500, 4100, h=200, align=TA.MIDDLE_LEFT)
    s.text("Sengkang Ø10-150 sepanjang bentang (RAB); prinsip: S-505.", 18500, 3600, h=200, align=TA.MIDDLE_LEFT)
    view_title(s, 15000, 27900, "PENAMPANG KOLOM & BALOK", "1:10", w=8000)


def footing_slab_details(s: Sheet):
    k = 5
    # footplat plan
    v = View(s, 5500, 23000, k)                 # clear of the FP1 section (column + backfill hatch)
    v.rect(-550, -550, 550, 550, "V-HIDDEN")
    v.rect(-500, -500, 500, 500, "V-CUT")
    for i in range(7):
        t = -450 + i * 150
        v.line((t, -450), (t, 450), "S-REBAR")
        v.line((-450, t), (450, t), "S-REBAR")
    v.cut_rect(-175, -175, 175, 175, "AR-CONC")
    v.dim((-500, -500), (500, -500), -150)
    v.dim((500, -500), (500, 500), 150, vertical=True)
    v.text("DENAH FOOTPLAT FP1", 0, -900, h=260)
    v.text("D13-150 dua arah", 0, -1000, h=170)
    # footplat section
    v = View(s, 13000, 16500, k)
    gz = 0
    v.line((-1000, gz), (1000, gz), "V-GROUND")
    v.cut_rect(-550, M.LK_BOT, 550, M.FP_BOT, "AR-CONC")
    v.cut_rect(-500, M.FP_BOT, 500, M.FP_TOP, "AR-CONC")
    v.cut_rect(-175, M.FP_TOP, 175, 300, "AR-CONC")
    v.cut_rect(175, M.S1_BOT, 900, M.S1_TOP, "AR-CONC")
    v.cut_rect(-900, -50, -175, 0, "SOLID")
    for pts in ([(-1000, M.LK_BOT), (-550, M.LK_BOT), (-550, M.FP_BOT), (-500, M.FP_BOT), (-500, M.FP_TOP),
                 (-175, M.FP_TOP), (-175, -50), (-1000, -50)],
                [(1000, M.LK_BOT), (550, M.LK_BOT), (550, M.FP_BOT), (500, M.FP_BOT), (500, M.FP_TOP),
                 (175, M.FP_TOP), (175, M.S1_BOT), (1000, M.S1_BOT)]):
        v.hatch(pts, "EARTH", scale=18)                              # urugan kembali (backfill)
    v.line((-450, M.FP_BOT + 50), (450, M.FP_BOT + 50), "S-REBAR")
    for i in range(7):
        v.circle(-450 + i * 150, M.FP_BOT + 50 + 13, 6.5, "S-REBAR", fill=True)
    for x in (-130, 130):
        v.poly([(x, 300), (x, M.FP_BOT + 75), (x + (300 if x > 0 else -300), M.FP_BOT + 75)], "S-REBAR")
    for z in range(int(M.FP_TOP) + 100, 300, 150):
        v.line((-135, z), (135, z), "S-REBAR")
    v.dim((-500, M.FP_BOT), (500, M.FP_BOT), -200)
    v.dim((600, M.FP_BOT), (600, M.FP_TOP), 150, vertical=True)
    v.dim((600, M.FP_TOP), (600, 0), 150, vertical=True)
    v.level(-1000, 0, "±0.00", side=-1)
    v.level(-1000, M.FP_BOT, "-1.50", side=-1)
    v.label("Kolom K1 35x35, 12D13 stek ke footplat (kait 30 cm)", (0, -600), (1100, -300))
    v.label("Sloof S1 15x40", (500, -400), (1100, 100))
    v.label("Footplat t=20, D13-150 dua arah, selimut 50", (300, M.FP_BOT + 100), (1100, -1100))
    v.label("Lantai kerja 5 cm", (-300, M.LK_BOT + 25), (-1400, -1950))
    v.label("Urugan kembali dipadatkan (E.09)", (-700, -900), (-1100, -600))
    v.text("POTONGAN FOOTPLAT FP1", 0, -1850, h=260)
    # plat lantai section
    v = View(s, 15000, 3600, k)                 # keeps its viewport clear of the FP1 section title
    L = 2000
    v.cut_rect(-100, -450, 100, 0, "AR-CONC")
    v.cut_rect(L - 75, -250, L + 75, 0, "AR-CONC")
    v.cut_rect(-100, -120, L + 75, 0, "AR-CONC")
    v.rect(-100, 0, L + 75, 50, "V-SEEN")
    v.line((-60, -95), (L + 40, -95), "S-REBAR")
    v.line((-60, -25), (L + 40, -25), "S-REBAR")
    for x in range(0, L, 250):
        v.circle(x + 125, -95 + 10, 5, "S-REBAR", fill=True)
        v.circle(x + 125, -25 - 9, 4, "S-REBAR", fill=True)
    v.dim((-100, -450), (L + 75, -450), -150)
    v.dim((L + 75, -120), (L + 75, 0), 150, vertical=True)
    v.label("Plat t=12 cm, D10-250 bawah dua arah", (1000, -95), (1300, -650))
    v.label("Atas Ø8-250 tumpuan, Lx/4 (E.20, S-505)", (1500, -25), (2350, 200))
    v.label("Keramik 60x60 + spesi (finishing +4.20)", (600, 50), (2350, 500))
    v.label("Balok B1 20x45", (0, -300), (-60, -700))
    v.label("Anak balok B2 15x25", (L, -200), (L - 100, -800))
    s.text("POTONGAN PLAT LANTAI (tipikal) - 1:20", 9000, 2000, h=260)
    # kolom praktis - dinding (denah)
    v = View(s, 26000, 21500, k)
    v.cut_rect(-900, -75, -75, 75, "ANSI37")
    v.cut_rect(75, -75, 900, 75, "ANSI37")
    v.cut_rect(-75, -75, 75, 75, "AR-CONC")
    for x, y in ((-38, -38), (38, -38), (-38, 38), (38, 38)):
        v.circle(x, y, 5, "S-REBAR", fill=True)
    for z in (-300, 300):
        v.line((-75, z / 6), (-75 - 400, z / 6), "S-REBAR")
        v.line((75, z / 6), (75 + 400, z / 6), "S-REBAR")
    v.text("DETAIL KP - DINDING HEBEL (denah)", 0, -400, h=220)
    v.text("Angkur Ø10 L=40 cm tiap 2 lapis (A-503) - ASUMSI", 0, -470, h=170)
    v.text("Hebel 10 cm + plester/aci 2x25 mm", 0, -530, h=170)
    s.text("CATATAN STRUKTUR", 21000, 26300, h=240, align=TA.MIDDLE_LEFT)
    for i, t in enumerate([f"Beton: K300 (fc' 25 MPa); kolom praktis K250", f"Besi: {M.SPEC['besi']}", f"Selimut: {M.SPEC['selimut']}",
                           "Bekisting dibongkar setelah beton cukup umur;", "obat beton percepatan (E.26) sesuai pabrik.",
                           "Galian 1.5 m, uji/cek daya dukung tanah", "sebelum pengecoran footplat (ASUMSI)."]):
        s.text(t, 21000, 25800 - i * 420, h=165, align=TA.MIDDLE_LEFT)
