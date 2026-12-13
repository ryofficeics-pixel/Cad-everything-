"""Step 4: camera paths (validated vs geometry) -> stills / frames -> MP4 (ffmpeg).
usage: render_walkthrough.py stills|frames|check [res_x res_y samples frames_per_shot]"""
import bpy, sys, math, json, pathlib
from mathutils import Vector
from mathutils.bvhtree import BVHTree
root = pathlib.Path(__file__).resolve().parent.parent
mode = sys.argv[1]; RX, RY, SAMP, NF = (int(a) for a in sys.argv[2:6]) if len(sys.argv) > 5 else (640, 360, 16, 14)
bpy.ops.wm.open_mainfile(filepath=str(root/"out"/"gudang2_pks.blend")); sc = bpy.context.scene
FFL = 4.0; EYE = 1.6
# shots: (name, [(cam_pos,target) start], [(cam_pos,target) end], focal_mm). Spaces map to what exists in the PDF.
SHOTS = [
 ("01_front_exterior",  ((-14,-38,6.5),(8,-8,5.5)),  ((-6,-40,5.5),(9,-8,5.5)), 24),
 ("02_approach_west_stair", ((-7,-23,1.7),(-0.5,-12,2.5)), ((-3.5,-16,1.7),(-0.5,-8,3.2)), 22),
 ("03_stair_climb",     ((-0.5,-12.4,2.0),(-0.5,-8,3.6)), ((-0.5,-3.5,FFL+EYE),(-0.5,-0.5,FFL+1.5)), 20),
 ("04_hall_wide",       ((0.9,-4.8,FFL+EYE),(9,-6,FFL+2.5)), ((2.2,-4.8,FFL+EYE),(12,-7,FFL+2.5)), 18),
 ("05_hall_to_rooms",   ((10,-3,FFL+EYE),(4.5,-14,FFL+1.3)), ((6,-11,FFL+EYE),(2.25,-16,FFL+1.3)), 20),
 ("06_ruang1_interior", ((2.25,-14.4,FFL+EYE),(2.25,-17.8,FFL+1.3)), ((2.25,-15.4,FFL+EYE),(3.9,-17.6,FFL+1.3)), 18),
 ("07_ruang2_interior", ((8.6,-14.4,FFL+EYE),(8.6,-18.8,FFL+1.3)), ((8.6,-15.6,FFL+EYE),(7.6,-18.7,FFL+1.3)), 18),
 ("08_parking_ground",  ((16.5,-7.6,1.6),(6,-7.6,1.2)), ((11,-7.6,1.6),(2.5,-8.2,1.2)), 20),
 ("09_rear_east_garden",((30,10,5.5),(17.5,-5,4.5)), ((30,-8,5.5),(17.5,-8,4.5)), 24),
 ("10_final_exterior",  ((-22,-34,14),(8,-8,6)), ((24,-36,15),(8,-8,6)), 28),
]
cam = bpy.data.cameras.new("Cam"); co = bpy.data.objects.new("Cam", cam); sc.collection.objects.link(co); sc.camera = co
cam.sensor_width = 36
# BVH of all geometry (exclude site grass, lights)
dg = bpy.context.evaluated_depsgraph_get(); vs, ps = [], []
for o in sc.objects:
    if o.type == "MESH" and o.name != "Site" and not o.name.startswith("Car") or (o.type == "MESH" and o.name.startswith("Car")):
        if o.name == "Site": continue
        M = o.matrix_world; b = len(vs); vs += [M @ v.co for v in o.data.vertices]; ps += [tuple(b+i for i in p.vertices) for p in o.data.polygons]
bvh = BVHTree.FromPolygons(vs, ps)
def smooth(t): return t*t*(3-2*t)
def pose(shot, t):
    (p0, g0), (p1, g1) = shot[1], shot[2]; t = smooth(t)
    return Vector(p0).lerp(Vector(p1), t), Vector(g0).lerp(Vector(g1), t)
def inside(p):
    votes = 0
    for d in (Vector((0,0,1)), Vector((1,0.01,0.02)), Vector((0.01,1,0.02)), Vector((-1,0.01,0.03))):
        n, c = 0, p
        for _ in range(60):
            h = bvh.ray_cast(c, d.normalized(), 200)
            if h[0] is None: break
            n += 1; c = h[0] + d.normalized()*1e-4
        votes += n % 2
    return votes >= 3
def validate():
    bad = []
    for shot in SHOTS:
        for k in range(NF if mode != "check" else 40):
            t = k/max(1, (NF if mode != "check" else 40)-1); p, g = pose(shot, t)
            near = bvh.find_nearest(p); dist = near[3] if near[0] is not None else 99
            if inside(p) and p.z > 0.1: bad.append((shot[0], k, "inside solid", tuple(round(c, 2) for c in p)))
            elif dist < 0.30: bad.append((shot[0], k, f"clearance {dist:.2f} m", tuple(round(c, 2) for c in p)))
    return bad
bad = validate()
(root/"out"/"camera_validation.json").write_text(json.dumps({"violations": bad, "shots": [s[0] for s in SHOTS]}, indent=1))
print("CAMERA VIOLATIONS:", len(bad)); [print(" ", b) for b in bad[:15]]
if mode == "check": sys.exit(0)
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6; sc.cycles.use_adaptive_sampling = True
sc.render.resolution_x, sc.render.resolution_y = RX, RY; sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "AgX"; sc.view_settings.exposure = -0.8; sc.render.image_settings.file_format = "PNG"
for L in [o for o in sc.objects if o.type == "LIGHT" and o.name.startswith(("Hall", "LightR"))]: pass
only = sys.argv[6].split(",") if len(sys.argv) > 6 else None
outd = root/"out"/("renders" if mode == "stills" else "frames"); outd.mkdir(exist_ok=True)
for shot in SHOTS:
    if only and shot[0][:2] not in only: continue
    cam.lens = shot[3]
    for k in (([0.5]) if mode == "stills" else [i/(NF-1) for i in range(NF)]):
        p, g = pose(shot, k); co.location = p; co.rotation_euler = (g-p).to_track_quat("-Z", "Y").to_euler()
        fn = outd/(f"{shot[0]}.png" if mode == "stills" else f"{shot[0]}_{int(round(k*(NF-1))):03d}.png")
        sc.render.filepath = str(fn); bpy.ops.render.render(write_still=True); print("rendered", fn.name, flush=True)
