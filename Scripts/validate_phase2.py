"""Phase 2 validation: entity counts, references, blacklist, parent integrity.

Run: python Scripts/validate_phase2.py
Writes Reports/PHASE2_VALIDATION_REPORT.md. Read-only except the report.
"""
import json, os, re, collections, hashlib, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "Data")
FAC = os.path.join(D, "faculty")
REG = os.path.join(D, "registry")
TAX = os.path.join(D, "taxonomy")
PUB = os.path.join(D, "publications")
DER = os.path.join(D, "derived")
REP = os.path.join(ROOT, "Reports")

def load(p, default=None):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default if default is not None else []

faculty = load(os.path.join(FAC, "faculty.json"))
links = load(os.path.join(FAC, "faculty_field_links.json"))
pubs = load(os.path.join(PUB, "publications.json"))
plinks = load(os.path.join(PUB, "publication_links.json"))
fields = load(os.path.join(TAX, "fields.json"))
summary = load(os.path.join(FAC, "mapping_summary.json"))
inst = load(os.path.join(FAC, "institution_coverage.json"))
fldcov = load(os.path.join(FAC, "field_coverage.json"))
cross = load(os.path.join(REG, "source_crosswalk.json"))
manifest = load(os.path.join(DER, "run_manifest.json"))
trends = load(os.path.join(D, "trends", "trend_signals.json"))

errors, warnings = [], []
field_ids = {f["id"] for f in fields}
fac_ids = {f["id"] for f in faculty}
pub_ids = {p["id"] for p in pubs}
psrc = set(cross.get("parent_evidence_sources", {}).values()) | set(cross.get("parent_profile_sources", {}).values())

# entity counts
if len(faculty) != 101: errors.append("Faculty count %d != 101" % len(faculty))
if len(set(fac_ids)) != len(faculty): errors.append("Duplicate canonical Faculty IDs")
if collections.Counter(f["university"] for f in faculty) != collections.Counter({"UT":42,"SUT":31,"AUT":28}):
    errors.append("University distribution mismatch: %s" % dict(collections.Counter(f["university"] for f in faculty)))
if len(pubs) != 219: errors.append("Publication count %d != 219" % len(pubs))
if len(plinks) != 234: errors.append("Publication-link count %d != 234" % len(plinks))
if collections.Counter(l["association_type"] for l in plinks) != collections.Counter({"Primary":219,"Co-author faculty (same publication)":15}):
    errors.append("Publication-link type distribution mismatch")
if len(load(os.path.join(DER, "evidence_links.json"))) != 1060: errors.append("Evidence row count mismatch")
if len(load(os.path.join(DER, "profile_source_register.json"))) != 218: errors.append("Profile source register count mismatch")

# references
for l in links:
    if l["faculty_id"] not in fac_ids: errors.append("Link has unknown faculty %s" % l["faculty_id"])
    if l["field_id"] not in field_ids: errors.append("Link has unknown field %s" % l["field_id"])
    if l["tier"] not in {"PRIMARY","SECONDARY","OCCASIONAL","UNVERIFIED"}: errors.append("Invalid tier %s" % l["tier"])
    if l["tier"] in {"PRIMARY","SECONDARY"} and not l.get("evidence") and not l.get("source_ids"):
        warnings.append("Supported link without evidence: %s -> %s" % (l["faculty_id"], l["field_id"]))
    for e in l.get("evidence", []):
        if e.startswith("PUB:") and e[4:] not in pub_ids: errors.append("Dangling publication ref %s" % e)
    for s in l.get("source_ids", []):
        if s not in psrc: warnings.append("Uncanonical source ref %s in %s" % (s, l["faculty_id"]))
keypairs = [(l["faculty_id"], l["field_id"]) for l in links]
if len(keypairs) != len(set(keypairs)): errors.append("Duplicate faculty-field links")

# blacklist (personalisation leakage)
blacklist = ["preliminary relevance","priority tier","initial shortlist","overall score","overall band",
             "admission probability","supervision capacity","phase 3 score","p1 score","p2 score","ranking of professors"]
for p in [os.path.join(FAC,"faculty.json"), os.path.join(FAC,"faculty_field_links.json"),
          os.path.join(FAC,"mapping_summary.json"), os.path.join(D,"trends","trend_signals.json")]:
    if not os.path.exists(p): continue
    t = open(p, encoding="utf-8").read().lower()
    for term in blacklist:
        start = 0
        while True:
            i = t.find(term, start)
            if i < 0:
                break
            context = t[max(0, i-24):i]
            if not re.search(r"\b(no|not|without)\s+\w*\s*$", context):
                errors.append("Blacklisted term '%s' in %s" % (term, os.path.basename(p)))
                break
            start = i + len(term)

# trend claims require a source or explicit qualitative/NO_CITABLE_DATA_FOUND marker
if trends:
    for t in trends:
        if not t.get("source_ids") and "NO_CITABLE_DATA_FOUND" not in str(t.get("evidence_note","")):
            warnings.append("Trend signal without source: %s" % t.get("id"))

# parent files unchanged (checksum manifest from extraction)
for inp in manifest.get("inputs", []):
    p = inp["path"]
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    if h.hexdigest() != inp["sha256"]:
        errors.append("PARENT FILE MODIFIED: %s" % p)

lines = ["# Phase 2 Validation Report", "",
         "**Generated:** %s" % datetime.date.today().isoformat(), "",
         "## Counts", "",
         "- Faculty: %d (UT %d / SUT %d / AUT %d)" % (len(faculty),
             sum(1 for f in faculty if f["university"]=="UT"), sum(1 for f in faculty if f["university"]=="SUT"),
             sum(1 for f in faculty if f["university"]=="AUT")),
         "- Faculty-field links: %d (%s)" % (len(links), dict(collections.Counter(l["tier"] for l in links))),
         "- Publications: %d; publication links: %d" % (len(pubs), len(plinks)),
         "- Fields with any mapped faculty: %d / %d" % (summary.get("fields_with_any_faculty",0), len(fields)),
         "- Fields with >=1 primary faculty: %d / %d" % (summary.get("fields_with_primary_faculty",0), len(fields)),
         "- Trend signals: %d" % len(trends), "",
         "## Errors (%d)" % len(errors), ""]
lines += ["- "+e for e in errors[:200]] or ["- None"]
lines += ["", "## Warnings (%d)" % len(warnings), ""]
lines += ["- "+w for w in warnings[:200]] or ["- None"]
lines += ["", "## Verdict", "", "PASS" if not errors else "FAIL — resolve errors before Phase 2 completion", ""]
with open(os.path.join(REP, "PHASE2_VALIDATION_REPORT.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("errors", len(errors), "warnings", len(warnings), "faculty", len(faculty), "links", len(links))
for e in errors[:20]: print(" ERR", e)
for w in warnings[:15]: print(" WARN", w)
