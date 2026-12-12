from matplotlib.patches import Polygon
from .geometry import *
from .draw import *

FILL = {"kamar": "#fff7e6", "koridor": "#eeeeee", "tangga": "#d9e6f2", "dapur": "#fde2e2",
        "lobby": "#e4f3e4", "jaga": "#f0e6f6", "km_jaga": "#d6eef0", "servis": "#e8e8e8",
        "parkir": "#f6f6f6", "rooftop": "#f4fbf1", "nongkrong": "#dff1d5", "jemur": "#fff2cc",
        "laundry": "#d6eef0", "tower_air": "#cfd8e8"}


def north_arrow(ax):
    ax.annotate("", xy=(152, 274), xytext=(152, 262), arrowprops=dict(arrowstyle="-|>", lw=1.0))
    ax.text(152, 276, "U", fontsize=FS + 1.5, weight="bold", ha="center")


def lot(ax, floor=2):
    rect(ax, Rect(0, 0, PLOT_W, PLOT_L), ec="k", lw=1.0, ls="-", z=1)
    rect(ax, Rect(SETBACK, GSB, PLOT_W - 2 * SETBACK, PLOT_L - GSB - SETBACK), ec="#c00", lw=0.5, ls="--", z=1)
    text(ax, PLOT_W / 2, 0.45, "JALAN  (UTARA)", fs=FS, color="#444")
    if floor == 1:
        text(ax, 9.3, 4.85, "GSB 4,5 m", fs=FS, color="#c00")
    else:
        text(ax, 11.3, 3.55, "GSB 4,5 m", fs=FS, color="#c00")


def walls(ax, env):
    rect(ax, env, ec="k", lw=1.6, z=5)


def furnish(ax, s):
    """perabot kamar: KM di dinding luar, bed 160x200, lemari, meja belajar."""
    r = s.rect
    west = s.side == "W"
    flip = s.slot % 2 == 0     # KM berdekatan pada partisi bersama

    def put(u, v, du, dv, fc, lbl=""):
        if flip: v = ROOM_W - v - dv
        x = r.x + u if west else r.x + ROOM_D - u - du
        rr = Rect(x, r.y + v, du, dv)
        rect(ax, rr, fc=fc, ec="#444", lw=0.35, z=4)
        if lbl: text(ax, rr.x + du / 2, rr.y + dv / 2, lbl, fs=FS - 0.4)
    put(0.0, 0.0, 2.0, 1.2, "#d6eef0", "KM")           # kamar mandi
    put(2.4, 0.7, 2.0, 1.6, "#f3c8c8", "KASUR")        # 160 x 200
    put(4.6, 0.1, 0.6, 1.2, "#d8c8a8")                 # lemari
    put(0.0, 1.7, 0.6, 1.2, "#c8d8a8")                 # meja belajar
    # jendela di dinding luar
    wx = r.x - WALL if west else r.x + ROOM_D
    wy = r.y + (0.3 if flip else 1.5)
    rect(ax, Rect(wx, wy, WALL, 1.2), fc="#7ec8e3", ec="#036", lw=0.4, z=6)


def floor_plan(L, floor):
    title = {1: "DENAH LANTAI 1 (PARKIR, LOBBY, KAMAR JAGA)", 2: "DENAH LANTAI 2", 3: "DENAH LANTAI 3"}[floor]
    notes = ["Konsep awal, satuan meter.", "Modul kamar 3,0 x 5,2 m seragam.",
             "Dimensi struktur: ASUMSI,", "tidak dihitung.", "Cantilever L2 depan 0,5 m", "dari GSB (mundur 4 m)."]
    fig, ax = new_page(title.split(" (")[0], f"KOS-A-10{floor}", "1:125", notes)
    lot(ax, floor)
    env = L.envelope(floor)
    for s in L.on(floor):
        if s.kind == "rooftop": continue
        rect(ax, s.rect, fc=FILL.get(s.kind, "#fff"), ec="#222", lw=0.5, z=3)
    walls(ax, env)
    if floor == 1:
        for c in L.columns: rect(ax, c, fc="k", z=7)
        for r in L.cars: rect(ax, r, fc="#e8f0ff", ec="#036", lw=0.4, z=4)
        for r in L.motors: rect(ax, r, fc="#ffe9c8", ec="#a60", lw=0.3, z=4)
        for r in L.cars: text(ax, r.x + 2.5, r.y + 1.25, "MOBIL", fs=FS)
        text(ax, 8.6, 11.0, "LORONG 5,0 m", fs=FS, color="#036")
        text(ax, 6.6, 18.7, "MOTOR (BARIS BELAKANG)", fs=FS)
        text(ax, 2.7, 1.5, "MOTOR x5", fs=FS); text(ax, 10.4, 1.5, "MOTOR x5", fs=FS)
        text(ax, 6.6, 3.3, "MASUK", fs=FS, weight="bold")
    for s in L.on(floor):
        if s.kind == "kamar":
            furnish(ax, s)
            side_x = s.rect.x + (ROOM_D - 0.9 if s.side == "W" else 0.9)
            ly = 0.38 if s.slot % 2 == 0 else 2.62
            text(ax, s.rect.x + ROOM_D / 2 + (0.2 if s.side == "W" else -0.2), s.rect.y + ly, f"K{s.name}  {fmt(s.rect.area)} m²", fs=FS)
        elif s.kind not in ("parkir", "rooftop"):
            text(ax, s.rect.x + s.rect.w / 2, s.rect.y + s.rect.h / 2, s.name, fs=FS + 0.5, weight="bold", wrap=True)
    if floor == 3:
        r = [s for s in L.on(3) if s.kind == "rooftop"][0].rect
        rect(ax, r, fc="#f4fbf1", ec="#2a7", lw=0.8, z=2, ls="--")
        text(ax, 6.6, 24.5, "ROOFTOP 35%\n(lihat A-104)", fs=FS + 1, weight="bold")
    # dimensi
    ys = Y_L1 if floor == 1 else Y_UP
    dim_h(ax, X0, X1, Y_END, 0.9, "12,0")
    dim_v(ax, ys, Y_END, 0, -0.8, fmt(Y_END - ys))
    if floor == 1:
        dim_h(ax, 1.6, 11.6, 20.25, 0, "bentang bersih 10,0", above=True)
    else:
        dim_v(ax, Y_SLOT0, Y_SLOT0 + 3.0, X1, 0.8, "3,0")
        text(ax, 4.6, 3.1, "Mundur 4,0 m dari batas utara", fs=FS, color="#c00")
    n = len(L.rooms(floor))
    leg = [f"LEGENDA / DATA", f"Jumlah kamar lantai {floor}: {n} kamar" if n else "Tanpa kamar"]
    if floor == 1:
        leg += [f"Parkir mobil: {len(L.cars)} unit (2,5 x 5,0 m)", f"Parkir motor: {len(L.motors)} unit (0,8 x 2,0 m)",
                "Lorong mobil 5,0 m: ASUMSI", "Kolom 0,4 x 0,4 m: ASUMSI", "Tinggi lantai 3,6 m"]
    else:
        leg += ["Kamar: kasur 160x200 (1 orang)", "lemari, meja belajar, KM dalam", "KM di dinding luar (ventilasi/jendela)",
                "Celah samping 0,6 m: ventilasi saja", "Koridor 1,2 m bersih", "Tinggi lantai 3,6 m"]
        if floor == 2: leg += ["Dapur bersama 1 modul"]
    for i, t in enumerate(leg):
        ax.text(160, 270 - i * 5, t, fontsize=FS + (1 if i == 0 else 0), weight="bold" if i == 0 else None)
    north_arrow(ax)
    view_title(ax, 40, 14, f"{title}   1:125")
    return fig


def rooftop_plan(L):
    fig, ax = new_page("DENAH ROOFTOP", "KOS-A-104", "1:125",
                       ["Rooftop = 35% luas lantai 3.", "Tower air: ASUMSI, struktur", "penumpu diperbesar."])
    lot(ax)
    env = L.envelope(3)
    for s in L.on(3):
        if s.kind in ("kamar", "tangga", "koridor"):
            if s.rect.y + s.rect.h <= Y_ROOF + 0.1 or s.kind == "koridor":
                rect(ax, s.rect, fc="#e0e0e0", ec="#888", lw=0.3, z=3)
    rect(ax, Rect(X0, Y_UP, X1 - X0, Y_ROOF - Y_UP), fc="none", ec="#888", lw=0.6, z=4, ls="--")
    text(ax, 6.6, 12.0, "ATAP LANTAI 3 (di bawah)\nkamar lantai 3", fs=FS + 0.5, color="#555")
    for s in L.on(4):
        rect(ax, s.rect, fc=FILL.get(s.kind, "#fff"), ec="#222", lw=0.5, z=3)
        text(ax, s.rect.x + s.rect.w / 2, s.rect.y + s.rect.h / 2, s.name, fs=FS + 0.5, weight="bold", wrap=True)
    walls(ax, Rect(X0, Y_ROOF, X1 - X0, Y_END - Y_ROOF))
    dim_h(ax, X0, X1, Y_END, 0.9, "12,0")
    dim_v(ax, Y_ROOF, Y_END, 0, -0.6, "8,9")
    dim_v(ax, Y_UP, Y_END, X1, 0.8, "25,4")
    ar = (X1 - X0) * (Y_END - Y_ROOF)
    leg = ["LEGENDA / DATA", f"Luas rooftop: {fmt(ar)} m² ({fmt(ar / env.area * 100)}% lantai 3)",
           "Nongkrong, jemuran, laundry", "Tower air di selatan (ASUMSI)", "Pagar pengaman tinggi 1,1 m"]
    for i, t in enumerate(leg):
        ax.text(160, 270 - i * 5, t, fontsize=FS + (1 if i == 0 else 0), weight="bold" if i == 0 else None)
    north_arrow(ax)
    view_title(ax, 40, 14, "DENAH ROOFTOP   1:125")
    return fig
