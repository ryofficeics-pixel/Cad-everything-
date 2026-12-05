"""Scale figure for sections: standing person, exactly 1700 mm (head top), front view.

place_person() drops one figure at a random free spot on Lt1 (±0.00) or Lt2 (FFL +4.20) of a section view.
The generator is seeded per sheet, so the set rebuilds identically; change PEOPLE_SEED for another draw.
"""
from __future__ import annotations

import random

H = 1700                                   # mm, top of head
HEAD_R = 110
# right half of the body outline (x >= 0), neck -> foot -> crotch; mirrored for the left half
HALF = [(45, 1465), (70, 1420), (195, 1395), (230, 1340), (245, 1100), (240, 820), (215, 770), (190, 790),
        (195, 1080), (175, 1180), (170, 1000), (180, 900), (160, 500), (130, 80), (190, 30), (190, 0),
        (35, 0), (45, 80), (60, 500), (20, 830), (0, 840)]
WIDTH = 2 * max(x for x, _ in HALF)
PEOPLE_SEED = "PKS2"


def outline(u, z):
    right = [(u + x, z + y) for x, y in HALF]
    left = [(u - x, z + y) for x, y in reversed(HALF) if x > 0]
    return right + left


def draw_person(v, u, z, layer="V-PPL"):
    v.poly(outline(u, z), layer, closed=True)
    v.circle(u, z + H - HEAD_R, HEAD_R, layer)


def place_person(v, sheet_no, spans, avoid=(), margin=150, tries=500):
    """spans {floor_z: [(u0, u1), ...]} free floor lengths in view coordinates; avoid [(u0, z0, u1, z1)].
    Returns (u, z) of the figure's feet, or None if no free spot."""
    rng = random.Random(f"{PEOPLE_SEED}-{sheet_no}")
    w = WIDTH + 2 * margin
    for _ in range(tries):
        z = rng.choice(sorted(spans))
        u0, u1 = rng.choice(spans[z])
        if u1 - u0 < w:
            continue
        u = rng.uniform(u0 + w / 2, u1 - w / 2)
        b = (u - w / 2, z, u + w / 2, z + H + margin)
        if any(b[0] < a[2] and a[0] < b[2] and b[1] < a[3] and a[1] < b[3] for a in avoid):
            continue
        draw_person(v, u, z)
        return u, z
    return None
