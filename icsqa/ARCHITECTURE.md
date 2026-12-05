# ARCHITECTURE — ICS CAD anti-slop engine (`icsqa/`)

Decision basis: `docs/anti-slop/REPO_AUDIT.md` (reuse patterns from numikel/cad-drawings, Asem-D/civil-qa-qc,
moukid/DraftLens-EDU; no third-party code copied). Stack: Python 3.10+, ezdxf, shapely, PyMuPDF, numpy, PyYAML —
all already used by `pkscad/`. `pkscad/` (drawing generator) is not modified by the engine; the old
`pkscad/qc.py` stays as-is.

```
 SET.dxf ─┐                      ┌─ CAD_LINT ──────── rule engine (PAR/SHT/LAY/TXT/DIM-003/CRD-001)
 SET.pdf ─┼─ copy + sha256 ─ collect.load ─┼─ CAD_GEOMETRY_QA ─ geometry analyzer (GEO/DIM)
          │   (work dir)    (CAD parser)   ├─ CAD_VISUAL_HARD ─ printed-space collisions (HVA)
          │                                ├─ CAD_VISUAL_QA ─── raster/PDF checks (VIS) + evidence PNG
          │                                ├─ AI reviewer ───── optional JSON, capped, MANUAL (CAD_REVIEWER.md)
          │                                └─ human/coord ───── approvals.yaml (HUM-*, CRD-002)
          └──────────────── CAD_DELIVERY_GATE ── verdict + score + CAD_QA_REPORT.md + CAD_QA_RESULT.json
```

| Module (brief) | File | Responsibility |
|---|---|---|
| CAD Parser | `collect.py` | Read DXF (recover mode on structure errors), audit, viewports, printed text instances (paper + model via viewport + dimension text + block text) |
| Rule Engine | `CAD_LINT.py` + `CAD_RULES.yaml`, `CAD_LAYER_STANDARD.yaml`, `CAD_DIMENSION_RULES.yaml` | Config-driven deterministic rules |
| Geometry Analyzer | `CAD_GEOMETRY_QA.py` | Dimension truth, collisions, duplicates, hatch density, clash candidates |
| Hardcore visual audit | `CAD_VISUAL_HARD.py` | printed-space leader/dimension/linework × text, leader crossings, clearance, leader target, viewport clipping (HVA, release blocker) |
| Visual QA | `CAD_VISUAL_QA.py` | PDF page/size, margin ink & clipping, black blobs, page numbering, annotated evidence |
| AI Reviewer | `CAD_REVIEWER.md` + `CAD_DELIVERY_GATE.ai_checks` | Advisory, evidence-bound, capped |
| Discipline Coordinator | GEO-005, CRD-001 (D), CRD-002 (H) | Clash candidates, sheet references, levels/grids by human |
| Report Generator | `CAD_DELIVERY_GATE.report_md` | Score, severity groups, drafting vs engineering, coverage, evidence, actions |
| Delivery Gate | `CAD_DELIVERY_GATE.py` | PASS / CONDITIONAL PASS / FAIL, IFC release BLOCKED unless human records |

## Core types (`core.py`)
- `Finding(rule, severity, message, evidence, layout, handle, xy, space, bbox, category, method, fix)` —
  constructor rejects empty evidence and unknown severities.
- `Check(rule, status ∈ PASS|FAIL|NOT_CHECKED|MANUAL)` — `skip()` for anything that did not run.
- `VP` — viewport transform model↔paper; printed size = model size × `VP.scale`.

## Verdict
- any CRITICAL/HIGH → **FAIL**; else MEDIUM or any deterministic/visual NOT_CHECKED → **CONDITIONAL PASS**;
  else **PASS**.
- IFC release = PASS **and** HUM-001/002/003 recorded in a human-written approvals file.
- Score = 100 − Σ over failing checks of worst-finding weight (C25/H10/M3/L1). Informative only; verdict rules
  above decide.

## Safety of sources
Inputs are hashed, copied to a temp dir, only copies are read; hashes re-verified and reported. No automated fix
exists in v1; when added it must write a new file + a JSON change log (entity handle, old → new) and never touch
the source.

## Extending
Add a rule: entry in `CAD_RULES.yaml` (id, severity, method, category) + a generator yielding `Check` objects in
the relevant module + a fixture defect in `tests/make_fixtures.py` + a test asserting detection and no false
positive on `clean`.
