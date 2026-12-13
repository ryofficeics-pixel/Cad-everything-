# Installation (verified in this container)
- `pip install bpy pymupdf opencv-python-headless` (bpy 5.3.1 = Blender as module; GPL-3.0).
- `ffmpeg` present. Python 3.13.
- `npm install -g @higgsfield/cli` (v1.2.2, MIT) — installed.
- NOT done: `higgsfield auth login` (interactive OAuth, needs you) and `npx skills add higgsfield-ai/skills` (skipped until auth/approval; review skill content first).
- No GPU here: Cycles CPU, low samples. On a GPU machine raise samples/resolution.
