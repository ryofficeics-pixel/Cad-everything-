# CAD_STANDARD — machine-checkable view of ICS-ENG-CAD-STD-001 Rev00 + A1

Source of truth: `docs/standards/ICS-ENG-CAD-STD-001_Rev00.md`. This file maps each clause to an engine rule
(`CAD_RULES.yaml`) and states **how** it is verified. If a clause has no automated rule it is listed as
MANUAL / AI-advisory / NOT CHECKED — never implied as passed.

Method legend: **D** deterministic (code, reproducible) · **V** visual/CV on the plotted PDF · **AI** advisory
review, evidence-bound, cannot pass anything · **H** human approval.

## Phase 2 — feature gap analysis

| Area (brief) | Std § | Rule(s) | Method | Status in engine | Gap / limitation |
|---|---|---|---|---|---|
| Layers | 15 | LAY-001, LAY-002, LAY-006 | D | implemented | layer *content* correctness (wall on S-COL) not judged |
| Lineweight | 5 | LAY-003, LAY-004 | D | implemented | per-element hierarchy only via layer class patterns |
| Linetype | 6 | LAY-005, LAY-004 | D | implemented | dash visibility at plot scale (§6.3) → V not implemented |
| Colour | 15.3 | LAY-004 | D | implemented (ByLayer) | CTB mapping not read (no CTB parser) |
| Text heights | 7.2/7.3 | TXT-001 | D | implemented, printed height via viewport scale incl. dimension text | annotative text scale lists not evaluated |
| Text styles / fonts | 7.1/7.4 | TXT-002, TXT-005 | D | implemented | font *file* availability → NOT CHECKED |
| Annotation scale | 4.2, 7.3 | SHT-007, SHT-008, TXT-001 | D | implemented | |
| Dimension accuracy vs geometry | 8.1 | DIM-001, DIM-002 | D | implemented (override vs measurement; endpoints on geometry) | cannot know the *design* value — only internal consistency |
| Dimension / leader / text collisions | 8.4, 17.4 | TXT-003, DIM-004, DIM-005 | D | implemented (font-metric boxes, STRtree) | leader *line* vs text crossing not yet checked; extension line through text not checked |
| Duplicate / overlapping geometry | 22 | GEO-001, GEO-002, GEO-003, DIM-006 | D | implemented (LINE/LWPOLYLINE) | arcs/splines/blocks internal duplicates not scanned |
| Blocks & symbols | 16 | PAR-005 | D | undefined blocks only | block naming/standard library conformance → NOT CHECKED |
| Hatches | 11 | GEO-004, VIS-003 | D + V | implemented | "dimension to hatch boundary" (§8.1.5) not checked |
| Sheet layout / viewport scale | 3, 4 | SHT-001, SHT-002, SHT-007, SHT-008 | D | implemented | |
| Plotting / PDF clipping | 20 | VIS-001, VIS-002, VIS-003, VIS-004 | V | implemented; VIS-004 NOT CHECKED when PDF has no text layer (no OCR) | lineweight hierarchy in PDF not measured |
| Missing dimensions / annotations | 8.1.1, 21 | DIM-007 (D heuristic), AI-002 | D + AI | heuristic by view title keyword | "every critical dimension" cannot be proven by code |
| Construction detail completeness | 21 | AI-001, HUM-002 | AI + H | advisory only | requires engineer |
| Cross-discipline coordination | 14.5, 25.11 | GEO-005 (clash candidates), CRD-001 (refs), CRD-002 | D + H | clash candidates & sheet references implemented; levels/grids MANUAL | clash = 2D outline overlap only; needs human confirmation |
| Revision & drawing status | 18 | SHT-003, SHT-004, SHT-005, SHT-006 | D | implemented | revision table history (date/description) not parsed |
| XREF / file | 19, 22 | PAR-001..PAR-004 | D | implemented | DWG read needs ODA/LibreDWG → NOT CHECKED here |
| Structural safety / calculations | Important note, 23 | HUM-001 | H | never automated | |
| Final approval / IFC | 23, 24 | HUM-002, HUM-003 + gate | H | approvals file only | |

## Amendment A2 — hardcore visual audit (release blocker)
| Clause | Rule | Method |
|---|---|---|
| Leader through text / leaders crossing / leader x dimension / leader through >3 lines | HVA-001, HVA-002, HVA-004, HVA-009 | D (printed space) |
| Dimension or linework through text | HVA-003, HVA-005 | D |
| Text clearance ≥ 1.0 mm, text clipped by viewport | HVA-006, HVA-008 | D |
| Leader points at empty space | HVA-007 | D |
| Zoomed visual inspection of every sheet signed | HUM-004 | H (tiles from gate) |

Gate: any HVA finding (even MEDIUM) → verdict FAIL; release BLOCKED until HVA clean **and** HUM-004 recorded.

## Amendment A3 — annotation lineweight 0.00 mm
| Clause | Rule | Method |
|---|---|---|
| Dimension/extension lines (DIMLWD/DIMLWE, overrides), leaders, annotation linework plot at 0.00 mm | DIM-008 (HIGH) | D |
| Layers `*-DIMS*`, `*-TEXT*`, `*-ANNO*`, `*-LDR*`, `*-LEADER*` lineweight = 0 | LAY-003 | D |

## Severity policy (Phase 6)
CRITICAL, HIGH → block IFC (gate verdict FAIL). MEDIUM → correction required (CONDITIONAL PASS). LOW → fix when
touched. INFO → statistics. Severity per rule is set in `CAD_RULES.yaml`, not by the AI.

## Drafting vs engineering
Each rule has `category`. Engineering rules (GEO-005, CRD-*, AI-001, HUM-*) are reported in a separate report
section and are decided by a qualified human. The engine flags geometry/consistency; it never judges design
adequacy.
