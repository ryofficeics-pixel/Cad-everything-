# CAD QA REPORT — PKS2-SET-REV00.dxf

Date 2026-12-05 · target status **IFA** · engine icsqa (ICS-ENG-CAD-STD-001 Rev00 + A1)

## VERDICT: **CONDITIONAL PASS**  ·  Score 73/100  ·  IFC release: **BLOCKED**

## HARDCORE VISUAL AUDIT (A2): **PASS**  ·  RELEASE (any issue): **BLOCKED**

> A2: no sheet may be released (IFR/IFA/IFC) until every HVA rule has zero findings AND HUM-004 (human visual audit of each sheet at print size, 156 zoom tiles in `tiles/`) is recorded.

> PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).

| CRITICAL | HIGH | MEDIUM | LOW | INFO |
|---:|---:|---:|---:|---:|
| 0 | 0 | 25 | 338 | 1 |

Run **QA-20261205T172646-3f23ec** · build **B-20261205T172646Z-2cb213** (PASS (files under test are the build's outputs)) · commit `dac743568d33` (+uncommitted source changes) · started 2026-12-05T17:26:46+00:00

Findings: **364** · checks executed 55/62 (88.7%) · sheets auto-inspected 26/26 · sheets human-signed-off 0/26 · previews 26 · finding crops 25

> Score = quality index (all findings counted, capped per rule; CRITICAL caps it at 49, HIGH at 69, MEDIUM at 89). It is not an approval and never overrides the counts above.

Source files unchanged after run: **YES** (sha256 before/after; engine works on copies; no automated fixes applied). Run time 30.2 s.

## Coverage (automated vs manual)

| Method | PASS | FAIL | NOT_CHECKED | MANUAL_REVIEW |
|---|---:|---:|---:|---:|
| deterministic | 45 | 4 | 0 | 0 |
| visual | 5 | 1 | 0 | 0 |
| ai | 0 | 0 | 2 | 0 |
| human | 0 | 0 | 0 | 5 |

## Per-sheet result (automated) — human visual review per sheet is MANUAL_REVIEW until HUM-004

| Sheet | CRIT | HIGH | MED | LOW | INFO | Auto | Human |
|---|---:|---:|---:|---:|---:|---|---|
| PKS2-G-001 | 0 | 0 | 0 | 0 | 0 | PASS | MANUAL_REVIEW |
| PKS2-A-101 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-102 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-103 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-104 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-105 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-201 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-202 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-203 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-204 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-301 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-302 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-401 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-501 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-502 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-A-601 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-S-101 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-S-102 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-S-103 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-S-501 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-S-502 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-S-503 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-S-504 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-ME-101 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-ME-102 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| PKS2-ME-501 | 0 | 0 | 1 | 0 | 0 | CONDITIONAL | MANUAL_REVIEW |
| (model space / not mapped to a sheet) | 0 | 0 | 0 | 338 | 1 | - | - |

## Checks

| Rule | Status | # | Title | Note |
|---|---|---:|---|---|
| PAR-001 | PASS | 0 | DXF structure audit (ezdxf auditor) | auditor fixes in memory only: 0 |
| PAR-002 | PASS | 0 | Drawing units = millimetres ($INSUNITS 4) |  |
| PAR-003 | PASS | 0 | No proxy objects |  |
| PAR-004 | PASS | 0 | XREF paths resolve | 0 xrefs |
| PAR-005 | PASS | 0 | Every INSERT references a defined block |  |
| SHT-001 | PASS | 0 | Paper size A3 on every layout |  |
| SHT-002 | PASS | 0 | Text and viewports inside the drawing border |  |
| SHT-003 | PASS | 0 | Title block complete (number, status, revision, drawn/checked/approved, scale, sheet n/N) |  |
| SHT-004 | PASS | 0 | Drawing number format PROJECT-DISC-NNN, unique, equals layout name |  |
| SHT-005 | PASS | 0 | Sheet n / N consistent across the set |  |
| SHT-006 | PASS | 0 | Drawing status and revision valid |  |
| SHT-007 | PASS | 0 | Viewport scale is a preferred standard scale |  |
| SHT-008 | PASS | 0 | Each viewport scale stated on sheet; mixed scales => AS SHOWN |  |
| LAY-001 | PASS | 0 | Layer names follow DISCIPLINE-ELEMENT (§15) |  |
| LAY-002 | PASS | 0 | No drawing entities on layer 0 |  |
| LAY-003 | PASS | 0 | Layer lineweight in ISO office palette and matches element class (§5) |  |
| LAY-004 | FAIL | 3 | Entity colour/lineweight/linetype ByLayer |  |
| LAY-005 | PASS | 0 | Linetype matches layer class (hidden=dashed, grid=center) |  |
| LAY-007 | PASS | 0 | Dashed/center linetypes print visible dashes (gap >= 0.5 mm, dash <= 30 mm) |  |
| LAY-006 | PASS | 1 | Unused layers |  |
| TXT-001 | PASS | 0 | Printed text height >= 1.8 mm (incl. dimension text) | 2151 printed text instances |
| TXT-002 | PASS | 0 | Text styles use approved fonts | only styles referenced by printed text |
| TXT-003 | PASS | 0 | No overlapping text (printed) |  |
| TXT-004 | PASS | 0 | Model text not visible in any viewport |  |
| TXT-005 | PASS | 0 | No stretched text (width factor 1.0) |  |
| DIM-003 | PASS | 0 | One approved dimension style in use | 193 dimensions |
| DIM-008 | PASS | 0 | Dimension, extension, leader and annotation lines plot at 0.00 mm (STD A3) |  |
| CRD-001 | PASS | 0 | Sheet references in callouts/notes point to sheets in the set |  |
| GEO-003 | FAIL | 9 | No zero-length geometry | 4988 segments scanned |
| GEO-001 | PASS | 0 | No exact duplicate geometry | 0 duplicate groups (tol 1.0 mm) |
| GEO-002 | FAIL | 252 | No collinear overlapping segments |  |
| GEO-004 | PASS | 0 | Hatch pattern prints with spacing >= 0.8 mm |  |
| GEO-005 | PASS | 0 | Cross-discipline clash candidates (needs human confirmation) | 323 closed outlines in disciplines ['E', 'FP', 'M', 'S'] |
| DIM-001 | PASS | 0 | Dimension override text equals measured geometry | 193 dims, 0 with override text |
| DIM-002 | FAIL | 74 | Dimension defpoints lie on drawn geometry | 193 linear dims; endpoint must lie within 5.0 mm of a vertex or segment |
| DIM-004 | PASS | 0 | Dimension text clear of other text/dimension text |  |
| DIM-005 | PASS | 0 | Dimension lines do not cross each other |  |
| DIM-006 | PASS | 0 | No duplicate dimensions |  |
| DIM-007 | PASS | 0 | Plan/section/detail views carry dimensions | keyword heuristic on view titles; detail completeness itself is AI-001/human |
| HVA-001 | PASS | 0 | Leader line does not cross any text except its own |  |
| HVA-002 | PASS | 0 | Leaders do not cross each other |  |
| HVA-003 | PASS | 0 | Dimension/extension lines do not cross text |  |
| HVA-004 | PASS | 0 | Leaders do not cross dimension/extension lines |  |
| HVA-005 | PASS | 0 | Linework does not cross text |  |
| HVA-006 | PASS | 0 | Text clearance >= 1.0 mm printed |  |
| HVA-007 | PASS | 0 | Leader start points at drawn geometry |  |
| HVA-008 | PASS | 0 | No text clipped by a viewport edge |  |
| HVA-009 | PASS | 0 | Leader does not cut through more than 3 drawing lines |  |
| HVA-010 | PASS | 0 | Text not placed on a hatch pattern (pattern lines through glyphs) unless masked |  |
| VIS-001 | PASS | 0 | PDF page count and page size match layouts | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-002 | PASS | 0 | No ink in margin band / page edge (clipping) | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-003 | PASS | 0 | No solid-black blobs from dense hatch | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-004 | FAIL | 25 | PDF pages carry the drawing numbers of the source layouts, in order (OCR of the title-block number) | tesseract OCR of the title-block drawing number on 26 pages |
| VIS-005 | PASS | 0 | Every printed DXF text (incl. dimension text) has ink at its place in the PDF | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-006 | PASS | 0 | Plotted stroke widths >= min_plot_lw_mm and >= 3 lineweight classes per sheet (PDF vectors) | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| AI-001 | NOT_CHECKED | 0 | Construction detail completeness review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| AI-002 | NOT_CHECKED | 0 | Missing annotation / callout plausibility review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| HUM-001 | MANUAL_REVIEW | 0 | Structural design & calculations approved by licensed engineer | no human approval recorded (no approvals file given) |
| HUM-002 | MANUAL_REVIEW | 0 | Level 2 technical QC signed (§23) | no human approval recorded (no approvals file given) |
| HUM-003 | MANUAL_REVIEW | 0 | Level 3 final approval / IFC release authorised (§23) | no human approval recorded (no approvals file given) |
| HUM-004 | MANUAL_REVIEW | 0 | Human visual audit of every sheet at print size signed (A2) | no human approval recorded (no approvals file given) |
| CRD-002 | MANUAL_REVIEW | 0 | Levels / grids consistent across disciplines | levels/grids cross-discipline consistency: discipline coordinator review |

## Drafting findings

### MEDIUM (25)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | VIS-004 | PKS2-A-101 paper(332.0, 12.0) | page 2: OCR reads 'PAOSZ-A-LOL', expected 'PKS2-A-101' (match 0.71) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-101.png #1] [crop 001_VIS-004_PKS2-A-101.png] |  |
| 2 | VIS-004 | PKS2-A-102 paper(332.0, 12.0) | page 3: OCR reads 'PAOZ-A-LO2', expected 'PKS2-A-102' (match 0.62) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-102.png #1] [crop 002_VIS-004_PKS2-A-102.png] |  |
| 3 | VIS-004 | PKS2-A-103 paper(332.0, 12.0) | page 4: OCR reads 'PAOZ-A-L0S', expected 'PKS2-A-103' (match 0.50) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-103.png #1] [crop 003_VIS-004_PKS2-A-103.png] |  |
| 4 | VIS-004 | PKS2-A-104 paper(332.0, 12.0) | page 5: OCR reads 'PAS2Z-A-LO4', expected 'PKS2-A-104' (match 0.82) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-104.png #1] [crop 004_VIS-004_PKS2-A-104.png] |  |
| 5 | VIS-004 | PKS2-A-105 paper(332.0, 12.0) | page 6: OCR reads 'PAO2Z-A-LOS', expected 'PKS2-A-105' (match 0.59) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-105.png #1] [crop 005_VIS-004_PKS2-A-105.png] |  |
| 6 | VIS-004 | PKS2-A-201 paper(332.0, 12.0) | page 7: OCR reads 'PASZ-A-201L', expected 'PKS2-A-201' (match 0.71) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-201.png #1] [crop 006_VIS-004_PKS2-A-201.png] |  |
| 7 | VIS-004 | PKS2-A-202 paper(332.0, 12.0) | page 8: OCR reads 'PAO2Z-A-202', expected 'PKS2-A-202' (match 0.71) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-202.png #1] [crop 007_VIS-004_PKS2-A-202.png] |  |
| 8 | VIS-004 | PKS2-A-203 paper(332.0, 12.0) | page 9: OCR reads 'PAOZ-A-2009', expected 'PKS2-A-203' (match 0.47) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-203.png #1] [crop 008_VIS-004_PKS2-A-203.png] |  |
| 9 | VIS-004 | PKS2-A-204 paper(332.0, 12.0) | page 10: OCR reads 'PAS2Z-A-204', expected 'PKS2-A-204' (match 0.82) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-204.png #1] [crop 009_VIS-004_PKS2-A-204.png] |  |
| 10 | VIS-004 | PKS2-A-301 paper(332.0, 12.0) | page 11: OCR reads 'PAOZ-A-3U0L', expected 'PKS2-A-301' (match 0.59) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-301.png #1] [crop 010_VIS-004_PKS2-A-301.png] |  |
| 11 | VIS-004 | PKS2-A-302 paper(332.0, 12.0) | page 12: OCR reads 'PAO2Z-A-302', expected 'PKS2-A-302' (match 0.71) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-302.png #1] [crop 011_VIS-004_PKS2-A-302.png] |  |
| 12 | VIS-004 | PKS2-A-401 paper(332.0, 12.0) | page 13: OCR reads 'PAOZ-A-401', expected 'PKS2-A-401' (match 0.62) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-401.png #1] [crop 012_VIS-004_PKS2-A-401.png] |  |
| 13 | VIS-004 | PKS2-A-501 paper(332.0, 12.0) | page 14: OCR reads 'PAOZ-A-JU0L', expected 'PKS2-A-501' (match 0.47) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-501.png #1] [crop 013_VIS-004_PKS2-A-501.png] |  |
| 14 | VIS-004 | PKS2-A-502 paper(332.0, 12.0) | page 15: OCR reads 'PAOZ-A-J02', expected 'PKS2-A-502' (match 0.50) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-502.png #1] [crop 014_VIS-004_PKS2-A-502.png] |  |
| 15 | VIS-004 | PKS2-A-601 paper(332.0, 12.0) | page 16: OCR reads 'PAOZ-A-0U0L', expected 'PKS2-A-601' (match 0.47) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-A-601.png #1] [crop 015_VIS-004_PKS2-A-601.png] |  |
| 16 | VIS-004 | PKS2-S-101 paper(332.0, 12.0) | page 17: OCR reads 'PAOZ-9-LOL', expected 'PKS2-S-101' (match 0.50) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-S-101.png #1] [crop 016_VIS-004_PKS2-S-101.png] |  |
| 17 | VIS-004 | PKS2-S-102 paper(332.0, 12.0) | page 18: OCR reads 'PRAO2Z-9-L02', expected 'PKS2-S-102' (match 0.56) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-S-102.png #1] [crop 017_VIS-004_PKS2-S-102.png] |  |
| 18 | VIS-004 | PKS2-S-103 paper(332.0, 12.0) | page 19: OCR reads 'PAS2Z-9-L05', expected 'PKS2-S-103' (match 0.59) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-S-103.png #1] [crop 018_VIS-004_PKS2-S-103.png] |  |
| 19 | VIS-004 | PKS2-S-501 paper(332.0, 12.0) | page 20: OCR reads 'PAS2Z-9-0U0L', expected 'PKS2-S-501' (match 0.56) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-S-501.png #1] [crop 019_VIS-004_PKS2-S-501.png] |  |
| 20 | VIS-004 | PKS2-S-502 paper(332.0, 12.0) | page 21: OCR reads 'PAS2Z-9-0U02', expected 'PKS2-S-502' (match 0.56) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-S-502.png #1] [crop 020_VIS-004_PKS2-S-502.png] |  |
| 21 | VIS-004 | PKS2-S-503 paper(332.0, 12.0) | page 22: OCR reads 'PAS2Z-9-9U095', expected 'PKS2-S-503' (match 0.42) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-S-503.png #1] [crop 021_VIS-004_PKS2-S-503.png] |  |
| 22 | VIS-004 | PKS2-S-504 paper(332.0, 12.0) | page 23: OCR reads 'PAS2Z-9-004', expected 'PKS2-S-504' (match 0.59) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 368.4, 16.5) [img PKS2-S-504.png #1] [crop 022_VIS-004_PKS2-S-504.png] |  |
| 23 | VIS-004 | PKS2-ME-101 paper(332.0, 12.0) | page 24: OCR reads 'PAOZ-ME-LOL', expected 'PKS2-ME-101' (match 0.67) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 373.8, 16.5) [img PKS2-ME-101.png #1] [crop 023_VIS-004_PKS2-ME-101.png] |  |
| 24 | VIS-004 | PKS2-ME-102 paper(332.0, 12.0) | page 25: OCR reads 'PAOZ-ME-LOZ', expected 'PKS2-ME-102' (match 0.56) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 373.8, 16.5) [img PKS2-ME-102.png #1] [crop 024_VIS-004_PKS2-ME-102.png] |  |
| 25 | VIS-004 | PKS2-ME-501 paper(332.0, 12.0) | page 26: OCR reads 'PAO2Z-ME-30L', expected 'PKS2-ME-501' (match 0.63) | tesseract psm7 @400 dpi of paper box (332.0, 12.0, 373.8, 16.5) [img PKS2-ME-501.png #1] [crop 025_VIS-004_PKS2-ME-501.png] |  |

### LOW (338)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-004 | Model #7A5 | 45 entities with explicit linetype in Model | first #7A5 DIMENSION linetype=Continuous | Set colour/lineweight/linetype to ByLayer. |
| 2 | LAY-004 | Model #7AF | 28 entities with explicit lineweight in Model | first #7AF INSERT lineweight=9 | Set colour/lineweight/linetype to ByLayer. |
| 3 | LAY-004 | Model #11C8 | 139 entities with explicit color in Model | first #11C8 HATCH color=7 | Set colour/lineweight/linetype to ByLayer. |
| 4 | GEO-003 | Model #7D0 model(1009249.7, 229.4) | zero-length segment on A-WALL-CUT | start=end=(1009249.7,229.4) | Delete zero-length geometry. |
| 5 | GEO-003 | Model #1844 model(8009429.0, 2100.0) | zero-length segment on A-VIS | start=end=(8009429.0,2100.0) | Delete zero-length geometry. |
| 6 | GEO-003 | Model #184C model(8013729.0, 4200.0) | zero-length segment on A-VIS | start=end=(8013729.0,4200.0) | Delete zero-length geometry. |
| 7 | GEO-003 | Model #1975 model(8994350.0, 2100.0) | zero-length segment on A-VIS | start=end=(8994350.0,2100.0) | Delete zero-length geometry. |
| 8 | GEO-003 | Model #197D model(8990050.0, 4200.0) | zero-length segment on A-VIS | start=end=(8990050.0,4200.0) | Delete zero-length geometry. |
| 9 | GEO-003 | Model #1EE5 model(13005650.0, 2100.0) | zero-length segment on A-VIS | start=end=(13005650.0,2100.0) | Delete zero-length geometry. |
| 10 | GEO-003 | Model #1EED model(13009950.0, 4200.0) | zero-length segment on A-VIS | start=end=(13009950.0,4200.0) | Delete zero-length geometry. |
| 11 | GEO-003 | Model #2232 model(14989037.0, 2918.1) | zero-length segment on A-VIS | start=end=(14989037.0,2918.1) | Delete zero-length geometry. |
| 12 | GEO-003 | Model #22FA model(15000000.0, 3547.8) | zero-length segment on A-VIS | start=end=(15000000.0,3547.8) | Delete zero-length geometry. |
| 13 | GEO-002 | Model #1187 model(3000000.0, 0.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 1187, 11EC | Merge/trim overlapping collinear segments. |
| 14 | GEO-002 | Model #11EC model(3007225.0, 0.0) | collinear overlap 1250 mm (S-BEAM-HID / A-VIS) | handles 11EC, 11C9 | Merge/trim overlapping collinear segments. |
| 15 | GEO-002 | Model #155E model(5981690.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 155E, 15D3 | Merge/trim overlapping collinear segments. |
| 16 | GEO-002 | Model #15D2 model(5982975.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) | handles 15D2, 159A | Merge/trim overlapping collinear segments. |
| 17 | GEO-002 | Model #1597 model(6000050.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) | handles 1597, 15B6 | Merge/trim overlapping collinear segments. |
| 18 | GEO-002 | Model #16A3 model(6999000.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 16A3, 1710 | Merge/trim overlapping collinear segments. |
| 19 | GEO-002 | Model #16DC model(6999950.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) | handles 16DC, 1711 | Merge/trim overlapping collinear segments. |
| 20 | GEO-002 | Model #16DF model(7017360.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) | handles 16DF, 172D | Merge/trim overlapping collinear segments. |
| 21 | GEO-002 | Model #17DD model(7999825.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 17DD, 1815 | Merge/trim overlapping collinear segments. |
| 22 | GEO-002 | Model #1904 model(8985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 1904, 193F | Merge/trim overlapping collinear segments. |
| 23 | GEO-002 | Model #1A3D model(9999050.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 1A3D, 1AC0 | Merge/trim overlapping collinear segments. |
| 24 | GEO-002 | Model #1A3F model(10014830.7, 0.0) | collinear overlap 155 mm (A-VIS / A-FURN-PPL) | handles 1A3F, 1B79 | Merge/trim overlapping collinear segments. |
| 25 | GEO-002 | Model #1C04 model(10985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 1C04, 1C14 | Merge/trim overlapping collinear segments. |
| 26 | GEO-002 | Model #1C14 model(10984825.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) | handles 1C14, 1C06 | Merge/trim overlapping collinear segments. |
| 27 | GEO-002 | Model #1C06 model(10990175.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) | handles 1C06, 1C11 | Merge/trim overlapping collinear segments. |
| 28 | GEO-002 | Model #1C56 model(11005300.0, 0.0) | collinear overlap 700 mm (A-HID / A-TEXT) | handles 1C56, 1C75 | Merge/trim overlapping collinear segments. |
| 29 | GEO-002 | Model #1DFA model(12240000.0, 0.0) | collinear overlap 1000 mm (A-GRND / A-CUT) | handles 1DFA, 1DD6 | Merge/trim overlapping collinear segments. |
| 30 | GEO-002 | Model #1DD6 model(12240030.0, 0.0) | collinear overlap 940 mm (A-CUT / A-VIS) | handles 1DD6, 1DD7 | Merge/trim overlapping collinear segments. |
| 31 | GEO-002 | Model #1E22 model(12360000.0, 0.0) | collinear overlap 1207 mm (A-GRND / A-CUT) | handles 1E22, 1DFD | Merge/trim overlapping collinear segments. |
| 32 | GEO-002 | Model #1DFD model(12360030.0, 0.0) | collinear overlap 768 mm (A-CUT / A-VIS-FINE) | handles 1DFD, 3117 | Merge/trim overlapping collinear segments. |
| 33 | GEO-002 | Model #3117 model(12360030.0, 0.0) | collinear overlap 768 mm (A-VIS-FINE / A-VIS) | handles 3117, 1DFE | Merge/trim overlapping collinear segments. |
| 34 | GEO-002 | Model #1DFE model(12360798.5, 0.0) | collinear overlap 379 mm (A-VIS / A-VIS-FINE) | handles 1DFE, 311B | Merge/trim overlapping collinear segments. |
| 35 | GEO-002 | Model #1E49 model(12480000.0, 0.0) | collinear overlap 900 mm (A-GRND / A-CUT) | handles 1E49, 1E25 | Merge/trim overlapping collinear segments. |
| 36 | GEO-002 | Model #1E25 model(12480030.0, 0.0) | collinear overlap 840 mm (A-CUT / A-VIS) | handles 1E25, 1E26 | Merge/trim overlapping collinear segments. |
| 37 | GEO-002 | Model #1F01 model(13002250.0, 0.0) | collinear overlap 350 mm (A-GRND / A-CUT) | handles 1F01, 1F00 | Merge/trim overlapping collinear segments. |
| 38 | GEO-002 | Model #2179 model(14240050.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 2179, 217B | Merge/trim overlapping collinear segments. |
| 39 | GEO-002 | Model #24BB model(17005850.0, 0.0) | collinear overlap 1175 mm (A-GRID / A-VIS) | handles 24BB, 2513 | Merge/trim overlapping collinear segments. |
| 40 | GEO-002 | Model #25FD model(18000000.0, 0.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 25FD, 2675 | Merge/trim overlapping collinear segments. |
| 41 | GEO-002 | Model #2AC3 model(20119000.0, 0.0) | collinear overlap 20 mm (A-TEXT / A-GRND) | handles 2AC3, 2A6D | Merge/trim overlapping collinear segments. |
| 42 | GEO-002 | Model #2A6D model(20119825.0, 0.0) | collinear overlap 725 mm (A-GRND / A-CUT) | handles 2A6D, 2A77 | Merge/trim overlapping collinear segments. |
| 43 | GEO-002 | Model #2ADE model(20242075.0, 0.0) | collinear overlap 200 mm (A-CUT / A-CUT) | handles 2ADE, 2AE2 | Merge/trim overlapping collinear segments. |
| 44 | GEO-002 | Model #2AE2 model(20242075.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 2AE2, 2AE0 | Merge/trim overlapping collinear segments. |
| 45 | GEO-002 | Model #2C47 model(21120075.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 2C47, 2C43 | Merge/trim overlapping collinear segments. |
| 46 | GEO-002 | Model #3160 model(21999850.0, 0.0) | collinear overlap 400 mm (A-CUT / A-CUT) | handles 3160, 2D2A | Merge/trim overlapping collinear segments. |
| 47 | GEO-002 | Model #304B model(24999425.0, 0.0) | collinear overlap 50 mm (A-CUT / S-STEEL) | handles 304B, 304E | Merge/trim overlapping collinear segments. |
| 48 | GEO-002 | Model #119A model(3000000.0, 5000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 119A, 11EE | Merge/trim overlapping collinear segments. |
| 49 | GEO-002 | Model #11EE model(3010100.0, 5000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 11EE, 119B | Merge/trim overlapping collinear segments. |
| 50 | GEO-002 | Model #2600 model(18000000.0, 5000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 2600, 2677 | Merge/trim overlapping collinear segments. |
| 51 | GEO-002 | Model #2E3F model(23016825.0, 5000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) | handles 2E3F, 2F04 | Merge/trim overlapping collinear segments. |
| 52 | GEO-002 | Model #11AE model(3000000.0, 10000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 11AE, 11F0 | Merge/trim overlapping collinear segments. |
| 53 | GEO-002 | Model #11F0 model(3010100.0, 10000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 11F0, 11AF | Merge/trim overlapping collinear segments. |
| 54 | GEO-002 | Model #2603 model(18000000.0, 10000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 2603, 2679 | Merge/trim overlapping collinear segments. |
| 55 | GEO-002 | Model #2E42 model(23016825.0, 10000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) | handles 2E42, 2F07 | Merge/trim overlapping collinear segments. |
| 56 | GEO-002 | Model #11C2 model(3000000.0, 15000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 11C2, 11F2 | Merge/trim overlapping collinear segments. |
| 57 | GEO-002 | Model #11F2 model(3010100.0, 15000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 11F2, 11C3 | Merge/trim overlapping collinear segments. |
| 58 | GEO-002 | Model #2606 model(18000000.0, 15000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 2606, 267B | Merge/trim overlapping collinear segments. |
| 59 | GEO-002 | Model #15D6 model(5982625.0, 4150.0) | collinear overlap 17325 mm (A-VIS / A-VIS) | handles 15D6, 159B | Merge/trim overlapping collinear segments. |
| 60 | GEO-002 | Model #16E0 model(7004675.0, 4150.0) | collinear overlap 4625 mm (A-VIS / A-VIS) | handles 16E0, 16E1 | Merge/trim overlapping collinear segments. |
| 61 | GEO-002 | Model #16E5 model(7010200.0, 4150.0) | collinear overlap 150 mm (A-VIS / A-VIS) | handles 16E5, 16E9 | Merge/trim overlapping collinear segments. |
| 62 | GEO-002 | Model #181A model(8015175.0, 4150.0) | collinear overlap 404 mm (A-VIS-FINE / A-VIS) | handles 181A, 1819 | Merge/trim overlapping collinear segments. |
| 63 | GEO-002 | Model #1819 model(8000154.0, 4150.0) | collinear overlap 15021 mm (A-VIS / A-VIS) | handles 1819, 181C | Merge/trim overlapping collinear segments. |
| 64 | GEO-002 | Model #1943 model(8984825.0, 4150.0) | collinear overlap 15350 mm (A-VIS / A-VIS) | handles 1943, 1940 | Merge/trim overlapping collinear segments. |
| 65 | GEO-002 | Model #1940 model(9000000.0, 4150.0) | collinear overlap 175 mm (A-VIS / A-VIS) | handles 1940, 1941 | Merge/trim overlapping collinear segments. |
| 66 | GEO-002 | Model #1ABC model(10017375.0, 4150.0) | collinear overlap 225 mm (A-CUT / A-CUT) | handles 1ABC, 1A61 | Merge/trim overlapping collinear segments. |
| 67 | GEO-002 | Model #1A61 model(10000050.0, 4150.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 1A61, 1A64 | Merge/trim overlapping collinear segments. |
| 68 | GEO-002 | Model #1C2E model(10984825.0, 4150.0) | collinear overlap 21 mm (A-CUT / A-CUT) | handles 1C2E, 1C1E | Merge/trim overlapping collinear segments. |
| 69 | GEO-002 | Model #1C1E model(11003771.0, 4150.0) | collinear overlap 4000 mm (A-CUT / A-VIS-FINE) | handles 1C1E, 1C53 | Merge/trim overlapping collinear segments. |
| 70 | GEO-002 | Model #1C53 model(11003846.0, 4150.0) | collinear overlap 75 mm (A-VIS-FINE / A-CUT) | handles 1C53, 1C36 | Merge/trim overlapping collinear segments. |
| 71 | GEO-002 | Model #2091 model(14000050.0, 4150.0) | collinear overlap 50 mm (A-CUT / A-CUT) | handles 2091, 2097 | Merge/trim overlapping collinear segments. |
| 72 | GEO-002 | Model #2097 model(14002300.0, 4150.0) | collinear overlap 100 mm (A-CUT / A-CUT) | handles 2097, 2093 | Merge/trim overlapping collinear segments. |
| 73 | GEO-002 | Model #2093 model(14000200.0, 4150.0) | collinear overlap 2100 mm (A-CUT / A-VIS) | handles 2093, 2094 | Merge/trim overlapping collinear segments. |
| 74 | GEO-002 | Model #E9F model(2018410.2, 13729.0) | collinear overlap 1000 mm (X-BASE / A-WALL-CUT) | handles E9F, EA0 | Merge/trim overlapping collinear segments. |
| 75 | GEO-002 | Model #10C1 model(2000000.1, 15183.3) | collinear overlap 100 mm (A-GRID / A-WALL-CUT) | handles 10C1, E60 | Merge/trim overlapping collinear segments. |
| 76 | GEO-002 | Model #1A43 model(9999500.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 1A43, 1A45 | Merge/trim overlapping collinear segments. |
| 77 | GEO-002 | Model #1A49 model(10005300.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 1A49, 1A4B | Merge/trim overlapping collinear segments. |
| 78 | GEO-002 | Model #1A4F model(10011000.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 1A4F, 1A51 | Merge/trim overlapping collinear segments. |
| 79 | GEO-002 | Model #1A55 model(10016700.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 1A55, 1A57 | Merge/trim overlapping collinear segments. |
| 80 | GEO-002 | Model #2089 model(13999500.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 2089, 208B | Merge/trim overlapping collinear segments. |
| … | | | 258 more in CAD_QA_RESULT.json | | |

### INFO (1)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-006 | Model | 1 unused layers | A-FURN-PARK |  |

## Engineering / coordination findings (qualified human decides)

None.

## Annotated visual evidence

- PKS2-A-101: `evidence/PKS2-A-101.png`
- PKS2-A-102: `evidence/PKS2-A-102.png`
- PKS2-A-103: `evidence/PKS2-A-103.png`
- PKS2-A-104: `evidence/PKS2-A-104.png`
- PKS2-A-105: `evidence/PKS2-A-105.png`
- PKS2-A-201: `evidence/PKS2-A-201.png`
- PKS2-A-202: `evidence/PKS2-A-202.png`
- PKS2-A-203: `evidence/PKS2-A-203.png`
- PKS2-A-204: `evidence/PKS2-A-204.png`
- PKS2-A-301: `evidence/PKS2-A-301.png`
- PKS2-A-302: `evidence/PKS2-A-302.png`
- PKS2-A-401: `evidence/PKS2-A-401.png`
- PKS2-A-501: `evidence/PKS2-A-501.png`
- PKS2-A-502: `evidence/PKS2-A-502.png`
- PKS2-A-601: `evidence/PKS2-A-601.png`
- PKS2-S-101: `evidence/PKS2-S-101.png`
- PKS2-S-102: `evidence/PKS2-S-102.png`
- PKS2-S-103: `evidence/PKS2-S-103.png`
- PKS2-S-501: `evidence/PKS2-S-501.png`
- PKS2-S-502: `evidence/PKS2-S-502.png`
- PKS2-S-503: `evidence/PKS2-S-503.png`
- PKS2-S-504: `evidence/PKS2-S-504.png`
- PKS2-ME-101: `evidence/PKS2-ME-101.png`
- PKS2-ME-102: `evidence/PKS2-ME-102.png`
- PKS2-ME-501: `evidence/PKS2-ME-501.png`

## Not checked automatically / requires a human

- **AI-001** Construction detail completeness review — NOT_CHECKED: no AI review supplied (see CAD_REVIEWER.md); not executed
- **AI-002** Missing annotation / callout plausibility review — NOT_CHECKED: no AI review supplied (see CAD_REVIEWER.md); not executed
- **HUM-001** Structural design & calculations approved by licensed engineer — MANUAL_REVIEW: no human approval recorded (no approvals file given)
- **HUM-002** Level 2 technical QC signed (§23) — MANUAL_REVIEW: no human approval recorded (no approvals file given)
- **HUM-003** Level 3 final approval / IFC release authorised (§23) — MANUAL_REVIEW: no human approval recorded (no approvals file given)
- **HUM-004** Human visual audit of every sheet at print size signed (A2) — MANUAL_REVIEW: no human approval recorded (no approvals file given)
- **CRD-002** Levels / grids consistent across disciplines — MANUAL_REVIEW: levels/grids cross-discipline consistency: discipline coordinator review

## Release conditions

- CRITICAL/HIGH = 0 required for IFC. MEDIUM must be corrected or formally accepted.
- HUM-001/002/003 must be recorded by authorised persons in an approvals file; this engine and AI never record them.
- PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).
