"""Generate Site/src/data and Site/public/search-index.json from CONTENT-RELEASE-1.11.

Stage 6 / Build Mode. This is the ONLY website data generator.

Authority policy
----------------
The sole authoritative current-data source is:
    Data/Releases/CONTENT-RELEASE-1.11/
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
RELEASE = os.path.join(ROOT, "Data", "Releases", "CONTENT-RELEASE-1.11")
RELEASE_ID = "CONTENT-RELEASE-1.11"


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
        raise SystemExit("CONTENT-RELEASE-1.11 checksum mismatch; aborting: " + ", ".join(bad[:10]))
    self_hash_file = os.path.join(RELEASE, "MANIFEST_SELF_SHA256.txt")
    if os.path.exists(self_hash_file):
        declared = open(self_hash_file, encoding="utf-8").read().strip().split()[0]
        actual = sha256(os.path.join(RELEASE, "RELEASE_MANIFEST.json"))
        if declared != actual:
            raise SystemExit("CONTENT-RELEASE-1.11 manifest self-checksum mismatch; aborting")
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
def _public_phase(text):
    out = text
    out = out.replace("listed in Phase 2 Research Activity dimension",
                      "listed in the source faculty profile's research-activity record")
    out = out.replace("from Phase 1 faculty table", "from the source faculty table")
    out = out.replace("title not stated in the Phase 2 profile",
                      "title not stated in the source faculty profile")
    out = out.replace("Reconciled in Phase 3:", "Reconciled:")
    out = out.replace("publication-title match Iteration", "publication-title match: Iteration")
    # Case-insensitive with the digit anchor kept: ordinary scientific uses
    # of "phase" without a following project number are untouched (census:
    # no phase+digit in claim statements or beginner summaries).
    out = re.sub(r"Phase 1\.1", "earlier", out, flags=re.IGNORECASE)
    out = re.sub(r"Phase 2", "source profile", out, flags=re.IGNORECASE)
    out = re.sub(r"Phase 1", "earlier", out, flags=re.IGNORECASE)
    out = re.sub(r"Phase 3", "final synthesis", out, flags=re.IGNORECASE)
    return out


def _public_batch(text):
    # Iteration 44 (R-04): "in this batch" is internal production wording for
    # "in the sources consulted when this collection was assembled". The
    # replacements preserve meaning and grammar; scientific uses of "batch"
    # (batch reactor, fed-batch) never match because the match requires the
    # exact phrase "in this batch" / "No source in this batch".
    if not isinstance(text, str) or not text:
        return text

    def _no_source(m):
        return ("No consulted source" if m.group(0)[0].isupper()
                else "no consulted source")

    out = re.sub(r"[Nn]o source in this batch", _no_source, text)

    def _in_batch(m):
        return ("In the sources consulted for this collection"
                if m.group(0)[0].isupper()
                else "in the sources consulted for this collection")

    return re.sub(r"[Ii]n this batch", _in_batch, out)


def _public_body(text):
    # Iteration 44 (R-04): derived field-document bodies get the phase/batch
    # hygiene plus internal file-path and quality-gate wording replacements.
    # Scientific prose is otherwise untouched; front matter is handled by the
    # caller separately and is not rendered as body text.
    out = _public_batch(_public_phase(text))
    out = re.sub(r"Data/registry/[A-Za-z0-9_]+\.json",
                 "the collection's source records", out)
    out = re.sub(r"Data/taxonomy/[A-Za-z0-9_]+\.json", "this collection", out)
    out = re.sub(r"Data/Releases/\S+", "this collection", out)
    # Front-matter coverage variants (search-index field text only; the
    # rendered body instances are handled by the exact rule below):
    # "all ten (earlier/Phase 1) quality gates are met" is internal
    # production vocabulary, replaced with the same plain wording.
    out = re.sub(r"\b(?:all|the) ten (?:earlier\s+|Phase\s+1\s+)?quality gates are\s+met",
                 "the collection's documentation checks are met", out, flags=re.I)
    out = re.sub(r"is `COMPLETE` at the earlier depth standard: all (five|six) "
                 r"subfields carry claim-level evidence and all ten quality "
                 r"gates are met from the retrieved sources",
                 r"is marked `COMPLETE`: all \1 subfields carry claim-level "
                 r"evidence and the collection's documentation checks are met "
                 r"from the retrieved sources", out)
    # Iteration 50: machine status tokens embedded in derived field-doc
    # prose are presentation vocabulary, not scientific content. The
    # sentinel means exactly "no citable data in the consulted sources";
    # question-status parentheticals ("(`QST-…`, OPEN)") read in words.
    # Canonical release documents are untouched; this derived copy only.
    out = out.replace("NO_CITABLE_DATA_FOUND",
                      "no citable data in the consulted sources")
    out = re.sub(r"\bPARTLY_ADDRESSED\b", "partly addressed", out)
    out = re.sub(r"([,—]\s*)OPEN(?=\s*\))", r"\1open", out)
    return out


def _public_text(text, collapse=True):
    if not isinstance(text, str) or not text:
        return text
    out = _public_batch(_public_phase(text))
    # Iteration 41 (AUD40-01): review-stage prefixes such as
    # "STAGE 5.3 / PC-0011: ..." and standalone review IDs ("PC-0009: ...")
    # are internal workflow tags. All patterns in this function require a
    # digit/ID anchor, so ordinary scientific uses of stage/phase/iteration
    # (e.g. "liquid phase", "first stage") are never touched; a census of
    # claim statements and beginner summaries found zero digit-anchored
    # scientific uses. Sentence-initial removals capitalise the exposed word.
    out = re.sub(r"(^|\.\s+)STAGE\s*[\d.]+\s*/\s*PC-\d{3,4}\s*:\s*([a-z])",
                 lambda m: m.group(1) + m.group(2).upper(), out, flags=re.IGNORECASE)
    out = re.sub(r"\bSTAGE\s*[\d.]+\s*/\s*PC-\d{3,4}\s*:\s*", "", out, flags=re.IGNORECASE)
    out = re.sub(r"(^|\.\s+)PC-\d{3,4}\s*:\s*([a-z])",
                 lambda m: m.group(1) + m.group(2).upper(), out, flags=re.IGNORECASE)
    out = re.sub(r"\bPC-\d{3,4}\s*:\s*", "", out, flags=re.IGNORECASE)
    out = re.sub(r"\s*\bPC-\d{3,4}\b", "", out, flags=re.IGNORECASE)
    out = re.sub(r"cross-reference table Iteration \d+ \([^)]*\):\s*",
                 "cross-reference table: ", out, flags=re.IGNORECASE)
    out = re.sub(r"BIBLIO-ADJUDICATED \(CORR-\d+\):\s*", "", out, flags=re.IGNORECASE)
    out = re.sub(r"Iteration \d+ \((CONTENT-RELEASE-[^)]+)\)", r"\1", out, flags=re.IGNORECASE)
    # Date-anchored inspection stamps ("ITERATION 16 (2026-12-17): ...") keep
    # their date; only the workflow token is removed.
    out = re.sub(r"\bIteration\s+\d+\s*\((\d{4}-\d{2}-\d{2})\)\s*:\s*",
                 r"(\1): ", out, flags=re.IGNORECASE)
    # Sentence-initial removals capitalise the exposed word; mid-sentence
    # removals (below) leave following case untouched, so abbreviations in
    # locator fragments (pp., Fig., e.g.) are never altered.
    out = re.sub(r"^Iteration \d+\s*\([^)]*\)\s*:\s*([a-z])",
                 lambda m: m.group(1).upper(), out, flags=re.IGNORECASE)
    out = re.sub(r"(\.\s+)Iteration \d+\s*\([^)]*\)\s*:\s*([a-z])",
                 lambda m: m.group(1) + m.group(2).upper(), out, flags=re.IGNORECASE)
    out = re.sub(r"^Iteration \d+\s*:\s*([a-z])",
                 lambda m: m.group(1).upper(), out, flags=re.IGNORECASE)
    out = re.sub(r"(\.\s+)Iteration \d+\s*:\s*([a-z])",
                 lambda m: m.group(1) + m.group(2).upper(), out, flags=re.IGNORECASE)
    out = re.sub(r"Iteration \d+\s*\([^)]*\)\s*:\s*", "", out, flags=re.IGNORECASE)
    out = re.sub(r"Iteration \d+\s*:\s*", "", out, flags=re.IGNORECASE)
    out = re.sub(r"\s*\(Iteration \d+[^)]*\)", "", out, flags=re.IGNORECASE)
    out = re.sub(r"\s*\(CORR-\d+(?:,\s*Iteration \d+)?\)", "", out, flags=re.IGNORECASE)
    out = re.sub(r"\s*\(AUD\d+-\d+\)", "", out, flags=re.IGNORECASE)
    # Bare digit-anchored forms ("in Iteration 33", "Stage 1") also occur
    # in the note corpus and are workflow tags there. A census of the
    # scientific corpora this function touches (claim statements, beginner
    # summaries, field documents) found zero digit-anchored scientific uses
    # of stage/phase/iteration, while every digit-anchored occurrence in
    # the note fields was a workflow tag; the digit anchor is therefore the
    # contextual discriminator, and undigitised scientific wording
    # ("liquid phase", "first stage", "two-stage") is never affected.
    out = re.sub(r"\bIteration \d+\b", "", out, flags=re.IGNORECASE)
    out = re.sub(r"\bCORR-\d+\b", "", out, flags=re.IGNORECASE)
    out = re.sub(r"\bAUD\d+-\d+\b", "", out, flags=re.IGNORECASE)
    out = re.sub(r"Stage[-\s]\d+(?:\.\d+)?", "", out, flags=re.IGNORECASE)
    # Iteration 44 (R-04): release-history prefixes in note fields
    # ("CONTENT-RELEASE-1.1: sole publication evidence...", "Sourced in
    # CONTENT-RELEASE-1.6 to SRC-...") are internal production history.
    # The scientific substance that follows is preserved verbatim. These
    # rules run only inside this note-field sanitiser, never on
    # template-generated provenance lines (About/Datasets/release footer).
    # Adjudication outcomes stated in the present tense (Iteration 44,
    # R-04): "PRIMARY downgraded/withdrawn" narrates a tier change; the
    # recorded tier itself is unchanged and the basis sentence that
    # follows is preserved verbatim.
    out = out.replace("; PRIMARY downgraded.",
                      "; PRIMARY is not retained on this evidence alone.")
    out = out.replace("PRIMARY withdrawn —", "PRIMARY not retained —")
    out = out.replace("PRIMARY withdrawn -", "PRIMARY not retained -")
    out = re.sub(r"\bin CONTENT-RELEASE-[\d.]+\s+", "", out)
    out = re.sub(r"\bCONTENT-RELEASE-[\d.]+\s+to\s+", "to ", out)
    out = re.sub(r"\s*\bCONTENT-RELEASE-[\d.]+:\s*", " ", out)
    out = re.sub(r"\s+in\s*\)", ")", out)
    out = re.sub(r"\(\s*\)", "", out)
    if collapse:
        out = re.sub(r"[ \t]+", " ", out)
    out = re.sub(r"\s+in\s*([.;,:])", r"\1", out)
    out = re.sub(r"\s+in\s*$", "", out.strip())
    out = re.sub(r" ([.,;:])", r"\1", out)
    out = out.strip()
    out = re.sub(r"^[:;,\s]+", "", out)
    # Capitalise a string-initial lowercase word of sentence length only:
    # short leading tokens are abbreviations/fragments (npj, pp.) and keep
    # their recorded casing.
    _first_word = re.match(r"[A-Za-z]+", out)
    if out and out[0].islower() and _first_word and len(_first_word.group(0)) >= 4:
        out = out[0].upper() + out[1:]
    return out


def _sanitise_fields(records, field_names):
    for _rec in records or []:
        if not isinstance(_rec, dict):
            continue
        for _f in field_names:
            _v = _rec.get(_f)
            if isinstance(_v, str):
                _rec[_f] = _public_text(_v)
            elif isinstance(_v, list):
                _rec[_f] = [_public_text(x) if isinstance(x, str) else x for x in _v]


def _sanitise_strings(obj):
    if isinstance(obj, str):
        return _public_text(obj)
    if isinstance(obj, dict):
        return {k: _sanitise_strings(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_sanitise_strings(v) for v in obj]
    return obj


def _sanitise_keys(obj, key_names):
    if isinstance(obj, dict):
        return {k: (_public_text(v) if k in key_names and isinstance(v, str)
                    else [_public_text(x) if isinstance(x, str) else x for x in v]
                    if k in key_names and isinstance(v, list)
                    else _sanitise_keys(v, key_names))
                for k, v in obj.items()}
    if isinstance(obj, list):
        return [_sanitise_keys(v, key_names) for v in obj]
    return obj


_sanitise_fields(files["pubs"], ["attribution_note", "authorship_note",
                                 "notes_source", "research_topic_source"])
_sanitise_fields(files["publinks"], ["attribution_note", "audit_note"])
_sanitise_fields(files["claims"], ["notes"])


def _sanitise_fields_batch(records, field_names):
    # Iteration 44 (R-04): narrow batch-wording hygiene for fields whose
    # scientific wording must otherwise remain verbatim (claim statements
    # and locators, topic descriptions).
    for _rec in records or []:
        if not isinstance(_rec, dict):
            continue
        for _f in field_names:
            if isinstance(_rec.get(_f), str):
                _rec[_f] = _public_batch(_rec[_f])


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
_BASIS_WORDS = {
    "AUTHORSHIP_PARTIALLY_VERIFIED": "partially verified authorship",
    "AUTHORSHIP_VERIFIED": "verified authorship",
    "PLACEHOLDER_DOI_CONFIRMED": "placeholder DOI confirmed",
    "AUTHORSHIP_AMBIGUOUS": "ambiguous authorship",
    "AUTHORSHIP_UNVERIFIABLE": "authorship not verified",
    "RETAIN_PRIMARY": "primary link retained",
}
def _basis_words(_b):
    for _code, _words in _BASIS_WORDS.items():
        _b = _b.replace(_code, _words)
    return _b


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
        "Derived website view: count of canonical CONTENT-RELEASE-1.11 faculty_field_links "
        "records of any tier whose faculty belongs to this institution."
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
semantics["note"] = ("Copied from CONTENT-RELEASE-1.11/AUDIT_OVERLAY.json. claim_audit_status is "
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
             "CONTENT-RELEASE-1.11. Most source checks are metadata-level (publisher page, "
             "Crossref, index); only a small minority record full-text or abstract checks."),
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
    "data_source": "Data/Releases/CONTENT-RELEASE-1.11/",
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
    "note": ("All counts are recomputed from CONTENT-RELEASE-1.11 canonical records; they are "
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
    confidences = capids([str(a.get("confidence", "")).upper() for a in
                          f.get("primary_fields", []) + f.get("secondary_fields", [])
                          + f.get("occasional_fields", []) if a.get("confidence")])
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
    edu_pkg = json.load(open(_edu_path, encoding="utf-8"))
except Exception:
    edu_pkg = None
edu_by_id = {e["id"]: e for e in (edu_pkg or {}).get("entries", [])}


def _norm_simple(s):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).split())


def _def_expansions(name, definition):
    """Acronym expansions stated verbatim at the head of a canonical
    vocabulary definition, in either order: 'Computational fluid
    dynamics (CFD): ...' (name is the acronym) or 'Redox-flow battery
    (RFB): ...' (name is the expansion). Only the recorded wording is
    reused; nothing is inferred beyond the definition's own head."""
    out = []
    d = str(definition or "").strip()
    nname = _norm_simple(name)
    m = re.match(r"^(.{3,90}?)\s*\(([^)]{1,40})\)\s*:", d)
    if m:
        head, paren = m.group(1).strip(), m.group(2).strip()
        if _norm_simple(paren) == nname and _norm_simple(head) != nname:
            out.append(head)
        elif _norm_simple(head) == nname and _norm_simple(paren) != nname:
            out.append(paren)
        elif _norm_simple(paren) in nname.split() and _norm_simple(head) != nname:
            out.append(head)
    return out


def _vocab_aliases(rec):
    """Recorded vocabulary aliases for search, minus internal working
    IDs (e.g. 'MTH-BI-NEW-01', 'MTH-PS-03') which are production labels,
    not public names, plus definition-head expansions."""
    out = []
    for a in rec.get("aliases") or []:
        a = str(a)
        if re.match(r"^MTH-[A-Z]+-(NEW-)?\d+$", a):
            continue
        if _norm_simple(a) != _norm_simple(rec.get("name")):
            out.append(a)
    out += _def_expansions(rec.get("name", ""), rec.get("definition", ""))
    return list(dict.fromkeys(out))


def _edu_search_text(entry):
    if not entry:
        return ""
    parts = [entry.get("intuitive_summary", ""), entry.get("educational_explanation", ""),
             entry.get("operating_principle", ""), entry.get("engineering_purpose", "")]
    return clean(" ".join(p for p in parts if p), 1200)


for m in files["vocab"].get("methods", []):
    fid_list = capids(fields_by_related[m["id"]])
    edu = edu_by_id.get(m["id"]) if edu_by_id else None
    sub = "Research method · " + str(m.get("kind", ""))
    if edu:
        sub += " · Educational explanation (Layer 1.2" + (" draft" if edu.get("education_status") == "fragment_draft" else "") + ")"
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
        sub += " · Educational explanation (Layer 1.2)"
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
                     "publication", "trend", "claim", "source", "method", "technology", "application", "guide"]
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
    # Iteration 50: markup characters above become spaces, so an inline
    # code ID in parentheses ("(`FLD-RE-07`)") would render "( FLD-RE-07 )".
    # Re-join parenthesis boundaries before collapsing whitespace.
    text = re.sub(r"\(\s+", "(", text)
    text = re.sub(r"\s+\)", ")", text)
    text = re.sub(r"\s+([,.;:])", r"\1", text)
    # Iteration 50: marker removal can leave ",." (comma only separated
    # two removed markers); the sentence continues with ".".
    text = re.sub(r"[,;:]\s*\.(?!\d)", ".", text)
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


def _detail_text(t):
    # Iteration 44 (R-04): guide detail strings strip bracketed citation
    # markers (e.g. a definition ending "[CLM-PS00029]") so no literal
    # bracket ID reaches a rendered list; the cited claim stays linked
    # from the field document's own reference handling.
    t = re.sub(r"\[(?:CLM|SRC|QST)-[A-Za-z0-9_-]+\]", "", str(t or ""))
    return " ".join(t.split())


def _subfield_scope(section_c, sub_id, sub_name, topic_names):
    # Iteration 44 (R-05): verbatim scope phrase for one indicative
    # subfield, taken from the parent field document's Section C line
    # that names the subfield (table cell or bullet text). No prose is
    # authored here; when the line only names a topic, the topic name
    # is the scope fallback. Returns "" when no usable phrase exists.
    if not section_c or not sub_id:
        return ""
    lines = [l.strip() for l in section_c.splitlines() if l.strip()]
    hit = None
    for l in lines:
        if sub_id in l:
            hit = l
            break
    if hit is None and sub_name:
        for l in lines:
            if re.search(r"\b" + re.escape(sub_name) + r"\b", l, re.I):
                hit = l
                break
    if hit is None:
        return ""
    def _clean(t):
        t = t.replace("**", "").replace("`", "")
        t = re.sub(r"^-\s+", "", t)
        t = re.sub(r"^" + re.escape(sub_id) + r"\s+", "", t)
        if sub_name and t.lower().startswith(sub_name.lower()):
            t = t[len(sub_name):]
        t = re.sub(r"^[\s—–\-:]+", "", t)
        t = re.sub(r"\[(?:CLM|SRC|QST)-[A-Za-z0-9_-]+\]", "", t)
        t = re.sub(r"\((?:TOP|QST|CLM|SRC|SUB|FLD)-[^)]*\)", "", t)
        t = re.sub(r"[#*]", "", t)
        t = re.sub(r"\s+", " ", t).strip(" -|")
        t = re.sub(r"\s+([,.;])", r"\1", t).strip()
        return t

    scope = ""
    if hit.startswith("|"):
        cells = [c.strip() for c in hit.strip("|").split("|") if c.strip()]
        # Scope is usually the last cell, but some documents add an
        # Evidence column of bracketed claim IDs after it: take the
        # first cell (right to left, past the ID/name columns) that
        # cleans to real text; a lone TOP- id falls back to topic name.
        for cand in reversed(cells[1:]) if len(cells) >= 3 else [hit]:
            cleaned = _clean(cand)
            if re.fullmatch(r"(?:TOP|QST)-[A-Z0-9-]+", cleaned or ""):
                m = re.search(r"\b(TOP-[A-Z]{2}-\d+)\b", cand)
                scope = topic_names.get(m.group(1), "") if m else ""
                break
            if cleaned:
                scope = cleaned
                break
    else:
        scope = _clean(hit)
    if not scope:
        m = re.search(r"\b(TOP-[A-Z]{2}-\d+)\b", hit)
        scope = topic_names.get(m.group(1), "") if m else ""
    if len(scope) > 260:
        scope = scope[:260].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    if scope and scope[0].islower():
        scope = scope[0].upper() + scope[1:]
    return scope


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
    method_ids = [x for x in relations_by_from[fid] if x.startswith("MTH-")]
    tech_ids = [x for x in relations_by_from[fid] if x.startswith("TEC-")]
    vocab = files["vocab"]
    method_lookup = {m["id"]: m for m in vocab.get("methods", [])}
    tech_lookup = {m["id"]: m for m in vocab.get("technologies", [])}
    method_rows = [{"id": x, "name": method_lookup.get(x, {}).get("name", x),
                    "detail": short(_detail_text(method_lookup.get(x, {}).get("definition", "")), 160)}
                   for x in capids(method_ids, 6)]
    # Iteration 44 (R-02): vocabulary technologies carry "definition", not
    # "description"; reading the wrong key left every technology detail
    # empty ("no description recorded") despite recorded definitions.
    tech_rows = [{"id": x, "name": tech_lookup.get(x, {}).get("name", x),
                  "detail": short(_detail_text(tech_lookup.get(x, {}).get("definition", "")
                                                or tech_lookup.get(x, {}).get("description", "")), 160)}
                 for x in capids(tech_ids, 6)]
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
    open(os.path.join(content_out, os.path.basename(p)), "w", encoding="utf-8").write(
        "---\n" + "\n".join(out) + "\n---" + _public_body(body))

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
def _gloss_text(rec):
    # Light cleaning only (markers/whitespace): hyphens and slashes in
    # the canonical wording are preserved, unlike the search `clean()`.
    d = str(rec.get("definition") or rec.get("description") or "")
    d = re.sub(r"\[(?:CLM|SRC|QST|SUB|FLD|TOP|MTH|TEC|PRC|APP)-[A-Za-z0-9_-]+\]", " ", d)
    d = re.sub(r"\s+", " ", d).strip()
    if len(d.split()) < 15:
        return ""
    head, sep, rest = d.partition(": ")
    if sep and len(head.split()) <= 12 and len(head) <= 130:
        d = rest
    d = re.sub(r"\s*\([^)]*\b(?:19|20)\d{2}\)\s*\.?\s*$", "", d).strip()
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", d) if s.strip()]
    gloss = " ".join(sentences[:2])
    if len(gloss.split()) > 55 and sentences:
        gloss = sentences[0]
    gloss = gloss.strip().rstrip(".")
    if not gloss:
        return ""
    return gloss[0].upper() + gloss[1:] + "."


term_glosses = {
    "release_id": RELEASE_ID,
    "note": ("Derived by the website builder from canonical vocabulary "
             "definitions in CONTENT-RELEASE-1.11. Only records whose "
             "definition is a substantive statement (>=15 words) publish "
             "a gloss; scope-phrase and limitation-only records publish "
             "none. Gloss text is the record's own definition (head label "
             "and trailing citation removed), never authored prose."),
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

# --- Iteration 56: shortlist comparison index (Site/public/compare-index.json) ---
# One compact entry per shortlistable record (field, subfield, method,
# technology, topic, question), built ONLY from the derived public data
# dumped above (Site/src/data/*.json) -- the same values the record pages
# render -- so the comparison view can never drift from the pages it links
# to. Direct definition/scope text, registered relations, document-named
# (unregistered) mentions, parent-field context and recorded counts are
# kept in separate fields; the client renders them with those labels and
# plain status words. No record is scored, ranked or recommended, and no
# text is authored here: every excerpt is the record's own recorded wording
# with citation brackets removed, capped, with the full text on the record
# page. Statuses travel as codes; plain labels are a presentation-layer
# mapping in the compare page (same pattern as Search).
def _cmp_load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def _cmp_text(t, limit=360):
    s = re.sub(r"\[(?:CLM|SRC|QST)-[^\]]+\]", " ", str(t or ""))
    # Same presentation-vocabulary layer as _public_body (Iteration 50):
    # machine tokens embedded in prose read in plain words here.
    s = s.replace("NO_CITABLE_DATA_FOUND", "no citable data in the consulted sources")
    s = re.sub(r"\bPARTLY_ADDRESSED\b", "partly addressed", s)
    s = " ".join(s.split())
    if len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0].rstrip(" ,;:") + "\u2026"
    return s


def _cmp_first_sentences(t, count=2, limit=360):
    s = re.sub(r"\[(?:CLM|SRC|QST)-[^\]]+\]", " ", str(t or ""))
    s = s.replace("NO_CITABLE_DATA_FOUND", "no citable data in the consulted sources")
    s = re.sub(r"\bPARTLY_ADDRESSED\b", "partly addressed", s)
    s = " ".join(s.split())
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"])", s)
    out = " ".join(parts[:count]).strip()
    if len(out) > limit:
        out = out[:limit].rsplit(" ", 1)[0].rstrip(" ,;:") + "\u2026"
    return out


def _cmp_item(rid, title, href):
    return {"id": rid, "title": title, "href": href}


_cf = _cmp_load("fields.json")
_cdom = {d["id"]: d.get("name", d["id"]) for d in _cmp_load("domains.json")}
_cfield = {f["id"]: f for f in _cf}
_cstatus = _cmp_load("field_status.json")
_cguides = _cmp_load("field_guides.json")
_cscopes = _cmp_load("subfield_scopes.json")
_ctopics = _cmp_load("topics.json")
_ctopic = {t["id"]: t for t in _ctopics}
_cquestions = _cmp_load("questions.json")
_cclaims = _cmp_load("claims.json")
_caudit = _cmp_load("audit_semantics.json")
_cclaim_status = _caudit.get("claim_audit_status") or {}
_csources = {s["id"]: s for s in _cmp_load("sources.json")}
_cvocab = _cmp_load("vocab.json")
_cmethods = _cvocab.get("methods", [])
_ctechs = _cvocab.get("technologies", [])
_cmethod = {m["id"]: m for m in _cmethods}
_ctech = {m["id"]: m for m in _ctechs}
_capps = {a["id"]: a.get("name", a["id"]) for a in _cvocab.get("applications", [])}
_cfaculty = {f["id"]: f for f in _cmp_load("faculty.json")}
_clinks_by_field = collections.defaultdict(list)
for _l in _cmp_load("links.json"):
    _clinks_by_field[_l["field_id"]].append(_l)
_crels = _cmp_load("relations.json")
_cedu = {}
try:
    _cedu = {e["id"]: e for e in _cmp_load("educational-layer-1.2.json").get("entries", [])}
except Exception:
    _cedu = {}
_cclaims_by_target = collections.defaultdict(list)
for _c in _cclaims:
    _cclaims_by_target[_c.get("target_id", "")].append(_c)
_cquestions_by_topic = collections.defaultdict(list)
for _q in _cquestions:
    _cquestions_by_topic[_q.get("topic_id", "")].append(_q)
_ctopics_by_field = collections.defaultdict(list)
for _t in _ctopics:
    _ctopics_by_field[_t.get("field_id", "")].append(_t)


def _cmp_src_items(ids, cap=4):
    out, seen = [], set()
    for sid in ids:
        if sid in seen or sid not in _csources:
            continue
        seen.add(sid)
        out.append(_cmp_item(sid, _csources[sid].get("title", sid), "sources/" + sid + "/"))
        if len(out) >= cap:
            break
    return out


def _cmp_claim_rows(claim_list, cap=3):
    out = []
    for c in claim_list[:cap]:
        out.append({"id": c["id"], "title": _cmp_text(c.get("statement", ""), 150),
                    "statusCode": _cclaim_status.get(c["id"], "") or None,
                    "href": "claims/" + c["id"] + "/"})
    return out


def _cmp_status_counts(claim_list):
    counts = {}
    for c in claim_list:
        code = _cclaim_status.get(c["id"])
        if code:
            counts[code] = counts.get(code, 0) + 1
    return counts


def _cmp_field_questions(fid):
    tids = {t["id"] for t in _ctopics_by_field.get(fid, [])}
    return [q for q in _cquestions if q.get("topic_id") in tids]


def _cmp_q_items(qs, cap=6):
    return [{"id": q["id"], "title": q.get("statement", ""),
             "statusCode": q.get("status") or None,
             "href": "questions/" + q["id"] + "/"} for q in qs[:cap]]


def _cmp_guide_items(rows, kind, cap=8):
    route = "methods/" if kind == "method" else "technologies/"
    return [_cmp_item(r["id"], r.get("name", r["id"]), route + r["id"] + "/") for r in (rows or [])[:cap]]


def _cmp_id_items(ids, lookup, route, cap=8):
    return [_cmp_item(i, lookup.get(i, {}).get("name", i), route + i + "/") for i in (ids or [])[:cap]]


def _cmp_apps_for(fids):
    out, seen = [], set()
    for r in _crels:
        if r.get("relation") == "serves_application" and r.get("from_id") in fids:
            aid = r.get("to_id", "")
            if aid and aid not in seen:
                seen.add(aid)
                out.append(_cmp_item(aid, _capps.get(aid, aid), "applications/#" + aid))
    return out


def _cmp_researchers_direct(fid, cap=8):
    rows = _clinks_by_field.get(fid, [])
    by_tier = {}
    for l in rows:
        by_tier[l.get("tier", "")] = by_tier.get(l.get("tier", ""), 0) + 1
    named = []
    for l in rows:
        p = _cfaculty.get(l["faculty_id"])
        if p:
            named.append({"id": p["id"], "title": p.get("name", p["id"]),
                          "href": "faculty/" + p["id"] + "/", "tierCode": l.get("tier") or None})
    named.sort(key=lambda x: x["title"].lower())
    return {"mode": "direct", "total": len(rows), "byTier": by_tier, "items": named[:cap]}


def _cmp_researchers_parent(fid):
    rows = _clinks_by_field.get(fid, [])
    return {"mode": "parent", "total": len(rows), "byTier": {}, "items": []}


def _cmp_empty_rel():
    return {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0,
            "parent": [], "parentTotal": 0}


def _cmp_parent_rel(fid):
    g = _cguides.get(fid) or {}
    rel = _cmp_empty_rel()
    rel["parent"] = _cmp_guide_items(g.get("methods"), "method", 6)
    rel["parentTotal"] = int(g.get("registered_method_count") or len(g.get("methods") or []))
    return rel


_cmp_records = {}

for _f in _cf:
    _fid = _f["id"]
    _g = _cguides.get(_fid) or {}
    _dom_id = _f.get("domain_id", "")
    _subs = _f.get("indicative_subfields") or []
    _sub_ids = [s["id"] for s in _subs]
    _direct = list(_cclaims_by_target.get(_fid, []))
    _subclaims = [c for sid in _sub_ids for c in _cclaims_by_target.get(sid, [])]
    _linked = _direct + _subclaims
    _src_ids = []
    for _c in _linked:
        for _s in _c.get("source_ids") or []:
            if _s not in _src_ids:
                _src_ids.append(_s)
    _beginner = ((_g.get("beginner_summary") or {}).get("text") or "")
    _covers_text = _cmp_first_sentences(_beginner, 2, 360)
    _covers_kind = "sectionA" if _covers_text else "scopeDesign"
    if not _covers_text:
        _covers_text = _cmp_text(_f.get("scope_design", ""), 360)
    _rels_m = _cmp_empty_rel()
    _rels_m["registered"] = _cmp_guide_items(_g.get("methods"), "method", 8)
    _rels_m["registeredTotal"] = int(_g.get("registered_method_count") or len(_g.get("methods") or []))
    _rels_m["docOnly"] = _cmp_id_items(_g.get("doc_methods_unregistered"), _cmethod, "methods/", 8)
    _rels_m["docOnlyTotal"] = len(_g.get("doc_methods_unregistered") or [])
    _rels_t = _cmp_empty_rel()
    _rels_t["registered"] = _cmp_guide_items(_g.get("technologies"), "technology", 8)
    _rels_t["registeredTotal"] = int(_g.get("registered_technology_count") or len(_g.get("technologies") or []))
    _rels_t["docOnly"] = _cmp_id_items(_g.get("doc_technologies_unregistered"), _ctech, "technologies/", 8)
    _rels_t["docOnlyTotal"] = len(_g.get("doc_technologies_unregistered") or [])
    _fqs = _cmp_field_questions(_fid)
    _ftopics = _ctopics_by_field.get(_fid, [])
    _trends = []
    for _tr in (_g.get("trends") or [])[:5]:
        _trends.append({"id": _tr["id"], "title": _tr.get("title", _tr["id"]),
                        "statusCode": ((_g.get("trend_classifications") or {}).get(_tr["id"])) or None,
                        "href": "trends/" + _tr["id"] + "/"})
    _rel_fields, _seen_rf = [], set()
    for _r in _crels:
        if _r.get("relation") == "related_to" and _r.get("from_id") == _fid and str(_r.get("to_id", "")).startswith("FLD-"):
            _o = _r["to_id"]
            if _o not in _seen_rf and _o in _cfield:
                _seen_rf.add(_o)
                _rel_fields.append(_cmp_item(_o, _cfield[_o].get("name", _o), "fields/" + _o + "/"))
    _cmp_records[_fid] = {
        "id": _fid, "type": "field", "title": _f.get("name", _fid), "href": "fields/" + _fid + "/",
        "domain": {"id": _dom_id, "name": _cdom.get(_dom_id, _dom_id)} if _dom_id else None,
        "parentField": None, "parentTopic": None, "kindCode": None,
        "docStatusCode": _cstatus.get(_fid) or None, "questionStatusCode": None,
        "covers": {"kind": _covers_kind, "text": _covers_text, "note": _cmp_text(_f.get("scope_design", ""), 200) or None},
        "purpose": None, "limitationsText": None, "explanationKind": None, "applicationsText": None,
        "evidence": {"directClaims": len(_direct), "subfieldClaims": len(_subclaims),
                     "linkedClaims": len(_linked), "linkedSources": len(_src_ids),
                     "statusCounts": _cmp_status_counts(_linked)},
        "researchers": _cmp_researchers_direct(_fid),
        "methods": _rels_m, "technologies": _rels_t,
        "registeringFields": {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0},
        "topics": {"items": [_cmp_item(t["id"], t.get("name") or t["id"], "topics/" + t["id"] + "/") for t in _ftopics[:6]],
                   "mode": "direct", "total": len(_ftopics)},
        "questions": {"items": _cmp_q_items(_fqs, 6), "mode": "direct", "total": len(_fqs)},
        "applications": {"items": _cmp_apps_for({_fid})[:8], "mode": "direct",
                         "total": len(_cmp_apps_for({_fid}))},
        "trends": {"items": _trends, "total": int(_g.get("trend_count") or len(_trends))},
        "relatedFields": {"items": _rel_fields[:6], "total": len(_rel_fields)},
        "claimsSample": _cmp_claim_rows(_linked, 3),
        "sources": {"items": _cmp_src_items(_src_ids, 4), "total": len(_src_ids)},
    }

for _f in _cf:
    _fid = _f["id"]
    _g = _cguides.get(_fid) or {}
    _dom_id = _f.get("domain_id", "")
    _parent = {"id": _fid, "title": _f.get("name", _fid), "href": "fields/" + _fid + "/"}
    _parent_methods = _cmp_parent_rel(_fid)
    _parent_techs = _cmp_empty_rel()
    _parent_techs["parent"] = _cmp_guide_items(_g.get("technologies"), "technology", 6)
    _parent_techs["parentTotal"] = int(_g.get("registered_technology_count") or len(_g.get("technologies") or []))
    _parent_questions = _cmp_field_questions(_fid)
    _parent_topics = _ctopics_by_field.get(_fid, [])
    _parent_apps = _cmp_apps_for({_fid})
    for _s in (_f.get("indicative_subfields") or []):
        _sid = _s["id"]
        _direct = list(_cclaims_by_target.get(_sid, []))
        _src_ids = []
        for _c in _direct:
            for _x in _c.get("source_ids") or []:
                if _x not in _src_ids:
                    _src_ids.append(_x)
        _siblings = [o for o in (_f.get("indicative_subfields") or []) if o["id"] != _sid]
        _scope = _cmp_text(_cscopes.get(_sid, ""), 360)
        _cmp_records[_sid] = {
            "id": _sid, "type": "subfield", "title": _s.get("name", _sid), "href": "subfields/" + _sid + "/",
            "domain": {"id": _dom_id, "name": _cdom.get(_dom_id, _dom_id)} if _dom_id else None,
            "parentField": _parent, "parentTopic": None, "kindCode": None,
            "docStatusCode": None, "questionStatusCode": None,
            "covers": {"kind": "sectionC" if _scope else "none", "text": _scope, "note": None},
            "purpose": None, "limitationsText": None, "explanationKind": None, "applicationsText": None,
            "evidence": {"directClaims": len(_direct), "directSources": len(_src_ids),
                         "statusCounts": _cmp_status_counts(_direct)},
            "researchers": _cmp_researchers_parent(_fid),
            "methods": _parent_methods, "technologies": _parent_techs,
            "registeringFields": {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0},
            "topics": {"items": [_cmp_item(t["id"], t.get("name") or t["id"], "topics/" + t["id"] + "/") for t in _parent_topics[:6]],
                       "mode": "parent", "total": len(_parent_topics)},
            "questions": {"items": _cmp_q_items(_parent_questions, 4), "mode": "parent",
                          "total": len(_parent_questions)},
            "applications": {"items": _parent_apps[:8], "mode": "parent", "total": len(_parent_apps)},
            "trends": {"items": [], "total": 0},
            "relatedFields": {"items": [], "total": 0},
            "claimsSample": _cmp_claim_rows(_direct, 4),
            "sources": {"items": _cmp_src_items(_src_ids, 4), "total": len(_src_ids)},
            "siblings": {"items": [_cmp_item(o["id"], o.get("name", o["id"]), "subfields/" + o["id"] + "/") for o in _siblings[:6]],
                         "total": len(_siblings)},
        }

_CMP_FRAGMENT_LEDE = {"MTH-051", "MTH-052", "MTH-053", "MTH-055"}


def _cmp_vocab_record(_rec, _kind):
    _route = "methods/" if _kind == "method" else "technologies/"
    _edu = _cedu.get(_rec["id"])
    _vocab_edu = _rec.get("educational") if not _edu else None
    _purpose_src = (_edu or {}).get("engineering_purpose") if _edu else ((_vocab_edu or {}).get("engineering_purpose"))
    _purpose_kind = None
    if _edu:
        _purpose_kind = "fragment" if _edu.get("education_status") == "fragment_draft" else "educational"
    elif _vocab_edu:
        _purpose_kind = "vocabulary"
    _expl = None
    if _edu:
        _expl = "fragment" if _edu.get("education_status") == "fragment_draft" else "promoted"
    elif _vocab_edu:
        _expl = "vocabulary"
    _def = _cmp_text(_rec.get("definition", ""), 600)
    _def_words = len(_def.split())
    if _kind == "method" and _rec["id"] in _CMP_FRAGMENT_LEDE and _edu:
        _covers = {"kind": "fragmentScope", "text": _cmp_first_sentences(_edu.get("educational_explanation", ""), 1, 360), "note": None}
    elif _def_words >= 10:
        _covers = {"kind": "definition", "text": _def, "note": None}
    elif _def:
        _covers = {"kind": "scopePhrase", "text": _def, "note": None}
    else:
        _covers = {"kind": "none", "text": "", "note": None}
    _lim_src = (_edu or {}).get("limitations") if _edu else ((_vocab_edu or {}).get("limitations"))
    _app_src = (_edu or {}).get("applications_display") if _edu else ((_vocab_edu or {}).get("applications"))
    _reg_fields = sorted({r["from_id"] for r in _crels
                          if r.get("to_id") == _rec["id"] and str(r.get("from_id", "")).startswith("FLD-")})
    _reg_items = []
    for _fid2 in _reg_fields:
        _ff = _cfield.get(_fid2)
        if _ff:
            _reg_items.append({"id": _fid2, "title": _ff.get("name", _fid2),
                               "href": "fields/" + _fid2 + "/",
                               "note": _cdom.get(_ff.get("domain_id", ""), "") or None})
    _reg_items.sort(key=lambda x: x["title"].lower())
    _guide_key = "doc_methods" if _kind == "method" else "doc_technologies"
    _doc_fields = []
    for _fid3, _gg in _cguides.items():
        if any(m.get("id") == _rec["id"] for m in (_gg.get(_guide_key) or [])) and _fid3 not in _reg_fields:
            _ff = _cfield.get(_fid3)
            if _ff:
                _doc_fields.append({"id": _fid3, "title": _ff.get("name", _fid3),
                                    "href": "fields/" + _fid3 + "/",
                                    "note": _cdom.get(_ff.get("domain_id", ""), "") or None})
    _doc_fields.sort(key=lambda x: x["title"].lower())
    return {
        "id": _rec["id"], "type": _kind, "title": _rec.get("name", _rec["id"]),
        "href": _route + _rec["id"] + "/",
        "domain": None, "parentField": None, "parentTopic": None,
        "kindCode": _rec.get("kind") or None,
        "docStatusCode": None, "questionStatusCode": None,
        "covers": _covers,
        "purpose": {"kind": _purpose_kind, "text": _cmp_text(_purpose_src, 360)} if _purpose_src and _cmp_text(_purpose_src, 360) else None,
        "limitationsText": _cmp_text(_lim_src, 360) or None,
        "explanationKind": _expl,
        "applicationsText": _cmp_text(_app_src, 360) or None,
        "evidence": {"vocabSources": len(_rec.get("source_ids") or []),
                     "registeringFields": len(_reg_items), "docOnlyFields": len(_doc_fields)},
        "researchers": {"mode": "viaFields", "total": None, "byTier": {}, "items": []},
        "methods": _cmp_empty_rel(), "technologies": _cmp_empty_rel(),
        "registeringFields": {"registered": _reg_items[:8], "registeredTotal": len(_reg_items),
                              "docOnly": _doc_fields[:8], "docOnlyTotal": len(_doc_fields)},
        "topics": {"items": [], "mode": None, "total": 0},
        "questions": {"items": [], "mode": None, "total": 0},
        "applications": {"items": [], "mode": None, "total": 0},
        "trends": {"items": [], "total": 0},
        "relatedFields": {"items": [], "total": 0},
        "claimsSample": [],
        "sources": {"items": _cmp_src_items(_rec.get("source_ids") or [], 4),
                    "total": len(_rec.get("source_ids") or [])},
    }


for _m in _cmethods:
    _cmp_records[_m["id"]] = _cmp_vocab_record(_m, "method")
for _m in _ctechs:
    _cmp_records[_m["id"]] = _cmp_vocab_record(_m, "technology")

for _t in _ctopics:
    _tid = _t["id"]
    _fid = _t.get("field_id", "")
    _ff = _cfield.get(_fid) or {}
    _dom_id = _ff.get("domain_id", "")
    _g = _cguides.get(_fid) or {}
    _tclaims = list(_cclaims_by_target.get(_tid, []))
    _tqs = _cquestions_by_topic.get(_tid, [])
    _siblings = [o for o in _ctopics_by_field.get(_fid, []) if o["id"] != _tid]
    _parent_methods = _cmp_parent_rel(_fid)
    _parent_techs = _cmp_empty_rel()
    _parent_techs["parent"] = _cmp_guide_items(_g.get("technologies"), "technology", 6)
    _parent_techs["parentTotal"] = int(_g.get("registered_technology_count") or len(_g.get("technologies") or []))
    _parent_apps = _cmp_apps_for({_fid}) if _fid else []
    _cmp_records[_tid] = {
        "id": _tid, "type": "topic", "title": _t.get("name") or _tid, "href": "topics/" + _tid + "/",
        "domain": {"id": _dom_id, "name": _cdom.get(_dom_id, _dom_id)} if _dom_id else None,
        "parentField": {"id": _fid, "title": _ff.get("name", _fid), "href": "fields/" + _fid + "/"} if _fid in _cfield else None,
        "parentTopic": None, "kindCode": None,
        "docStatusCode": None, "questionStatusCode": None,
        "covers": {"kind": "description" if _cmp_text(_t.get("description", ""), 600) else "none",
                   "text": _cmp_text(_t.get("description", ""), 600), "note": None},
        "purpose": None, "limitationsText": None, "explanationKind": None, "applicationsText": None,
        "evidence": {"questions": len(_tqs), "directClaims": len(_tclaims),
                     "sources": len(_t.get("source_ids") or []),
                     "statusCounts": _cmp_status_counts(_tclaims)},
        "researchers": _cmp_researchers_parent(_fid) if _fid else {"mode": "parent", "total": 0, "byTier": {}, "items": []},
        "methods": _parent_methods, "technologies": _parent_techs,
        "registeringFields": {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0},
        "topics": {"items": [_cmp_item(o["id"], o.get("name") or o["id"], "topics/" + o["id"] + "/") for o in _siblings[:6]],
                   "mode": "siblings", "total": len(_siblings)},
        "questions": {"items": _cmp_q_items(_tqs, 6), "mode": "direct", "total": len(_tqs)},
        "applications": {"items": _parent_apps[:8], "mode": "parent", "total": len(_parent_apps)},
        "trends": {"items": [], "total": 0},
        "relatedFields": {"items": [], "total": 0},
        "claimsSample": _cmp_claim_rows(_tclaims, 3),
        "sources": {"items": _cmp_src_items(_t.get("source_ids") or [], 4),
                    "total": len(_t.get("source_ids") or [])},
    }

for _q in _cquestions:
    _qid = _q["id"]
    _topic = _ctopic.get(_q.get("topic_id", "")) or {}
    _fid = _topic.get("field_id", "")
    _ff = _cfield.get(_fid) or {}
    _dom_id = _ff.get("domain_id", "")
    _g = _cguides.get(_fid) or {}
    _topic_claims = list(_cclaims_by_target.get(_q.get("topic_id", ""), []))
    _siblings = [o for o in _cquestions_by_topic.get(_q.get("topic_id", ""), []) if o["id"] != _qid]
    _parent_methods = _cmp_parent_rel(_fid) if _fid else _cmp_empty_rel()
    _parent_techs = _cmp_empty_rel()
    _parent_techs["parent"] = _cmp_guide_items(_g.get("technologies"), "technology", 6)
    _parent_techs["parentTotal"] = int(_g.get("registered_technology_count") or len(_g.get("technologies") or []))
    _parent_apps = _cmp_apps_for({_fid}) if _fid else []
    _cmp_records[_qid] = {
        "id": _qid, "type": "question", "title": _q.get("statement", _qid), "href": "questions/" + _qid + "/",
        "domain": {"id": _dom_id, "name": _cdom.get(_dom_id, _dom_id)} if _dom_id else None,
        "parentField": {"id": _fid, "title": _ff.get("name", _fid), "href": "fields/" + _fid + "/"} if _fid in _cfield else None,
        "parentTopic": {"id": _topic.get("id", ""), "title": _topic.get("name") or _topic.get("id", ""),
                        "href": "topics/" + _topic.get("id", "") + "/"} if _topic.get("id") else None,
        "kindCode": None,
        "docStatusCode": None, "questionStatusCode": _q.get("status") or None,
        "covers": {"kind": "statement", "text": _cmp_text(_q.get("statement", ""), 600), "note": None},
        "purpose": None, "limitationsText": None, "explanationKind": None, "applicationsText": None,
        "evidence": {"sources": len(_q.get("source_ids") or []), "topicClaims": len(_topic_claims)},
        "researchers": _cmp_researchers_parent(_fid) if _fid else {"mode": "parent", "total": 0, "byTier": {}, "items": []},
        "methods": _parent_methods, "technologies": _parent_techs,
        "registeringFields": {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0},
        "topics": {"items": [], "mode": None, "total": 0},
        "questions": {"items": _cmp_q_items(_siblings, 5), "mode": "siblings", "total": len(_siblings)},
        "applications": {"items": _parent_apps[:8], "mode": "parent", "total": len(_parent_apps)},
        "trends": {"items": [], "total": 0},
        "relatedFields": {"items": [], "total": 0},
        "claimsSample": _cmp_claim_rows(_topic_claims, 3),
        "sources": {"items": _cmp_src_items(_q.get("source_ids") or [], 4),
                    "total": len(_q.get("source_ids") or [])},
    }

_cmp_types = {}
for _rec in _cmp_records.values():
    _cmp_types[_rec["type"]] = _cmp_types.get(_rec["type"], 0) + 1
dump_compact("Site/public/compare-index.json", {
    "release": RELEASE_ID,
    "max": 6,
    "types": _cmp_types,
    "records": _cmp_records,
})

# --- Iteration 58: public Tier-3 search contexts (AUD57-05) ---
# Tiny scope/anchor index over the SAME governed inventory
# (Site/src/data/tier3_contextual_explanations.json, untouched): term,
# matching keys, scope field/domain and source anchor only -- never the
# explanation text. Search uses it for a scoped pointer note ("contextual
# explanation in FLD-… §…") so snippets never present a contextual
# explanation as a universal definition. Question pages read the
# inventory directly at build time (server-rendered panel).
_t3pkg = _cmp_load("tier3_contextual_explanations.json")
_t3ctx = []
for _te in _t3pkg.get("entries", []):
    if _te.get("status") != "approved":
        continue
    _tsrc = _te.get("source") or {}
    _tscope = _te.get("scope") or {}
    _tfields = _tscope.get("fields") or []
    _tdoms = _tscope.get("domains") or []
    _tsec = str(_tsrc.get("section") or "").strip()
    _t3ctx.append({
        "id": _te.get("id"), "term": _te.get("term"), "display": _te.get("display"),
        "keys": _te.get("keys") or [],
        "scopeField": _tfields[0] if _tfields else None,
        "scopeFields": _tfields,
        "scopeDomain": _tdoms[0] if _tdoms else None,
        "doc": _tsrc.get("document"), "anchor": _tsrc.get("anchor"),
        "sectionLetter": _tsec[0:1] or None,
        "fieldName": field_names.get(_tsrc.get("document", ""), _tsrc.get("document", "")),
    })
dump_compact("Site/public/tier3-contexts.json", {"release": RELEASE_ID, "entries": _t3ctx})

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
