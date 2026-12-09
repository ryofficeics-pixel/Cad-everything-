"""Building model of Gudang 2 PKS (Add 1): one source of geometry for every view.

Frame = owner's plan frame: x = South -> North, y = East -> West, z = up. (0,0) = grid 1/D.
Geometry from owner DWG (23-11-2026); sizes/specs from RAB Q-STK-020X26 rev 8 (item E.xx);
levels as agreed in chat (FFL parkir Lt1 = ±0.00 in ALL views, user 2026-12-09; jalan eksisting = -4.82). Values marked ASUMSI are proposals awaiting confirmation.
All units mm.
"""
from __future__ import annotations

import math

# ------------------------------------------------------------------ grid
GX = [0, 5800, 11500, 17200]            # as 1..4 (S -> N)
GY = [0, 5000, 10000, 15000]            # as D..A (E -> W)
GX_LAB = ["1", "2", "3", "4"]
GY_LAB = ["D", "C", "B", "A"]

# ------------------------------------------------------------------ levels (z)
LK_BOT = -1500          # dasar lantai kerja 5 cm (E.11); galian -1.50 (E.09)
FP_BOT = -1450          # dasar footplat 150x150x40 (E.13)
FP_TOP = -1050          # atas footplat = bawah kolom K1 (RAB: tinggi K1 5,90 m s/d top dak +4.85)
S1_TOP, S1_BOT = -200, -600     # sloof 15x40 (E.14); atas sloof = bawah lapis aspal+sirtu  ASUMSI
S2_TOP, S2_BOT = -200, -400     # sloof tarik 15x20 (E.15)   ASUMSI elevasi
L1 = 0                  # ±0.00 aspal parkir (E.62)
ROAD = -4820           # jalan aspal eksisting: 4,82 m di bawah ±0.00 (konfirmasi user 2026-12-07)
SLAB_T = 135            # dak t=13,5 cm (E.21, RAB rev 8)
SLAB_TOP = 4850         # top dak +4.85 (RAB rev 8, E.16)
SLAB_BOT = SLAB_TOP - SLAB_T
B1_BOT = SLAB_TOP - 500  # balok induk 25x50 (E.19), atas rata dak
B2_BOT = SLAB_TOP - 300  # balok anak 20x30 (E.20)
FFL2 = 4900             # lantai 2: top dak + keramik/spesi 5 cm   ASUMSI
SILL = FFL2 + 800       # ambang bawah jendela 800 dari lantai (user 2026-12-09): atas jendela 800+1500 = 2300 = atas pintu
WIN_H = 1500            # jendela 60x150 (E.30)
DOOR_H = 2300           # tinggi pintu (konfirmasi owner)
PLAFON = FFL2 + 3000    # plafon akustik FFL+3.00 semua ruang (E.37, rev 8)
PLAFON_R = PLAFON
RING_BOT = FFL2 + 3200  # ring balok: sisi bawah FFL+3.20 (konfirmasi user)
RING_TOP = RING_BOT + 200   # ring balok 15x20 (E.25)   ASUMSI tinggi 20

# ------------------------------------------------------------------ roof (owner roof plan + E.34/E.35)
RIDGE_X = 10000
SLOPE_S, SLOPE_N = 15.0, 20.0     # derajat
OVH = 600                          # overstek S, N, W
CHORD = 200                        # CNP200
HEEL_S = RING_TOP + CHORD / math.cos(math.radians(SLOPE_S))   # top of rafter above S wall (x=0)
TS, TN = math.tan(math.radians(SLOPE_S)), math.tan(math.radians(SLOPE_N))
RIDGE_TOP = HEEL_S + RIDGE_X * TS
ROOFING = 50                       # uPVC 2 layer + gording seat (tampilan)
ROOF_X0, ROOF_X1 = GX[0] - OVH, GX[-1] + OVH
ROOF_Y_W = GY[-1] + OVH            # 15600
ROOF_Y_E_SOUTH = -4000             # bagian Selatan menutup annex
ROOF_Y_E_NORTH = 0


def roof_top(x: float) -> float:
    """Top of rafter (kuda-kuda top chord) at plan x."""
    return HEEL_S + x * TS if x <= RIDGE_X else RIDGE_TOP - (x - RIDGE_X) * TN


def rafter_bot(x: float) -> float:
    cs = math.cos(math.radians(SLOPE_S if x <= RIDGE_X else SLOPE_N))
    return roof_top(x) - CHORD / cs


EAVE = roof_top(ROOF_X0)           # ≈ +8.25 both sides
# ------------------------------------------------------------------ columns
K1 = (350, 350)          # kolom Lt1 (E.15)
K2 = (150, 200)          # kolom Lt2 (E.22) keliling saja (DWG owner)
KP = (150, 150)          # kolom praktis (E.23) / kolom beton 15x15 (DWG owner)
K1_AT = [(x, y) for x in GX for y in GY]
K2_AT = [(x, y) for x in GX for y in GY if x in (GX[0], GX[-1]) or y in (GY[0], GY[-1])]
KP_ANNEX = [(125, -2771), (4625, -2771), (5925, -2771), (7325, -3771), (7325, -2769),
            (7325, 229), (10125, -3771), (10125, 229)]

# ------------------------------------------------------------------ walls Lt2 (owner DWG, outer/inner faces)
WALL_S = (50, 200)        # x range, hall + Ruang 1, y -2846..15304
WALL_N = (17250, 17400)   # y 0..15000
WALL_W = (15154, 15304)   # x 0..17400
WALL_E = (154, 304)       # x 10200..17200 (hall), 6050..7250 (shaft)
R1 = dict(x=(50, 4675), y=(-2846, 0))
SHAFT = dict(x=(5850, 7400), y=(-2846, 0))
R2 = dict(x=(7250, 10200), y=(-3846, 229))
NOTCH = (4675, 5850)      # bukaan 1300 sisi Timur (fungsi TBD)

# openings: (wall, start, end, kind)  W01 jendela 60x150 x 9 (RAB E.30), D01 pintu darurat,
# D02 / D03 pintu ruang 1 / ruang 2; tinggi pintu 2300. Usulan tambahan (tidak ada di DWG owner):
NEW_OPENINGS = []                 # rev 8: jendela digambar dari OPENINGS (symbol jendela DWG owner dibuang)
# 9 W01 (E.30): 5 Utara, 2 Selatan, 2 Barat (user 2026-12-08; RAB E.30 menyebut "9 di sisi utara": user menang)
# posisi = ASUMSI, di tengah bentang antar kolom
N_WIN_C = [1700, 3300, 6250, 8750, 12500]
S_WIN_C = [2500, 7500]
W_WIN_C = [2900, 8650]
OPENINGS = ([("S", 10450, 11470, "D01")] +
            [("N", c - 300, c + 300, "W01") for c in N_WIN_C] +
            [("S", c - 300, c + 300, "W01") for c in S_WIN_C] +
            [("W", c - 300, c + 300, "W01") for c in W_WIN_C] +
            [("R1", 1493, 2700, "D02"), ("R2", 8643, 9543, "D03")])

# ------------------------------------------------------------------ stairs (owner DWG): x range, flights along y
# rev 8: satu tangga darurat baja, sisi Selatan, tanpa selasar tambahan. Geometri ASUMSI (DWG owner diganti):
# 2 flight x 14 tanjakan 175 (naik FFL2 4900 = bordes +2.45 di tengah), antrede 270, bordes tengah 1000.
RISER, TREAD, N_RISER = 175, 270, 14
LANDING_Z = N_RISER * RISER           # 2450
_F1 = 2350
_F1E = _F1 + (N_RISER - 1) * TREAD    # 5860
STAIRS = {
    "S": dict(x=(-950, 50), rail_x=-1000, f1=(_F1, _F1E), land=(_F1E, _F1E + 1000),
              f2=(_F1E + 1000, _F1E + 1000 + (N_RISER - 1) * TREAD),
              bordes=(_F1E + 1000 + (N_RISER - 1) * TREAD, 11970)),
}
RAIL_H = 1000

# ------------------------------------------------------------------ Lt1
ANNEX_L1 = [(0, 0), (0, -5000), (5800, -5000), (5800, -2000), (8925, -2000), (8925, 0)]
ROOF_SKYLIGHT = dict(x=(5975, 7225), y=(-2846, 0))

# ------------------------------------------------------------------ trusses (kuda-kuda) ASUMSI tata letak
KK1_Y = list(GY)                          # rangka utama di setiap as D..A
KK2_Y = [-1923, -3846]                    # rangka miring (lean-to) annex, tumpuan dinding R2 Utara
PANELS_S, PANELS_N = 7, 5


def truss_nodes():
    """Bottom-chord panel points (x) for KK1."""
    xs = [GX[0] + i * (RIDGE_X - GX[0]) / PANELS_S for i in range(PANELS_S + 1)]
    xs += [RIDGE_X + i * (GX[-1] - RIDGE_X) / PANELS_N for i in range(1, PANELS_N + 1)]
    return xs


def opening_z(kind: str) -> tuple[float, float]:
    if kind.startswith("W"):
        return SILL, SILL + WIN_H
    return FFL2, FFL2 + DOOR_H


SPEC = {
    "beton": "K300 (fc' ≈ 25 MPa) - kolom, balok, plat, sloof, footplat; kolom praktis K250",
    "besi": "D = ulir BJTS 420, Ø = polos BJTP 280 (ASUMSI)",
    "selimut": "footplat 50, sloof 40, kolom/balok 30, plat 20 (ASUMSI)",
}
