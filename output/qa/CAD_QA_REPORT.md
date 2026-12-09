# CAD QA REPORT — PKS2-SET-REV00.dxf

Date 2026-12-09 · target status **IFA** · engine icsqa (ICS-ENG-CAD-STD-001 Rev00 + A1)

## VERDICT: **CONDITIONAL PASS**  ·  Score 85/100  ·  IFC release: **BLOCKED**

## HARDCORE VISUAL AUDIT (A2): **PASS**  ·  RELEASE (any issue): **BLOCKED**

> A2: no sheet may be released (IFR/IFA/IFC) until every HVA rule has zero findings AND HUM-004 (human visual audit of each sheet at print size, 174 zoom tiles in `tiles/`) is recorded.

> PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).

| CRITICAL | HIGH | MEDIUM | LOW | INFO |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 374 | 44 |

Run **QA-20261209T030115-b007df** · build **B-20261209T030114Z-ef444b** (PASS (files under test are the build's outputs)) · commit `9fdeb79c907d` · started 2026-12-09T03:01:15+00:00

Findings: **418** · checks executed 58/67 (86.6%) · sheets auto-inspected 29/29 · sheets human-signed-off 0/29 · previews 29 · finding crops 0

> Score = quality index (all findings counted, capped per rule; CRITICAL caps it at 49, HIGH at 69, MEDIUM at 89). It is not an approval and never overrides the counts above.

Source files unchanged after run: **YES** (sha256 before/after; engine works on copies; no automated fixes applied). Run time 25.5 s.

## Coverage (automated vs manual)

| Method | PASS | FAIL | NOT_CHECKED | MANUAL_REVIEW |
|---|---:|---:|---:|---:|
| deterministic | 47 | 4 | 0 | 1 |
| visual | 7 | 0 | 0 | 0 |
| native | 0 | 0 | 1 | 0 |
| ai | 0 | 0 | 2 | 0 |
| human | 0 | 0 | 0 | 5 |

## Per-sheet result — automated, native CAD and human levels kept separate

| Sheet | CRIT | HIGH | MED | LOW | INFO | Automated | Native CAD | Human (HUM-004) |
|---|---:|---:|---:|---:|---:|---|---|---|
| PKS2-G-001 | 0 | 0 | 0 | 0 | 0 | PASS | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-101 | 0 | 0 | 0 | 6 | 1 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-102 | 0 | 0 | 0 | 15 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-103 | 0 | 0 | 0 | 11 | 2 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-104 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-105 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-201 | 0 | 0 | 0 | 10 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-202 | 0 | 0 | 0 | 12 | 2 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-203 | 0 | 0 | 0 | 9 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-204 | 0 | 0 | 0 | 16 | 1 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-301 | 0 | 0 | 0 | 28 | 2 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-302 | 0 | 0 | 0 | 38 | 2 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-401 | 0 | 0 | 0 | 15 | 13 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-501 | 0 | 0 | 0 | 12 | 4 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-502 | 0 | 0 | 0 | 22 | 2 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-503 | 0 | 0 | 0 | 18 | 4 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-504 | 0 | 0 | 0 | 27 | 8 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-601 | 0 | 0 | 0 | 7 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-101 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-102 | 0 | 0 | 0 | 6 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-103 | 0 | 0 | 0 | 39 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-501 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-502 | 0 | 0 | 0 | 12 | 1 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-503 | 0 | 0 | 0 | 11 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-504 | 0 | 0 | 0 | 19 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-505 | 0 | 0 | 0 | 16 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-ME-101 | 0 | 0 | 0 | 2 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-ME-102 | 0 | 0 | 0 | 0 | 0 | PASS | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-ME-501 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| (model space, outside every viewport) | 0 | 0 | 0 | 3 | 2 | - | - | - |

## Gate classes (rule status, separated)

- Mandatory FAILs (each forces verdict FAIL): 0
- Tolerated (explicitly permitted exceptions, cap at CONDITIONAL PASS): LAY-004 (3), GEO-003 (8), GEO-002 (278), DIM-002 (85)
- Informational (no effect): LAY-006 (1), GEO-006 (42)
- Deterministic/visual NOT_CHECKED: none

## Build provenance

- origin **local**, official **False**, build commit `9fdeb79c907d`, built from dirty source: False, stale: no
- whole build set (DXF/DWG/PDF/3D) hash-checked: all outputs match BUILD_MANIFEST
- reviewed evidence for approvals: not supplied

## Native-CAD / delivery readiness (automated facts; native CAD NOT CHECKED)

- DWG round-trip: PASS — 30 layouts, 38 layers, entity counts preserved [automated (cadcraft-cli DWG->DXF + ezdxf); not native CAD]
- CTB/STB: none assigned — NOT_CHECKED (style sheet files and native plot need AutoCAD/BricsCAD); no CTB/STB assigned: native plot uses the plotter default
- SHX fonts: ['txt'] — NOT_CHECKED (SHX glyphs render only in native CAD)
- XREFs: none
- NOT_CHECKED: no AutoCAD/BricsCAD here (NAT-001 needs a signed human disposition)

## Release decision — target IFA: **BLOCKED**

- BLOCKER: HUM-004 not satisfied (no valid signed approval)
- BLOCKER: HUM-002 not satisfied (no valid signed approval)

IFC criteria: **BLOCKED** (10 blockers)

- build provenance not official (origin=local; IFC/ASB need a clean build made and gated in the same CI run)
- HUM-001 not satisfied (no valid signed approval)
- HUM-002 not satisfied (no valid signed approval)
- HUM-003 not satisfied (no valid signed approval)
- HUM-004 not satisfied (no valid signed approval)
- CRD-002 not satisfied (no valid signed approval (coordination REQUIRED: multi-discipline set))
- GEO-006 MANUAL_REVIEW without signed disposition
- AI-001 NOT_CHECKED without signed disposition
- AI-002 NOT_CHECKED without signed disposition
- NAT-001 NOT_CHECKED without signed disposition

Signer registry: COMMITTED, 0 signers, sha256 `dbeb2a0a3999`. Approvals accepted: 0, rejected: 0.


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
| TXT-001 | PASS | 0 | Printed text height >= 1.8 mm (incl. dimension text) | 2482 printed text instances |
| TXT-002 | PASS | 0 | Text styles use approved fonts | only styles referenced by printed text |
| TXT-006 | PASS | 1 | Printed fonts available (no substitution with other metrics) and every glyph present | 1 styles, 81 distinct characters |
| XSH-001 | PASS | 0 | Title-block entries common to the set present on every sheet (cross-sheet consistency) | 29 sheets compared |
| TXT-003 | PASS | 0 | No overlapping text (printed) |  |
| TXT-004 | PASS | 0 | Model text not visible in any viewport |  |
| TXT-005 | PASS | 0 | No stretched text (width factor 1.0) |  |
| DIM-003 | PASS | 0 | One approved dimension style in use | 228 dimensions |
| DIM-008 | PASS | 0 | Dimension, extension, leader and annotation lines plot at 0.00 mm (STD A3) |  |
| CRD-001 | PASS | 0 | Sheet references in callouts/notes point to sheets in the set |  |
| GEO-003 | FAIL | 8 | No zero-length geometry | 5680 segments scanned |
| GEO-001 | PASS | 0 | No exact duplicate geometry | 0 same-line duplicate groups (tol 1.0 mm) |
| GEO-006 | MANUAL_REVIEW | 42 | Coincident segments on different layer/linetype/colour (possible intentional overlap) reviewed | 42 cross-layer coincident groups; not modified by cleanup; human review |
| GEO-002 | FAIL | 278 | No collinear overlapping segments |  |
| GEO-004 | PASS | 0 | Hatch pattern prints with spacing >= 0.8 mm |  |
| GEO-005 | PASS | 0 | Cross-discipline clash candidates (needs human confirmation) | 373 closed outlines in disciplines ['E', 'FP', 'M', 'S'] |
| DIM-001 | PASS | 0 | Dimension override text equals measured geometry | 228 dims, 0 with override text |
| DIM-002 | FAIL | 85 | Dimension defpoints lie on drawn geometry | 228 linear dims; endpoint must lie within 5.0 mm of a vertex or segment |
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
| VIS-001 | PASS | 0 | PDF page count and page size match layouts | PKS2-SET-REV00.pdf, 29 pages @ 50 dpi |
| VIS-002 | PASS | 0 | No ink in margin band / page edge (clipping) | PKS2-SET-REV00.pdf, 29 pages @ 50 dpi |
| VIS-003 | PASS | 0 | No solid-black blobs from dense hatch | PKS2-SET-REV00.pdf, 29 pages @ 50 dpi |
| VIS-004 | PASS | 0 | PDF pages carry the drawing numbers of the source layouts, in order (OCR of the title-block number) | tesseract OCR of the title-block drawing number on 29 pages |
| VIS-005 | PASS | 0 | Every printed DXF text (incl. dimension text) has ink at its place in the PDF | PKS2-SET-REV00.pdf, 29 pages @ 50 dpi |
| VIS-006 | PASS | 0 | Plotted stroke widths >= min_plot_lw_mm and >= 3 lineweight classes per sheet (PDF vectors) | PKS2-SET-REV00.pdf, 29 pages @ 50 dpi |
| VIS-007 | PASS | 0 | Independent renderer (poppler) shows the same ink as PyMuPDF (no renderer-dependent content) | poppler pdftoppm vs MuPDF, 29 pages @ 100 dpi, 5 mm cells |
| AI-001 | NOT_CHECKED | 0 | Construction detail completeness review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| AI-002 | NOT_CHECKED | 0 | Missing annotation / callout plausibility review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| NAT-001 | NOT_CHECKED | 0 | Native AutoCAD/BricsCAD plot of the DWG (CTB/STB, SHX fonts) matches the PDF | no AutoCAD/BricsCAD in this environment: native DWG plot, CTB/STB and SHX fonts not verified |
| HUM-001 | MANUAL_REVIEW | 0 | Structural design & calculations approved by licensed engineer | no valid signed approval |
| HUM-002 | MANUAL_REVIEW | 0 | Level 2 technical QC signed (§23) | no valid signed approval |
| HUM-003 | MANUAL_REVIEW | 0 | Level 3 final approval / IFC release authorised (§23) | no valid signed approval |
| HUM-004 | MANUAL_REVIEW | 0 | Human visual audit of every sheet at print size signed (A2) | no valid signed approval |
| CRD-002 | MANUAL_REVIEW | 0 | Levels / grids consistent across disciplines | no valid signed approval (coordination REQUIRED: multi-discipline set) |

## Drafting findings

### LOW (374)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-004 | Model #7B2 | 41 entities with explicit linetype in Model (layers A-ANNO, S-COL-STEEL) | first #7B2 DIMENSION linetype=Continuous | Set colour/lineweight/linetype to ByLayer. |
| 2 | LAY-004 | Model #7BC | 28 entities with explicit lineweight in Model (layers S-COL-STEEL) | first #7BC INSERT lineweight=9 | Set colour/lineweight/linetype to ByLayer. |
| 3 | LAY-004 | Model #1287 | 158 entities with explicit color in Model (layers A-HATCH, X-BASE) | first #1287 HATCH color=7 | Set colour/lineweight/linetype to ByLayer. |
| 4 | GEO-003 | Model #7DD model(1009249.7, 229.4) | zero-length segment on A-WALL-CUT [PKS2-A-101] | start=end=(1009249.7,229.4) | Delete zero-length geometry. |
| 5 | GEO-003 | Model #1A2C model(8994140.0, 2450.0) | zero-length segment on A-VIS [PKS2-A-204] | start=end=(8994140.0,2450.0) | Delete zero-length geometry. |
| 6 | GEO-003 | Model #1A34 model(8989630.0, 4900.0) | zero-length segment on A-VIS [PKS2-A-204] | start=end=(8989630.0,4900.0) | Delete zero-length geometry. |
| 7 | GEO-003 | Model #200C model(13005860.0, 2450.0) | zero-length segment on A-VIS [PKS2-A-501] | start=end=(13005860.0,2450.0) | Delete zero-length geometry. |
| 8 | GEO-003 | Model #2014 model(13010370.0, 4900.0) | zero-length segment on A-VIS [PKS2-A-501] | start=end=(13010370.0,4900.0) | Delete zero-length geometry. |
| 9 | GEO-003 | Model #2658 model(16989037.0, 3008.7) | zero-length segment on A-VIS [PKS2-A-601] | start=end=(16989037.0,3008.7) | Delete zero-length geometry. |
| 10 | GEO-003 | Model #2733 model(17000000.0, 4168.6) | zero-length segment on A-VIS [PKS2-A-601] | start=end=(17000000.0,4168.6) | Delete zero-length geometry. |
| 11 | GEO-003 | Model #3344 model(25120330.0, 60.0) | zero-length segment on S-REBAR [PKS2-S-505] | start=end=(25120330.0,60.0) | Delete zero-length geometry. |
| 12 | GEO-002 | Model #1246 model(3000000.0, 0.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) [PKS2-A-103] likely_intentional | handles 1246, 12AB; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 13 | GEO-002 | Model #12AB model(3007225.0, 0.0) | collinear overlap 1250 mm (S-BEAM-HID / A-VIS) [PKS2-A-103] likely_intentional | handles 12AB, 1288; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 14 | GEO-002 | Model #161A model(5982975.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) [PKS2-A-201] likely_intentional | handles 161A, 1656; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 15 | GEO-002 | Model #1653 model(6000050.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) [PKS2-A-201] probable_defect | handles 1653, 1676; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 16 | GEO-002 | Model #1757 model(6999000.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) [PKS2-A-202] likely_intentional | handles 1757, 17C8; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 17 | GEO-002 | Model #1790 model(6999950.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) [PKS2-A-202] probable_defect | handles 1790, 17C9; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 18 | GEO-002 | Model #188F model(7999825.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) [PKS2-A-203] likely_intentional | handles 188F, 18C7; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 19 | GEO-002 | Model #19C1 model(8985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) [PKS2-A-204] likely_intentional | handles 19C1, 19FC; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 20 | GEO-002 | Model #1B08 model(9999050.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) [PKS2-A-301] likely_intentional | handles 1B08, 1B86; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 21 | GEO-002 | Model #1B0A model(10014830.7, 0.0) | collinear overlap 155 mm (A-VIS / A-FURN-PPL) [PKS2-A-301] likely_intentional | handles 1B0A, 1C41; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 22 | GEO-002 | Model #1CD0 model(10985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) [PKS2-A-302] likely_intentional | handles 1CD0, 1CE0; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 23 | GEO-002 | Model #1CE0 model(10984825.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) [PKS2-A-302] probable_defect | handles 1CE0, 1CD2; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 24 | GEO-002 | Model #1CD2 model(10990175.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) [PKS2-A-302] probable_defect | handles 1CD2, 1CDD; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 25 | GEO-002 | Model #1D2F model(11005300.0, 0.0) | collinear overlap 700 mm (A-HID / A-TEXT) [PKS2-A-302] likely_intentional | handles 1D2F, 1D4E; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 26 | GEO-002 | Model #1EEA model(12240000.0, 0.0) | collinear overlap 1000 mm (A-GRND / A-CUT) [PKS2-A-401] likely_intentional | handles 1EEA, 1EC6; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 27 | GEO-002 | Model #1EC6 model(12240030.0, 0.0) | collinear overlap 940 mm (A-CUT / A-VIS) [PKS2-A-401] likely_intentional | handles 1EC6, 1EC7; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 28 | GEO-002 | Model #1F12 model(12360000.0, 0.0) | collinear overlap 1207 mm (A-GRND / A-CUT) [PKS2-A-401] likely_intentional | handles 1F12, 1EED; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 29 | GEO-002 | Model #1EED model(12360030.0, 0.0) | collinear overlap 768 mm (A-CUT / A-VIS-FINE) [PKS2-A-401] likely_intentional | handles 1EED, 1EEF; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 30 | GEO-002 | Model #1EEF model(12360030.0, 0.0) | collinear overlap 768 mm (A-VIS-FINE / A-VIS) [PKS2-A-401] likely_intentional | handles 1EEF, 1EEE; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 31 | GEO-002 | Model #1EEE model(12360798.5, 0.0) | collinear overlap 379 mm (A-VIS / A-VIS-FINE) [PKS2-A-401] likely_intentional | handles 1EEE, 3791; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 32 | GEO-002 | Model #1F39 model(12480000.0, 0.0) | collinear overlap 900 mm (A-GRND / A-CUT) [PKS2-A-401] likely_intentional | handles 1F39, 1F15; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 33 | GEO-002 | Model #1F15 model(12480030.0, 0.0) | collinear overlap 840 mm (A-CUT / A-VIS) [PKS2-A-401] likely_intentional | handles 1F15, 1F16; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 34 | GEO-002 | Model #1F7D model(12600034.0, 0.0) | collinear overlap 6 mm (A-CUT / A-VIS) [PKS2-A-401] likely_intentional | handles 1F7D, 1F7F; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 35 | GEO-002 | Model #2025 model(13002250.0, 0.0) | collinear overlap 350 mm (A-GRND / A-CUT) [PKS2-A-501] likely_intentional | handles 2025, 2024; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 36 | GEO-002 | Model #229D model(14240050.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) [PKS2-A-502] probable_defect | handles 229D, 229F; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 37 | GEO-002 | Model #2351 model(15120034.0, 0.0) | collinear overlap 6 mm (A-CUT / A-VIS) [PKS2-A-503] likely_intentional | handles 2351, 2353; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 38 | GEO-002 | Model #2571 model(16359705.0, 0.0) | collinear overlap 15 mm (A-VIS / A-CUT) [PKS2-A-504] likely_intentional | handles 2571, 2573; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 39 | GEO-002 | Model #2573 model(16360300.0, 0.0) | collinear overlap 15 mm (A-CUT / A-VIS) [PKS2-A-504] likely_intentional | handles 2573, 2572; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 40 | GEO-002 | Model #28FD model(19005850.0, 0.0) | collinear overlap 1175 mm (A-GRID / A-VIS) [PKS2-S-102] likely_intentional | handles 28FD, 2955; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 41 | GEO-002 | Model #2A3F model(20000000.0, 0.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) [PKS2-S-103] likely_intentional | handles 2A3F, 2ABB; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 42 | GEO-002 | Model #2F5B model(22118700.0, 0.0) | collinear overlap 20 mm (A-TEXT / A-GRND) [PKS2-S-502] likely_intentional | handles 2F5B, 2EFF; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 43 | GEO-002 | Model #2EFF model(22119825.0, 0.0) | collinear overlap 925 mm (A-GRND / A-CUT) [PKS2-S-502] likely_intentional | handles 2EFF, 2F09; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 44 | GEO-002 | Model #2F76 model(22242100.0, 0.0) | collinear overlap 250 mm (A-CUT / A-CUT) [PKS2-S-502] probable_defect | handles 2F76, 2F7A; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 45 | GEO-002 | Model #2F7B model(22242100.0, 0.0) | collinear overlap 200 mm (A-VIS / A-CUT) [PKS2-S-502] likely_intentional | handles 2F7B, 2F78; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 46 | GEO-002 | Model #30E7 model(23120075.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) [PKS2-S-503] probable_defect | handles 30E7, 30E3; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 47 | GEO-002 | Model #37E5 model(23999850.0, 0.0) | collinear overlap 400 mm (A-CUT / A-CUT) [PKS2-S-504] probable_defect | handles 37E5, 31CA; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 48 | GEO-002 | Model #36CF model(27999425.0, 0.0) | collinear overlap 50 mm (A-CUT / S-STEEL) [PKS2-ME-501] likely_intentional | handles 36CF, 36D2; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 49 | GEO-002 | Model #1259 model(3000000.0, 5000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) [PKS2-A-103] likely_intentional | handles 1259, 12AD; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 50 | GEO-002 | Model #12AD model(3010100.0, 5000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) [PKS2-A-103] likely_intentional | handles 12AD, 125A; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 51 | GEO-002 | Model #2A42 model(20000000.0, 5000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) [PKS2-S-103] likely_intentional | handles 2A42, 2ABD; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 52 | GEO-002 | Model #3487 model(26016825.0, 5000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) [PKS2-ME-101] likely_intentional | handles 3487, 3580; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 53 | GEO-002 | Model #126D model(3000000.0, 10000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) [PKS2-A-103] likely_intentional | handles 126D, 12AF; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 54 | GEO-002 | Model #12AF model(3010100.0, 10000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) [PKS2-A-103] likely_intentional | handles 12AF, 126E; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 55 | GEO-002 | Model #2A45 model(20000000.0, 10000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) [PKS2-S-103] likely_intentional | handles 2A45, 2ABF; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 56 | GEO-002 | Model #1281 model(3000000.0, 15000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) [PKS2-A-103] likely_intentional | handles 1281, 12B1; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 57 | GEO-002 | Model #12B1 model(3010100.0, 15000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) [PKS2-A-103] likely_intentional | handles 12B1, 1282; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 58 | GEO-002 | Model #2A48 model(20000000.0, 15000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) [PKS2-S-103] likely_intentional | handles 2A48, 2AC1; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 59 | GEO-002 | Model #EC1 model(2018410.2, 13729.0) | collinear overlap 1000 mm (X-BASE / A-WALL-CUT) [PKS2-A-102] likely_intentional | handles EC1, EC2; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 60 | GEO-002 | Model #123E model(3010000.0, 15600.0) | collinear overlap 15600 mm (A-CUT / A-ROOF) [PKS2-A-103] likely_intentional | handles 123E, 123D; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 61 | GEO-002 | Model #123D model(3010000.0, 15300.0) | collinear overlap 300 mm (A-ROOF / E-CABLE) [PKS2-A-103] likely_intentional | handles 123D, 12A9; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 62 | GEO-002 | Model #229B model(14239875.0, -500.0) | collinear overlap 250 mm (A-CUT / A-CUT) [PKS2-A-502] probable_defect | handles 229B, 37AD; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 63 | GEO-002 | Model #2AC5 model(20007250.0, -3846.0) | collinear overlap 150 mm (S-REBAR / A-CUT) [PKS2-S-103] likely_intentional | handles 2AC5, 2AB2; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 64 | GEO-002 | Model #2AB2 model(20007325.0, -3846.0) | collinear overlap 75 mm (A-CUT / A-VIS) [PKS2-S-103] likely_intentional | handles 2AB2, 2A5D; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 65 | GEO-002 | Model #2A5D model(20010050.0, -3846.0) | collinear overlap 75 mm (A-VIS / A-CUT) [PKS2-S-103] likely_intentional | handles 2A5D, 2AB8; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 66 | GEO-002 | Model #321C model(24360300.0, 175.0) | collinear overlap 270 mm (A-CUT / A-CUT) [PKS2-S-504] probable_defect | handles 321C, 321D; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 67 | GEO-002 | Model #321E model(24360570.0, 350.0) | collinear overlap 270 mm (A-CUT / A-CUT) [PKS2-S-504] probable_defect | handles 321E, 321F; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 68 | GEO-002 | Model #3220 model(24360840.0, 525.0) | collinear overlap 270 mm (A-CUT / A-CUT) [PKS2-S-504] probable_defect | handles 3220, 3221; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 69 | GEO-002 | Model #3394 model(25360000.0, 1050.0) | collinear overlap 175 mm (A-VIS / A-VIS-FINE) [PKS2-S-505] likely_intentional | handles 3394, 3397; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 70 | GEO-002 | Model #3397 model(25365975.0, 1050.0) | collinear overlap 175 mm (A-VIS-FINE / A-VIS) [PKS2-S-505] likely_intentional | handles 3397, 3395; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 71 | GEO-002 | Model #1B83 model(10000050.0, 4200.0) | collinear overlap 25 mm (A-CUT / A-CUT) [PKS2-A-301] probable_defect | handles 1B83, 1B81; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 72 | GEO-002 | Model #179B model(7007250.0, 8100.0) | collinear overlap 150 mm (A-VIS-FINE / A-VIS-FINE) [PKS2-A-202] probable_defect | handles 179B, 179F; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 73 | GEO-002 | Model #179C model(7007250.0, 4900.0) | collinear overlap 150 mm (A-VIS-FINE / A-VIS-FINE) [PKS2-A-202] probable_defect | handles 179C, 17A0; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 74 | GEO-002 | Model #1A02 model(8988030.0, 4900.0) | collinear overlap 1600 mm (A-VIS-FINE / A-VIS) [PKS2-A-204] likely_intentional | handles 1A02, 1A40; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 75 | GEO-002 | Model #1A40 model(8989550.0, 4900.0) | collinear overlap 1020 mm (A-VIS / A-VIS) [PKS2-A-204] probable_defect | handles 1A40, 1A03; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 76 | GEO-002 | Model #1D0D model(11003846.0, 4900.0) | collinear overlap 14850 mm (A-VIS-FINE / A-VIS) [PKS2-A-302] likely_intentional | handles 1D0D, 1CF8; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 77 | GEO-002 | Model #1CF8 model(10986694.8, 4900.0) | collinear overlap 155 mm (A-VIS / A-FURN-PPL) [PKS2-A-302] likely_intentional | handles 1CF8, 1E22; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 78 | GEO-002 | Model #21B5 model(14001200.0, 4900.0) | collinear overlap 1100 mm (A-VIS / A-ANNO) [PKS2-A-502] likely_intentional | handles 21B5, 2255; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 79 | GEO-002 | Model #2257 model(14002550.0, 4900.0) | collinear overlap 150 mm (A-ANNO / A-TEXT) [PKS2-A-502] likely_intentional | handles 2257, 21D0; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 80 | GEO-002 | Model #1686 model(5991650.0, 5800.0) | collinear overlap 600 mm (A-VIS / A-VIS) [PKS2-A-201] probable_defect | handles 1686, 1682; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| … | | | 294 more in CAD_QA_RESULT.json | | |

### INFO (44)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-006 | Model | 1 unused layers | A-FURN-PARK |  |
| 2 | TXT-006 | Model | style 'ISO': 'arial.ttf' rendered with metric-compatible 'Liberation Sans' | same advance widths; glyph shapes differ slightly |  |
| 3 | GEO-006 | Model #D68 model(999050.0, 5860.0) | coincident segments on different layer/linetype: ["('A-ROOF-HID', 'BYLAYER')", "('A-STAIR', 'BYLAYER')"] | handles ['D68', 'D5B'] endpoints (999050,5860)-(1000050,5860) |  |
| 4 | GEO-006 | Model #123E model(3010000.0, -4000.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-ROOF', 'BYLAYER')"] | handles ['123E', '123C'] endpoints (3010000,-4000)-(3010000,15600) |  |
| 5 | GEO-006 | Model #1B38 model(10000200.0, 4900.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1B38', '1B36'] endpoints (10000200,4900)-(10017250,4900) |  |
| 6 | GEO-006 | Model #1D0D model(10984846.0, 4900.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1D0D', '1D0B'] endpoints (10984846,4900)-(10999696,4900) |  |
| 7 | GEO-006 | Model #20D4 model(13122350.0, -500.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['20D4', '20D3'] endpoints (13122350,-500)-(13122350,500) |  |
| 8 | GEO-006 | Model #20E1 model(13125860.0, -500.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['20E1', '20F0'] endpoints (13125860,-500)-(13125860,500) |  |
| 9 | GEO-006 | Model #20E2 model(13126860.0, -500.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['20E2', '20F1'] endpoints (13126860,-500)-(13126860,500) |  |
| 10 | GEO-006 | Model #20EF model(13130370.0, -500.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['20EF', '20F2'] endpoints (13130370,-500)-(13130370,500) |  |
| 11 | GEO-006 | Model #240D model(15360000.0, 0.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['240D', '37BD'] endpoints (15360000,0)-(15361200,0) |  |
| 12 | GEO-006 | Model #3762 model(7004675.0, 4850.0) | coincident segments on different layer/linetype: ["('A-HID', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['3762', '17A4'] endpoints (7004675,4850)-(7004675,8300) |  |
| 13 | GEO-006 | Model #3768 model(7005850.0, 4850.0) | coincident segments on different layer/linetype: ["('A-HID', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['3768', '17A4'] endpoints (7005850,4850)-(7005850,8300) |  |
| 14 | GEO-006 | Model #3792 model(12361177.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['3792', '1EEE'] endpoints (12361177,0)-(12361177,2270) |  |
| 15 | GEO-006 | Model #3796 model(12600125.0, -40.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['3796', '1F7B'] endpoints (12600125,-40)-(12600125,-10) |  |
| 16 | GEO-006 | Model #37BA model(15120125.0, -40.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['37BA', '234F'] endpoints (15120125,-40)-(15120125,-10) |  |
| 17 | GEO-006 | Model #123D model(3010000.0, 15600.0) | coincident segments on different layer/linetype: ["('A-ROOF', 'BYLAYER')", "('E-CABLE', 'BYLAYER')"] | handles ['123D', '12A9'] endpoints (3010000,15600)-(3017800,15600) |  |
| 18 | GEO-006 | Model #19FF model(9002846.0, 4850.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['19FF', '1A00'] endpoints (9002846,4850)-(9002846,8300) |  |
| 19 | GEO-006 | Model #1B0A model(9999825.0, -50.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1B0A', '1B0C'] endpoints (9999825,-50)-(10017375,-50) |  |
| 20 | GEO-006 | Model #1CD2 model(10984825.0, -50.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1CD2', '1CD4'] endpoints (10984825,-50)-(11000175,-50) |  |
| 21 | GEO-006 | Model #1EC7 model(12240030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1EC7', '1EC8'] endpoints (12240030,0)-(12240970,0) |  |
| 22 | GEO-006 | Model #1EC7 model(12240970.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1EC7', '1EC8'] endpoints (12240970,0)-(12240970,2270) |  |
| 23 | GEO-006 | Model #1EC7 model(12240030.0, 2270.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1EC7', '1EC8'] endpoints (12240030,2270)-(12240970,2270) |  |
| 24 | GEO-006 | Model #1EC7 model(12240030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1EC7', '1EC8'] endpoints (12240030,0)-(12240030,2270) |  |
| 25 | GEO-006 | Model #1EEE model(12360030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1EEE', '1EEF'] endpoints (12360030,0)-(12360030,2270) |  |
| 26 | GEO-006 | Model #1F16 model(12480030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1F16', '1F17'] endpoints (12480030,0)-(12480870,0) |  |
| 27 | GEO-006 | Model #1F16 model(12480870.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1F16', '1F17'] endpoints (12480870,0)-(12480870,2270) |  |
| 28 | GEO-006 | Model #1F16 model(12480030.0, 2270.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1F16', '1F17'] endpoints (12480030,2270)-(12480870,2270) |  |
| 29 | GEO-006 | Model #1F16 model(12480030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1F16', '1F17'] endpoints (12480030,0)-(12480030,2270) |  |
| 30 | GEO-006 | Model #1F74 model(12600125.0, -120.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['1F74', '1F76'] endpoints (12600125,-120)-(12600125,-40) |  |
| 31 | GEO-006 | Model #1F74 model(12600025.0, -120.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['1F74', '1F75'] endpoints (12600025,-120)-(12600025,-40) |  |
| 32 | GEO-006 | Model #21A4 model(14000175.0, -50.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['21A4', '21A6'] endpoints (14000175,-50)-(14002300,-50) |  |
| 33 | GEO-006 | Model #2284 model(14119980.0, 210.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2284', '2285'] endpoints (14119980,210)-(14120300,210) |  |
| 34 | GEO-006 | Model #2348 model(15120125.0, -300.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2348', '234A'] endpoints (15120125,-300)-(15120125,-40) |  |
| 35 | GEO-006 | Model #2348 model(15120025.0, -300.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2348', '2349'] endpoints (15120025,-300)-(15120025,-40) |  |
| 36 | GEO-006 | Model #24BF model(16000025.0, -40.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['24BF', '24C0'] endpoints (16000025,-40)-(16000025,400) |  |
| 37 | GEO-006 | Model #2505 model(16120125.0, -200.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2505', '2507'] endpoints (16120125,-200)-(16120125,450) |  |
| 38 | GEO-006 | Model #2505 model(16120025.0, -200.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2505', '2506'] endpoints (16120025,-200)-(16120025,450) |  |
| 39 | GEO-006 | Model #256B model(16359450.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['256B', '256C'] endpoints (16359450,12)-(16359680,12) |  |
| 40 | GEO-006 | Model #256C model(16359680.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['256C', '256F'] endpoints (16359680,12)-(16359680,52) |  |
| 41 | GEO-006 | Model #256D model(16360320.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['256D', '256E'] endpoints (16360320,12)-(16360550,12) |  |
| 42 | GEO-006 | Model #256E model(16360320.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['256E', '2570'] endpoints (16360320,12)-(16360320,52) |  |
| 43 | GEO-006 | Model #2573 model(16359705.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['2573', '2574'] endpoints (16359705,12)-(16360295,12) |  |
| 44 | GEO-006 | Model #2F7A model(22239875.0, 0.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2F7A', '2F7B'] endpoints (22239875,0)-(22242100,0) |  |

## Engineering / coordination findings (qualified human decides)

None.

## Not checked automatically / requires a human

- **GEO-006** Coincident segments on different layer/linetype/colour (possible intentional overlap) reviewed — MANUAL_REVIEW: 42 cross-layer coincident groups; not modified by cleanup; human review
- **AI-001** Construction detail completeness review — NOT_CHECKED: no AI review supplied (see CAD_REVIEWER.md); not executed
- **AI-002** Missing annotation / callout plausibility review — NOT_CHECKED: no AI review supplied (see CAD_REVIEWER.md); not executed
- **NAT-001** Native AutoCAD/BricsCAD plot of the DWG (CTB/STB, SHX fonts) matches the PDF — NOT_CHECKED: no AutoCAD/BricsCAD in this environment: native DWG plot, CTB/STB and SHX fonts not verified
- **HUM-001** Structural design & calculations approved by licensed engineer — MANUAL_REVIEW: no valid signed approval
- **HUM-002** Level 2 technical QC signed (§23) — MANUAL_REVIEW: no valid signed approval
- **HUM-003** Level 3 final approval / IFC release authorised (§23) — MANUAL_REVIEW: no valid signed approval
- **HUM-004** Human visual audit of every sheet at print size signed (A2) — MANUAL_REVIEW: no valid signed approval
- **CRD-002** Levels / grids consistent across disciplines — MANUAL_REVIEW: no valid signed approval (coordination REQUIRED: multi-discipline set)

## Release conditions

- CRITICAL/HIGH = 0 required for IFC. MEDIUM must be corrected or formally accepted.
- HUM-001/002/003 must be recorded by authorised persons in an approvals file; this engine and AI never record them.
- PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).
