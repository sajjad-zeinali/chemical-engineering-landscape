"""Iteration 37 public-side validation for EDUCATIONAL-LAYER-1.2-PUBLIC (updated from the Iteration 24 validator).

Fail-closed checks over the public package, guide bodies, and (when a build
exists) the rendered HTML. Independent of the internal Iteration 22/23
validators: expected classification sets are hard-coded here from the
Iteration 23 contract, so a transfer error cannot silently redefine them.

Run:  python Scripts/validate_educational_layer.py [--skip-dist]
Exit code 0 only if every check passes.
"""
import argparse, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "Site", "src", "data", "educational-layer-1.2.json")
GUIDES = os.path.join(ROOT, "Site", "src", "content", "guides")
DIST = os.path.join(ROOT, "Site", "dist")

EXPECTED_PROMOTED = {"MTH-004","MTH-005","MTH-006","MTH-008","MTH-011","MTH-012","MTH-013",
    "MTH-015","MTH-017","MTH-018","MTH-019","MTH-020","MTH-022","MTH-023","MTH-025","MTH-028",
    "MTH-029","MTH-030","MTH-032","MTH-033","TEC-001","TEC-002","TEC-003","TEC-005","TEC-007",
    "TEC-008","TEC-010","MTH-027"}
EXPECTED_FRAGMENTS = {"MTH-035","MTH-036","MTH-037","MTH-039","MTH-040","MTH-041","MTH-042",
    "MTH-043","MTH-044","MTH-047","MTH-049","MTH-050","MTH-051","MTH-052","MTH-053","MTH-055"}
EXPECTED_DEFERRED = {"MTH-038","MTH-045","MTH-046","MTH-048","MTH-054","MTH-056"}
EXPECTED_GUIDES = {"WE-1","WE-2","WE-3","WE-4a","WE-4b","WE-5","WE-6","WE-7",
    "C-1","C-2","C-3","C-4","C-5","C-6","C-7","C-8","LP-1","LP-2","LP-3","LP-4","LP-5","LP-6"}

ENTRY_KEYS_PROMOTED = {"id","name","kind","education_status","validation_status","core_definition",
    "intuitive_summary","operating_principle","engineering_purpose","typical_inputs","typical_outputs",
    "key_assumptions","applications_display","limitations","prerequisites","worked_example_refs",
    "comparison_refs","pathway_refs","evidence_label","disentangle_note","validation_caveat",
    "basis_label","numeric_basis_not_displayed"}
ENTRY_KEYS_FRAGMENT = {"id","name","kind","education_status","validation_status","educational_explanation",
    "intuitive_summary","engineering_purpose","typical_inputs","typical_outputs","key_assumptions",
    "limitations","prerequisites","worked_example_refs","comparison_refs","pathway_refs",
    "evidence_label","endpoint_selection_only"}
INTERNAL_ID_RE = re.compile(r"\b(?:CLM|SRC)-[A-Za-z0-9]+")
ID_RE = re.compile(r"\b(?:MTH|TEC)-\d{3}\b|\bFLD-[A-Z]{2}-\d{2}\b")

# Iteration 26/28 (I25-01/I25-02/I27-03): production narration and internal shorthand
# must never reach student-facing text. Detection runs on normalized text
# (lowercased, dash-unified, whitespace-collapsed) so wrapped lines, case and
# spacing variants cannot evade it. Patterns are specific phrases, not broad
# topic words, so legitimate limitations ("valid only near calibration range",
# "not sufficient by itself", "independent protection layer") are not flagged.
# Field classification: callers exclude evidence_label (legitimate public draft
# label) and numeric_basis_not_displayed (non-rendered traceability).
def normalize_detection(text):
    t = str(text or "").lower()
    for d in "‐‑‒–—―−":  # unicode dashes/minus -> hyphen
        t = t.replace(d, "-")
    return re.sub(r"\s+", " ", t)


NARRATION_PATTERNS = [
    r"\br\s*1\s*\.\s*9\b",              # R1.9 / R 1.9 / R1 . 9 (not "1.90")
    r"\btodo\b", r"\bfixme\b",
    r"\bunauthored\b",
    r"\bmust be badged?\b", r"\bdisplay must\b",
    r"\b1\.9 fragment\b", r"\beducational draft\b",
    r"presentation-layer", r"definition text unchanged",
    r"internal (id|identifier) leaked",
    r"\(see a\)", r"distinction in a\b", r"-\s*a,\s*(?:mth|tec)-",
    r"registry (review|requirement|applications)\b",
    r"invented teaching scenario",
    r"missing in 1\.9",
    r"\bdraft note\b",
    r"\bno registry ids?\b",
    r"landscape vocabulary",          # Iteration 30 (I29-02): awkward generic replacement phrase
    r"\billustrative_synthetic\b", r"\btextbook_synthesis\b", r"\bregistry_1_9\b",  # raw internal tokens
]
NARRATION_RE = [re.compile(p) for p in NARRATION_PATTERNS]


def narration_hits(text):
    norm = normalize_detection(text)
    return [p.pattern for p in NARRATION_RE if p.search(norm)]

errors, checks = [], []


def check(label, ok, detail=""):
    checks.append((label, "PASS" if ok else "FAIL" + ((" — " + detail) if detail else "")))
    if not ok:
        errors.append("%s %s" % (label, detail))


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def strings_of(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from strings_of(v, "%s[%d]" % (path, i))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from strings_of(v, "%s.%s" % (path, k))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-dist", action="store_true", help="package/guide checks only")
    args = ap.parse_args()
    if not os.path.exists(PKG):
        print("FAIL CLOSED: public package missing:", PKG)
        return 1
    pkg = load(PKG)
    check("package_id", pkg.get("package_id") == "EDUCATIONAL-LAYER-1.2-PUBLIC")
    check("package_version", pkg.get("package_version") == "1.2.0")
    check("top-level schema whitelist",
          set(pkg) <= {"package_id","package_version","source","counts","excluded_deferred_ids",
                       "entries","guides","prerequisite_rules","comparisons_deliberately_not_made","sanitisations"},
          str(set(pkg)))

    entries = pkg.get("entries", [])
    by_id = {e.get("id"): e for e in entries}
    promoted = {e["id"] for e in entries if e.get("education_status") == "promoted"}
    fragments = {e["id"] for e in entries if e.get("education_status") == "fragment_draft"}
    check("promoted set == audited 28", promoted == EXPECTED_PROMOTED,
          "missing=%s extra=%s" % (sorted(EXPECTED_PROMOTED - promoted), sorted(promoted - EXPECTED_PROMOTED)))
    check("fragment set == audited 16", fragments == EXPECTED_FRAGMENTS,
          "missing=%s extra=%s" % (sorted(EXPECTED_FRAGMENTS - fragments), sorted(fragments - EXPECTED_FRAGMENTS)))
    check("no duplicate entry ids", len(by_id) == len(entries))
    check("deferred absent from entries", not (EXPECTED_DEFERRED & set(by_id)))
    check("excluded_deferred_ids metadata", set(pkg.get("excluded_deferred_ids", [])) == EXPECTED_DEFERRED)
    check("counts", pkg.get("counts", {}).get("promoted") == 28 and pkg.get("counts", {}).get("fragment_drafts") == 16
          and pkg.get("counts", {}).get("deferred_excluded") == 6)

    for e in entries:
        want = ENTRY_KEYS_PROMOTED if e["education_status"] == "promoted" else ENTRY_KEYS_FRAGMENT
        extra = set(e) - want
        check("schema whitelist %s" % e["id"], not extra, "unknown fields %s" % sorted(extra))
        if e["education_status"] == "promoted":
            check("promoted fields %s" % e["id"],
                  bool(e.get("core_definition")) and bool(e.get("operating_principle"))
                  and bool(e.get("limitations")) and bool(e.get("applications_display")))
        else:
            check("fragment shape %s" % e["id"],
                  "core_definition" not in e and len(e.get("educational_explanation", "")) > 100
                  and not e.get("applications_display"))

    # No internal identifiers anywhere in entry/guide content strings.
    leaks = ["%s:%s" % (eid, p) for eid, e in by_id.items() for p, s in strings_of(e)
             if INTERNAL_ID_RE.search(s)]
    check("no CLM-/SRC- in package entries", not leaks, "; ".join(leaks[:5]))
    forbidden_tokens = ["numeric_basis provenance", "(I18)", "Iteration 18)", "(R1.9)", ".csv", "_work/"]
    bad_tok = ["%s:%s has %r" % (eid, p, tok) for eid, e in by_id.items() for p, s in strings_of(e)
               for tok in forbidden_tokens if tok in s]
    check("no internal provenance tokens in entries", not bad_tok, "; ".join(bad_tok[:5]))

    # Iteration 26: narration/shorthand scan (I25-01/I25-02) over student-facing
    # entry strings. The package-level sanitisations log and source metadata are
    # documentation, not student-facing, and are excluded by construction here.
    narr_hits = ["%s:%s %s" % (eid, p, pat) for eid, e in by_id.items() for p, s in strings_of(e)
                 if not p.startswith(".numeric_basis_not_displayed") and ".evidence_label" not in p
                 for pat in narration_hits(s)]
    check("no production narration / R1.9 shorthand in entries (I25-01/I25-02)", not narr_hits,
          "; ".join(narr_hits[:6]))
    # 'Release 1.9' full form is allowed only as TEC-008's contracted basis attribution.
    rel_hits = []
    for eid, e in by_id.items():
        for p, s in strings_of(e):
            if "Release 1.9" in s and not (eid == "TEC-008" and any(
                    k in p for k in (".basis_label", ".operating_principle", ".numeric_basis_not_displayed"))):
                rel_hits.append("%s:%s" % (eid, p))
    check("'Release 1.9' only in contracted TEC-008 basis attribution", not rel_hits, "; ".join(rel_hits[:5]))

    # Fixtures: negatives are the original I25 defects (must be caught);
    # positives are legitimate scientific qualifications (must NOT be caught).
    NEGATIVE_FIXTURES = {
        "I25-01 badge instruction": "Forward link to LOPA (MTH-055) currently lands on an unauthored fragment — display must badge this (A).",
        "I25-01 UNAUTHORED prereq": "LOPA (MTH-055 — UNAUTHORED fragment in 1.9, see A)",
        "I25-01 drafting narration": "The 1.9 fragment states the key limitations correctly - relocated to limitations in the educational draft.",
        "I25-02 R1.9 shorthand": "All price/lifetime assumptions stated (R1.9 limitations)",
        "I25-01 presentation-layer": "Presentation-layer 3-step guide (definition text unchanged): vary agitation/flow.",
        "I25-02 guide header": "Key limitation (R1.9)",
        "I27-01 C-1 newline variant": "the cost-fidelity trade; what was missing in\n1.9 is this side-by-side decision view.",
        "I27-03 badged paraphrase": "this fragment must be badged before display",
        "I27-03 spaced shorthand": "values   from   R 1.9   definitions",
        "I27-03 TODO placeholder": "TODO: rewrite this section before publication",
        "I27-03 lowercase unauthored": "currently an unauthored outline",
        "I27-03 draft-note narration": "per the earlier draft note, this belongs in limitations",
        "I27-02 registry review": "support remains abstract-level (registry review)",
        "I27-02 no-registry-ID instruction": "follow-up techniques, no registry IDs — label as such",
        "I29-02 landscape-vocabulary generic": "the landscape vocabulary MTH-030 states this relation; the symbol order is clarified here",
        "I29-01 raw illustrative token": "peak at 28.4 degrees (`ILLUSTRATIVE_SYNTHETIC` peak position)",
        "I29-01 raw textbook token": "assumptions (`TEXTBOOK_SYNTHESIS`) for new wording",
    }
    POSITIVE_FIXTURES = {
        "TEC-010 necessity": "That condition is necessary, not sufficient by itself: band-edge potentials must also straddle the target redox potentials and charges must reach the surface before recombining.",
        "calibration-range limitation": "Shortcut estimates are valid only near their calibration range; treat them as screening estimates, not measurements.",
        "sourcing qualification": "Specific test methods, limits and standard editions must be sourced per device type before regulatory use.",
        "fragment scope honesty": "Endpoint catalogue and selection logic only; this draft does not assert test protocols.",
        "independent protection layer": "each independent protection layer must be independent, effective and auditable, with a probability of failure on demand",
        "model-fidelity limitation": "model fidelity is a practical limitation of the method, especially for nonlinear formulations",
        "ordinary draft noun": "the draft tube instrument records the ventilated draft drawn through the duct",
        "natural vocabulary-entry reference": "the vocabulary entry for MTH-030 states this relation and defines the effectiveness factor",
        "ordinary research-landscape description": "the research landscape connects adsorption isotherms (MTH-028) with breakthrough tests (MTH-029) and adsorbent contactors (TEC-013)",
        "spaced illustrative-values label": "Given and assumptions (illustrative synthetic values): first-order reaction at 20 C",
    }
    for label, text in NEGATIVE_FIXTURES.items():
        check("fixture NEGATIVE caught: %s" % label, bool(narration_hits(text)))
    for label, text in POSITIVE_FIXTURES.items():
        check("fixture POSITIVE allowed: %s" % label, not narration_hits(text),
              str(narration_hits(text)))

    # Caveats (contract G §3; Iteration 24 Phase 2).
    t2 = by_id.get("TEC-002", {})
    check("TEC-002 range qualification adjacent in definition",
          "quote any numeric range only with its source" in t2.get("core_definition", "")
          and "Published definitions vary" in t2.get("core_definition", ""))
    check("TEC-002 caveat present", bool(t2.get("validation_caveat")) and "definition-dependent" in t2.get("validation_caveat", ""))
    t8 = by_id.get("TEC-008", {})
    check("TEC-008 basis_label exact",
          t8.get("basis_label") == "Textbook-typical range; not registry-claim-verified.")
    check("TEC-008 numeric range + basis in principle",
          "~0.6-0.8 V" in t8.get("operating_principle", "") and "textbook-typical" in t8.get("operating_principle", ""))
    nb = t8.get("numeric_basis_not_displayed", {})
    check("TEC-008 numeric_basis traceability kept (not displayed)",
          nb.get("basis") == "TEXTBOOK_TYPICAL_UNVERIFIED_AT_CLAIM_LEVEL" and "~0.7-1.0 V" in nb.get("statement", ""))
    t10 = by_id.get("TEC-010", {})
    op = t10.get("operating_principle", "")
    check("TEC-010 necessary-not-sufficient + straddle + recombination",
          "necessary, not sufficient" in op and "straddle" in op and "recombin" in op)
    assum = " ".join(t10.get("key_assumptions", []))
    check("TEC-010 assumptions keep limits", "not sufficient" in assum and "recombination" in assum)
    check("TEC-010 caveat present", bool(t10.get("validation_caveat")))
    cav = {e["id"] for e in entries if e.get("validation_status") == "VALIDATED_WITH_CAVEAT"}
    check("caveat status set == TEC-002/008/010", cav == {"TEC-002", "TEC-008", "TEC-010"}, str(sorted(cav)))
    check("MTH-047 endpoint-selection only",
          by_id.get("MTH-047", {}).get("endpoint_selection_only") is True
          and "only" in by_id["MTH-047"].get("limitations", ""))

    # Vocabulary / field relationship integrity.
    vocab = load(os.path.join(ROOT, "Site", "src", "data", "vocab.json"))
    fields = load(os.path.join(ROOT, "Site", "src", "data", "fields.json"))
    vmap = {x["id"]: ("method", x) for x in vocab["methods"]}
    vmap.update({x["id"]: ("technology", x) for x in vocab["technologies"]})
    field_ids = {f["id"] for f in fields}
    vocab_bad = [eid for eid, e in by_id.items()
                 if eid not in vmap or vmap[eid][0] != e["kind"] or vmap[eid][1].get("name") != e["name"]]
    check("every entry id/kind/name matches site vocabulary", not vocab_bad, str(vocab_bad))

    guide_meta = {g.get("id"): g for g in pkg.get("guides", [])}
    check("guide set == WE4 split + C1-8 + LP1-6", set(guide_meta) == EXPECTED_GUIDES,
          "missing=%s extra=%s" % (sorted(EXPECTED_GUIDES - set(guide_meta)), sorted(set(guide_meta) - EXPECTED_GUIDES)))
    ref_bad = []
    for e in entries:
        for r in (e.get("worked_example_refs") or []) + (e.get("comparison_refs") or []) + (e.get("pathway_refs") or []):
            if r not in guide_meta:
                ref_bad.append("%s->%s" % (e["id"], r))
    check("all entry WE/C/LP refs resolve", not ref_bad, "; ".join(ref_bad))
    rel_bad = [g["id"] for g in guide_meta.values() if any(r not in vmap and r not in field_ids for r in g.get("related_ids", []))]
    check("guide related_ids resolve to vocabulary/fields", not rel_bad, str(rel_bad))

    xref_bad = []
    for e in entries:
        for p, s in strings_of(e.get("prerequisites", {})):
            for m in ID_RE.finditer(s):
                if m.group(0) not in vmap and m.group(0) not in field_ids:
                    xref_bad.append("%s prereq %s" % (e["id"], m.group(0)))
        for m in re.finditer(r"\bFLD-[A-Z]{2}-\d{2}\b", e.get("applications_display", "")):
            if m.group(0) not in field_ids:
                xref_bad.append("%s applications %s" % (e["id"], m.group(0)))
    check("prerequisite/application cross-refs resolve", not xref_bad, "; ".join(xref_bad[:5]))

    # Guide bodies on disk.
    body_bad = []
    bodies = {}
    for gid, g in guide_meta.items():
        path = os.path.join(GUIDES, g["slug"] + ".md")
        if not os.path.exists(path):
            body_bad.append("%s missing file" % gid)
            continue
        body = open(path, encoding="utf-8").read()
        bodies[gid] = body
        if INTERNAL_ID_RE.search(body):
            body_bad.append("%s has CLM/SRC" % gid)
        for dep in EXPECTED_DEFERRED:
            if re.search(r"\b%s\b" % dep, body):
                body_bad.append("%s mentions deferred %s" % (gid, dep))
        if gid.startswith("WE") and not re.search(r"synthetic|illustrative", body, re.I):
            body_bad.append("%s lacks synthetic/illustrative labelling" % gid)
    check("guide bodies clean (no internal IDs, no deferred)", not body_bad, "; ".join(body_bad[:5]))
    guide_narr = ["%s:%s" % (gid, pat) for gid, body in bodies.items() for pat in narration_hits(body)]
    check("guide bodies free of narration/R1.9 shorthand (I25-01/I25-02)", not guide_narr,
          "; ".join(guide_narr[:6]))
    check("WE-4b old-STP disclosure",
          "22 414" in guide_meta["WE-4b"].get("correction_note", "") and "22 711" in guide_meta["WE-4b"].get("correction_note", ""))
    check("WE-5 old-STP disclosure", "old-STP" in guide_meta["WE-5"].get("correction_note", ""))
    check("C-2 SHAP correction applied, error gone",
          "explain either model's output" not in bodies.get("C-2", "") and "T²/Q" in bodies.get("C-2", ""))
    check("C-4 BET gate clarified, error gone",
          "BET ranks candidate solids" not in bodies.get("C-4", "") and "not a prerequisite gate" in bodies.get("C-4", ""))

    # Transfer manifest cross-check.
    tman_path = os.path.join(ROOT, "Data", "EducationalLayer", "TRANSFER_MANIFEST.json")
    if os.path.exists(tman_path):
        tm = load(tman_path)
        check("transfer manifest counts", tm.get("counts", {}).get("promoted") == 28
              and tm.get("counts", {}).get("fragment_drafts") == 16)
        check("transfer manifest source hash present", bool(tm.get("source_sha256")))
    else:
        check("transfer manifest exists", False, tman_path)

    # ---- Rendered HTML phase ----
    if not args.skip_dist:
        if not os.path.isdir(DIST):
            check("dist exists for HTML phase", False, "run npm run build or pass --skip-dist")
        else:
            html = {}
            def page(rel):
                p = os.path.join(DIST, rel)
                return open(p, encoding="utf-8").read() if os.path.exists(p) else ""
            def edu_section(html_text):
                m = re.search(r'data-educational="([^"]+)"(.*?)</section>', html_text, re.S)
                return (m.group(1), m.group(2)) if m else (None, "")
            for eid, e in by_id.items():
                route = ("methods/" if e["kind"] == "method" else "technologies/") + eid + "/index.html"
                got_id, sec = edu_section(page(route))
                check("HTML educational section %s" % eid, got_id == eid)
                if sec:
                    sec_text = re.sub(r"<[^>]+>", " ", sec)
                    leaked = INTERNAL_ID_RE.search(sec_text)
                    check("HTML section %s has no CLM-/SRC-" % eid, leaked is None,
                          leaked.group(0) if leaked else "")
                    # Template chrome legitimately says "Fragment draft"/"Educational draft
                    # explanation" (evidence label); exclude that one pattern in HTML context.
                    nh = [p for p in narration_hits(sec_text) if p != r"\beducational draft\b"]
                    check("HTML section %s free of narration/R1.9 (I25-01/I25-02)" % eid, not nh, str(nh[:3]))
            # Iteration 26 (I25-03): fragment ledes must introduce scope, not state a limitation.
            LEDE_BAD = {"MTH-051": "Relies on correlations valid only near their calibration range",
                        "MTH-052": "Minimal tear sets need not converge fastest",
                        "MTH-053": "Online computation and model fidelity",
                        "MTH-055": "Requires independence and PFD data"}
            LEDE_GOOD = {"MTH-051": ["hierarchical", "shortcut"], "MTH-052": ["tear"],
                         "MTH-053": ["prediction horizon"], "MTH-055": ["Independent Protection Layers"]}
            for lid, bad in LEDE_BAD.items():
                h = page("methods/%s/index.html" % lid)
                m = re.search(r'<p class="lede">(.*?)</p>', h, re.S)
                lede = re.sub(r"<[^>]+>", " ", m.group(1)) if m else ""
                lede = re.sub(r"\s+", " ", lede).strip()
                check("fragment lede %s is scope-first, not limitation (I25-03)" % lid,
                      bad not in lede and all(k.lower() in lede.lower() for k in LEDE_GOOD[lid]),
                      lede[:120])
            for dep in sorted(EXPECTED_DEFERRED):
                got_id, sec = edu_section(page("methods/%s/index.html" % dep))
                check("HTML deferred %s has no educational section" % dep, got_id is None)
            # Caveat adjacency in rendered order.
            def order(route, first, second, label):
                h = page(route)
                i, j = h.find(first), h.find(second)
                check(label, 0 <= i < j, "first=%d second=%d" % (i, j))
            order("technologies/TEC-002/index.html", "quote any numeric range only with its source",
                  "definition-dependent in the literature", "TEC-002 caveat adjacent after definition range")
            order("technologies/TEC-008/index.html", "0.6-0.8 V",
                  "Textbook-typical range; not registry-claim-verified.",
                  "TEC-008 basis label adjacent after voltage range")
            h8 = page("technologies/TEC-008/index.html")
            check("TEC-008 raw numeric_basis statement not rendered",
                  nb.get("statement", "") not in re.sub(r"<[^>]+>", " ", h8))
            order("technologies/TEC-010/index.html", "necessary, not sufficient",
                  "remains abstract-level", "TEC-010 limitation adjacent after photon condition")
            # Guides + hub.
            hub = page("guides/index.html")
            check("guides hub rendered", "Worked examples" in hub and "Fragment draft" in hub)
            check("guides hub has no CLM-/SRC-", INTERNAL_ID_RE.search(hub) is None)
            for gid, g in guide_meta.items():
                h = page("guides/%s/index.html" % g["slug"])
                check("guide page %s rendered" % gid, len(h) > 2000)
                if INTERNAL_ID_RE.search(h):
                    check("guide page %s no CLM-/SRC-" % gid, False, INTERNAL_ID_RE.search(h).group(0))
                if gid.startswith("WE"):
                    check("WE page %s synthetic banner" % gid, "not experimental measurements" in h or "teaching assumptions" in h)
            # Sitemap includes guides, excludes nothing pre-existing.
            sm = page("sitemap.xml")
            check("sitemap includes guides hub + units",
                  "/guides/</loc>" in sm and "/guides/we-4b/</loc>" in sm and "/guides/c-2/</loc>" in sm and "/guides/lp-6/</loc>" in sm)
            # Search shards carry educational text for the 44 entries.
            for kind, shard in (("method", "search-index/method.json"), ("technology", "search-index/technology.json")):
                rows = load(os.path.join(DIST, shard)) if os.path.exists(os.path.join(DIST, shard)) else []
                by = {r["id"]: r for r in rows}
                for eid, e in by_id.items():
                    if e["kind"] != kind:
                        continue
                    row = by.get(eid, {})
                    needle = (e.get("intuitive_summary") or e.get("educational_explanation") or "")[:40]
                    def _norm(s):
                        return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()
                    check("search shard %s carries educational text" % eid,
                          _norm(needle)[:30] in _norm(row.get("text", "") + " " + row.get("sub", "")), row.get("id", "missing"))

    for label, result in checks:
        print("%-72s %s" % (label, result))
    print("errors: %d" % len(errors))
    for e in errors[:30]:
        print(" ERR", e)
    print("VERDICT:", "PASS" if not errors else "FAIL")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
