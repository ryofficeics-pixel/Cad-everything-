"""Simple 3D massing of Gudang 2 PKS from pkscad.model: faces for the axonometric sheet and 3D exports.

A face is (points3d, kind). Exports: OBJ, COLLADA (.dae, imports into SketchUp), DXF with 3DFACEs.
"""
from __future__ import annotations

import math
from pathlib import Path

from pkscad import model as M

T = 150  # wall thickness used for the massing


def box(x0, y0, z0, x1, y1, z1, kind):
    x0, x1 = sorted((x0, x1))
    y0, y1 = sorted((y0, y1))
    z0, z1 = sorted((z0, z1))
    p = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
         (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    idx = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return [([p[i] for i in f], kind) for f in idx]


def faces():
    F = []
    # columns Lt1
    b = M.K1[0] / 2
    for x, y in M.K1_AT:
        F += box(x - b, y - b, 0, x + b, y + b, M.SLAB_BOT, "col")
    # slab Lt2 (hall + annex rooms; notch = void)
    F += box(-175, -175, M.SLAB_BOT, 17375, 15304, M.FFL2, "slab")
    for r in (M.R1, M.SHAFT, M.R2):
        F += box(r["x"][0], r["y"][0], M.SLAB_BOT, r["x"][1], min(r["y"][1], -175), M.FFL2, "slab")
    # walls Lt2 to ring top
    z0, z1 = M.FFL2, M.RING_TOP
    walls = [
        (50, -2846, 200, 15304), (17250, 0, 17400, 15000), (50, 15154, 17400, 15304),
        (10200, 154, 17250, 304),                                   # hall east wall (north part)
        (50, -2846, 4675, -2696), (4525, -2846, 4675, 0),           # ruang 1
        (5850, -2846, 6000, 0), (5850, -2846, 7400, -2696),         # shaft
        (7250, -3846, 7400, 229), (7250, -3846, 10200, -3696), (10050, -3846, 10200, 229),  # ruang 2
    ]
    for x0, y0, x1, y1 in walls:
        F += box(x0, y0, z0, x1, y1, z1, "wall")
    # openings: dark panels on the outer face
    for wall, a, c, kind in M.OPENINGS:
        oz0, oz1 = M.opening_z(kind)
        if wall == "S":
            F.append(([(45, a, oz0), (45, c, oz0), (45, c, oz1), (45, a, oz1)][::-1], "open"))
        elif wall == "N":
            F.append(([(17405, a, oz0), (17405, c, oz0), (17405, c, oz1), (17405, a, oz1)], "open"))
        elif wall == "W":
            F.append(([(a, 15309, oz0), (c, 15309, oz0), (c, 15309, oz1), (a, 15309, oz1)][::-1], "open"))
    # gables (sopi-sopi) to the rafter
    def gable(y, xa, xb, flip):
        pts = [(xa, y, M.RING_TOP), (xb, y, M.RING_TOP)]
        if xb > M.RIDGE_X > xa:
            pts.append((xb, y, M.roof_top(xb)))
            pts.append((M.RIDGE_X, y, M.RIDGE_TOP))
            pts.append((xa, y, M.roof_top(xa)))
        else:
            pts += [(xb, y, M.roof_top(xb)), (xa, y, M.roof_top(xa))]
        return (pts[::-1] if flip else pts, "wall")
    F.append(gable(15304, 50, 17400, True))
    F.append(gable(154, M.RIDGE_X, 17400, False))
    F.append(gable(-3846, 50, M.RIDGE_X, False))
    # roof planes (top of roofing)
    r = M.ROOFING
    ys, yn, yw = M.ROOF_Y_E_SOUTH, M.ROOF_Y_E_NORTH, M.ROOF_Y_W
    x0, xr, x1 = M.ROOF_X0, M.RIDGE_X, M.ROOF_X1
    zt = lambda x: M.roof_top(x) + r  # noqa: E731
    F.append(([(x0, ys, zt(x0)), (xr, ys, zt(xr)), (xr, yw, zt(xr)), (x0, yw, zt(x0))], "roof"))
    F.append(([(xr, yn, zt(xr)), (x1, yn, zt(x1)), (x1, yw, zt(x1)), (xr, yw, zt(xr))], "roof"))
    # stairs: steps as boxes, landings, top bordes
    for key, st in M.STAIRS.items():
        xa, xb = st["x"]
        for (ya, yb), zb in ((st["f1"], 0), (st["f2"], M.LANDING_Z)):
            for i in range(M.N_RISER):
                y = ya + i * M.TREAD
                F += box(xa, y, zb + i * M.RISER, xb, min(y + M.TREAD, yb), zb + (i + 1) * M.RISER - 140, "stair")
        F += box(xa, st["land"][0], M.LANDING_Z - 150, xb, st["land"][1], M.LANDING_Z, "stair")
        F += box(xa, st["bordes"][0], M.FFL2 - 150, xb, st["bordes"][1], M.FFL2, "stair")
    return F


def normal(p):
    (ax, ay, az), (bx, by, bz), (cx, cy, cz) = p[0], p[1], p[2]
    ux, uy, uz = bx - ax, by - ay, bz - az
    vx, vy, vz = cx - ax, cy - ay, cz - az
    n = (uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx)
    m = math.sqrt(sum(c * c for c in n)) or 1
    return tuple(c / m for c in n)


# ------------------------------------------------------------------ exports
def write_obj(path: Path):
    F = faces()
    with open(path, "w") as f:
        f.write("# Gudang 2 PKS massing, units mm, Z up\n")
        n = 0
        for pts, kind in F:
            f.write(f"g {kind}\n")
            for x, y, z in pts:
                f.write(f"v {x:.0f} {y:.0f} {z:.0f}\n")
            f.write("f " + " ".join(str(n + i + 1) for i in range(len(pts))) + "\n")
            n += len(pts)


COLORS = {"col": (0.75, 0.75, 0.75), "slab": (0.7, 0.7, 0.7), "wall": (0.95, 0.94, 0.9),
          "roof": (0.55, 0.6, 0.65), "stair": (0.35, 0.35, 0.38), "open": (0.25, 0.4, 0.55)}


def write_dae(path: Path):
    """Minimal COLLADA 1.4 (metres), one geometry per material kind."""
    F = faces()
    kinds = sorted({k for _, k in F})
    mats, geos, nodes = [], [], []
    for k in kinds:
        r, g, b = COLORS[k]
        mats.append(f'<effect id="fx-{k}"><profile_COMMON><technique sid="c"><lambert><diffuse>'
                    f'<color>{r} {g} {b} 1</color></diffuse></lambert></technique></profile_COMMON></effect>')
        pos, polys, vc = [], [], []
        n = 0
        for pts, kk in F:
            if kk != k:
                continue
            for x, y, z in pts:
                pos += [x / 1000, y / 1000, z / 1000]
            vc.append(str(len(pts)))
            polys += [str(n + i) for i in range(len(pts))]
            n += len(pts)
        geos.append(
            f'<geometry id="g-{k}"><mesh><source id="g-{k}-p"><float_array id="g-{k}-a" count="{len(pos)}">'
            + " ".join(f"{c:.3f}" for c in pos)
            + f'</float_array><technique_common><accessor source="#g-{k}-a" count="{n}" stride="3">'
            '<param name="X" type="float"/><param name="Y" type="float"/><param name="Z" type="float"/>'
            f'</accessor></technique_common></source><vertices id="g-{k}-v"><input semantic="POSITION" '
            f'source="#g-{k}-p"/></vertices><polylist material="m" count="{len(vc)}"><input semantic="VERTEX" '
            f'source="#g-{k}-v" offset="0"/><vcount>{" ".join(vc)}</vcount><p>{" ".join(polys)}</p></polylist>'
            '</mesh></geometry>')
        nodes.append(f'<node id="n-{k}" name="{k}"><instance_geometry url="#g-{k}"><bind_material>'
                     f'<technique_common><instance_material symbol="m" target="#mat-{k}"/></technique_common>'
                     '</bind_material></instance_geometry></node>')
    xml = ('<?xml version="1.0" encoding="utf-8"?>\n<COLLADA xmlns="http://www.collada.org/2005/11/COLLADASchema" '
           'version="1.4.1"><asset><unit name="meter" meter="1"/><up_axis>Z_UP</up_axis></asset>'
           '<library_effects>' + "".join(mats) + '</library_effects><library_materials>'
           + "".join(f'<material id="mat-{k}"><instance_effect url="#fx-{k}"/></material>' for k in kinds)
           + '</library_materials><library_geometries>' + "".join(geos) + '</library_geometries>'
           '<library_visual_scenes><visual_scene id="s">' + "".join(nodes) + '</visual_scene>'
           '</library_visual_scenes><scene><instance_visual_scene url="#s"/></scene></COLLADA>')
    path.write_text(xml)


def write_dxf3d(path: Path):
    import ezdxf
    doc = ezdxf.new("R2018")
    doc.units = ezdxf.units.MM
    msp = doc.modelspace()
    aci = {"col": 8, "slab": 8, "wall": 7, "roof": 5, "stair": 1, "open": 4}
    for k in aci:
        doc.layers.add(f"A-3D-{k.upper()}", color=aci[k])
    for pts, k in faces():
        lay = f"A-3D-{k.upper()}"
        if len(pts) <= 4:
            q = list(pts) + [pts[-1]] * (4 - len(pts))
            msp.add_3dface(q, dxfattribs={"layer": lay})
        else:
            for i in range(1, len(pts) - 1):
                msp.add_3dface([pts[0], pts[i], pts[i + 1], pts[i + 1]], dxfattribs={"layer": lay})
    doc.saveas(path)
