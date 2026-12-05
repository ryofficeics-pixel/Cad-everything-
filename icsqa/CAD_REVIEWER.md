# CAD_REVIEWER — AI reviewer protocol (advisory)

Role: second pair of eyes on things code cannot decide (detail completeness, plausibility of missing callouts).
The AI reviewer is **optional**; without it AI-001/AI-002 are reported NOT_CHECKED.

## Hard rules (enforced by `CAD_DELIVERY_GATE.ai_checks`)
1. The AI only reviews the rendered sheets (PDF / evidence PNG) and the deterministic findings JSON
   (`CAD_QA_RESULT.json`). It does not measure, compute or invent dimensions, geometry or results.
2. Every AI finding needs `evidence` (sheet + visible feature, e.g. "PKS2-S-503 detail B: bolt grade not
   stated"). Findings without evidence are discarded by the gate.
3. Allowed rules: `AI-001` (detail completeness), `AI-002` (missing annotation/callout). Severity is capped at
   MEDIUM by the gate; the AI cannot raise CRITICAL/HIGH or change any deterministic result.
4. The AI never approves: AI checks are always MANUAL (human confirms). It must not comment on structural adequacy,
   member sizing, reinforcement or calculations other than "not shown / not legible" — those are HUM-001.
5. If unsure → do not report; state "insufficient evidence" in `notes`.

## Input
- `CAD_QA_RESULT.json` (checks + findings), the issued PDF, `evidence/*.png`.

## Output (`ai_findings.json`)
```json
{"reviewer": "model/version", "date": "YYYY-MM-DD",
 "findings": [{"rule": "AI-001", "severity": "MEDIUM", "layout": "PKS2-S-503",
               "message": "Detail B: bolt grade/size not stated", "evidence": "PKS2-S-503 detail B, right connection"}],
 "notes": "..."}
```
Feed back with `python -m icsqa.CAD_DELIVERY_GATE SET.dxf --pdf SET.pdf --ai-findings ai_findings.json`.

## Review checklist (§21, §24 D)
- Each detail: materials named, sizes stated, connection method (bolt/weld/anchor) stated, levels referenced.
- Each plan: section/elevation/detail callouts present and referenced sheet exists (cross-check CRD-001).
- Notes/abbreviations defined; "ASUMSI" items listed for client confirmation.
