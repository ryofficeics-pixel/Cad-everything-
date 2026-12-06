# CAD QA REPORT — PKS2-SET-REV00.dxf

Date 2026-12-06 · target status **IFA** · engine icsqa (ICS-ENG-CAD-STD-001 Rev00 + A1)

## VERDICT: **CONDITIONAL PASS**  ·  Score 85/100  ·  IFC release: **BLOCKED**

## HARDCORE VISUAL AUDIT (A2): **PASS**  ·  RELEASE (any issue): **BLOCKED**

> A2: no sheet may be released (IFR/IFA/IFC) until every HVA rule has zero findings AND HUM-004 (human visual audit of each sheet at print size, 174 zoom tiles in `tiles/`) is recorded.

> PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).

| CRITICAL | HIGH | MEDIUM | LOW | INFO |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 393 | 49 |

Run **QA-20261206T020716-3a1094** · build **B-20261206T020637Z-2c7adb** (PASS (files under test are the build's outputs)) · commit `b7923bc9cc46` · started 2026-12-06T02:07:16+00:00

Findings: **442** · checks executed 58/67 (86.6%) · sheets auto-inspected 29/29 · sheets human-signed-off 0/29 · previews 29 · finding crops 0

> Score = quality index (all findings counted, capped per rule; CRITICAL caps it at 49, HIGH at 69, MEDIUM at 89). It is not an approval and never overrides the counts above.

Source files unchanged after run: **YES** (sha256 before/after; engine works on copies; no automated fixes applied). Run time 32.6 s.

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
| PKS2-A-101 | 0 | 0 | 0 | 6 | 2 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-102 | 0 | 0 | 0 | 21 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-103 | 0 | 0 | 0 | 11 | 2 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-104 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-105 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-201 | 0 | 0 | 0 | 13 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-202 | 0 | 0 | 0 | 15 | 2 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-203 | 0 | 0 | 0 | 17 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-204 | 0 | 0 | 0 | 20 | 1 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-301 | 0 | 0 | 0 | 32 | 4 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-302 | 0 | 0 | 0 | 38 | 3 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-401 | 0 | 0 | 0 | 15 | 13 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-501 | 0 | 0 | 0 | 12 | 4 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-502 | 0 | 0 | 0 | 26 | 2 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-503 | 0 | 0 | 0 | 18 | 4 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-504 | 0 | 0 | 0 | 29 | 8 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-A-601 | 0 | 0 | 0 | 5 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-101 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-102 | 0 | 0 | 0 | 6 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-103 | 0 | 0 | 0 | 28 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-501 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-502 | 0 | 0 | 0 | 12 | 1 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-503 | 0 | 0 | 0 | 11 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-504 | 0 | 0 | 0 | 19 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-S-505 | 0 | 0 | 0 | 14 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-ME-101 | 0 | 0 | 0 | 2 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-ME-102 | 0 | 0 | 0 | 0 | 0 | PASS | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| PKS2-ME-501 | 0 | 0 | 0 | 4 | 0 | PASS, LOW open | NOT_CHECKED | PENDING (HUM-004 signed review required) |
| (model space, outside every viewport) | 0 | 0 | 0 | 3 | 3 | - | - | - |

## Gate classes (rule status, separated)

- Mandatory FAILs (each forces verdict FAIL): 0
- Tolerated (explicitly permitted exceptions, cap at CONDITIONAL PASS): LAY-004 (3), GEO-003 (10), GEO-002 (291), DIM-002 (89)
- Informational (no effect): LAY-006 (1), GEO-006 (46)
- Deterministic/visual NOT_CHECKED: none

## Build provenance

- origin **local**, official **False**, build commit `b7923bc9cc46`, built from dirty source: False, stale: no
- whole build set (DXF/DWG/PDF/3D) hash-checked: all outputs match BUILD_MANIFEST
- reviewed evidence for approvals: not supplied

## Native-CAD / delivery readiness (automated facts; native CAD NOT CHECKED)

- DWG round-trip: PASS — 30 layouts, 37 layers, entity counts preserved [automated (cadcraft-cli DWG->DXF + ezdxf); not native CAD]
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
| TXT-001 | PASS | 0 | Printed text height >= 1.8 mm (incl. dimension text) | 2427 printed text instances |
| TXT-002 | PASS | 0 | Text styles use approved fonts | only styles referenced by printed text |
| TXT-006 | PASS | 2 | Printed fonts available (no substitution with other metrics) and every glyph present | 2 styles, 83 distinct characters |
| XSH-001 | PASS | 0 | Title-block entries common to the set present on every sheet (cross-sheet consistency) | 29 sheets compared |
| TXT-003 | PASS | 0 | No overlapping text (printed) |  |
| TXT-004 | PASS | 0 | Model text not visible in any viewport |  |
| TXT-005 | PASS | 0 | No stretched text (width factor 1.0) |  |
| DIM-003 | PASS | 0 | One approved dimension style in use | 221 dimensions |
| DIM-008 | PASS | 0 | Dimension, extension, leader and annotation lines plot at 0.00 mm (STD A3) |  |
| CRD-001 | PASS | 0 | Sheet references in callouts/notes point to sheets in the set |  |
| GEO-003 | FAIL | 10 | No zero-length geometry | 5718 segments scanned |
| GEO-001 | PASS | 0 | No exact duplicate geometry | 0 same-line duplicate groups (tol 1.0 mm) |
| GEO-006 | MANUAL_REVIEW | 46 | Coincident segments on different layer/linetype/colour (possible intentional overlap) reviewed | 46 cross-layer coincident groups; not modified by cleanup; human review |
| GEO-002 | FAIL | 291 | No collinear overlapping segments |  |
| GEO-004 | PASS | 0 | Hatch pattern prints with spacing >= 0.8 mm |  |
| GEO-005 | PASS | 0 | Cross-discipline clash candidates (needs human confirmation) | 349 closed outlines in disciplines ['E', 'FP', 'M', 'S'] |
| DIM-001 | PASS | 0 | Dimension override text equals measured geometry | 221 dims, 0 with override text |
| DIM-002 | FAIL | 89 | Dimension defpoints lie on drawn geometry | 221 linear dims; endpoint must lie within 5.0 mm of a vertex or segment |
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

### LOW (393)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-004 | Model #7B1 | 45 entities with explicit linetype in Model (layers A-ANNO, A-SYMB, S-COL-STEEL) | first #7B1 DIMENSION linetype=Continuous | Set colour/lineweight/linetype to ByLayer. |
| 2 | LAY-004 | Model #7BB | 28 entities with explicit lineweight in Model (layers S-COL-STEEL) | first #7BB INSERT lineweight=9 | Set colour/lineweight/linetype to ByLayer. |
| 3 | LAY-004 | Model #11D4 | 155 entities with explicit color in Model (layers A-HATCH, X-BASE) | first #11D4 HATCH color=7 | Set colour/lineweight/linetype to ByLayer. |
| 4 | GEO-003 | Model #7DC model(1009249.7, 229.4) | zero-length segment on A-WALL-CUT [PKS2-A-101] | start=end=(1009249.7,229.4) | Delete zero-length geometry. |
| 5 | GEO-003 | Model #1850 model(8009429.0, 2100.0) | zero-length segment on A-VIS [PKS2-A-203] | start=end=(8009429.0,2100.0) | Delete zero-length geometry. |
| 6 | GEO-003 | Model #1858 model(8013729.0, 4200.0) | zero-length segment on A-VIS [PKS2-A-203] | start=end=(8013729.0,4200.0) | Delete zero-length geometry. |
| 7 | GEO-003 | Model #1981 model(8994350.0, 2100.0) | zero-length segment on A-VIS [PKS2-A-204] | start=end=(8994350.0,2100.0) | Delete zero-length geometry. |
| 8 | GEO-003 | Model #1989 model(8990050.0, 4200.0) | zero-length segment on A-VIS [PKS2-A-204] | start=end=(8990050.0,4200.0) | Delete zero-length geometry. |
| 9 | GEO-003 | Model #1F28 model(13005650.0, 2100.0) | zero-length segment on A-VIS [PKS2-A-501] | start=end=(13005650.0,2100.0) | Delete zero-length geometry. |
| 10 | GEO-003 | Model #1F30 model(13009950.0, 4200.0) | zero-length segment on A-VIS [PKS2-A-501] | start=end=(13009950.0,4200.0) | Delete zero-length geometry. |
| 11 | GEO-003 | Model #255E model(16989037.0, 2918.1) | zero-length segment on A-VIS [PKS2-A-601] | start=end=(16989037.0,2918.1) | Delete zero-length geometry. |
| 12 | GEO-003 | Model #2626 model(17000000.0, 3547.8) | zero-length segment on A-VIS [PKS2-A-601] | start=end=(17000000.0,3547.8) | Delete zero-length geometry. |
| 13 | GEO-003 | Model #31DF model(25120330.0, 60.0) | zero-length segment on S-REBAR [PKS2-S-505] | start=end=(25120330.0,60.0) | Delete zero-length geometry. |
| 14 | GEO-002 | Model #1193 model(3000000.0, 0.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) [PKS2-A-103] likely_intentional | handles 1193, 11F8; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 15 | GEO-002 | Model #11F8 model(3007225.0, 0.0) | collinear overlap 1250 mm (S-BEAM-HID / A-VIS) [PKS2-A-103] likely_intentional | handles 11F8, 11D5; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 16 | GEO-002 | Model #156A model(5981690.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) [PKS2-A-201] likely_intentional | handles 156A, 15DF; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 17 | GEO-002 | Model #15DE model(5982975.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) [PKS2-A-201] probable_defect | handles 15DE, 15A6; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 18 | GEO-002 | Model #15A3 model(6000050.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) [PKS2-A-201] probable_defect | handles 15A3, 15C2; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 19 | GEO-002 | Model #16AF model(6999000.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) [PKS2-A-202] likely_intentional | handles 16AF, 171C; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 20 | GEO-002 | Model #16E8 model(6999950.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) [PKS2-A-202] probable_defect | handles 16E8, 171D; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 21 | GEO-002 | Model #16EB model(7017360.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) [PKS2-A-202] probable_defect | handles 16EB, 1739; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 22 | GEO-002 | Model #17E9 model(7999825.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) [PKS2-A-203] likely_intentional | handles 17E9, 1821; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 23 | GEO-002 | Model #1910 model(8985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) [PKS2-A-204] likely_intentional | handles 1910, 194B; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 24 | GEO-002 | Model #1A49 model(9999050.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) [PKS2-A-301] likely_intentional | handles 1A49, 1ACC; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 25 | GEO-002 | Model #1A4B model(10014830.7, 0.0) | collinear overlap 155 mm (A-VIS / A-FURN-PPL) [PKS2-A-301] likely_intentional | handles 1A4B, 1B85; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 26 | GEO-002 | Model #1C10 model(10985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) [PKS2-A-302] likely_intentional | handles 1C10, 1C20; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 27 | GEO-002 | Model #1C20 model(10984825.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) [PKS2-A-302] probable_defect | handles 1C20, 1C12; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 28 | GEO-002 | Model #1C12 model(10990175.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) [PKS2-A-302] probable_defect | handles 1C12, 1C1D; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 29 | GEO-002 | Model #1C62 model(11005300.0, 0.0) | collinear overlap 700 mm (A-HID / A-TEXT) [PKS2-A-302] likely_intentional | handles 1C62, 1C81; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 30 | GEO-002 | Model #1E06 model(12240000.0, 0.0) | collinear overlap 1000 mm (A-GRND / A-CUT) [PKS2-A-401] likely_intentional | handles 1E06, 1DE2; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 31 | GEO-002 | Model #1DE2 model(12240030.0, 0.0) | collinear overlap 940 mm (A-CUT / A-VIS) [PKS2-A-401] likely_intentional | handles 1DE2, 1DE3; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 32 | GEO-002 | Model #1E2E model(12360000.0, 0.0) | collinear overlap 1207 mm (A-GRND / A-CUT) [PKS2-A-401] likely_intentional | handles 1E2E, 1E09; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 33 | GEO-002 | Model #1E09 model(12360030.0, 0.0) | collinear overlap 768 mm (A-CUT / A-VIS-FINE) [PKS2-A-401] likely_intentional | handles 1E09, 1E0B; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 34 | GEO-002 | Model #1E0B model(12360030.0, 0.0) | collinear overlap 768 mm (A-VIS-FINE / A-VIS) [PKS2-A-401] likely_intentional | handles 1E0B, 1E0A; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 35 | GEO-002 | Model #1E0A model(12360798.5, 0.0) | collinear overlap 379 mm (A-VIS / A-VIS-FINE) [PKS2-A-401] likely_intentional | handles 1E0A, 35E1; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 36 | GEO-002 | Model #1E55 model(12480000.0, 0.0) | collinear overlap 900 mm (A-GRND / A-CUT) [PKS2-A-401] likely_intentional | handles 1E55, 1E31; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 37 | GEO-002 | Model #1E31 model(12480030.0, 0.0) | collinear overlap 840 mm (A-CUT / A-VIS) [PKS2-A-401] likely_intentional | handles 1E31, 1E32; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 38 | GEO-002 | Model #1E99 model(12600034.0, 0.0) | collinear overlap 6 mm (A-CUT / A-VIS) [PKS2-A-401] likely_intentional | handles 1E99, 1E9B; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 39 | GEO-002 | Model #1F44 model(13002250.0, 0.0) | collinear overlap 350 mm (A-GRND / A-CUT) [PKS2-A-501] likely_intentional | handles 1F44, 1F43; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 40 | GEO-002 | Model #21BC model(14240050.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) [PKS2-A-502] probable_defect | handles 21BC, 21BE; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 41 | GEO-002 | Model #2270 model(15120034.0, 0.0) | collinear overlap 6 mm (A-CUT / A-VIS) [PKS2-A-503] likely_intentional | handles 2270, 2272; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 42 | GEO-002 | Model #2490 model(16359705.0, 0.0) | collinear overlap 15 mm (A-VIS / A-CUT) [PKS2-A-504] likely_intentional | handles 2490, 2492; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 43 | GEO-002 | Model #2492 model(16360300.0, 0.0) | collinear overlap 15 mm (A-CUT / A-VIS) [PKS2-A-504] likely_intentional | handles 2492, 2491; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 44 | GEO-002 | Model #27E7 model(19005850.0, 0.0) | collinear overlap 1175 mm (A-GRID / A-VIS) [PKS2-S-102] likely_intentional | handles 27E7, 283F; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 45 | GEO-002 | Model #2929 model(20000000.0, 0.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) [PKS2-S-103] likely_intentional | handles 2929, 29A1; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 46 | GEO-002 | Model #2DFE model(22119000.0, 0.0) | collinear overlap 20 mm (A-TEXT / A-GRND) [PKS2-S-502] likely_intentional | handles 2DFE, 2DA8; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 47 | GEO-002 | Model #2DA8 model(22119825.0, 0.0) | collinear overlap 725 mm (A-GRND / A-CUT) [PKS2-S-502] likely_intentional | handles 2DA8, 2DB2; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 48 | GEO-002 | Model #2E19 model(22242075.0, 0.0) | collinear overlap 200 mm (A-CUT / A-CUT) [PKS2-S-502] probable_defect | handles 2E19, 2E1D; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 49 | GEO-002 | Model #2E1E model(22242075.0, 0.0) | collinear overlap 150 mm (A-VIS / A-CUT) [PKS2-S-502] likely_intentional | handles 2E1E, 2E1B; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 50 | GEO-002 | Model #2F82 model(23120075.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) [PKS2-S-503] probable_defect | handles 2F82, 2F7E; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 51 | GEO-002 | Model #362E model(23999850.0, 0.0) | collinear overlap 400 mm (A-CUT / A-CUT) [PKS2-S-504] probable_defect | handles 362E, 3065; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 52 | GEO-002 | Model #352B model(27999425.0, 0.0) | collinear overlap 50 mm (A-CUT / S-STEEL) [PKS2-ME-501] likely_intentional | handles 352B, 352E; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 53 | GEO-002 | Model #11A6 model(3000000.0, 5000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) [PKS2-A-103] likely_intentional | handles 11A6, 11FA; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 54 | GEO-002 | Model #11FA model(3010100.0, 5000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) [PKS2-A-103] likely_intentional | handles 11FA, 11A7; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 55 | GEO-002 | Model #292C model(20000000.0, 5000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) [PKS2-S-103] likely_intentional | handles 292C, 29A3; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 56 | GEO-002 | Model #331F model(26016825.0, 5000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) [PKS2-ME-101] likely_intentional | handles 331F, 33E4; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 57 | GEO-002 | Model #11BA model(3000000.0, 10000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) [PKS2-A-103] likely_intentional | handles 11BA, 11FC; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 58 | GEO-002 | Model #11FC model(3010100.0, 10000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) [PKS2-A-103] likely_intentional | handles 11FC, 11BB; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 59 | GEO-002 | Model #292F model(20000000.0, 10000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) [PKS2-S-103] likely_intentional | handles 292F, 29A5; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 60 | GEO-002 | Model #3322 model(26016825.0, 10000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) [PKS2-ME-101] likely_intentional | handles 3322, 33E7; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 61 | GEO-002 | Model #11CE model(3000000.0, 15000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) [PKS2-A-103] likely_intentional | handles 11CE, 11FE; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 62 | GEO-002 | Model #11FE model(3010100.0, 15000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) [PKS2-A-103] likely_intentional | handles 11FE, 11CF; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 63 | GEO-002 | Model #2932 model(20000000.0, 15000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) [PKS2-S-103] likely_intentional | handles 2932, 29A7; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 64 | GEO-002 | Model #15E2 model(5982625.0, 4150.0) | collinear overlap 17325 mm (A-VIS / A-VIS) [PKS2-A-201] probable_defect | handles 15E2, 15A7; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 65 | GEO-002 | Model #16EC model(7004675.0, 4150.0) | collinear overlap 4625 mm (A-VIS / A-VIS) [PKS2-A-202] probable_defect | handles 16EC, 16ED; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 66 | GEO-002 | Model #16F1 model(7010200.0, 4150.0) | collinear overlap 150 mm (A-VIS / A-VIS) [PKS2-A-202] probable_defect | handles 16F1, 16F5; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 67 | GEO-002 | Model #1826 model(8015175.0, 4150.0) | collinear overlap 404 mm (A-VIS-FINE / A-VIS) [PKS2-A-203] likely_intentional | handles 1826, 1825; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 68 | GEO-002 | Model #1825 model(8000154.0, 4150.0) | collinear overlap 15021 mm (A-VIS / A-VIS) [PKS2-A-203] probable_defect | handles 1825, 1828; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 69 | GEO-002 | Model #194F model(8984825.0, 4150.0) | collinear overlap 15350 mm (A-VIS / A-VIS) [PKS2-A-204] probable_defect | handles 194F, 194C; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 70 | GEO-002 | Model #194C model(9000000.0, 4150.0) | collinear overlap 175 mm (A-VIS / A-VIS) [PKS2-A-204] probable_defect | handles 194C, 194D; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 71 | GEO-002 | Model #1AC8 model(10017375.0, 4150.0) | collinear overlap 225 mm (A-CUT / A-CUT) [PKS2-A-301] probable_defect | handles 1AC8, 1A6D; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 72 | GEO-002 | Model #1A6D model(10000050.0, 4150.0) | collinear overlap 150 mm (A-CUT / A-CUT) [PKS2-A-301] probable_defect | handles 1A6D, 1A70; signatures equal; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 73 | GEO-002 | Model #1C3A model(10984825.0, 4150.0) | collinear overlap 21 mm (A-CUT / A-CUT) [PKS2-A-302] probable_defect | handles 1C3A, 1C2A; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 74 | GEO-002 | Model #1C2A model(11003771.0, 4150.0) | collinear overlap 4000 mm (A-CUT / A-VIS-FINE) [PKS2-A-302] likely_intentional | handles 1C2A, 1C5F; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 75 | GEO-002 | Model #1C5F model(11003846.0, 4150.0) | collinear overlap 75 mm (A-VIS-FINE / A-CUT) [PKS2-A-302] likely_intentional | handles 1C5F, 1C42; signatures differ; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 76 | GEO-002 | Model #20D4 model(14000050.0, 4150.0) | collinear overlap 50 mm (A-CUT / A-CUT) [PKS2-A-502] probable_defect | handles 20D4, 20DA; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 77 | GEO-002 | Model #20DA model(14002300.0, 4150.0) | collinear overlap 100 mm (A-CUT / A-CUT) [PKS2-A-502] probable_defect | handles 20DA, 20D6; signatures equal; partial; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 78 | GEO-002 | Model #20D6 model(14000200.0, 4150.0) | collinear overlap 2100 mm (A-CUT / A-VIS) [PKS2-A-502] likely_intentional | handles 20D6, 20D7; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 79 | GEO-002 | Model #EAB model(2018410.2, 13729.0) | collinear overlap 1000 mm (X-BASE / A-WALL-CUT) [PKS2-A-102] likely_intentional | handles EAB, EAC; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| 80 | GEO-002 | Model #10CD model(2000000.1, 15183.3) | collinear overlap 100 mm (A-GRID / A-WALL-CUT) [PKS2-A-102] likely_intentional | handles 10CD, E6C; signatures differ; contained; tol 1.0 mm | Merge/trim overlapping collinear segments. |
| … | | | 313 more in CAD_QA_RESULT.json | | |

### INFO (49)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-006 | Model | 1 unused layers | A-FURN-PARK |  |
| 2 | TXT-006 | Model | style 'ISO': 'arial.ttf' rendered with metric-compatible 'Liberation Sans' | same advance widths; glyph shapes differ slightly |  |
| 3 | TXT-006 | Model | style 'PDF ArialMT': 'arial.ttf' rendered with metric-compatible 'Liberation Sans' | same advance widths; glyph shapes differ slightly |  |
| 4 | GEO-006 | Model #DA0 model(999050.0, 5650.0) | coincident segments on different layer/linetype: ["('A-ROOF-HID', 'BYLAYER')", "('A-STAIR', 'BYLAYER')"] | handles ['DA0', 'D9F'] endpoints (999050,5650)-(1000050,5650) |  |
| 5 | GEO-006 | Model #DB6 model(1017410.0, 9429.0) | coincident segments on different layer/linetype: ["('A-ROOF-HID', 'BYLAYER')", "('A-STAIR', 'BYLAYER')"] | handles ['DB6', 'DB5'] endpoints (1017410,9429)-(1018410,9429) |  |
| 6 | GEO-006 | Model #118B model(3010000.0, -4000.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-ROOF', 'BYLAYER')"] | handles ['118B', '1189'] endpoints (3010000,-4000)-(3010000,15600) |  |
| 7 | GEO-006 | Model #1A78 model(10000200.0, 8000.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1A78', '1A77'] endpoints (10000200,8000)-(10017250,8000) |  |
| 8 | GEO-006 | Model #1A79 model(10000200.0, 4200.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1A79', '1A77'] endpoints (10000200,4200)-(10017250,4200) |  |
| 9 | GEO-006 | Model #1ADA model(10017410.0, 4200.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1ADA', '1ADB'] endpoints (10017410,4200)-(10018410,4200) |  |
| 10 | GEO-006 | Model #1C4C model(10984846.0, 8000.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1C4C', '1C4B'] endpoints (10984846,8000)-(10999696,8000) |  |
| 11 | GEO-006 | Model #1C4D model(10984846.0, 4200.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1C4D', '1C4B'] endpoints (10984846,4200)-(10999696,4200) |  |
| 12 | GEO-006 | Model #1FFB model(13122350.0, -500.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1FFB', '1FFA'] endpoints (13122350,-500)-(13122350,500) |  |
| 13 | GEO-006 | Model #2006 model(13125650.0, -500.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['2006', '2013'] endpoints (13125650,-500)-(13125650,500) |  |
| 14 | GEO-006 | Model #2007 model(13126650.0, -500.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['2007', '2014'] endpoints (13126650,-500)-(13126650,500) |  |
| 15 | GEO-006 | Model #2012 model(13129950.0, -500.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['2012', '2015'] endpoints (13129950,-500)-(13129950,500) |  |
| 16 | GEO-006 | Model #232C model(15360000.0, 0.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['232C', '360D'] endpoints (15360000,0)-(15361200,0) |  |
| 17 | GEO-006 | Model #35B2 model(7004675.0, 4150.0) | coincident segments on different layer/linetype: ["('A-HID', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['35B2', '16FC'] endpoints (7004675,4150)-(7004675,8200) |  |
| 18 | GEO-006 | Model #35B8 model(7005850.0, 4150.0) | coincident segments on different layer/linetype: ["('A-HID', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['35B8', '16FC'] endpoints (7005850,4150)-(7005850,8200) |  |
| 19 | GEO-006 | Model #35E2 model(12361177.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['35E2', '1E0A'] endpoints (12361177,0)-(12361177,2270) |  |
| 20 | GEO-006 | Model #35E6 model(12600125.0, -40.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['35E6', '1E97'] endpoints (12600125,-40)-(12600125,-10) |  |
| 21 | GEO-006 | Model #360A model(15120125.0, -40.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['360A', '226E'] endpoints (15120125,-40)-(15120125,-10) |  |
| 22 | GEO-006 | Model #118A model(3010000.0, 15600.0) | coincident segments on different layer/linetype: ["('A-ROOF', 'BYLAYER')", "('E-CABLE', 'BYLAYER')"] | handles ['118A', '11F6'] endpoints (3010000,15600)-(3017800,15600) |  |
| 23 | GEO-006 | Model #194E model(9002846.0, 4150.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['194E', '194F'] endpoints (9002846,4150)-(9002846,8200) |  |
| 24 | GEO-006 | Model #1A4B model(9999825.0, -50.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1A4B', '1A4D'] endpoints (9999825,-50)-(10017375,-50) |  |
| 25 | GEO-006 | Model #1C12 model(10984825.0, -50.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1C12', '1C14'] endpoints (10984825,-50)-(11000175,-50) |  |
| 26 | GEO-006 | Model #1DE3 model(12240030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1DE3', '1DE4'] endpoints (12240030,0)-(12240970,0) |  |
| 27 | GEO-006 | Model #1DE3 model(12240970.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1DE3', '1DE4'] endpoints (12240970,0)-(12240970,2270) |  |
| 28 | GEO-006 | Model #1DE3 model(12240030.0, 2270.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1DE3', '1DE4'] endpoints (12240030,2270)-(12240970,2270) |  |
| 29 | GEO-006 | Model #1DE3 model(12240030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1DE3', '1DE4'] endpoints (12240030,0)-(12240030,2270) |  |
| 30 | GEO-006 | Model #1E0A model(12360030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1E0A', '1E0B'] endpoints (12360030,0)-(12360030,2270) |  |
| 31 | GEO-006 | Model #1E32 model(12480030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1E32', '1E33'] endpoints (12480030,0)-(12480870,0) |  |
| 32 | GEO-006 | Model #1E32 model(12480870.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1E32', '1E33'] endpoints (12480870,0)-(12480870,2270) |  |
| 33 | GEO-006 | Model #1E32 model(12480030.0, 2270.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1E32', '1E33'] endpoints (12480030,2270)-(12480870,2270) |  |
| 34 | GEO-006 | Model #1E32 model(12480030.0, 0.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['1E32', '1E33'] endpoints (12480030,0)-(12480030,2270) |  |
| 35 | GEO-006 | Model #1E90 model(12600125.0, -120.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['1E90', '1E92'] endpoints (12600125,-120)-(12600125,-40) |  |
| 36 | GEO-006 | Model #1E90 model(12600025.0, -120.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['1E90', '1E91'] endpoints (12600025,-120)-(12600025,-40) |  |
| 37 | GEO-006 | Model #20C6 model(14000175.0, -50.0) | coincident segments on different layer/linetype: ["('A-VIS', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['20C6', '20C8'] endpoints (14000175,-50)-(14002300,-50) |  |
| 38 | GEO-006 | Model #21A3 model(14119980.0, 210.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['21A3', '21A4'] endpoints (14119980,210)-(14120300,210) |  |
| 39 | GEO-006 | Model #2267 model(15120125.0, -300.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2267', '2269'] endpoints (15120125,-300)-(15120125,-40) |  |
| 40 | GEO-006 | Model #2267 model(15120025.0, -300.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2267', '2268'] endpoints (15120025,-300)-(15120025,-40) |  |
| 41 | GEO-006 | Model #23DE model(16000025.0, -40.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['23DE', '23DF'] endpoints (16000025,-40)-(16000025,400) |  |
| 42 | GEO-006 | Model #2424 model(16120125.0, -200.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2424', '2426'] endpoints (16120125,-200)-(16120125,450) |  |
| 43 | GEO-006 | Model #2424 model(16120025.0, -200.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2424', '2425'] endpoints (16120025,-200)-(16120025,450) |  |
| 44 | GEO-006 | Model #248A model(16359450.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['248A', '248B'] endpoints (16359450,12)-(16359680,12) |  |
| 45 | GEO-006 | Model #248B model(16359680.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['248B', '248E'] endpoints (16359680,12)-(16359680,52) |  |
| 46 | GEO-006 | Model #248C model(16360320.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['248C', '248D'] endpoints (16360320,12)-(16360550,12) |  |
| 47 | GEO-006 | Model #248D model(16360320.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['248D', '248F'] endpoints (16360320,12)-(16360320,52) |  |
| 48 | GEO-006 | Model #2492 model(16359705.0, 12.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS-FINE', 'BYLAYER')"] | handles ['2492', '2493'] endpoints (16359705,12)-(16360295,12) |  |
| 49 | GEO-006 | Model #2E1D model(22239900.0, 0.0) | coincident segments on different layer/linetype: ["('A-CUT', 'BYLAYER')", "('A-VIS', 'BYLAYER')"] | handles ['2E1D', '2E1E'] endpoints (22239900,0)-(22242075,0) |  |

## Engineering / coordination findings (qualified human decides)

None.

## Not checked automatically / requires a human

- **GEO-006** Coincident segments on different layer/linetype/colour (possible intentional overlap) reviewed — MANUAL_REVIEW: 46 cross-layer coincident groups; not modified by cleanup; human review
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
