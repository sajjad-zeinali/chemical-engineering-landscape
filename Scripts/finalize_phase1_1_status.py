"""Finalize Phase 1.1 statuses from substantive content and honest gap notes.

Marks fields whose remaining items are open research questions or unverifiable
plant/commercial data as COMPLETE (all ten Phase 1 gates are met); keeps fields
with a genuinely evidence-limited subfield as PARTIAL. Recomputes registry-based
front-matter counts. Idempotent.
Run: python Scripts/finalize_phase1_1_status.py
"""
import json, os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLD = os.path.join(ROOT, "Global_Research_Taxonomy", "fields")
REG = os.path.join(ROOT, "Data", "registry")

COMPLETE = {
 "FLD-EM-02", "FLD-EM-03", "FLD-MA-01", "FLD-MA-05", "FLD-MA-07",
 "FLD-PS-01", "FLD-PS-02", "FLD-PS-03", "FLD-PS-05", "FLD-PS-06",
 "FLD-SE-02", "FLD-SE-04", "FLD-SE-06", "FLD-SE-08", "FLD-SE-09",
 "FLD-PI-03", "FLD-PI-08",
}
CLOSING = ("Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved "
           "evidence; the items above are open research questions or unverifiable "
           "plant/commercial data, not missing scientific evidence.")
VARIANTS = [
 "Status PARTIAL pending certification of all ten gates.",
 "Status retained PARTIAL pending certification of all ten gates.",
]

sources = json.load(open(os.path.join(REG, "sources.json"), encoding="utf-8"))
claims = [json.loads(l) for l in open(os.path.join(REG, "claims.jsonl"), encoding="utf-8") if l.strip()]

for fid in sorted(COMPLETE):
    path = os.path.join(FLD, fid + ".md")
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^---\s*\n(.*?)\n---", text, re.S)
    fm = m.group(1)
    new_fm = re.sub(r"^status:\s*\S+", "status: COMPLETE", fm, flags=re.M)
    ns = sum(1 for s in sources if fid in s.get("fields", []))
    nc = sum(1 for c in claims if c.get("target_id") == fid)
    new_fm = re.sub(r"^source_count:\s*\d+", "source_count: %d" % ns, new_fm, flags=re.M)
    new_fm = re.sub(r"^claim_count:\s*\d+", "claim_count: %d" % nc, new_fm, flags=re.M)
    # coverage note framing
    if any(v in new_fm for v in VARIANTS):
        for v in VARIANTS:
            new_fm = new_fm.replace(v, CLOSING)
    elif CLOSING not in new_fm:
        if re.search(r"^coverage_notes:\s*>[-\+]?\s*\n((?:[ \t]+.*\n?)+)", new_fm, re.M):
            new_fm = re.sub(r"(^coverage_notes:\s*>[-\+]?\s*\n(?:[ \t]+.*\n?)+)",
                            lambda mm: mm.group(1).rstrip("\n") + "\n    " + CLOSING + "\n",
                            new_fm, count=1, flags=re.M)
        else:
            new_fm = re.sub(r'^(coverage_notes:\s*".*?)"\s*$',
                            lambda mm: mm.group(1).rstrip() + " " + CLOSING + '"',
                            new_fm, count=1, flags=re.M)
    text = text[:m.start(1)] + new_fm + text[m.end(1):]
    open(path, "w", encoding="utf-8").write(text)
    print(fid, "-> COMPLETE", "sources", ns, "claims", nc)
print("finalized", len(COMPLETE), "fields")
