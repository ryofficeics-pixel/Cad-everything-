"""Building model of Gudang 2 PKS (Add 1): one source of geometry for every view.

Frame = owner's plan frame: x = South -> North, y = East -> West, z = up. (0,0) = grid 1/D.
Geometry from owner DWG (23-11-2026); sizes/specs from RAB Q-STK-020X26 rev 6 (item E.xx);
levels as agreed in chat. Values marked ASUMSI are proposals awaiting confirmation.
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
LK_BOT = -1550          # lantai kerja 5 cm (E.10)
FP_BOT = -1500          # dasar footplat, galian 1.5 m (E.08)
FP_TOP = -1300          # footplat t=20 cm (E.12)
S1_TOP, S1_BOT = -200, -600     # sloof 15x40 (E.13); atas sloof = bawah lapis aspal+sirtu  ASUMSI
S2_TOP, S2_BOT = -200, -400     # sloof tarik 15x20 (E.14)   ASUMSI elevasi
L1 = 0                  # ±0.00 aspal parkir (E.60)
ROAD = -4820           # jalan aspal eksisting: 4,82 m di bawah ±0.00 (konfirmasi user 2026-12-07)
B1_BOT = 3700           # balok 20x45: 4150-450
B2_BOT = 3900           # anak balok 15x25
SLAB_BOT, SLAB_TOP = 4030, 4150   # plat 12 cm (E.20)
FFL2 = 4200             # lantai 2 (keramik 60x60, E.38)
SILL = FFL2 + 900       # ambang jendela                     ASUMSI
WIN_H = 1500            # jendela 60x150 (E.30)
DOOR_H = 2300           # tinggi pintu (konfirmasi owner)
PLAFON = FFL2 + 3800    # plafon akustik hall FFL+3.80 (E.37)
PLAFON_R = FFL2 + 3200  # plafon ruang 1 & 2 FFL+3.20
RING_BOT, RING_TOP = 8000, 8200   # ring balok 15x20 (E.24)   ASUMSI ukuran 15x20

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
NEW_OPENINGS = [("W", 2600, 3200), ("W", 8300, 8900), ("N", 3000, 3600)]
OPENINGS = [
    ("S", -600, 0, "W01"), ("S", 4400, 5000, "W01"), ("S", 10450, 11470, "D01"), ("S", 14400, 15000, "W01"),
    ("W", 2600, 3200, "W01"), ("W", 8300, 8900, "W01"), ("W", 16600, 17200, "W01"),
    ("N", 450, 1050, "W01"), ("N", 3000, 3600, "W01"), ("N", 13980, 15000, "D01"),
    ("R1", 1493, 2700, "D02"), ("R1N", -1838, -1238, "W01"), ("R2", 8643, 9543, "D03"),
]

# ------------------------------------------------------------------ stairs (owner DWG): x range, flights along y
STAIRS = {
    "S": dict(x=(-950, 50), rail_x=-1000, f1=(2350, 5650), land=(5650, 6650), f2=(6650, 9950),
              bordes=(9950, 15279)),
    "N": dict(x=(17410, 18410), rail_x=18460, f1=(6129, 9429), land=(9429, 10429), f2=(10429, 13729),
              bordes=(13729, 15283)),
}
RISER, TREAD, N_RISER = 175, 300, 12     # per flight: 12 x 175 = 2100
LANDING_Z = 2100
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
