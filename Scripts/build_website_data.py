"""Generate Site/src/data and Site/public/search-index.json from the active release.

Stage 6 / Build Mode. This is the ONLY website data generator.

Authority policy
----------------
The sole authoritative current-data source is the active release named by
Site/src/data/meta.json (resolved fail-closed via
release_counts.resolve_active_release, Iteration 107):
    Data/Releases/<release_id>/
The uncorrected Phase 3 freeze under Data/ and the field documents under
Global_Research_Taxonomy/ are NOT read by this script. They remain untouched.

Before writing anything, every file listed in the release RELEASE_MANIFEST.json is
verified against its SHA-256. The build aborts on any mismatch, so no stale or
mixed-release data can enter the website.

Run: python Scripts/build_website_data.py
"""
import json, os, re, glob, datetime, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "Site")
OUT = os.path.join(SITE, "src", "data")
PUB = os.path.join(SITE, "public")
# Iteration 107 (Step 4): active release resolved from authoritative
# Site/src/data/meta.json via the validators' shared helper
# (release_counts.resolve_active_release) -- never hard-coded, and
# missing/malformed/conflicting metadata fails closed here, before
# anything is read through the checksum gate or written (no fallback).
from release_counts import resolve_active_release
try:
    RELEASE_ID = resolve_active_release(ROOT)
except ValueError as exc:
    raise SystemExit("FAIL CLOSED: cannot resolve active release: %s" % (exc,))
RELEASE = os.path.join(ROOT, "Data", "Releases", RELEASE_ID)


# Iteration 62: IO + release verification extracted to builder_io.ReleaseIO
# (behaviour-identical; aliases keep every existing call site unchanged).
from builder_io import ReleaseIO

_io = ReleaseIO(ROOT, RELEASE)
sha256, load, loadl, dump, dump_compact = _io.sha256, _io.load, _io.loadl, _io.dump, _io.dump_compact

# Iteration 62: pure text helpers extracted to builder_text (verbatim segments).
from builder_text import (
    _public_body, _public_text, _sanitise_fields, _sanitise_strings, _sanitise_keys, _sanitise_fields_batch, _basis_words, clean, capids, short, _vocab_aliases, _edu_search_text, _md_section, _expand_shorthand_ids, _beginner_summary, _detail_text, _subfield_scope, write_csv, bib_escape, _gloss_text,
)

release_manifest = _io.verify_release(RELEASE_ID)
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
    "crossinst": load("faculty/cross_institution_comparison.json"),
    "summary": load("faculty/mapping_summary.json"),
    "pubs": load("publications/publications.json"),
    "publinks": load("publications/publication_links.json"),
    "trends": load("trends/trend_signals.json"),
    "crosswalk": load("registry/source_crosswalk.json"),
    "issues": load("CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json"),
    # New, release-1.2-only structured-status inputs (never hard-coded).
    "doi_status": load("derived/doi_status_summary.json"),
}
# Iteration 37 transfer qualification (AUD34-05): publications whose faculty
# attribution is UNVERIFIED_ATTRIBUTION carry a sanitised public research-topic
# note in the derived website view, so displayed/downloaded data never implies
# confirmed involvement. The release record itself is unchanged.
for _p in files["pubs"]:
    if _p.get("attribution_status") == "UNVERIFIED_ATTRIBUTION":
        _p["research_topic_source"] = ("Attribution unverified: the publisher author list does not include "
            "the recorded faculty member; retained for bibliographic completeness and not counted as a "
            "publication of that faculty member. See the attribution status on the publication page.")

# --- Public provenance hygiene (Iteration 39, AUD38-01/AUD38-02) ---
# The release copy above is byte-identical to the authoritative internal
# release and is never modified. Note text shown on the public site and in
# downloads is derived here: internal workflow tags (iteration numbers,
# correction-registry IDs such as CORR-####, audit-finding IDs, project
# phase labels, internal stage labels) are removed or replaced with concise
# user-facing wording, while the scientific substance -- what was checked,
# what was corrected, dates, statuses and limitations -- is preserved. No
# status, count, ID used for linking, or DOI field is altered by this block,
# except that a Crossref DOI-work URL attached to a publication without a
# verified DOI (a dead verification link) is cleared in this derived view.
_sanitise_fields(files["pubs"], ["attribution_note", "authorship_note",
                                 "notes_source", "research_topic_source"])
_sanitise_fields(files["publinks"], ["attribution_note", "audit_note"])
_sanitise_fields(files["claims"], ["notes"])
# Iteration 143 (F-05): public-output provenance hygiene. Internal Persian
# triage labels and workflow notes in derived faculty ranks and publication
# research-topic notes are stripped for the English public site; canonical
# release files remain untouched and every citation/DOI/status is preserved.
_F05_PERSIAN = re.compile(r"[\u0600-\u06FF\u0670-\u06FF\u061B\u061F]")
_F05_TAG = re.compile(r"\[(?:Confirmed|Supported|Unverified)\]", re.I)


def _f05_public_topic(text):
    if not text:
        return ''
    s = _F05_TAG.sub(' ', str(text))
    out = []
    for seg in re.split(r"[.;—–|]+", s):
        seg = _F05_PERSIAN.sub(' ', seg)
        seg = re.sub(r"\b(?:U-[A-Z]+-\d+|Confirmed|Supported|Source wording|reproduced untranslated)\b", ' ', seg, flags=re.I)
        seg = re.sub(r"\s+", ' ', seg).strip()
        seg = re.sub(r"^[\s/\-+,:;()]+", '', seg).strip(' ,:-')
        if re.search(r"[A-Za-z]{3}", seg):
            out.append(seg)
    seen, res = set(), []
    for seg in out:
        if seg.lower() not in seen:
            seen.add(seg.lower())
            res.append(seg)
    return '; '.join(res)


for _p in files["pubs"]:
    if isinstance(_p.get("research_topic_source"), str) and _F05_PERSIAN.search(_p["research_topic_source"]):
        _p["research_topic_source"] = _f05_public_topic(_p["research_topic_source"])
for _f in files["faculty"]:
    _r = _f.get("rank")
    if isinstance(_r, str) and _F05_PERSIAN.search(_r):
        _clean = _F05_PERSIAN.split(_r)[0].strip(' (;،,:-')
        if _clean:
            _f["rank"] = _clean
# Iteration 71 (AUTH-DEDUP-A) superseded-publication exclusion:
# extracted to builder_derived (Iteration 81 prototype, behaviour-identical).
from builder_derived import exclude_superseded_publications
_SUPERSEDED_PUB_IDS = exclude_superseded_publications(files)

# Iteration 73 (FAC-C1) derived display confidence: extracted to
# builder_derived (Iteration 81 prototype, behaviour-identical).
from builder_derived import apply_display_confidence
apply_display_confidence(files)

# Iteration 79 (I78-F02): derived process->field navigation for the
# /processes/ index. Two recorded bases only: relation-table edges
# (implemented_as/related_to targeting the process) and field-document
# mentions (PRC IDs named in release field documents). No relationship is
# invented; release vocabulary records are unchanged (these derived keys
# exist only in this website payload).
_prc_relation_fields = collections.defaultdict(list)
for _r in files["relations"]:
    if str(_r.get("to_id", "")).startswith("PRC-") and str(_r.get("from_id", "")).startswith("FLD-"):
        if _r["from_id"] not in _prc_relation_fields[_r["to_id"]]:
            _prc_relation_fields[_r["to_id"]].append(_r["from_id"])
_prc_mention_fields = collections.defaultdict(list)
for _md in sorted(glob.glob(os.path.join(fields_md_dir, "FLD-*.md"))):
    _fid = os.path.splitext(os.path.basename(_md))[0]
    _text = open(_md, encoding="utf-8").read()
    for _pid in set(re.findall(r"\bPRC-\d{3}\b", _text)):
        _prc_mention_fields[_pid].append(_fid)
for _p in files["vocab"].get("processes", []):
    _p["relation_fields"] = sorted(_prc_relation_fields.get(_p["id"], []))
    _p["mention_fields"] = sorted(_prc_mention_fields.get(_p["id"], []))


_sanitise_fields_batch(files["claims"], ["statement", "locator"])
_sanitise_fields_batch(files["topics"], ["description"])
_sanitise_fields(files["sources"], ["notes", "locator"])
_sanitise_fields(files["relations"], ["notes"])
_sanitise_fields(files["trends"], ["stage53_correction_note", "assessment",
                                   "evidence_note"])
# Iteration 44 (R-04): four trend evidence notes carried citation-replacement
# history as a second segment. Replaced with the present-tense limitation
# each segment was qualifying (exact per-record replacements; the trend
# records, sources and classifications are unchanged).
_trend_note_fixes = {
    "TRD-0007": "Review and standards-scope evidence only.",
    "TRD-0009": "Standards/practice evidence; not a global adoption measure.",
    "TRD-0015": ("Agency and review evidence; no global capacity share "
                 "asserted. No cited deployment evidence is presented."),
    "TRD-0016": ("Contradictory percentages retained; no single global rate "
                 "given. The percentage disagreement is registered "
                 "separately in ISS-0001 and is not used to support this "
                 "signal."),
}
for _t in files["trends"]:
    if _t.get("id") in _trend_note_fixes:
        _t["evidence_note"] = _trend_note_fixes[_t["id"]]
_sanitise_fields(files["links"], ["rationale", "unresolved",
                                  "primary_evidence_review", "audit_note"])
# Iteration 50: evidence_basis strings carry machine tokens
# ("PUB-0005:AUTHORSHIP_VERIFIED/PLACEHOLDER_DOI_CONFIRMED · RETAIN_PRIMARY")
# in the derived copy; render them in words (same recorded facts).
for _l in files["links"]:
    _b = _l.get("evidence_basis")
    if isinstance(_b, str) and _b:
        _l["evidence_basis"] = _basis_words(_b)
# The faculty records carry nested copies of the same basis strings
# (primary/secondary/occasional field entries); apply the same words.
for _f in files["faculty"]:
    for _key in ("primary_fields", "secondary_fields", "occasional_fields"):
        for _entry in _f.get(_key) or []:
            if isinstance(_entry, dict):
                _b = _entry.get("evidence_basis")
                if isinstance(_b, str) and _b:
                    _entry["evidence_basis"] = _basis_words(_b)
files["faculty"] = _sanitise_keys(files["faculty"],
                                  {"rationale", "unresolved", "identity_status",
                                   "evidence_limitations_source", "status",
                                   "primary_evidence_review", "audit_note"})
for _f in files["faculty"]:
    _f["parent_profile_reference"] = ""
# Iteration 41 (AUD40-02): derive publication coverage from the verified
# (active) publication links -- the same basis publication_count already
# uses -- so a faculty member whose candidate publications are all
# unverified is not classified as publication-backed. This is a general
# derivation rule, not a per-record exception; it changes no count that
# was already consistent (verified against the release records).
_verified_pubs = collections.defaultdict(set)
_unverified_link_faculty = set()
for _l in files["publinks"]:
    if (_l.get("exclude_from_active_statistics")
            or _l.get("association_type") == "UNVERIFIED_ATTRIBUTION"
            or _l.get("verified_attribution") is False):
        _unverified_link_faculty.add(_l.get("faculty_id"))
    else:
        _verified_pubs[_l.get("faculty_id")].add(_l.get("publication_id"))
for _f in files["faculty"]:
    _count = len(_verified_pubs.get(_f.get("id"), ()))
    _f["publication_count"] = _count
    _f["coverage_status"] = ("PUBLICATION_BACKED" if _count
                             else "NO_PUBLICATION_RECORD")
    if _count == 0 and _f.get("id") in _unverified_link_faculty:
        # identity_status is identity-verification provenance and is not
        # rendered; drop only a trailing paper-match clause when every
        # candidate link was adjudicated unverified, so the derived record
        # cannot contradict that adjudication. The identity verification
        # itself (institution/e-mail check) is preserved.
        _ident = str(_f.get("identity_status") or "")
        _parts = _ident.rsplit(";", 1)
        if len(_parts) == 2 and "match source profile" in _parts[1]:
            _f["identity_status"] = _parts[0].strip()
for _k in ("crossinst", "crosswalk", "issues"):
    files[_k] = _sanitise_strings(files[_k])
# Iteration 44 (R-02): the gap-record count in ISS-0011's affected-entity
# label is generated from the sanitised claim records (15 sourceless
# claims in Release 1.11), never hard-coded.
_no_source_n = sum(1 for _c in files["claims"] if not _c.get("source_ids"))
for _i in files["issues"]:
    if isinstance(_i.get("affected_entity"), str):
        _i["affected_entity"] = re.sub(
            r"\b16 claim records\b", "%d claim records" % _no_source_n,
            _i["affected_entity"])
    # Iteration 44 (R-04): pipeline-incident wording inside the retained
    # provenance-log entries is stated without script names or file paths;
    # the incident substance (markers normalised / topics restored) stays.
    if _i.get("id") == "ISS-0016" and _i.get("affected_entity") == "Data/taxonomy/topics_PI.json":
        _i["affected_entity"] = "PI topics and questions register"
    for _f in ("conflicting_claims_or_records", "resolution", "limitation"):
        if isinstance(_i.get(_f), str):
            _i[_f] = re.sub(r"\bSixteen claim records\b",
                            "%d claim records" % _no_source_n, _i[_f])
            _i[_f] = _i[_f].replace(
                "Normalized to one [CLM-XX#####] marker each; 0 non-standard markers remain.",
                "Claim markers normalised to one standard form each; no non-standard markers remain.")
            _i[_f] = _i[_f].replace(
                "Check output of Scripts/normalize_claim_markers.py.",
                "Marker normalisation verified on the full register.")
# AUD38-02: a Crossref DOI-work URL on a record without a verified DOI is a
# dead verification link (the recorded DOI does not resolve). Clear it in
# the derived view only; title-search query URLs are unaffected.
for _p in files["pubs"]:
    if (_p.get("doi_status_normalized") != "REAL_DOI"
            and re.match(r"https://api\.crossref\.org/works/10\.",
                         _p.get("authorship_source_url") or "")):
        _p["authorship_source_url"] = ""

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
        ("Derived website view: count of canonical %s faculty_field_links " % RELEASE_ID)
        + "records of any tier whose faculty belongs to this institution."
    )
files["institution"] = institution_view

# Backward-compatible derived alias for the coverage definition label. The
# canonical release key is fields_without_any_mapping; the website historically
# read fields_with_no_valid_mapping. Both now resolve to the same canonical list.
summary_view = json.loads(json.dumps(files["summary"]))
summary_view["fields_with_no_valid_mapping"] = summary_view.get(
    "fields_without_any_mapping", [])
if isinstance(summary_view.get("note"), str):
    summary_view["note"] = _public_text(summary_view["note"])
files["summary"] = summary_view

for k, v in files.items():
    # Iteration 118 (A-01): crosswalk is loaded and sanitised above for
    # internal parent-source resolution only; its dumped copy had no
    # consumer, so it is no longer written to Site/src/data.
    if k == "crosswalk":
        continue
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
semantics["note"] = (("Copied from %s/AUDIT_OVERLAY.json. claim_audit_status is " % RELEASE_ID)
                     + "normalised to the canonical audit_status code; the full records remain in "
                     + "claim_audit_status_raw. No status is upgraded, merged or hidden.")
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
             + ("%s. Most source checks are metadata-level (publisher page, " % RELEASE_ID)
             + "Crossref, index); only a small minority record full-text or abstract checks."),
}
semantics["trend_classification_counts"] = dict(collections.Counter(
    (semantics.get("trend_classification") or {}).values()))
# Public provenance hygiene (Iteration 39): status-meaning explanations and
# audit findings are displayed on claim/evidence pages; apply the same
# note sanitisation as the record fields above. Status codes and counts
# (computed from the raw values just above) are unchanged.
semantics["status_semantics"] = {
    _k: _public_text(_v) for _k, _v in (semantics.get("status_semantics") or {}).items()
}
semantics["claim_audit_status_raw"] = _sanitise_strings(semantics.get("claim_audit_status_raw"))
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
    "data_source": "Data/Releases/" + RELEASE_ID + "/",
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
    "note": (("All counts are recomputed from %s canonical records; they are " % RELEASE_ID)
             + "descriptive, not measures of scientific importance."),
}
dump("Site/src/data/meta.json", meta)

# --- Research search index: one compact entry per discoverable record ---
# Deterministic and release-only. Human-readable titles never begin with an
# internal ID; IDs remain in `id` for exact-ID lookup and as relation targets.
# No placeholder DOI value is ever written into the index.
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
# Iteration 99 (I95B-02): links to superseded-duplicate publications
# (AUTH-DEDUP-A; PUB-0166 superseded_by PUB-0165, retained in the release
# for provenance) are excluded here as builder_derived intends. The one
# such release link carries no exclude_from_active_statistics flag, so
# without this it entered pubs_by_faculty and the discovery builder
# silently skipped its 9 edges (no PUB-0166 page exists by design).
# Canonical release records are unchanged; permanent cleanup of the
# release link register belongs to a future governed content amendment.
active_publinks = [l for l in files["publinks"]
                   if not l.get("exclude_from_active_statistics")
                   and l.get("association_type") != "UNVERIFIED_ATTRIBUTION"
                   and l.get("publication_id") not in _SUPERSEDED_PUB_IDS]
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
    # Iteration 96 (I95-F06): fields_by_related feeds "fields using this
    # method/technology" surfaces (search context, discovery reverse edges,
    # compare registering fields). Only typed uses_method /
    # employs_technology relations count as using; related_to edges that
    # happen to target a method/technology record (e.g. validation-data
    # provision) must not be presented as usage.
    if r["from_id"].startswith("FLD-") and r.get("relation") in ("uses_method", "employs_technology"):
        fields_by_related[r["to_id"]].append(r["from_id"])

linked_field_ids = {
    fid: capids([l["field_id"] for l in links_by_faculty[fid]])
    for fid in faculty_by_id
}


def domains_of(fids, extra=()):
    return capids([field_domains[f] for f in fids if f in field_domains] + list(extra), 9)


def ctx_of(fids, extra_domains=()):
    """Hierarchy context names (parent field/domain names) for search
    scoring only. These are the canonical placement names already
    recorded for the record; no new relationship is asserted."""
    fid_names = [field_names[f] for f in fids if f in field_names]
    dom_names = [domain_name[d] for d in extra_domains if d in domain_name]
    return clean(" ".join(fid_names + dom_names))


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
    # Iteration 46 (A46-02): PSRC-* parent-register IDs have no public
    # source pages and must never enter public search relationships
    # (the search UI would render /sources/PSRC-.../ 404 links). They are
    # filtered here, at the single index-construction helper, so every
    # record type is protected; SRC-* source relations are untouched.
    out = {}
    for k, v in kwargs.items():
        if k == "sources" and v:
            v = [x for x in v if not str(x).startswith("PSRC-")]
        if v:
            out[k] = capids(v)
    return out


def href_for(t, ident):
    if t == "domain":
        return "taxonomy/#" + ident
    if t == "application":
        return "applications/#" + ident
    if t == "process":
        return "processes/#" + ident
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
    body = clean(_public_body(open(os.path.join(fields_md_dir, fid + ".md"), encoding="utf-8").read())) if os.path.exists(os.path.join(fields_md_dir, fid + ".md")) else ""
    sub_names = [s.get("name", "") for s in f.get("indicative_subfields", [])]
    faculty_ids = capids([l["faculty_id"] for l in links_by_field[fid]])
    pub_ids = capids([pid for fac in faculty_ids for pid in pubs_by_faculty[fac]], 6)
    related = [x for x in relations_by_from[fid]
               if x.startswith(("FLD-", "MTH-", "TEC-", "TOP-"))]
    index.append({"id": fid, "type": "field", "title": f.get("name", fid),
                  "sub": short(f.get("scope_design", "")),
                  "text": clean(" ".join([f.get("scope_design", "")] + sub_names + [body]), 900),
                  "ctx": ctx_of([], [f.get("domain_id", "")]),
                  "href": href_for("field", fid), "domains": [f.get("domain_id", "")],
                  "doc_status": statuses.get(fid, "UNKNOWN"),
                  "rels": rels(fields=related, subfields=[s.get("id") for s in f.get("indicative_subfields", [])],
                               processes=capids([x for x in relations_by_from[fid] if x.startswith("PRC-")]),
                               faculty=faculty_ids, publications=pub_ids,
                               topics=[t["id"] for t in topics_by_field[fid]],
                               trends=[t["id"] for t in trends_by_field[fid]],
                               claims=[c["id"] for c in claims_by_target[fid]])})

# Iteration 152/153 (F-09): subfields consolidated into their parent field's
# Section C (183, I150/I151) plus approved Retire candidates (12, I150 v2).
# Single authoritative registry: drives search exclusion below, the F10 route
# remap, the generated subfield_migration.json (templates, linkify plugin and
# Astro redirects all read it), and nothing else. Pages/routes for these IDs
# are retired by the Astro layer (getStaticPaths filter + static redirects),
# never by deleting canonical records.
_F09_CONSOLIDATED = frozenset({
    "SUB-BI-01-01", "SUB-BI-01-02", "SUB-BI-01-03", "SUB-BI-01-04", "SUB-BI-02-01", "SUB-BI-02-02",
    "SUB-BI-02-03", "SUB-BI-02-04", "SUB-BI-03-01", "SUB-BI-03-02", "SUB-BI-03-03", "SUB-BI-03-04",
    "SUB-BI-04-01", "SUB-BI-04-02", "SUB-BI-04-03", "SUB-BI-04-04", "SUB-BI-05-01", "SUB-BI-05-02",
    "SUB-BI-05-03", "SUB-BI-05-04", "SUB-BI-05-05", "SUB-BI-06-01", "SUB-BI-06-02", "SUB-BI-06-03",
    "SUB-BI-06-04", "SUB-BI-06-05", "SUB-BI-07-01", "SUB-BI-07-02", "SUB-BI-07-03", "SUB-BI-07-04",
    "SUB-BI-07-05", "SUB-EM-01-02", "SUB-EM-01-04", "SUB-EM-01-05", "SUB-EM-02-01", "SUB-EM-02-04",
    "SUB-EM-05-02", "SUB-EM-05-04", "SUB-EN-01-01", "SUB-EN-01-02", "SUB-EN-01-03", "SUB-EN-01-04",
    "SUB-EN-01-05", "SUB-EN-02-01", "SUB-EN-02-02", "SUB-EN-02-03", "SUB-EN-02-04", "SUB-EN-02-05",
    "SUB-EN-03-01", "SUB-EN-03-02", "SUB-EN-03-03", "SUB-EN-03-04", "SUB-EN-04-01", "SUB-EN-04-02",
    "SUB-EN-05-01", "SUB-EN-05-02", "SUB-EN-05-03", "SUB-EN-06-01", "SUB-EN-06-04", "SUB-EN-07-03",
    "SUB-EN-07-04", "SUB-EN-07-05", "SUB-EN-08-03", "SUB-EN-08-04", "SUB-EN-09-02", "SUB-EN-09-03",
    "SUB-PI-01-01", "SUB-PI-01-02", "SUB-PI-01-04", "SUB-PI-02-01", "SUB-PI-02-02", "SUB-PI-02-03",
    "SUB-PI-02-04", "SUB-PI-02-05", "SUB-PI-03-02", "SUB-PI-03-03", "SUB-PI-04-01", "SUB-PI-04-02",
    "SUB-PI-04-03", "SUB-PI-04-04", "SUB-PI-04-05", "SUB-PI-05-01", "SUB-PI-05-02", "SUB-PI-05-03",
    "SUB-PI-06-01", "SUB-PI-06-02", "SUB-PI-06-03", "SUB-PI-06-04", "SUB-PI-07-01", "SUB-PI-07-02",
    "SUB-PI-07-03", "SUB-PI-08-01", "SUB-PI-08-02", "SUB-PS-01-01", "SUB-PS-01-02", "SUB-PS-02-01",
    "SUB-PS-02-03", "SUB-PS-02-04", "SUB-PS-03-04", "SUB-PS-03-05", "SUB-PS-04-02", "SUB-PS-04-03",
    "SUB-PS-05-01", "SUB-PS-05-03", "SUB-PS-05-04", "SUB-PS-06-01", "SUB-PS-06-02", "SUB-PS-07-03",
    "SUB-RE-01-01", "SUB-RE-01-02", "SUB-RE-01-03", "SUB-RE-01-05", "SUB-RE-02-01", "SUB-RE-02-02",
    "SUB-RE-02-03", "SUB-RE-02-04", "SUB-RE-03-01", "SUB-RE-03-02", "SUB-RE-03-03", "SUB-RE-04-01",
    "SUB-RE-04-02", "SUB-RE-04-03", "SUB-RE-05-01", "SUB-RE-05-02", "SUB-RE-05-03", "SUB-RE-05-04",
    "SUB-RE-06-01", "SUB-RE-06-04", "SUB-RE-07-01", "SUB-RE-07-02", "SUB-RE-07-03", "SUB-SE-01-01",
    "SUB-SE-01-03", "SUB-SE-01-04", "SUB-SE-01-05", "SUB-SE-02-01", "SUB-SE-02-02", "SUB-SE-02-03",
    "SUB-SE-02-04", "SUB-SE-03-01", "SUB-SE-03-02", "SUB-SE-03-03", "SUB-SE-03-04", "SUB-SE-04-01",
    "SUB-SE-04-02", "SUB-SE-04-03", "SUB-SE-04-04", "SUB-SE-05-01", "SUB-SE-05-02", "SUB-SE-05-03",
    "SUB-SE-05-05", "SUB-SE-06-01", "SUB-SE-06-02", "SUB-SE-06-03", "SUB-SE-06-04", "SUB-SE-06-05",
    "SUB-SE-07-01", "SUB-SE-07-02", "SUB-SE-07-03", "SUB-SE-07-04", "SUB-SE-07-05", "SUB-SE-08-01",
    "SUB-SE-08-02", "SUB-SE-08-03", "SUB-SE-08-04", "SUB-SE-08-05", "SUB-SE-09-01", "SUB-SE-09-02",
    "SUB-SE-09-03", "SUB-TF-01-01", "SUB-TF-01-02", "SUB-TF-01-04", "SUB-TF-01-05", "SUB-TF-01-07",
    "SUB-TF-02-01", "SUB-TF-02-02", "SUB-TF-02-03", "SUB-TF-02-04", "SUB-TF-04-01", "SUB-TF-05-02",
    "SUB-TF-05-03", "SUB-TF-06-03", "SUB-TF-06-05",
})
_F09_RETIRED = frozenset({
    "SUB-EM-03-02", "SUB-EM-04-01", "SUB-EM-04-04", "SUB-EM-06-04", "SUB-SE-01-02", "SUB-SE-05-04",
    "SUB-SE-07-06", "SUB-SE-09-04", "SUB-TF-01-03", "SUB-TF-01-06", "SUB-TF-02-05", "SUB-TF-03-01",
})
_F09_MIGRATED = _F09_CONSOLIDATED | _F09_RETIRED
assert len(_F09_CONSOLIDATED) == 183 and len(_F09_RETIRED) == 12 and len(_F09_MIGRATED) == 195

for f in files["fields"]:
    for s in f.get("indicative_subfields", []):
        sid = s.get("id")
        if not sid or sid in _F09_MIGRATED:
            continue
        index.append({"id": sid, "type": "subfield", "title": s.get("name", sid),
                      "sub": "Subfield of " + field_names.get(f["id"], f["id"]),
                      "text": clean(s.get("name", "") + " " + field_names.get(f["id"], "")),
                      "ctx": ctx_of([f["id"]], [f.get("domain_id", "")]),
                      "href": href_for("subfield", sid), "domains": [f.get("domain_id", "")],
                      "rels": rels(fields=[f["id"]])})

for t in files["topics"]:
    fid = t.get("field_id", "")
    index.append({"id": t["id"], "type": "topic", "title": t.get("name", t["id"]),
                  "sub": short(t.get("description", "")),
                  "text": clean(" ".join([t.get("description", ""), field_names.get(fid, "")])),
                  "ctx": ctx_of([fid], domains_of([fid])),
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
                  "ctx": clean(" ".join([topic_by_id.get(tid, {}).get("name", ""),
                                         field_names.get(fid, ""),
                                         domain_name.get(field_domains.get(fid, ""), "")])),
                  "href": href_for("question", q["id"]), "domains": domains_of([fid]),
                  "fields": [fid] if fid else [], "status": q.get("status", ""),
                  "rels": rels(topics=[tid], sources=q.get("source_ids") or [])})

for f in files["faculty"]:
    fid = f["id"]
    fids = linked_field_ids[fid]
    source_ids = capids([sid for a in f.get("primary_fields", []) + f.get("secondary_fields", [])
                         + f.get("occasional_fields", []) for sid in (a.get("source_ids") or [])])
    # Iteration 79 (I78-F01): student-facing search uses the derived
    # display confidence (same rule as researcher pages and the faculty
    # index filter); canonical confidence stays in the payload/downloads.
    confidences = capids([str(a.get("display_confidence", "") or a.get("confidence", "")).upper() for a in
                          f.get("primary_fields", []) + f.get("secondary_fields", [])
                          + f.get("occasional_fields", []) if (a.get("display_confidence") or a.get("confidence"))])
    index.append({"id": fid, "type": "faculty", "title": f.get("name", fid),
                  "sub": short(" · ".join([f.get("rank", ""), f.get("department", "")])),
                  "text": clean(" ".join([f.get("university", ""), f.get("rank", ""),
                                          f.get("department", "")] + [field_names[x] for x in fids])),
                  "ctx": ctx_of(fids, domains_of(fids)),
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
                  "ctx": ctx_of(fids, domains_of(fids)),
                  "href": href_for("publication", pid), "domains": domains_of(fids),
                  "unis": capids([university_by_faculty[f] for f in facs]),
                  "authorship": p.get("authorship_status", ""),
                  "doi": p.get("doi_status_normalized", ""),
                  "rels": rels(faculty=facs, fields=fids)})

# Iteration 37: Educational Layer 1.2 public package (display fields only).
# When present, its explanation text enriches the existing method/technology
# search records (no new record types for entries, no definition invented);
# guide bodies become searchable 'guide' records. Absent package = old index.
_edu_path = os.path.join(OUT, "educational-layer-1.2.json")
try:
    with open(_edu_path, encoding="utf-8") as _fh:
        edu_pkg = json.load(_fh)
except FileNotFoundError:
    # Absent package = old index without educational enrichment
    # (documented behaviour). A present-but-corrupt file must fail
    # loudly instead of silently degrading the search index (I84).
    edu_pkg = None
edu_by_id = {e["id"]: e for e in (edu_pkg or {}).get("entries", [])}


for m in files["vocab"].get("methods", []):
    fid_list = capids(fields_by_related[m["id"]])
    edu = edu_by_id.get(m["id"]) if edu_by_id else None
    # Iteration 61 (AUD60-09): student-facing sublabels carry no internal
    # layer tags; an unclassified kind ("other") is omitted rather than
    # shown as a meaningless bucket.
    sub = "Research method" + ((" · " + str(m.get("kind"))) if m.get("kind") and m.get("kind") != "other" else "")
    if edu:
        sub += " · Has a draft explanation" if edu.get("education_status") == "fragment_draft" else " · Has an educational explanation"
    base_text = clean(m.get("definition", "") or m.get("name", ""))
    index.append({"id": m["id"], "type": "method", "title": m.get("name", m["id"]),
                  "sub": sub,
                  "text": clean(base_text + " " + _edu_search_text(edu), 1400),
                  "aliases": _vocab_aliases(m),
                  "ctx": ctx_of(fid_list, domains_of(fid_list)),
                  "href": href_for("method", m["id"]), "domains": domains_of(fid_list),
                  "rels": rels(fields=fid_list)})

for m in files["vocab"].get("technologies", []):
    fid_list = capids(fields_by_related[m["id"]])
    edu = edu_by_id.get(m["id"]) if edu_by_id else None
    sub = "Engineering technology"
    if edu:
        sub += " · Has an educational explanation"
    base_text = clean(m.get("description", "") or m.get("name", ""))
    index.append({"id": m["id"], "type": "technology", "title": m.get("name", m["id"]),
                  "sub": sub,
                  "text": clean(base_text + " " + _edu_search_text(edu), 1400),
                  "aliases": _vocab_aliases(m),
                  "ctx": ctx_of(fid_list, domains_of(fid_list)),
                  "href": href_for("technology", m["id"]), "domains": domains_of(fid_list),
                  "rels": rels(fields=fid_list)})

# Iteration 51: application vocabulary entries (name-only canonical
# records, no detail pages) become searchable records anchored on the
# /applications/ browse page. Title/text use the recorded name only;
# no description or field relationship is invented for them.
for a in files["vocab"].get("applications", []):
    # Iteration 58 (AUD57-01): recorded serves_application fields give the
    # application record a genuine next step (field pathways on the
    # Search card + domains), replacing the search->anchor->search loop.
    # No relationship is invented: only relation-table edges are used.
    _app_fields = [r["from_id"] for r in files["relations"]
                   if r.get("relation") == "serves_application" and r.get("to_id") == a["id"]]
    _app_rec = {"id": a["id"], "type": "application", "title": a.get("name", a["id"]),
                "sub": "Application area",
                "text": clean(a.get("name", "")),
                "href": href_for("application", a["id"])}
    if _app_fields:
        _app_rec["domains"] = domains_of(_app_fields)
        _app_rec["rels"] = rels(fields=_app_fields)
    index.append(_app_rec)

# Iteration 79 (I78-F02): process vocabulary entries become searchable
# records anchored on the /processes/ index (same pattern as
# applications). Text uses the recorded name + definition only; field
# relationships come from the relation table (implemented_as /
# related_to edges, via the derived relation_fields payload keys).
for _p in files["vocab"].get("processes", []):
    _proc_fields = [f for f in (_p.get("relation_fields") or []) if f in field_names]
    _mention_names = [field_names[f] for f in (_p.get("mention_fields") or []) if f in field_names]
    _proc_rec = {"id": _p["id"], "type": "process", "title": _p.get("name", _p["id"]),
                 "sub": "Industrial process",
                 "text": clean(" ".join([_p.get("name", ""), _p.get("definition", "")] + _mention_names), 900),
                 "ctx": ctx_of(_proc_fields, domains_of(_proc_fields)),
                 "href": href_for("process", _p["id"]),
                 "rels": rels(fields=_proc_fields, sources=_p.get("source_ids") or [])}
    if _proc_fields:
        _proc_rec["domains"] = domains_of(_proc_fields)
    index.append(_proc_rec)

if edu_pkg:
    _guide_type_label = {"worked_example": "Worked example (illustrative values)",
                         "comparison": "Method comparison", "pathway": "Concept pathway"}
    _guides_dir = os.path.join(SITE, "src", "content", "guides")
    for g in edu_pkg.get("guides", []):
        gpath = os.path.join(_guides_dir, g["slug"] + ".md")
        body = ""
        if os.path.exists(gpath):
            raw = open(gpath, encoding="utf-8").read()
            body = raw[raw.find("\n---", 3) + 4:] if raw.startswith("---") else raw
        gfids = []
        for rid in g.get("related_ids", []):
            if rid.startswith("FLD-"):
                gfids.append(rid)
            else:
                gfids.extend(fields_by_related.get(rid, []))
        index.append({"id": g["slug"], "type": "guide", "title": g.get("title", g["slug"]),
                      "sub": _guide_type_label.get(g.get("type"), "Guide"),
                      "text": clean((g.get("correction_note") or "") + " " + body, 1400),
                      "ctx": ctx_of(capids(gfids), domains_of(capids(gfids))),
                      "href": href_for("guide", g["slug"]), "domains": domains_of(capids(gfids)),
                      "rels": rels(fields=capids(gfids))})

for t in files["trends"]:
    tid = t["id"]
    fids = capids(t.get("field_ids") or [])
    index.append({"id": tid, "type": "trend", "title": t.get("title", tid),
                  "sub": short(str(t.get("dimension", "")) + " · " + str(t.get("maturity_label", ""))),
                  "text": clean(" ".join([t.get("assessment", ""), t.get("evidence_note", "")])),
                  "ctx": ctx_of(fids, domains_of(fids, [t.get("domain_id", "")])),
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
                  "ctx": ctx_of([fid] if fid else [], domains_of([fid])),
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
                  "ctx": ctx_of(fids, domains_of(fids)),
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
                     "publication", "trend", "claim", "source", "method", "technology", "application", "process", "guide"]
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
# Iteration 99 (I95B-06): full (untruncated) field scope text, carried
# only where the node's display sub was shortened, so the trail can
# expose the complete label (title attribute) alongside the short form.
_field_scope_full = {f["id"]: " ".join(str(f.get("scope_design") or "").split())
                     for f in files["fields"]}
for x in index:
    if x["type"] == "guide":
        continue  # Iteration 24 guides are searchable pages, not discovery-graph nodes
    discovery_nodes[x["id"]] = {
        "id": x["id"], "type": x["type"], "title": x.get("title", ""),
        "sub": x.get("sub", ""), "href": href_for(x["type"], x["id"]),
        "domains": x.get("domains", []),
        "status": x.get("evidence") or x.get("doc_status") or "",
        "authorship": x.get("authorship", ""), "doi": x.get("doi", ""),
        "tier": x.get("tier", ""),
    }
    _scope_full = _field_scope_full.get(x["id"], "")
    if _scope_full and _scope_full != discovery_nodes[x["id"]]["sub"]:
        discovery_nodes[x["id"]]["sub_full"] = _scope_full

discovery_edges = {}
discovery_skipped = []


def add_discovery_edge(src, dst, label, note=""):
    # Iteration 158 (F-09 release): edges touching migrated subfields are
    # intentionally excluded (those nodes no longer exist by design), not
    # missing-node accidents — do not count them as skipped.
    if src in _F09_MIGRATED or dst in _F09_MIGRATED:
        return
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
    # Iteration 79 (I78-F02): recorded process relations from the relation
    # register (implemented_as / related_to edges targeting PRC records).
    ("implemented_as", "PRC"): "Processes implemented in this field",
    ("related_to", "PRC"): "Related processes",
}

# Iteration 96 (I95-F07): student-facing trail notes per relation type.
# These explain the connection in neutral recorded terms; raw builder
# provenance (confidence codes, source-row references, claim IDs, release
# history) stays in the register/evidence surfaces, never in the trail.
RELATION_NOTES = {
    ("uses_method", "MTH"): "A method recorded for research in this field.",
    ("employs_technology", "TEC"): "A technology recorded as employed in this field.",
    ("related_to", "FLD"): "Recorded as a related field in this field's cross-references.",
    ("related_to", "TOP"): "Recorded as a related research topic for this field.",
    ("related_to", "PRC"): "Recorded as a related process for this field.",
    ("implemented_as", "PRC"): "Recorded as an industrial process implemented in this field.",
    ("subset_of", "SUB"): "Recorded as a subfield of this field.",
}

# Iteration 99 (I95B-01): related_to is the register's generic
# documented-relevance relation (STATUS_SEMANTICS). A field-to-field edge
# records that one field's cross-references document relevance to the
# other, so the relevance is traversable from both ends in discovery --
# the same direction-merging the field pages already apply to their
# related-records rails. Only FLD<->FLD edges are symmetrised: edges to
# MTH/TEC records are explicitly not usage (Iteration 96), and PRC/topic
# reverses are already built by their own passes below. The register is
# never mutated; a reversed edge's note names the other field's
# cross-references as the recorded source, so no provenance is invented.
_related_fld_pairs = {(r["from_id"], r["to_id"]) for r in files["relations"]
                      if r.get("relation") == "related_to"
                      and str(r.get("from_id", "")).startswith("FLD-")
                      and str(r.get("to_id", "")).startswith("FLD-")}

# Iteration 96 (I95-F01): document-named (unregistered) methods/technologies
# are valid discovery context and must surface in the trail — most visibly
# for FLD-EM-02, whose simulation methods exist only as Section D mentions.
# They are labelled as document mentions, never as registered relations.
_disc_vocab_method_ids = {m["id"] for m in files["vocab"].get("methods", [])}
_disc_vocab_tech_ids = {m["id"] for m in files["vocab"].get("technologies", [])}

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
        # Iteration 79 (I78-F01): discovery notes show display confidence,
        # matching researcher pages; canonical confidence stays in payloads.
        note = "Tier " + str(l.get("tier", "")) + "; confidence " + str(l.get("display_confidence") or l.get("confidence", ""))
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
        _rel_key = (r.get("relation", ""), r["to_id"].split("-")[0])
        label = RELATION_LABELS.get(_rel_key)
        if label:
            # Iteration 96 (I95-F07): neutral student-facing note; the raw
            # confidence/notes provenance is not rendered in the trail.
            add_discovery_edge(fid, r["to_id"], label, RELATION_NOTES.get(_rel_key, ""))
            # Iteration 99 (I95B-01): reverse traversal for field-to-field
            # related_to where the register holds no reciprocal record.
            if (_rel_key == ("related_to", "FLD")
                    and (r["to_id"], fid) not in _related_fld_pairs):
                add_discovery_edge(r["to_id"], fid, "Related fields",
                                   "Recorded in the other field's cross-references as a related field.")
    # Iteration 96 (I95-F01): document-named methods/technologies (Section
    # D/E mentions without a registered relation), labelled as mentions.
    _doc_path = os.path.join(fields_md_dir, fid + ".md")
    if os.path.exists(_doc_path):
        _doc_text = open(_doc_path, encoding="utf-8").read()
        _reg_m = {r["to_id"] for r in relation_records_by_from[fid] if r.get("relation") == "uses_method"}
        _reg_t = {r["to_id"] for r in relation_records_by_from[fid] if r.get("relation") == "employs_technology"}
        for _mid in sorted(_expand_shorthand_ids(_md_section(_doc_text, "D"), "MTH", _disc_vocab_method_ids) - _reg_m):
            add_discovery_edge(fid, _mid, "Methods named in this field's document (not registered)",
                               "Named in Section D of the field document; not recorded as a method relationship in this release.")
            add_discovery_edge(_mid, fid, "Fields whose documents name this method (not registered)",
                               "Named in the field document; not recorded as a method relationship in this release.")
        for _tid in sorted(_expand_shorthand_ids(_md_section(_doc_text, "E"), "TEC", _disc_vocab_tech_ids) - _reg_t):
            add_discovery_edge(fid, _tid, "Technologies named in this field's document (not registered)",
                               "Named in Section E of the field document; not recorded as a technology relationship in this release.")
            add_discovery_edge(_tid, fid, "Fields whose documents name this technology (not registered)",
                               "Named in the field document; not recorded as a technology relationship in this release.")
    for c in claims_by_target[fid]:
        add_discovery_edge(fid, c["id"], "Claims registered for this field",
                           "Evidence status: " + str(claim_status.get(c["id"], "")))

# Iteration 79 (I78-F02): reverse process->field discovery edges from the
# same recorded relations used for field->process edges above.
for _r in files["relations"]:
    if str(_r.get("to_id", "")).startswith("PRC-") and str(_r.get("from_id", "")).startswith("FLD-"):
        # Iteration 96 (I95-F07): neutral wording; raw relation codes stay
        # on the evidence surface.
        add_discovery_edge(_r["to_id"], _r["from_id"], "Field recorded with this process",
                           "Recorded in the relation register for this process.")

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
        # Iteration 79 (I78-F01): discovery notes show display confidence,
        # matching researcher pages; canonical confidence stays in payloads.
        note = "Tier " + str(l.get("tier", "")) + "; confidence " + str(l.get("display_confidence") or l.get("confidence", ""))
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

# Iteration 110 (Step 7): edges are sharded by source-node type. The main
# index keeps nodes + counts + the shard map; each Site/public/
# discovery-edges/<type>.json holds {"type": ..., "edges": {src: [...]}} for
# sources of that type. Explore lazy-loads only the shards for types it
# actually traverses (picker page load still fetches nothing), instead of
# the former single ~2.5 MB monolith on every Start/deep-link. Merging the
# shards reproduces discovery_edges exactly (order preserved per bucket).
_edge_shards = {}
for _src_id, _bucket in discovery_edges.items():
    _edge_shards.setdefault(discovery_nodes[_src_id]["type"], {})[_src_id] = _bucket
discovery = {
    "release": RELEASE_ID,
    "node_count": len(discovery_nodes),
    "edge_count": sum(len(v) for v in discovery_edges.values()),
    "skipped_edges": len(discovery_skipped),
    "skipped_examples": discovery_skipped[:20],
    "nodes": discovery_nodes,
    "edge_shards": {t: "discovery-edges/%s.json" % t for t in sorted(_edge_shards)},
}
dump_compact("Site/public/discovery-index.json", discovery)
for _t in sorted(_edge_shards):
    dump_compact("Site/public/discovery-edges/%s.json" % _t, {"type": _t, "edges": _edge_shards[_t]})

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

_vocab_method_ids = {m["id"] for m in files["vocab"].get("methods", [])}
_vocab_tech_ids = {m["id"] for m in files["vocab"].get("technologies", [])}
_method_lookup_all = {m["id"]: m for m in files["vocab"].get("methods", [])}
_tech_lookup_all = {m["id"]: m for m in files["vocab"].get("technologies", [])}

field_guides = {}
subfield_scopes = {}
_topic_names = {t.get("id", ""): t.get("name", "") for t in files.get("topics", [])}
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
    # Iteration 96 (I95-F06): registered methods/technologies are typed
    # relations only (uses_method / employs_technology). Prefix matching
    # counted related_to edges targeting MTH/TEC records (e.g. validation-
    # data provision in FLD-EM-02) as registered usage. Order-preserving
    # dedupe; no cap (Iteration 96, I95-F04: rows must match the count).
    method_ids = list(dict.fromkeys(r["to_id"] for r in relation_records_by_from[fid]
                                     if r.get("relation") == "uses_method"))
    tech_ids = list(dict.fromkeys(r["to_id"] for r in relation_records_by_from[fid]
                                   if r.get("relation") == "employs_technology"))
    # Iteration 84: reuse the module-level lookups built above instead
    # of rebuilding identical dicts on every field iteration.
    method_lookup = _method_lookup_all
    tech_lookup = _tech_lookup_all
    # Iteration 96 (I95-F04): no row cap — every registered method listed
    # here renders on the field page, so rows and count always agree
    # (max 11 per field in this release).
    method_rows = [{"id": x, "name": method_lookup.get(x, {}).get("name", x),
                    "detail": short(_detail_text(method_lookup.get(x, {}).get("definition", "")), 160)}
                   for x in method_ids]
    # Iteration 44 (R-02): vocabulary technologies carry "definition", not
    # "description"; reading the wrong key left every technology detail
    # empty ("no description recorded") despite recorded definitions.
    tech_rows = [{"id": x, "name": tech_lookup.get(x, {}).get("name", x),
                  "detail": short(_detail_text(tech_lookup.get(x, {}).get("definition", "")
                                                or tech_lookup.get(x, {}).get("description", "")), 160)}
                 for x in tech_ids]
    doc_text = ""
    _doc_path = os.path.join(fields_md_dir, fid + ".md")
    if os.path.exists(_doc_path):
        doc_text = open(_doc_path, encoding="utf-8").read()
    _section_c = _md_section(doc_text, "C")
    for _s in f.get("indicative_subfields", []):
        _scope = _subfield_scope(_section_c, _s.get("id", ""), _s.get("name", ""), _topic_names)
        if _scope:
            subfield_scopes[_s.get("id", "")] = _scope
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
                         "detail": short(_detail_text(_method_lookup_all.get(x, {}).get("definition", "")), 160),
                         "registered": x in registered_method_ids}
                        for x in doc_method_ids],
        "doc_technologies": [{"id": x, "name": _tech_lookup_all.get(x, {}).get("name", x),
                              "detail": short(_detail_text(_tech_lookup_all.get(x, {}).get("definition", "")
                                                            or _tech_lookup_all.get(x, {}).get("description", "")), 160),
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
    _bs = field_guides[fid].get("beginner_summary") or {}
    if isinstance(_bs, dict) and _bs.get("text"):
        _bs["text"] = _public_text(_bs["text"], collapse=False)
dump("Site/src/data/field_guides.json", field_guides)
dump("Site/src/data/subfield_scopes.json", subfield_scopes)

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
# Iteration 44 (R-01): faculty-field-links downloads must not present the
# internal PSRC-* canonical space as if it were the public SRC-* source
# space. PSRC IDs are mapped back to their recorded parent-source aliases
# (F-/U-/I-/T-/PP-SRC-...) via the release crosswalk -- a supported,
# existing mapping -- and PUB:PUB-#### evidence tokens are normalised to
# PUB-####. Website record pages no longer render PSRC IDs at all (see
# the faculty template); the derived website links.json is unchanged.
_parent_alias = {}
for _xmap in (files["crosswalk"].get("parent_evidence_sources") or {},
              files["crosswalk"].get("parent_profile_sources") or {}):
    for _xk, _xv in _xmap.items():
        _parent_alias.setdefault(_xv, _xk)
links_export = json.loads(json.dumps(files["links"]))
for _l in links_export:
    if isinstance(_l.get("source_ids"), list):
        _l["source_ids"] = [_parent_alias.get(s, s) for s in _l["source_ids"]]
    if isinstance(_l.get("evidence"), list):
        _l["evidence"] = [re.sub(r"^PUB:(PUB-\d+)$", r"\1", e)
                          if isinstance(e, str) else e for e in _l["evidence"]]
write_csv("Site/public/downloads/sources.csv", files["sources"])
write_csv("Site/public/downloads/claims.csv", claims_export)
write_csv("Site/public/downloads/questions.csv", files["questions"])
write_csv("Site/public/downloads/publications.csv", files["pubs"])
write_csv("Site/public/downloads/faculty-field-links.csv", links_export)
# Iteration 46 (payload leakage): the internal correction-workflow column
# stage53_correction_note is retained in the canonical record and the
# derived website data, but excluded from public downloads, where it
# presented internal processing history as if it were record content.
trends_export = [{k: v for k, v in t.items() if k != "stage53_correction_note"}
                 for t in files["trends"]]
write_csv("Site/public/downloads/trends.csv", trends_export)
dump_compact("Site/public/downloads/sources.json", files["sources"])
dump_compact("Site/public/downloads/claims.json", claims_export)
dump_compact("Site/public/downloads/questions.json", files["questions"])
dump_compact("Site/public/downloads/publications.json", files["pubs"])
dump_compact("Site/public/downloads/faculty-field-links.json", links_export)
dump_compact("Site/public/downloads/trends.json", trends_export)
dump_compact("Site/public/downloads/taxonomy.json", {
    "release": RELEASE_ID,
    "domains": files["domains"],
    "fields": files["fields"],
    "topics": files["topics"],
})

# --- Derived Markdown copies: quote front-matter scalars containing ': ' ---
# The corrected release source is never modified.
# Iteration 140 (F-10): presentation-only ID -> human-readable-name transform
# applied to derived public copies (never to canonical release files). Names
# and link routes come exclusively from the checksum-verified release data
# already loaded above; shorthand ranges, table keys, citation markers and
# question IDs are preserved for traceability.
# Iteration 152/153 (F-09): _F09_CONSOLIDATED/_F09_RETIRED/_F09_MIGRATED are
# defined above (before the search-index loop) — single authoritative registry.
_F10_SKIP_PREFIX = {"QST"}
_F10_NAME = {}
_F10_ROUTE = {}
for _d in files["domains"]:
    _F10_NAME[_d["id"]] = _d["name"]
for _f in files["fields"]:
    _F10_NAME[_f["id"]] = _f["name"]
    _F10_ROUTE[_f["id"]] = "../" + _f["id"] + "/"
    for _s in _f.get("indicative_subfields", []):
        _F10_NAME[_s["id"]] = _s["name"]
        _F10_ROUTE[_s["id"]] = ("../../fields/" + _f["id"] + "/#c-subfields-and-research-topics"
                                if _s["id"] in _F09_MIGRATED else "../../subfields/" + _s["id"] + "/")
for _t in files["topics"]:
    _F10_NAME[_t["id"]] = _t["name"]
    _F10_ROUTE[_t["id"]] = "../../topics/" + _t["id"] + "/"
for _group, _folder in [("methods", "methods"), ("technologies", "technologies"), ("processes", "processes"), ("applications", "applications")]:
    for _item in files["vocab"].get(_group, []):
        _F10_NAME[_item["id"]] = _item["name"]
        if _group in ("methods", "technologies"):
            _F10_ROUTE[_item["id"]] = "../../" + _folder + "/" + _item["id"] + "/"
        elif _group == "processes":
            _F10_ROUTE[_item["id"]] = "../../processes/#" + _item["id"]

_mig_parents = {s["id"]: _f["id"] for _f in files["fields"]
                for s in _f.get("indicative_subfields", []) if s["id"] in _F09_MIGRATED}
dump("Site/src/data/subfield_migration.json", {
    "stage": "I154 (F-09 Stage 3B)",
    "release_id": RELEASE_ID,
    "consolidated": sorted(_F09_CONSOLIDATED),
    "retired": sorted(_F09_RETIRED),
    "migrated": sorted(_F09_MIGRATED),
    "parents": {sid: _mig_parents[sid] for sid in sorted(_mig_parents)},
})

_F10_SECTION = re.compile(r"^## ([A-I])\. ", re.M)
_F10_PROTECT = re.compile(r"(\]\([^)]*\)|\[(?:CLM|SRC|QST)-[A-Z0-9-]+\])")
_F10_BT = re.compile(r"`((?:DOM|FLD|SUB|TOP|MTH|TEC|PRC|APP)-[A-Z0-9-]+)`(?!\]\()")
_F10_BARE = re.compile(r"(?<![\w/`*\-])\b((?:DOM|FLD|SUB|TOP|MTH|TEC|PRC|APP)-[A-Z0-9-]+)\b(?![\w/`*\-])")
_F10_DUP_AFTER = re.compile(r"(\[([^\]]+)\]\([^)]+\))\s*[-–—:]?\s*\2(?=[\s,.;:—–())\[]|$)", re.I)
_F10_DUP_BEFORE = re.compile(r"([A-Za-z0-9/\- ]{2,40})\s*\(\[([^\]]+)\]\(([^)]+)\)\)")


def _f10_replacement(id_):
    if id_.split("-")[0] in _F10_SKIP_PREFIX:
        return None
    name = _F10_NAME.get(id_)
    if not name or name.lower() == id_.lower():
        return None
    route = _F10_ROUTE.get(id_)
    return "[%s](%s)" % (name, route) if route else name


def _f10_prose_line(line):
    if line.startswith(("|", "#", "---", ">")):
        return line
    saved = []
    def stash(m):
        saved.append(m.group(0))
        return "\x00P%d\x00" % (len(saved) - 1)
    masked = _F10_PROTECT.sub(stash, line)
    def sub_bt(m):
        rep = _f10_replacement(m.group(1))
        return rep if rep else m.group(0)
    def sub_bare(m):
        rep = _f10_replacement(m.group(1))
        return rep if rep else m.group(0)
    masked = _F10_BT.sub(sub_bt, masked)
    masked = _F10_BARE.sub(sub_bare, masked)
    line = masked
    for i, value in enumerate(saved):
        line = line.replace("\x00P%d\x00" % i, value)
    line = _F10_DUP_AFTER.sub(r"\1", line)
    return _F10_DUP_BEFORE.sub(
        lambda m: "[%s](%s)" % (m.group(1).strip(), m.group(3))
        if m.group(1).strip().lower() == m.group(2).strip().lower() else m.group(0),
        line)


def _f10_transform_body(body):
    parts = _F10_SECTION.split(body)
    secs = {"preamble": parts[0]}
    for i in range(1, len(parts) - 1, 2):
        secs[parts[i]] = parts[i + 1]
    for sec in ("A", "C"):
        if sec in secs:
            secs[sec] = "\n".join(_f10_prose_line(line) for line in secs[sec].split("\n"))
    rebuilt = secs.pop("preamble")
    for sec in "ABCDEFGHI":
        if sec in secs:
            rebuilt += "## " + sec + ". " + secs[sec]
    return rebuilt


def _i152_dem_gloss_tf01(body):
    # Iteration 152 (F-09 Stage 2): preserve SUB-TF-01-05's DEM scope gloss at
    # its Section C mention on the parent page. The glossTerms plugin glosses
    # only the first DEM occurrence per page (earlier in FLD-TF-01), so the
    # generated copy wraps the Section C mention directly; canonical source
    # and all other documents are untouched. Definition from vocab at build.
    rec = next((m for m in files["vocab"].get("methods", []) if m.get("id") == "MTH-003"), None)
    gloss = _gloss_text(rec) if rec else ""
    if not gloss:
        return body
    esc = gloss.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    span = ('<span class="term-gloss"><button type="button" class="term-gloss-btn" aria-expanded="false" '
            'aria-describedby="tg-mth-003-sc" data-gloss="MTH-003">DEM</button>'
            f'<span class="term-gloss-pop" id="tg-mth-003-sc" role="note" hidden="">{esc} '
            '<a href="../../methods/MTH-003/">Full record →</a></span></span>')
    c0 = body.find("## C. ")
    if c0 == -1:
        return body
    c1 = body.find("## D. ", c0)
    if c1 == -1:
        c1 = len(body)
    sec, n = re.subn(r"\bDEM\b", span, body[c0:c1], count=1)
    return body[:c0] + sec + body[c1:] if n else body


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
    # Public provenance hygiene (Iteration 39): derived Markdown copies use
    # the same phase-vocabulary replacements; the release source is untouched.
    # Iteration 140: apply the deterministic presentation transform to §A/§C
    # of the derived body after hygiene, keeping canonical bytes intact.
    _body_out = _f10_transform_body(_public_body(body))
    if os.path.basename(p) == "FLD-TF-01.md":
        _body_out = _i152_dem_gloss_tf01(_body_out)
    open(os.path.join(content_out, os.path.basename(p)), "w", encoding="utf-8").write(
        "---\n" + "\n".join(out) + "\n---" + _body_out)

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

# --- Iteration 53: provenance-safe contextual terminology ---
# Approved glosses are derived ONLY from canonical vocabulary
# definitions (methods/technologies). Quality gate: the definition
# must be a substantive statement (>= 15 words after cleaning), not a
# scope phrase or a limitation fragment. The "Term (ACRONYM):" head
# label and a trailing bibliographic citation are stripped; the gloss
# is the first one-to-two sentences (<= 55 words), qualifiers kept.
# Records failing the gate (MTH-035..051, MTH-053, MTH-055 in this
# release) publish no gloss; their record pages still show the short
# scope phrase honestly. No definition text is authored here.
term_glosses = {
    "release_id": RELEASE_ID,
    "note": ("Derived by the website builder from canonical vocabulary "
             + ("definitions in %s. Only records whose " % RELEASE_ID)
             + "definition is a substantive statement (>=15 words) publish "
             + "a gloss; scope-phrase and limitation-only records publish "
             + "none. Gloss text is the record's own definition (head label "
             + "and trailing citation removed), never authored prose."),
    "entries": [],
}
for _kind, _singular, _route in (("methods", "method", "methods/"),
                                 ("technologies", "technology", "technologies/")):
    for _rec in files["vocab"].get(_kind, []):
        _g = _gloss_text(_rec)
        if not _g:
            continue
        _keys = []
        for _k in dict.fromkeys([_rec.get("name", "")] + _vocab_aliases(_rec)):
            if not _k or len(_k) < 3:
                continue
            # Single common-word aliases (e.g. "decomposition", "tearing")
            # would false-match unrelated prose; phrases and acronyms
            # are distinctive enough to keep. The canonical name is
            # always kept.
            if _k != _rec.get("name", "") and " " not in _k and not re.match(r"^[A-Z0-9][A-Z0-9+/\-.]*$", _k):
                continue
            _keys.append(_k)
        term_glosses["entries"].append({
            "id": _rec["id"], "term": _rec.get("name", ""), "kind": _singular,
            "gloss": _g, "href": _route + _rec["id"] + "/", "keys": _keys,
        })
dump("Site/src/data/term_glosses.json", term_glosses)

# --- Iteration 56: shortlist comparison index -- extracted to builder_compare (Iteration 62) ---
from builder_compare import build_compare_index

build_compare_index(OUT, dump_compact, RELEASE_ID, fields_md_dir)
# --- Iteration 58: public Tier-3 search contexts (AUD57-05) ---
# Extracted to builder_tier3.build_tier3_contexts in Iteration 62 (same
# governed inventory, same output; see that module's docstring).
from builder_tier3 import build_tier3_contexts

build_tier3_contexts(OUT, dump_compact, field_names, RELEASE_ID)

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
              os.path.join(PUB, "discovery-index.json"),
              os.path.join(PUB, "compare-index.json"),
              os.path.join(PUB, "tier3-contexts.json")]
           + glob.glob(os.path.join(PUB, "compare-index", "*.json"))
           + glob.glob(os.path.join(PUB, "discovery-edges", "*.json"))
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
