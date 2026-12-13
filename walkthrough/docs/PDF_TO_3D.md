# PDF → 3D
1. Extract text/numbers/vector count (PyMuPDF). Scale from title block (1:150).
2. Read plan geometry (human+Claude from raster/vector), write `plan.json` — never invent; unknowns go to `assumptions`/`open_items`.
3. Validate: dimension chains sum to stated totals; each number must exist in PDF text; roof slope lengths/rise cross-checked (15°/20° ↔ 10970/8295 ✓, rises equal ✓).
4. Confirm open items with the user, then build.
Auto vector→wall detection (OpenCV/Hough) is NOT implemented yet; plan.json is hand-compiled per project (roadmap).
