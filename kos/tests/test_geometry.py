import itertools
from kos.geometry import build_layout, Rect, X0, X1, Y_L1, Y_END, Y_UP

L = build_layout()


def test_room_module_size():
    for f in (2, 3):
        for r in L.rooms(f):
            assert sorted((round(r.rect.w, 2), round(r.rect.h, 2))) == [3.0, 5.2]


def test_counts():
    assert len(L.rooms(2)) == 13 and len(L.rooms(3)) == 9


def test_rooftop_ratio():
    roof = [s for s in L.on(3) if s.kind == "rooftop"][0].rect.area
    assert 0.34 <= roof / L.envelope(3).area <= 0.36


def test_no_overlap():
    for f in (1, 2, 3, 4):
        sp = L.on(f)
        for a, b in itertools.combinations(sp, 2):
            if {a.kind, b.kind} == {"rooftop", "x"}: continue
            if f == 1 and "parkir" in (a.kind, b.kind): continue
            if f == 3 and "rooftop" in (a.kind, b.kind): continue
            assert not a.rect.overlaps(b.rect), (a.name, b.name)
    others = [s.rect for s in L.on(1) if s.kind != "parkir"] + L.columns
    for p in L.cars + L.motors:
        for o in others:
            assert not p.overlaps(o), (p, o)
    for a, b in itertools.combinations(L.cars + L.motors, 2):
        assert not a.overlaps(b)


def test_parking_counts():
    assert len(L.cars) >= 4 and len(L.motors) >= 22


def test_envelope():
    e1, e2 = L.envelope(1), L.envelope(2)
    assert (e1.x, e1.y, e1.x + e1.w, e1.y + e1.h) == (X0, Y_L1, X1, Y_END)
    assert e2.y == Y_UP == 4.0
    for s in L.spaces:
        if s.floor in (2, 3):
            r = s.rect
            assert r.x >= X0 and r.x + r.w <= X1 and r.y >= Y_UP and r.y + r.h <= Y_END + 1e-9
