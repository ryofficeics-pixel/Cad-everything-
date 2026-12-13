"""Step 2: build 3D model in Blender (bpy) from plan.json. Outputs .blend + .glb."""
import bpy, bmesh, json, math, pathlib, random
from mathutils import Vector
root = pathlib.Path(__file__).resolve().parent.parent
P = json.loads((root/"plan.json").read_text())
A = P["assumptions"]; EAVE = 9.0; COL = 0.30; WALL = 0.15; SLAB = 0.20; FFL = P["hall"]["ffl"]
W, D = P["hall"]["w"], P["hall"]["d"]
R = P["roof"]; tl, tr = math.tan(math.radians(R["slope_l_deg"])), math.tan(math.radians(R["slope_r_deg"]))
RIDGE = EAVE + (R["x_ridge"]-R["x_left"])*tl
def zroof(x): return EAVE+(x-R["x_left"])*tl if x <= R["x_ridge"] else RIDGE-(x-R["x_ridge"])*tr

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(name, rgb, rough=0.6, metal=0.0, alpha=1.0, trans=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if trans: b.inputs["Transmission Weight"].default_value = trans; b.inputs["IOR"].default_value = 1.45
    if alpha < 1: b.inputs["Alpha"].default_value = alpha
    return m
M = {"conc": mat("Concrete", (.55,.55,.53), .8), "wall": mat("Cladding", (.68,.67,.64), .55), "roof": mat("RoofSheet", (.22,.26,.30), .35, .7),
     "glass": mat("RoofTranslucent", (.8,.9,.95), .1, 0, 0.5, 1.0), "grass": mat("Grass", (.07,.18,.05), 1), "asph": mat("Asphalt", (.08,.08,.09), .9),
     "steel": mat("Steel", (.15,.15,.17), .4, .9), "floor": mat("FloorPolishedConc", (.62,.62,.6), .3), "door": mat("Door", (.35,.22,.12), .5),
     "trunk": mat("Trunk", (.25,.15,.08), 1), "leaf": mat("Leaf", (.08,.3,.1), .8)}
car_cols = [(.7,.7,.72),(.05,.05,.06),(.5,.08,.08),(.1,.2,.45)]
for i, c in enumerate(car_cols): M[f"car{i}"] = mat(f"Car{i}", c, .25, .6)
ALL = []
def box(name, x0, x1, y0, y1, z0, z1, m="conc"):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1))
    bpy.ops.mesh.primitive_cube_add(); o = bpy.context.active_object; o.name = name
    o.location = ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2); o.scale = ((x1-x0)/2, (y1-y0)/2, (z1-z0)/2)
    bpy.ops.object.transform_apply(scale=True, location=False); o.data.materials.append(M[m]); ALL.append(o); return o
def poly_prism(name, pts, z0, z1, m):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [bm.verts.new((x, y, z0)) for x, y in pts]; f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f]); 
    for v in [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]: v.co.z = z1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(M[m]); ALL.append(o); return o
def profile_wall(name, along, c, a0, a1, z0, thick, cuts=()):
    """wall on line (along='x': y=c, spans x a0..a1 ; 'y': x=c spans y a0..a1), top follows roof plane."""
    xs = [a0, a1] if along == "y" else sorted({a0, a1, R["x_ridge"]} & set([a0,a1,R["x_ridge"]]) if a0 < R["x_ridge"] < a1 else [a0, a1])
    if along == "x" and a0 < R["x_ridge"] < a1: xs = [a0, R["x_ridge"], a1]
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    if along == "x":
        prof = [(x, z0) for x in (a0, a1)] + [(x, zroof(x)) for x in reversed(xs)]
        bv = [bm.verts.new((x, c-thick/2, z)) for x, z in prof]; f = bm.faces.new(bv)
        r = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "y", c+thick/2) for v in r["geom"] if isinstance(v, bmesh.types.BMVert)]
    else:
        zt = zroof(c)
        bv = [bm.verts.new((c-thick/2, y, z)) for y, z in [(a0, z0), (a1, z0), (a1, zt), (a0, zt)]]; f = bm.faces.new(bv)
        r = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "x", c+thick/2) for v in r["geom"] if isinstance(v, bmesh.types.BMVert)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(M["wall"]); ALL.append(o)
    for i, (p0, p1, zz0, zz1) in enumerate(cuts):
        cu = box(f"cut{i}", *( (p0, p1, c-1, c+1) if along == "x" else (c-1, c+1, p0, p1)), zz0, zz1)
        m = o.modifiers.new("b", "BOOLEAN"); m.object = cu; m.operation = "DIFFERENCE"; m.solver = "EXACT"
        bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="b"); ALL.remove(cu); bpy.data.objects.remove(cu)
    return o
def door(name, x0, x1, y0, y1, z):  # visible door leaf (closed-open: ajar leaf) 
    box(name, x0, x1, y0, y1, z, z+2.1, "door")

# ground + site
box("Site", -40, 50, -50, 30, -0.3, -0.02, "grass")
poly_prism("GroundSlab", [(0,0),(W,0),(W,-D)]+[tuple(p) for p in reversed(P["ground_ext"][2:])]+[(0,-D)], -0.02, 0.05, "asph")
# columns at grid
for gx in P["grid_x"]:
    for gy in P["grid_y"]: box(f"Col_{gx}_{gy}", gx-COL/2, gx+COL/2, gy-COL/2, gy+COL/2, 0, zroof(gx)-0.05, "conc")
# L2 slab (hall) with void opening handled as separate slabs
box("SlabHall", 0, W, 0, -D, FFL-SLAB, FFL, "floor")
# walls
sl_w = P["stairs"]["west"]; sl_e = P["stairs"]["east"]
dw = [(-4.4, -5.3)]; de = [(-0.3, -1.2)]
profile_wall("WallN", "x", 0, 0, W, FFL, WALL)
def ywall(name, c, cutsy):
    return profile_wall(name, "y", c, -D, 0, FFL, WALL, cuts=[(a, b, FFL, FFL+2.1) for a, b in cutsy])
ywall("WallW", 0, [(-5.3, -4.4)]); ywall("WallE", W, [(-1.2, -0.3)])
r1, r2 = P["ruang1"], P["ruang2"]
mid1, mid2 = (r1["x0"]+r1["x1"])/2, (r2["x0"]+r2["x1"])/2
profile_wall("WallS", "x", -D, 0, W, FFL, WALL, cuts=[(mid1-.45, mid1+.45, FFL, FFL+2.1), (mid2-.45, mid2+.45, FFL, FFL+2.1)])
# rooms (L2): box shell, ceiling 2.8
RH = 2.8
def room(n, x0, x1, d):
    box(n+"_slab", x0, x1, -D, -D-d, FFL-SLAB, FFL, "floor")
    for nm, a in (("S", (x0, x1, -D-d-WALL/2, -D-d+WALL/2)), ("W", (x0-WALL/2, x0+WALL/2, -D, -D-d)), ("E", (x1-WALL/2, x1+WALL/2, -D, -D-d))):
        box(f"{n}_{nm}", *a, FFL, FFL+RH, "wall")
    box(n+"_ceil", x0, x1, -D, -D-d, FFL+RH, FFL+RH+0.1, "wall")
room("Ruang1", r1["x0"], r1["x1"], r1["d"]); room("Ruang2", r2["x0"], r2["x1"], r2["d"])
# void box rim (railing), spans x 5.8..7.2: low parapet, open floor
v = P["void"]; box("VoidFloorEdge", v["x0"], v["x1"], -D, -D-v["d"], FFL-SLAB, FFL-SLAB+0.0001, "steel") if False else None
for nm, a in (("Rail1", (v["x0"], v["x1"], -D-v["d"]-0.02, -D-v["d"]+0.02)), ("Rail2", (v["x0"]-.02, v["x0"]+.02, -D, -D-v["d"])), ("Rail3", (v["x1"]-.02, v["x1"]+.02, -D, -D-v["d"]))):
    box(nm, *a, FFL, FFL+1.0, "steel")
# roof sheets (two planes, 0.08 thick) 
def roof_plane(name, xa, xb, m):
    za, zb = zroof(xa), zroof(xb); y0, y1 = R["y_s"], R["y_n"]
    pts = [(xa, y0, za), (xb, y0, zb), (xb, y1, zb), (xa, y1, za)]
    me = bpy.data.meshes.new(name); bm = bmesh.new(); f = bm.faces.new([bm.verts.new(p) for p in pts])
    r = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "z", v.co.z+0.08) for v in r["geom"] if isinstance(v, bmesh.types.BMVert)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(M[m]); ALL.append(o)
roof_plane("RoofL", R["x_left"], R["x_ridge"], "roof"); roof_plane("RoofR", R["x_ridge"], R["x_right"], "roof")
# stairs
def stair(side, s):
    x0 = s["x"]; x1 = x0+1.0; sgn = 1
    ys = 0.0; box(f"{side}_walk", x0, x1, 0, -s["walk"], FFL-SLAB, FFL, "conc")
    y = -s["walk"]; top = FFL; n = 12; run = s["flights"][0]/n; rise = 2.0/n
    for fl in range(2):
        for i in range(n):
            z = top-(i+1)*rise; box(f"{side}_st{fl}_{i}", x0, x1, y-i*run, y-(i+1)*run, z, z+0.08+rise*0.0+0.0, "conc") if False else box(f"{side}_st{fl}_{i}", x0, x1, y-i*run, y-(i+1)*run, z-0.15, z+0.0001+ rise*0, "conc")
        y -= s["flights"][fl]; top -= 2.0
        if fl == 0: box(f"{side}_land", x0, x1, y, y-s["landing"], top-0.2, top, "conc"); y -= s["landing"]
    for py in (-s["walk"], -s["walk"]-sum(s["flights"][:1])-0.0, -s["walk"]-3.3-1.0):
        pass
    # posts under walkway end & landing
    for px in (x0+0.1, x1-0.1):
        box(f"{side}_postW{px}", px-.05, px+.05, -s["walk"]+.1, -s["walk"]+.2, 0, FFL-SLAB, "steel")
        ly = -s["walk"]-3.3-0.5
        box(f"{side}_postL{px}", px-.05, px+.05, ly-.05, ly+.05, 0, 2.0-0.2, "steel")
    # handrail on outer side
    xr = x0+0.03 if side == "W" else x1-0.03
    box(f"{side}_rail", xr-.02, xr+.02, 0, -(s["walk"]+6.6+1.0), FFL+0.9, FFL+0.95, "steel") if False else None
stair("W", sl_w); stair("E", sl_e)
# cars: simple body+cabin, long axis along y
random.seed(3)
for i, (cx, cy) in enumerate(P["cars_xy"]):
    m = f"car{i%4}"
    box(f"Car{i}_body", cx-.95, cx+.95, cy-2.3, cy+2.3, .25, .9, m); box(f"Car{i}_cab", cx-.8, cx+.8, cy-1.0, cy+1.1, .9, 1.45, m)
    box(f"Car{i}_glass", cx-.78, cx+.78, cy-.95, cy+1.05, .95, 1.4, "glass")
# trees (decor, ASUMSI)
for tx, ty in [(-8,6),(-6,-12),(24,5),(23,-14),(4,-27),(14,-26),(-10,-24),(10,12),(26,-24)]:
    h = random.uniform(5, 8)
    box(f"Trunk{tx}{ty}", tx-.2, tx+.2, ty-.2, ty+.2, 0, h*.45, "trunk")
    bpy.ops.mesh.primitive_ico_sphere_add(radius=h*.32, location=(tx, ty, h*.7), subdivisions=3); o = bpy.context.active_object; o.scale.z = 1.2
    o.data.materials.append(M["leaf"]); ALL.append(o)
# lights (interior fixtures; ASUMSI) 
for i, lx in enumerate((3, 8.6, 14)):
    for j, ly in enumerate((-3, -7.5, -12)):
        bpy.ops.object.light_add(type="AREA", location=(lx, ly, zroof(lx)-0.4)); L = bpy.context.active_object
        L.data.energy = 350; L.data.size = 1.2; L.data.color = (1, .95, .88); L.name = f"HallLight{i}{j}"
for nm, (x0, x1, d) in {"R1": (r1["x0"], r1["x1"], r1["d"]), "R2": (r2["x0"], r2["x1"], r2["d"])}.items():
    bpy.ops.object.light_add(type="AREA", location=((x0+x1)/2, -D-d/2, FFL+RH-0.1)); L = bpy.context.active_object
    L.data.energy = 120; L.data.size = 0.8; L.rotation_euler = (math.pi, 0, 0); L.name = "Light"+nm
# sun + sky
bpy.ops.object.light_add(type="SUN", location=(0, 0, 30)); S = bpy.context.active_object; S.data.energy = 2.5; S.rotation_euler = (math.radians(50), 0, math.radians(35)); S.name = "Sun"
w = bpy.data.worlds.new("Sky"); w.use_nodes = True; sc.world = w; n = w.node_tree.nodes
sk = n.new("ShaderNodeTexSky"); sk.sky_type = "MULTIPLE_SCATTERING"; sk.sun_elevation = math.radians(40); sk.sun_rotation = math.radians(35)
w.node_tree.links.new(sk.outputs[0], n["Background"].inputs[0])
# export
for o in ALL: o.select_set(False)
out = root/"out"
bpy.ops.wm.save_as_mainfile(filepath=str(out/"gudang2_pks.blend"))
bpy.ops.export_scene.gltf(filepath=str(out/"gudang2_pks.glb"), export_format="GLB", use_selection=False)
print("OK objects:", len(ALL), "ridge z", round(RIDGE, 2))
