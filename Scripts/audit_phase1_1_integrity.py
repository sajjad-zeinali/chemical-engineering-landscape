"""Phase 1.1 integrity audit: IDs, references, endpoints, duplicates, markers.

Read-only except for the report it writes to Reports/PHASE1_1_INTEGRITY_AUDIT.md.
Run: python Scripts/audit_phase1_1_integrity.py
"""
import json, os, re, glob, collections, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(ROOT, "Data", "taxonomy")
R = os.path.join(ROOT, "Data", "registry")
C = os.path.join(ROOT, "Data", "config")
F = os.path.join(ROOT, "Global_Research_Taxonomy", "fields")
REP = os.path.join(ROOT, "Reports")

def loadj(p, default=None):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default if default is not None else []

def loadl(p):
    if not os.path.exists(p):
        return []
    out = []
    for n, line in enumerate(open(p, encoding="utf-8"), 1):
        if line.strip():
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                out.append({"id": "BAD_JSON_LINE_%d" % n})
    return out

domains = loadj(os.path.join(T, "domains.json"))
fields = loadj(os.path.join(T, "fields.json"))
vocab = loadj(os.path.join(C, "vocabularies.json"), {})
sources = loadj(os.path.join(R, "sources.json"))
claims = loadl(os.path.join(R, "claims.jsonl"))
relations = loadl(os.path.join(R, "relations.jsonl"))
topics = loadj(os.path.join(T, "topics.json"))
questions = loadj(os.path.join(T, "questions.json"))

domains_ids = {x["id"] for x in domains}
field_ids = {x["id"] for x in fields}
sub_ids = {s["id"] for f in fields for s in f.get("indicative_subfields", [])}
topic_ids = {x["id"] for x in topics}
question_ids = {x["id"] for x in questions}
method_ids = {x["id"] for x in vocab.get("methods", []) if isinstance(x, dict)}
tech_ids = {x["id"] for x in vocab.get("technologies", []) if isinstance(x, dict)}
proc_ids = {x["id"] for x in vocab.get("processes", []) if isinstance(x, dict)}
app_ids = {x["id"] for x in vocab.get("applications", []) if isinstance(x, dict)}
source_ids = {x.get("id") for x in sources}
claim_ids = {x.get("id") for x in claims}

known = (domains_ids | field_ids | sub_ids | topic_ids | question_ids |
         method_ids | tech_ids | proc_ids | app_ids | source_ids | claim_ids)

issues = []
def issue(kind, detail):
    issues.append((kind, detail))

# duplicate IDs
for label, arr in [("sources", sources), ("claims", claims),
                   ("topics", topics), ("questions", questions), ("fields", fields)]:
    c = collections.Counter(str(x.get("id")) for x in arr if x.get("id"))
    for k, v in c.items():
        if v > 1:
            issue("DUPLICATE_ID", "%s: %s appears %d times" % (label, k, v))

# duplicate DOI / title / URL
for key in ("doi", "title", "url"):
    c = collections.Counter(str(x.get(key, "")).strip().lower() for x in sources
                            if x.get(key) not in (None, "", "DOI_NOT_AVAILABLE"))
    for k, v in c.items():
        if v > 1:
            issue("DUPLICATE_SOURCE", "%s: %r appears %d times" % (key, k[:90], v))

# broken source references in claims
for c in claims:
    for sid in c.get("source_ids", []):
        if sid not in source_ids:
            issue("BROKEN_CLAIM_SOURCE", "%s -> %s" % (c.get("id"), sid))
    if c.get("claim_type") not in {"VERIFIED_FACT", "QUANTITATIVE_EXTRACTED", "DERIVED",
                                   "INTERPRETATION", "ASSUMPTION", "UNCERTAIN"}:
        issue("INVALID_CLAIM_TYPE", "%s: %s" % (c.get("id"), c.get("claim_type")))
    if not c.get("source_ids") and c.get("claim_type") in {"VERIFIED_FACT", "QUANTITATIVE_EXTRACTED"}:
        issue("UNSOURCED_FACT_CLAIM", c.get("id", "?"))

# relation endpoints and types
valid_relations = {"related_to", "subset_of", "uses_method", "employs_technology",
                   "implemented_as", "serves_application", "cross_link", "related",
                   "maps_to", "evidenced_by", "supports", "contradicts", "studied_by"}
for r in relations:
    for key in ("from_id", "to_id"):
        if r.get(key) not in known:
            issue("UNKNOWN_ENDPOINT", "%s %s -> %s" % (r.get("from_id"), r.get("relation"), r.get(key)))
    if r.get("relation") not in valid_relations:
        issue("INVALID_RELATION", str(r.get("relation")))

# field documents: markers and section structure
pat_known = {
    "CLM": claim_ids, "SRC": source_ids, "TOP": topic_ids, "QST": question_ids,
    "SUB": sub_ids, "MTH": method_ids, "TEC": tech_ids, "PRC": proc_ids, "APP": app_ids,
    "FLD": field_ids, "DOM": domains_ids,
}
doc_status = collections.Counter()
proposed = []
for path in sorted(glob.glob(os.path.join(F, "FLD-*.md"))):
    fid = os.path.basename(path)[:-3]
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        issue("NO_FRONT_MATTER", fid)
        continue
    fm = m.group(1)
    body = text[m.end():]
    st = re.search(r"^status:\s*(\S+)", fm, re.M)
    doc_status[st.group(1) if st else "MISSING"] += 1
    if st and st.group(1) not in {"COMPLETE", "PARTIAL"}:
        issue("INVALID_STATUS", "%s: %s" % (fid, st.group(1)))
    for prefix, allowed in pat_known.items():
        for marker in set(re.findall(r"\b(%s-[A-Z0-9\-]+)" % prefix, body)):
            marker = marker.rstrip(".,);:|")
            # documented wildcards/ranges (e.g. FLD-EM-*), reserved-but-inactive
            # IDs, and explicitly proposed method labels are not unresolved refs
            if marker.endswith("-") or marker == "FLD-PI-09":
                continue
            if marker in allowed:
                continue
            context = body[max(0, body.find(marker) - 120):body.find(marker) + 120].lower()
            if ("NEW" in marker or "proposed" in context or "not in base vocab" in context
                    or "register as" in context or "unregistered" in context):
                proposed.append((fid, marker))
            else:
                issue("UNRESOLVED_MARKER", "%s: %s" % (fid, marker))
    for letter in "ABCDEFGHI":
        if not re.search(r"## %s\." % letter, body):
            issue("MISSING_SECTION", "%s: %s" % (fid, letter))
    if "personal" in body.lower() and any(x in body.lower() for x in
            ("relevance score", "shortlist", "phase 3 score", "priority tier")):
        issue("LEAKAGE_TERM", fid)

lines = [
    "# Phase 1.1 Integrity Audit", "",
    "**Generated:** %s" % datetime.date.today().isoformat(), "",
    "## Counts", "",
    "- Domains %d, fields %d, subfields %d" % (len(domains), len(fields), len(sub_ids)),
    "- Sources %d, claims %d, topics %d, questions %d, relations %d" %
        (len(sources), len(claims), len(topics), len(questions), len(relations)),
    "- Vocabularies: methods %d, technologies %d, processes %d, applications %d" %
        (len(method_ids), len(tech_ids), len(proc_ids), len(app_ids)),
    "- Field documents %d; statuses %s" % (sum(doc_status.values()), dict(doc_status)),
    "- Claim-source links %d" % sum(len(c.get("source_ids", [])) for c in claims), "",
    "## Issues (%d)" % len(issues), "",
]
lines += ["- **%s**: %s" % (k, d) for k, d in issues[:300]] or ["- None"]
lines += ["", "## Proposed-but-unregistered labels (%d)" % len(proposed), ""]
lines += ["- %s: %s" % (a, b) for a, b in proposed[:200]] or ["- None"]
lines += ["", "## Notes", "",
          "This audit checks structural integrity only. A clean result does not prove scientific completeness.", ""]
open(os.path.join(REP, "PHASE1_1_INTEGRITY_AUDIT.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("issues", len(issues), "proposed", len(proposed), "statuses", dict(doc_status))
for k, d in issues[:40]:
    print(" ", k, d)
