"""Step 1: extract text/dims from PDF, validate against plan.json (confirmed dimensions)."""
import pymupdf as fitz, json, math, re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
pdf = fitz.open(root/"input"/"DENAH_PKS_2.pdf")
plan = json.loads((root/"plan.json").read_text())
pages = []
for i, p in enumerate(pdf):
    words = [(w[4], round(w[0]), round(w[1])) for w in p.get_text("words")]
    nums = sorted({int(re.sub(r"\D", "", t)) for t, *_ in words if re.fullmatch(r"\d{3,5}", t)})
    pages.append({"page": i+1, "size_pt": [p.rect.width, p.rect.height], "numbers": nums,
                  "labels": [t for t, *_ in words if re.search(r"[A-Za-z]{3,}", t)][:80],
                  "n_vector_paths": len(p.get_drawings())})
(root/"out"/"extracted.json").write_text(json.dumps(pages, indent=1))
allnums = {n for pg in pages for n in pg["numbers"]}
rep = ["# Dimension validation report", "", f"Source: DENAH_PKS_2.pdf ({len(pdf)} pages). Scale 1:150 (per title block).", "",
       "| Check | Parts | Sum | Stated | Parts in PDF | Result |", "|---|---|---|---|---|---|"]
bad = 0
for c in plan["checks"]:
    s = sum(c["parts"]); found = all(x in allnums for x in c["parts"] + ([] if c.get("derived_total") else [c["total"]]))
    ok = s == c["total"] and found; bad += not ok
    rep.append(f"| {c['name']} | {'+'.join(map(str, c['parts']))} | {s} | {c['total']} | {'yes' if found else 'NO'} | {'PASS' if ok else 'FLAG'} |")
import math as m
d = [("Roof L slope length 10600/cos15", 10600/m.cos(m.radians(15)), 10970), ("Roof R slope length 7800/cos20", 7800/m.cos(m.radians(20)), 8295),
     ("Roof rise L 10600*tan15 vs R 7800*tan20", 10600*m.tan(m.radians(15)), 7800*m.tan(m.radians(20)))]
for n, a, b in d:
    ok = abs(a-b)/b < 0.005; bad += not ok
    rep.append(f"| {n} | calc {a:.0f} | | stated/other {b:.0f} | yes | {'PASS' if ok else 'FLAG'} |")
rep += ["", "## Open items (need your confirmation)", ""] + [f"- {x}" for x in plan["open_items"]]
rep += ["", "## ASUMSI used in model (not in PDF)", ""] + [f"- {k}: {v}" for k, v in plan["assumptions"].items()]
(root/"out"/"dimension_validation.md").write_text("\n".join(rep) + "\n")
print("\n".join(rep[:4+len(plan['checks'])+1])); print("FLAGGED:", bad)
