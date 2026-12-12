import os
import pytest
from kos.geometry import build_layout
from kos.build import figures, build
from kos.draw import MIN_FONT_PT, PW, PH

L = build_layout()
FIGS = figures(L)


def test_page_size():
    for f in FIGS:
        assert tuple(round(v * 25.4) for v in f.get_size_inches()) == (420, 297)


def test_fonts_min_size():
    for f in FIGS:
        for t in f.axes[0].texts:
            if t.get_text().strip():
                assert t.get_fontsize() >= MIN_FONT_PT, t.get_text()


@pytest.mark.parametrize("i,floor", [(0, 1), (1, 2), (2, 3)])
def test_room_count_label(i, floor):
    n = len(L.rooms(floor))
    txt = " ".join(t.get_text() for t in FIGS[i].axes[0].texts)
    assert (f"{n} kamar" in txt) if n else ("Tanpa kamar" in txt)


def test_iso_height_text():
    assert "10,8 m" in " ".join(t.get_text() for t in FIGS[4].axes[0].texts)


def test_build_pdf(tmp_path):
    p = tmp_path / "k.pdf"
    build(str(p))
    assert p.read_bytes().count(b"/Type /Page\n") + p.read_bytes().count(b"/Type /Page ") >= 5 or p.stat().st_size > 10000
