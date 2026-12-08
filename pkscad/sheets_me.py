"""Plan-based sheets on the owner's Lt1/Lt2 base: rencana lantai, plafon, ME Lt2, ME Lt1."""
from __future__ import annotations

from ezdxf.addons import Importer
from ezdxf.enums import TextEntityAlignment as TA
from ezdxf.math import Matrix44

from pkscad import model as M
from pkscad.paper import Sheet
from pkscad.rework import grid_bubbles, load_source, pick
from pkscad.views import View

GRID = {"x": {"labels": M.GX_LAB, "pos": M.GX}, "y": {"labels": M.GY_LAB, "pos": M.GY}}
HALL = (200, 304, 17250, 15154)          # interior hall (x0, y0, x1, y1)
R1_IN = (200, -2696, 4625, 228)
R2_IN = (7400, -3696, 10050, 228)


def make_base_blocks(doc, spec, root):
    from pkscad import rework
    if "doc" not in rework._SRC:
        rework._SRC["doc"] = load_source(root / spec["source"])
    src = rework._SRC["doc"]
    for sh, name in zip(spec["sheets"], ("BASE_LT1", "BASE_LT2")):
        ents = [e for e in pick(src, sh["region"], set(spec["skip_layers"]), spec["skip_texts"] + ["DN"])
                if e.dxftype() not in ("DIMENSION", "MTEXT", "TEXT")]
        blk = doc.blocks.new(name)
        imp = Importer(src, doc)
        imp.import_entities(ents, blk)
        imp.finalize()
        m = Matrix44.translate(-sh["origin"][0], -sh["origin"][1], 0)
        for e in blk:
            e.transform(m)
        from pkscad.rework import drop_stale
        drop_stale(list(blk), blk, 0, 0)                  # rev 8: tangga lama & jendela owner tidak dipakai
        for e in blk:
            e.dxf.color = 8
            if e.dxftype() == "INSERT":
                e.dxf.layer = "BASE"


def base(s: Sheet, name):
    s.insert(name, 0, 0, color=8)
    grid_bubbles(s, GRID)


def grid_dims(v: View):
    v.dim_chain([(x, 15304) for x in M.GX], 1800)
    v.dim_chain([(17400, y) for y in M.GY], 2600, vertical=True)


def room_labels(v: View, z=f"{M.FFL2 / 1000:+.2f}", zr=None):
    v.text("HALL", 6900, 8600, h=350)          # off the x=8600 tray line
    v.text(z, 6900, 8000, h=250)
    v.text("RUANG 1", 2400, -900, h=250)
    v.text("RUANG 2", 8700, -1400, h=250)
    if zr:
        v.text(zr, 2400, -1350, h=180)
        v.text(zr, 8700, -1850, h=180)
    v.text("SHAFT", 6600, -1300, h=150, rot=90)


def pattern(v: View, box, dx, dy, layer="V-THIN"):
    x0, y0, x1, y1 = box
    x = x0 + dx
    while x < x1:
        v.line((x, y0), (x, y1), layer)
        x += dx
    y = y0 + dy
    while y < y1:
        v.line((x0, y), (x1, y), layer)
        y += dy


# --------------------------------------------------------------- ME positions (ASUMSI, jumlah sesuai RAB)
_LX = [round(200 + 17050 / 18 * (2 * i + 1)) for i in range(9)]        # 9 kolom hall (S -> N)
_LY = [round(304 + 14850 / 10 * (2 * j + 1)) for j in range(5)]         # 5 baris hall (E -> W)
LAMPS = [(x, y) for x in _LX for y in _LY]                                 # 45 (E.51), ASUMSI tata letak
# grup zigzag: urutan ular per kolom, 12 grup (9 x 4 + 3 x 3 = 45), E.50 / foto grouping
_SNAKE = [(x, y) for i, x in enumerate(_LX) for y in (_LY if i % 2 == 0 else _LY[::-1])]
_SIZES = [4] * 9 + [3] * 3
HALL_GROUPS, _k = [], 0
for _n in _SIZES:
    HALL_GROUPS.append(_SNAKE[_k:_k + _n])
    _k += _n
STAIR_LAMPS = [(-450, 4200), (-450, 6360), (-450, 8600), (-450, 11200)]       # 4 (E.56), bulb E27
SWITCHES = ([(450, y) for y in (11900, 12150, 12400, 12650)] +
            [(16950, y) for y in (14300, 14050, 13800, 13550, 13300)] +
            [(1500, 14850), (1750, 14850), (2000, 14850)] +                   # 12 grup hall
            [(1300, 0), (9800, 0)] +                                          # grup R1 / R2
            [(450, 11700)])                                                   # 1 grup tangga darurat; 15 (E.50)
OUTLETS = [(450, 2200), (450, 7200), (450, 13000), (450, -1800), (16950, 2800), (16950, 7500),
           (16950, 11500), (3700, 14850), (9300, 14850), (13600, 14850), (16200, 14850),
           (12500, 650), (15500, 650), (9500, -3400),
           (450, 4700), (450, 9900), (16950, 3800), (16950, 10300)]    # 18 (E.48); AC sockets beside units (icsqa GEO-005)
FLOOR_OUTLETS = [(x, y) for x in (2867, 5733, 8600, 11467, 14333) for y in (3750, 7500, 11250)]   # 15 (E.49)
AC_2PK = [(2900, 14950, 0), (8600, 14950, 0), (14300, 14950, 0), (400, 3000, 90), (400, 8000, 90),
          (16950, 5500, 270), (16950, 9000, 270)]                                            # 7 (E.54)
AC_1PK = [(2300, -2550, 180), (8700, -3550, 180)]                                              # 2 (E.53)
SMOKE = [(x, y) for x in (2867, 8600, 14333) for y in (3274, 9214, 12184)]                     # 9 (E.60)
MCP = [(450, 9600), (16950, 13000)]             # clear of grid B
SDP = (6650, 500)
FACP = (10700, 500)
PARK_LAMPS = [(x, y) for x in (2900, 8650, 14350) for y in (2500, 7500, 12500)]                # 9 (E.57)
PARK_GROUPS = [[(2900, 2500), (2900, 7500), (8650, 7500), (14350, 7500), (14350, 12500)],        # grup P1 (diagonal, foto)
               [(8650, 2500), (14350, 2500), (2900, 12500), (8650, 12500)]]                    # grup P2
PARK_SW = [(250, 5000), (16950, 5000)]                                                          # 2 (E.55)
ODU = [(1200 + 2300 * i, 14650) for i in range(7)] + [(16850, 3000), (16850, 8500)]          # 9


def sym_lamp(v, x, y):
    v.rect(x - 600, y - 150, x + 600, y + 150, "M-ELEC")
    v.line((x - 600, y), (x + 600, y), "M-ELEC")


def sym_switch(v, x, y):
    v.circle(x, y, 90, "M-ELEC", fill=True)
    v.line((x, y), (x + 200, y + 200), "M-ELEC")


def sym_outlet(v, x, y, floor=False):
    v.circle(x, y, 130, "M-ELEC")
    if floor:
        v.rect(x - 180, y - 180, x + 180, y + 180, "M-ELEC")
    else:
        v.line((x - 130, y), (x + 130, y), "M-ELEC")


def sym_ac(v, x, y, rot, label):
    w, d = (1000, 250) if rot in (0, 180) else (250, 1000)
    v.rect(x - w / 2, y - d / 2, x + w / 2, y + d / 2, "M-HVAC")
    v.line((x - w / 2, y - d / 2), (x + w / 2, y + d / 2), "M-HVAC")
    if not label:
        return
    if rot == 0:                       # unit on the north wall -> label on the room side (south)
        v.text(label, x, y - d / 2 - 200, h=130)
    elif rot == 180:                   # unit on a south wall -> label north
        v.text(label, x, y + d / 2 + 200, h=130)
    else:                              # side walls: label toward the room centre
        v.text(label, x + (w / 2 + 120 if x < 8600 else -(w / 2 + 120)), y, h=130,
               align=TA.MIDDLE_LEFT if x < 8600 else TA.MIDDLE_RIGHT)


def sym_smoke(v, x, y):
    v.circle(x, y, 180, "M-FIRE")
    v.text("S", x, y, h=150)


def legend(v: View, x, y, rows, title, per_col=5, col_w=7000):
    v.text(title, x, y, h=230, align=TA.MIDDLE_LEFT)
    v.line((x, y - 250), (x + 2 * col_w - 400, y - 250), "V-SYMB")
    for i, (draw, txt) in enumerate(rows):
        cx = x + (i // per_col) * col_w
        yy = y - 700 - (i % per_col) * 650
        draw(v, cx + 500, yy)
        v.text(txt, cx + 1200, yy, h=150, align=TA.MIDDLE_LEFT)


# --------------------------------------------------------------- sheets
def floor_plan(s: Sheet):
    base(s, "BASE_LT2")
    v = View(s, 0, 0)
    for box in (HALL, R1_IN, R2_IN):
        pattern(v, box, 600, 600)
    room_labels(v)
    grid_dims(v)
    # finish, outlet & plint notes are sheet notes 7-9: no room for leaders east of the dimension chain


def ceiling_plan(s: Sheet):
    base(s, "BASE_LT2")
    v = View(s, 0, 0)
    for box in (HALL, R1_IN, R2_IN):
        pattern(v, box, 1200, 600)
    for x, y in LAMPS:
        v.rect(x - 600, y - 150, x + 600, y + 150, "V-THIN")
    for x, y in SMOKE:
        v.circle(x, y, 180, "V-THIN")
    for x, y in ((5882, 12857), (11564, 2143)):           # between lamp rows, clear of smoke detectors
        v.rect(x - 300, y - 300, x + 300, y + 300, "V-SEEN")
        v.line((x - 300, y - 300), (x + 300, y + 300), "V-SEEN")
    room_labels(v, "plafon FFL+3.00 (+7.90)")
    grid_dims(v)
    lx, ly = max(LAMPS, key=lambda p: (round(p[0], -2), -abs(p[1] - 9000)))
    v.label("Lampu & smoke det.: ME-101", (lx + 600, ly), (20000, 9000), h=170)


def me_lt2(s: Sheet):
    base(s, "BASE_LT2")
    v = View(s, 0, 0)
    for p in LAMPS:
        sym_lamp(v, *p)
    for g in HALL_GROUPS:                                   # garis grup zigzag (E.50)
        v.poly(g, "M-GRP", closed=False)
    for x, y in STAIR_LAMPS:
        v.circle(x, y, 200, "M-ELEC")
        v.line((x - 140, y - 140), (x + 140, y + 140), "M-ELEC")
        v.line((x - 140, y + 140), (x + 140, y - 140), "M-ELEC")
    for p in SWITCHES:
        sym_switch(v, *p)
    for p in OUTLETS:
        sym_outlet(v, *p)
    for p in FLOOR_OUTLETS:
        sym_outlet(v, *p, floor=True)
    for x, y, r in AC_2PK:
        sym_ac(v, x, y, r, "AC 2PK")
    for x, y, r in AC_1PK:
        sym_ac(v, x, y, r, "AC 1PK")
    for p in SMOKE:
        sym_smoke(v, *p)
    for x, y in MCP:
        v.rect(x - 120, y - 120, x + 120, y + 120, "M-FIRE")
        v.text("MCP", x + 450, y, h=120)
    for (x, y), t in ((SDP, "SDP"), (FACP, "FACP")):
        v.cut_rect(x - 300, y - 100, x + 300, y + 100, "SOLID", outline="M-ELEC")
        v.text(t, x, y + 350, h=170)
    v.poly([(1000, 1300), (16200, 1300), (16200, 14150), (1000, 14150)], "M-TRAY", closed=True)
    v.line((9100, 1300), (9100, 14150), "M-TRAY")      # gap: SD/outlets at 8600 (r180), lamps 9433-10633
    v.line((6650, 600), (6650, 1300), "M-TRAY")
    room_labels(v)
    rows = [
        (lambda v, x, y: sym_lamp(v, x, y), "Lampu LED panel 48W 30x120 - 45 titik (E.51)"),
        (lambda v, x, y: sym_switch(v, x, y), "Saklar ex Schneider - 15 titik (E.50)"),
        (lambda v, x, y: sym_outlet(v, x, y), "Stop kontak dinding h+0.30 - 18 (E.48)"),
        (lambda v, x, y: sym_outlet(v, x, y, True), "Stop kontak lantai 3 modul - 15 (E.49)"),
        (lambda v, x, y: sym_ac(v, x, y, 0, ""), "AC 2PK 7 unit / 1PK 2 unit Gree (E.53/54)"),
        (lambda v, x, y: sym_smoke(v, x, y), "Smoke detector - 9 unit (E.60)"),
        (lambda v, x, y: (v.circle(x, y, 200, "M-ELEC"), v.line((x - 140, y - 140), (x + 140, y + 140), "M-ELEC"),
                          v.line((x - 140, y + 140), (x + 140, y - 140), "M-ELEC")),
         "Lampu tangga LED bulb 12W - 4 unit (E.56)"),
        (lambda v, x, y: v.rect(x - 120, y - 120, x + 120, y + 120, "M-FIRE"), "Manual call point + panel FACP"),
        (lambda v, x, y: v.line((x - 400, y), (x + 400, y), "M-TRAY"), "Cable tray atas plafon (E.46) rute usulan"),
        (lambda v, x, y: v.cut_rect(x - 300, y - 100, x + 300, y + 100, "SOLID", outline="M-ELEC"),
         "SDP (E.44); feeder NYY dari MDP by owner"),
    ]
    legend(v, 10900, -1000, rows, "LEGENDA ME LT.2")
    v.text("Stop kontak AC 9 titik (E.52) di dekat tiap unit AC.", 10900, -5000, h=150, align=TA.MIDDLE_LEFT)
    v.text("Kabel NYM 3x2.5 / 3x4 dlm conduit (E.45).", 10900, -5400, h=150, align=TA.MIDDLE_LEFT)
    v.text("Posisi titik & grup zigzag = ASUMSI; jumlah sesuai RAB rev 8.", 10900, -5800, h=150, align=TA.MIDDLE_LEFT)
    v.text("Lampu R1/R2: tidak ada di RAB (E.51 = hall) - belum digambar.", 10900, -6600, h=150, align=TA.MIDDLE_LEFT)
    v.text("Lampu tangga: 1 grup saklar (E.50).", 10900, -7000, h=150, align=TA.MIDDLE_LEFT)
    v.text("Pipa AC ke ODU di bawah dak Lt1 (ME-102).", 10900, -6200, h=150, align=TA.MIDDLE_LEFT)


def me_lt1(s: Sheet):
    base(s, "BASE_LT1")
    v = View(s, 0, 0)
    for x, y in PARK_LAMPS:
        v.circle(x, y, 200, "M-ELEC")
        v.line((x - 140, y - 140), (x + 140, y + 140), "M-ELEC")
        v.line((x - 140, y + 140), (x + 140, y - 140), "M-ELEC")
    for g in PARK_GROUPS:                                     # 2 grup saklar (foto grouping)
        v.poly(g, "M-GRP", closed=False)
    for p in PARK_SW:
        sym_switch(v, *p)
    for x, y in ODU:
        v.rect(x - 450, y - 175, x + 450, y + 175, "M-HVAC")
        v.circle(x, y, 120, "M-HVAC")
    v.cut_rect(17900, 15600, 18300, 16000, "SOLID", outline="M-ELEC")
    v.poly([(17200, 15000), (17900, 15600)], "M-TRAY")
    v.line((6650, 0), (6650, -1200), "M-TRAY")
    v.text("riser kabel ke SDP Lt2 (via shaft)", 6900, -1500, h=150, align=TA.MIDDLE_LEFT)
    v.text("PARKIR ±0.00", 8650, 8300, h=300)
    rows = [
        (lambda v, x, y: (v.circle(x, y, 200, "M-ELEC"), v.line((x - 140, y - 140), (x + 140, y + 140), "M-ELEC"),
                          v.line((x - 140, y + 140), (x + 140, y - 140), "M-ELEC")),
         "Lampu parkir LED 50W E27 - 9 unit (E.57)"),
        (lambda v, x, y: sym_switch(v, x, y), "Saklar lampu parkir - 2 grup (E.55)"),
        (lambda v, x, y: (v.rect(x - 450, y - 175, x + 450, y + 175, "M-HVAC"), v.circle(x, y, 120, "M-HVAC")),
         "ODU AC 9 unit digantung bawah dak (E.53/54)"),
        (lambda v, x, y: v.cut_rect(x - 200, y - 200, x + 200, y + 200, "SOLID", outline="M-ELEC"),
         "Bak kontrol grounding + uji megger (E.58)"),
        (lambda v, x, y: v.line((x - 400, y), (x + 400, y), "M-TRAY"), "Kabel turun penangkal petir (E.59)"),
    ]
    legend(v, 10900, -2600, rows, "LEGENDA ME LT.1", per_col=3)
    v.text("Bawah ODU min. +2.40 dari lantai (ASUMSI).", 10900, -5600, h=150, align=TA.MIDDLE_LEFT)
    v.text("Garis parkir cat minyak (E.63).", 10900, -6000, h=150, align=TA.MIDDLE_LEFT)
    v.text("Posisi titik = ASUMSI; jumlah sesuai RAB.", 10900, -6400, h=150, align=TA.MIDDLE_LEFT)
