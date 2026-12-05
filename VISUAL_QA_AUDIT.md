# VISUAL QA AUDIT — PKS2-SET-REV00 (26 sheets)

Build `B-20261205T173822Z-47c62a` (commit `765b6e21d6`) · QA run `QA-20261205T174201-d759c9` (commit `0bbf0f1c59`; between the two
commits only `icsqa/` gate reporting changed, so the drawing outputs are unchanged; the hash link is checked: **PASS (files under test are the build's outputs)**).
Evidence: `output/qa/` (report, JSON, `previews/` 26 full sheets @100 dpi, `tiles/` 156 zoom tiles @200 dpi, `EVIDENCE_MANIFEST.json`),
before/after: `docs/audit/2026-12-05/`.

> PASS ≠ engineering approval. IFC needs authorised human technical approval (HUM-001..004). Release: **BLOCKED**.

## Method

1. Automated, on the plotted PDF and the DXF: VIS-001..006, HVA-001..008, TXT/DIM/LAY/GEO rules (55/62 checks executed).
2. Renderer cross-check: the PDF rendered with pdf.js (Playwright/Chromium) vs PyMuPDF → 0 differing 5 mm cells on 26 pages
   (no renderer-dependent missing text/lines).
3. Personal inspection: every sheet of build `dac7435` was read page by page at zoom (pj00–pj25). For this build every sheet was
   diffed against that reviewed build at high sensitivity; the 4 sheets that changed were inspected at 200–300 dpi.
4. OCR (tesseract 5.3.4) reads the printed drawing number on all 26 sheets (VIS-004 PASS after homoglyph normalisation S/5, Z/2, B/8).

## Per-sheet result

| Sheet | CRIT | HIGH | MED | LOW | Auto | Personal visual check | Human sign-off |
|---|---:|---:|---:|---:|---|---|---|
| PKS2-G-001 | 0 | 0 | 0 | 0 | PASS | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-101 | 0 | 0 | 0 | 6 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-102 | 0 | 0 | 0 | 19 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-103 | 0 | 0 | 0 | 12 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-104 | 0 | 0 | 0 | 4 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-105 | 0 | 0 | 0 | 4 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-201 | 0 | 0 | 0 | 13 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-202 | 0 | 0 | 0 | 15 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-203 | 0 | 0 | 0 | 17 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-204 | 0 | 0 | 0 | 20 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-301 | 0 | 0 | 0 | 32 | PASS, LOW open | changed, zoom-inspected | MANUAL_REVIEW |
| PKS2-A-302 | 0 | 0 | 0 | 38 | PASS, LOW open | changed, zoom-inspected | MANUAL_REVIEW |
| PKS2-A-401 | 0 | 0 | 0 | 9 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-501 | 0 | 0 | 0 | 12 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-A-502 | 0 | 0 | 0 | 25 | PASS, LOW open | changed, zoom-inspected | MANUAL_REVIEW |
| PKS2-A-601 | 0 | 0 | 0 | 5 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-S-101 | 0 | 0 | 0 | 4 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-S-102 | 0 | 0 | 0 | 6 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-S-103 | 0 | 0 | 0 | 39 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-S-501 | 0 | 0 | 0 | 4 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-S-502 | 0 | 0 | 0 | 12 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-S-503 | 0 | 0 | 0 | 12 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-S-504 | 0 | 0 | 0 | 19 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-ME-101 | 0 | 0 | 0 | 2 | PASS, LOW open | changed, zoom-inspected | MANUAL_REVIEW |
| PKS2-ME-102 | 0 | 0 | 0 | 0 | PASS | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |
| PKS2-ME-501 | 0 | 0 | 0 | 6 | PASS, LOW open | pixel-identical to the fully reviewed build (<245 grey, 8 px/20 px cell) | MANUAL_REVIEW |

LOW findings are DIM-002 (74, dimension point not on a construction point within tolerance), GEO-002 (252, collinear partial
overlaps), GEO-003 (9, zero-length polyline segments), LAY-004 (3, non-ByLayer property) — listed with coordinates in the report.

## Defects fixed in this audit (visual)

| Sheet | Defect | Fix | Evidence |
|---|---|---|---|
| ME-101 | cable-tray centre line through smoke detectors and floor outlets (x=8600) | tray at x=9100: 320 mm from SD/outlet, 333 mm from lamp ends | `docs/audit/2026-12-05/ME-101_cable_tray_before_after.png` |
| A-301, A-302, A-502, others | 57 duplicate segment groups (GEO-001 MEDIUM; e.g. dashed + solid column edge below grade) | 42 polylines exploded, 92 duplicate/zero LINEs removed on the generated copy (logged in BUILD_MANIFEST) | `docs/audit/2026-12-05/A-301_duplicate_geometry_before_after.png` |
| all | 0.05 mm strokes in the PDF (below ISO 128 minimum, near-invisible on print) | plot minimum 0.13 mm; new rule VIS-006 measures widths in the PDF | VIS-006 PASS, `CAD_QA_RESULT.json` |
| A-101 | section mark A touching grid bubble B (previous batch) | mark moved to x=-3500 | sheet preview `output/qa/previews/02_PKS2-A-101.png` |

## Residual visual observations (not automated findings; recorded honestly)

| Sheet | Observation | Severity (judgement) |
|---|---|---|
| A-301 | leader notes "Sloof tarik S2", "Lantai kerja 5 cm" sit on the earth hatch (masked, legible) | LOW |
| A-501 | "Base plate + angkur…" text close to the first stair stringer line | LOW |
| S-502 | "Lantai kerja 5 cm" text ends at the earth-hatch edge | LOW |
| ME-101 | grid lines 2/3 pass through the floor-outlet symbols at x=5733/11467 (outlets sit on the column lines) | LOW |
| A-601 | simplified massing; stair shown schematically | INFO |

Attempted fixes for A-501/S-502 label positions were overridden by the declutter pass (labels unchanged); left as LOW.

## Not possible / not checked

- Native AutoCAD/BricsCAD plot, CTB/STB, SHX font substitution: no CAD application in the container → **NOT_CHECKED**.
  DWG is produced by cadcraft-cli and not visually verified in a native viewer.
- AI-001/002 (AI drawing review JSON): not supplied → NOT_CHECKED. HUM-001..004, CRD-002 → MANUAL_REVIEW.
- PDF has no text layer (text is vector paths) → text content is verified by ink presence (VIS-005) and OCR only for the
  drawing number; full OCR of all annotation text was not run.
