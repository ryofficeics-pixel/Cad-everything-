# CAD QA REPORT — PKS2-SET-REV00.dxf

Date 2026-12-05 · target status **IFA** · engine icsqa (ICS-ENG-CAD-STD-001 Rev00 + A1)

## VERDICT: **FAIL**  ·  Score 48/100  ·  IFC release: **BLOCKED**

> PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).

| CRITICAL | HIGH | MEDIUM | LOW | INFO |
|---:|---:|---:|---:|---:|
| 0 | 10 | 103 | 346 | 1 |

Source files unchanged after run: **YES** (sha256 before/after; engine works on copies; no automated fixes applied). Run time 9.1 s.

## Coverage (automated vs manual)

| Method | PASS | FAIL | NOT_CHECKED | MANUAL |
|---|---:|---:|---:|---:|
| deterministic | 24 | 13 | 0 | 0 |
| visual | 3 | 0 | 1 | 0 |
| ai | 0 | 0 | 2 | 0 |
| human | 0 | 0 | 0 | 4 |

## Checks

| Rule | Status | # | Title | Note |
|---|---|---:|---|---|
| PAR-001 | PASS | 0 | DXF structure audit (ezdxf auditor) | auditor fixes in memory only: 0 |
| PAR-002 | PASS | 0 | Drawing units = millimetres ($INSUNITS 4) |  |
| PAR-003 | PASS | 0 | No proxy objects |  |
| PAR-004 | PASS | 0 | XREF paths resolve | 0 xrefs |
| PAR-005 | PASS | 0 | Every INSERT references a defined block |  |
| SHT-001 | PASS | 0 | Paper size A3 on every layout |  |
| SHT-002 | FAIL | 1 | Text and viewports inside the drawing border |  |
| SHT-003 | PASS | 0 | Title block complete (number, status, revision, drawn/checked/approved, scale, sheet n/N) |  |
| SHT-004 | PASS | 0 | Drawing number format PROJECT-DISC-NNN, unique, equals layout name |  |
| SHT-005 | PASS | 0 | Sheet n / N consistent across the set |  |
| SHT-006 | PASS | 0 | Drawing status and revision valid |  |
| SHT-007 | PASS | 0 | Viewport scale is a preferred standard scale |  |
| SHT-008 | PASS | 0 | Each viewport scale stated on sheet; mixed scales => AS SHOWN |  |
| LAY-001 | FAIL | 6 | Layer names follow DISCIPLINE-ELEMENT (§15) |  |
| LAY-002 | FAIL | 1 | No drawing entities on layer 0 |  |
| LAY-003 | FAIL | 4 | Layer lineweight in ISO office palette and matches element class (§5) |  |
| LAY-004 | FAIL | 3 | Entity colour/lineweight/linetype ByLayer |  |
| LAY-005 | PASS | 0 | Linetype matches layer class (hidden=dashed, grid=center) |  |
| LAY-006 | PASS | 1 | Unused layers |  |
| TXT-001 | PASS | 0 | Printed text height >= 1.8 mm (incl. dimension text) | 2132 printed text instances |
| TXT-002 | PASS | 0 | Text styles use approved fonts | only styles referenced by printed text |
| TXT-003 | FAIL | 4 | No overlapping text (printed) |  |
| TXT-004 | PASS | 0 | Model text not visible in any viewport |  |
| TXT-005 | PASS | 0 | No stretched text (width factor 1.0) |  |
| DIM-003 | PASS | 0 | One approved dimension style in use | 191 dimensions |
| CRD-001 | PASS | 0 | Sheet references in callouts/notes point to sheets in the set |  |
| GEO-003 | FAIL | 10 | No zero-length geometry | 4985 segments scanned |
| GEO-001 | FAIL | 87 | No exact duplicate geometry | 87 duplicate groups (tol 1.0 mm) |
| GEO-002 | FAIL | 257 | No collinear overlapping segments |  |
| GEO-004 | FAIL | 3 | Hatch pattern prints with spacing >= 0.8 mm |  |
| GEO-005 | FAIL | 5 | Cross-discipline clash candidates (needs human confirmation) | 322 closed outlines in disciplines ['E', 'FP', 'M', 'S'] |
| DIM-001 | PASS | 0 | Dimension override text equals measured geometry | 191 dims, 0 with override text |
| DIM-002 | FAIL | 76 | Dimension defpoints lie on drawn geometry | 191 linear dims; endpoint must lie within 5.0 mm of a vertex or segment |
| DIM-004 | PASS | 0 | Dimension text clear of other text/dimension text |  |
| DIM-005 | PASS | 0 | Dimension lines do not cross each other |  |
| DIM-006 | PASS | 0 | No duplicate dimensions |  |
| DIM-007 | FAIL | 2 | Plan/section/detail views carry dimensions | keyword heuristic on view titles; detail completeness itself is AI-001/human |
| VIS-001 | PASS | 0 | PDF page count and page size match layouts | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-002 | PASS | 0 | No ink in margin band / page edge (clipping) | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-003 | PASS | 0 | No solid-black blobs from dense hatch | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-004 | NOT_CHECKED | 0 | PDF pages carry the drawing numbers of the source layouts, in order | PDF has no text layer (text drawn as vectors) and no OCR engine; page numbers not verified |
| AI-001 | NOT_CHECKED | 0 | Construction detail completeness review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| AI-002 | NOT_CHECKED | 0 | Missing annotation / callout plausibility review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| HUM-001 | MANUAL | 0 | Structural design & calculations approved by licensed engineer | no human approval recorded (no approvals file given) |
| HUM-002 | MANUAL | 0 | Level 2 technical QC signed (§23) | no human approval recorded (no approvals file given) |
| HUM-003 | MANUAL | 0 | Level 3 final approval / IFC release authorised (§23) | no human approval recorded (no approvals file given) |
| CRD-002 | MANUAL | 0 | Levels / grids consistent across disciplines | levels/grids cross-discipline consistency: discipline coordinator review |

## Drafting findings

### HIGH (5)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | SHT-002 | PKS2-A-502 #2119 paper(119.2, 136.2) | viewport outside border (1:50) | viewport paper box (19.5, 24.6, 218.9, 247.9) [img PKS2-A-502.png #1] | Move/resize the viewport or text inside the frame (fit_sheet). |
| 2 | TXT-003 | PKS2-A-301 #19F6 model(10002900.0, 4840.0) | text overlap 'W01' / 'Tangga darurat baja (E.59)' | paper boxes (84.3, 140.5, 89.7, 142.3) & (79.8, 139.1, 111.2, 140.9) [img PKS2-A-301.png #1] | Relocate one of the labels / leaders; never shrink below 1.8 mm. |
| 3 | TXT-003 | PKS2-A-302 #1BE8 model(11004900.0, 2600.0) | text overlap 'BANGUNAN' / 'Ruang 2 annex: balok tumpu ban' | paper boxes (243.6, 118.1, 258.4, 119.9) & (238.8, 118.1, 308.3, 119.9) [img PKS2-A-302.png #1] | Relocate one of the labels / leaders; never shrink below 1.8 mm. |
| 4 | TXT-003 | PKS2-A-302 #1CC5 model(10992500.0, 7700.0) | text overlap 'plafon FFL+3.80' / 'Partisi semi permanen (E.31)' | paper boxes (117.4, 169.1, 136.6, 170.9) & (136.3, 168.1, 170.2, 169.9) [img PKS2-A-302.png #2] | Relocate one of the labels / leaders; never shrink below 1.8 mm. |
| 5 | TXT-003 | PKS2-S-102 #24A3 model(17010400.0, -1900.0) | text overlap 'B3' / 'B1 20x45 semua as (E.18);  B2 ' | paper boxes (181.8, 62.4, 183.6, 65.6) & (181.7, 65.1, 263.7, 66.9) [img PKS2-S-102.png #1] | Relocate one of the labels / leaders; never shrink below 1.8 mm. |

### MEDIUM (103)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-001 | Model | layer 'KOLOM-BAJA' violates DISCIPLINE-ELEMENT naming | regex ^(A/S/C/M/E/P/FP/L/G/X)-[A-Z0-9]+(-[A-Z0-9]+)*$; 28 entities | Map legacy layers to the ICS layer table (CAD_LAYER_STANDARD.yaml). |
| 2 | LAY-001 | Model | layer 'DINDING' violates DISCIPLINE-ELEMENT naming | regex ^(A/S/C/M/E/P/FP/L/G/X)-[A-Z0-9]+(-[A-Z0-9]+)*$; 61 entities | Map legacy layers to the ICS layer table (CAD_LAYER_STANDARD.yaml). |
| 3 | LAY-001 | Model | layer 'ARSIRAN' violates DISCIPLINE-ELEMENT naming | regex ^(A/S/C/M/E/P/FP/L/G/X)-[A-Z0-9]+(-[A-Z0-9]+)*$; 31 entities | Map legacy layers to the ICS layer table (CAD_LAYER_STANDARD.yaml). |
| 4 | LAY-001 | Model | layer 'KOLOM BETON' violates DISCIPLINE-ELEMENT naming | regex ^(A/S/C/M/E/P/FP/L/G/X)-[A-Z0-9]+(-[A-Z0-9]+)*$; 16 entities | Map legacy layers to the ICS layer table (CAD_LAYER_STANDARD.yaml). |
| 5 | LAY-001 | Model | layer 'TEKS DAN DIMENSI' violates DISCIPLINE-ELEMENT naming | regex ^(A/S/C/M/E/P/FP/L/G/X)-[A-Z0-9]+(-[A-Z0-9]+)*$; 45 entities | Map legacy layers to the ICS layer table (CAD_LAYER_STANDARD.yaml). |
| 6 | LAY-001 | Model | layer 'KUSEN PINTU DAN JENDELA' violates DISCIPLINE-ELEMENT naming | regex ^(A/S/C/M/E/P/FP/L/G/X)-[A-Z0-9]+(-[A-Z0-9]+)*$; 7 entities | Map legacy layers to the ICS layer table (CAD_LAYER_STANDARD.yaml). |
| 7 | LAY-002 | PKS2-A-102 #E3E model(2018399.9, 13729.0) | 1 entities on layer 0 in Model | types {'LINE': 1}; first #E3E [img PKS2-A-102.png #1] | Move entities from layer 0 to their discipline layer. |
| 8 | LAY-003 | Model | layer 'KOLOM-BAJA' lineweight -3 not in ISO office palette | lineweight=-3 (1/100 mm; negative = default/ByBlock) | Set layer lineweight to the class value in CAD_LAYER_STANDARD.yaml. |
| 9 | LAY-003 | Model | layer 'ARSIRAN' lineweight 5 not in ISO office palette | lineweight=5 (1/100 mm; negative = default/ByBlock) | Set layer lineweight to the class value in CAD_LAYER_STANDARD.yaml. |
| 10 | LAY-003 | Model | layer 'TEKS DAN DIMENSI' lineweight 9 not in ISO office palette | lineweight=9 (1/100 mm; negative = default/ByBlock) | Set layer lineweight to the class value in CAD_LAYER_STANDARD.yaml. |
| 11 | LAY-003 | Model | layer 'KUSEN PINTU DAN JENDELA' lineweight 15 not in ISO office palette | lineweight=15 (1/100 mm; negative = default/ByBlock) | Set layer lineweight to the class value in CAD_LAYER_STANDARD.yaml. |
| 12 | GEO-001 | PKS2-A-101 #D24 model(999050.0, 2350.0) | 2x duplicate segment (A-STAIR) | handles ['D24', 'D31'] endpoints (999050,2350)-(1000050,2350) [img PKS2-A-101.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 13 | GEO-001 | PKS2-A-101 #D2F model(999050.0, 5650.0) | 3x duplicate segment (A-ROOF-HID, A-STAIR) | handles ['D2F', 'D32', 'D31'] endpoints (999050,5650)-(1000050,5650) [img PKS2-A-101.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 14 | GEO-001 | PKS2-A-101 #D3A model(1017410.0, 6129.0) | 2x duplicate segment (A-STAIR) | handles ['D3A', 'D47'] endpoints (1017410,6129)-(1018410,6129) [img PKS2-A-101.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 15 | GEO-001 | PKS2-A-101 #D45 model(1017410.0, 9429.0) | 3x duplicate segment (A-ROOF-HID, A-STAIR) | handles ['D45', 'D48', 'D47'] endpoints (1017410,9429)-(1018410,9429) [img PKS2-A-101.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 16 | GEO-001 | PKS2-A-103 #1110 model(3010000.0, -4000.0) | 2x duplicate segment (A-CUT, A-ROOF) | handles ['1110', '110E'] endpoints (3010000,-4000)-(3010000,15600) [img PKS2-A-103.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 17 | GEO-001 | PKS2-A-201 #1526 model(5999950.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1526', '1533'] endpoints (5999950,2100)-(6000950,2100) [img PKS2-A-201.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 18 | GEO-001 | PKS2-A-201 #1543 model(5981590.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1543', '1550'] endpoints (5981590,2100)-(5982590,2100) [img PKS2-A-201.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 19 | GEO-001 | PKS2-A-202 #1682 model(6999050.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1682', '168F'] endpoints (6999050,2100)-(7000050,2100) [img PKS2-A-202.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 20 | GEO-001 | PKS2-A-202 #169F model(7017410.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['169F', '16AC'] endpoints (7017410,2100)-(7018410,2100) [img PKS2-A-202.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 21 | GEO-001 | PKS2-A-203 #17B2 model(8000000.0, 11137.0) | 2x duplicate segment (A-ROOF) | handles ['17B2', '17C4'] endpoints (8000000,11137)-(8015600,11137) [img PKS2-A-203.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 22 | GEO-001 | PKS2-A-203 #17CC model(8009429.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['17CC', '17D7'] endpoints (8009429,2100)-(8009429,3100) [img PKS2-A-203.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 23 | GEO-001 | PKS2-A-203 #17D0 model(8010429.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['17D0', '17D8'] endpoints (8010429,2100)-(8010429,3100) [img PKS2-A-203.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 24 | GEO-001 | PKS2-A-203 #17D4 model(8013729.0, 4200.0) | 2x duplicate segment (A-VIS-FINE) | handles ['17D4', '17DB'] endpoints (8013729,4200)-(8013729,5200) [img PKS2-A-203.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 25 | GEO-001 | PKS2-A-204 #18E0 model(8984400.0, 11137.0) | 2x duplicate segment (A-ROOF) | handles ['18E0', '18F6'] endpoints (8984400,11137)-(9004000,11137) [img PKS2-A-204.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 26 | GEO-001 | PKS2-A-204 #18FE model(8994350.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['18FE', '1909'] endpoints (8994350,2100)-(8994350,3100) [img PKS2-A-204.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 27 | GEO-001 | PKS2-A-204 #1902 model(8993350.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1902', '190A'] endpoints (8993350,2100)-(8993350,3100) [img PKS2-A-204.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 28 | GEO-001 | PKS2-A-204 #1906 model(8990050.0, 4200.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1906', '190D'] endpoints (8990050,4200)-(8990050,5200) [img PKS2-A-204.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 29 | GEO-001 | PKS2-A-301 #19E5 model(10000200.0, 4200.0) | 3x duplicate segment (A-VIS, A-VIS-FINE) | handles ['19E5', '19F0', '19EE'] endpoints (10000200,4200)-(10017250,4200) [img PKS2-A-301.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 30 | GEO-001 | PKS2-A-301 #19EF model(10000200.0, 8000.0) | 3x duplicate segment (A-VIS, A-VIS-FINE) | handles ['19EF', '1A03', '19EE'] endpoints (10000200,8000)-(10017250,8000) [img PKS2-A-301.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 31 | GEO-001 | PKS2-A-301 #1A51 model(10017410.0, 4200.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1A51', '1A52'] endpoints (10017410,4200)-(10018410,4200) [img PKS2-A-301.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 32 | GEO-001 | PKS2-A-302 #1BD1 model(10984846.0, 8000.0) | 3x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1BD1', '1BE5', '1BD0'] endpoints (10984846,8000)-(10999696,8000) [img PKS2-A-302.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 33 | GEO-001 | PKS2-A-302 #1BD2 model(10984846.0, 4200.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1BD2', '1BD0'] endpoints (10984846,4200)-(10999696,4200) [img PKS2-A-302.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 34 | GEO-001 | PKS2-A-501 #1E71 model(13005650.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1E71', '1E7C'] endpoints (13005650,2100)-(13005650,3100) [img PKS2-A-501.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 35 | GEO-001 | PKS2-A-501 #1E75 model(13006650.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1E75', '1E7D'] endpoints (13006650,2100)-(13006650,3100) [img PKS2-A-501.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 36 | GEO-001 | PKS2-A-501 #1E79 model(13009950.0, 4200.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1E79', '1E80'] endpoints (13009950,4200)-(13009950,5200) [img PKS2-A-501.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 37 | GEO-001 | PKS2-A-501 #1F3D model(13122350.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F3D', '1F3C'] endpoints (13122350,-500)-(13122350,500) [img PKS2-A-501.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 38 | GEO-001 | PKS2-A-501 #1F48 model(13125650.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F48', '1F55'] endpoints (13125650,-500)-(13125650,500) [img PKS2-A-501.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 39 | GEO-001 | PKS2-A-501 #1F49 model(13126650.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F49', '1F56'] endpoints (13126650,-500)-(13126650,500) [img PKS2-A-501.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 40 | GEO-001 | PKS2-A-501 #1F54 model(13129950.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F54', '1F57'] endpoints (13129950,-500)-(13129950,500) [img PKS2-A-501.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 41 | GEO-001 | PKS2-A-102 #E32 model(2000250.0, 228.0) | 2x duplicate segment (DINDING) | handles ['E32', 'E33'] endpoints (2000250,228)-(2000250,278) [img PKS2-A-102.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 42 | GEO-001 | PKS2-A-102 #E5F model(2007400.0, 228.0) | 2x duplicate segment (DINDING) | handles ['E5F', 'E60'] endpoints (2007400,228)-(2007400,278) [img PKS2-A-102.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 43 | GEO-001 | PKS2-A-103 #110F model(3010000.0, 15600.0) | 2x duplicate segment (A-ROOF, E-CABLE) | handles ['110F', '117B'] endpoints (3010000,15600)-(3017800,15600) [img PKS2-A-103.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 44 | GEO-001 | PKS2-A-202 #1661 model(7000050.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['1661', '1662'] endpoints (7000050,4150)-(7004675,4150) [img PKS2-A-202.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 45 | GEO-001 | PKS2-A-202 #1662 model(7004675.0, 4150.0) | 2x duplicate segment (A-HID, A-VIS) | handles ['1662', '1670'] endpoints (7004675,4150)-(7004675,8200) [img PKS2-A-202.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 46 | GEO-001 | PKS2-A-202 #1665 model(7005850.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['1665', '1666'] endpoints (7005850,4150)-(7007400,4150) [img PKS2-A-202.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 47 | GEO-001 | PKS2-A-202 #1666 model(7005850.0, 4150.0) | 2x duplicate segment (A-HID, A-VIS) | handles ['1666', '1670'] endpoints (7005850,4150)-(7005850,8200) [img PKS2-A-202.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 48 | GEO-001 | PKS2-A-202 #1669 model(7007250.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['1669', '166A'] endpoints (7007250,4150)-(7010200,4150) [img PKS2-A-202.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 49 | GEO-001 | PKS2-A-202 #166A model(7010200.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['166A', '166D'] endpoints (7010200,4150)-(7010200,8200) [img PKS2-A-202.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 50 | GEO-001 | PKS2-A-204 #18C4 model(9002846.0, 4150.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['18C4', '18C5'] endpoints (9002846,4150)-(9002846,8200) [img PKS2-A-204.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 51 | GEO-001 | PKS2-A-301 #19C2 model(9999825.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['19C2', '19C4'] endpoints (9999825,-50)-(10017375,-50) [img PKS2-A-301.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 52 | GEO-001 | PKS2-A-301 #19E7 model(10000050.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['19E7', '19E9'] endpoints (10000050,8000)-(10000200,8000) [img PKS2-A-301.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 53 | GEO-001 | PKS2-A-301 #19EB model(10017250.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['19EB', '19ED'] endpoints (10017250,8000)-(10017400,8000) [img PKS2-A-301.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 54 | GEO-001 | PKS2-A-302 #1B97 model(10984825.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1B97', '1B99'] endpoints (10984825,-50)-(11000175,-50) [img PKS2-A-302.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 55 | GEO-001 | PKS2-A-302 #1BBF model(10984696.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1BBF', '1BC1'] endpoints (10984696,8000)-(10984846,8000) [img PKS2-A-302.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 56 | GEO-001 | PKS2-A-302 #1BC1 model(10984696.0, 8200.0) | 2x duplicate segment (A-CUT) | handles ['1BC1', '1BC3'] endpoints (10984696,8200)-(10984846,8200) [img PKS2-A-302.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 57 | GEO-001 | PKS2-A-302 #1BC3 model(10984696.0, 10368.0) | 2x duplicate segment (A-CUT) | handles ['1BC3', '1BC5'] endpoints (10984696,10368)-(10984846,10368) [img PKS2-A-302.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 58 | GEO-001 | PKS2-A-302 #1BC7 model(11003696.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1BC7', '1BC9'] endpoints (11003696,8000)-(11003846,8000) [img PKS2-A-302.png #9] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 59 | GEO-001 | PKS2-A-302 #1BC9 model(11003696.0, 8200.0) | 2x duplicate segment (A-CUT) | handles ['1BC9', '1BCB'] endpoints (11003696,8200)-(11003846,8200) [img PKS2-A-302.png #10] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 60 | GEO-001 | PKS2-A-302 #1BCB model(11003696.0, 10368.0) | 2x duplicate segment (A-CUT) | handles ['1BCB', '1BCD'] endpoints (11003696,10368)-(11003846,10368) [img PKS2-A-302.png #11] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 61 | GEO-001 | PKS2-A-401 #1D67 model(12240030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D67', '1D68'] endpoints (12240030,0)-(12240970,0) [img PKS2-A-401.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 62 | GEO-001 | PKS2-A-401 #1D67 model(12240970.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D67', '1D68'] endpoints (12240970,0)-(12240970,2270) [img PKS2-A-401.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 63 | GEO-001 | PKS2-A-401 #1D67 model(12240030.0, 2270.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D67', '1D68'] endpoints (12240030,2270)-(12240970,2270) [img PKS2-A-401.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 64 | GEO-001 | PKS2-A-401 #1D67 model(12240030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D67', '1D68'] endpoints (12240030,0)-(12240030,2270) [img PKS2-A-401.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 65 | GEO-001 | PKS2-A-401 #1D8E model(12361177.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D8E', '1D90'] endpoints (12361177,0)-(12361177,2270) [img PKS2-A-401.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 66 | GEO-001 | PKS2-A-401 #1D8E model(12360030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D8E', '1D8F'] endpoints (12360030,0)-(12360030,2270) [img PKS2-A-401.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 67 | GEO-001 | PKS2-A-401 #1D8F model(12360798.0, 0.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1D8F', '1D90'] endpoints (12360798,0)-(12360798,2270) [img PKS2-A-401.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 68 | GEO-001 | PKS2-A-401 #1DB6 model(12480030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DB6', '1DB7'] endpoints (12480030,0)-(12480870,0) [img PKS2-A-401.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 69 | GEO-001 | PKS2-A-401 #1DB6 model(12480870.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DB6', '1DB7'] endpoints (12480870,0)-(12480870,2270) [img PKS2-A-401.png #9] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 70 | GEO-001 | PKS2-A-401 #1DB6 model(12480030.0, 2270.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DB6', '1DB7'] endpoints (12480030,2270)-(12480870,2270) [img PKS2-A-401.png #10] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 71 | GEO-001 | PKS2-A-401 #1DB6 model(12480030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DB6', '1DB7'] endpoints (12480030,0)-(12480030,2270) [img PKS2-A-401.png #11] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 72 | GEO-001 | PKS2-A-401 #1E14 model(12600000.0, 150.0) | 2x duplicate segment (A-CUT) | handles ['1E14', '1E17'] endpoints (12600000,150)-(12600100,150) [img PKS2-A-401.png #12] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 73 | GEO-001 | PKS2-A-401 #1E16 model(12600000.0, 250.0) | 2x duplicate segment (A-CUT) | handles ['1E16', '1E17'] endpoints (12600000,250)-(12600100,250) [img PKS2-A-401.png #13] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 74 | GEO-001 | PKS2-A-502 #2008 model(14000175.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['2008', '200A'] endpoints (14000175,-50)-(14002300,-50) [img PKS2-A-502.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 75 | GEO-001 | PKS2-A-502 #201C model(14000050.0, 5100.0) | 2x duplicate segment (A-CUT) | handles ['201C', '201D'] endpoints (14000050,5100)-(14000200,5100) [img PKS2-A-502.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 76 | GEO-001 | PKS2-A-502 #201D model(14000050.0, 6600.0) | 3x duplicate segment (A-CUT) | handles ['201D', '2020', '2022'] endpoints (14000050,6600)-(14000200,6600) [img PKS2-A-502.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 77 | GEO-001 | PKS2-A-502 #2020 model(14000050.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['2020', '2024'] endpoints (14000050,8000)-(14000200,8000) [img PKS2-A-502.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 78 | GEO-001 | PKS2-A-502 #20DA model(14120000.0, 0.0) | 2x duplicate segment (A-CUT) | handles ['20DA', '20DC'] endpoints (14120000,0)-(14120150,0) [img PKS2-A-502.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 79 | GEO-001 | PKS2-A-502 #20E5 model(14119980.0, 210.0) | 2x duplicate segment (A-CUT, A-VIS) | handles ['20E5', '20E6'] endpoints (14119980,210)-(14120300,210) [img PKS2-A-502.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 80 | GEO-001 | PKS2-A-502 #20FE model(14239900.0, 0.0) | 2x duplicate segment (A-CUT) | handles ['20FE', '2102'] endpoints (14239900,0)-(14240300,0) [img PKS2-A-502.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| … | | | 23 more in CAD_QA_RESULT.json | | |

### LOW (346)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-004 | Model #77B | 41 entities with explicit lineweight in Model | first #77B DIMENSION lineweight=9 | Set colour/lineweight/linetype to ByLayer. |
| 2 | LAY-004 | Model #77B | 45 entities with explicit linetype in Model | first #77B DIMENSION linetype=Continuous | Set colour/lineweight/linetype to ByLayer. |
| 3 | LAY-004 | Model #1159 | 137 entities with explicit color in Model | first #1159 HATCH color=7 | Set colour/lineweight/linetype to ByLayer. |
| 4 | GEO-003 | Model #7A6 model(1009249.7, 229.4) | zero-length segment on DINDING | start=end=(1009249.7,229.4) | Delete zero-length geometry. |
| 5 | GEO-003 | Model #17C5 model(8009429.0, 2100.0) | zero-length segment on A-VIS | start=end=(8009429.0,2100.0) | Delete zero-length geometry. |
| 6 | GEO-003 | Model #17CD model(8013729.0, 4200.0) | zero-length segment on A-VIS | start=end=(8013729.0,4200.0) | Delete zero-length geometry. |
| 7 | GEO-003 | Model #18F7 model(8994350.0, 2100.0) | zero-length segment on A-VIS | start=end=(8994350.0,2100.0) | Delete zero-length geometry. |
| 8 | GEO-003 | Model #18FF model(8990050.0, 4200.0) | zero-length segment on A-VIS | start=end=(8990050.0,4200.0) | Delete zero-length geometry. |
| 9 | GEO-003 | Model #1E6A model(13005650.0, 2100.0) | zero-length segment on A-VIS | start=end=(13005650.0,2100.0) | Delete zero-length geometry. |
| 10 | GEO-003 | Model #1E72 model(13009950.0, 4200.0) | zero-length segment on A-VIS | start=end=(13009950.0,4200.0) | Delete zero-length geometry. |
| 11 | GEO-003 | Model #2193 model(14989037.0, 529.1) | zero-length segment on A-VIS | start=end=(14989037.0,529.1) | Delete zero-length geometry. |
| 12 | GEO-003 | Model #220F model(14996712.0, 1249.2) | zero-length segment on A-VIS | start=end=(14996712.0,1249.2) | Delete zero-length geometry. |
| 13 | GEO-003 | Model #226D model(15000000.0, 3147.6) | zero-length segment on A-VIS | start=end=(15000000.0,3147.6) | Delete zero-length geometry. |
| 14 | GEO-002 | Model #1118 model(3000000.0, 0.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 1118, 117D | Merge/trim overlapping collinear segments. |
| 15 | GEO-002 | Model #117D model(3007225.0, 0.0) | collinear overlap 1250 mm (S-BEAM-HID / A-VIS) | handles 117D, 115A | Merge/trim overlapping collinear segments. |
| 16 | GEO-002 | Model #14DD model(5981690.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 14DD, 1552 | Merge/trim overlapping collinear segments. |
| 17 | GEO-002 | Model #1551 model(5982975.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) | handles 1551, 1519 | Merge/trim overlapping collinear segments. |
| 18 | GEO-002 | Model #1516 model(6000050.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) | handles 1516, 1535 | Merge/trim overlapping collinear segments. |
| 19 | GEO-002 | Model #1623 model(6999000.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 1623, 1690 | Merge/trim overlapping collinear segments. |
| 20 | GEO-002 | Model #165C model(6999950.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) | handles 165C, 1691 | Merge/trim overlapping collinear segments. |
| 21 | GEO-002 | Model #165F model(7017360.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) | handles 165F, 16AD | Merge/trim overlapping collinear segments. |
| 22 | GEO-002 | Model #175E model(7999825.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 175E, 1796 | Merge/trim overlapping collinear segments. |
| 23 | GEO-002 | Model #1886 model(8985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 1886, 18C1 | Merge/trim overlapping collinear segments. |
| 24 | GEO-002 | Model #19C0 model(9999050.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 19C0, 1A43 | Merge/trim overlapping collinear segments. |
| 25 | GEO-002 | Model #1B95 model(10985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 1B95, 1BA5 | Merge/trim overlapping collinear segments. |
| 26 | GEO-002 | Model #1BA5 model(10984825.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) | handles 1BA5, 1B97 | Merge/trim overlapping collinear segments. |
| 27 | GEO-002 | Model #1B97 model(10990175.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) | handles 1B97, 1BA2 | Merge/trim overlapping collinear segments. |
| 28 | GEO-002 | Model #1BE7 model(11005300.0, 0.0) | collinear overlap 700 mm (A-HID / A-TEXT) | handles 1BE7, 1C06 | Merge/trim overlapping collinear segments. |
| 29 | GEO-002 | Model #1D8A model(12240000.0, 0.0) | collinear overlap 1000 mm (A-GRND / A-CUT) | handles 1D8A, 1D66 | Merge/trim overlapping collinear segments. |
| 30 | GEO-002 | Model #1D66 model(12240030.0, 0.0) | collinear overlap 940 mm (A-CUT / A-VIS) | handles 1D66, 1D67 | Merge/trim overlapping collinear segments. |
| 31 | GEO-002 | Model #1DB2 model(12360000.0, 0.0) | collinear overlap 1207 mm (A-GRND / A-CUT) | handles 1DB2, 1D8D | Merge/trim overlapping collinear segments. |
| 32 | GEO-002 | Model #1D8D model(12360030.0, 0.0) | collinear overlap 768 mm (A-CUT / A-VIS-FINE) | handles 1D8D, 1D8F | Merge/trim overlapping collinear segments. |
| 33 | GEO-002 | Model #1D8F model(12360030.0, 0.0) | collinear overlap 768 mm (A-VIS-FINE / A-VIS) | handles 1D8F, 1D8E | Merge/trim overlapping collinear segments. |
| 34 | GEO-002 | Model #1D8E model(12360798.5, 0.0) | collinear overlap 379 mm (A-VIS / A-VIS-FINE) | handles 1D8E, 1D90 | Merge/trim overlapping collinear segments. |
| 35 | GEO-002 | Model #1DD9 model(12480000.0, 0.0) | collinear overlap 900 mm (A-GRND / A-CUT) | handles 1DD9, 1DB5 | Merge/trim overlapping collinear segments. |
| 36 | GEO-002 | Model #1DB5 model(12480030.0, 0.0) | collinear overlap 840 mm (A-CUT / A-VIS) | handles 1DB5, 1DB6 | Merge/trim overlapping collinear segments. |
| 37 | GEO-002 | Model #1E86 model(13002250.0, 0.0) | collinear overlap 350 mm (A-GRND / A-CUT) | handles 1E86, 1E85 | Merge/trim overlapping collinear segments. |
| 38 | GEO-002 | Model #2102 model(14240050.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 2102, 2100 | Merge/trim overlapping collinear segments. |
| 39 | GEO-002 | Model #2433 model(17005850.0, 0.0) | collinear overlap 1175 mm (A-GRID / A-VIS) | handles 2433, 248B | Merge/trim overlapping collinear segments. |
| 40 | GEO-002 | Model #2573 model(18000000.0, 0.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 2573, 25EB | Merge/trim overlapping collinear segments. |
| 41 | GEO-002 | Model #2A45 model(20119000.0, 0.0) | collinear overlap 20 mm (A-TEXT / A-GRND) | handles 2A45, 29E2 | Merge/trim overlapping collinear segments. |
| 42 | GEO-002 | Model #29E2 model(20119825.0, 0.0) | collinear overlap 725 mm (A-GRND / A-CUT) | handles 29E2, 29EC | Merge/trim overlapping collinear segments. |
| 43 | GEO-002 | Model #2A60 model(20242075.0, 0.0) | collinear overlap 200 mm (A-CUT / A-CUT) | handles 2A60, 2A64 | Merge/trim overlapping collinear segments. |
| 44 | GEO-002 | Model #2A65 model(20242075.0, 0.0) | collinear overlap 150 mm (A-VIS / A-CUT) | handles 2A65, 2A62 | Merge/trim overlapping collinear segments. |
| 45 | GEO-002 | Model #2BCA model(21120075.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 2BCA, 2BC6 | Merge/trim overlapping collinear segments. |
| 46 | GEO-002 | Model #2C70 model(21999850.0, 0.0) | collinear overlap 400 mm (A-CUT / A-CUT) | handles 2C70, 2C72 | Merge/trim overlapping collinear segments. |
| 47 | GEO-002 | Model #2F8E model(24999425.0, 0.0) | collinear overlap 50 mm (A-CUT / S-STEEL) | handles 2F8E, 2F91 | Merge/trim overlapping collinear segments. |
| 48 | GEO-002 | Model #112B model(3000000.0, 5000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 112B, 117F | Merge/trim overlapping collinear segments. |
| 49 | GEO-002 | Model #117F model(3010100.0, 5000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 117F, 112C | Merge/trim overlapping collinear segments. |
| 50 | GEO-002 | Model #2576 model(18000000.0, 5000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 2576, 25ED | Merge/trim overlapping collinear segments. |
| 51 | GEO-002 | Model #2D88 model(23016825.0, 5000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) | handles 2D88, 2E4D | Merge/trim overlapping collinear segments. |
| 52 | GEO-002 | Model #113F model(3000000.0, 10000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 113F, 1181 | Merge/trim overlapping collinear segments. |
| 53 | GEO-002 | Model #1181 model(3010100.0, 10000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 1181, 1140 | Merge/trim overlapping collinear segments. |
| 54 | GEO-002 | Model #2579 model(18000000.0, 10000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 2579, 25EF | Merge/trim overlapping collinear segments. |
| 55 | GEO-002 | Model #2D8B model(23016825.0, 10000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) | handles 2D8B, 2E50 | Merge/trim overlapping collinear segments. |
| 56 | GEO-002 | Model #1153 model(3000000.0, 15000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 1153, 1183 | Merge/trim overlapping collinear segments. |
| 57 | GEO-002 | Model #1183 model(3010100.0, 15000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 1183, 1154 | Merge/trim overlapping collinear segments. |
| 58 | GEO-002 | Model #257C model(18000000.0, 15000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 257C, 25F1 | Merge/trim overlapping collinear segments. |
| 59 | GEO-002 | Model #1555 model(5982625.0, 4150.0) | collinear overlap 17325 mm (A-VIS / A-VIS) | handles 1555, 151A | Merge/trim overlapping collinear segments. |
| 60 | GEO-002 | Model #1660 model(7004675.0, 4150.0) | collinear overlap 4625 mm (A-VIS / A-VIS) | handles 1660, 1661 | Merge/trim overlapping collinear segments. |
| 61 | GEO-002 | Model #1666 model(7010200.0, 4150.0) | collinear overlap 150 mm (A-VIS / A-VIS) | handles 1666, 1669 | Merge/trim overlapping collinear segments. |
| 62 | GEO-002 | Model #179B model(8015175.0, 4150.0) | collinear overlap 404 mm (A-VIS-FINE / A-VIS) | handles 179B, 179A | Merge/trim overlapping collinear segments. |
| 63 | GEO-002 | Model #179A model(8000154.0, 4150.0) | collinear overlap 15021 mm (A-VIS / A-VIS) | handles 179A, 179D | Merge/trim overlapping collinear segments. |
| 64 | GEO-002 | Model #18C5 model(8984825.0, 4150.0) | collinear overlap 15350 mm (A-VIS / A-VIS) | handles 18C5, 18C2 | Merge/trim overlapping collinear segments. |
| 65 | GEO-002 | Model #18C2 model(9000000.0, 4150.0) | collinear overlap 175 mm (A-VIS / A-VIS) | handles 18C2, 18C3 | Merge/trim overlapping collinear segments. |
| 66 | GEO-002 | Model #1A3F model(10017375.0, 4150.0) | collinear overlap 225 mm (A-CUT / A-CUT) | handles 1A3F, 19E4 | Merge/trim overlapping collinear segments. |
| 67 | GEO-002 | Model #19E4 model(10000050.0, 4150.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 19E4, 19E7 | Merge/trim overlapping collinear segments. |
| 68 | GEO-002 | Model #1BBF model(10984825.0, 4150.0) | collinear overlap 21 mm (A-CUT / A-CUT) | handles 1BBF, 1BAF | Merge/trim overlapping collinear segments. |
| 69 | GEO-002 | Model #1BAF model(11003771.0, 4150.0) | collinear overlap 4000 mm (A-CUT / A-VIS-FINE) | handles 1BAF, 1BE4 | Merge/trim overlapping collinear segments. |
| 70 | GEO-002 | Model #1BE4 model(11003846.0, 4150.0) | collinear overlap 75 mm (A-VIS-FINE / A-CUT) | handles 1BE4, 1BC7 | Merge/trim overlapping collinear segments. |
| 71 | GEO-002 | Model #2016 model(14000050.0, 4150.0) | collinear overlap 50 mm (A-CUT / A-CUT) | handles 2016, 201C | Merge/trim overlapping collinear segments. |
| 72 | GEO-002 | Model #201C model(14002300.0, 4150.0) | collinear overlap 100 mm (A-CUT / A-CUT) | handles 201C, 2018 | Merge/trim overlapping collinear segments. |
| 73 | GEO-002 | Model #2018 model(14000200.0, 4150.0) | collinear overlap 2100 mm (A-CUT / A-VIS) | handles 2018, 2019 | Merge/trim overlapping collinear segments. |
| 74 | GEO-002 | Model #E3E model(2018410.2, 13729.0) | collinear overlap 1000 mm (0 / DINDING) | handles E3E, E3F | Merge/trim overlapping collinear segments. |
| 75 | GEO-002 | Model #1052 model(2000000.1, 15183.3) | collinear overlap 100 mm (A-GRID / DINDING) | handles 1052, DFF | Merge/trim overlapping collinear segments. |
| 76 | GEO-002 | Model #1110 model(3010000.0, 15600.0) | collinear overlap 15600 mm (A-CUT / A-ROOF) | handles 1110, 110F | Merge/trim overlapping collinear segments. |
| 77 | GEO-002 | Model #110F model(3010000.0, 15300.0) | collinear overlap 300 mm (A-ROOF / E-CABLE) | handles 110F, 117B | Merge/trim overlapping collinear segments. |
| 78 | GEO-002 | Model #1114 model(3006500.0, -2000.0) | collinear overlap 4000 mm (A-VIS-FINE / A-ANNO) | handles 1114, 115B | Merge/trim overlapping collinear segments. |
| 79 | GEO-002 | Model #19C6 model(9999500.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 19C6, 19C8 | Merge/trim overlapping collinear segments. |
| 80 | GEO-002 | Model #19CC model(10005300.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 19CC, 19CE | Merge/trim overlapping collinear segments. |
| … | | | 266 more in CAD_QA_RESULT.json | | |

### INFO (1)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-006 | Model | 4 unused layers | A-DOOR, S-COL, A-WALL-CUT, A-FURN-PARK |  |

## Engineering / coordination findings (qualified human decides)

### HIGH (5)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | GEO-005 | PKS2-ME-101 #2E04 model(23000432.4, 2557.5) | clash candidate E-POWER x M-HVAC (0.0223 m2) | handles 2E04 & 2E47 overlap area 22334 mm2 [img PKS2-ME-101.png #1] | Confirm with discipline coordinator; geometry overlap only |
| 2 | GEO-005 | PKS2-ME-101 #2E06 model(23000432.4, 7557.5) | clash candidate E-POWER x M-HVAC (0.0223 m2) | handles 2E06 & 2E4A overlap area 22334 mm2 [img PKS2-ME-101.png #2] | Confirm with discipline coordinator; geometry overlap only |
| 3 | GEO-005 | PKS2-ME-101 #2E12 model(23003000.0, 14891.8) | clash candidate E-POWER x M-HVAC (0.0328 m2) | handles 2E12 & 2E3E overlap area 32815 mm2 [img PKS2-ME-101.png #3] | Confirm with discipline coordinator; geometry overlap only |
| 4 | GEO-005 | PKS2-ME-101 #2E14 model(23008600.0, 14891.8) | clash candidate E-POWER x M-HVAC (0.0328 m2) | handles 2E14 & 2E41 overlap area 32815 mm2 [img PKS2-ME-101.png #4] | Confirm with discipline coordinator; geometry overlap only |
| 5 | GEO-005 | PKS2-ME-101 #2E1E model(23009148.0, -3468.7) | clash candidate E-POWER x M-HVAC (0.0100 m2) | handles 2E1E & 2E56 overlap area 9969 mm2 [img PKS2-ME-101.png #5] | Confirm with discipline coordinator; geometry overlap only |

## Annotated visual evidence

- PKS2-A-502: `evidence/PKS2-A-502.png`
- PKS2-A-102: `evidence/PKS2-A-102.png`
- PKS2-A-301: `evidence/PKS2-A-301.png`
- PKS2-A-302: `evidence/PKS2-A-302.png`
- PKS2-S-102: `evidence/PKS2-S-102.png`
- PKS2-A-101: `evidence/PKS2-A-101.png`
- PKS2-A-103: `evidence/PKS2-A-103.png`
- PKS2-A-201: `evidence/PKS2-A-201.png`
- PKS2-A-202: `evidence/PKS2-A-202.png`
- PKS2-A-203: `evidence/PKS2-A-203.png`
- PKS2-A-204: `evidence/PKS2-A-204.png`
- PKS2-A-501: `evidence/PKS2-A-501.png`
- PKS2-A-401: `evidence/PKS2-A-401.png`
- PKS2-A-601: `evidence/PKS2-A-601.png`
- PKS2-S-103: `evidence/PKS2-S-103.png`
- PKS2-S-502: `evidence/PKS2-S-502.png`
- PKS2-S-503: `evidence/PKS2-S-503.png`
- PKS2-S-504: `evidence/PKS2-S-504.png`
- PKS2-ME-101: `evidence/PKS2-ME-101.png`

## Not checked automatically / requires a human

- **VIS-004** PDF pages carry the drawing numbers of the source layouts, in order — NOT_CHECKED: PDF has no text layer (text drawn as vectors) and no OCR engine; page numbers not verified
- **AI-001** Construction detail completeness review — NOT_CHECKED: no AI review supplied (see CAD_REVIEWER.md); not executed
- **AI-002** Missing annotation / callout plausibility review — NOT_CHECKED: no AI review supplied (see CAD_REVIEWER.md); not executed
- **HUM-001** Structural design & calculations approved by licensed engineer — MANUAL: no human approval recorded (no approvals file given)
- **HUM-002** Level 2 technical QC signed (§23) — MANUAL: no human approval recorded (no approvals file given)
- **HUM-003** Level 3 final approval / IFC release authorised (§23) — MANUAL: no human approval recorded (no approvals file given)
- **CRD-002** Levels / grids consistent across disciplines — MANUAL: levels/grids cross-discipline consistency: discipline coordinator review

## Release conditions

- CRITICAL/HIGH = 0 required for IFC. MEDIUM must be corrected or formally accepted.
- HUM-001/002/003 must be recorded by authorised persons in an approvals file; this engine and AI never record them.
- PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).
