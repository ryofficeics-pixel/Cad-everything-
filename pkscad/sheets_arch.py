"""Architectural sheets: tampak (4), potongan A-A / B-B, denah rencana atap."""
from __future__ import annotations

from ezdxf.enums import TextEntityAlignment as TA

from pkscad import model as M
from pkscad.paper import Sheet
from pkscad.people import place_person
from pkscad.views import View, view_title

CX = 14500          # horizontal centre of the drawing area on a sheet (local units)
TITLE_X = 29300


def place(s: Sheet, umin, umax, gy, mx=1, k=1.0, cx=CX) -> View:
    return View(s, cx - k * mx * (umin + umax) / 2, gy, k, mx)


def fmt_lv(z):
    """Level label in sections / tampak: jalan aspal eksisting = ±0.00 (user 2026-12-07), Lt1 = +4.82."""
    d = z - M.ROAD
    return "±0.00" if abs(d) < 1 else f"{d / 1000:+.2f}"


# ===================================================================== shared pieces
def ground(v: View, u0, u1):
    v.line((u0, 0), (u1, 0), "V-GROUND")
    for i in range(int((u1 - u0) // 400)):
        u = u0 + i * 400
        v.line((u, 0), (u + 200, -200), "V-THIN")


def road_datum(v: View, u0, u1, far_u, level_col=None, side=1):
    """Existing asphalt road datum (M.ROAD = -4.82 m below ±0.00, user 2026-12-07): dashed reference line over the
    view width, a 4820 dimension at `far_u` (the end opposite the level column), a level mark in `level_col`.
    Datum only: no slope / retaining wall / access is drawn because no data exists for them."""
    v.line((u0, M.ROAD), (u1, M.ROAD), "V-HIDDEN")
    out = 500 if far_u >= (u0 + u1) / 2 else -500
    v.dim((far_u, 0), (far_u, M.ROAD), out, vertical=True)
    if level_col is not None:
        v.level(level_col, M.ROAD, f"{fmt_lv(M.ROAD)}  JALAN ASPAL EKSISTING", side=side)


def lt1_frame(v: View, posts, span, cantilever=None):
    for p in posts:
        v.rect(p - M.K1[0] / 2, 0, p + M.K1[0] / 2, M.B1_BOT)
    v.rect(span[0], M.B1_BOT, span[1], M.SLAB_TOP)
    if cantilever:
        v.rect(cantilever[0], M.B1_BOT, cantilever[1], M.SLAB_TOP)


def opening(v: View, a, b, kind, tag=True):
    z0, z1 = M.opening_z(kind)
    v.rect(a, z0, b, z1, "V-SEEN")
    v.rect(a + 50, z0 + 50, b - 50, z1 - 50, "V-THIN")
    if kind.startswith("W"):
        v.line((a + 50, z0 + 50), ((a + b) / 2, z1 - 50), "V-GLASS")
        v.line((b - 50, z0 + 50), ((a + b) / 2, z1 - 50), "V-GLASS")
        v.line((a - 60, z0), (b + 60, z0), "V-SEEN")           # ambang
    else:
        v.rect(a + 150, z0 + 150, b - 150, z1 - 600, "V-THIN")
        v.line((b - 170, z0 + 1000), (b - 170, z0 + 1150), "V-SEEN")
    if tag:
        v.text(kind, (a + b) / 2, z0 - 260 if kind.startswith("W") else z1 + 230, h=150)


def wall_face(v: View, a, b, openings=(), z0=M.SLAB_TOP, z1=M.RING_TOP):
    v.rect(a, z0, b, z1)
    v.line((a, M.RING_BOT), (b, M.RING_BOT), "V-THIN")
    v.line((a, M.FFL2), (b, M.FFL2), "V-THIN")
    for s, e, kind in openings:
        opening(v, s, e, kind)


def ops(wall):
    return [(s, e, k) for w, s, e, k in M.OPENINGS if w == wall]


def gable_profile(v: View, a, b, layer="V-SEEN"):
    xs = sorted({a, b} | ({M.RIDGE_X} if a < M.RIDGE_X < b else set()))
    top = [(x, M.rafter_bot(x)) for x in xs]
    v.poly([(a, M.RING_TOP)] + top + [(b, M.RING_TOP)], layer)
    v.poly([(x, z - 150) for x, z in top], "V-THIN")          # ring balok sopi-sopi


def roof_edge_profile(v: View, x0=M.ROOF_X0, x1=M.ROOF_X1):
    xs = [x0] + ([M.RIDGE_X] if x0 < M.RIDGE_X < x1 else []) + [x1]
    top = [(x, M.roof_top(x) + M.ROOFING) for x in xs]
    bot = [(x, z - 250) for x, z in top]
    v.poly(top + bot[::-1], "V-ROOF", closed=True)
    v.rect(M.RIDGE_X - 150, M.RIDGE_TOP + M.ROOFING, M.RIDGE_X + 150, M.RIDGE_TOP + M.ROOFING + 120,
           "V-ROOF") if x0 < M.RIDGE_X < x1 else None


def roof_face(v: View, u0, u1, eave=M.EAVE, ridge=M.RIDGE_TOP, step=1000):
    top = ridge + M.ROOFING
    v.rect(u0, eave + M.ROOFING - 250, u1, eave + M.ROOFING, "V-ROOF")    # lisplang + talang
    v.line((u0, top), (u1, top), "V-ROOF")
    v.line((u0, eave + M.ROOFING), (u0, top), "V-ROOF")
    v.line((u1, eave + M.ROOFING), (u1, top), "V-ROOF")
    u = u0 + step
    while u < u1:
        v.line((u, eave + M.ROOFING), (u, top), "V-THIN")
        u += step
    v.rect(u0, top, u1, top + 120, "V-ROOF")                               # nok/ridge cap


def stair_profile(st, flight, z0):
    y0, y1 = flight
    pts = []
    for i in range(M.N_RISER):
        y = y0 + i * M.TREAD
        pts += [(y, z0 + i * M.RISER), (y, z0 + (i + 1) * M.RISER)]
    pts.append((y1, z0 + M.N_RISER * M.RISER))
    return pts


def stair_side(v: View, key):
    st = M.STAIRS[key]
    for flight, z0 in ((st["f1"], 0), (st["f2"], M.LANDING_Z)):
        prof = stair_profile(st, flight, z0)
        v.poly(prof, "V-SEEN")
        y0, y1 = flight
        z1 = z0 + M.N_RISER * M.RISER
        v.poly([(y0, z0), (y1, z1), (y1, z1 - 250), (y0 + 300, z0 - 75 if z0 else 0)], "V-SEEN")  # stringer
        v.line((y0, z0 + M.RAIL_H), (y1, z1 + M.RAIL_H), "V-SEEN")                                # handrail
        n = int((y1 - y0) // 1100) + 1
        for i in range(n + 1):
            y = y0 + i * (y1 - y0) / n
            z = z0 + (y - y0) / (y1 - y0) * (z1 - z0)
            v.line((y, z), (y, z + M.RAIL_H), "V-THIN")
    for (ya, yb), z in ((st["land"], M.LANDING_Z), (st["bordes"], M.FFL2)):
        v.rect(ya, z - 150, yb, z)
        v.line((ya, z + M.RAIL_H), (yb, z + M.RAIL_H), "V-SEEN")
        n = max(1, int((yb - ya) // 1100))
        for i in range(n + 1):
            y = ya + i * (yb - ya) / n
            v.line((y, z), (y, z + M.RAIL_H), "V-THIN")
    # no posts: base plate on Lt1 floor, bordes +2.10 on bracket to K1, top on Lt2 edge beam
    y0 = st["f1"][0]
    v.rect(y0 - 100, 0, y0 + 250, 12, "V-CUT")                         # base plate


def stair_end(v: View, key):
    st = M.STAIRS[key]
    x0, x1 = st["x"]
    for i in range(1, 2 * M.N_RISER):
        v.line((x0, i * M.RISER), (x1, i * M.RISER), "V-THIN")
    v.rect(x0, M.FFL2 - 150, x1, M.FFL2)
    v.rect(x0, M.LANDING_Z - 150, x1, M.LANDING_Z, "V-THIN")
    for x in (x0, x1):
        v.rect(x - 50 if x == x0 else x - 100, 0, x + 50 if x == x0 else x, M.FFL2 - 150)
    rx = st["rail_x"]
    v.line((rx, M.FFL2), (rx, M.FFL2 + M.RAIL_H), "V-SEEN")
    v.line((min(rx, x0), M.FFL2 + M.RAIL_H), (max(rx, x1), M.FFL2 + M.RAIL_H), "V-SEEN")


def levels(v: View, u, items, side=1):
    for z, lab in items:
        v.level(u, z, f"{fmt_lv(z)}  {lab}".strip(), side=side)


LV_ELEV = [(0, "LT.1 (FFL parkir)"), (M.FFL2, "LT.2"), (M.RING_TOP, "RING BALOK"), (M.RIDGE_TOP + M.ROOFING, "NOK")]


def grid_x(v: View, z_dim=-900):
    v.dim_chain([(x, 0) for x in M.GX], z_dim)
    for x, lab in zip(M.GX, M.GX_LAB):
        v.line((x, -300), (x, z_dim - 900), "A-GRID")
        v.bubble(lab, x, z_dim - 1300)


def grid_y(v: View, z_dim=-900):
    v.dim_chain([(y, 0) for y in M.GY], z_dim)
    for y, lab in zip(M.GY, M.GY_LAB):
        v.line((y, -300), (y, z_dim - 900), "A-GRID")
        v.bubble(lab, y, z_dim - 1300)


# ===================================================================== tampak
def elev_west(s: Sheet, gy):
    v = place(s, -1100, 18500, gy, mx=-1)
    ground(v, -2600, 20000)
    lt1_frame(v, M.GX, (-175, 17375))
    stair_end(v, "S")
    wall_face(v, 50, 17400, ops("W"))
    gable_profile(v, 50, 17400)
    roof_edge_profile(v)
    levels(v, -2900, LV_ELEV)
    road_datum(v, -2600, 20000, 20000, -2900)
    grid_x(v)
    v.label("Atap uPVC 2 layer, rangka CNP200 (E.34/35)", (6000, M.roof_top(6000) + 60), (3000, 10800))
    v.label("Lisplang + talang galvalum (E.36)", (14000, M.roof_top(14000) - 100), (15700, 9600))
    v.label("Sopi-sopi hebel + kolom praktis/ring (E.26)", (12000, M.rafter_bot(12000) - 150), (13500, 10700))
    v.label("Dinding hebel 10, plester-aci, cat eks. Mowilex Weathercoat", (8000, 6500), (11500, 7300))
    v.label("Kolom K1 35x35 skimcoat + cat", (5800, 2000), (8500, 2600))
    v.label("Tangga darurat baja (E.61)", (-450, 3000), (-2000, 2600))
    v.text("PARKIR", 8650, 1600, h=260)
    view_title(s, CX, gy - 5900, "TAMPAK BARAT", "1 : 100", w=8000)


def elev_east(s: Sheet, gy):
    v = place(s, -1100, 18500, gy, mx=1)
    ground(v, -2600, 20000)
    lt1_frame(v, M.GX, (-175, 17375))
    for a, b in (M.R1["x"], M.SHAFT["x"], M.R2["x"]):
        v.rect(a, M.B1_BOT, b, M.SLAB_TOP)                      # tepi plat annex
        wall_face(v, a, b)
    wall_face(v, 10200, 17400)
    v.rect(M.NOTCH[0], M.SLAB_TOP, M.NOTCH[1], M.RING_TOP, "V-HIDDEN")
    v.text("BUKAAN 1300", sum(M.NOTCH) / 2, 6200, h=150, rot=90)
    gable_profile(v, 50, 17400)
    roof_edge_profile(v, M.ROOF_X0, M.ROOF_X1)
    v.line((M.RIDGE_X, M.RING_TOP), (M.RIDGE_X, M.RIDGE_TOP), "V-SEEN")
    stair_end(v, "S")
    levels(v, 20000, LV_ELEV)
    road_datum(v, -2600, 20000, -2600, 20000)
    grid_x(v)
    v.label("Ruang 1", (2300, 6500), (1200, 9800))
    v.label("Shaft / skylight", (6600, 6500), (6000, 10600))
    v.label("Ruang 2 (annex)", (8700, 6000), (12500, 9800))
    v.label("Annex tumpu bangunan lama - S-102", (3000, 3900), (3500, 2400))
    v.text("PARKIR", 13000, 1600, h=260)
    view_title(s, CX, gy - 5900, "TAMPAK TIMUR", "1 : 100", w=8000)


def elev_north(s: Sheet, gy):
    v = place(s, -4200, 15700, gy, mx=1)
    ground(v, -5000, 17200)
    lt1_frame(v, M.GY, (-175, 15175))
    v.rect(-3846, M.SLAB_TOP, 229, M.RIDGE_TOP, "V-THIN")          # dinding Utara Ruang 2 (mundur)
    v.line((-4000, M.RIDGE_TOP + M.ROOFING), (0, M.RIDGE_TOP + M.ROOFING), "V-ROOF")
    wall_face(v, 154, 15304, ops("N"))
    roof_face(v, 0, M.ROOF_Y_W)
    levels(v, 16900, LV_ELEV)
    road_datum(v, -5000, 17200, -5000, 16900)
    grid_y(v)
    v.label("Jendela W01 x 5 sisi Utara (E.30)", (7800, M.SILL + 900), (9500, 7200))
    v.label("Atap uPVC 2 layer i=20°", (12000, 9500), (16400, 7000))
    v.label("Dinding Ruang 2", (-3000, 7000), (-4300, 6500))
    view_title(s, CX, gy - 5900, "TAMPAK UTARA", "1 : 100", w=8000)


def elev_south(s: Sheet, gy):
    v = place(s, -4200, 15700, gy, mx=-1)
    ground(v, -5000, 17200)
    lt1_frame(v, M.GY, (-175, 15175), cantilever=(-2846, 0))
    v.rect(-3846, M.SLAB_TOP, -2846, M.RING_TOP, "V-THIN")
    wall_face(v, -2846, 15304, ops("S"))
    roof_face(v, M.ROOF_Y_E_SOUTH, M.ROOF_Y_W)
    stair_side(v, "S")
    levels(v, -5300, LV_ELEV)
    road_datum(v, -5000, 17200, 17200, -5300)
    grid_y(v)
    v.label("Ruang 1 (annex)", (-1400, 6500), (-3000, 9800))
    v.label("Tangga darurat baja + bordes (E.61)", (7500, M.LANDING_Z + (7500 - M.STAIRS["S"]["f2"][0]) * M.N_RISER * M.RISER / (M.STAIRS["S"]["f2"][1] - M.STAIRS["S"]["f2"][0]) + M.RAIL_H), (11000, 2300))
    v.label("D01 pintu darurat", (10960, 5500), (13000, 6400))
    v.label("Atap uPVC 2 layer i=15°", (6000, 10000), (9000, 11800))
    view_title(s, CX, gy - 5900, "TAMPAK SELATAN", "1 : 100", w=8000)


# ===================================================================== potongan
def earth(v: View, u0, u1, holes):
    """Earth hatch between z=-1800 and -400 with foundation holes (list of polygons)."""
    v.hatch([(u0, -1800), (u1, -1800), (u1, -400), (u0, -400)], "EARTH", holes=holes)


def footing_T(c):
    a, b = M.K1[0] / 2, 850
    return [(c - b, M.LK_BOT), (c + b, M.LK_BOT), (c + b, M.FP_TOP), (c + a, M.FP_TOP), (c + a, -400),
            (c - a, -400), (c - a, M.FP_TOP), (c - b, M.FP_TOP)]


def footing_cut(v: View, c):
    v.cut_rect(c - 850, M.LK_BOT, c + 850, M.FP_BOT, "AR-CONC")
    v.cut_rect(c - 750, M.FP_BOT, c + 750, M.FP_TOP)
    v.cut_rect(c - M.K1[0] / 2, M.FP_TOP, c + M.K1[0] / 2, M.B1_BOT)


def footing_hidden(v: View, c):
    v.rect(c - 750, M.FP_BOT, c + 750, M.FP_TOP, "V-HIDDEN")
    v.rect(c - M.K1[0] / 2, M.FP_TOP, c + M.K1[0] / 2, -200, "V-HIDDEN")


def pavement(v: View, u0, u1):
    v.cut_rect(u0, -50, u1, 0, "SOLID", outline="V-SEEN")
    v.cut_rect(u0, -200, u1, -50, "GRAVEL", outline="V-THIN")


def truss_elev(v: View, x0=M.GX[0], x1=M.GX[-1]):
    xs = [M.ROOF_X0, M.RIDGE_X, M.ROOF_X1]
    v.poly([(x, M.roof_top(x)) for x in xs] + [(x, M.rafter_bot(x)) for x in xs[::-1]], "V-SEEN", closed=True)
    v.rect(x0, M.RING_TOP, x1, M.RING_TOP + M.CHORD)
    nodes = M.truss_nodes()
    for i, x in enumerate(nodes[1:-1], 1):
        v.line((x, M.RING_TOP + M.CHORD), (x, M.rafter_bot(x)), "V-SEEN")
    for a, b in zip(nodes, nodes[1:]):
        if b <= M.RIDGE_X:
            v.line((a, M.RING_TOP + M.CHORD), (b, M.rafter_bot(b)), "V-THIN")
        else:
            v.line((b, M.RING_TOP + M.CHORD), (a, M.rafter_bot(a)), "V-THIN")
    x = M.ROOF_X0 + 300
    while x < M.ROOF_X1 - 200:                                  # gording
        z = M.roof_top(x)
        v.rect(x - 40, z, x + 40, z + 120 if abs(x - M.RIDGE_X) > 200 else z + 60, "V-SEEN")
        x += 1000
    xs2 = [M.ROOF_X0, M.RIDGE_X, M.ROOF_X1]
    v.poly([(x, M.roof_top(x) + M.ROOFING) for x in xs2], "V-ROOF")


def sec_AA(s: Sheet):
    gy = 9300
    v = place(s, -1100, 18500, gy, mx=1)
    holes = [footing_T(c) for c in M.GX]
    earth(v, -2600, 20000, holes)
    v.line((-2600, 0), (20000, 0), "V-GROUND")
    pavement(v, -175, 17375)
    for c in M.GX:
        footing_cut(v, c)
    v.cut_rect(-75, M.S2_BOT, 17275, M.S2_TOP)                 # sloof tarik S2 pada as B (sebidang)
    for c in (M.GX[0], M.GX[-1]):
        v.cut_rect(c - 75, M.S1_BOT, c + 75, M.S1_TOP)
    v.cut_rect(-175, M.B1_BOT, 17375, M.SLAB_TOP)               # balok B1 as B sebidang + plat
    v.line((200, M.FFL2), (17250, M.FFL2), "V-SEEN")
    for a, b in (M.WALL_S, M.WALL_N):
        v.cut_rect(a, M.SLAB_TOP, b, M.RING_BOT)
        v.cut_rect(a, M.RING_BOT, b, M.RING_TOP)
    wall_face(v, 200, 17250, [(st, e, k) for st, e, k in ops("W")], z0=M.FFL2, z1=M.PLAFON)
    v.line((200, M.PLAFON), (17250, M.PLAFON), "V-SEEN")
    for x in range(1400, 17200, 1200):
        v.line((x, M.PLAFON), (x, M.RING_TOP), "V-THIN")
    truss_elev(v)
    # tangga S (satu-satunya): as B (y=9300) memotong flight 2; anak tangga terpotong, bordes Lt2 di belakang
    st = M.STAIRS["S"]
    zt = M.LANDING_Z + int((9300 - st["f2"][0]) // M.TREAD + 1) * M.RISER
    v.cut_rect(st["x"][0], zt - 50, st["x"][1], zt, "SOLID")
    v.cut_rect(st["x"][0] - 50, zt - 200, st["x"][0] + 25, zt, "STEEL")
    v.line((st["rail_x"], zt), (st["rail_x"], zt + M.RAIL_H), "V-SEEN")
    v.rect(st["x"][0], M.FFL2 - 150, st["x"][1], M.FFL2, "V-THIN")
    v.rect(st["x"][0], 0, st["x"][0] + 100, M.LANDING_Z - 150)
    # anotasi
    lv = [(M.FP_BOT, "DASAR PONDASI"), (0, "LT.1"), (M.B1_BOT, "BAWAH BALOK"), (M.FFL2, "LT.2"),
          (M.RING_TOP, "RING BALOK"), (M.RIDGE_TOP + M.ROOFING, "NOK")]
    levels(v, 20300, lv + [(M.ROAD, "JALAN ASPAL EKSISTING")])
    road_datum(v, -2600, 20000, -2600)
    v.dim_chain([(19700, z) for z in (M.FP_TOP, 0, M.B1_BOT, M.SLAB_TOP, M.PLAFON, M.RING_TOP,
                                       M.RIDGE_TOP + M.ROOFING)], 0, vertical=True, total=False)
    v.dim_chain([(x, M.LK_BOT) for x in M.GX], -900, total=False)
    for x, lab in zip(M.GX, M.GX_LAB):
        v.line((x, M.LK_BOT - 300), (x, M.LK_BOT - 2100), "A-GRID")
        v.bubble(lab, x, M.LK_BOT - 2500)
    v.text(f"PARKIR  {fmt_lv(0)}", 8650, 1700, h=260)
    v.text(f"HALL  {fmt_lv(M.FFL2)}", 8650, M.FFL2 + 150, h=300)      # above W01 heads
    lt1 = [(a + 500, b - 500) for a, b in zip(M.GX, M.GX[1:])]          # clear of columns K1
    place_person(v, s.no, {0: lt1, M.FFL2: [(M.WALL_S[1] + 300, M.WALL_N[0] - 300)]},
                 avoid=[(7000, 1300, 10300, 2100)])                     # "PARKIR" label
    L = v.label
    L("Atap uPVC 2 layer (E.35)", (3000, M.roof_top(3000) + 60), (1500, 11600))
    L("Gording CNP @±1000", (4300, M.roof_top(4300) + 100), (5000, 11900))
    L("Kuda-kuda rangka CNP200 (E.34)  ASUMSI profil", (M.truss_nodes()[3], M.RING_TOP + M.CHORD + 400),
      (11500, 11800))
    L("Ring balok 15x20, 4D10 Ø8-200 (E.25)", (17325, M.RING_BOT + 100), (13500, M.RING_BOT - 450))
    L("Plafon akustik 60x120 FFL+3.00 (E.37)", (12000, M.PLAFON), (13000, M.PLAFON - 650))
    L("Dinding hebel 10 + plester-aci (E.28/29)", (125, 6500), (2500, 7000))
    L("Keramik 60x60 (E.38)", (3000, M.FFL2), (3500, 5200))
    L("Dak t=13,5 cm D10-200 2 lapis (E.21)", (6500, M.SLAB_BOT + 60), (4500, 3300))
    L("Balok induk 25x50 (E.19)", (10500, M.B1_BOT + 100), (12500, 3200))
    L("Kolom K1 35x35, 12D13 (E.16)", (11500, 2200), (13800, 1900))
    L("Aspal (E.62) + sirtu 15 cm", (16000, -30), (16700, 900))
    L("Sloof tarik S2 15x20 (E.15)", (2900, -300), (3600, -950))     # stays above the dimension line
    L("Sloof S1 15x40 (E.14)", (17200, -450), (18200, -3050))
    L("Footplat 150x150x40 D16-150 (E.13)", (5800, -1300), (7000, -3050))
    L("Lantai kerja 5 cm (E.11)", (11000, -1525), (12400, -3050))
    L("Tangga darurat baja (E.61)", (-450, zt - 100), (1500, zt - 500))
    view_title(s, TITLE_X, 25000, "POTONGAN A-A", "1 : 100", w=5800)
    s.text("(memotong as B, arah pandang ke Barat)", TITLE_X, 23900, h=170)


def sec_BB(s: Sheet):
    gy = 9300
    v = place(s, -4300, 15700, gy, mx=-1)
    holes = [[(c - 75, M.S1_BOT), (c + 75, M.S1_BOT), (c + 75, -400), (c - 75, -400)] for c in (0, 15000)]
    earth(v, -5000, 17200, holes)
    v.line((-5000, 0), (17200, 0), "V-GROUND")
    pavement(v, -175, 15175)
    for c in M.GY:
        footing_hidden(v, c)
        v.rect(c - 175, 0, c + 175, M.B1_BOT)                 # kolom K1 as 3 (di belakang)
    for c in (0, 15000):
        v.cut_rect(c - 75, M.S1_BOT, c + 75, M.S1_TOP)
    for c in (5000, 10000):
        v.cut_rect(c - 75, M.S2_BOT, c + 75, M.S2_TOP)
    v.cut_rect(-3846, M.SLAB_BOT, 15175, M.SLAB_TOP)              # plat (hall + Ruang 2 annex)
    v.cut_rect(0, M.B2_BOT, 15000, M.SLAB_BOT)                    # anak balok B2 sebidang
    for c in M.GY:
        v.cut_rect(c - 100, M.B1_BOT, c + 100, M.SLAB_BOT)
    v.cut_rect(-3846, M.SLAB_TOP - 300, -3696, M.SLAB_BOT)                    # balok tepi B4
    v.line((-3846, M.B1_BOT), (0, M.B1_BOT), "V-SEEN")           # balok annex B3 di belakang
    v.line((-3846, M.FFL2), (15154, M.FFL2), "V-SEEN")
    hb = M.rafter_bot(8650)
    for a, b in (M.WALL_W, (-3846, -3696)):
        v.cut_rect(a, M.SLAB_TOP, b, M.RING_BOT)
        v.cut_rect(a, M.RING_BOT, b, M.RING_TOP)
        v.cut_rect(a, M.RING_TOP, b, hb - 150)                    # sopi-sopi
        v.cut_rect(a, hb - 150, b, hb)
    v.cut_rect(228, M.FFL2 + M.DOOR_H, 278, M.PLAFON, "NET")       # partisi Ruang 2 di atas P3
    wall_face(v, 304, 15154, ops("N"), z0=M.FFL2, z1=M.PLAFON)
    v.rect(-3771, M.SLAB_TOP, 229, M.RIDGE_TOP, "V-THIN")
    v.line((304, M.PLAFON), (15154, M.PLAFON), "V-SEEN")
    v.line((-3696, M.PLAFON_R), (228, M.PLAFON_R), "V-SEEN")
    v.rect(-6000, 0, -3846, M.RING_TOP, "V-HIDDEN")               # bangunan lama (eksisting)
    v.text("BANGUNAN", -4900, 2600, h=180)
    v.text("EKSISTING", -4900, 2250, h=180)
    rt = M.roof_top(8650)
    v.poly([(-4000, rt + M.ROOFING), (M.ROOF_Y_W, rt + M.ROOFING)], "V-CUT")
    v.line((-4000, hb), (M.ROOF_Y_W, hb), "V-THIN")
    v.line((-4000, M.RIDGE_TOP + M.ROOFING), (M.ROOF_Y_W, M.RIDGE_TOP + M.ROOFING), "V-ROOF")
    for y in M.KK1_Y + M.KK2_Y:
        v.cut_rect(y - 40, hb, y + 40, rt, "SOLID")
        if y >= 0:
            v.cut_rect(y - 40, M.RING_TOP, y + 40, M.RING_TOP + M.CHORD, "SOLID")
            v.line((y, M.RING_TOP + M.CHORD), (y, hb), "V-THIN")
    levels(v, -5400, [(0, "LT.1"), (M.FFL2, "LT.2"), (M.RING_TOP, "RING BALOK"),
                      (M.RIDGE_TOP + M.ROOFING, "NOK")], side=1)
    road_datum(v, -5000, 17200, 17200, -5400)
    v.dim_chain([(16600, z) for z in (M.S1_BOT, 0, M.B1_BOT, M.SLAB_TOP, M.PLAFON, M.RING_TOP, rt + M.ROOFING)],
                0, vertical=True, total=False)
    v.dim_chain([(y, M.LK_BOT) for y in M.GY], -900)
    v.dim_chain([(-3846, M.LK_BOT + 2200), (0, M.LK_BOT + 2200)], 0, total=False)
    for y, lab in zip(M.GY, M.GY_LAB):
        v.line((y, M.LK_BOT - 300), (y, M.LK_BOT - 2100), "A-GRID")
        v.bubble(lab, y, M.LK_BOT - 2500)
    v.text(f"PARKIR  {fmt_lv(0)}", 7500, 1700, h=260)
    v.text(f"HALL  {fmt_lv(M.FFL2)}", 11000, M.FFL2 + 150, h=300)
    v.text("RUANG 2", -1800, 6000, h=220)
    v.text("plafon FFL+3.00", 7500, M.PLAFON - 300, h=180)
    v.text("plafon FFL+3.00", -1800, M.PLAFON_R - 300, h=180)
    lt1 = [(a + 500, b - 500) for a, b in zip(M.GY, M.GY[1:])]
    place_person(v, s.no, {0: lt1, M.FFL2: [(600, M.GY[-1] - 300), (-3700, -300)]},
                 avoid=[(5900, 1300, 9100, 2100), (-2700, 5800, -900, 6200), (-200, 4200, 700, 8000)])
    L = v.label
    L("Ruang 2 annex: balok tumpu bangunan lama (angkur kimia)", (-2000, M.SLAB_BOT + 60), (-3000, 1300))
    L("Balok tepi B4 15x30  ASUMSI", (-3770, M.SLAB_TOP - 250), (-4600, 3900))
    L("Partisi semi permanen (E.31)", (253, 7200), (2500, 6900))
    L("Sopi-sopi + ring miring", (15229, 9500), (12500, 10200))
    L("Batang kuda-kuda terpotong", (5000, 10300), (6500, 11800))
    L("Dinding R2 s/d nok", (-1500, 9500), (-2500, 7300))
    L("Kolom K1 as 3 (di belakang)", (10000, 2400), (12000, 2000))
    L("Anak balok B2 20x30 (E.20)", (12000, M.B2_BOT + 80), (13500, 3900))
    view_title(s, TITLE_X, 25000, "POTONGAN B-B", "1 : 100", w=5800)
    s.text("(memotong x=8.65 m, arah pandang ke Utara)", TITLE_X, 23900, h=170)


# ===================================================================== denah atap (frame denah)
def roof_plan(s: Sheet):
    v = View(s, 0, 0)
    v.rect(M.ROOF_X0, M.ROOF_Y_E_SOUTH, M.RIDGE_X, M.ROOF_Y_W, "V-ROOF")
    v.rect(M.RIDGE_X, M.ROOF_Y_E_NORTH, M.ROOF_X1, M.ROOF_Y_W, "V-ROOF")
    v.line((M.RIDGE_X, M.ROOF_Y_E_SOUTH), (M.RIDGE_X, M.ROOF_Y_W), "V-CUT")
    y = M.ROOF_Y_E_SOUTH + 500
    while y < M.ROOF_Y_W:
        v.line((M.ROOF_X0 + 200, y), (M.RIDGE_X - 100, y), "V-THIN")
        if y > 0:
            v.line((M.RIDGE_X + 100, y), (M.ROOF_X1 - 200, y), "V-THIN")
        y += 500
    for x in (M.ROOF_X0 + 200, M.ROOF_X1 - 200):
        v.line((x, M.ROOF_Y_E_SOUTH if x < 0 else 0), (x, M.ROOF_Y_W), "V-SEEN")      # talang
    sk = M.ROOF_SKYLIGHT
    v.cut_rect(sk["x"][0], sk["y"][0], sk["x"][1], sk["y"][1], "NET", outline="V-SEEN")
    for yy in (-3250, 3750, 10750):                 # gording lines every 500: arrow and text in the gaps
        v.s.arrow(v.P(6500, yy), v.P(2500, yy), "V-SYMB", size=350)
        v.text("i = 15°", 4500, yy + 500, h=220)
    for yy in (3750, 10750):
        v.s.arrow(v.P(12500, yy), v.P(16000, yy), "V-SYMB", size=350)
        v.text("i = 20°", 14200, yy + 500, h=220)
    for p in [(-450, -3800), (-450, 5800), (-450, 15400), (17650, 200), (17650, 15400)]:
        v.circle(*p, 120, "V-SEEN")
    v.text("RWP Ø3\" (5 titik) ASUMSI", -1500, -4600, h=170, align=TA.MIDDLE_LEFT)
    for p in [(M.RIDGE_X, -3700), (M.RIDGE_X, 5800), (M.RIDGE_X, 15300)]:
        v.circle(*p, 150, "M-ELEC", fill=True)
    v.poly([(M.RIDGE_X, 15300), (M.RIDGE_X, 15600), (17800, 15600)], "M-TRAY")
    v.text("Penangkal petir (E.59): splitzen di nok, kabel turun ke grounding sisi Utara-Barat",
           -1500, -5300, h=170, align=TA.MIDDLE_LEFT)
    for y in M.KK1_Y:
        v.line((0, y), (17200, y), "S-BEAM")
        v.text("KK1", 1500, y + 250, h=170)
    for y in M.KK2_Y:
        v.line((0, y), (M.RIDGE_X, y), "S-BEAM")
        v.text("KK2", 1500, min(k * 500 + 250 for k in range(-10, 40) if k * 500 + 250 - y >= 200), h=170)
    v.rect(50, -2846, 17400, 15304, "V-HIDDEN")
    L = v.label
    L("Atap uPVC 2 layer (E.35)", (15000, 13000), (20400, 14000))
    L("uPVC translucent (skylight shaft)", (6600, -1400), (9500, -5200))
    L("Talang galvalum (E.36)", (M.ROOF_X0 + 200, -3500), (-1800, -5900))
    L("Talang galvalum", (M.ROOF_X1 - 200, 9000), (20400, 10000))
    L("Nok / bubungan", (M.RIDGE_X, 9500), (12500, 9000))
    v.dim_chain([(M.ROOF_X0, M.ROOF_Y_W), (M.RIDGE_X, M.ROOF_Y_W), (M.ROOF_X1, M.ROOF_Y_W)], 1500)
    v.dim_chain([(M.ROOF_X1, 0), (M.ROOF_X1, M.ROOF_Y_W)], 1800, vertical=True, total=False)
    v.dim_chain([(M.ROOF_X0, M.ROOF_Y_E_SOUTH), (M.ROOF_X0, M.ROOF_Y_W)], -2600, vertical=True, total=False)
    for a, b, dx in (((M.ROOF_X0, 15600), (0, 15600), -1), ((17200, 15600), (M.ROOF_X1, 15600), 1)):
        d = v.dim(a, b, 700)                        # 600 overhang: text outboard, clear of the extension lines
        xs = (d.dxf.defpoint2.x, d.dxf.defpoint3.x)
        ov = d.override()
        ov.set_location(((min(xs) - 450) if dx < 0 else (max(xs) + 450), d.dxf.text_midpoint.y), leader=False)
        ov.render()
