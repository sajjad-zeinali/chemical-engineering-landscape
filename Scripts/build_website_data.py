"""Generate Site/src/data and Site/public/search-index.json from CONTENT-RELEASE-1.7.

Stage 6 / Build Mode. This is the ONLY website data generator.

Authority policy
----------------
The sole authoritative current-data source is:
    Data/Releases/CONTENT-RELEASE-1.7/
The uncorrected Phase 3 freeze under Data/ and the field documents under
Global_Research_Taxonomy/ are NOT read by this script. They remain untouched.

Before writing anything, every file listed in the release RELEASE_MANIFEST.json is
verified against its SHA-256. The build aborts on any mismatch, so no stale or
mixed-release data can enter the website.

Run: python Scripts/build_website_data.py
"""
import json, os, re, glob, datetime, hashlib, collections, csv, io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "Site")
OUT = os.path.join(SITE, "src", "data")
PUB = os.path.join(SITE, "public")
RELEASE = os.path.join(ROOT, "Data", "Releases", "CONTENT-RELEASE-1.7")
RELEASE_ID = "CONTENT-RELEASE-1.7"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# --- Integrity gate: verify the immutable corrected release before reading it ---
def verify_release():
    manifest = json.load(open(os.path.join(RELEASE, "RELEASE_MANIFEST.json"), encoding="utf-8"))
    bad = []
    for entry in manifest.get("files", []):
        p = os.path.join(RELEASE, entry["path"].replace("/", os.sep))
        if not os.path.exists(p) or sha256(p) != entry["sha256"]:
            bad.append(entry["path"])
    if bad:
        raise SystemExit("CONTENT-RELEASE-1.7 checksum mismatch; aborting: " + ", ".join(bad[:10]))
    self_hash_file = os.path.join(RELEASE, "MANIFEST_SELF_SHA256.txt")
    if os.path.exists(self_hash_file):
        declared = open(self_hash_file, encoding="utf-8").read().strip().split()[0]
        actual = sha256(os.path.join(RELEASE, "RELEASE_MANIFEST.json"))
        if declared != actual:
            raise SystemExit("CONTENT-RELEASE-1.7 manifest self-checksum mismatch; aborting")
    return manifest


def load(p):
    return json.load(open(os.path.join(RELEASE, p.replace("/", os.sep)), encoding="utf-8"))


def loadl(p):
    return [json.loads(line) for line in open(os.path.join(RELEASE, p.replace("/", os.sep)), encoding="utf-8") if line.strip()]


def dump(path, obj):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def dump_compact(path, obj):
    """Compact JSON for browser-fetched public payloads (Iteration 14).

    The pretty-printer above is kept for human-readable derived data files.
    Public indexes are machine-read only, so whitespace is pure overhead:
    compact separators cut the search payload by roughly a third before any
    other optimisation, with identical parsed content.
    """
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")


release_manifest = verify_release()
os.makedirs(OUT, exist_ok=True)
os.makedirs(PUB, exist_ok=True)

fields_md_dir = os.path.join(RELEASE, "fields")
files = {
    "domains": load("taxonomy/domains.json"),
    "fields": load("taxonomy/fields.json"),
    "topics": load("taxonomy/topics.json"),
    "questions": load("taxonomy/questions.json"),
    "sources": load("registry/sources.json"),
    "claims": loadl("registry/claims.jsonl"),
    "relations": loadl("registry/relations.jsonl"),
    "vocab": load("config/vocabularies.json"),
    "faculty": load("faculty/faculty.json"),
    "links": load("faculty/faculty_field_links.json"),
    "institution": load("faculty/institution_coverage.json"),
    "fieldcov": load("faculty/field_coverage.json"),
    "crossinst": load("faculty/cross_institution_comparison.json"),
    "summary": load("faculty/mapping_summary.json"),
    "pubs": load("publications/publications.json"),
    "publinks": load("publications/publication_links.json"),
    "trends": load("trends/trend_signals.json"),
    "crosswalk": load("registry/source_crosswalk.json"),
    "issues": load("CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json"),
    # New, release-1.2-only structured-status inputs (never hard-coded).
    "doi_status": load("derived/doi_status_summary.json"),
    "authorship_status": load("derived/publication_authorship_summary.json"),
}
# Release 1.2's institution_coverage.json intentionally carries only the four
# reconciled counts per university; the website's coverage bars additionally need
# a per-institution field-link map. Derive it deterministically from the canonical
# link table (all tiers), without touching the release file.
faculty_university = {f["id"]: f.get("university") for f in files["faculty"]}
institution_view = json.loads(json.dumps(files["institution"]))  # deep copy
for u in institution_view:
    counts = collections.Counter()
    for link in files["links"]:
        if faculty_university.get(link.get("faculty_id")) == u:
            counts[link["field_id"]] += 1
    institution_view[u]["fields"] = dict(sorted(counts.items()))
    institution_view[u]["fields_basis"] = (
        "Derived website view: count of canonical CONTENT-RELEASE-1.7 faculty_field_links "
        "records of any tier whose faculty belongs to this institution."
    )
files["institution"] = institution_view

# Backward-compatible derived alias for the coverage definition label. The
# canonical release key is fields_without_any_mapping; the website historically
# read fields_with_no_valid_mapping. Both now resolve to the same canonical list.
summary_view = json.loads(json.dumps(files["summary"]))
summary_view["fields_with_no_valid_mapping"] = summary_view.get(
    "fields_without_any_mapping", [])
files["summary"] = summary_view

for k, v in files.items():
    dump("Site/src/data/%s.json" % k, v)

# Field statuses derived from the corrected release front matter (robust across bundling).
statuses = {}
for p in glob.glob(os.path.join(fields_md_dir, "FLD-*.md")):
    text = open(p, encoding="utf-8").read()
    m = re.search(r"^status:\s*(\S+)", text, re.M)
    statuses[os.path.basename(p)[:-3]] = m.group(1) if m else "UNKNOWN"
dump("Site/src/data/field_status.json", statuses)

# Audit semantics / structured status vocabulary copied verbatim from the release overlay.
overlay = load("AUDIT_OVERLAY.json")
semantics = {k: overlay.get(k) for k in (
    "release", "baseline", "status_semantics", "claim_audit_status",
    "authorship_status", "mapping_audit", "trend_classification", "authoritative_counts",
)}
# The overlay stores each claim status as an object with audit_status plus
# verification_depth/findings. Derived display code needs the canonical code
# string; keep the full object under *_raw and expose a normalised mapping.
semantics["claim_audit_status_raw"] = semantics.get("claim_audit_status")
semantics["claim_audit_status"] = {
    k: (v.get("audit_status") if isinstance(v, dict) else v)
    for k, v in (semantics.get("claim_audit_status") or {}).items()
}
semantics["note"] = ("Copied from CONTENT-RELEASE-1.7/AUDIT_OVERLAY.json. claim_audit_status is "
                     "normalised to the canonical audit_status code; the full records remain in "
                     "claim_audit_status_raw. No status is upgraded, merged or hidden.")
# Iteration 15: verification-depth counts, recomputed (not asserted). These let
# pages state how deep each claim's verification actually went — most claims
# are REGISTRY_METADATA_ONLY (bibliographic metadata checked), which is weaker
# than a full-text check. Source-side strings are counted literally: a source
# counts towards "full text" only when its recorded verification_status says so.
_raw_status = semantics.get("claim_audit_status_raw") or {}
semantics["verification_depth_counts"] = dict(collections.Counter(
    str(v.get("verification_depth") or "NOT_RECORDED") if isinstance(v, dict) else "NOT_RECORDED"
    for v in _raw_status.values()))
semantics["claim_status_counts"] = dict(collections.Counter(
    semantics.get("claim_audit_status", {}).values()))
_src_vs = [str(s.get("verification_status") or "") for s in files["sources"]]
semantics["source_verification_summary"] = {
    "total": len(_src_vs),
    "full_text_mentioned": sum(1 for v in _src_vs if "FULL" in v),
    "abstract_mentioned": sum(1 for v in _src_vs if "ABSTRACT" in v),
    "note": ("Counted literally from each source's recorded verification_status string in "
             "CONTENT-RELEASE-1.7. Most source checks are metadata-level (publisher page, "
             "Crossref, index); only a small minority record full-text or abstract checks."),
}
semantics["trend_classification_counts"] = dict(collections.Counter(
    (semantics.get("trend_classification") or {}).values()))
dump("Site/src/data/audit_semantics.json", semantics)

# Freeze provenance comes from the release copy (byte-identical to the Phase 3 freeze).
freeze = load("PHASE3_DATA_FREEZE_MANIFEST.json")
pairs = sum(len(c.get("source_ids") or []) for c in files["claims"])
tier_counts = collections.Counter(l.get("tier") for l in files["links"])
meta = {
    "release_id": RELEASE_ID,
    "release_manifest_sha256": sha256(os.path.join(RELEASE, "RELEASE_MANIFEST.json")),
    "freeze_id": freeze["freeze_id"],
    "frozen_at": freeze["frozen_at"],
    "taxonomy_version": load("taxonomy/version.json").get("version", "1.0"),
    "vocabulary_version": freeze["vocabulary"]["version"],
    "generated": datetime.date.today().isoformat(),
    "data_source": "Data/Releases/CONTENT-RELEASE-1.7/",
    "counts": {
        "domains": len(files["domains"]),
        "fields": len(files["fields"]),
        "indicative_subfields": sum(len(f.get("indicative_subfields") or []) for f in files["fields"]),
        "field_documents": len(glob.glob(os.path.join(fields_md_dir, "FLD-*.md"))),
        "faculty": len(files["faculty"]),
        "sources": len(files["sources"]),
        "claims": len(files["claims"]),
        "claim_source_links": pairs,
        "topics": len(files["topics"]),
        "questions": len(files["questions"]),
        "relations": len(files["relations"]),
        "faculty_field_links": len(files["links"]),
        "tier_counts": dict(tier_counts),
        "publications": len(files["pubs"]),
        "publication_links": len(files["publinks"]),
        "trend_signals": len(files["trends"]),
        "contradiction_issues": len(files["issues"]),
        "methods": len(files["vocab"].get("methods", [])),
        "technologies": len(files["vocab"].get("technologies", [])),
    },
    "note": ("All counts are recomputed from CONTENT-RELEASE-1.7 canonical records; they are "
             "descriptive, not measures of scientific importance."),
}
dump("Site/src/data/meta.json", meta)

# --- Research search index: one compact entry per discoverable record ---
# Deterministic and release-only. Human-readable titles never begin with an
# internal ID; IDs remain in `id` for exact-ID lookup and as relation targets.
# No placeholder DOI value is ever written into the index.
def clean(t, limit=1200):
    t = str(t or "")
    t = re.sub(r"\$\$.*?\$\$", " ", t, flags=re.S)
    t = re.sub(r"\$([^$]{0,400})\$", r" \1 ", t)
    t = re.sub(r"\[(?:CLM|SRC|QST|SUB|FLD|TOP|MTH|TEC|PRC|APP)-[A-Za-z0-9_-]+\]", " ", t)
    t = re.sub(r"[#*`>\[\]|_]", " ", t)
    t = re.sub(r"[\u2010-\u2015\u2212]", "-", t)
    t = re.sub(r"[-/]+", " ", t)
    return " ".join(t.split())[:limit]


def capids(ids, n=8):
    return list(dict.fromkeys(x for x in ids if x))[:n]


def short(text, n=150):
    s = " ".join(str(text or "").split())
    return s[:n].rstrip() + ("\u2026" if len(s) > n else "")


field_by_id = {f["id"]: f for f in files["fields"]}
domain_name = {d["id"]: d.get("name", "") for d in files["domains"]}
field_domains = {fid: f.get("domain_id", "") for fid, f in field_by_id.items()}
field_names = {fid: f.get("name", fid) for fid, f in field_by_id.items()}
faculty_by_id = {f["id"]: f for f in files["faculty"]}
topic_by_id = {t["id"]: t for t in files["topics"]}
university_by_faculty = {f["id"]: f.get("university", "") for f in files["faculty"]}
claim_status = semantics.get("claim_audit_status") or {}
trend_status = semantics.get("trend_classification") or {}

links_by_faculty = collections.defaultdict(list)
links_by_field = collections.defaultdict(list)
for l in files["links"]:
    if l.get("faculty_id") in faculty_by_id and l.get("field_id") in field_by_id:
        links_by_faculty[l["faculty_id"]].append(l)
        links_by_field[l["field_id"]].append(l)

# Only non-excluded publication links are used for discovery. The single
# UNVERIFIED_ATTRIBUTION link (PUB-0113 / SUT-019) stays on the publication
# record as a qualification, never as a researcher relationship.
active_publinks = [l for l in files["publinks"]
                   if not l.get("exclude_from_active_statistics")
                   and l.get("association_type") != "UNVERIFIED_ATTRIBUTION"]
pubs_by_faculty = collections.defaultdict(list)
faculty_by_pub = collections.defaultdict(list)
for l in active_publinks:
    pubs_by_faculty[l["faculty_id"]].append(l["publication_id"])
    faculty_by_pub[l["publication_id"]].append(l["faculty_id"])

claims_by_target = collections.defaultdict(list)
claims_by_source = collections.defaultdict(list)
for c in files["claims"]:
    claims_by_target[c.get("target_id", "")].append(c)
    for sid in c.get("source_ids") or []:
        claims_by_source[sid].append(c)

topics_by_field = collections.defaultdict(list)
for t in files["topics"]:
    if t.get("field_id"):
        topics_by_field[t["field_id"]].append(t)
trends_by_field = collections.defaultdict(list)
for t in files["trends"]:
    for fid in t.get("field_ids") or []:
        trends_by_field[fid].append(t)
sources_by_field = collections.defaultdict(list)
for s in files["sources"]:
    for fid in s.get("fields") or []:
        sources_by_field[fid].append(s)
relations_by_from = collections.defaultdict(list)
relation_records_by_from = collections.defaultdict(list)
fields_by_related = collections.defaultdict(list)
for r in files["relations"]:
    relations_by_from[r["from_id"]].append(r["to_id"])
    relation_records_by_from[r["from_id"]].append(r)
    if r["from_id"].startswith("FLD-"):
        fields_by_related[r["to_id"]].append(r["from_id"])

linked_field_ids = {
    fid: capids([l["field_id"] for l in links_by_faculty[fid]])
    for fid in faculty_by_id
}


def domains_of(fids, extra=()):
    return capids([field_domains[f] for f in fids if f in field_domains] + list(extra), 9)


def parent_field_of(target):
    if target.startswith("FLD-"):
        return target
    if target.startswith("SUB-"):
        parts = target.split("-")
        return "FLD-" + parts[1] + "-" + parts[2] if len(parts) >= 3 else ""
    if target.startswith("TOP-") and target in topic_by_id:
        return topic_by_id[target].get("field_id", "")
    return ""


def rels(**kwargs):
    return {k: capids(v) for k, v in kwargs.items() if v}


def href_for(t, ident):
    if t == "domain":
        return "taxonomy/#" + ident
    if t == "field":
        return "fields/" + ident + "/"
    if t == "subfield":
        return "subfields/" + ident + "/"
    if t == "claim":
        return "claims/" + ident + "/"
    if t == "technology":
        return "technologies/" + ident + "/"
    return t + "s/" + ident + "/" if t != "faculty" else "faculty/" + ident + "/"


index = []
for d in files["domains"]:
    fids = capids([f["id"] for f in files["fields"] if f.get("domain_id") == d["id"]], 9)
    index.append({"id": d["id"], "type": "domain", "title": d.get("name", d["id"]),
                  "sub": "Research domain", "text": clean(" ".join(
                      [d.get("name", "")] + [field_names[f] for f in fids])),
                  "href": href_for("domain", d["id"]), "domains": [d["id"]],
                  "rels": rels(fields=fids)})

for f in files["fields"]:
    fid = f["id"]
    body = clean(open(os.path.join(fields_md_dir, fid + ".md"), encoding="utf-8").read()) if os.path.exists(os.path.join(fields_md_dir, fid + ".md")) else ""
    sub_names = [s.get("name", "") for s in f.get("indicative_subfields", [])]
    faculty_ids = capids([l["faculty_id"] for l in links_by_field[fid]])
    pub_ids = capids([pid for fac in faculty_ids for pid in pubs_by_faculty[fac]], 6)
    related = [x for x in relations_by_from[fid]
               if x.startswith(("FLD-", "MTH-", "TEC-", "TOP-"))]
    index.append({"id": fid, "type": "field", "title": f.get("name", fid),
                  "sub": short(f.get("scope_design", "")),
                  "text": clean(" ".join([f.get("scope_design", "")] + sub_names + [body]), 900),
                  "href": href_for("field", fid), "domains": [f.get("domain_id", "")],
                  "doc_status": statuses.get(fid, "UNKNOWN"),
                  "rels": rels(fields=related, subfields=[s.get("id") for s in f.get("indicative_subfields", [])],
                               faculty=faculty_ids, publications=pub_ids,
                               topics=[t["id"] for t in topics_by_field[fid]],
                               trends=[t["id"] for t in trends_by_field[fid]],
                               claims=[c["id"] for c in claims_by_target[fid]])})

for f in files["fields"]:
    for s in f.get("indicative_subfields", []):
        sid = s.get("id")
        if not sid:
            continue
        index.append({"id": sid, "type": "subfield", "title": s.get("name", sid),
                      "sub": "Subfield of " + field_names.get(f["id"], f["id"]),
                      "text": clean(s.get("name", "") + " " + field_names.get(f["id"], "")),
                      "href": href_for("subfield", sid), "domains": [f.get("domain_id", "")],
                      "rels": rels(fields=[f["id"]])})

for t in files["topics"]:
    fid = t.get("field_id", "")
    index.append({"id": t["id"], "type": "topic", "title": t.get("name", t["id"]),
                  "sub": short(t.get("description", "")),
                  "text": clean(" ".join([t.get("description", ""), field_names.get(fid, "")])),
                  "href": href_for("topic", t["id"]), "domains": domains_of([fid]),
                  "fields": [fid] if fid else [],
                  "rels": rels(fields=[fid], questions=t.get("question_ids") or [],
                               sources=t.get("source_ids") or [],
                               claims=[c["id"] for c in claims_by_target[t["id"]]])})

for q in files["questions"]:
    tid = q.get("topic_id", "")
    fid = topic_by_id.get(tid, {}).get("field_id", "")
    index.append({"id": q["id"], "type": "question", "title": short(q.get("statement", ""), 140),
                  "sub": "Open research question", "text": clean(q.get("statement", "")),
                  "href": href_for("question", q["id"]), "domains": domains_of([fid]),
                  "fields": [fid] if fid else [], "status": q.get("status", ""),
                  "rels": rels(topics=[tid], sources=q.get("source_ids") or [])})

for f in files["faculty"]:
    fid = f["id"]
    fids = linked_field_ids[fid]
    source_ids = capids([sid for a in f.get("primary_fields", []) + f.get("secondary_fields", [])
                         + f.get("occasional_fields", []) for sid in (a.get("source_ids") or [])])
    confidences = capids([str(a.get("confidence", "")).upper() for a in
                          f.get("primary_fields", []) + f.get("secondary_fields", [])
                          + f.get("occasional_fields", []) if a.get("confidence")])
    index.append({"id": fid, "type": "faculty", "title": f.get("name", fid),
                  "sub": short(" · ".join([f.get("rank", ""), f.get("department", "")])),
                  "text": clean(" ".join([f.get("university", ""), f.get("rank", ""),
                                          f.get("department", "")] + [field_names[x] for x in fids])),
                  "href": href_for("faculty", fid), "domains": domains_of(fids),
                  "unis": [f.get("university", "")], "confidence": confidences,
                  "rels": rels(fields=fids, publications=pubs_by_faculty[fid], sources=source_ids)})

for p in files["pubs"]:
    pid = p["id"]
    facs = capids(faculty_by_pub[pid])
    fids = capids([fid for fac in facs for fid in linked_field_ids[fac]])
    has_real_doi = p.get("doi_status_normalized") == "REAL_DOI" and p.get("doi_value")
    index.append({"id": pid, "type": "publication", "title": p.get("title", pid),
                  "sub": short(" · ".join([str(p.get("year", "")), p.get("journal", "")])),
                  "text": clean(" ".join([str(p.get("year", "")), p.get("journal", ""),
                                          p.get("authors", ""), p.get("research_topic_source", "")]), 600),
                  "href": href_for("publication", pid), "domains": domains_of(fids),
                  "unis": capids([university_by_faculty[f] for f in facs]),
                  "authorship": p.get("authorship_status", ""),
                  "doi": p.get("doi_status_normalized", ""),
                  "rels": rels(faculty=facs, fields=fids)})

for m in files["vocab"].get("methods", []):
    fid_list = capids(fields_by_related[m["id"]])
    index.append({"id": m["id"], "type": "method", "title": m.get("name", m["id"]),
                  "sub": "Research method · " + str(m.get("kind", "")),
                  "text": clean(m.get("definition", "") or m.get("name", "")),
                  "href": href_for("method", m["id"]), "domains": domains_of(fid_list),
                  "rels": rels(fields=fid_list)})

for m in files["vocab"].get("technologies", []):
    fid_list = capids(fields_by_related[m["id"]])
    index.append({"id": m["id"], "type": "technology", "title": m.get("name", m["id"]),
                  "sub": "Engineering technology",
                  "text": clean(m.get("description", "") or m.get("name", "")),
                  "href": href_for("technology", m["id"]), "domains": domains_of(fid_list),
                  "rels": rels(fields=fid_list)})

for t in files["trends"]:
    tid = t["id"]
    fids = capids(t.get("field_ids") or [])
    index.append({"id": tid, "type": "trend", "title": t.get("title", tid),
                  "sub": short(str(t.get("dimension", "")) + " · " + str(t.get("maturity_label", ""))),
                  "text": clean(" ".join([t.get("assessment", ""), t.get("evidence_note", "")])),
                  "href": href_for("trend", tid),
                  "domains": domains_of(fids, [t.get("domain_id", "")]),
                  "evidence": trend_status.get(tid, ""),
                  "rels": rels(fields=fids, sources=t.get("source_ids") or [])})

for c in files["claims"]:
    cid = c["id"]
    target = c.get("target_id", "")
    fid = parent_field_of(target)
    if target.startswith("TOP-") and target in topic_by_id:
        label = topic_by_id[target].get("name", target)
    elif fid in field_names:
        label = field_names[fid]
    else:
        label = target
    statement = c.get("statement", "")
    no_source = not (c.get("source_ids") or [])
    index.append({"id": cid, "type": "claim", "title": short(statement, 150),
                  "sub": "Scientific claim · " + label + (" · evidence-gap record" if no_source else ""),
                  "text": clean(statement, 500),
                  "href": href_for("claim", cid), "domains": domains_of([fid]),
                  "fields": [fid] if fid else [],
                  "evidence": claim_status.get(cid, ""),
                  "confidence": [str(c.get("confidence", "")).upper()] if c.get("confidence") else [],
                  "rels": rels(sources=c.get("source_ids") or [], fields=[fid] if fid else [],
                               topics=[target] if target.startswith("TOP-") else [])})

for s in files["sources"]:
    sid = s["id"]
    fids = capids(s.get("fields") or [])
    real_doi = s.get("doi_status") == "REAL_DOI" and s.get("doi_value")
    index.append({"id": sid, "type": "source", "title": s.get("title", sid),
                  "sub": short(" · ".join(["Tier " + str(s.get("tier", "")),
                                           str(s.get("year", ""))])),
                  "text": clean(" ".join([str(s.get("year", "")), s.get("authors_or_org", ""),
                                          s.get("publisher", ""), s.get("locator", ""),
                                          s.get("doi_value", "") if real_doi else ""]), 600),
                  "href": href_for("source", sid), "domains": domains_of(fids),
                  "fields": fids, "tier": s.get("tier", ""), "doi": s.get("doi_status", ""),
                  "rels": rels(fields=fids,
                               claims=[c["id"] for c in claims_by_source[sid]])})

# --- Iteration 14: split, compact search payloads ---
# The search page no longer downloads one ~2.4 MB array on load. Instead the
# builder writes one compact shard per record type plus a small manifest
# (Site/public/search-index.json) carrying facet value lists, so the page can
# populate its filters from a few KB and fetch only the shards a query needs.
# Empty fields are omitted and `href` is dropped (the client derives it from
# type + id; discovery nodes below recompute it with href_for). Parsed content
# is otherwise identical to the previous single-file index: same records,
# same fields, same values.
for entry in index:
    for key in [k for k, v in entry.items() if v in ("", [], {}, None)]:
        del entry[key]
    entry.pop("href", None)

SEARCH_TYPE_ORDER = ["domain", "field", "subfield", "topic", "question", "faculty",
                     "publication", "trend", "claim", "source", "method", "technology"]
shards = {}
for t in SEARCH_TYPE_ORDER:
    rows = [x for x in index if x["type"] == t]
    if rows:
        shards[t] = rows
FACET_KEYS = ["uni", "evidence", "confidence", "authorship", "doi", "doc_status"]
# Index entries store institutions under `unis`; the facet is exposed as `uni`.
FACET_SOURCE_KEY = {"uni": "unis"}
global_facets = {}
facets_by_type = {}
for key in FACET_KEYS:
    source_key = FACET_SOURCE_KEY.get(key, key)
    values_set = set()
    per_type = {}
    for t, rows in shards.items():
        def _facet_values(x):
            v = x.get(source_key)
            if v in (None, ""):
                return []
            return v if isinstance(v, list) else [v]
        tv = sorted({str(v) for x in rows for v in _facet_values(x) if v})
        if tv:
            per_type[t] = tv
            values_set.update(tv)
    global_facets[key] = sorted(values_set)
    facets_by_type[key] = per_type
for t, rows in shards.items():
    dump_compact("Site/public/search-index/%s.json" % t, rows)
search_manifest = {
    "release": RELEASE_ID,
    "total": len(index),
    "types": {t: {"count": len(rows), "file": "search-index/%s.json" % t}
              for t, rows in shards.items()},
    "facets": global_facets,
    "facets_by_type": facets_by_type,
    "domain_names": domain_name,
}
dump_compact("Site/public/search-index.json", search_manifest)

# --- Guided discovery graph: canonical nodes and labelled, validated edges ---
# Nodes reuse the canonical search records. Edges are built only from explicit
# release relationships; an edge whose endpoint has no canonical node is skipped
# and counted so the validation report can disclose it.
discovery_nodes = {}
for x in index:
    discovery_nodes[x["id"]] = {
        "id": x["id"], "type": x["type"], "title": x.get("title", ""),
        "sub": x.get("sub", ""), "href": href_for(x["type"], x["id"]),
        "domains": x.get("domains", []),
        "status": x.get("evidence") or x.get("doc_status") or "",
        "authorship": x.get("authorship", ""), "doi": x.get("doi", ""),
        "tier": x.get("tier", ""),
    }

discovery_edges = {}
discovery_skipped = []


def add_discovery_edge(src, dst, label, note=""):
    if not src or not dst or src not in discovery_nodes or dst not in discovery_nodes:
        discovery_skipped.append({"from": src, "to": dst, "rel": label})
        return
    bucket = discovery_edges.setdefault(src, [])
    for e in bucket:
        if e["id"] == dst and e["rel"] == label:
            return
    bucket.append({"id": dst, "rel": label, "note": note})


source_by_id = {s["id"]: s for s in files["sources"]}
pub_by_id = {p["id"]: p for p in files["pubs"]}
question_by_id = {q["id"]: q for q in files["questions"]}

for d in files["domains"]:
    for f in files["fields"]:
        if f.get("domain_id") == d["id"]:
            add_discovery_edge(d["id"], f["id"], "Fields in this domain")

RELATION_LABELS = {
    ("related_to", "FLD"): "Related fields",
    ("related_to", "TOP"): "Related research topics",
    ("uses_method", "MTH"): "Methods used in this field",
    ("employs_technology", "TEC"): "Technologies employed in this field",
    ("subset_of", "SUB"): "Subfields recorded for this field",
}

for f in files["fields"]:
    fid = f["id"]
    subs = f.get("indicative_subfields", [])
    for s in subs:
        add_discovery_edge(fid, s["id"], "Subfields of this field")
        add_discovery_edge(s["id"], fid, "Parent research field")
    for s in subs:
        for other in subs:
            if other["id"] != s["id"]:
                add_discovery_edge(s["id"], other["id"],
                                   "Other subfields in " + f.get("name", fid),
                                   "Shares a parent field; not a direct scientific relation")
    for t in topics_by_field[fid]:
        add_discovery_edge(fid, t["id"], "Research topics in this field")
    for l in links_by_field[fid]:
        note = "Tier " + str(l.get("tier", "")) + "; confidence " + str(l.get("confidence", ""))
        add_discovery_edge(fid, l["faculty_id"], "Faculty working in this field", note)
    pub_ids = []
    for l in links_by_field[fid]:
        pub_ids.extend(pubs_by_faculty[l["faculty_id"]])
    for pid in dict.fromkeys(pub_ids):
        add_discovery_edge(fid, pid, "Publications associated with this research",
                           "Derived through mapped researchers; not a direct field–publication link")
    for t in trends_by_field[fid]:
        add_discovery_edge(fid, t["id"], "Trend signals mentioning this field")
    for r in relation_records_by_from[fid]:
        label = RELATION_LABELS.get((r.get("relation", ""), r["to_id"].split("-")[0]))
        if label:
            note = "Confidence: " + str(r.get("confidence", ""))
            if r.get("notes"):
                note += "; " + str(r["notes"])
            add_discovery_edge(fid, r["to_id"], label, note)
    for c in claims_by_target[fid]:
        add_discovery_edge(fid, c["id"], "Claims registered for this field",
                           "Evidence status: " + str(claim_status.get(c["id"], "")))

for t in files["topics"]:
    for qid in t.get("question_ids") or []:
        add_discovery_edge(t["id"], qid, "Research questions for this topic")
        if qid in question_by_id:
            add_discovery_edge(qid, t["id"], "Topic of this question")
    for sid in t.get("source_ids") or []:
        add_discovery_edge(t["id"], sid, "Sources for this topic")
        add_discovery_edge(sid, t["id"], "Topics citing this source")
    for c in claims_by_target[t["id"]]:
        add_discovery_edge(t["id"], c["id"], "Claims registered for this topic",
                           "Evidence status: " + str(claim_status.get(c["id"], "")))

for q in files["questions"]:
    for sid in q.get("source_ids") or []:
        add_discovery_edge(q["id"], sid, "Sources for this question")
        add_discovery_edge(sid, q["id"], "Questions citing this source")

for f in files["faculty"]:
    fid = f["id"]
    for l in links_by_faculty[fid]:
        note = "Tier " + str(l.get("tier", "")) + "; confidence " + str(l.get("confidence", ""))
        add_discovery_edge(fid, l["field_id"], "Fields mapped to this researcher", note)
    for pid in pubs_by_faculty[fid]:
        p = pub_by_id.get(pid, {})
        note = "Authorship status: " + str(p.get("authorship_status", ""))
        add_discovery_edge(fid, pid, "Publications linked to this researcher", note)
        add_discovery_edge(pid, fid, "Researchers linked to this publication", note)

for t in files["trends"]:
    tid = t["id"]
    for fid in t.get("field_ids") or []:
        add_discovery_edge(tid, fid, "Fields connected to this trend")
    for sid in t.get("source_ids") or []:
        add_discovery_edge(tid, sid, "Sources supporting this signal")
        add_discovery_edge(sid, tid, "Trend signals citing this source",
                           "Evidence status: " + str(trend_status.get(tid, "")))

for c in files["claims"]:
    cid = c["id"]
    status_note = "Evidence status: " + str(claim_status.get(cid, ""))
    target = c.get("target_id", "")
    target_label = ("Field this claim describes" if target.startswith("FLD-") else
                    "Subfield this claim describes" if target.startswith("SUB-") else
                    "Topic this claim describes" if target.startswith("TOP-") else "")
    if target_label:
        add_discovery_edge(cid, target, target_label)
        if target.startswith("FLD-"):
            back = "Claims registered for this field"
        elif target.startswith("SUB-"):
            back = "Claims registered for this subfield"
        else:
            back = "Claims registered for this topic"
        add_discovery_edge(target, cid, back, status_note)
    for sid in c.get("source_ids") or []:
        s = source_by_id.get(sid, {})
        note = "Tier " + str(s.get("tier", "")) + "; DOI status " + str(s.get("doi_status", ""))
        add_discovery_edge(cid, sid, "Sources supporting this claim", note)
        add_discovery_edge(sid, cid, "Claims supported by this source", status_note)

for s in files["sources"]:
    for fid in s.get("fields") or []:
        add_discovery_edge(s["id"], fid, "Fields referenced by this source")

for target, fids in fields_by_related.items():
    label = ("Fields using this method" if target.startswith("MTH-") else
             "Fields using this technology" if target.startswith("TEC-") else "")
    if label:
        for fid in fids:
            add_discovery_edge(target, fid, label)

for bucket in discovery_edges.values():
    bucket.sort(key=lambda e: (e["rel"], e["id"]))

discovery = {
    "release": RELEASE_ID,
    "node_count": len(discovery_nodes),
    "edge_count": sum(len(v) for v in discovery_edges.values()),
    "skipped_edges": len(discovery_skipped),
    "skipped_examples": discovery_skipped[:20],
    "nodes": discovery_nodes,
    "edges": discovery_edges,
}
dump_compact("Site/public/discovery-index.json", discovery)

# --- Field orientation guides: structured, release-derived context only ---
# These summaries rearrange existing records for quick reading; they do not
# rewrite scientific text or assert a relationship not present in the release.
#
# Iteration 15 additions (all derived mechanically from the release, each
# labelled at the point of use):
# * beginner_summary — the field document's own Section A (Overview) prose,
#   markup-stripped and truncated at a sentence boundary. No new prose.
# * doc_methods / doc_technologies — MTH-/TEC- IDs explicitly named in the
#   document's Section D / Section E (including the "MTH-006/007" shorthand).
#   These are document mentions, NOT registered uses_method /
#   employs_technology relations; the registered relation register is
#   unchanged and remains the only source for filter semantics.
# * claim/source breakdowns separating direct claims (target = the field)
#   from linked claims (direct + claims targeting its subfields), so page
#   headers, orientation panels and evidence sections can use one definition
#   and say which one they mean.

def _md_section(text, letter):
    m = re.search(r"^## " + letter + r"\..*?$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[:nxt.start()] if nxt else rest


def _expand_shorthand_ids(section_text, prefix, valid_ids):
    found = set()
    for m in re.finditer(prefix + r"-(\d{3}(?:/\d{3})*)", section_text):
        for num in m.group(1).split("/"):
            cand = "%s-%s" % (prefix, num)
            if cand in valid_ids:
                found.add(cand)
    return found


def _prose_from_markdown(md_text):
    lines = []
    for line in md_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") or re.match(r"^#{1,6}\s", stripped):
            continue
        lines.append(line)
    text = " ".join(" ".join(lines).split())
    text = re.sub(r"\[(?:CLM|SRC|QST)-[A-Za-z0-9_-]+\]", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[#*`>]", " ", text)
    text = re.sub(r"\s+([,.;:])", r"\1", text)
    text = re.sub(r"\b(in|from|via|using|see|of)\s+(?=[,.;]|$)", "", text)
    text = re.sub(r"\s+/\s*(?=[,.;])", "", text)
    text = re.sub(r"\(\s*\)", "", text)
    return " ".join(text.split())


def _beginner_summary(section_a_text, max_words=240):
    prose = _prose_from_markdown(section_a_text)
    words = prose.split()
    truncated = False
    if len(words) > max_words:
        cut = " ".join(words[:max_words])
        # end at the last sentence boundary within the budget
        bounds = [m.end() for m in re.finditer(r"[.!?](?=\s|$)", cut)]
        if bounds:
            cut = cut[:bounds[-1]].strip()
        prose = cut
        truncated = True
    return {"text": prose, "word_count": len(prose.split()), "truncated": truncated,
            "source": "Section A (Overview and scope) of this field's release document, verbatim prose with markup removed"}


_vocab_method_ids = {m["id"] for m in files["vocab"].get("methods", [])}
_vocab_tech_ids = {m["id"] for m in files["vocab"].get("technologies", [])}
_method_lookup_all = {m["id"]: m for m in files["vocab"].get("methods", [])}
_tech_lookup_all = {m["id"]: m for m in files["vocab"].get("technologies", [])}

field_guides = {}
for f in files["fields"]:
    fid = f["id"]
    fclaims = claims_by_target[fid]
    q_rows = []
    for t in topics_by_field[fid]:
        for qid in t.get("question_ids") or []:
            q = question_by_id.get(qid)
            if q:
                q_rows.append({"id": qid, "statement": short(q.get("statement", ""), 110),
                               "status": q.get("status", "")})
    method_ids = [x for x in relations_by_from[fid] if x.startswith("MTH-")]
    tech_ids = [x for x in relations_by_from[fid] if x.startswith("TEC-")]
    vocab = files["vocab"]
    method_lookup = {m["id"]: m for m in vocab.get("methods", [])}
    tech_lookup = {m["id"]: m for m in vocab.get("technologies", [])}
    method_rows = [{"id": x, "name": method_lookup.get(x, {}).get("name", x),
                    "detail": short(method_lookup.get(x, {}).get("definition", ""), 160)}
                   for x in capids(method_ids, 6)]
    tech_rows = [{"id": x, "name": tech_lookup.get(x, {}).get("name", x),
                  "detail": short(tech_lookup.get(x, {}).get("description", ""), 160)}
                 for x in capids(tech_ids, 6)]
    doc_text = ""
    _doc_path = os.path.join(fields_md_dir, fid + ".md")
    if os.path.exists(_doc_path):
        doc_text = open(_doc_path, encoding="utf-8").read()
    doc_method_ids = sorted(_expand_shorthand_ids(_md_section(doc_text, "D"), "MTH", _vocab_method_ids))
    doc_tech_ids = sorted(_expand_shorthand_ids(_md_section(doc_text, "E"), "TEC", _vocab_tech_ids))
    registered_method_ids = sorted(set(method_ids) & _vocab_method_ids)
    registered_tech_ids = sorted(set(tech_ids) & _vocab_tech_ids)
    sub_claims = [c for s in f.get("indicative_subfields", [])
                  for c in claims_by_target.get(s.get("id", ""), [])]
    linked_claim_ids = {c["id"] for c in fclaims} | {c["id"] for c in sub_claims}
    field_guides[fid] = {
        "domain": f.get("domain_id", ""),
        "scope": f.get("scope_design", ""),
        "beginner_summary": _beginner_summary(_md_section(doc_text, "A")),
        "subfields": [s.get("name", "") for s in f.get("indicative_subfields", [])],
        "topics": [{"id": t.get("id", ""), "name": t.get("name", ""),
                    "description": short(t.get("description", ""), 220)}
                   for t in topics_by_field[fid][:5]],
        "topic_count": len(topics_by_field[fid]),
        "questions": q_rows[:3],
        "question_count": len(q_rows),
        "methods": method_rows,
        "technologies": tech_rows,
        "doc_methods": [{"id": x, "name": _method_lookup_all.get(x, {}).get("name", x),
                         "detail": short(_method_lookup_all.get(x, {}).get("definition", ""), 160),
                         "registered": x in registered_method_ids}
                        for x in doc_method_ids],
        "doc_technologies": [{"id": x, "name": _tech_lookup_all.get(x, {}).get("name", x),
                              "detail": short(_tech_lookup_all.get(x, {}).get("description", ""), 160),
                              "registered": x in registered_tech_ids}
                             for x in doc_tech_ids],
        "doc_methods_unregistered": [x for x in doc_method_ids if x not in registered_method_ids],
        "doc_technologies_unregistered": [x for x in doc_tech_ids if x not in registered_tech_ids],
        "registered_method_count": len(registered_method_ids),
        "registered_technology_count": len(registered_tech_ids),
        "trends": [{"id": t.get("id", ""), "title": t.get("title", ""),
                    "assessment": short(t.get("assessment", ""), 180)}
                   for t in trends_by_field[fid][:3]],
        "trend_count": len(trends_by_field[fid]),
        "trend_classifications": {t.get("id", ""): trend_status.get(t.get("id", ""), "")
                                  for t in trends_by_field[fid]},
        "faculty_count": len(links_by_field[fid]),
        "publication_count": len(dict.fromkeys(
            pid for l in links_by_field[fid] for pid in pubs_by_faculty[l["faculty_id"]])),
        "claim_count": len(fclaims),
        "source_count": len({sid for c in fclaims for sid in c.get("source_ids") or []}),
        "direct_claim_count": len(fclaims),
        "subfield_claim_count": len(linked_claim_ids) - len(fclaims),
        "linked_claim_count": len(linked_claim_ids),
        "direct_source_count": len({sid for c in fclaims for sid in c.get("source_ids") or []}),
        "linked_source_count": len({sid for c in fclaims for sid in c.get("source_ids") or []}
                                   | {sid for c in sub_claims for sid in c.get("source_ids") or []}),
    }
dump("Site/src/data/field_guides.json", field_guides)

# --- Iteration 14: Evidence Explorer shards + public downloads ---
# The Evidence page previously embedded every row (visible and hidden) in one
# 2.39 MB HTML file. It now server-renders only the first page of each section
# and fetches these compact per-section shards on demand ("Show more" or when
# a filter needs rows beyond the first page). Fields are exactly those needed
# to render a row and to filter it; no record is removed from the collection.
evidence_shards = {
    "sources": [{"id": s.get("id", ""), "title": s.get("title", ""),
                 "tier": s.get("tier", ""), "year": s.get("year"),
                 "doi_status": s.get("doi_status", ""),
                 "verification_status": s.get("verification_status", ""),
                 "notes": s.get("notes", "")} for s in files["sources"]],
    "claims": [{"id": c.get("id", ""), "claim_type": c.get("claim_type", ""),
                "target_id": c.get("target_id", ""), "statement": c.get("statement", ""),
                "source_ids": c.get("source_ids") or [],
                "evidence": claim_status.get(c.get("id", ""), "")} for c in files["claims"]],
    "topics": [{"id": t.get("id", ""), "name": t.get("name", ""),
                "field_id": t.get("field_id", "")} for t in files["topics"]],
    "questions": [{"id": q.get("id", ""), "statement": q.get("statement", ""),
                   "status": q.get("status", ""), "topic_id": q.get("topic_id", "")}
                  for q in files["questions"]],
    "relations": [{"from_id": r.get("from_id", ""), "relation": r.get("relation", ""),
                   "to_id": r.get("to_id", "")} for r in files["relations"]],
}
for name, rows in evidence_shards.items():
    dump_compact("Site/public/evidence-data/%s.json" % name, rows)


def _csv_cell(v):
    if v is None:
        return ""
    if isinstance(v, list):
        return "; ".join(_csv_cell(x) for x in v)
    if isinstance(v, dict):
        return json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    return v


def write_csv(path, rows, extra_fields=None):
    fields = []
    for r in rows:
        for k in r.keys():
            if k not in fields:
                fields.append(k)
    for k in (extra_fields or []):
        if k not in fields:
            fields.append(k)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow({k: _csv_cell(r.get(k, "")) for k in fields})
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(buf.getvalue())


def bib_escape(text):
    return str(text or "").replace("{", "").replace("}", "").replace("\\", "")


bib_lines = [
    "%% Chemical Engineering Research Landscape — publication metadata export",
    "%% Generated from %s (recorded metadata only; verify authorship and DOI" % RELEASE_ID,
    "%% status on the publication page before citing).",
    "",
]
for p in files["pubs"]:
    if not p.get("title"):
        continue
    entry_type = "article" if p.get("journal") else "misc"
    bib_lines.append("@%s{%s," % (entry_type, p["id"].lower()))
    authors = " and ".join(a.strip() for a in str(p.get("authors", "")).split(";") if a.strip())
    if authors:
        bib_lines.append("  author = {%s}," % bib_escape(authors))
    bib_lines.append("  title = {%s}," % bib_escape(p.get("title", "")))
    if p.get("journal"):
        bib_lines.append("  journal = {%s}," % bib_escape(p.get("journal")))
    if p.get("year"):
        bib_lines.append("  year = {%s}," % p.get("year"))
    if p.get("doi_status_normalized") == "REAL_DOI" and p.get("doi_value"):
        bib_lines.append("  doi = {%s}," % bib_escape(p.get("doi_value")))
    bib_lines.append("  note = {Landscape record %s; authorship status as recorded: %s},"
                     % (p["id"], bib_escape(p.get("authorship_status", ""))))
    bib_lines.append("}")
    bib_lines.append("")
os.makedirs(os.path.join(PUB, "downloads"), exist_ok=True)
with open(os.path.join(PUB, "downloads", "publications.bib"), "w", encoding="utf-8") as f:
    f.write("\n".join(bib_lines))

claims_export = [dict(c, evidence_status_audit_overlay=claim_status.get(c.get("id", ""), ""))
                 for c in files["claims"]]
write_csv("Site/public/downloads/sources.csv", files["sources"])
write_csv("Site/public/downloads/claims.csv", claims_export)
write_csv("Site/public/downloads/questions.csv", files["questions"])
write_csv("Site/public/downloads/publications.csv", files["pubs"])
write_csv("Site/public/downloads/faculty-field-links.csv", files["links"])
write_csv("Site/public/downloads/trends.csv", files["trends"])
dump_compact("Site/public/downloads/sources.json", files["sources"])
dump_compact("Site/public/downloads/claims.json", claims_export)
dump_compact("Site/public/downloads/questions.json", files["questions"])
dump_compact("Site/public/downloads/publications.json", files["pubs"])
dump_compact("Site/public/downloads/faculty-field-links.json", files["links"])
dump_compact("Site/public/downloads/trends.json", files["trends"])
dump_compact("Site/public/downloads/taxonomy.json", {
    "release": RELEASE_ID,
    "domains": files["domains"],
    "fields": files["fields"],
    "topics": files["topics"],
})

# --- Derived Markdown copies: quote front-matter scalars containing ': ' ---
# The corrected release source is never modified.
content_out = os.path.join(SITE, "src", "content", "fields")
os.makedirs(content_out, exist_ok=True)
fixed = 0
for p in glob.glob(os.path.join(fields_md_dir, "FLD-*.md")):
    text = open(p, encoding="utf-8").read()
    if not text.startswith("---"):
        continue
    end = text.find("\n---", 3)
    fm, body = text[4:end], text[end + 4:]
    out = []
    for line in fm.splitlines():
        m = re.match(r"^([A-Za-z_][\w_]*): (.*)$", line)
        if m and ": " in m.group(2) and not m.group(2).startswith(('"', "'", ">", "|")):
            out.append("%s: %s" % (m.group(1), json.dumps(m.group(2), ensure_ascii=False)))
            fixed += 1
        else:
            out.append(line)
    open(os.path.join(content_out, os.path.basename(p)), "w", encoding="utf-8").write(
        "---\n" + "\n".join(out) + "\n---" + body)

# Editorial support: collect the inline markers embedded in the release-derived
# field documents so the field page can present them in one expandable reference
# area instead of interrupting the narrative. Scientific text is not altered.
field_citations = {}
for p in glob.glob(os.path.join(content_out, "FLD-*.md")):
    text = open(p, encoding="utf-8").read()
    body = text[text.find("\n---", 3) + 4:] if text.startswith("---") else text
    ids = sorted(set(re.findall(r"\[(?:CLM|SRC|QST)-[A-Za-z0-9_-]+\]", body)))
    field_citations[os.path.basename(p)[:-3]] = [i.strip("[]") for i in ids]
dump("Site/src/data/field_citations.json", field_citations)

manifest = {
    "generated": datetime.date.today().isoformat(),
    "release_id": RELEASE_ID,
    "release_manifest_sha256": meta["release_manifest_sha256"],
    "files": [],
}
derived = ([x for x in glob.glob(os.path.join(SITE, "src", "data", "*.json"))
            if not x.endswith("website-data-manifest.json")]
           + glob.glob(os.path.join(content_out, "*.md"))
           + [os.path.join(PUB, "search-index.json"),
              os.path.join(PUB, "discovery-index.json")]
           + glob.glob(os.path.join(PUB, "search-index", "*.json"))
           + glob.glob(os.path.join(PUB, "evidence-data", "*.json"))
           + glob.glob(os.path.join(PUB, "downloads", "*")))
for p in derived:
    manifest["files"].append({
        "path": os.path.relpath(p, ROOT).replace("\\", "/"),
        "sha256": sha256(p),
        "records": (len(index) if p.endswith("search-index.json") else
                    discovery["node_count"] if p.endswith("discovery-index.json") else None),
    })
dump("Site/src/data/website-data-manifest.json", manifest)
print("release:", RELEASE_ID, "| release files verified:", len(release_manifest["files"]))
print("site data files:", len(files) + 2, "| search entries:", len(index),
      "| discovery nodes:", discovery["node_count"], "| discovery edges:", discovery["edge_count"],
      "| skipped edges:", discovery["skipped_edges"],
      "| derived markdown:", len(glob.glob(os.path.join(content_out, "*.md"))),
      "| quoted scalars:", fixed)
print("claim-source links:", pairs, "| tier counts:", dict(tier_counts))
