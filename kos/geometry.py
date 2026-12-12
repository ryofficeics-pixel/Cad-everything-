"""Model geometri kos 3 lantai (meter). x: barat->timur, y: utara(0)->selatan."""
from dataclasses import dataclass, field

PLOT_W, PLOT_L, FLOOR_H = 13.2, 30.0, 3.6
SETBACK, GSB = 0.6, 4.5
X0, X1 = 0.6, 12.6            # selubung bangunan
WALL = 0.2
ROOM_D, ROOM_W, PITCH, CORR = 5.2, 3.0, 3.15, 1.2
Y_L1, Y_UP, Y_END = 4.5, 4.0, 29.4   # awal L1, awal L2/L3, ujung selatan
Y_SLOT0 = 4.2
Y_ROOF = 20.5                  # awal zona rooftop di L3
COL_Y = (4.7, 11.0, 17.3, 23.6, 29.2)
CORR_X0 = X0 + WALL + ROOM_D   # 6.0
E_ROOM_X0 = CORR_X0 + CORR     # 7.2


@dataclass(frozen=True)
class Rect:
    x: float
    y: float
    w: float
    h: float

    def overlaps(self, o: "Rect") -> bool:
        e = 1e-6
        return (self.x < o.x + o.w - e and o.x < self.x + self.w - e and
                self.y < o.y + o.h - e and o.y < self.y + self.h - e)

    @property
    def area(self) -> float:
        return self.w * self.h


@dataclass
class Space:
    name: str
    kind: str
    rect: Rect
    floor: int
    side: str = ""     # 'W' / 'E' untuk kamar
    slot: int = 0


@dataclass
class Layout:
    spaces: list = field(default_factory=list)
    columns: list = field(default_factory=list)
    cars: list = field(default_factory=list)
    motors: list = field(default_factory=list)

    def on(self, floor): return [s for s in self.spaces if s.floor == floor]
    def rooms(self, floor): return [s for s in self.spaces if s.floor == floor and s.kind == "kamar"]
    def envelope(self, floor):
        if floor == 1:
            return Rect(X0, Y_L1, X1 - X0, Y_END - Y_L1)
        return Rect(X0, Y_UP, X1 - X0, Y_END - Y_UP)


def slot_rect(side, i):
    y = Y_SLOT0 + PITCH * i
    x = X0 + WALL if side == "W" else E_ROOM_X0
    return Rect(x, y, ROOM_D, ROOM_W)


def build_layout() -> Layout:
    L = Layout()
    add = lambda *a, **k: L.spaces.append(Space(*a, **k))
    # --- kolom L1 (inner face x=1.6 / 11.6, 0.4 x 0.4)
    for cy in COL_Y:
        L.columns.append(Rect(1.2, cy - 0.2, 0.4, 0.4))
        L.columns.append(Rect(11.6, cy - 0.2, 0.4, 0.4))
    # --- L1
    add("Tangga B", "tangga", Rect(1.6, 4.5, 4.4, 3.0), 1)
    add("Lobby + Resepsionis", "lobby", Rect(1.6, 20.4, 5.4, 5.4), 1)
    add("Kamar Jaga", "jaga", Rect(1.6, 26.0, 3.4, 3.25), 1)
    add("KM Jaga", "km_jaga", Rect(5.1, 26.0, 1.9, 2.2), 1)
    add("R. Panel + Sampah", "servis", Rect(7.2, 20.4, 4.4, 5.6), 1)
    add("Tangga A", "tangga", Rect(7.2, 26.25, 4.4, 3.0), 1)
    add("Parkir", "parkir", Rect(1.6, 7.6, 10.0, 12.6), 1)
    # parkir: 4 mobil 2,5x5,0 di barat; lorong 5,0 di timur; motor baris belakang + halaman depan
    for k in range(4):
        L.cars.append(Rect(1.6, 7.6 + 2.5 * k, 5.0, 2.5))
    for k in range(12):
        L.motors.append(Rect(1.6 + 0.8 * k, 17.7, 0.8, 2.0))
    for k in range(5):
        L.motors.append(Rect(0.8 + 0.8 * k, 2.4, 0.8, 2.0))
        L.motors.append(Rect(8.4 + 0.8 * k, 2.4, 0.8, 2.0))
    # --- L2
    for side in "WE":
        for i in range(8):
            r = slot_rect(side, i)
            if side == "W" and i == 0:
                add("Tangga B", "tangga", r, 2, side, i)
            elif side == "E" and i == 7:
                add("Tangga A", "tangga", r, 2, side, i)
            elif side == "W" and i == 7:
                add("Dapur Bersama", "dapur", r, 2, side, i)
            else:
                add("", "kamar", r, 2, side, i)
    add("Koridor", "koridor", Rect(CORR_X0, Y_SLOT0, CORR, PITCH * 7 + ROOM_W), 2)
    # --- L3
    for side in "WE":
        for i in range(5):
            r = slot_rect(side, i)
            if side == "W" and i == 0:
                add("Tangga B", "tangga", r, 3, side, i)
            else:
                add("", "kamar", r, 3, side, i)
    add("Koridor", "koridor", Rect(CORR_X0, Y_SLOT0, CORR, PITCH * 4 + ROOM_W), 3)
    add("Rooftop", "rooftop", Rect(X0, Y_ROOF, X1 - X0, Y_END - Y_ROOF), 3)
    # --- rooftop (detail, lantai 4)
    add("Area Nongkrong", "nongkrong", Rect(0.8, 20.9, 6.2, 4.3), 4)
    add("Jemuran", "jemur", Rect(7.2, 20.9, 5.2, 5.0), 4)
    add("Laundry", "laundry", Rect(0.8, 25.4, 3.6, 3.8), 4)
    add("Tower Air", "tower_air", Rect(4.6, 26.4, 2.4, 2.4), 4)
    add("Tangga A (ke rooftop)", "tangga", Rect(7.2, 26.25, 5.2, 3.0), 4)
    # penomoran kamar: lantai*100 + urut (barat dulu, utara->selatan)
    for f in (2, 3):
        n = 1
        for side in "WE":
            for s in sorted(L.rooms(f), key=lambda s: s.rect.y):
                if s.side == side:
                    s.name = f"{f}{n:02d}"
                    n += 1
    return L
