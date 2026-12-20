"""Current-release regression checks (recomputed independently from the
public copy of CONTENT-RELEASE-1.12 the site is built from).

History: this suite began as Iteration 15 checks against CONTENT-RELEASE-1.7.
It was repointed to the current release in Iteration 39 after an audit found
that the stale 1.7 source pointer produced eight misleading failures (and two
misleading passes) against 1.11-generated site data. Historical 1.7
expectations are superseded by the audited 1.8-1.11 data evolution and are
no longer asserted here; a historical-fixture variant, if ever needed, must
be labelled as historical and cannot reuse this file's guard.

Run after `python Scripts/build_website_data.py`:
    python Scripts/regression_iteration_15.py

Asserts the count definitions and presentation derivations used by the
website against the authoritative release records in the public copy --
without trusting the builder's own outputs for the expected values. A guard
check fails if this suite and the generated site data ever describe
different releases. Changes: Iteration 39 (current-release repoint,
rebased expectations, PUB-0097 dead-link and About DOI-count targeted
tests). Exits non-zero on failure. Does not modify any file.
"""
import collections
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = os.path.join(ROOT, "Data", "Releases", "CONTENT-RELEASE-1.12")
failures = []


def check(label, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + label + ((" — " + detail) if detail else ""))
    if not cond:
        failures.append(label)


def load(p):
    return json.load(open(os.path.join(REL, p), encoding="utf-8"))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# --- Current-release guard (Iteration 39): this suite must evaluate the ---
# --- release the site data was actually generated from. -------------------
meta = json.load(open(os.path.join(ROOT, "Site/src/data/meta.json"), encoding="utf-8"))
_pub_manifest_path = os.path.join(REL, "RELEASE_MANIFEST.json")
_pub_manifest = load("RELEASE_MANIFEST.json")
check("current-release guard: suite and site data describe CONTENT-RELEASE-1.12",
      _pub_manifest.get("release_id") == "CONTENT-RELEASE-1.12"
      and meta.get("release_id") == "CONTENT-RELEASE-1.12"
      and meta.get("release_manifest_sha256") == sha256(_pub_manifest_path),
      "%s vs site %s" % (_pub_manifest.get("release_id"), meta.get("release_id")))

fields = {f["id"]: f for f in load("taxonomy/fields.json")}
claims = [json.loads(l) for l in open(os.path.join(REL, "registry/claims.jsonl"), encoding="utf-8") if l.strip()]
links = load("faculty/faculty_field_links.json")
relations = [json.loads(l) for l in open(os.path.join(REL, "registry/relations.jsonl"), encoding="utf-8") if l.strip()]
vocab = load("config/vocabularies.json")
pubs = {p["id"]: p for p in load("publications/publications.json")}
overlay = load("AUDIT_OVERLAY.json")
guides = json.load(open(os.path.join(ROOT, "Site/src/data/field_guides.json"), encoding="utf-8"))
audit = json.load(open(os.path.join(ROOT, "Site/src/data/audit_semantics.json"), encoding="utf-8"))

# --- Count definitions: direct vs linked (direct + subfield) claims/sources ---
for fid in sorted(fields):
    sub_ids = {s["id"] for s in fields[fid].get("indicative_subfields", [])}
    direct = [c for c in claims if c["target_id"] == fid]
    sub = [c for c in claims if c["target_id"] in sub_ids]
    g = guides[fid]
    ok = (g["direct_claim_count"] == len(direct)
          and g["subfield_claim_count"] == len({c["id"] for c in sub} - {c["id"] for c in direct})
          and g["linked_claim_count"] == len(direct) + len({c["id"] for c in sub} - {c["id"] for c in direct})
          and g["direct_source_count"] == len({s for c in direct for s in c.get("source_ids") or []})
          and g["linked_source_count"] == len({s for c in direct + sub for s in c.get("source_ids") or []}))
    if not ok:
        check("claim/source breakdown %s" % fid, False, str(g))
check("claim/source breakdowns recomputed for all 67 fields", not failures,
      "%d failure(s) so far" % len(failures))

before = len(failures)
em = guides["FLD-EM-01"]
check("EM-01 linked claims = 12 (9 direct + 3 subfield)",
      (em["direct_claim_count"], em["subfield_claim_count"], em["linked_claim_count"]) == (9, 3, 12),
      "%s/%s/%s" % (em["direct_claim_count"], em["subfield_claim_count"], em["linked_claim_count"]))
check("EM-01 linked sources = 6 (4 direct)", em["linked_source_count"] == 6 and em["direct_source_count"] == 4)
tf_links = [l for l in links if l["field_id"] == "FLD-TF-01"]
check("TF-01 researcher links = 10 in guide and link table",
      guides["FLD-TF-01"]["faculty_count"] == len(tf_links) == 10)

# --- Registered relations vs document-derived mentions stay distinct --------
# Iteration 96 (I95-F06): registered = typed relations only (uses_method /
# employs_technology); prefix matching over related_to edges was wrong.
reg_methods = collections.defaultdict(set)
reg_techs = collections.defaultdict(set)
for r in relations:
    if r.get("relation") == "uses_method":
        reg_methods[r["from_id"]].add(r["to_id"])
    if r.get("relation") == "employs_technology":
        reg_techs[r["from_id"]].add(r["to_id"])
bad = [fid for fid in fields
       if guides[fid]["registered_method_count"] != len(reg_methods.get(fid, set()))
       or guides[fid]["registered_technology_count"] != len(reg_techs.get(fid, set()))]
check("registered method/technology counts match relation register (67 fields)", not bad, str(bad[:5]))
zero_reg = [fid for fid in fields if not reg_methods.get(fid)]
# CONTENT-RELEASE-1.12 (R-23): EM-02's six methods registered (MTH-061..066);
# no field now has zero registered methods.
check("0 fields have zero registered methods (1.12 R-23 registration)",
      len(zero_reg) == 0,
      "%d zero-registered fields: %s" % (len(zero_reg), zero_reg))
check("EM-01 has 11 registered methods (every document-named method is registered)",
      guides["FLD-EM-01"]["registered_method_count"] == 11
      and len(guides["FLD-EM-01"]["doc_methods"]) == 11
      and len(guides["FLD-EM-01"]["doc_methods_unregistered"]) == 0)
check("no document-derived ID is marked registered unless in the register",
      all(m["registered"] == (m["id"] in reg_methods.get(fid, set()))
          for fid, g in guides.items() for m in g["doc_methods"])
      and all(t["registered"] == (t["id"] in reg_techs.get(fid, set()))
          for fid, g in guides.items() for t in g["doc_technologies"]))

# --- Methods/technologies completeness (no fabricated definitions) ----------
with_def = [m["id"] for m in vocab["methods"] if str(m.get("definition") or "").strip()]
# Iteration 88: vocabulary grew 56 -> 60 by governed registration of
# MTH-057..060 (DIF-C2 hybrid). CONTENT-RELEASE-1.12 (R-23): 60 -> 66 by
# registration of MTH-061..066 (MD/MC/GCMC/DFT/COSMO-RS/SAFT); exact-count
# assertion retained at 66.
check("66 of 66 methods carry a definition",
      len(with_def) == 66 and len(vocab["methods"]) == 66, str(len(with_def)))
check("14 of 14 technologies carry a definition (shown as recorded)",
      all(str(t.get("definition") or t.get("description") or "").strip() for t in vocab["technologies"])
      and len(vocab["technologies"]) == 14)

# --- Trends: exactly one UNSUPPORTED signal ---------------------------------
tc = overlay.get("trend_classification") or {}
unsup = sorted(k for k, v in tc.items() if v == "UNSUPPORTED")
check("UNSUPPORTED trend set is exactly [TRD-0009]", unsup == ["TRD-0009"], str(unsup))
check("trend classification counts copied (5/12/4/1)", audit.get("trend_classification_counts") ==
      {"SUPPORTED": 5, "SUPPORTED_WITH_QUALIFICATIONS": 12, "WEAKLY_SUPPORTED": 4, "UNSUPPORTED": 1},
      str(audit.get("trend_classification_counts")))

# --- Verification depth: metadata-only dominance stated, not upgraded -------
dc = audit.get("verification_depth_counts") or {}
check("REGISTRY_METADATA_ONLY = 922 of 1005 claims", dc.get("REGISTRY_METADATA_ONLY") == 922
      and sum(dc.values()) == 1005, str(dc.get("REGISTRY_METADATA_ONLY")))
sv = audit.get("source_verification_summary") or {}
check("23 of 521 sources mention full-text verification", sv.get("full_text_mentioned") == 23 and sv.get("total") == 521)

# --- Future-dated publications carry their recorded status ------------------
future = sorted(p["id"] for p in pubs.values()
                if str(p.get("year") or "").isdigit() and int(p["year"]) > 2026)
check("six 2027 records, all recorded online-first", len(future) == 6
      and all("Online-first" in str(pubs[i].get("publication_status") or "") for i in future), str(future))

# --- Beginner summaries: verbatim Section A, bounded length -----------------
wc = {fid: g["beginner_summary"]["word_count"] for fid, g in guides.items()}
check("beginner summaries present for all fields, 100-240 words",
      len(wc) == 67 and all(100 <= w <= 240 for w in wc.values()),
      "min %d max %d" % (min(wc.values()), max(wc.values())))
em_text = open(os.path.join(REL, "fields", "FLD-EM-01.md"), encoding="utf-8").read()
m = re.search(r"^## A\..*?$", em_text, re.M)
first_sentence = re.sub(r"[*`#>|]", " ", em_text[m.end():].strip().split(".")[0]).strip()
first_sentence = " ".join(first_sentence.split())
check("EM-01 summary opens with its Section A wording",
      guides["FLD-EM-01"]["beginner_summary"]["text"].startswith(first_sentence[:60]))

# --- PRIMARY mapping evidence profile ---------------------------------------
fac = load("faculty/faculty.json")
singles = sum(1 for f in fac for a in (f.get("primary_fields") or [])
              if (a.get("signals") or {}).get("publication_title_hits") == 1)
total_prim = sum(1 for f in fac for a in (f.get("primary_fields") or []))
# CONTENT-RELEASE-1.12 (R-01/R-02): two PRIMARY links demoted (SUT-016 multi-evidence,
# SUT-010 single-hit PUB-0097) -> 106 of 147.
check("106 of 147 PRIMARY links rest on a single publication-title hit",
      (singles, total_prim) == (106, 147), "%d/%d" % (singles, total_prim))

# --- Targeted test (AUD38-02): no dead DOI-work verification links ----------
# A publication without a verified DOI must not carry a Crossref
# DOI-work URL (api.crossref.org/works/<doi>) in the derived site data:
# that URL pattern 404s for unresolved records (PUB-0097) and must never be
# presented as a verification record. Title-search query URLs are allowed.
downstream_pubs = json.load(open(os.path.join(ROOT, "Site/src/data/pubs.json"), encoding="utf-8"))
dead_links = [p["id"] for p in downstream_pubs
              if p.get("doi_status_normalized") != "REAL_DOI"
              and re.match(r"https://api\.crossref\.org/works/10\.",
                           p.get("authorship_source_url") or "")]
check("no publication without a verified DOI carries a Crossref DOI-work link",
      not dead_links, ", ".join(dead_links[:5]))
p97 = next((p for p in downstream_pubs if p.get("id") == "PUB-0097"), {})
check("PUB-0097 carries no live DOI/Crossref verification link and no DOI value",
      p97.get("doi_status_normalized") == "DOI_NOT_AVAILABLE"
      and not p97.get("doi_value")
      and not p97.get("authorship_source_url"),
      str(p97.get("authorship_source_url")))

# --- Targeted test (AUD38-04): About DOI counts are data-driven -------------
downstream_sources = json.load(open(os.path.join(ROOT, "Site/src/data/sources.json"), encoding="utf-8"))
src_doi_counts = collections.Counter(s.get("doi_status") for s in downstream_sources)
doi_status = json.load(open(os.path.join(ROOT, "Site/src/data/doi_status.json"), encoding="utf-8"))
check("downstream DOI status counts match the source records (no double counting)",
      (doi_status.get("source_doi_status_counts") or {}) ==
      {k: src_doi_counts.get(k, 0) for k in ("REAL_DOI", "DOI_NOT_AVAILABLE", "DOI_NOT_VERIFIED")}
      and sum(src_doi_counts.values()) == len(downstream_sources),
      str(dict(src_doi_counts)))
_about_src = open(os.path.join(ROOT, "Site/src/pages/about/index.astro"), encoding="utf-8").read()
check("About page derives DOI counts from data (no hardcoded DOI_NOT_AVAILABLE count)",
      "source_doi_status_counts" in _about_src
      and not re.search(r"\b\d+ DOI_NOT_AVAILABLE\b", _about_src))

# --- Targeted test (AUD40-01): provenance sanitisation is complete --------
# Scans the public note-field corpus (case-insensitively) for residual
# internal workflow tags. Patterns are anchored (colon/paren/decimal/ID
# forms) so ordinary scientific wording such as "stage 1" or a numbered
# solver iteration is not flagged.
_proto_pat = re.compile(r"\biteration\s+\d+\s*(?:\(|:)"
                        r"|\bstage\s*[- ]\s*\d+\.\d+"
                        r"|\bPC-\d{3,4}\b|\bCORR-\d{4}\b|\bAUD\d+-\d+\b", re.I)


def _note_strings(path, fields):
    data = json.load(open(os.path.join(ROOT, path), encoding="utf-8"))
    out = []
    for rec in data if isinstance(data, list) else []:
        for fld in fields:
            v = rec.get(fld) if isinstance(rec, dict) else None
            if isinstance(v, str):
                out.append(v)
            elif isinstance(v, list):
                out.extend(x for x in v if isinstance(x, str))
    return out


_proto_corpus = (
    _note_strings("Site/src/data/links.json",
                  ["rationale", "primary_evidence_review", "audit_note"])
    + _note_strings("Site/src/data/publinks.json",
                    ["attribution_note", "audit_note"])
    + _note_strings("Site/src/data/sources.json", ["locator", "notes"])
    + _note_strings("Site/src/data/trends.json",
                    ["assessment", "evidence_note"]))
_proto_hits = [s[:60] for s in _proto_corpus if _proto_pat.search(s)]
for _dl in ("faculty-field-links.json", "publications.json", "sources.json"):
    _dl_text = open(os.path.join(ROOT, "Site/public/downloads", _dl),
                    encoding="utf-8").read()
    if _proto_pat.search(_dl_text):
        _proto_hits.append("downloads/" + _dl)
check("public note fields carry no residual internal workflow tags (AUD40-01)",
      not _proto_hits, "; ".join(_proto_hits[:3]))

# --- Targeted test (AUD40-02): coverage follows verified publication count -
_rel_publinks = load("publications/publication_links.json")
_verified = collections.defaultdict(set)
for _l in _rel_publinks:
    if (_l.get("exclude_from_active_statistics")
            or _l.get("association_type") == "UNVERIFIED_ATTRIBUTION"
            or _l.get("verified_attribution") is False):
        continue
    _verified[_l.get("faculty_id")].add(_l.get("publication_id"))
_down_faculty = json.load(open(os.path.join(ROOT, "Site/src/data/faculty.json"),
                               encoding="utf-8"))
_cov_bad = []
for _f in _down_faculty:
    _n = len(_verified.get(_f["id"], ()))
    _want_cov = "PUBLICATION_BACKED" if _n else "NO_PUBLICATION_RECORD"
    if _f.get("publication_count") != _n or _f.get("coverage_status") != _want_cov:
        _cov_bad.append(_f["id"])
_sut030 = next((f for f in _down_faculty if f["id"] == "SUT-030"), {})
check("faculty coverage classification follows verified publication count (AUD40-02)",
      not _cov_bad and _sut030.get("publication_count") == 0
      and _sut030.get("coverage_status") == "NO_PUBLICATION_RECORD",
      "mismatches: " + ", ".join(_cov_bad[:5]))

# --- Targeted test (AUD40-04): Questions-page zero-method count is derived -
_methods_fields = {r["from_id"] for r in relations
                   if r.get("relation") == "uses_method" and r.get("from_id") in fields}
_zero_method_fields = sorted(set(fields) - _methods_fields)
_zero_from_guides = sorted(fid for fid, g in guides.items()
                           if g.get("registered_method_count") == 0)
_q_src = open(os.path.join(ROOT, "Site/src/pages/questions/index.astro"),
              encoding="utf-8").read()
check("Questions page zero-method field count is data-derived (AUD40-04)",
      _zero_method_fields == _zero_from_guides
      and "27 fields have no registered" not in _q_src
      and "fieldsWithNoRegisteredMethods" in _q_src,
      "zero-method fields: " + ", ".join(_zero_method_fields))

print()
if failures:
    print("FAILED: %d check(s)" % len(failures))
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("ALL CURRENT-RELEASE REGRESSION CHECKS PASSED")
