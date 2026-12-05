# CAD QA REPORT — PKS2-SET-REV00.dxf

Date 2026-12-05 · target status **IFA** · engine icsqa (ICS-ENG-CAD-STD-001 Rev00 + A1)

## VERDICT: **CONDITIONAL PASS**  ·  Score 87/100  ·  IFC release: **BLOCKED**

## HARDCORE VISUAL AUDIT (A2): **PASS**  ·  RELEASE (any issue): **BLOCKED**

> A2: no sheet may be released (IFR/IFA/IFC) until every HVA rule has zero findings AND HUM-004 (human visual audit of each sheet at print size, 156 zoom tiles in `tiles/`) is recorded.

> PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).

| CRITICAL | HIGH | MEDIUM | LOW | INFO |
|---:|---:|---:|---:|---:|
| 0 | 0 | 133 | 344 | 1 |

Source files unchanged after run: **YES** (sha256 before/after; engine works on copies; no automated fixes applied). Run time 22.6 s.

## Coverage (automated vs manual)

| Method | PASS | FAIL | NOT_CHECKED | MANUAL |
|---|---:|---:|---:|---:|
| deterministic | 42 | 6 | 0 | 0 |
| visual | 2 | 1 | 1 | 0 |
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
| LAY-006 | PASS | 1 | Unused layers |  |
| TXT-001 | PASS | 0 | Printed text height >= 1.8 mm (incl. dimension text) | 2133 printed text instances |
| TXT-002 | PASS | 0 | Text styles use approved fonts | only styles referenced by printed text |
| TXT-003 | PASS | 0 | No overlapping text (printed) |  |
| TXT-004 | PASS | 0 | Model text not visible in any viewport |  |
| TXT-005 | PASS | 0 | No stretched text (width factor 1.0) |  |
| DIM-003 | PASS | 0 | One approved dimension style in use | 193 dimensions |
| DIM-008 | PASS | 0 | Dimension, extension, leader and annotation lines plot at 0.00 mm (STD A3) |  |
| CRD-001 | PASS | 0 | Sheet references in callouts/notes point to sheets in the set |  |
| GEO-003 | FAIL | 10 | No zero-length geometry | 5057 segments scanned |
| GEO-001 | FAIL | 87 | No exact duplicate geometry | 87 duplicate groups (tol 1.0 mm) |
| GEO-002 | FAIL | 257 | No collinear overlapping segments |  |
| GEO-004 | FAIL | 2 | Hatch pattern prints with spacing >= 0.8 mm |  |
| GEO-005 | PASS | 0 | Cross-discipline clash candidates (needs human confirmation) | 322 closed outlines in disciplines ['E', 'FP', 'M', 'S'] |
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
| VIS-003 | FAIL | 44 | No solid-black blobs from dense hatch | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-004 | NOT_CHECKED | 0 | PDF pages carry the drawing numbers of the source layouts, in order | PDF has no text layer (text drawn as vectors) and no OCR engine; page numbers not verified |
| AI-001 | NOT_CHECKED | 0 | Construction detail completeness review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| AI-002 | NOT_CHECKED | 0 | Missing annotation / callout plausibility review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| HUM-001 | MANUAL | 0 | Structural design & calculations approved by licensed engineer | no human approval recorded (no approvals file given) |
| HUM-002 | MANUAL | 0 | Level 2 technical QC signed (§23) | no human approval recorded (no approvals file given) |
| HUM-003 | MANUAL | 0 | Level 3 final approval / IFC release authorised (§23) | no human approval recorded (no approvals file given) |
| HUM-004 | MANUAL | 0 | Human visual audit of every sheet at print size signed (A2) | no human approval recorded (no approvals file given) |
| CRD-002 | MANUAL | 0 | Levels / grids consistent across disciplines | levels/grids cross-discipline consistency: discipline coordinator review |

## Drafting findings

### MEDIUM (133)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | GEO-001 | PKS2-A-101 #D86 model(999050.0, 2350.0) | 2x duplicate segment (A-STAIR) | handles ['D86', 'D93'] endpoints (999050,2350)-(1000050,2350) [img PKS2-A-101.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 2 | GEO-001 | PKS2-A-101 #D91 model(999050.0, 5650.0) | 3x duplicate segment (A-ROOF-HID, A-STAIR) | handles ['D91', 'D94', 'D93'] endpoints (999050,5650)-(1000050,5650) [img PKS2-A-101.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 3 | GEO-001 | PKS2-A-101 #D9C model(1017410.0, 6129.0) | 2x duplicate segment (A-STAIR) | handles ['D9C', 'DA9'] endpoints (1017410,6129)-(1018410,6129) [img PKS2-A-101.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 4 | GEO-001 | PKS2-A-101 #DA7 model(1017410.0, 9429.0) | 3x duplicate segment (A-ROOF-HID, A-STAIR) | handles ['DA7', 'DAA', 'DA9'] endpoints (1017410,9429)-(1018410,9429) [img PKS2-A-101.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 5 | GEO-001 | PKS2-A-103 #117E model(3010000.0, -4000.0) | 2x duplicate segment (A-CUT, A-ROOF) | handles ['117E', '117C'] endpoints (3010000,-4000)-(3010000,15600) [img PKS2-A-103.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 6 | GEO-001 | PKS2-A-201 #1581 model(5999950.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1581', '158E'] endpoints (5999950,2100)-(6000950,2100) [img PKS2-A-201.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 7 | GEO-001 | PKS2-A-201 #159E model(5981590.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['159E', '15AB'] endpoints (5981590,2100)-(5982590,2100) [img PKS2-A-201.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 8 | GEO-001 | PKS2-A-202 #16DC model(6999050.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['16DC', '16E9'] endpoints (6999050,2100)-(7000050,2100) [img PKS2-A-202.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 9 | GEO-001 | PKS2-A-202 #16F9 model(7017410.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['16F9', '1706'] endpoints (7017410,2100)-(7018410,2100) [img PKS2-A-202.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 10 | GEO-001 | PKS2-A-203 #180B model(8000000.0, 11137.0) | 2x duplicate segment (A-ROOF) | handles ['180B', '181D'] endpoints (8000000,11137)-(8015600,11137) [img PKS2-A-203.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 11 | GEO-001 | PKS2-A-203 #1825 model(8009429.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1825', '1830'] endpoints (8009429,2100)-(8009429,3100) [img PKS2-A-203.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 12 | GEO-001 | PKS2-A-203 #1829 model(8010429.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1829', '1831'] endpoints (8010429,2100)-(8010429,3100) [img PKS2-A-203.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 13 | GEO-001 | PKS2-A-203 #182D model(8013729.0, 4200.0) | 2x duplicate segment (A-VIS-FINE) | handles ['182D', '1834'] endpoints (8013729,4200)-(8013729,5200) [img PKS2-A-203.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 14 | GEO-001 | PKS2-A-204 #1938 model(8984400.0, 11137.0) | 2x duplicate segment (A-ROOF) | handles ['1938', '194E'] endpoints (8984400,11137)-(9004000,11137) [img PKS2-A-204.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 15 | GEO-001 | PKS2-A-204 #1956 model(8994350.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1956', '1961'] endpoints (8994350,2100)-(8994350,3100) [img PKS2-A-204.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 16 | GEO-001 | PKS2-A-204 #195A model(8993350.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['195A', '1962'] endpoints (8993350,2100)-(8993350,3100) [img PKS2-A-204.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 17 | GEO-001 | PKS2-A-204 #195E model(8990050.0, 4200.0) | 2x duplicate segment (A-VIS-FINE) | handles ['195E', '1965'] endpoints (8990050,4200)-(8990050,5200) [img PKS2-A-204.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 18 | GEO-001 | PKS2-A-301 #1A3C model(10000200.0, 4200.0) | 3x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1A3C', '1A47', '1A45'] endpoints (10000200,4200)-(10017250,4200) [img PKS2-A-301.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 19 | GEO-001 | PKS2-A-301 #1A46 model(10000200.0, 8000.0) | 3x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1A46', '1A5A', '1A45'] endpoints (10000200,8000)-(10017250,8000) [img PKS2-A-301.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 20 | GEO-001 | PKS2-A-301 #1AA8 model(10017410.0, 4200.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1AA8', '1AA9'] endpoints (10017410,4200)-(10018410,4200) [img PKS2-A-301.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 21 | GEO-001 | PKS2-A-302 #1C1A model(10984846.0, 8000.0) | 3x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1C1A', '1C2E', '1C19'] endpoints (10984846,8000)-(10999696,8000) [img PKS2-A-302.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 22 | GEO-001 | PKS2-A-302 #1C1B model(10984846.0, 4200.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1C1B', '1C19'] endpoints (10984846,4200)-(10999696,4200) [img PKS2-A-302.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 23 | GEO-001 | PKS2-A-501 #1EBA model(13005650.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1EBA', '1EC5'] endpoints (13005650,2100)-(13005650,3100) [img PKS2-A-501.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 24 | GEO-001 | PKS2-A-501 #1EBE model(13006650.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1EBE', '1EC6'] endpoints (13006650,2100)-(13006650,3100) [img PKS2-A-501.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 25 | GEO-001 | PKS2-A-501 #1EC2 model(13009950.0, 4200.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1EC2', '1EC9'] endpoints (13009950,4200)-(13009950,5200) [img PKS2-A-501.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 26 | GEO-001 | PKS2-A-501 #1F86 model(13122350.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F86', '1F85'] endpoints (13122350,-500)-(13122350,500) [img PKS2-A-501.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 27 | GEO-001 | PKS2-A-501 #1F91 model(13125650.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F91', '1F9E'] endpoints (13125650,-500)-(13125650,500) [img PKS2-A-501.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 28 | GEO-001 | PKS2-A-501 #1F92 model(13126650.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F92', '1F9F'] endpoints (13126650,-500)-(13126650,500) [img PKS2-A-501.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 29 | GEO-001 | PKS2-A-501 #1F9D model(13129950.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F9D', '1FA0'] endpoints (13129950,-500)-(13129950,500) [img PKS2-A-501.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 30 | GEO-001 | PKS2-A-102 #E93 model(2000250.0, 228.0) | 2x duplicate segment (A-WALL-CUT) | handles ['E93', 'E94'] endpoints (2000250,228)-(2000250,278) [img PKS2-A-102.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 31 | GEO-001 | PKS2-A-102 #EC0 model(2007400.0, 228.0) | 2x duplicate segment (A-WALL-CUT) | handles ['EC0', 'EC1'] endpoints (2007400,228)-(2007400,278) [img PKS2-A-102.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 32 | GEO-001 | PKS2-A-103 #117D model(3010000.0, 15600.0) | 2x duplicate segment (A-ROOF, E-CABLE) | handles ['117D', '11E9'] endpoints (3010000,15600)-(3017800,15600) [img PKS2-A-103.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 33 | GEO-001 | PKS2-A-202 #16BB model(7000050.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['16BB', '16BC'] endpoints (7000050,4150)-(7004675,4150) [img PKS2-A-202.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 34 | GEO-001 | PKS2-A-202 #16BC model(7004675.0, 4150.0) | 2x duplicate segment (A-HID, A-VIS) | handles ['16BC', '16CA'] endpoints (7004675,4150)-(7004675,8200) [img PKS2-A-202.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 35 | GEO-001 | PKS2-A-202 #16BF model(7005850.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['16BF', '16C0'] endpoints (7005850,4150)-(7007400,4150) [img PKS2-A-202.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 36 | GEO-001 | PKS2-A-202 #16C0 model(7005850.0, 4150.0) | 2x duplicate segment (A-HID, A-VIS) | handles ['16C0', '16CA'] endpoints (7005850,4150)-(7005850,8200) [img PKS2-A-202.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 37 | GEO-001 | PKS2-A-202 #16C3 model(7007250.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['16C3', '16C4'] endpoints (7007250,4150)-(7010200,4150) [img PKS2-A-202.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 38 | GEO-001 | PKS2-A-202 #16C4 model(7010200.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['16C4', '16C7'] endpoints (7010200,4150)-(7010200,8200) [img PKS2-A-202.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 39 | GEO-001 | PKS2-A-204 #191C model(9002846.0, 4150.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['191C', '191D'] endpoints (9002846,4150)-(9002846,8200) [img PKS2-A-204.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 40 | GEO-001 | PKS2-A-301 #1A19 model(9999825.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1A19', '1A1B'] endpoints (9999825,-50)-(10017375,-50) [img PKS2-A-301.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 41 | GEO-001 | PKS2-A-301 #1A3E model(10000050.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1A3E', '1A40'] endpoints (10000050,8000)-(10000200,8000) [img PKS2-A-301.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 42 | GEO-001 | PKS2-A-301 #1A42 model(10017250.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1A42', '1A44'] endpoints (10017250,8000)-(10017400,8000) [img PKS2-A-301.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 43 | GEO-001 | PKS2-A-302 #1BE0 model(10984825.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1BE0', '1BE2'] endpoints (10984825,-50)-(11000175,-50) [img PKS2-A-302.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 44 | GEO-001 | PKS2-A-302 #1C08 model(10984696.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1C08', '1C0A'] endpoints (10984696,8000)-(10984846,8000) [img PKS2-A-302.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 45 | GEO-001 | PKS2-A-302 #1C0A model(10984696.0, 8200.0) | 2x duplicate segment (A-CUT) | handles ['1C0A', '1C0C'] endpoints (10984696,8200)-(10984846,8200) [img PKS2-A-302.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 46 | GEO-001 | PKS2-A-302 #1C0C model(10984696.0, 10368.0) | 2x duplicate segment (A-CUT) | handles ['1C0C', '1C0E'] endpoints (10984696,10368)-(10984846,10368) [img PKS2-A-302.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 47 | GEO-001 | PKS2-A-302 #1C10 model(11003696.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1C10', '1C12'] endpoints (11003696,8000)-(11003846,8000) [img PKS2-A-302.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 48 | GEO-001 | PKS2-A-302 #1C12 model(11003696.0, 8200.0) | 2x duplicate segment (A-CUT) | handles ['1C12', '1C14'] endpoints (11003696,8200)-(11003846,8200) [img PKS2-A-302.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 49 | GEO-001 | PKS2-A-302 #1C14 model(11003696.0, 10368.0) | 2x duplicate segment (A-CUT) | handles ['1C14', '1C16'] endpoints (11003696,10368)-(11003846,10368) [img PKS2-A-302.png #9] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 50 | GEO-001 | PKS2-A-401 #1DB1 model(12240030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DB1', '1DB2'] endpoints (12240030,0)-(12240970,0) [img PKS2-A-401.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 51 | GEO-001 | PKS2-A-401 #1DB1 model(12240970.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DB1', '1DB2'] endpoints (12240970,0)-(12240970,2270) [img PKS2-A-401.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 52 | GEO-001 | PKS2-A-401 #1DB1 model(12240030.0, 2270.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DB1', '1DB2'] endpoints (12240030,2270)-(12240970,2270) [img PKS2-A-401.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 53 | GEO-001 | PKS2-A-401 #1DB1 model(12240030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DB1', '1DB2'] endpoints (12240030,0)-(12240030,2270) [img PKS2-A-401.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 54 | GEO-001 | PKS2-A-401 #1DD8 model(12361177.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD8', '1DDA'] endpoints (12361177,0)-(12361177,2270) [img PKS2-A-401.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 55 | GEO-001 | PKS2-A-401 #1DD8 model(12360030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD8', '1DD9'] endpoints (12360030,0)-(12360030,2270) [img PKS2-A-401.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 56 | GEO-001 | PKS2-A-401 #1DD9 model(12360798.0, 0.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1DD9', '1DDA'] endpoints (12360798,0)-(12360798,2270) [img PKS2-A-401.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 57 | GEO-001 | PKS2-A-401 #1E00 model(12480030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1E00', '1E01'] endpoints (12480030,0)-(12480870,0) [img PKS2-A-401.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 58 | GEO-001 | PKS2-A-401 #1E00 model(12480870.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1E00', '1E01'] endpoints (12480870,0)-(12480870,2270) [img PKS2-A-401.png #9] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 59 | GEO-001 | PKS2-A-401 #1E00 model(12480030.0, 2270.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1E00', '1E01'] endpoints (12480030,2270)-(12480870,2270) [img PKS2-A-401.png #10] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 60 | GEO-001 | PKS2-A-401 #1E00 model(12480030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1E00', '1E01'] endpoints (12480030,0)-(12480030,2270) [img PKS2-A-401.png #11] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 61 | GEO-001 | PKS2-A-401 #1E5E model(12600000.0, 150.0) | 2x duplicate segment (A-CUT) | handles ['1E5E', '1E61'] endpoints (12600000,150)-(12600100,150) [img PKS2-A-401.png #12] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 62 | GEO-001 | PKS2-A-401 #1E60 model(12600000.0, 250.0) | 2x duplicate segment (A-CUT) | handles ['1E60', '1E61'] endpoints (12600000,250)-(12600100,250) [img PKS2-A-401.png #13] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 63 | GEO-001 | PKS2-A-502 #2050 model(14000175.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['2050', '2052'] endpoints (14000175,-50)-(14002300,-50) [img PKS2-A-502.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 64 | GEO-001 | PKS2-A-502 #2064 model(14000050.0, 5100.0) | 2x duplicate segment (A-CUT) | handles ['2064', '2065'] endpoints (14000050,5100)-(14000200,5100) [img PKS2-A-502.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 65 | GEO-001 | PKS2-A-502 #2065 model(14000050.0, 6600.0) | 3x duplicate segment (A-CUT) | handles ['2065', '2068', '206A'] endpoints (14000050,6600)-(14000200,6600) [img PKS2-A-502.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 66 | GEO-001 | PKS2-A-502 #2068 model(14000050.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['2068', '206C'] endpoints (14000050,8000)-(14000200,8000) [img PKS2-A-502.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 67 | GEO-001 | PKS2-A-502 #2122 model(14120000.0, 0.0) | 2x duplicate segment (A-CUT) | handles ['2122', '2124'] endpoints (14120000,0)-(14120150,0) [img PKS2-A-502.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 68 | GEO-001 | PKS2-A-502 #212D model(14119980.0, 210.0) | 2x duplicate segment (A-CUT, A-VIS) | handles ['212D', '212E'] endpoints (14119980,210)-(14120300,210) [img PKS2-A-502.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 69 | GEO-001 | PKS2-A-502 #2146 model(14239900.0, 0.0) | 2x duplicate segment (A-CUT) | handles ['2146', '214A'] endpoints (14239900,0)-(14240300,0) [img PKS2-A-502.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 70 | GEO-001 | PKS2-A-601 #221E model(14994810.0, -1343.0) | 2x duplicate segment (A-VIS) | handles ['221E', '222B'] endpoints (14994810,-1343)-(14994909,-1400) [img PKS2-A-601.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 71 | GEO-001 | PKS2-A-601 #223C model(14995234.0, -1384.0) | 2x duplicate segment (A-VIS) | handles ['223C', '2243'] endpoints (14995234,-1384)-(14995333,-1441) [img PKS2-A-601.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 72 | GEO-001 | PKS2-A-601 #2245 model(14995446.0, -1404.0) | 2x duplicate segment (A-VIS) | handles ['2245', '224C'] endpoints (14995446,-1404)-(14995545,-1462) [img PKS2-A-601.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 73 | GEO-001 | PKS2-A-601 #22BC model(14977090.0, 7675.0) | 2x duplicate segment (A-VIS) | handles ['22BC', '22BD'] endpoints (14977090,7675)-(14977090,7675) [img PKS2-A-601.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 74 | GEO-001 | PKS2-S-103 #25F6 model(18000050.0, -2846.0) | 2x duplicate segment (A-CUT) | handles ['25F6', '2620'] endpoints (18000050,-2846)-(18000200,-2846) [img PKS2-S-103.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 75 | GEO-001 | PKS2-S-103 #25F6 model(18000200.0, -2846.0) | 2x duplicate segment (A-CUT) | handles ['25F6', '2620'] endpoints (18000200,-2846)-(18000200,-2696) [img PKS2-S-103.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 76 | GEO-001 | PKS2-S-103 #25F6 model(18000050.0, -2696.0) | 2x duplicate segment (A-CUT) | handles ['25F6', '2620'] endpoints (18000050,-2696)-(18000200,-2696) [img PKS2-S-103.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 77 | GEO-001 | PKS2-S-103 #25F6 model(18000050.0, -2846.0) | 2x duplicate segment (A-CUT) | handles ['25F6', '2620'] endpoints (18000050,-2846)-(18000050,-2696) [img PKS2-S-103.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 78 | GEO-001 | PKS2-S-103 #261E model(18010050.0, 154.0) | 2x duplicate segment (A-CUT) | handles ['261E', '262E'] endpoints (18010050,154)-(18010200,154) [img PKS2-S-103.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 79 | GEO-001 | PKS2-S-103 #261E model(18010200.0, 154.0) | 2x duplicate segment (A-CUT) | handles ['261E', '262E'] endpoints (18010200,154)-(18010200,304) [img PKS2-S-103.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 80 | GEO-001 | PKS2-S-103 #261E model(18010050.0, 304.0) | 2x duplicate segment (A-CUT) | handles ['261E', '262E'] endpoints (18010050,304)-(18010200,304) [img PKS2-S-103.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| … | | | 53 more in CAD_QA_RESULT.json | | |

### LOW (344)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-004 | Model #7A5 | 45 entities with explicit linetype in Model | first #7A5 DIMENSION linetype=Continuous | Set colour/lineweight/linetype to ByLayer. |
| 2 | LAY-004 | Model #7AF | 28 entities with explicit lineweight in Model | first #7AF INSERT lineweight=9 | Set colour/lineweight/linetype to ByLayer. |
| 3 | LAY-004 | Model #11C7 | 139 entities with explicit color in Model | first #11C7 HATCH color=7 | Set colour/lineweight/linetype to ByLayer. |
| 4 | GEO-003 | Model #7D0 model(1009249.7, 229.4) | zero-length segment on A-WALL-CUT | start=end=(1009249.7,229.4) | Delete zero-length geometry. |
| 5 | GEO-003 | Model #181E model(8009429.0, 2100.0) | zero-length segment on A-VIS | start=end=(8009429.0,2100.0) | Delete zero-length geometry. |
| 6 | GEO-003 | Model #1826 model(8013729.0, 4200.0) | zero-length segment on A-VIS | start=end=(8013729.0,4200.0) | Delete zero-length geometry. |
| 7 | GEO-003 | Model #194F model(8994350.0, 2100.0) | zero-length segment on A-VIS | start=end=(8994350.0,2100.0) | Delete zero-length geometry. |
| 8 | GEO-003 | Model #1957 model(8990050.0, 4200.0) | zero-length segment on A-VIS | start=end=(8990050.0,4200.0) | Delete zero-length geometry. |
| 9 | GEO-003 | Model #1EB3 model(13005650.0, 2100.0) | zero-length segment on A-VIS | start=end=(13005650.0,2100.0) | Delete zero-length geometry. |
| 10 | GEO-003 | Model #1EBB model(13009950.0, 4200.0) | zero-length segment on A-VIS | start=end=(13009950.0,4200.0) | Delete zero-length geometry. |
| 11 | GEO-003 | Model #21DA model(14989037.0, 529.1) | zero-length segment on A-VIS | start=end=(14989037.0,529.1) | Delete zero-length geometry. |
| 12 | GEO-003 | Model #2256 model(14996712.0, 1249.2) | zero-length segment on A-VIS | start=end=(14996712.0,1249.2) | Delete zero-length geometry. |
| 13 | GEO-003 | Model #22B4 model(15000000.0, 3147.6) | zero-length segment on A-VIS | start=end=(15000000.0,3147.6) | Delete zero-length geometry. |
| 14 | GEO-002 | Model #1186 model(3000000.0, 0.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 1186, 11EB | Merge/trim overlapping collinear segments. |
| 15 | GEO-002 | Model #11EB model(3007225.0, 0.0) | collinear overlap 1250 mm (S-BEAM-HID / A-VIS) | handles 11EB, 11C8 | Merge/trim overlapping collinear segments. |
| 16 | GEO-002 | Model #1538 model(5981690.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 1538, 15AD | Merge/trim overlapping collinear segments. |
| 17 | GEO-002 | Model #15AC model(5982975.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) | handles 15AC, 1574 | Merge/trim overlapping collinear segments. |
| 18 | GEO-002 | Model #1571 model(6000050.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) | handles 1571, 1590 | Merge/trim overlapping collinear segments. |
| 19 | GEO-002 | Model #167D model(6999000.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 167D, 16EA | Merge/trim overlapping collinear segments. |
| 20 | GEO-002 | Model #16B6 model(6999950.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) | handles 16B6, 16EB | Merge/trim overlapping collinear segments. |
| 21 | GEO-002 | Model #16B9 model(7017360.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) | handles 16B9, 1707 | Merge/trim overlapping collinear segments. |
| 22 | GEO-002 | Model #17B7 model(7999825.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 17B7, 17EF | Merge/trim overlapping collinear segments. |
| 23 | GEO-002 | Model #18DE model(8985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 18DE, 1919 | Merge/trim overlapping collinear segments. |
| 24 | GEO-002 | Model #1A17 model(9999050.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 1A17, 1A9A | Merge/trim overlapping collinear segments. |
| 25 | GEO-002 | Model #1A19 model(10014830.7, 0.0) | collinear overlap 155 mm (A-VIS / A-FURN-PPL) | handles 1A19, 1B53 | Merge/trim overlapping collinear segments. |
| 26 | GEO-002 | Model #1BDE model(10985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 1BDE, 1BEE | Merge/trim overlapping collinear segments. |
| 27 | GEO-002 | Model #1BEE model(10984825.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) | handles 1BEE, 1BE0 | Merge/trim overlapping collinear segments. |
| 28 | GEO-002 | Model #1BE0 model(10990175.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) | handles 1BE0, 1BEB | Merge/trim overlapping collinear segments. |
| 29 | GEO-002 | Model #1C30 model(11005300.0, 0.0) | collinear overlap 700 mm (A-HID / A-TEXT) | handles 1C30, 1C4F | Merge/trim overlapping collinear segments. |
| 30 | GEO-002 | Model #1DD4 model(12240000.0, 0.0) | collinear overlap 1000 mm (A-GRND / A-CUT) | handles 1DD4, 1DB0 | Merge/trim overlapping collinear segments. |
| 31 | GEO-002 | Model #1DB0 model(12240030.0, 0.0) | collinear overlap 940 mm (A-CUT / A-VIS) | handles 1DB0, 1DB1 | Merge/trim overlapping collinear segments. |
| 32 | GEO-002 | Model #1DFC model(12360000.0, 0.0) | collinear overlap 1207 mm (A-GRND / A-CUT) | handles 1DFC, 1DD7 | Merge/trim overlapping collinear segments. |
| 33 | GEO-002 | Model #1DD7 model(12360030.0, 0.0) | collinear overlap 768 mm (A-CUT / A-VIS-FINE) | handles 1DD7, 1DD9 | Merge/trim overlapping collinear segments. |
| 34 | GEO-002 | Model #1DD9 model(12360030.0, 0.0) | collinear overlap 768 mm (A-VIS-FINE / A-VIS) | handles 1DD9, 1DD8 | Merge/trim overlapping collinear segments. |
| 35 | GEO-002 | Model #1DD8 model(12360798.5, 0.0) | collinear overlap 379 mm (A-VIS / A-VIS-FINE) | handles 1DD8, 1DDA | Merge/trim overlapping collinear segments. |
| 36 | GEO-002 | Model #1E23 model(12480000.0, 0.0) | collinear overlap 900 mm (A-GRND / A-CUT) | handles 1E23, 1DFF | Merge/trim overlapping collinear segments. |
| 37 | GEO-002 | Model #1DFF model(12480030.0, 0.0) | collinear overlap 840 mm (A-CUT / A-VIS) | handles 1DFF, 1E00 | Merge/trim overlapping collinear segments. |
| 38 | GEO-002 | Model #1ECF model(13002250.0, 0.0) | collinear overlap 350 mm (A-GRND / A-CUT) | handles 1ECF, 1ECE | Merge/trim overlapping collinear segments. |
| 39 | GEO-002 | Model #214A model(14240050.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 214A, 2148 | Merge/trim overlapping collinear segments. |
| 40 | GEO-002 | Model #2478 model(17005850.0, 0.0) | collinear overlap 1175 mm (A-GRID / A-VIS) | handles 2478, 24D0 | Merge/trim overlapping collinear segments. |
| 41 | GEO-002 | Model #25B7 model(18000000.0, 0.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 25B7, 262F | Merge/trim overlapping collinear segments. |
| 42 | GEO-002 | Model #2A7A model(20119000.0, 0.0) | collinear overlap 20 mm (A-TEXT / A-GRND) | handles 2A7A, 2A24 | Merge/trim overlapping collinear segments. |
| 43 | GEO-002 | Model #2A24 model(20119825.0, 0.0) | collinear overlap 725 mm (A-GRND / A-CUT) | handles 2A24, 2A2E | Merge/trim overlapping collinear segments. |
| 44 | GEO-002 | Model #2A95 model(20242075.0, 0.0) | collinear overlap 200 mm (A-CUT / A-CUT) | handles 2A95, 2A99 | Merge/trim overlapping collinear segments. |
| 45 | GEO-002 | Model #2A9A model(20242075.0, 0.0) | collinear overlap 150 mm (A-VIS / A-CUT) | handles 2A9A, 2A97 | Merge/trim overlapping collinear segments. |
| 46 | GEO-002 | Model #2BFE model(21120075.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 2BFE, 2BFA | Merge/trim overlapping collinear segments. |
| 47 | GEO-002 | Model #2CDF model(21999850.0, 0.0) | collinear overlap 400 mm (A-CUT / A-CUT) | handles 2CDF, 2CE1 | Merge/trim overlapping collinear segments. |
| 48 | GEO-002 | Model #2FFA model(24999425.0, 0.0) | collinear overlap 50 mm (A-CUT / S-STEEL) | handles 2FFA, 2FFD | Merge/trim overlapping collinear segments. |
| 49 | GEO-002 | Model #1199 model(3000000.0, 5000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 1199, 11ED | Merge/trim overlapping collinear segments. |
| 50 | GEO-002 | Model #11ED model(3010100.0, 5000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 11ED, 119A | Merge/trim overlapping collinear segments. |
| 51 | GEO-002 | Model #25BA model(18000000.0, 5000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 25BA, 2631 | Merge/trim overlapping collinear segments. |
| 52 | GEO-002 | Model #2DF6 model(23016825.0, 5000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) | handles 2DF6, 2EBB | Merge/trim overlapping collinear segments. |
| 53 | GEO-002 | Model #11AD model(3000000.0, 10000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 11AD, 11EF | Merge/trim overlapping collinear segments. |
| 54 | GEO-002 | Model #11EF model(3010100.0, 10000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 11EF, 11AE | Merge/trim overlapping collinear segments. |
| 55 | GEO-002 | Model #25BD model(18000000.0, 10000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 25BD, 2633 | Merge/trim overlapping collinear segments. |
| 56 | GEO-002 | Model #2DF9 model(23016825.0, 10000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) | handles 2DF9, 2EBE | Merge/trim overlapping collinear segments. |
| 57 | GEO-002 | Model #11C1 model(3000000.0, 15000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 11C1, 11F1 | Merge/trim overlapping collinear segments. |
| 58 | GEO-002 | Model #11F1 model(3010100.0, 15000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 11F1, 11C2 | Merge/trim overlapping collinear segments. |
| 59 | GEO-002 | Model #25C0 model(18000000.0, 15000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 25C0, 2635 | Merge/trim overlapping collinear segments. |
| 60 | GEO-002 | Model #15B0 model(5982625.0, 4150.0) | collinear overlap 17325 mm (A-VIS / A-VIS) | handles 15B0, 1575 | Merge/trim overlapping collinear segments. |
| 61 | GEO-002 | Model #16BA model(7004675.0, 4150.0) | collinear overlap 4625 mm (A-VIS / A-VIS) | handles 16BA, 16BB | Merge/trim overlapping collinear segments. |
| 62 | GEO-002 | Model #16C0 model(7010200.0, 4150.0) | collinear overlap 150 mm (A-VIS / A-VIS) | handles 16C0, 16C3 | Merge/trim overlapping collinear segments. |
| 63 | GEO-002 | Model #17F4 model(8015175.0, 4150.0) | collinear overlap 404 mm (A-VIS-FINE / A-VIS) | handles 17F4, 17F3 | Merge/trim overlapping collinear segments. |
| 64 | GEO-002 | Model #17F3 model(8000154.0, 4150.0) | collinear overlap 15021 mm (A-VIS / A-VIS) | handles 17F3, 17F6 | Merge/trim overlapping collinear segments. |
| 65 | GEO-002 | Model #191D model(8984825.0, 4150.0) | collinear overlap 15350 mm (A-VIS / A-VIS) | handles 191D, 191A | Merge/trim overlapping collinear segments. |
| 66 | GEO-002 | Model #191A model(9000000.0, 4150.0) | collinear overlap 175 mm (A-VIS / A-VIS) | handles 191A, 191B | Merge/trim overlapping collinear segments. |
| 67 | GEO-002 | Model #1A96 model(10017375.0, 4150.0) | collinear overlap 225 mm (A-CUT / A-CUT) | handles 1A96, 1A3B | Merge/trim overlapping collinear segments. |
| 68 | GEO-002 | Model #1A3B model(10000050.0, 4150.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 1A3B, 1A3E | Merge/trim overlapping collinear segments. |
| 69 | GEO-002 | Model #1C08 model(10984825.0, 4150.0) | collinear overlap 21 mm (A-CUT / A-CUT) | handles 1C08, 1BF8 | Merge/trim overlapping collinear segments. |
| 70 | GEO-002 | Model #1BF8 model(11003771.0, 4150.0) | collinear overlap 4000 mm (A-CUT / A-VIS-FINE) | handles 1BF8, 1C2D | Merge/trim overlapping collinear segments. |
| 71 | GEO-002 | Model #1C2D model(11003846.0, 4150.0) | collinear overlap 75 mm (A-VIS-FINE / A-CUT) | handles 1C2D, 1C10 | Merge/trim overlapping collinear segments. |
| 72 | GEO-002 | Model #205E model(14000050.0, 4150.0) | collinear overlap 50 mm (A-CUT / A-CUT) | handles 205E, 2064 | Merge/trim overlapping collinear segments. |
| 73 | GEO-002 | Model #2064 model(14002300.0, 4150.0) | collinear overlap 100 mm (A-CUT / A-CUT) | handles 2064, 2060 | Merge/trim overlapping collinear segments. |
| 74 | GEO-002 | Model #2060 model(14000200.0, 4150.0) | collinear overlap 2100 mm (A-CUT / A-VIS) | handles 2060, 2061 | Merge/trim overlapping collinear segments. |
| 75 | GEO-002 | Model #E9F model(2018410.2, 13729.0) | collinear overlap 1000 mm (X-BASE / A-WALL-CUT) | handles E9F, EA0 | Merge/trim overlapping collinear segments. |
| 76 | GEO-002 | Model #10C1 model(2000000.1, 15183.3) | collinear overlap 100 mm (A-GRID / A-WALL-CUT) | handles 10C1, E60 | Merge/trim overlapping collinear segments. |
| 77 | GEO-002 | Model #117E model(3010000.0, 15600.0) | collinear overlap 15600 mm (A-CUT / A-ROOF) | handles 117E, 117D | Merge/trim overlapping collinear segments. |
| 78 | GEO-002 | Model #117D model(3010000.0, 15300.0) | collinear overlap 300 mm (A-ROOF / E-CABLE) | handles 117D, 11E9 | Merge/trim overlapping collinear segments. |
| 79 | GEO-002 | Model #1A1D model(9999500.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 1A1D, 1A1F | Merge/trim overlapping collinear segments. |
| 80 | GEO-002 | Model #1A23 model(10005300.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 1A23, 1A25 | Merge/trim overlapping collinear segments. |
| … | | | 264 more in CAD_QA_RESULT.json | | |

### INFO (1)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-006 | Model | 1 unused layers | A-FURN-PARK |  |

## Engineering / coordination findings (qualified human decides)

None.

## Annotated visual evidence

- PKS2-A-101: `evidence/PKS2-A-101.png`
- PKS2-A-103: `evidence/PKS2-A-103.png`
- PKS2-A-201: `evidence/PKS2-A-201.png`
- PKS2-A-202: `evidence/PKS2-A-202.png`
- PKS2-A-203: `evidence/PKS2-A-203.png`
- PKS2-A-204: `evidence/PKS2-A-204.png`
- PKS2-A-301: `evidence/PKS2-A-301.png`
- PKS2-A-302: `evidence/PKS2-A-302.png`
- PKS2-A-501: `evidence/PKS2-A-501.png`
- PKS2-A-102: `evidence/PKS2-A-102.png`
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
