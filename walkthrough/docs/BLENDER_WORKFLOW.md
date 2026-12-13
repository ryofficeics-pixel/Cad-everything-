# Blender workflow
Headless `bpy`. Coordinates: m, x=plan right, y=plan up (plan top edge y=0), z up, L1 FFL=0, L2 FFL=+4.00. Walls follow roof plane via profile extrusion; openings by exact boolean. Materials: Principled BSDF, procedural Sky. Lights: hall area lights (ASUMSI). Edit `.blend` directly or change `plan.json` and rebuild.
Camera: `SHOTS` list in `render_walkthrough.py`; each frame checked with BVH (inside-solid vote, clearance ≥ 0.30 m). Result: `out/camera_validation.json`.
