# CAD QA REPORT — PKS2-SET-REV00.dxf

Date 2026-12-05 · target status **IFA** · engine icsqa (ICS-ENG-CAD-STD-001 Rev00 + A1)

## VERDICT: **FAIL**  ·  Score 24/100  ·  IFC release: **BLOCKED**

## HARDCORE VISUAL AUDIT (A2): **FAIL**  ·  RELEASE (any issue): **BLOCKED**

> A2: no sheet may be released (IFR/IFA/IFC) until every HVA rule has zero findings AND HUM-004 (human visual audit of each sheet at print size, 156 zoom tiles in `tiles/`) is recorded.

> PASS does not equal engineering approval. IFC release requires authorized human technical approval (ICS-ENG-CAD-STD-001 §23 Level 2 + Level 3).

| CRITICAL | HIGH | MEDIUM | LOW | INFO |
|---:|---:|---:|---:|---:|
| 0 | 160 | 174 | 345 | 1 |

Source files unchanged after run: **YES** (sha256 before/after; engine works on copies; no automated fixes applied). Run time 30.0 s.

## Coverage (automated vs manual)

| Method | PASS | FAIL | NOT_CHECKED | MANUAL |
|---|---:|---:|---:|---:|
| deterministic | 33 | 14 | 0 | 0 |
| visual | 3 | 0 | 1 | 0 |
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
| TXT-001 | PASS | 0 | Printed text height >= 1.8 mm (incl. dimension text) | 2136 printed text instances |
| TXT-002 | PASS | 0 | Text styles use approved fonts | only styles referenced by printed text |
| TXT-003 | PASS | 0 | No overlapping text (printed) |  |
| TXT-004 | PASS | 0 | Model text not visible in any viewport |  |
| TXT-005 | PASS | 0 | No stretched text (width factor 1.0) |  |
| DIM-003 | PASS | 0 | One approved dimension style in use | 195 dimensions |
| DIM-008 | PASS | 0 | Dimension, extension, leader and annotation lines plot at 0.00 mm (STD A3) |  |
| CRD-001 | PASS | 0 | Sheet references in callouts/notes point to sheets in the set |  |
| GEO-003 | FAIL | 10 | No zero-length geometry | 4985 segments scanned |
| GEO-001 | FAIL | 87 | No exact duplicate geometry | 87 duplicate groups (tol 1.0 mm) |
| GEO-002 | FAIL | 256 | No collinear overlapping segments |  |
| GEO-004 | PASS | 0 | Hatch pattern prints with spacing >= 0.8 mm |  |
| GEO-005 | PASS | 0 | Cross-discipline clash candidates (needs human confirmation) | 322 closed outlines in disciplines ['E', 'FP', 'M', 'S'] |
| DIM-001 | PASS | 0 | Dimension override text equals measured geometry | 195 dims, 0 with override text |
| DIM-002 | FAIL | 76 | Dimension defpoints lie on drawn geometry | 195 linear dims; endpoint must lie within 5.0 mm of a vertex or segment |
| DIM-004 | PASS | 0 | Dimension text clear of other text/dimension text |  |
| DIM-005 | PASS | 0 | Dimension lines do not cross each other |  |
| DIM-006 | PASS | 0 | No duplicate dimensions |  |
| DIM-007 | PASS | 0 | Plan/section/detail views carry dimensions | keyword heuristic on view titles; detail completeness itself is AI-001/human |
| HVA-001 | FAIL | 14 | Leader line does not cross any text except its own |  |
| HVA-002 | FAIL | 7 | Leaders do not cross each other |  |
| HVA-003 | FAIL | 8 | Dimension/extension lines do not cross text |  |
| HVA-004 | FAIL | 28 | Leaders do not cross dimension/extension lines |  |
| HVA-005 | FAIL | 102 | Linework does not cross text |  |
| HVA-006 | FAIL | 6 | Text clearance >= 1.0 mm printed |  |
| HVA-007 | FAIL | 31 | Leader start points at drawn geometry |  |
| HVA-008 | FAIL | 1 | No text clipped by a viewport edge |  |
| HVA-009 | FAIL | 50 | Leader does not cut through more than 3 drawing lines |  |
| VIS-001 | PASS | 0 | PDF page count and page size match layouts | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-002 | PASS | 0 | No ink in margin band / page edge (clipping) | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-003 | PASS | 0 | No solid-black blobs from dense hatch | PKS2-SET-REV00.pdf, 26 pages @ 50 dpi |
| VIS-004 | NOT_CHECKED | 0 | PDF pages carry the drawing numbers of the source layouts, in order | PDF has no text layer (text drawn as vectors) and no OCR engine; page numbers not verified |
| AI-001 | NOT_CHECKED | 0 | Construction detail completeness review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| AI-002 | NOT_CHECKED | 0 | Missing annotation / callout plausibility review | no AI review supplied (see CAD_REVIEWER.md); not executed |
| HUM-001 | MANUAL | 0 | Structural design & calculations approved by licensed engineer | no human approval recorded (no approvals file given) |
| HUM-002 | MANUAL | 0 | Level 2 technical QC signed (§23) | no human approval recorded (no approvals file given) |
| HUM-003 | MANUAL | 0 | Level 3 final approval / IFC release authorised (§23) | no human approval recorded (no approvals file given) |
| HUM-004 | MANUAL | 0 | Human visual audit of every sheet at print size signed (A2) | no human approval recorded (no approvals file given) |
| CRD-002 | MANUAL | 0 | Levels / grids consistent across disciplines | levels/grids cross-discipline consistency: discipline coordinator review |

## Drafting findings

### HIGH (160)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | HVA-001 | PKS2-A-101 #D48 model(1023700.0, 7500.0) | leader crosses text 'A-203' | leader #D48 through text box (310.8, 157.1, 317.8, 158.9) (paper mm) [img PKS2-A-101.png #5] |  |
| 2 | HVA-001 | PKS2-A-101 #D4B model(995000.0, 7500.0) | leader crosses text 'A-204' | leader #D4B through text box (23.8, 157.1, 30.8, 158.9) (paper mm) [img PKS2-A-101.png #6] |  |
| 3 | HVA-001 | PKS2-A-102 #10C1 model(2023700.0, 7500.0) | leader crosses text 'A-203' | leader #10C1 through text box (310.8, 157.1, 317.8, 158.9) (paper mm) [img PKS2-A-102.png #3] |  |
| 4 | HVA-001 | PKS2-A-102 #10C4 model(1995000.0, 7500.0) | leader crosses text 'A-204' | leader #10C4 through text box (23.8, 157.1, 30.8, 158.9) (paper mm) [img PKS2-A-102.png #4] |  |
| 5 | HVA-001 | PKS2-A-103 #11B8 model(2998500.0, -4600.0) | leader crosses text 'RWP Ø3" (5 titik) ASUMSI' | leader #11B8 through text box (64.0, 36.1, 94.6, 37.9) (paper mm) [img PKS2-A-103.png #3] |  |
| 6 | HVA-001 | PKS2-A-104 #1274 model(4006600.0, -1300.0) | leader crosses text 'SHAFT' | leader #1274 through text box (144.1, 65.7, 145.9, 74.3) (paper mm) [img PKS2-A-104.png #1] |  |
| 7 | HVA-001 | PKS2-A-105 #13A5 model(5006600.0, -1300.0) | leader crosses text 'SHAFT' | leader #13A5 through text box (144.1, 65.7, 145.9, 74.3) (paper mm) [img PKS2-A-105.png #1] |  |
| 8 | HVA-001 | PKS2-A-301 #1B3A model(10012820.0, 7550.0) | leader crosses text 'Ring balok 15x20, 4D10 Ø8-200' | leader #1B3A through text box (148.8, 167.6, 186.2, 169.4) (paper mm) [img PKS2-A-301.png #7] |  |
| 9 | HVA-001 | PKS2-A-501 #1F49 model(13006150.0, -731.2) | leader crosses text '1000' | leader #1F49 through text box (120.4, 144.0, 128.5, 146.5) (paper mm) [img PKS2-A-501.png #8] |  |
| 10 | HVA-001 | PKS2-A-502 #20DD model(14002775.0, 160.0) | leader crosses text '±0.00' | leader #20DD through text box (122.5, 66.7, 129.8, 68.7) (paper mm) [img PKS2-A-502.png #8] |  |
| 11 | HVA-001 | PKS2-A-502 #20B5 model(14002775.0, 8360.0) | leader crosses text '+8.20 RING' | leader #20B5 through text box (122.5, 230.7, 137.9, 232.7) (paper mm) [img PKS2-A-502.png #9] |  |
| 12 | HVA-001 | PKS2-S-502 #2ACB model(20241436.0, -650.0) | leader crosses text 'Plat t=12 cm, D10-250 bawah dua ara' | leader #2ACB through text box (221.8, 21.0, 267.4, 22.8) (paper mm) [img PKS2-S-502.png #4] |  |
| 13 | HVA-001 | PKS2-S-502 #2AC3 model(20241164.0, 300.0) | leader crosses text 'Tulangan atas Ø8-250 dua arah (E.20' | leader #2AC3 through text box (163.3, 68.5, 208.2, 70.3) (paper mm) [img PKS2-S-502.png #5] |  |
| 14 | HVA-001 | PKS2-ME-101 #2DC5 model(23006600.0, -1300.0) | leader crosses text 'SHAFT' | leader #2DC5 through text box (144.1, 65.7, 145.9, 74.3) (paper mm) [img PKS2-ME-101.png #1] |  |
| 15 | HVA-002 | PKS2-A-102 #E50 paper(143.5, 70.2) | leaders cross each other | #E50 x #E51 at paper (143.5,70.2) [img PKS2-A-102.png #5] |  |
| 16 | HVA-002 | PKS2-A-104 #135C paper(258.4, 160.4) | leaders cross each other | #135C x #1274 at paper (258.4,160.4) [img PKS2-A-104.png #2] |  |
| 17 | HVA-002 | PKS2-A-104 #1274 paper(258.4, 213.4) | leaders cross each other | #1274 x #1354 at paper (258.4,213.4) [img PKS2-A-104.png #3] |  |
| 18 | HVA-002 | PKS2-A-105 #13A5 paper(258.4, 176.7) | leaders cross each other | #13A5 x #14B6 at paper (258.4,176.7) [img PKS2-A-105.png #2] |  |
| 19 | HVA-002 | PKS2-A-105 #13A5 paper(258.4, 213.4) | leaders cross each other | #13A5 x #14AE at paper (258.4,213.4) [img PKS2-A-105.png #3] |  |
| 20 | HVA-002 | PKS2-S-503 #2C63 paper(271.1, 120.9) | leaders cross each other | #2C63 x #2C5F at paper (271.1,120.9) [img PKS2-S-503.png #2] |  |
| 21 | HVA-002 | PKS2-ME-501 #2FF3 paper(134.7, 125.8) | leaders cross each other | #2FF3 x #2FF7 at paper (134.7,125.8) [img PKS2-ME-501.png #1] |  |
| 22 | HVA-003 | PKS2-A-101 #7AB model(1017910.0, 5829.0) | dim crosses text 'NAIK' | dim #7AB through text box (253.0, 140.3, 259.8, 142.3) (paper mm) [img PKS2-A-101.png #7] |  |
| 23 | HVA-003 | PKS2-A-102 #E55 model(2019693.5, 9930.0) | dim crosses text '1000' | dim #E55 through text box (273.0, 178.3, 275.5, 186.3) (paper mm) [img PKS2-A-102.png #6] |  |
| 24 | HVA-003 | PKS2-A-102 #E54 model(2019693.5, 9930.0) | dim crosses text '1000' | dim #E54 through text box (273.0, 178.3, 275.5, 186.3) (paper mm) [img PKS2-A-102.png #7] |  |
| 25 | HVA-003 | PKS2-A-103 #11D3 model(3008000.0, 16700.0) | dim crosses text 'Penangkal petir (E.57): splitzen di' | dim #11D3 through text box (112.5, 249.1, 205.5, 250.9) (paper mm) [img PKS2-A-103.png #4] |  |
| 26 | HVA-003 | PKS2-A-103 #11C4 model(3008000.0, 16700.0) | dim crosses text 'Penangkal petir (E.57): splitzen di' | dim #11C4 through text box (112.5, 249.1, 205.5, 250.9) (paper mm) [img PKS2-A-103.png #5] |  |
| 27 | HVA-003 | PKS2-A-301 #1AA4 model(10017380.0, 900.0) | dim crosses text 'Aspal (E.60) + sirtu 15 cm' | dim #1AA4 through text box (231.8, 101.1, 262.0, 102.9) (paper mm) [img PKS2-A-301.png #8] |  |
| 28 | HVA-003 | PKS2-A-302 #1C3E model(10985820.0, 3300.0) | dim crosses text 'Anak balok B2 15x25 (E.19)' | dim #1C3E through text box (27.6, 125.1, 60.2, 126.9) (paper mm) [img PKS2-A-302.png #10] |  |
| 29 | HVA-003 | PKS2-S-502 #2A3B model(20120675.0, -1525.0) | dim crosses text '50' | dim #2A3B through text box (162.5, 99.2, 165.0, 103.2) (paper mm) [img PKS2-S-502.png #6] |  |
| 30 | HVA-004 | PKS2-A-103 #11BC paper(275.0, 180.1) | leader crosses dimension/extension line | leader #11BC x dim #11F1 at paper (275.0,180.1) [img PKS2-A-103.png #6] |  |
| 31 | HVA-004 | PKS2-A-103 #11B0 paper(275.0, 221.5) | leader crosses dimension/extension line | leader #11B0 x dim #11F1 at paper (275.0,221.5) [img PKS2-A-103.png #7] |  |
| 32 | HVA-004 | PKS2-A-104 #1274 paper(258.4, 183.0) | leader crosses dimension/extension line | leader #1274 x dim #1336 at paper (258.4,183.0) [img PKS2-A-104.png #4] |  |
| 33 | HVA-004 | PKS2-A-104 #1274 paper(258.4, 183.0) | leader crosses dimension/extension line | leader #1274 x dim #1327 at paper (258.4,183.0) [img PKS2-A-104.png #5] |  |
| 34 | HVA-004 | PKS2-A-105 #13A5 paper(258.4, 183.0) | leader crosses dimension/extension line | leader #13A5 x dim #1490 at paper (258.4,183.0) [img PKS2-A-105.png #4] |  |
| 35 | HVA-004 | PKS2-A-105 #13A5 paper(258.4, 183.0) | leader crosses dimension/extension line | leader #13A5 x dim #1481 at paper (258.4,183.0) [img PKS2-A-105.png #5] |  |
| 36 | HVA-004 | PKS2-A-301 #1B62 paper(176.5, 68.5) | leader crosses dimension/extension line | leader #1B62 x dim #1B0D at paper (176.5,68.5) [img PKS2-A-301.png #9] |  |
| 37 | HVA-004 | PKS2-A-301 #1B62 paper(173.0, 72.3) | leader crosses dimension/extension line | leader #1B62 x dim #1AFE at paper (173.0,72.3) [img PKS2-A-301.png #10] |  |
| 38 | HVA-004 | PKS2-A-301 #1B62 paper(173.0, 72.3) | leader crosses dimension/extension line | leader #1B62 x dim #1B0D at paper (173.0,72.3) [img PKS2-A-301.png #11] |  |
| 39 | HVA-004 | PKS2-A-301 #1B5E paper(123.6, 68.5) | leader crosses dimension/extension line | leader #1B5E x dim #1AFE at paper (123.6,68.5) [img PKS2-A-301.png #12] |  |
| 40 | HVA-004 | PKS2-A-301 #1B56 paper(73.7, 68.5) | leader crosses dimension/extension line | leader #1B56 x dim #1AEF at paper (73.7,68.5) [img PKS2-A-301.png #13] |  |
| 41 | HVA-004 | PKS2-A-501 #1F3D paper(84.0, 136.0) | leader crosses dimension/extension line | leader #1F3D x dim #1F07 at paper (84.0,136.0) [img PKS2-A-501.png #9] |  |
| 42 | HVA-004 | PKS2-A-501 #1F3D paper(80.5, 143.0) | leader crosses dimension/extension line | leader #1F3D x dim #1ECB at paper (80.5,143.0) [img PKS2-A-501.png #10] |  |
| 43 | HVA-004 | PKS2-A-501 #1F49 paper(132.2, 136.0) | leader crosses dimension/extension line | leader #1F49 x dim #1F07 at paper (132.2,136.0) [img PKS2-A-501.png #11] |  |
| 44 | HVA-004 | PKS2-A-501 #1F49 paper(126.0, 143.0) | leader crosses dimension/extension line | leader #1F49 x dim #1EDA at paper (126.0,143.0) [img PKS2-A-501.png #12] |  |
| 45 | HVA-004 | PKS2-A-501 #1F49 paper(117.8, 152.2) | leader crosses dimension/extension line | leader #1F49 x dim #1ECB at paper (117.8,152.2) [img PKS2-A-501.png #13] |  |
| 46 | HVA-004 | PKS2-A-501 #1F49 paper(117.8, 152.2) | leader crosses dimension/extension line | leader #1F49 x dim #1EDA at paper (117.8,152.2) [img PKS2-A-501.png #14] |  |
| 47 | HVA-004 | PKS2-S-502 #2A6B paper(105.0, 97.8) | leader crosses dimension/extension line | leader #2A6B x dim #2A1D at paper (105.0,97.8) [img PKS2-S-502.png #7] |  |
| 48 | HVA-004 | PKS2-S-502 #2A67 paper(167.5, 115.9) | leader crosses dimension/extension line | leader #2A67 x dim #2A4A at paper (167.5,115.9) [img PKS2-S-502.png #8] |  |
| 49 | HVA-004 | PKS2-S-502 #2A5F paper(167.5, 157.7) | leader crosses dimension/extension line | leader #2A5F x dim #2A4A at paper (167.5,157.7) [img PKS2-S-502.png #9] |  |
| 50 | HVA-004 | PKS2-S-502 #2A63 paper(167.5, 167.9) | leader crosses dimension/extension line | leader #2A63 x dim #2A4A at paper (167.5,167.9) [img PKS2-S-502.png #10] |  |
| 51 | HVA-004 | PKS2-S-502 #2ACB paper(246.7, 24.4) | leader crosses dimension/extension line | leader #2ACB x dim #2A9D at paper (246.7,24.4) [img PKS2-S-502.png #11] |  |
| 52 | HVA-004 | PKS2-S-502 #2AC7 paper(147.8, 24.4) | leader crosses dimension/extension line | leader #2AC7 x dim #2A9D at paper (147.8,24.4) [img PKS2-S-502.png #12] |  |
| 53 | HVA-004 | PKS2-S-502 #2ABB paper(213.6, 24.4) | leader crosses dimension/extension line | leader #2ABB x dim #2A9D at paper (213.6,24.4) [img PKS2-S-502.png #13] |  |
| 54 | HVA-004 | PKS2-S-503 #2BFD paper(60.7, 93.8) | leader crosses dimension/extension line | leader #2BFD x dim #2C10 at paper (60.7,93.8) [img PKS2-S-503.png #3] |  |
| 55 | HVA-004 | PKS2-S-503 #2BFD paper(57.4, 94.5) | leader crosses dimension/extension line | leader #2BFD x dim #2C01 at paper (57.4,94.5) [img PKS2-S-503.png #4] |  |
| 56 | HVA-004 | PKS2-S-503 #2BF9 paper(60.7, 99.8) | leader crosses dimension/extension line | leader #2BF9 x dim #2C10 at paper (60.7,99.8) [img PKS2-S-503.png #5] |  |
| 57 | HVA-004 | PKS2-S-503 #2C2B paper(177.7, 125.5) | leader crosses dimension/extension line | leader #2C2B x dim #2C46 at paper (177.7,125.5) [img PKS2-S-503.png #6] |  |
| 58 | HVA-005 | PKS2-A-101 #D67 model(1018227.2, 7720.3) | line crosses text '5000' | line #D67 through text box (258.3, 156.2, 260.8, 164.3) (paper mm) [img PKS2-A-101.png #8] |  |
| 59 | HVA-005 | PKS2-A-101 #D68 model(1018227.2, 7720.3) | line crosses text '5000' | line #D68 through text box (258.3, 156.2, 260.8, 164.3) (paper mm) [img PKS2-A-101.png #9] |  |
| 60 | HVA-005 | PKS2-A-102 #10AB model(2008725.1, -4141.6) | line crosses text '2800' | line #10AB through text box (160.5, 40.3, 168.6, 42.8) (paper mm) [img PKS2-A-102.png #8] |  |
| 61 | HVA-005 | PKS2-A-102 #107C model(2008600.0, 7180.0) | line crosses text '258 m²   plafon FFL+3.80' | line #107C through text box (134.7, 153.1, 191.9, 156.6) (paper mm) [img PKS2-A-102.png #9] |  |
| 62 | HVA-005 | PKS2-A-102 #108B model(1999303.5, 9957.5) | line crosses text 'DN' | line #108B through text box (70.3, 181.1, 76.6, 184.1) (paper mm) [img PKS2-A-102.png #10] |  |
| 63 | HVA-005 | PKS2-A-102 #E25 model(1999303.5, 9957.5) | line crosses text 'DN' | line #E25 through text box (70.3, 181.1, 76.6, 184.1) (paper mm) [img PKS2-A-102.png #11] |  |
| 64 | HVA-005 | PKS2-A-102 #E28 model(2000900.0, 10960.0) | line crosses text 'D01' | line #E28 through text box (83.9, 191.7, 88.7, 193.5) (paper mm) [img PKS2-A-102.png #12] |  |
| 65 | HVA-005 | PKS2-A-102 #E66 model(2017663.5, 13736.2) | line crosses text 'DN' | line #E66 through text box (253.9, 218.9, 260.2, 221.9) (paper mm) [img PKS2-A-102.png #13] |  |
| 66 | HVA-005 | PKS2-A-102 #E65 model(2017663.5, 13736.2) | line crosses text 'DN' | line #E65 through text box (253.9, 218.9, 260.2, 221.9) (paper mm) [img PKS2-A-102.png #14] |  |
| 67 | HVA-005 | PKS2-A-103 #1162 model(3013180.0, 9000.0) | line crosses text 'Nok / bubungan' | line #1162 through text box (210.8, 172.1, 229.3, 173.9) (paper mm) [img PKS2-A-103.png #8] |  |
| 68 | HVA-005 | PKS2-A-103 #11AF model(3001500.0, 15250.0) | line crosses text 'KK1' | line #11AF through text box (91.5, 234.6, 96.5, 236.4) (paper mm) [img PKS2-A-103.png #9] |  |
| 69 | HVA-005 | PKS2-A-104 #12CD model(4008700.0, -1400.0) | line crosses text 'RUANG 2' | line #12CD through text box (157.9, 67.8, 174.1, 70.3) (paper mm) [img PKS2-A-104.png #6] |  |
| 70 | HVA-005 | PKS2-A-104 #12CE model(4008700.0, -1400.0) | line crosses text 'RUANG 2' | line #12CE through text box (157.9, 67.8, 174.1, 70.3) (paper mm) [img PKS2-A-104.png #7] |  |
| 71 | HVA-005 | PKS2-A-104 #12CF model(4008700.0, -1400.0) | line crosses text 'RUANG 2' | line #12CF through text box (157.9, 67.8, 174.1, 70.3) (paper mm) [img PKS2-A-104.png #8] |  |
| 72 | HVA-005 | PKS2-A-104 #12C5 model(4002400.0, -900.0) | line crosses text 'RUANG 1' | line #12C5 through text box (94.9, 72.8, 111.1, 75.3) (paper mm) [img PKS2-A-104.png #9] |  |
| 73 | HVA-005 | PKS2-A-104 #12C4 model(4002400.0, -900.0) | line crosses text 'RUANG 1' | line #12C4 through text box (94.9, 72.8, 111.1, 75.3) (paper mm) [img PKS2-A-104.png #10] |  |
| 74 | HVA-005 | PKS2-A-104 #12CB model(4002400.0, -900.0) | line crosses text 'RUANG 1' | line #12CB through text box (94.9, 72.8, 111.1, 75.3) (paper mm) [img PKS2-A-104.png #11] |  |
| 75 | HVA-005 | PKS2-A-104 #1299 model(4006900.0, 8600.0) | line crosses text 'HALL' | line #1299 through text box (141.6, 167.2, 154.4, 170.8) (paper mm) [img PKS2-A-104.png #12] |  |
| 76 | HVA-005 | PKS2-A-104 #1298 model(4006900.0, 8000.0) | line crosses text '+4.20' | line #1298 through text box (143.4, 161.8, 152.6, 164.2) (paper mm) [img PKS2-A-104.png #13] |  |
| 77 | HVA-005 | PKS2-A-104 #1298 model(4006900.0, 8600.0) | line crosses text 'HALL' | line #1298 through text box (141.6, 167.2, 154.4, 170.8) (paper mm) [img PKS2-A-104.png #14] |  |
| 78 | HVA-005 | PKS2-A-104 #12B7 model(4006900.0, 8600.0) | line crosses text 'HALL' | line #12B7 through text box (141.6, 167.2, 154.4, 170.8) (paper mm) [img PKS2-A-104.png #15] |  |
| 79 | HVA-005 | PKS2-A-105 #13F0 model(5008700.0, -1850.0) | line crosses text 'FFL+3.20 (+7.40)' | line #13F0 through text box (155.8, 63.6, 176.2, 65.4) (paper mm) [img PKS2-A-105.png #6] |  |
| 80 | HVA-005 | PKS2-A-105 #13EC model(5008700.0, -1850.0) | line crosses text 'FFL+3.20 (+7.40)' | line #13EC through text box (155.8, 63.6, 176.2, 65.4) (paper mm) [img PKS2-A-105.png #7] |  |
| … | | | 80 more in CAD_QA_RESULT.json | | |

### MEDIUM (174)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | GEO-001 | PKS2-A-101 #D4C model(999050.0, 2350.0) | 2x duplicate segment (A-STAIR) | handles ['D4C', 'D59'] endpoints (999050,2350)-(1000050,2350) [img PKS2-A-101.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 2 | GEO-001 | PKS2-A-101 #D57 model(999050.0, 5650.0) | 3x duplicate segment (A-ROOF-HID, A-STAIR) | handles ['D57', 'D5A', 'D59'] endpoints (999050,5650)-(1000050,5650) [img PKS2-A-101.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 3 | GEO-001 | PKS2-A-101 #D62 model(1017410.0, 6129.0) | 2x duplicate segment (A-STAIR) | handles ['D62', 'D6F'] endpoints (1017410,6129)-(1018410,6129) [img PKS2-A-101.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 4 | GEO-001 | PKS2-A-101 #D6D model(1017410.0, 9429.0) | 3x duplicate segment (A-ROOF-HID, A-STAIR) | handles ['D6D', 'D70', 'D6F'] endpoints (1017410,9429)-(1018410,9429) [img PKS2-A-101.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 5 | GEO-001 | PKS2-A-103 #1136 model(3010000.0, -4000.0) | 2x duplicate segment (A-CUT, A-ROOF) | handles ['1136', '1134'] endpoints (3010000,-4000)-(3010000,15600) [img PKS2-A-103.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 6 | GEO-001 | PKS2-A-201 #1549 model(5999950.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1549', '1556'] endpoints (5999950,2100)-(6000950,2100) [img PKS2-A-201.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 7 | GEO-001 | PKS2-A-201 #1566 model(5981590.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1566', '1573'] endpoints (5981590,2100)-(5982590,2100) [img PKS2-A-201.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 8 | GEO-001 | PKS2-A-202 #16A4 model(6999050.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['16A4', '16B1'] endpoints (6999050,2100)-(7000050,2100) [img PKS2-A-202.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 9 | GEO-001 | PKS2-A-202 #16C1 model(7017410.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['16C1', '16CE'] endpoints (7017410,2100)-(7018410,2100) [img PKS2-A-202.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 10 | GEO-001 | PKS2-A-203 #17D3 model(8000000.0, 11137.0) | 2x duplicate segment (A-ROOF) | handles ['17D3', '17E5'] endpoints (8000000,11137)-(8015600,11137) [img PKS2-A-203.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 11 | GEO-001 | PKS2-A-203 #17ED model(8009429.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['17ED', '17F8'] endpoints (8009429,2100)-(8009429,3100) [img PKS2-A-203.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 12 | GEO-001 | PKS2-A-203 #17F1 model(8010429.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['17F1', '17F9'] endpoints (8010429,2100)-(8010429,3100) [img PKS2-A-203.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 13 | GEO-001 | PKS2-A-203 #17F5 model(8013729.0, 4200.0) | 2x duplicate segment (A-VIS-FINE) | handles ['17F5', '17FC'] endpoints (8013729,4200)-(8013729,5200) [img PKS2-A-203.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 14 | GEO-001 | PKS2-A-204 #1900 model(8984400.0, 11137.0) | 2x duplicate segment (A-ROOF) | handles ['1900', '1916'] endpoints (8984400,11137)-(9004000,11137) [img PKS2-A-204.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 15 | GEO-001 | PKS2-A-204 #191E model(8994350.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['191E', '1929'] endpoints (8994350,2100)-(8994350,3100) [img PKS2-A-204.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 16 | GEO-001 | PKS2-A-204 #1922 model(8993350.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1922', '192A'] endpoints (8993350,2100)-(8993350,3100) [img PKS2-A-204.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 17 | GEO-001 | PKS2-A-204 #1926 model(8990050.0, 4200.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1926', '192D'] endpoints (8990050,4200)-(8990050,5200) [img PKS2-A-204.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 18 | GEO-001 | PKS2-A-301 #1A04 model(10000200.0, 4200.0) | 3x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1A04', '1A0F', '1A0D'] endpoints (10000200,4200)-(10017250,4200) [img PKS2-A-301.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 19 | GEO-001 | PKS2-A-301 #1A0E model(10000200.0, 8000.0) | 3x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1A0E', '1A22', '1A0D'] endpoints (10000200,8000)-(10017250,8000) [img PKS2-A-301.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 20 | GEO-001 | PKS2-A-301 #1A70 model(10017410.0, 4200.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1A70', '1A71'] endpoints (10017410,4200)-(10018410,4200) [img PKS2-A-301.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 21 | GEO-001 | PKS2-A-302 #1BEF model(10984846.0, 8000.0) | 3x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1BEF', '1C03', '1BEE'] endpoints (10984846,8000)-(10999696,8000) [img PKS2-A-302.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 22 | GEO-001 | PKS2-A-302 #1BF0 model(10984846.0, 4200.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1BF0', '1BEE'] endpoints (10984846,4200)-(10999696,4200) [img PKS2-A-302.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 23 | GEO-001 | PKS2-A-501 #1E8D model(13005650.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1E8D', '1E98'] endpoints (13005650,2100)-(13005650,3100) [img PKS2-A-501.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 24 | GEO-001 | PKS2-A-501 #1E91 model(13006650.0, 2100.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1E91', '1E99'] endpoints (13006650,2100)-(13006650,3100) [img PKS2-A-501.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 25 | GEO-001 | PKS2-A-501 #1E95 model(13009950.0, 4200.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1E95', '1E9C'] endpoints (13009950,4200)-(13009950,5200) [img PKS2-A-501.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 26 | GEO-001 | PKS2-A-501 #1F59 model(13122350.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F59', '1F58'] endpoints (13122350,-500)-(13122350,500) [img PKS2-A-501.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 27 | GEO-001 | PKS2-A-501 #1F64 model(13125650.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F64', '1F71'] endpoints (13125650,-500)-(13125650,500) [img PKS2-A-501.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 28 | GEO-001 | PKS2-A-501 #1F65 model(13126650.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F65', '1F72'] endpoints (13126650,-500)-(13126650,500) [img PKS2-A-501.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 29 | GEO-001 | PKS2-A-501 #1F70 model(13129950.0, -500.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1F70', '1F73'] endpoints (13129950,-500)-(13129950,500) [img PKS2-A-501.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 30 | GEO-001 | PKS2-A-102 #E59 model(2000250.0, 228.0) | 2x duplicate segment (A-WALL-CUT) | handles ['E59', 'E5A'] endpoints (2000250,228)-(2000250,278) [img PKS2-A-102.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 31 | GEO-001 | PKS2-A-102 #E86 model(2007400.0, 228.0) | 2x duplicate segment (A-WALL-CUT) | handles ['E86', 'E87'] endpoints (2007400,228)-(2007400,278) [img PKS2-A-102.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 32 | GEO-001 | PKS2-A-103 #1135 model(3010000.0, 15600.0) | 2x duplicate segment (A-ROOF, E-CABLE) | handles ['1135', '11A1'] endpoints (3010000,15600)-(3017800,15600) [img PKS2-A-103.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 33 | GEO-001 | PKS2-A-202 #1683 model(7000050.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['1683', '1684'] endpoints (7000050,4150)-(7004675,4150) [img PKS2-A-202.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 34 | GEO-001 | PKS2-A-202 #1684 model(7004675.0, 4150.0) | 2x duplicate segment (A-HID, A-VIS) | handles ['1684', '1692'] endpoints (7004675,4150)-(7004675,8200) [img PKS2-A-202.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 35 | GEO-001 | PKS2-A-202 #1687 model(7005850.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['1687', '1688'] endpoints (7005850,4150)-(7007400,4150) [img PKS2-A-202.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 36 | GEO-001 | PKS2-A-202 #1688 model(7005850.0, 4150.0) | 2x duplicate segment (A-HID, A-VIS) | handles ['1688', '1692'] endpoints (7005850,4150)-(7005850,8200) [img PKS2-A-202.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 37 | GEO-001 | PKS2-A-202 #168B model(7007250.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['168B', '168C'] endpoints (7007250,4150)-(7010200,4150) [img PKS2-A-202.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 38 | GEO-001 | PKS2-A-202 #168C model(7010200.0, 4150.0) | 2x duplicate segment (A-VIS) | handles ['168C', '168F'] endpoints (7010200,4150)-(7010200,8200) [img PKS2-A-202.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 39 | GEO-001 | PKS2-A-204 #18E4 model(9002846.0, 4150.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['18E4', '18E5'] endpoints (9002846,4150)-(9002846,8200) [img PKS2-A-204.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 40 | GEO-001 | PKS2-A-301 #19E1 model(9999825.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['19E1', '19E3'] endpoints (9999825,-50)-(10017375,-50) [img PKS2-A-301.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 41 | GEO-001 | PKS2-A-301 #1A06 model(10000050.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1A06', '1A08'] endpoints (10000050,8000)-(10000200,8000) [img PKS2-A-301.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 42 | GEO-001 | PKS2-A-301 #1A0A model(10017250.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1A0A', '1A0C'] endpoints (10017250,8000)-(10017400,8000) [img PKS2-A-301.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 43 | GEO-001 | PKS2-A-302 #1BB5 model(10984825.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1BB5', '1BB7'] endpoints (10984825,-50)-(11000175,-50) [img PKS2-A-302.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 44 | GEO-001 | PKS2-A-302 #1BDD model(10984696.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1BDD', '1BDF'] endpoints (10984696,8000)-(10984846,8000) [img PKS2-A-302.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 45 | GEO-001 | PKS2-A-302 #1BDF model(10984696.0, 8200.0) | 2x duplicate segment (A-CUT) | handles ['1BDF', '1BE1'] endpoints (10984696,8200)-(10984846,8200) [img PKS2-A-302.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 46 | GEO-001 | PKS2-A-302 #1BE1 model(10984696.0, 10368.0) | 2x duplicate segment (A-CUT) | handles ['1BE1', '1BE3'] endpoints (10984696,10368)-(10984846,10368) [img PKS2-A-302.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 47 | GEO-001 | PKS2-A-302 #1BE5 model(11003696.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['1BE5', '1BE7'] endpoints (11003696,8000)-(11003846,8000) [img PKS2-A-302.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 48 | GEO-001 | PKS2-A-302 #1BE7 model(11003696.0, 8200.0) | 2x duplicate segment (A-CUT) | handles ['1BE7', '1BE9'] endpoints (11003696,8200)-(11003846,8200) [img PKS2-A-302.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 49 | GEO-001 | PKS2-A-302 #1BE9 model(11003696.0, 10368.0) | 2x duplicate segment (A-CUT) | handles ['1BE9', '1BEB'] endpoints (11003696,10368)-(11003846,10368) [img PKS2-A-302.png #9] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 50 | GEO-001 | PKS2-A-401 #1D84 model(12240030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D84', '1D85'] endpoints (12240030,0)-(12240970,0) [img PKS2-A-401.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 51 | GEO-001 | PKS2-A-401 #1D84 model(12240970.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D84', '1D85'] endpoints (12240970,0)-(12240970,2270) [img PKS2-A-401.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 52 | GEO-001 | PKS2-A-401 #1D84 model(12240030.0, 2270.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D84', '1D85'] endpoints (12240030,2270)-(12240970,2270) [img PKS2-A-401.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 53 | GEO-001 | PKS2-A-401 #1D84 model(12240030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1D84', '1D85'] endpoints (12240030,0)-(12240030,2270) [img PKS2-A-401.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 54 | GEO-001 | PKS2-A-401 #1DAB model(12361177.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DAB', '1DAD'] endpoints (12361177,0)-(12361177,2270) [img PKS2-A-401.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 55 | GEO-001 | PKS2-A-401 #1DAB model(12360030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DAB', '1DAC'] endpoints (12360030,0)-(12360030,2270) [img PKS2-A-401.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 56 | GEO-001 | PKS2-A-401 #1DAC model(12360798.0, 0.0) | 2x duplicate segment (A-VIS-FINE) | handles ['1DAC', '1DAD'] endpoints (12360798,0)-(12360798,2270) [img PKS2-A-401.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 57 | GEO-001 | PKS2-A-401 #1DD3 model(12480030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD3', '1DD4'] endpoints (12480030,0)-(12480870,0) [img PKS2-A-401.png #8] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 58 | GEO-001 | PKS2-A-401 #1DD3 model(12480870.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD3', '1DD4'] endpoints (12480870,0)-(12480870,2270) [img PKS2-A-401.png #9] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 59 | GEO-001 | PKS2-A-401 #1DD3 model(12480030.0, 2270.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD3', '1DD4'] endpoints (12480030,2270)-(12480870,2270) [img PKS2-A-401.png #10] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 60 | GEO-001 | PKS2-A-401 #1DD3 model(12480030.0, 0.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['1DD3', '1DD4'] endpoints (12480030,0)-(12480030,2270) [img PKS2-A-401.png #11] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 61 | GEO-001 | PKS2-A-401 #1E31 model(12600000.0, 150.0) | 2x duplicate segment (A-CUT) | handles ['1E31', '1E34'] endpoints (12600000,150)-(12600100,150) [img PKS2-A-401.png #12] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 62 | GEO-001 | PKS2-A-401 #1E33 model(12600000.0, 250.0) | 2x duplicate segment (A-CUT) | handles ['1E33', '1E34'] endpoints (12600000,250)-(12600100,250) [img PKS2-A-401.png #13] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 63 | GEO-001 | PKS2-A-502 #2023 model(14000175.0, -50.0) | 2x duplicate segment (A-VIS, A-VIS-FINE) | handles ['2023', '2025'] endpoints (14000175,-50)-(14002300,-50) [img PKS2-A-502.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 64 | GEO-001 | PKS2-A-502 #2037 model(14000050.0, 5100.0) | 2x duplicate segment (A-CUT) | handles ['2037', '2038'] endpoints (14000050,5100)-(14000200,5100) [img PKS2-A-502.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 65 | GEO-001 | PKS2-A-502 #2038 model(14000050.0, 6600.0) | 3x duplicate segment (A-CUT) | handles ['2038', '203B', '203D'] endpoints (14000050,6600)-(14000200,6600) [img PKS2-A-502.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 66 | GEO-001 | PKS2-A-502 #203B model(14000050.0, 8000.0) | 2x duplicate segment (A-CUT) | handles ['203B', '203F'] endpoints (14000050,8000)-(14000200,8000) [img PKS2-A-502.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 67 | GEO-001 | PKS2-A-502 #20F5 model(14120000.0, 0.0) | 2x duplicate segment (A-CUT) | handles ['20F5', '20F7'] endpoints (14120000,0)-(14120150,0) [img PKS2-A-502.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 68 | GEO-001 | PKS2-A-502 #2100 model(14119980.0, 210.0) | 2x duplicate segment (A-CUT, A-VIS) | handles ['2100', '2101'] endpoints (14119980,210)-(14120300,210) [img PKS2-A-502.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 69 | GEO-001 | PKS2-A-502 #2119 model(14239900.0, 0.0) | 2x duplicate segment (A-CUT) | handles ['2119', '211D'] endpoints (14239900,0)-(14240300,0) [img PKS2-A-502.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 70 | GEO-001 | PKS2-A-601 #21F1 model(14994810.0, -1343.0) | 2x duplicate segment (A-VIS) | handles ['21F1', '21FE'] endpoints (14994810,-1343)-(14994909,-1400) [img PKS2-A-601.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 71 | GEO-001 | PKS2-A-601 #220F model(14995234.0, -1384.0) | 2x duplicate segment (A-VIS) | handles ['220F', '2216'] endpoints (14995234,-1384)-(14995333,-1441) [img PKS2-A-601.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 72 | GEO-001 | PKS2-A-601 #2218 model(14995446.0, -1404.0) | 2x duplicate segment (A-VIS) | handles ['2218', '221F'] endpoints (14995446,-1404)-(14995545,-1462) [img PKS2-A-601.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 73 | GEO-001 | PKS2-A-601 #228F model(14977090.0, 7675.0) | 2x duplicate segment (A-VIS) | handles ['228F', '2290'] endpoints (14977090,7675)-(14977090,7675) [img PKS2-A-601.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 74 | GEO-001 | PKS2-S-103 #25C9 model(18000050.0, -2846.0) | 2x duplicate segment (A-CUT) | handles ['25C9', '25F3'] endpoints (18000050,-2846)-(18000200,-2846) [img PKS2-S-103.png #1] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 75 | GEO-001 | PKS2-S-103 #25C9 model(18000200.0, -2846.0) | 2x duplicate segment (A-CUT) | handles ['25C9', '25F3'] endpoints (18000200,-2846)-(18000200,-2696) [img PKS2-S-103.png #2] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 76 | GEO-001 | PKS2-S-103 #25C9 model(18000050.0, -2696.0) | 2x duplicate segment (A-CUT) | handles ['25C9', '25F3'] endpoints (18000050,-2696)-(18000200,-2696) [img PKS2-S-103.png #3] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 77 | GEO-001 | PKS2-S-103 #25C9 model(18000050.0, -2846.0) | 2x duplicate segment (A-CUT) | handles ['25C9', '25F3'] endpoints (18000050,-2846)-(18000050,-2696) [img PKS2-S-103.png #4] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 78 | GEO-001 | PKS2-S-103 #25F1 model(18010050.0, 154.0) | 2x duplicate segment (A-CUT) | handles ['25F1', '2601'] endpoints (18010050,154)-(18010200,154) [img PKS2-S-103.png #5] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 79 | GEO-001 | PKS2-S-103 #25F1 model(18010200.0, 154.0) | 2x duplicate segment (A-CUT) | handles ['25F1', '2601'] endpoints (18010200,154)-(18010200,304) [img PKS2-S-103.png #6] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| 80 | GEO-001 | PKS2-S-103 #25F1 model(18010050.0, 304.0) | 2x duplicate segment (A-CUT) | handles ['25F1', '2601'] endpoints (18010050,304)-(18010200,304) [img PKS2-S-103.png #7] | Delete the duplicate (OVERKILL on a copy, then inspect). |
| … | | | 94 more in CAD_QA_RESULT.json | | |

### LOW (345)

| # | Rule | Location | Finding | Evidence | Action |
|---:|---|---|---|---|---|
| 1 | LAY-004 | Model #7A3 | 45 entities with explicit linetype in Model | first #7A3 DIMENSION linetype=Continuous | Set colour/lineweight/linetype to ByLayer. |
| 2 | LAY-004 | Model #7AD | 28 entities with explicit lineweight in Model | first #7AD INSERT lineweight=9 | Set colour/lineweight/linetype to ByLayer. |
| 3 | LAY-004 | Model #117F | 137 entities with explicit color in Model | first #117F HATCH color=7 | Set colour/lineweight/linetype to ByLayer. |
| 4 | GEO-003 | Model #7CE model(1009249.7, 229.4) | zero-length segment on A-WALL-CUT | start=end=(1009249.7,229.4) | Delete zero-length geometry. |
| 5 | GEO-003 | Model #17E6 model(8009429.0, 2100.0) | zero-length segment on A-VIS | start=end=(8009429.0,2100.0) | Delete zero-length geometry. |
| 6 | GEO-003 | Model #17EE model(8013729.0, 4200.0) | zero-length segment on A-VIS | start=end=(8013729.0,4200.0) | Delete zero-length geometry. |
| 7 | GEO-003 | Model #1917 model(8994350.0, 2100.0) | zero-length segment on A-VIS | start=end=(8994350.0,2100.0) | Delete zero-length geometry. |
| 8 | GEO-003 | Model #191F model(8990050.0, 4200.0) | zero-length segment on A-VIS | start=end=(8990050.0,4200.0) | Delete zero-length geometry. |
| 9 | GEO-003 | Model #1E86 model(13005650.0, 2100.0) | zero-length segment on A-VIS | start=end=(13005650.0,2100.0) | Delete zero-length geometry. |
| 10 | GEO-003 | Model #1E8E model(13009950.0, 4200.0) | zero-length segment on A-VIS | start=end=(13009950.0,4200.0) | Delete zero-length geometry. |
| 11 | GEO-003 | Model #21AD model(14989037.0, 529.1) | zero-length segment on A-VIS | start=end=(14989037.0,529.1) | Delete zero-length geometry. |
| 12 | GEO-003 | Model #2229 model(14996712.0, 1249.2) | zero-length segment on A-VIS | start=end=(14996712.0,1249.2) | Delete zero-length geometry. |
| 13 | GEO-003 | Model #2287 model(15000000.0, 3147.6) | zero-length segment on A-VIS | start=end=(15000000.0,3147.6) | Delete zero-length geometry. |
| 14 | GEO-002 | Model #113E model(3000000.0, 0.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 113E, 11A3 | Merge/trim overlapping collinear segments. |
| 15 | GEO-002 | Model #11A3 model(3007225.0, 0.0) | collinear overlap 1250 mm (S-BEAM-HID / A-VIS) | handles 11A3, 1180 | Merge/trim overlapping collinear segments. |
| 16 | GEO-002 | Model #1500 model(5981690.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 1500, 1575 | Merge/trim overlapping collinear segments. |
| 17 | GEO-002 | Model #1574 model(5982975.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) | handles 1574, 153C | Merge/trim overlapping collinear segments. |
| 18 | GEO-002 | Model #1539 model(6000050.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) | handles 1539, 1558 | Merge/trim overlapping collinear segments. |
| 19 | GEO-002 | Model #1645 model(6999000.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 1645, 16B2 | Merge/trim overlapping collinear segments. |
| 20 | GEO-002 | Model #167E model(6999950.0, 0.0) | collinear overlap 100 mm (A-VIS / A-VIS) | handles 167E, 16B3 | Merge/trim overlapping collinear segments. |
| 21 | GEO-002 | Model #1681 model(7017360.0, 0.0) | collinear overlap 15 mm (A-VIS / A-VIS) | handles 1681, 16CF | Merge/trim overlapping collinear segments. |
| 22 | GEO-002 | Model #177F model(7999825.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 177F, 17B7 | Merge/trim overlapping collinear segments. |
| 23 | GEO-002 | Model #18A6 model(8985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 18A6, 18E1 | Merge/trim overlapping collinear segments. |
| 24 | GEO-002 | Model #19DF model(9999050.0, 0.0) | collinear overlap 100 mm (A-GRND / A-VIS) | handles 19DF, 1A62 | Merge/trim overlapping collinear segments. |
| 25 | GEO-002 | Model #1BB3 model(10985175.0, 0.0) | collinear overlap 350 mm (A-GRND / A-VIS) | handles 1BB3, 1BC3 | Merge/trim overlapping collinear segments. |
| 26 | GEO-002 | Model #1BC3 model(10984825.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) | handles 1BC3, 1BB5 | Merge/trim overlapping collinear segments. |
| 27 | GEO-002 | Model #1BB5 model(10990175.0, 0.0) | collinear overlap 350 mm (A-VIS / A-VIS) | handles 1BB5, 1BC0 | Merge/trim overlapping collinear segments. |
| 28 | GEO-002 | Model #1C05 model(11005300.0, 0.0) | collinear overlap 700 mm (A-HID / A-TEXT) | handles 1C05, 1C24 | Merge/trim overlapping collinear segments. |
| 29 | GEO-002 | Model #1DA7 model(12240000.0, 0.0) | collinear overlap 1000 mm (A-GRND / A-CUT) | handles 1DA7, 1D83 | Merge/trim overlapping collinear segments. |
| 30 | GEO-002 | Model #1D83 model(12240030.0, 0.0) | collinear overlap 940 mm (A-CUT / A-VIS) | handles 1D83, 1D84 | Merge/trim overlapping collinear segments. |
| 31 | GEO-002 | Model #1DCF model(12360000.0, 0.0) | collinear overlap 1207 mm (A-GRND / A-CUT) | handles 1DCF, 1DAA | Merge/trim overlapping collinear segments. |
| 32 | GEO-002 | Model #1DAA model(12360030.0, 0.0) | collinear overlap 768 mm (A-CUT / A-VIS-FINE) | handles 1DAA, 1DAC | Merge/trim overlapping collinear segments. |
| 33 | GEO-002 | Model #1DAC model(12360030.0, 0.0) | collinear overlap 768 mm (A-VIS-FINE / A-VIS) | handles 1DAC, 1DAB | Merge/trim overlapping collinear segments. |
| 34 | GEO-002 | Model #1DAB model(12360798.5, 0.0) | collinear overlap 379 mm (A-VIS / A-VIS-FINE) | handles 1DAB, 1DAD | Merge/trim overlapping collinear segments. |
| 35 | GEO-002 | Model #1DF6 model(12480000.0, 0.0) | collinear overlap 900 mm (A-GRND / A-CUT) | handles 1DF6, 1DD2 | Merge/trim overlapping collinear segments. |
| 36 | GEO-002 | Model #1DD2 model(12480030.0, 0.0) | collinear overlap 840 mm (A-CUT / A-VIS) | handles 1DD2, 1DD3 | Merge/trim overlapping collinear segments. |
| 37 | GEO-002 | Model #1EA2 model(13002250.0, 0.0) | collinear overlap 350 mm (A-GRND / A-CUT) | handles 1EA2, 1EA1 | Merge/trim overlapping collinear segments. |
| 38 | GEO-002 | Model #211D model(14240050.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 211D, 211B | Merge/trim overlapping collinear segments. |
| 39 | GEO-002 | Model #244B model(17005850.0, 0.0) | collinear overlap 1175 mm (A-GRID / A-VIS) | handles 244B, 24A3 | Merge/trim overlapping collinear segments. |
| 40 | GEO-002 | Model #258A model(18000000.0, 0.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 258A, 2602 | Merge/trim overlapping collinear segments. |
| 41 | GEO-002 | Model #2A5A model(20119000.0, 0.0) | collinear overlap 20 mm (A-TEXT / A-GRND) | handles 2A5A, 29F7 | Merge/trim overlapping collinear segments. |
| 42 | GEO-002 | Model #29F7 model(20119825.0, 0.0) | collinear overlap 725 mm (A-GRND / A-CUT) | handles 29F7, 2A01 | Merge/trim overlapping collinear segments. |
| 43 | GEO-002 | Model #2A75 model(20242075.0, 0.0) | collinear overlap 200 mm (A-CUT / A-CUT) | handles 2A75, 2A79 | Merge/trim overlapping collinear segments. |
| 44 | GEO-002 | Model #2A7A model(20242075.0, 0.0) | collinear overlap 150 mm (A-VIS / A-CUT) | handles 2A7A, 2A77 | Merge/trim overlapping collinear segments. |
| 45 | GEO-002 | Model #2BDE model(21120075.0, 0.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 2BDE, 2BDA | Merge/trim overlapping collinear segments. |
| 46 | GEO-002 | Model #2CBF model(21999850.0, 0.0) | collinear overlap 400 mm (A-CUT / A-CUT) | handles 2CBF, 2CC1 | Merge/trim overlapping collinear segments. |
| 47 | GEO-002 | Model #2FDA model(24999425.0, 0.0) | collinear overlap 50 mm (A-CUT / S-STEEL) | handles 2FDA, 2FDD | Merge/trim overlapping collinear segments. |
| 48 | GEO-002 | Model #1151 model(3000000.0, 5000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 1151, 11A5 | Merge/trim overlapping collinear segments. |
| 49 | GEO-002 | Model #11A5 model(3010100.0, 5000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 11A5, 1152 | Merge/trim overlapping collinear segments. |
| 50 | GEO-002 | Model #258D model(18000000.0, 5000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 258D, 2604 | Merge/trim overlapping collinear segments. |
| 51 | GEO-002 | Model #2DD6 model(23016825.0, 5000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) | handles 2DD6, 2E9B | Merge/trim overlapping collinear segments. |
| 52 | GEO-002 | Model #1165 model(3000000.0, 10000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 1165, 11A7 | Merge/trim overlapping collinear segments. |
| 53 | GEO-002 | Model #11A7 model(3010100.0, 10000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 11A7, 1166 | Merge/trim overlapping collinear segments. |
| 54 | GEO-002 | Model #2590 model(18000000.0, 10000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 2590, 2606 | Merge/trim overlapping collinear segments. |
| 55 | GEO-002 | Model #2DD9 model(23016825.0, 10000.0) | collinear overlap 250 mm (A-GRID / M-HVAC) | handles 2DD9, 2E9E | Merge/trim overlapping collinear segments. |
| 56 | GEO-002 | Model #1179 model(3000000.0, 15000.0) | collinear overlap 9900 mm (A-VIS-FINE / S-BEAM-HID) | handles 1179, 11A9 | Merge/trim overlapping collinear segments. |
| 57 | GEO-002 | Model #11A9 model(3010100.0, 15000.0) | collinear overlap 7100 mm (S-BEAM-HID / A-VIS-FINE) | handles 11A9, 117A | Merge/trim overlapping collinear segments. |
| 58 | GEO-002 | Model #2593 model(18000000.0, 15000.0) | collinear overlap 17200 mm (A-GRID / S-REBAR) | handles 2593, 2608 | Merge/trim overlapping collinear segments. |
| 59 | GEO-002 | Model #1578 model(5982625.0, 4150.0) | collinear overlap 17325 mm (A-VIS / A-VIS) | handles 1578, 153D | Merge/trim overlapping collinear segments. |
| 60 | GEO-002 | Model #1682 model(7004675.0, 4150.0) | collinear overlap 4625 mm (A-VIS / A-VIS) | handles 1682, 1683 | Merge/trim overlapping collinear segments. |
| 61 | GEO-002 | Model #1688 model(7010200.0, 4150.0) | collinear overlap 150 mm (A-VIS / A-VIS) | handles 1688, 168B | Merge/trim overlapping collinear segments. |
| 62 | GEO-002 | Model #17BC model(8015175.0, 4150.0) | collinear overlap 404 mm (A-VIS-FINE / A-VIS) | handles 17BC, 17BB | Merge/trim overlapping collinear segments. |
| 63 | GEO-002 | Model #17BB model(8000154.0, 4150.0) | collinear overlap 15021 mm (A-VIS / A-VIS) | handles 17BB, 17BE | Merge/trim overlapping collinear segments. |
| 64 | GEO-002 | Model #18E5 model(8984825.0, 4150.0) | collinear overlap 15350 mm (A-VIS / A-VIS) | handles 18E5, 18E2 | Merge/trim overlapping collinear segments. |
| 65 | GEO-002 | Model #18E2 model(9000000.0, 4150.0) | collinear overlap 175 mm (A-VIS / A-VIS) | handles 18E2, 18E3 | Merge/trim overlapping collinear segments. |
| 66 | GEO-002 | Model #1A5E model(10017375.0, 4150.0) | collinear overlap 225 mm (A-CUT / A-CUT) | handles 1A5E, 1A03 | Merge/trim overlapping collinear segments. |
| 67 | GEO-002 | Model #1A03 model(10000050.0, 4150.0) | collinear overlap 150 mm (A-CUT / A-CUT) | handles 1A03, 1A06 | Merge/trim overlapping collinear segments. |
| 68 | GEO-002 | Model #1BDD model(10984825.0, 4150.0) | collinear overlap 21 mm (A-CUT / A-CUT) | handles 1BDD, 1BCD | Merge/trim overlapping collinear segments. |
| 69 | GEO-002 | Model #1BCD model(11003771.0, 4150.0) | collinear overlap 4000 mm (A-CUT / A-VIS-FINE) | handles 1BCD, 1C02 | Merge/trim overlapping collinear segments. |
| 70 | GEO-002 | Model #1C02 model(11003846.0, 4150.0) | collinear overlap 75 mm (A-VIS-FINE / A-CUT) | handles 1C02, 1BE5 | Merge/trim overlapping collinear segments. |
| 71 | GEO-002 | Model #2031 model(14000050.0, 4150.0) | collinear overlap 50 mm (A-CUT / A-CUT) | handles 2031, 2037 | Merge/trim overlapping collinear segments. |
| 72 | GEO-002 | Model #2037 model(14002300.0, 4150.0) | collinear overlap 100 mm (A-CUT / A-CUT) | handles 2037, 2033 | Merge/trim overlapping collinear segments. |
| 73 | GEO-002 | Model #2033 model(14000200.0, 4150.0) | collinear overlap 2100 mm (A-CUT / A-VIS) | handles 2033, 2034 | Merge/trim overlapping collinear segments. |
| 74 | GEO-002 | Model #E65 model(2018410.2, 13729.0) | collinear overlap 1000 mm (X-BASE / A-WALL-CUT) | handles E65, E66 | Merge/trim overlapping collinear segments. |
| 75 | GEO-002 | Model #1079 model(2000000.1, 15183.3) | collinear overlap 100 mm (A-GRID / A-WALL-CUT) | handles 1079, E26 | Merge/trim overlapping collinear segments. |
| 76 | GEO-002 | Model #1136 model(3010000.0, 15600.0) | collinear overlap 15600 mm (A-CUT / A-ROOF) | handles 1136, 1135 | Merge/trim overlapping collinear segments. |
| 77 | GEO-002 | Model #1135 model(3010000.0, 15300.0) | collinear overlap 300 mm (A-ROOF / E-CABLE) | handles 1135, 11A1 | Merge/trim overlapping collinear segments. |
| 78 | GEO-002 | Model #113A model(3006500.0, -2000.0) | collinear overlap 4000 mm (A-VIS-FINE / A-ANNO) | handles 113A, 1181 | Merge/trim overlapping collinear segments. |
| 79 | GEO-002 | Model #19E5 model(9999500.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 19E5, 19E7 | Merge/trim overlapping collinear segments. |
| 80 | GEO-002 | Model #19EB model(10005300.0, -1500.0) | collinear overlap 1000 mm (A-CUT / A-CUT) | handles 19EB, 19ED | Merge/trim overlapping collinear segments. |
| … | | | 265 more in CAD_QA_RESULT.json | | |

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
- PKS2-A-104: `evidence/PKS2-A-104.png`
- PKS2-A-105: `evidence/PKS2-A-105.png`
- PKS2-ME-101: `evidence/PKS2-ME-101.png`
- PKS2-ME-501: `evidence/PKS2-ME-501.png`
- PKS2-S-102: `evidence/PKS2-S-102.png`
- PKS2-ME-102: `evidence/PKS2-ME-102.png`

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
