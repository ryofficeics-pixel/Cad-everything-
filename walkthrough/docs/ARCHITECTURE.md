# Architecture
- `extract_pdf.py`: PyMuPDF words/vectors → `out/extracted.json`; validates `plan.json` dimension chains against PDF numbers → `out/dimension_validation.md`.
- `plan.json`: single source of truth (dims from PDF; `assumptions` + `open_items` explicit). Human confirms before 3D.
- `build_model.py`: bpy headless (no GUI, no MCP) → `gudang2_pks.blend`, `.glb`.
- `render_walkthrough.py`: shot list, BVH clearance/inside checks, Cycles CPU render, frames → ffmpeg.
- Optional AI polish: Higgsfield CLI, image/video-to-video on Blender frames only (see HIGGSFIELD_SEEDANCE.md).
Local-only except Higgsfield.
