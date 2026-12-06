# AUDIT_FULL — Cad-everything- (ICS CAD pipeline `pkscad` + QA engine `icsqa`)

Audit date 2026-12-05. Baseline: commit `bb76c37` ("WIP, not built/verified"). Branch `ccr-4e6ea193-bsn1p4`.
Final evidence: `output/BUILD_MANIFEST.json`, `output/qa/` (report, JSON, evidence manifest), `VISUAL_QA_AUDIT.md`.

## 1. Repository and architecture

| Area | Content | Assessment |
|---|---|---|
| `pkscad/` (~4.1 k lines) | spec YAML → ezdxf model space + 26 A3 paper layouts → PDF (ezdxf PyMuPDF backend) → DWG (cadcraft-cli) + 3D | works; sheet modules are hand-placed geometry (no parametric checks of engineering values) |
| `icsqa/` (~2.3 k lines) | anti-slop QA: lint, geometry, hardcore visual (HVA), PDF visual, gate | sound contract (NOT_CHECKED ≠ PASS, evidence required); gaps fixed below |
| `source/` | owner DWG/DXF/PDF | read-only; sha256 recorded in BUILD_MANIFEST; never modified |
| `specs/` | project YAML | input; hashed |
| `output/` | deliverables | stale files of older pipelines mixed with current set → moved to `output/archive/` |
| `tools/` | install/build scripts | no dependency pinning → lock added; `build_all.sh` added |
| tests | 43 → 49 pytest (fixtures with seeded defects) | no CI → GitHub Actions added |

Security: no secrets, no network access at runtime, subprocess calls with fixed argument lists (git, tesseract, cadcraft-cli).
Performance: full build ≈ 2–3 min, gate ≈ 1 min, 50 k-line performance test < 30 s.

## 2. Defects found (baseline `bb76c37`) and status

| # | Pri | Defect | Status |
|---|---|---|---|
| 1 | P0 | committed outputs did not match source (WIP commit not built) | FIXED: rebuilt from committed source; BUILD_MANIFEST records commit, inputs, outputs; gate FAILs if files ≠ build |
| 2 | P0 | QA evidence could survive from an earlier run (evidence/tiles not cleared) | FIXED: gate wipes artefacts; run_id; EVIDENCE_MANIFEST with sha256 of every artefact |
| 3 | P0 | stale report copy `icsqa/CAD_QA_REPORT.md` (score 93, old run) | FIXED: replaced by pointer to `output/qa/` |
| 4 | P0 | no commit/tool versions/rules hash in results | FIXED: git state, tool versions, rules sha256, timestamps in JSON + manifests |
| 5 | P1 | score = worst finding per rule only (57 MEDIUM counted as 3 points) | FIXED: all findings counted, per-rule cap, severity caps (CRIT ≤ 49, HIGH ≤ 69, MED ≤ 89) |
| 6 | P1 | no coverage %, no per-sheet result | FIXED: checks executed %, sheets auto-inspected vs human-signed, per-method, per-sheet table |
| 7 | P1 | VIS-004 always NOT_CHECKED (PDF has no text layer) | FIXED: tesseract OCR of the title-block number, 26/26 read |
| 8 | P1 | plotted lineweights never verified; 0.05 mm strokes in the PDF | FIXED: VIS-006 reads stroke widths from PDF vectors; plot minimum 0.13 mm |
| 9 | P1 | 57 duplicate segment groups (GEO-001 MEDIUM) | FIXED, then corrected in §6 (the first cleanup also removed cross-layer overlaps) |
| 10 | P1 | status name MANUAL vs required MANUAL_REVIEW | FIXED |
| 11 | P1 | finding evidence only per sheet image; no crops, no full previews | FIXED: previews of all sheets, 300 dpi crop per CRITICAL/HIGH/MEDIUM finding |
| 12 | P2 | ME-101 cable tray through symbols | FIXED (see VISUAL_QA_AUDIT.md) |
| 13 | P2 | no dependency lock, no CI | FIXED, but the first lock was invalid (see §6 #1) |
| 14 | P2 | per-sheet table counted model-space findings as unmapped | FIXED: mapped through viewports |

Earlier in the same session (commits `18639e5`..`dac7435`): HVA blind spots for nested INSERTs, text grazes, text across
the frame; VIS-005 (43 texts missing in a previous PDF); LAY-007 dashed linetype print check; dimension text missing in the
PDF (in-memory render) — all fixed and covered by tests.

## 3. Remaining findings (QA run in `output/qa/CAD_QA_RESULT.json`)

| Severity | Count | Rules |
|---|---:|---|
| CRITICAL | 0 | |
| HIGH | 0 | |
| MEDIUM | 0 | |
| LOW | 338 | GEO-002 252, DIM-002 74, GEO-003 9, LAY-004 3 |
| INFO | 1 | LAY-006 |

Plus 5 LOW / 1 INFO residual visual observations recorded manually in VISUAL_QA_AUDIT.md.
Automated verdict PASS (no CRITICAL/HIGH/MEDIUM), hardcore visual PASS, quality index 85/100 (LOW findings counted).
**Release BLOCKED / IFC BLOCKED**: HUM-001..004 and CRD-002 need named human records; AI-001/002 not supplied.

## 4. Limitations (reported, never PASS)

- No AutoCAD/BricsCAD: native plot, CTB/STB, SHX fonts, DWG round-trip in a native viewer → NOT_CHECKED.
- HVA linework covers LINE/LWPOLYLINE/POLYLINE/ARC/CIRCLE/SPLINE/ELLIPSE/LEADER and nested INSERT (flattened 5 mm).
  MTEXT boxes: per line, word-wrapped, width factor, ezdxf font metrics. Viewport clipping is applied per viewport rectangle;
  non-rectangular clip boundaries are not modelled.
- Engineering values (reinforcement, member sizes, truss 17.2 m span) are taken from the RAB and marked ASUMSI where
  assumed; no structural calculation was performed or approved by the engine or by AI.
- Reference repositories listed in the request were not inspected: this session's GitHub access is limited to this
  repository. No external code was copied; licences therefore not applicable.

## 5. Reproduce

```
tools/install.sh                      # locked deps; apt-get install tesseract-ocr for VIS-004
tools/build_all.sh                    # build 26 sheets + 3D + DWG(if cadcraft-cli) -> gate -> tests
```

## 6. Improvement phase (MASTER EXECUTION PROMPT, 2026-12-05)

### Initial vs final

| Item | Initial (`004800e`) | Final |
|---|---|---|
| CI | **failing** (invalid lock `pillow==13.0.0.post1`, silent fallback hid it, no `cadcraft-cli`) | locked install, no fallback, pinned cadcraft build; result: see final report |
| DWG | built only where cadcraft happened to exist | full build fails if cadcraft missing; version recorded; native check NOT_CHECKED |
| Approvals | plain YAML with a name accepted as HUM approval | OpenSSH-signed records, controlled signer registry (empty), 13 rejection reasons |
| Release criteria | one IFC verdict | WIP/IFR/IFA/IFC/ASB blockers; NOT_CHECKED/MANUAL_REVIEW need a signed disposition for IFC/ASB |
| CRD-002 | not enforced | mandatory for multi-discipline sets (A, S, ME here) |
| Integrity | build link only | + source drift, source unchanged during run, registry committed, clean build for IFC, `verify_evidence` |
| Cleanup | deleted coincident lines on any layer by lineweight | only same layer/linetype/colour/lineweight; cross-signature overlaps → GEO-006 MANUAL_REVIEW; undo |
| Visual engine | MTEXT single box, no width factor, ATTRIB/curves ignored | multi-line MTEXT, width factor, nested INSERT + ATTRIB, curves, TXT-006 fonts/glyphs, VIS-007 second renderer, XSH-001 |
| Checks | 62 (55 executed) | 67 (58 executed); 9 NOT_CHECKED/MANUAL_REVIEW reported |
| Tests | 49 | 89 (39 adversarial/security) |
| Findings | 0 C / 0 H / 0 M / LOW | 0 C / 0 H / 0 M / 338 LOW / 34 INFO; HVA PASS |

### P0/P1 defects found and fixed in this phase

| # | Pri | Defect | Fix |
|---|---|---|---|
| 1 | P0 | `requirements.lock` not installable; `install.sh` fell back to an unpinned install | full exact freeze from a clean venv, `pip install --no-deps` + `pip check`, no fallback |
| 2 | P0 | CI had no `cadcraft-cli` → DWG source unreadable, build crashed | pinned upstream commit built in CI (cached by revision); clear error if absent |
| 3 | P0 | hand-written YAML could satisfy HUM-001..004 | signed approvals bound to signer, role, rule, revision, build_id, dxf_sha256, scope, date |
| 4 | P0 | CRD-002 auto-passed: sheet number parsed as project code (`PKS2`) | `disciplines()` reads the discipline token; regression test |
| 5 | P0 | AI/NAT/manual-review checks could be ignored at IFC | each needs a signed disposition; AI never run cannot be dispositioned to PASS |
| 6 | P0 | source drift between build and QA undetected | inputs re-hashed; drift blocks release |
| 7 | P1 | cleanup removed cross-layer/linetype overlaps (hidden + visible edges) | signature-safe cleanup, GEO-006, `restore_deleted` |
| 8 | P1 | curves (SPLINE/ELLIPSE/CIRCLE/POLYLINE) not linework in HVA; tiny-chord exemption hid circle collisions | flattened; exemption by entity length → exposed 8 real HVA-005 (A-101/A-102), fixed (mark r 450→520) |
| 9 | P1 | MTEXT boxes ignored line breaks/wrap/width factor; ATTRIBs inside blocks not checked | fixed in `collect.py`/`core.py` |
| 10 | P1 | CI rendered Arial as DejaVu Sans (different metrics) — caught by new TXT-006 | `tools/fonts.sh`: Liberation Sans alias, asserted in CI |

### IFC security (tests in `icsqa/tests/test_gate_security.py`)

Every attempt below is rejected/blocked (tests pass): unsigned YAML; wrong signer/name/role/rule; role not allowed by policy;
decision ≠ APPROVED; future/expired/non-ISO date; expired signer; revision/build_id/dxf_sha256 mismatch; bad scope; tampered
field after signing; attacker key; no ssh-keygen; partial scope; missing CRD-002 on multi-discipline set; non-committed
registry; dirty build at IFC; source drift; tampered or stale evidence. Positive control: a complete validly signed set passes
every criterion except the non-committed test registry.

### Current release state (run in `output/qa/`)

- IFA: **BLOCKED** — HUM-004, HUM-002 (no signer registered).
- IFC: **BLOCKED** — HUM-001..004, CRD-002, GEO-006 MANUAL_REVIEW, AI-001/002 NOT_CHECKED, NAT-001 NOT_CHECKED.
- Nothing was approved by AI. Registering real signers and signing is a human action (README §Signing).

### Performance

Full build 157 s (26 sheets + DWG + 3D, includes cleanup), gate 32 s, 89 tests ≈ 36 s (local container).


## Addendum 2026-12-06 — enlarged details (set now 29 sheets)

Build `B-20261206T010118Z-8b9ec9` · QA run `QA-20261206T010118-045ef1` · gate: 0 CRITICAL / 0 HIGH / 0 MEDIUM, HVA PASS, release (IFA) BLOCKED (HUM-002, HUM-004).
Requested by the user from general reference posts (principles only; redrawn, no source graphics or branding copied).

| Sheet | CRIT | HIGH | MED | LOW | Auto | Personal visual check | Human sign-off |
|---|---:|---:|---:|---:|---|---|---|
| PKS2-A-503 | 0 | 0 | 0 | 20 | PASS, LOW open | new sheet, inspected page-by-page at 110–200 dpi | MANUAL_REVIEW |
| PKS2-A-504 | 0 | 0 | 0 | 29 | PASS, LOW open | new sheet, inspected page-by-page at 110–200 dpi | MANUAL_REVIEW |
| PKS2-S-505 | 0 | 0 | 0 | 14 | PASS, LOW open | new sheet, inspected page-by-page at 110–200 dpi | MANUAL_REVIEW |

- A-503: W01 head (latei 10x15, drip groove, backer rod + sealant), sill (sloope 10 %, drip, weep holes, rollag), jamb plan at KP, hebel-to-column anchors.
- A-504: plint flush with wall + 6x6 groove, new/old floor junction with steel inlay, shadowline ceiling (10 mm gap), manhole 600x600.
- S-505: K1 135° stirrup hooks, SNI 2847 standard hooks, two-way slab top/bottom bar principle (Lx/4), B1 longitudinal (RAB bars, L/4 zones, first stirrup 50 mm, lap 40d).
- Fixed during own inspection before release: stirrup hooks at two corners (now same corner), 180° hook drawn as V (now U-bend).
- A-401 small ambang detail replaced by reference to A-503. S-502 KP anchor note aligned with A-503 (Ø10 every 2 courses, ASUMSI).
- Values not in the RAB are marked ASUMSI; reinforcement principles need structural engineer verification.

### Revisi detail existing (2026-12-06, build/run B-20261206T011556Z-c37e9f QA-20261206T011556-7868e7)

- A-401: detail ambang W01 1:5 direvisi (sloope 10%, alur tetesan, weep hole, backer rod + sealant, rollag); rujukan lengkap A-503.
- S-501: B1 memanjang dikoreksi: sengkang Ø10-150 sepanjang bentang sesuai RAB (sebelumnya tergambar renggang 300 di lapangan), sengkang pertama 50 mm, +1D16 atas tumpuan / bawah lapangan.
- S-502: label tulangan atas plat = tumpuan Lx/4; A-502: rujukan ke A-503/A-504.
- Gate: 0 CRITICAL/HIGH/MEDIUM; halaman A-401 & S-501 diinspeksi visual.
