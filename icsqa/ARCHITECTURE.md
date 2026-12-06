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

## Reproducibility and evidence (added 2026-12-05)

- `pkscad.drawset` deletes the previous DXF/PDF/DWG, builds all sheets, exports the 3D massing and writes
  `output/BUILD_MANIFEST.json`: build id, git commit and dirty files, tool versions, sha256 of every input
  (spec, `source/`, `pkscad/*.py`) and output, sheet list, and the log of automated corrections.
- `pkscad/cleanup.py` is the only automated correction: zero-length/duplicate LINEs deleted, straight polylines
  sharing a segment exploded first. Every action is logged; `--no-cleanup` rebuilds without it.
- `CAD_DELIVERY_GATE` wipes `evidence/ tiles/ previews/ crops/` and the old reports before a run, gives the run a
  `run_id`, checks the DXF/PDF hashes against `BUILD_MANIFEST.json` (mismatch = FAIL: evidence from another build),
  and writes `EVIDENCE_MANIFEST.json` (sha256 of every artefact of the run, rules hash, commit).
- `tools/build_all.sh` = build + gate + tests in one run. CI: `.github/workflows/cad-qa.yml`.

## Scoring and coverage

- Status values: PASS, FAIL, NOT_CHECKED (did not run), MANUAL_REVIEW (needs a person).
- Quality index: every finding counts (C25/H10/M3/L1), one rule capped at 4x its worst weight; any CRITICAL caps
  the index at 49, HIGH at 69, MEDIUM at 89. The verdict comes from severities, never from the index.
- Reported: finding counts by severity, % checks executed, sheets auto-inspected vs human-signed-off, per-method
  coverage (deterministic / visual / ai / human), per-sheet severity table.

## Visual checks on the plotted PDF

VIS-001 page size/count, VIS-002 margin/clipping ink, VIS-003 hatch blobs, VIS-004 drawing number by tesseract
OCR (NOT_CHECKED without tesseract), VIS-005 ink at every DXF text, VIS-006 plotted stroke widths from PDF vectors
(>= 0.13 mm, >= 3 classes). Evidence: 100 dpi preview of every sheet, 300 dpi annotated crop of every
CRITICAL/HIGH/MEDIUM finding, annotated sheet images, 3x2 zoom tiles at 200 dpi for HUM-004.

## Approvals and release targets (added 2026-12-05, improvement phase)

- `approvals.py`: an approval is a YAML record (rule, signer, name, role, decision, date, revision, build_id, dxf_sha256,
  scope) + OpenSSH signature (`ssh-keygen -Y sign -n ics-cad-approval`) over its canonical JSON. `validate()` checks it
  against the controlled registry `AUTHORIZED_SIGNERS.yaml` (signers, roles, allowed rules, keys, valid_until; policy
  rule→roles, max_age_days) and the build under test. Rejections are listed with reasons in the result and report.
- `CAD_DELIVERY_GATE.release_blockers(target, …)`:
  WIP = CRITICAL; IFR = + HIGH, HVA, HUM-004; IFA = + HUM-002; IFC/ASB = + MEDIUM, HUM-001, HUM-003, CRD-002 (multi-
  discipline, from `disciplines()`), signed disposition for every NOT_CHECKED/MANUAL_REVIEW check, clean build, committed
  registry. Integrity failures (build link, source drift, source changed during run) block every target.
- `verify_evidence.py`: re-hashes EVIDENCE_MANIFEST, flags unlisted files, run_id/build_id mismatch.
- New rules: GEO-006 (cross-signature coincident geometry, MANUAL_REVIEW), VIS-007 (poppler vs MuPDF), TXT-006 (renderer
  font substitution / missing glyphs), XSH-001 (title-block consistency), NAT-001 (native CAD, NOT_CHECKED by method).
- `pkscad/cleanup.py`: removes only duplicates with identical (layer, linetype, colour, lineweight); every action logged in
  BUILD_MANIFEST; `restore_deleted()` reverses it; `--no-cleanup` skips it.

## Release-gate hardening (2026-12-06)

**Verdict = rule class × rule status, finding severity kept separate.** Each rule has a gate class
(`CAD_RULES.yaml gate:`; `Rules.gate()`): `mandatory` (default for every non-INFO rule — fail-safe), `tolerated`
(explicitly permitted exception; today LAY-004, TXT-005, DIM-002, GEO-002, GEO-003, AI-002), `informational`
(default for INFO rules). `verdict()`:
- FAIL: any mandatory rule with status FAIL (whatever the finding severity, even LOW), any CRITICAL/HIGH finding,
  HVA not clean, files under test changed or not the build's outputs;
- CONDITIONAL PASS: only tolerated FAILs, MEDIUM in a tolerated rule, or deterministic/visual NOT_CHECKED;
- PASS: every mandatory check passed and nothing tolerated open.
The result carries `gate` = {blockers, tolerated, informational, not_checked, classes}. A verdict FAIL is a release
blocker for every target above WIP.

**Exit codes.** 0 = release ALLOWED at `--target`; 2 = verdict FAIL; 3 = target BLOCKED; anything else = execution
error. `--report-only` writes the same report, exits 0 and authorises nothing. CI gates the requested target
(`workflow_dispatch` input → repo variable `CAD_RELEASE_TARGET` → WIP); IFA is reported non-blocking; IFC must be
BLOCKED.

**Provenance** (`pkscad/manifest.py`, `CAD_DELIVERY_GATE.provenance()`). BUILD_MANIFEST records git commit, dirty state
(tracked AND untracked files under pkscad/icsqa/specs/source/tools), `origin` local|ci with the GitHub run id/sha, and
`official` (CI, clean, CI sha = HEAD). The gate hashes EVERY recorded output (DXF, DWG, PDF, 3D) beside the DXF:
missing/different = "build set mixed". IFR/IFA/IFC/ASB: dirty build, stale manifest (build commit not an ancestor of
HEAD, or unrecorded) or mixed set block. IFC/ASB additionally need `official`, which the gate accepts only when it runs
inside the same CI run (GITHUB_RUN_ID equal) — a hand-edited "origin: ci" is worthless. EVIDENCE_MANIFEST now records
build_id, build origin/official/commit, all build output hashes, target, verdict and release; `verify_evidence` checks
every build output still matches.

**Approvals** (`approvals.py`). Signed fields: approval_id, rule, signer, name, role, decision, date, expires,
revision, build_id, dxf_sha256, pdf_sha256, evidence_sha256, scope. evidence_sha256 = sha256 of the
EVIDENCE_MANIFEST.json of the QA run the signer reviewed, passed with `--reviewed-evidence DIR`; the gate verifies that
folder (intact, same build_id, same DXF/PDF) before accepting any approval. Rejected: missing/duplicate approval_id,
id in the registry's `revoked_approvals`, signer `revoked`, signer `valid_until` passed (at signing OR now), record
`expires` passed, any hash mismatch. Registry changes: `.github/CODEOWNERS` (owner review) + the gate records the
registry's sha256 and last git commit (hash, author, date, subject) in every result.

**Cleanup** (`pkscad/cleanup.py`). Each action: id C0001…, handle, type, layer, linetype, colour, lineweight, reason,
before_sha256 / after_sha256 of the entity geometry, full geometry for rebuild. `rollback(doc, log, ids)` undoes any
subset (refuses if the rebuilt geometry hash differs, i.e. a tampered log). `verify(doc, log)` runs after every build:
each removed duplicate must still be drawn by a same-signature segment, each exploded polyline by its LINEs; failure
aborts the build. The plotted result is the PDF of the cleaned DXF, judged by the visual rules.

**Geometry classification.** GEO-002/GEO-003/DIM-002/LAY-004 findings carry sheet (via viewports), layer, tolerance,
confidence and classification: GEO-002 same signature → probable_defect, different layer/linetype → likely_intentional
(never auto-deleted); GEO-003 → probable_defect; DIM-002 endpoint ≤ 3×tol from geometry → snap_error, else
needs_review (often a dimension to an undrawn axis); LAY-004 → needs_review with the layers involved.

**Delivery checks** (`delivery_checks.py`, result `delivery_checks`). DWG round-trip via cadcraft-cli (layouts,
layers, entity counts per layout vs the DXF; FAIL blocks above WIP), CTB/STB and plotter per layout, SHX fonts, XREFs.
All labelled with their method; native AutoCAD/BricsCAD plot, CTB/STB files and SHX rendering stay NOT_CHECKED
(NAT-001). Per sheet, the result keeps Automated / Native CAD / Human (HUM-004 signer or PENDING) separate; coverage
counts a sheet as visually inspected only if its PDF page exists.
