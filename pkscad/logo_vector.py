"""Trace the flat-colour contractor logo (PNG) into vector polygons, cached as JSON next to the PNG.

Why: a raster IMAGE in DXF/DWG is an external file reference (lost if the PNG is not shipped) and plots as a
bitmap. The traced logo is drawn as solid HATCHes with true colour on layer G-LOGO.

Method (no extra deps): classify pixels to the nearest palette colour (alpha > 50%), build row runs -> boxes,
union with shapely, simplify. Coordinates are normalised to the logo width (x 0..1, y up).
python -m pkscad.logo_vector assets/logo/stk.png  -> assets/logo/stk.vector.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from shapely import box, unary_union
from shapely.geometry import MultiPolygon, Polygon

TRACE_W = 1344            # px width used for tracing (~0.04 mm per px at a 56 mm wide logo)


def palette(a: np.ndarray, k: int = 6) -> list[tuple[int, int, int]]:
    """Dominant opaque colours (coarse histogram), most frequent first."""
    op = a[a[..., 3] > 200][:, :3]
    q = (op // 24).astype(np.int32)
    keys, idx, cnt = np.unique(q[:, 0] * 10000 + q[:, 1] * 100 + q[:, 2], return_inverse=True, return_counts=True)
    out = []
    for i in np.argsort(-cnt)[:k]:
        if cnt[i] < 0.01 * len(op):
            continue
        c = tuple(int(v) for v in op[idx == i].mean(axis=0))
        if min(c) > 235:                                   # opaque white = background, not ink
            continue
        if any(sum((x - y) ** 2 for x, y in zip(c, o)) < 40 ** 2 for o in out):
            continue                                       # same ink, quantisation split
        out.append(c)
    return out


def trace(png: Path, simplify_px: float = 0.6):
    im = Image.open(png).convert("RGBA")
    h = round(im.height * TRACE_W / im.width)
    a = np.asarray(im.resize((TRACE_W, h), Image.LANCZOS)).astype(np.int32)
    pal = palette(a)
    rgb, alpha = a[..., :3], a[..., 3]
    d = np.stack([((rgb - np.array(c)) ** 2).sum(-1) for c in pal], -1)
    lab = np.where((alpha > 127) & (rgb.min(-1) <= 235), d.argmin(-1), -1)     # opaque white = paper
    shapes = []
    for ci, col in enumerate(pal):
        boxes = []
        m = lab == ci
        for r in range(h):
            row = np.concatenate(([0], m[r].astype(np.int8), [0]))
            dd = np.diff(row)
            for s, e in zip(np.nonzero(dd == 1)[0], np.nonzero(dd == -1)[0]):
                boxes.append(box(s, h - r - 1, e, h - r))
        if not boxes:
            continue
        g = unary_union(boxes).simplify(simplify_px)
        polys = list(g.geoms) if isinstance(g, MultiPolygon) else [g]
        for p in polys:
            if isinstance(p, Polygon) and p.area > 4:
                n = lambda cs: [[round(x / TRACE_W, 5), round(y / TRACE_W, 5)] for x, y in cs]  # noqa: E731
                shapes.append({"rgb": list(col), "outer": n(p.exterior.coords),
                               "holes": [n(i.coords) for i in p.interiors]})
    return {"source": png.name, "aspect": h / TRACE_W, "shapes": shapes}


def load_or_trace(png: Path) -> dict:
    js = png.with_suffix(".vector.json")
    if js.is_file() and js.stat().st_mtime >= png.stat().st_mtime:
        return json.loads(js.read_text())
    data = trace(png)
    js.write_text(json.dumps(data, separators=(",", ":")))
    return data


if __name__ == "__main__":
    d = trace(Path(sys.argv[1]))
    Path(sys.argv[1]).with_suffix(".vector.json").write_text(json.dumps(d, separators=(",", ":")))
    print(len(d["shapes"]), "shapes", sum(len(s["outer"]) for s in d["shapes"]), "vertices")
