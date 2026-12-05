# CAD QA REPORT — PKS2-SET-REV00.dxf

Date 2026-12-05 · target status **IFA** · engine icsqa (ICS-ENG-CAD-STD-001 Rev00 + A1)

## VERDICT: **CONDITIONAL PASS**  ·  Score 93/100  ·  IFC release: **BLOCKED**

## HARDCORE VISUAL AUDIT (A2): **PASS**  ·  RELEASE (any issue): **BLOCKED**

> A2: no sheet may be released (IFR/IFA/IFC) until every HVA rule has zero findings AND HUM-004 (human visual audit of each sheet at print size, 156 zoom tiles in `tiles/`) is recorded.

> PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).

| CRITICAL | HIGH | MEDIUM | LOW | INFO |
|---:|---:|---:|---:|---:|
| 0 | 0 | 57 | 337 | 1 |

Source files unchanged after run: **YES** (sha256 before/after; engine works on copies; no automated fixes applied). Run time 19.2 s.

## Coverage (automated vs manual)

| Method | PASS | FAIL | NOT_CHECKED | MANUAL |
|---|---:|---:|---:|---:|
| deterministic | 44 | 5 | 0 | 0 |
| visual | 4 | 0 | 1 | 0 |
| ai | 0 | 0 | 2 | 0 |
| human | 0 | 0 | 0 | 5 |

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
| GEO-003 | FAIL | 9 | No zero-length geometry | 5046 segments scanned |
| GEO-001 | FAIL | 57 | No exact duplicate geometry | 57 duplicate groups (tol 1.0 mm) |
| GEO-002 | FAIL | 251 | No collinear overlapping segments |  |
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
| VIS-004 | NOT_CHECKED | 0 | PDF pages carry the drawing numbers of the source layouts, in order | PDF has no text layer (text drawn as vectors) and no OCR engine; page numbers not verified |
| VIS-005 | PASS | 0 | Every printed DXF text (incl. dimension text) has ink at its place in the PDF | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| AI-001 | NOT_CHECKED | 0 | Construction detail completeness review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| AI-002 | NOT_CHECKED | 0 | Missing annotation / callout plausibility review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| HUM-001 | MANUAL | 0 | Structural design & calculations approved by licensed engineer | no human approval recorded (no approvals file given) |
| HUM-002 | MANUAL | 0 | Level 2 technical QC signed (§23) | no human approval recorded (no approvals file given) |
| HUM-003 | MANUAL | 0 | Level 3 final approval / IFC release authorised (§23) | no human approval recorded (no approvals file given) |
| HUM-004 | MANUAL | 0 | Human visual audit of every sheet at print size signed (A2) | no human approval recorded (no approvals file given) |
| CRD-002 | MANUAL | 0 | Levels / grids consistent across disciplines | levels/grids cross-discipline consistency: discipline coordinator review |

## Drafting findings

### MEDIUM (57)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | GEO-001 | PKS2-A-102 #E93 model(2000250.0, 228.0) | 2x duplicate segment (A-WALL-CUT) | handles ['E93', 'E94'] endpoints (2000250,228)-(2000250,278) [img PKS2-A-102.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 2 | GEO-001 | PKS2-A-102 #EC0 model(2007400.0, 228.0) | 2x duplicate segment (A-WALL-CUT) | handles ['EC0', 'EC1'] endpoints (2007400,228)-(2007400,278) [img PKS2-A-102.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 3 | GEO-001 | PKS2-A-103 #117E model(3010000.0, 15600.0) | 2x duplicate segment (A-ROOF, E-CABLE) | handles ['117E', '11EA'] endpoints (3010000,15600)-(3017800,15600) [img PKS2-A-103.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 4 | GEO-001 | PKS2-A-202 #16E1 model(7000050.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['16E1', '16E2'] endpoints (7000050,4150)-(7004675,4150) [img PKS2-A-202.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 5 | GEO-001 | PKS2-A-202 #16E2 model(7004675.0, 4150.0) | 2x duplicate segment (A-HID, A-VIS) | handles ['16E2', '16F0'] endpoints (7004675,4150)-(7004675,8200) [img PKS2-A-202.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 6 | GEO-001 | PKS2-A-202 #16E5 model(7005850.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['16E5', '16E6'] endpoints (7005850,4150)-(7007400,4150) [img PKS2-A-202.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 7 | GEO-001 | PKS2-A-202 #16E6 model(7005850.0, 4150.0) | 2x duplicate segment (A-HID, A-VIS) | handles ['16E6', '16F0'] endpoints (7005850,4150)-(7005850,8200) [img PKS2-A-202.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 8 | GEO-001 | PKS2-A-202 #16E9 model(7007250.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['16E9', '16EA'] endpoints (7007250,4150)-(7010200,4150) [img PKS2-A-202.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 9 | GEO-001 | PKS2-A-202 #16EA model(7010200.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['16EA', '16ED'] endpoints (7010200,4150)-(7010200,8200) [img PKS2-A-202.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 10 | GEO-001 | PKS2-A-204 #1942 model(9002846.0, 4150.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1942', '1943'] endpoints (9002846,4150)-(9002846,8200) [img PKS2-A-204.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 11 | GEO-001 | PKS2-A-301 #1A3F model(9999825.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1A3F', '1A41'] endpoints (9999825,-50)-(10017375,-50) [img PKS2-A-301.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 12 | GEO-001 | PKS2-A-301 #1A64 model(10000050.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1A64', '1A66'] endpoints (10000050,8000)-(10000200,8000) [img PKS2-A-301.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 13 | GEO-001 | PKS2-A-301 #1A68 model(10017250.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1A68', '1A6A'] endpoints (10017250,8000)-(10017400,8000) [img PKS2-A-301.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 14 | GEO-001 | PKS2-A-302 #1C06 model(10984825.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1C06', '1C08'] endpoints (10984825,-50)-(11000175,-50) [img PKS2-A-302.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 15 | GEO-001 | PKS2-A-302 #1C2E model(10984696.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1C2E', '1C30'] endpoints (10984696,8000)-(10984846,8000) [img PKS2-A-302.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 16 | GEO-001 | PKS2-A-302 #1C30 model(10984696.0, 8200.0) | 2x duplicate segment (A-CUT) | handles ['1C30', '1C32'] endpoints (10984696,8200)-(10984846,8200) [img PKS2-A-302.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 17 | GEO-001 | PKS2-A-302 #1C32 model(10984696.0, 10368.0) | 2x duplicate segment (A-CUT) | handles ['1C32', '1C34'] endpoints (10984696,10368)-(10984846,10368) [img PKS2-A-302.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 18 | GEO-001 | PKS2-A-302 #1C36 model(11003696.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1C36', '1C38'] endpoints (11003696,8000)-(11003846,8000) [img PKS2-A-302.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 19 | GEO-001 | PKS2-A-302 #1C38 model(11003696.0, 8200.0) | 2x duplicate segment (A-CUT) | handles ['1C38', '1C3A'] endpoints (11003696,8200)-(11003846,8200) [img PKS2-A-302.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 20 | GEO-001 | PKS2-A-302 #1C3A model(11003696.0, 10368.0) | 2x duplicate segment (A-CUT) | handles ['1C3A', '1C3C'] endpoints (11003696,10368)-(11003846,10368) [img PKS2-A-302.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 21 | GEO-001 | PKS2-A-401 #1DD7 model(12240030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD7', '1DD8'] endpoints (12240030,0)-(12240970,0) [img PKS2-A-401.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 22 | GEO-001 | PKS2-A-401 #1DD7 model(12240970.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD7', '1DD8'] endpoints (12240970,0)-(12240970,2270) [img PKS2-A-401.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 23 | GEO-001 | PKS2-A-401 #1DD7 model(12240030.0, 2270.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD7', '1DD8'] endpoints (12240030,2270)-(12240970,2270) [img PKS2-A-401.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 24 | GEO-001 | PKS2-A-401 #1DD7 model(12240030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD7', '1DD8'] endpoints (12240030,0)-(12240030,2270) [img PKS2-A-401.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 25 | GEO-001 | PKS2-A-401 #1DFE model(12361177.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DFE', '1E00'] endpoints (12361177,0)-(12361177,2270) [img PKS2-A-401.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 26 | GEO-001 | PKS2-A-401 #1DFE model(12360030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DFE', '1DFF'] endpoints (12360030,0)-(12360030,2270) [img PKS2-A-401.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 27 | GEO-001 | PKS2-A-401 #1DFF model(12360798.0, 0.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1DFF', '1E00'] endpoints (12360798,0)-(12360798,2270) [img PKS2-A-401.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 28 | GEO-001 | PKS2-A-401 #1E26 model(12480030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1E26', '1E27'] endpoints (12480030,0)-(12480870,0) [img PKS2-A-401.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 29 | GEO-001 | PKS2-A-401 #1E26 model(12480870.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1E26', '1E27'] endpoints (12480870,0)-(12480870,2270) [img PKS2-A-401.png #9] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 30 | GEO-001 | PKS2-A-401 #1E26 model(12480030.0, 2270.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1E26', '1E27'] endpoints (12480030,2270)-(12480870,2270) [img PKS2-A-401.png #10] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 31 | GEO-001 | PKS2-A-401 #1E26 model(12480030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1E26', '1E27'] endpoints (12480030,0)-(12480030,2270) [img PKS2-A-401.png #11] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 32 | GEO-001 | PKS2-A-401 #1E84 model(12600000.0, 150.0) | 2x duplicate segment (A-CUT) | handles ['1E84', '1E87'] endpoints (12600000,150)-(12600100,150) [img PKS2-A-401.png #12] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 33 | GEO-001 | PKS2-A-401 #1E86 model(12600000.0, 250.0) | 2x duplicate segment (A-CUT) | handles ['1E86', '1E87'] endpoints (12600000,250)-(12600100,250) [img PKS2-A-401.png #13] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 34 | GEO-001 | PKS2-A-502 #2083 model(14000175.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['2083', '2085'] endpoints (14000175,-50)-(14002300,-50) [img PKS2-A-502.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 35 | GEO-001 | PKS2-A-502 #2097 model(14000050.0, 5100.0) | 2x duplicate segment (A-CUT) | handles ['2097', '2098'] endpoints (14000050,5100)-(14000200,5100) [img PKS2-A-502.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 36 | GEO-001 | PKS2-A-502 #2098 model(14000050.0, 6600.0) | 3x duplicate segment (A-CUT) | handles ['2098', '209B', '209D'] endpoints (14000050,6600)-(14000200,6600) [img PKS2-A-502.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 37 | GEO-001 | PKS2-A-502 #209B model(14000050.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['209B', '209F'] endpoints (14000050,8000)-(14000200,8000) [img PKS2-A-502.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 38 | GEO-001 | PKS2-A-502 #2155 model(14120000.0, 0.0) | 2x duplicate segment (A-CUT) | handles ['2155', '2157'] endpoints (14120000,0)-(14120150,0) [img PKS2-A-502.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 39 | GEO-001 | PKS2-A-502 #2160 model(14119980.0, 210.0) | 2x duplicate segment (A-CUT, A-VIS) | handles ['2160', '2161'] endpoints (14119980,210)-(14120300,210) [img PKS2-A-502.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 40 | GEO-001 | PKS2-A-502 #2179 model(14239900.0, 0.0) | 2x duplicate segment (A-CUT) | handles ['2179', '217D'] endpoints (14239900,0)-(14240300,0) [img PKS2-A-502.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 41 | GEO-001 | PKS2-A-601 #21ED model(14989502.0, -889.0) | 2x duplicate segment (A-VIS) | handles ['21ED', '21F4'] endpoints (14989502,-889)-(14989641,-830) [img PKS2-A-601.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 42 | GEO-001 | PKS2-A-601 #220F model(14993698.0, 258.0) | 2x duplicate segment (A-VIS) | handles ['220F', '2215'] endpoints (14993698,258)-(14993848,195) [img PKS2-A-601.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 43 | GEO-001 | PKS2-A-601 #2228 model(14994122.0, 120.0) | 2x duplicate segment (A-VIS) | handles ['2228', '222F'] endpoints (14994122,120)-(14994272,57) [img PKS2-A-601.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 44 | GEO-001 | PKS2-S-103 #263C model(18000050.0, -2846.0) | 2x duplicate segment (A-CUT) | handles ['263C', '2666'] endpoints (18000050,-2846)-(18000200,-2846) [img PKS2-S-103.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 45 | GEO-001 | PKS2-S-103 #263C model(18000200.0, -2846.0) | 2x duplicate segment (A-CUT) | handles ['263C', '2666'] endpoints (18000200,-2846)-(18000200,-2696) [img PKS2-S-103.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 46 | GEO-001 | PKS2-S-103 #263C model(18000050.0, -2696.0) | 2x duplicate segment (A-CUT) | handles ['263C', '2666'] endpoints (18000050,-2696)-(18000200,-2696) [img PKS2-S-103.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 47 | GEO-001 | PKS2-S-103 #263C model(18000050.0, -2846.0) | 2x duplicate segment (A-CUT) | handles ['263C', '2666'] endpoints (18000050,-2846)-(18000050,-2696) [img PKS2-S-103.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 48 | GEO-001 | PKS2-S-103 #2664 model(18010050.0, 154.0) | 2x duplicate segment (A-CUT) | handles ['2664', '2674'] endpoints (18010050,154)-(18010200,154) [img PKS2-S-103.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 49 | GEO-001 | PKS2-S-103 #2664 model(18010200.0, 154.0) | 2x duplicate segment (A-CUT) | handles ['2664', '2674'] endpoints (18010200,154)-(18010200,304) [img PKS2-S-103.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 50 | GEO-001 | PKS2-S-103 #2664 model(18010050.0, 304.0) | 2x duplicate segment (A-CUT) | handles ['2664', '2674'] endpoints (18010050,304)-(18010200,304) [img PKS2-S-103.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 51 | GEO-001 | PKS2-S-103 #2664 model(18010050.0, 154.0) | 2x duplicate segment (A-CUT) | handles ['2664', '2674'] endpoints (18010050,154)-(18010050,304) [img PKS2-S-103.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 52 | GEO-001 | PKS2-S-502 #2AE2 model(20239900.0, 0.0) | 2x duplicate segment (A-CUT, A-VIS) | handles ['2AE2', '2AE3'] endpoints (20239900,0)-(20242075,0) [img PKS2-S-502.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 53 | GEO-001 | PKS2-S-502 #2B3A model(20359925.0, -75.0) | 2x duplicate segment (A-CUT) | handles ['2B3A', '2B3E'] endpoints (20359925,-75)-(20359925,75) [img PKS2-S-502.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 54 | GEO-001 | PKS2-S-502 #2B3C model(20360075.0, -75.0) | 2x duplicate segment (A-CUT) | handles ['2B3C', '2B3E'] endpoints (20360075,-75)-(20360075,75) [img PKS2-S-502.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 55 | GEO-001 | PKS2-S-503 #2C43 model(21119925.0, -400.0) | 2x duplicate segment (A-CUT) | handles ['2C43', '2C45'] endpoints (21119925,-400)-(21120075,-400) [img PKS2-S-503.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 56 | GEO-001 | PKS2-S-504 #2D26 model(21999700.0, -50.0) | 2x duplicate segment (A-CUT) | handles ['2D26', '2D28'] endpoints (21999700,-50)-(22000600,-50) [img PKS2-S-504.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 57 | GEO-001 | PKS2-S-504 #2D67 model(22239500.0, 50.0) | 2x duplicate segment (A-VIS) | handles ['2D67', '2D68'] endpoints (22239500,50)-(22239890,50) [img PKS2-S-504.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |

### LOW (337)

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
| 32 | GEO-002 | Model #1DFD model(12360030.0, 0.0) | collinear overlap 768 mm (A-CUT / A-VIS-FINE) | handles 1DFD, 1DFF | Merge/trim overlapping collinear segments. |
| 33 | GEO-002 | Model #1DFF model(12360030.0, 0.0) | collinear overlap 768 mm (A-VIS-FINE / A-VIS) | handles 1DFF, 1DFE | Merge/trim overlapping collinear segments. |
| 34 | GEO-002 | Model #1DFE model(12360798.5, 0.0) | collinear overlap 379 mm (A-VIS / A-VIS-FINE) | handles 1DFE, 1E00 | Merge/trim overlapping collinear segments. |
| 35 | GEO-002 | Model #1E49 model(12480000.0, 0.0) | collinear overlap 900 mm (A-GRND / A-CUT) | handles 1E49, 1E25 | Merge/trim overlapping collinear segments. |
| 36 | GEO-002 | Model #1E25 model(12480030.0, 0.0) | collinear overlap 840 mm (A-CUT / A-VIS) | handles 1E25, 1E26 | Merge/trim overlapping collinear segments. |
| 37 | GEO-002 | Model #1F01 model(13002250.0, 0.0) | collinear overlap 350 mm (A-GRND / A-CUT) | handles 1F01, 1F00 | Merge/trim overlapping collinear segments. |
| 38 | GEO-002 | Model #217D model(14240050.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 217D, 217B | Merge/trim overlapping collinear segments. |
| 39 | GEO-002 | Model #24BB model(17005850.0, 0.0) | collinear overlap 1175 mm (A-GRID / A-VIS) | handles 24BB, 2513 | Merge/trim overlapping collinear segments. |
| 40 | GEO-002 | Model #25FD model(18000000.0, 0.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 25FD, 2675 | Merge/trim overlapping collinear segments. |
| 41 | GEO-002 | Model #2AC3 model(20119000.0, 0.0) | collinear overlap 20 mm (A-TEXT / A-GRND) | handles 2AC3, 2A6D | Merge/trim overlapping collinear segments. |
| 42 | GEO-002 | Model #2A6D model(20119825.0, 0.0) | collinear overlap 725 mm (A-GRND / A-CUT) | handles 2A6D, 2A77 | Merge/trim overlapping collinear segments. |
| 43 | GEO-002 | Model #2ADE model(20242075.0, 0.0) | collinear overlap 200 mm (A-CUT / A-CUT) | handles 2ADE, 2AE2 | Merge/trim overlapping collinear segments. |
| 44 | GEO-002 | Model #2AE3 model(20242075.0, 0.0) | collinear overlap 150 mm (A-VIS / A-CUT) | handles 2AE3, 2AE0 | Merge/trim overlapping collinear segments. |
| 45 | GEO-002 | Model #2C47 model(21120075.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 2C47, 2C43 | Merge/trim overlapping collinear segments. |
| 46 | GEO-002 | Model #2D28 model(21999850.0, 0.0) | collinear overlap 400 mm (A-CUT / A-CUT) | handles 2D28, 2D2A | Merge/trim overlapping collinear segments. |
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
| 61 | GEO-002 | Model #16E6 model(7010200.0, 4150.0) | collinear overlap 150 mm (A-VIS / A-VIS) | handles 16E6, 16E9 | Merge/trim overlapping collinear segments. |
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
| … | | | 257 more in CAD_QA_RESULT.json | | |

### INFO (1)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-006 | Model | 1 unused layers | A-FURN-PARK |  |

## Engineering / coordination findings (qualified human decides)

None.

## Annotated visual evidence

- PKS2-A-102: `evidence/PKS2-A-102.png`
- PKS2-A-103: `evidence/PKS2-A-103.png`
- PKS2-A-202: `evidence/PKS2-A-202.png`
- PKS2-A-204: `evidence/PKS2-A-204.png`
- PKS2-A-301: `evidence/PKS2-A-301.png`
- PKS2-A-302: `evidence/PKS2-A-302.png`
- PKS2-A-401: `evidence/PKS2-A-401.png`
- PKS2-A-502: `evidence/PKS2-A-502.png`
- PKS2-A-601: `evidence/PKS2-A-601.png`
- PKS2-S-103: `evidence/PKS2-S-103.png`
- PKS2-S-502: `evidence/PKS2-S-502.png`
- PKS2-S-503: `evidence/PKS2-S-503.png`
- PKS2-S-504: `evidence/PKS2-S-504.png`

## Not checked automatically / requires a human

- **VIS-004** PDF pages carry the drawing numbers of the source layouts, in order — NOT_CHECKED: PDF has no text layer (text drawn as vectors) and no OCR engine; page numbers not verified
- **AI-001** Construction detail completeness review — NOT_CHECKED: no AI review supplied (see CAD_REVIEWER.md); not executed
- **AI-002** Missing annotation / callout plausibility review — NOT_CHECKED: no AI review supplied (see CAD_REVIEWER.md); not executed
- **HUM-001** Structural design & calculations approved by licensed engineer — MANUAL: no human approval recorded (no approvals file given)
- **HUM-002** Level 2 technical QC signed (§23) — MANUAL: no human approval recorded (no approvals file given)
- **HUM-003** Level 3 final approval / IFC release authorised (§23) — MANUAL: no human approval recorded (no approvals file given)
- **HUM-004** Human visual audit of every sheet at print size signed (A2) — MANUAL: no human approval recorded (no approvals file given)
- **CRD-002** Levels / grids consistent across disciplines — MANUAL: levels/grids cross-discipline consistency: discipline coordinator review

## Release conditions

- CRITICAL/HIGH = 0 required for IFC. MEDIUM must be corrected or formally accepted.
- HUM-001/002/003 must be recorded by authorised persons in an approvals file; this engine and AI never record them.
- PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).
