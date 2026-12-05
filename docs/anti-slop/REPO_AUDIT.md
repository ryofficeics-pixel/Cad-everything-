# ICS CAD Anti-Slop Engine — Phase 1 Reference Repo Audit

Date: 2026-12-05. Method: shallow clone + **static source reading**. Running third-party code/tests was blocked by the sandbox policy → every "tests" column = **NOT EXECUTED** (count of `def test`/`[Fact]` only).

## Findings per repo

| Repo | License | Last commit | Stack / deps | Tests (static count) | DWG / DXF | Real capability (from source) | Risks |
|---|---|---|---|---|---|---|---|
| Asem-D/civil-qa-qc | MIT | 2026-09 | C# net8-windows/net48, YamlDotNet, AutoCAD/Civil 3D API via accoreconsole | 25 xUnit; CI yml | DWG native, needs AutoCAD/Civil 3D (Windows) | 17 rules: layer naming/colour/linetype, unused/empty layers, text style, annotation scale, xref status, proxy, units, block naming, Civil objects. YAML rule config (id/severity/params). OpenAI fix-suggestion + rule generator | Not runnable on Linux/ezdxf; `DrawingContext` partly placeholder; AI writes rules (slop risk) |
| numikel/cad-drawings | MIT | 2026-10 | Python ≥3.10, ezdxf ≥1.4.4, pypdfium2, pillow, matplotlib; pywin32 optional | 779; CI + CodeQL | DXF via ezdxf; DWG via COM → ODA → LibreDWG | Mature agent skill: fingerprint/diff, measure, render, plot, sheet_frame checks, viewport scale, xref missing, PDF edge-clipping (`_edge_findings`), edit plans on copies, JSON output schema | Large (13k LOC); subprocess only for converters/COM; no network |
| 27painter/dsh-sw-cad | MIT | 2026-12 | Node ESM + PS installer; drives AutoCAD/SolidWorks over COM via MCP | 4 node tests | DWG/DXF via desktop apps; `deliver` delegates to external `cad_deliver` pkg | Plugin/launcher, not a QA engine | Runs `pip install`/`git clone` installer; Windows+COM only |
| moukid/DraftLens-EDU | MIT | 2026-09 | FastAPI, ezdxf 1.4.2, shapely, openai, reportlab | 370; CI | DXF only | Education grading: topology, compare vs reference, scoring, PDF report. AI only **explains** deterministic findings (system prompt forbids measuring) | Rubric-grading domain, not standards QA; OpenAI dependency |
| April-bear/dxf-doctor | MIT | 2026-05 | single 610-LOC script, ezdxf | none | DXF | Closure, layer naming, layer-0 use, dimstyle count, text height (GB/T), hygiene | Text-height check ignores scale/viewport → false positives on scaled modelspace |
| linxiaxiaofeng/sw-drawing-qc | MIT | 2026-06 | prompt-only (2 .md skills) | none | n/a | LLM checklist for mechanical drawings (GB/T) | No code; pure AI judgement = slop risk |
| gnet-labs/cad-inspector | MIT | 2026-05 | FastAPI, ezdxf 1.3.5, shapely, numpy | none (sample files only) | DXF; DWG via ODA downloaded at runtime + dpkg | Gap/open-endpoint detection, auto-close gaps | Downloads+installs binary at runtime; web upload service |
| ToMoKo1o/cadguard-lite | **none** (all rights reserved) | 2026-08 | Flask, click, ezdxf 1.4.4 | 67 | DXF | Exact duplicate-segment grouping, CSV export | No license → code cannot be reused; requirements.txt UTF-16 |

## Decision matrix

| Repo | Decision | What to take |
|---|---|---|
| numikel/cad-drawings | **REUSE (patterns, optional dep)** | Finding shape (id/severity/where/message), PDF edge-clipping method, operate-on-copy edit discipline, output JSON schema idea. Same stack (ezdxf) |
| Asem-D/civil-qa-qc | **REUSE (design only)** | YAML rule schema (id, check_type, severity, parameters, enabled), rule-class registry. No code (C#/AutoCAD) |
| moukid/DraftLens-EDU | **REUSE (pattern)** | AI layer limited to explaining deterministic findings; never measures |
| April-bear/dxf-doctor | REUSE (idea) / REJECT code | Layer-0, dimstyle-count, hygiene ideas; scale-blind text check rejected |
| gnet-labs/cad-inspector | REJECT | Gap detection idea only; runtime binary install unacceptable |
| 27painter/dsh-sw-cad | REJECT | Launcher, Windows COM; out of scope |
| linxiaxiaofeng/sw-drawing-qc | REJECT | Prompt-only; violates "never claim without executing" |
| ToMoKo1o/cadguard-lite | REJECT (license) | Clean-room duplicate detection written ourselves |

## Build decision

**BUILD** a small Python engine on ezdxf + shapely + PyMuPDF (already in this repo), extending `pkscad/qc.py`. Reason: no audited repo covers ICS-ENG-CAD-STD-001 (paper-space A3, scale-aware text, title block, IFA/IFC gate); the two most capable (numikel, civil-qa-qc) are a general agent skill and a Windows/AutoCAD plugin respectively. Third-party code copied: none.
