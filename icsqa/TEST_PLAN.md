# TEST_PLAN — ICS CAD anti-slop engine

Run: `python -m pytest icsqa/tests -q` (fixtures are generated into a temp dir each run by
`icsqa/tests/make_fixtures.py`; PDFs rendered with ezdxf + PyMuPDF at absolute paper placement).

## Fixtures (Phase 7)
| Fixture | Injected defect | Expected rule(s) |
|---|---|---|
| clean | none (A3, title block, 1:100 plan, ICS dims) | nothing above INFO |
| near_miss | text 0.5 mm apart, override = geometry, S/M outlines 100 mm apart | nothing above INFO (false-positive guard) |
| ok_hatch | ANSI31 printing at 1.27 mm | nothing above INFO |
| overlap_dims | duplicate dimension, text across dimension text, overlapping room labels | DIM-004 H, TXT-003 H, DIM-006 M |
| wrong_dim_value | override "5000" on 4000 mm geometry | DIM-001 H |
| missing_dims | plan view with no dimensions | DIM-007 M |
| wrong_layers | non-standard layer, entity on 0, bad lineweights, explicit colour/lineweight | LAY-001/002/003 M, LAY-004 L |
| duplicates | duplicate wall edge, collinear overlap, zero-length line | GEO-001 M, GEO-002 L, GEO-003 L |
| missing_refs | XREF to missing file, INSERT of undefined block | PAR-004 H, PAR-005 C |
| wrong_scale | viewport 1:37, scale not stated | SHT-007 H |
| dense_hatch | ANSI31 printing at 0.02 mm | GEO-004 M, VIS-003 M |
| pdf_clipping | text at x=3 mm, viewport over the border | SHT-002 H, VIS-002 H |
| clash | S-COL outline overlapping M-DUCT | GEO-005 H (engineering) |
| leader_text / leader_cross / leader_dim | leader through text / leaders crossing / leader x dimension | HVA-001 H, HVA-002 H, HVA-004 H |
| dim_title | title on a plotted dimension line | HVA-003 H |
| text_touch / leader_void | text 0.5 mm apart / leader dot in empty room | HVA-006 M, HVA-007 M |
| thick_dims | A-DIMS 0.25 mm, DIMLWD 25, leader override 0.35 | DIM-008 H, LAY-003 M |
| large | 50 000 lines + 2 000 texts | < 30 s, no spurious duplicates |

## Contract tests
- Visual checks without PDF → all VIS-* NOT_CHECKED.
- `Finding` without evidence → rejected.
- Gate on clean: verdict PASS/CONDITIONAL PASS, IFC **BLOCKED**, HUM-* MANUAL, disclaimer in report.
- Gate on FAIL fixture: evidence PNG produced.
- Source sha256 unchanged after a gate run.
- Any HVA finding → FAIL, release BLOCKED; clean set still BLOCKED until HUM-004 recorded; 6 review tiles/sheet.
- Approvals only via file; AI findings capped at MEDIUM, evidence-less ones dropped, AI checks stay MANUAL.

## Real-set regression
`python -m icsqa.CAD_DELIVERY_GATE output/PKS2-SET-REV00.dxf --pdf output/PKS2-SET-REV00.pdf --out output/qa`
Findings must be reviewed by a person before being suppressed; no suppression mechanism exists in v1 on purpose.

## Known limits (reported, not hidden)
DWG input (needs converter) · OCR for vector-text PDFs (VIS-004) · extension-line crossings ·
block-internal duplicates · CTB parsing · 3D clash · design adequacy (always human).
