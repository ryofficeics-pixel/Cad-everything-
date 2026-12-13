# PDF → 3D → Walkthrough
Pipeline: `input/*.pdf` → `plan.json` (confirmed dims) → Blender (`bpy`) model → validated camera paths → renders → MP4.

```
pip install bpy pymupdf opencv-python-headless
python3 -I pipeline/extract_pdf.py                       # extraction + dimension validation report
python3 -I pipeline/build_model.py                       # .blend + .glb
python3 -I pipeline/render_walkthrough.py check          # camera vs geometry
python3 -I pipeline/render_walkthrough.py stills 1280 720 64 14
python3 -I pipeline/render_walkthrough.py frames 640 360 20 14 && ffmpeg ... out/walkthrough_preview_blender.mp4
```
Prototype project: GUDANG 2 PKS (`DENAH_PKS_2.pdf`, 3 sheets: L1, L2, roof). Outputs in `out/`.
Status: see `docs/QUALITY_CONTROL.md` (assumptions/limits) and `docs/ROADMAP.md`.
