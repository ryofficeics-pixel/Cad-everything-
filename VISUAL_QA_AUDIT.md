# VISUAL QA AUDIT — PKS2-SET-REV00 (26 sheets)

Build `B-20261205T182501Z-78992c` (commit `88d76190`, source clean) · QA run `QA-20261205T182707-43e262` (commit `e7142b66`; only the gate's
discipline parsing changed in between; build link **PASS**, source drift **none**, signer registry **COMMITTED**).
Evidence: `output/qa/` (report, JSON, `previews/`, `tiles/`, `EVIDENCE_MANIFEST.json`; `python -m icsqa.verify_evidence output/qa`
→ EVIDENCE OK), before/after: `docs/audit/2026-12-05/`.

> PASS ≠ engineering approval. Release (IFA): **BLOCKED** (HUM-002, HUM-004). IFC: **BLOCKED** (9 blockers, AUDIT_FULL §6).

## Method

1. Automated on DXF + plotted PDF: 58/67 checks executed (deterministic 51/52, visual 7/7,
   native 0/1 NOT_CHECKED, AI 0/2 NOT_CHECKED, human 0/5 MANUAL_REVIEW).
2. Independent renderer: VIS-007 poppler `pdftoppm` vs MuPDF → 0 differing cells on 26 pages (earlier also pdf.js).
3. Personal inspection: all 26 sheets read at zoom on build `dac7435`; this build diffed page by page against reviewed build
   `004800e` (<245 grey); every changed page inspected (diff crops; A-101, A-103, A-301, A-502 zoomed).
4. OCR (tesseract 5.3.4) reads the drawing number on all 26 sheets (VIS-004 PASS).
5. Font: TXT-006 confirms `arial.ttf` renders with metric-compatible Liberation Sans, locally and in CI (CI first substituted
   DejaVu Sans; TXT-006 caught it; fixed by `tools/fonts.sh`).

## Per-sheet result

| Sheet | CRIT | HIGH | MED | LOW | Auto | Personal visual check | Human sign-off |
|---|---:|---:|---:|---:|---|---|---|
| PKS2-G-001 | 0 | 0 | 0 | 0 | PASS | pixel-identical to reviewed build `004800e` | MANUAL_REVIEW |
| PKS2-A-101 | 0 | 0 | 0 | 6 | PASS, LOW open | changed (1721 px), zoom-inspected 100–250 dpi | MANUAL_REVIEW |
| PKS2-A-102 | 0 | 0 | 0 | 19 | PASS, LOW open | changed (1705 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-A-103 | 0 | 0 | 0 | 11 | PASS, LOW open | changed (1545 px), zoom-inspected 100–250 dpi | MANUAL_REVIEW |
| PKS2-A-104 | 0 | 0 | 0 | 4 | PASS, LOW open | changed (9 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-A-105 | 0 | 0 | 0 | 4 | PASS, LOW open | changed (11 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-A-201 | 0 | 0 | 0 | 13 | PASS, LOW open | pixel-identical to reviewed build `004800e` | MANUAL_REVIEW |
| PKS2-A-202 | 0 | 0 | 0 | 16 | PASS, LOW open | pixel-identical to reviewed build `004800e` | MANUAL_REVIEW |
| PKS2-A-203 | 0 | 0 | 0 | 17 | PASS, LOW open | pixel-identical to reviewed build `004800e` | MANUAL_REVIEW |
| PKS2-A-204 | 0 | 0 | 0 | 20 | PASS, LOW open | changed (1 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-A-301 | 0 | 0 | 0 | 32 | PASS, LOW open | changed (1704 px), zoom-inspected 100–250 dpi | MANUAL_REVIEW |
| PKS2-A-302 | 0 | 0 | 0 | 38 | PASS, LOW open | changed (127 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-A-401 | 0 | 0 | 0 | 9 | PASS, LOW open | changed (45 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-A-501 | 0 | 0 | 0 | 12 | PASS, LOW open | changed (18 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-A-502 | 0 | 0 | 0 | 25 | PASS, LOW open | changed (251 px), zoom-inspected 100–250 dpi | MANUAL_REVIEW |
| PKS2-A-601 | 0 | 0 | 0 | 5 | PASS, LOW open | pixel-identical to reviewed build `004800e` | MANUAL_REVIEW |
| PKS2-S-101 | 0 | 0 | 0 | 4 | PASS, LOW open | pixel-identical to reviewed build `004800e` | MANUAL_REVIEW |
| PKS2-S-102 | 0 | 0 | 0 | 6 | PASS, LOW open | pixel-identical to reviewed build `004800e` | MANUAL_REVIEW |
| PKS2-S-103 | 0 | 0 | 0 | 39 | PASS, LOW open | pixel-identical to reviewed build `004800e` | MANUAL_REVIEW |
| PKS2-S-501 | 0 | 0 | 0 | 4 | PASS, LOW open | changed (106 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-S-502 | 0 | 0 | 0 | 12 | PASS, LOW open | changed (153 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-S-503 | 0 | 0 | 0 | 12 | PASS, LOW open | changed (1 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-S-504 | 0 | 0 | 0 | 19 | PASS, LOW open | changed (29 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-ME-101 | 0 | 0 | 0 | 2 | PASS, LOW open | changed (6 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| PKS2-ME-102 | 0 | 0 | 0 | 0 | PASS | pixel-identical to reviewed build `004800e` | MANUAL_REVIEW |
| PKS2-ME-501 | 0 | 0 | 0 | 6 | PASS, LOW open | changed (23 px: hatch dots / restored overlaps / label shift), diff crop inspected | MANUAL_REVIEW |
| (model space, outside every viewport) | 0 | 0 | 0 | 3 | — | not plotted | — |

LOW findings are DIM-002 (74, dimension point not on a construction point within tolerance), GEO-002 (252, collinear partial
overlaps), GEO-003 (9, zero-length polyline segments), LAY-004 (3, non-ByLayer property) — listed with coordinates in the report.

## Defects fixed in this audit (visual)

| Sheet | Defect | Fix | Evidence |
|---|---|---|---|
| A-101, A-102 | 8× HVA-005: 7 mm sheet ref touching section-mark circle (found once curves were checked as linework) | section-mark radius 450→520 | page diff, HVA PASS |
| A-301, A-302, A-502, … | previous cleanup deleted cross-layer coincident lines (dashed hidden + solid edge) | only same layer/linetype/colour/lineweight duplicates removed; 31 cross-layer groups kept → GEO-006 MANUAL_REVIEW | BUILD_MANIFEST cleanup log |
| ME-101 | cable-tray centre line through smoke detectors and floor outlets (x=8600) | tray at x=9100: 320 mm from SD/outlet, 333 mm from lamp ends | `docs/audit/2026-12-05/ME-101_cable_tray_before_after.png` |
| A-301, A-302, A-502, others | 57 duplicate segment groups (GEO-001 MEDIUM; e.g. dashed + solid column edge below grade) | 42 polylines exploded, 92 duplicate/zero LINEs removed on the generated copy (logged in BUILD_MANIFEST) | `docs/audit/2026-12-05/A-301_duplicate_geometry_before_after.png` |
| all | 0.05 mm strokes in the PDF (below ISO 128 minimum, near-invisible on print) | plot minimum 0.13 mm; new rule VIS-006 measures widths in the PDF | VIS-006 PASS, `CAD_QA_RESULT.json` |
| A-101 | section mark A touching grid bubble B (previous batch) | mark moved to x=-3500 | sheet preview `output/qa/previews/02_PKS2-A-101.png` |

## Residual visual observations (not automated findings; recorded honestly)

| Sheet | Observation | Severity (judgement) |
|---|---|---|
| A-301 | leader notes "Aspal (E.60) + sirtu 15 cm" (moved by declutter this build), "Sloof tarik S2", "Lantai kerja 5 cm" sit on the earth hatch (masked, legible) | LOW |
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


## Addendum 2026-12-06 — enlarged details (set now 29 sheets)

Build `B-20261206T010118Z-8b9ec9` · QA run `QA-20261206T010118-045ef1` · gate: 0 CRITICAL / 0 HIGH / 0 MEDIUM, HVA PASS, release (IFA) BLOCKED (HUM-002, HUM-004).
Requested by the user from general reference posts (principles only; redrawn, no source graphics or branding copied).

| Sheet | CRIT | HIGH | MED | LOW | Auto | Personal visual check | Human sign-off |
|---|---:|---:|---:|---:|---|---|---|
| PKS2-A-503 | 0 | 0 | 0 | 20 | PASS, LOW open | new sheet, inspected page-by-page at 110–200 dpi | MANUAL_REVIEW |
| PKS2-A-504 | 0 | 0 | 0 | 29 | PASS, LOW open | new sheet, inspected page-by-page at 110–200 dpi | MANUAL_REVIEW |
| PKS2-S-505 | 0 | 0 | 0 | 14 | PASS, LOW open | new sheet, inspected page-by-page at 110–200 dpi | MANUAL_REVIEW |

- A-503: W01 head (latei 10x15, drip groove, backer rod + sealant), sill (sloope 10 %, drip, weep holes, rollag), jamb plan at KP, hebel-to-column anchors.
- A-504: plint flush with wall + 6x6 groove, new/old floor junction with steel inlay, shadowline ceiling (10 mm gap), manhole 600x600.
- S-505: K1 135° stirrup hooks, SNI 2847 standard hooks, two-way slab top/bottom bar principle (Lx/4), B1 longitudinal (RAB bars, L/4 zones, first stirrup 50 mm, lap 40d).
- Fixed during own inspection before release: stirrup hooks at two corners (now same corner), 180° hook drawn as V (now U-bend).
- A-401 small ambang detail replaced by reference to A-503. S-502 KP anchor note aligned with A-503 (Ø10 every 2 courses, ASUMSI).
- Values not in the RAB are marked ASUMSI; reinforcement principles need structural engineer verification.

### Revisi detail existing (2026-12-06, build/run B-20261206T011556Z-c37e9f QA-20261206T011556-7868e7)

- A-401: detail ambang W01 1:5 direvisi (sloope 10%, alur tetesan, weep hole, backer rod + sealant, rollag); rujukan lengkap A-503.
- S-501: B1 memanjang dikoreksi: sengkang Ø10-150 sepanjang bentang sesuai RAB (sebelumnya tergambar renggang 300 di lapangan), sengkang pertama 50 mm, +1D16 atas tumpuan / bawah lapangan.
- S-502: label tulangan atas plat = tumpuan Lx/4; A-502: rujukan ke A-503/A-504.
- Gate: 0 CRITICAL/HIGH/MEDIUM; halaman A-401 & S-501 diinspeksi visual.
