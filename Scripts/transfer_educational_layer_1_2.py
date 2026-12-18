"""Iteration 37: controlled transfer of EDUCATIONAL-LAYER-1.2 to the public site.

Reads the internal EDUCATIONAL-LAYER-1.2 (Iteration 33 successor to 1.1,
independently audited in Iteration 34; paired with CONTENT-RELEASE-1.11,
audited in Iteration 36 as PASS_WITH_QUALIFICATIONS) and writes a public-only
package, applying the Iteration 33 guide-body replacement specification
(I37 rules in sanitise_guide_body) on top of the Iteration 24-30 contract:

  Site/src/data/educational-layer-1.2.json   (displayable fields only)
  Site/src/content/guides/*.md               (WE / C / LP guide bodies)
  Data/EducationalLayer/TRANSFER_MANIFEST.json + README.md

Fail-closed: Layer 1.2 hash and its manifest are verified, the 1.1 predecessor
hash is verified, and the Iteration 36 verdict string must be present before
anything is written. The internal repository is read-only for this script.
Re-running the transfer is deterministic (sorted keys, LF endings).

Iteration 39 hardening: the superseded educational-layer-1.1.json data file
is removed by this script at the exact known path (no other cleanup), guide
correction notes and the sanitisation log are written in public-safe form
(no internal iteration/finding identifiers), and guide bodies are rewritten
from the internal sources on every run. Remaining failure mode: guide files
are deleted before being rewritten, so an interrupted run can leave the
guides directory incomplete; re-running the script restores it fully from
the verified internal sources (no other state is affected).

Run:  python Scripts/transfer_educational_layer_1_2.py
Internal root override: env INTERNAL_ROOT, default ../Chemical_Engineering_Research_Landscape
"""
import hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTERNAL = os.environ.get("INTERNAL_ROOT") or os.path.normpath(
    os.path.join(ROOT, "..", "Chemical_Engineering_Research_Landscape"))
I22 = os.path.join(INTERNAL, "Reports", "PRODUCT_IMPROVEMENT_ITERATION_22")
I23 = os.path.join(INTERNAL, "Reports", "PRODUCT_IMPROVEMENT_ITERATION_23")
I19 = os.path.join(INTERNAL, "Reports", "PRODUCT_IMPROVEMENT_ITERATION_19")
I33EDU = os.path.join(INTERNAL, "Reports", "PRODUCT_IMPROVEMENT_ITERATION_33", "EDUCATIONAL_LAYER_1.2")
I36 = os.path.join(INTERNAL, "Reports", "PRODUCT_IMPROVEMENT_ITERATION_36")

DEFERRED = ["MTH-038", "MTH-045", "MTH-046", "MTH-048", "MTH-054", "MTH-056"]
SANITISATIONS = []
failures = []


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def slug(gid):
    return gid.lower()


def sanitise(text, where):
    """Remove internal provenance tags and production narration (Iteration 25
    findings I25-01/I25-02); scientific wording and qualifications are preserved.
    Every replacement is logged in SANITISATIONS and the transfer fails closed
    if any banned pattern survives (see BANNED patterns check in main())."""
    if not isinstance(text, str):
        return text
    out = text
    rules = [
        (" (see numeric_basis provenance)", "", "internal field-name pointer"),
        # Iteration 28 (I27-02): full-sentence replacements next, so the generic
        # tag rules below cannot pre-transform these passages. (The numeric_basis
        # pointer rule must run first: TEC-008's sentence ends with it.)
        ("Per-cell voltage range has no linked-claim basis (I18); displayed only under textbook-typical basis label.",
         "No claim in the underlying content release states this per-cell voltage range; it is displayed only under a textbook-typical basis label.",
         "I27-02 registry-review reference"),
        ("Registry support for the principle remains abstract-level (Iteration 18);",
         "Support for the principle in the underlying content release remains abstract-level;",
         "I27-02 registry-review reference"),
        ("Registry principle support remains abstract-level (I18); caveat carried with the entry.",
         "Support for the principle in the underlying content release remains abstract-level.",
         "I27-02 registry-review reference"),
        ("no linked registry claim states this range.",
         "no claim in the underlying content release states this range.",
         "I27-02 registry terminology"),
        ("(follow-up techniques, no registry IDs — label as such)", "(follow-up techniques)", "I27-02 authoring instruction"),
        ("(advanced follow-up, no registry ID)", "(advanced follow-up)", "I27-02 registry reference"),
        ("before registry or regulatory use.", "before regulatory use.", "I27-02 registry reference"),
        ("(Iteration 18)", "", "audit-iteration tag removed (I27-02)"),
        ("(I18)", "", "audit shorthand removed (I27-02)"),
        ("(R1.9)", "", "internal release shorthand removed (I27-02)"),
        # Iteration 26 (I25-02): 'R1.9' forms the exact-token rule missed.
        ("(high-Re/high-density-ratio limits in R1.9)", "(high-Reynolds-number and high-density-ratio limits apply)", "I25-02 R1.9 shorthand"),
        ("(micropore caution in R1.9)", "(with caution for microporous solids)", "I25-02 R1.9 shorthand"),
        ("(scale/channeling limits in R1.9)", "(with scale and channeling limits stated)", "I25-02 R1.9 shorthand"),
        ("(R1.9 limitations)", "(see Limitations)", "I25-02 R1.9 shorthand"),
        ("Pressure drop (= bed weight/area at/above Umf, R1.9 statement) (fluidized-bed statement; spouted beds differ)",
         "Pressure drop (= bed weight/area at/above Umf; fluidized-bed statement, spouted beds differ)", "I25-02 + I25-08 merged parenthetical"),
        ("(FLD-BI-03/05)", "(FLD-BI-03, FLD-BI-05)", "I25-08 shorthand field reference"),
        # Iteration 26 (I25-01): production narration -> student-facing equivalents
        # that keep the underlying scientific point and drop the drafting history.
        ("Tutorial micro-row (INVENTED teaching scenario, not plant data):",
         "Illustrative teaching scenario (not plant data):", "I25-01 production narration"),
        (" Forward link to LOPA (MTH-055) currently lands on an unauthored fragment — display must badge this (A).",
         " LOPA (MTH-055) provides the quantitative follow-up for such scenarios.", "I25-01 authoring instruction"),
        ("LOPA (MTH-055 — UNAUTHORED fragment in 1.9, see A)", "LOPA (MTH-055)", "I25-01 production status note"),
        ("Presentation-layer 3-step guide (definition text unchanged):",
         "A practical three-step check:", "I25-01 production narration"),
        (" (Release 1.9 wrote the hybrid output with a dotted symbol suggesting a time derivative that does not exist; that notation is withdrawn.)",
         "", "I25-01 notation-history narration"),
        (" (written Omega(theta) in Release 1.9)", " (written Omega(theta))", "I25-01 notation-history narration"),
        (" The 1.9 fragment ('relies on correlations valid only near calibration range') is a LIMITATION of (b), misplaced as a definition: it is relocated to limitations in the educational draft.",
         " Shortcut estimates (b) are valid only near their calibration range.", "I25-01 drafting narration; limitation preserved"),
        (" - the 1.9 fragment states this caveat correctly but as a 'definition'; it belongs in limitations.",
         "", "I25-01 drafting narration (caveat kept in Limitations)"),
        (" The 1.9 fragment (online computation and model fidelity) is a limitation note with an internal ID leaked into prose: the limitation is preserved in the educational draft, the ID is dropped from display text, and the definition above replaces the fragment.",
         " Online computation burden and model fidelity are practical limits of the method.", "I25-01 drafting narration; limitation preserved"),
        (" The 1.9 fragment states the key limitations correctly (independence/PFD data; common-cause failure) - relocated to limitations; it is not a definition.",
         "", "I25-01 drafting narration (limitations kept in Limitations)"),
        ("must be sourced before registry applications are asserted.",
         "must be sourced for each application.", "I25-01 internal registry language"),
    ]
    for old, new, why in rules:
        if old in out:
            out = out.replace(old, new)
            SANITISATIONS.append("%s: %r -> %r (%s)" % (where, old.strip()[:60], new.strip()[:60], why))
    out, nsec = re.subn(r"\s+§[A-D]\b", "", out)  # internal document section refs, e.g. (FLD-RE-03 §D)
    if nsec:
        SANITISATIONS.append("%s: removed %d internal section reference(s) (§) (I25-06 logging)" % (where, nsec))
    return out


def sanitise_guide_body(text, where):
    out = text
    # Iteration 30 (I29-01/I29-02): every generic replacement below is logged
    # on actual match (with count), and "Release 1.9" is NEVER replaced with a
    # generic placeholder phrase. Context-specific rules further down handle
    # it, and any survivor fails closed (see residual check).
    def _rep(old, new, why):
        nonlocal out
        n = out.count(old)
        if n:
            out = out.replace(old, new)
            SANITISATIONS.append("%s: %r -> %r x%d (%s)" % (where, old[:60], new[:60], n, why))
    def _resub(pat, new, why, flags=0):
        nonlocal out
        out2, n = re.subn(pat, new, out, flags=flags)
        if n:
            SANITISATIONS.append("%s: %s -> %r x%d (%s)" % (where, pat[:60], new[:60], n, why))
            out = out2
    # Iteration 37 (AUD32-14/19/25 spec, Iteration 33 S8): guide-body replacements
    # written against the Iteration 19 source texts. These MUST run before the
    # generic rules below (guide_rules corrected-draft rule and the I29-02
    # "Release 1.9 text overstates" rule) so they match source wording exactly.
    _rep('Release 1.9 text overstates the operating assumption as "steady state" (corrected draft in A/supplement: normal-operation representativeness, dynamic PCA exists)',
         'PCA monitoring assumes representative normal-operation data (not necessarily a steady operating point); autocorrelated data need dynamic PCA, trending/nonstationary data need adaptive PCA or model re-estimation',
         'I37 C-2 steady-state correction (AUD32-14 spec)')
    _rep("No numeric PCA/PLS worked example is given in B:",
         "No numeric PCA/PLS worked example is given here:", "I37 C-2 closing (AUD32-14 spec)")
    _resub(r"\s*Recommended\s+future presentation is an interactive data exercise \(F\), not a hand-waved\s+number\.",
         "", "I37 C-2 closing deletion (AUD32-14 spec)")
    _resub(r"This matrix is the highest-value comparison table for future\s+presentation \(F, V1\) because all six definitions already carry compatible\s+limitations text in Release 1\.9\.",
         "All six techniques already carry compatible limitations text in their entries, so the rows can be read directly against each other.",
         "I37 C-6 closing (AUD32-14 spec)")
    _resub(r'the candidate chain\s+"transport → fluid mechanics → CFD"\s+is\s+accepted only in the corrected order above\.',
           'read the chain in the order above (balances → discretisation), not "transport → fluid mechanics → CFD".',
           "I37 LP-1 guardrail (AUD32-14 spec)")
    _rep("(TEC-009, the best-sourced Release 1.9 entry)", "(TEC-009)",
         "I37 WE-5 superlative removal (AUD32-25 spec)")
    _resub(r"(22\.414 L/mol\s*≈\s*4\.18 m³/h)",
           r"\1 (old-STP molar volume 22.414 L/mol; the modern IUPAC STP value is 22.711 L/mol, a 1.3% difference)",
           "I37 WE-5 STP convention note (AUD32-19 spec)")
    # Context-specific token phrases first, before the generic token rules.
    _rep("`ILLUSTRATIVE_SYNTHETIC` peak position", "peak position from illustrative synthetic values", "I29-02 context-specific wording")
    _rep("`ILLUSTRATIVE_SYNTHETIC` yields", "illustrative synthetic yields", "I29-02 context-specific wording")
    _rep("`ILLUSTRATIVE_SYNTHETIC`", "illustrative synthetic values", "I29-01 logged generic token")
    _rep("`TEXTBOOK_SYNTHESIS`", "textbook synthesis", "I29-01 logged generic token")
    _rep("`REGISTRY_1_9`", "registry record", "I29-01 logged generic token")
    _resub(r"\s*[—-]\s*see `[^`]*\.(?:csv|py)`", "", "I29-01 internal file reference removed", flags=re.S)
    _resub(r"`[^`]*\.(?:csv|py)`", "", "I29-01 internal file reference removed", flags=re.S)
    _rep(" — see )", ")", "I29-01 dangling see-reference tidied")
    _rep(" — see:", ":", "I29-01 dangling see-reference tidied")
    _resub(r"\s+in §\S+\.csv", "", "I29-01 internal file reference removed")
    _resub(r"`_work/[^`]*`", "", "I29-01 internal file reference removed")
    _rep("`config/vocabularies.json`", "the vocabulary", "I29-01 logged generic token")
    # Iteration 26 (I25-02/I25-07): cryptic release shorthand and meta-references in guides.
    guide_rules = [
        ("Key limitation (R1.9)", "Key limitation"),
        ("Headline limitation (R1.9)", "Headline limitation"),
        ("distinction in A for TEC-003", "distinction detailed under TEC-003"),
        ("(corrected draft in A/supplement: normal-operation representativeness, dynamic PCA exists)",
         "(normal-operation representativeness is assumed, with dynamic PCA for autocorrelated data)"),
    ]
    for old, new in guide_rules:
        if old in out:
            out = out.replace(old, new)
            SANITISATIONS.append("%s: %r -> %r (I25-02/I25-07)" % (where, old[:50], new[:50]))
    for pat, new, why in [
        (r"definitions added\s+in 1\.9 — this example uses exactly those definitions",
         "definitions, which this example uses", "WE-2 version meta-reference"),
        (r"what was missing\s+in\s+1\.9\s+is this side-by-side decision view",
         "this side-by-side view brings the decision together", "C-1 version meta-reference (I27-01)"),
        (r"it is not itself an isotherm —\s+A, MTH-028",
         "it is not itself an isotherm — see MTH-028", "LP-2 internal shorthand"),
    ]:
        out2, n = re.subn(pat, new, out)
        if n:
            SANITISATIONS.append("%s: %s (I25-07)" % (where, why))
            out = out2
    # Iteration 30 (I29-02): context-specific rewrites for the "Release 1.9"
    # phrasings not followed by an entry ID. Each keeps the sentence's meaning
    # using only terms already present in the guide; patterns are
    # whitespace-tolerant so wrapped source lines cannot evade them.
    for pat, new, why in [
        (r"Release\s+1\.9\s+text\s+overstates", "the wording overstates", "C-2 PCA limitation wording"),
        (r"which\s+Release\s+1\.9\s+does\s+not\s+assert", "which is not asserted here", "C-5 device-evidence wording"),
        (r"limitations\s+text\s+in\s+Release\s+1\.9\.", "limitations text.", "C-6 limitations wording"),
        (r"the\s+further\s+information\s+Release\s+1\.9\s+lists", "the further information MTH-021 lists", "WE-4a XRD information wording"),
        (r"the\s+best-sourced\s+Release\s+1\.9\s+entry", "the best-sourced entry", "WE-5 TEC-009 wording"),
        (r"Release\s+1\.9\s+contains\s+no\s+benchmark\s+evidence\s+comparing\s+them\s+on\s+a\s+chemical-engineering\s+task,\s+and\s+inventing\s+one\s+would\s+violate\s+§7",
         "No benchmark evidence comparing them on a chemical-engineering task is presented here, and inventing one would exceed the evidence available",
         "not-made ML league-table wording"),
    ]:
        _resub(pat, new, "I29-02 " + why)
    # ID-followed form: "Release 1.9 MTH-030 ..." -> "MTH-030 ..." (Links lines,
    # parenthetical attributions and ID-as-subject sentences). The release tag
    # carried no science; the entry ID is the student-facing subject.
    _resub(r"Release\s+1\.9\s+(?=(?:MTH|TEC|FLD)-)", "", "I29-02 release tag before entry ID removed")
    if re.search(r"release\s+1\s*\.\s*9", out, re.I) or "landscape vocabulary" in out.lower():
        failures.append("%s residual Release 1.9 / generic landscape-vocabulary wording in guide body (I29-02)" % where)
    for pat in (r"Iteration \d+", r"_\w+\.csv", r"_work/", r"config/vocabularies"):
        for m in re.finditer(pat, out):
            SANITISATIONS.append("%s: residual internal token %r normalised" % (where, m.group(0)))
            failures.append("%s residual internal token %r in guide body" % (where, m.group(0)))
    return out


def plain_list(v, where="list"):
    # Iteration 30 (I29-01): attribute list transformations to the entry/field
    # instead of the generic "list" so every log line is reconstructable.
    return [sanitise(str(x), where) for x in (v or [])]


def prereqs(v, where="entry"):
    v = v or {}
    # Drop placeholder-only items (e.g. a lone em-dash, I25-08) rather than rendering
    # empty bullets. Iteration 28 (I27-04): every drop is logged like any other
    # student-facing transformation.
    out = {}
    for k in ("STRICT", "HELPFUL", "FOLLOW_UP"):
        kept = []
        for x in plain_list(v.get(k), "%s prerequisites.%s" % (where, k)):
            if x.strip() in ("", "—", "-", "–"):
                SANITISATIONS.append("%s prerequisites.%s: dropped placeholder-only item %r (dash filter, I27-04)"
                                     % (where, k, x.strip()))
            else:
                kept.append(x)
        out[k] = kept
    return out


# Iteration 26/28 regression gate (I25-01/I25-02/I27-03): production narration and
# internal shorthand must never survive into the public package or guide bodies.
# Detection runs on normalized text (lowercased, dash-unified, whitespace-collapsed)
# so wrapped lines and spacing variants cannot evade it; patterns are specific
# phrases, not topic words, to avoid flagging legitimate scientific limitations.
def normalize_detection(text):
    t = str(text or "").lower()
    for d in "‐‑‒–—―−":  # unicode dashes/minus -> hyphen
        t = t.replace(d, "-")
    return re.sub(r"\s+", " ", t)


BANNED_PATTERNS = [
    r"\br\s*1\s*\.\s*9\b",              # R1.9 / R 1.9 / R1 . 9  (not "1.90": \b fails intra-number)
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
BANNED_RE = [re.compile(p) for p in BANNED_PATTERNS]


def banned_hits(text):
    """Field-classification note: callers exclude evidence_label (a legitimate
    public draft label) and numeric_basis_not_displayed traceability."""
    norm = normalize_detection(text)
    return [p.pattern for p in BANNED_RE if p.search(norm)]


def evidence_label(entry, promoted):
    # Iteration 28 (I27-02): labels must not expose internal "registry" terminology.
    eb = str(entry.get("evidence_basis") or "")
    if not promoted and eb.startswith("REGISTRY_1_9"):
        return "Educational draft explanation (source-claim detail not shown)"
    if eb.startswith("TEXTBOOK_SYNTHESIS") and promoted:
        return "Textbook synthesis"
    if eb.startswith("TEXTBOOK_SYNTHESIS"):
        return "Educational draft explanation"
    if eb.startswith("WEB-AUTHORITATIVE"):
        return "Educational draft explanation (web-consulted synthesis)"
    return "Educational layer synthesis"


def _public_log(entries):
    """Public-safe sanitisation log (Iteration 39, AUD38-01): the log is
    shipped in the public package/manifest as transformation provenance, so
    internal workflow codes (finding/iteration/audit IDs in trailing
    parenthetical rule labels) are stripped. The logged old->new text
    transformations themselves are retained verbatim. Counts are unchanged."""
    cleaned = []
    for entry in entries:
        out = entry
        out = re.sub(r"per Iteration \d+ E review", "per review", out)
        for _ in range(3):
            out = re.sub(r"\s*\([^)]*(?:\bI\d{2}\b|\bAUD\d+-\d+\b|Iteration \d+)[^)]*\)", "", out)
        while out.rstrip().endswith(")") and out.count(")") > out.count("("):
            out = out.rstrip()[:-1]
        out = re.sub(r"\s+", " ", out).strip()
        cleaned.append(out)
    return cleaned


def main():
    # ---- Phase 1 gate: verify Layer 1.2 manifest, 1.1 predecessor, audit verdict ----
    manifest_path = os.path.join(I33EDU, "F_release_manifest.json")
    if not os.path.exists(manifest_path):
        raise SystemExit("FAIL CLOSED: Layer 1.2 manifest not found at %s" % manifest_path)
    man = json.loads(read(manifest_path))
    if man.get("layer_id") != "EDUCATIONAL-LAYER-1.2":
        raise SystemExit("FAIL CLOSED: manifest is not EDUCATIONAL-LAYER-1.2")
    verified = []
    for f in man["files"]:
        p = os.path.join(I33EDU, f["path"].replace("/", os.sep))
        if not os.path.exists(p) or sha256(p) != f["sha256"] or os.path.getsize(p) != f["bytes"]:
            raise SystemExit("FAIL CLOSED: source hash mismatch for %s" % f["path"])
        verified.append(f["path"])
    if sha256(os.path.join(I33EDU, "educational_layer_1_2.json")) != "c5c9971915d6474f9889a979f66dbf46bcd123e53b0f979b7f1b451c320a6990":
        raise SystemExit("FAIL CLOSED: Layer 1.2 hash mismatch vs expected c5c99719...")
    pred_path = os.path.join(I22, "EDUCATIONAL_LAYER_1.1", "educational_layer_1_1.json")
    pred_hash = sha256(pred_path)
    if pred_hash != "0dd0380891679c7be02482296f46d038db575de8a682b2bb7d644ae0e213a1f9":
        raise SystemExit("FAIL CLOSED: 1.1 predecessor hash mismatch")
    audit_path = os.path.join(I36, "ITERATION_36_INDEPENDENT_AUDIT.md")
    if "PASS_WITH_QUALIFICATIONS" not in read(audit_path):
        raise SystemExit("FAIL CLOSED: Iteration 36 verdict not PASS_WITH_QUALIFICATIONS")
    contract_path = os.path.join(I23, "G_public_integration_contract.md")
    if not os.path.exists(contract_path) or "TEC-008" not in read(contract_path):
        raise SystemExit("FAIL CLOSED: G_public_integration_contract.md not verified")

    src_path = os.path.join(I33EDU, "educational_layer_1_2.json")
    d = json.loads(read(src_path))
    if d.get("layer_id") != "EDUCATIONAL-LAYER-1.2":
        raise SystemExit("FAIL CLOSED: source JSON is not EDUCATIONAL-LAYER-1.2")
    promoted_src, frag_src = d["entries_promoted"], d["fragment_educational_drafts_ready"]
    if len(promoted_src) != 28 or len(frag_src) != 16:
        raise SystemExit("FAIL CLOSED: expected 28 promoted + 16 fragments, got %d + %d"
                         % (len(promoted_src), len(frag_src)))
    deferred_src = {x["id"] for x in d["not_promoted"]}
    if deferred_src != set(DEFERRED):
        raise SystemExit("FAIL CLOSED: deferred set mismatch %s" % sorted(deferred_src))

    # Token census on source student-facing fields (must be zero CLM-/SRC-).
    disp_keys = ["core_definition", "intuitive_summary", "operating_principle", "engineering_purpose",
                 "applications_display", "limitations", "disentangle_or_note", "basis_label",
                 "validation_caveat", "educational_explanation", "intended_scope"]
    for e in promoted_src + frag_src:
        for k in disp_keys:
            v = e.get(k)
            if isinstance(v, str) and re.search(r"\b(?:CLM|SRC)-", v):
                failures.append("%s.%s contains CLM/SRC token in source" % (e["id"], k))
        for k in ("typical_inputs", "typical_outputs", "key_assumptions"):
            for item in e.get(k) or []:
                if re.search(r"\b(?:CLM|SRC)-", str(item)):
                    failures.append("%s.%s contains CLM/SRC token in source" % (e["id"], k))

    # ---- Build public entries (whitelist per contract §1/§2/§6) ----
    entries = []
    for e in promoted_src:
        ent = {
            "id": e["id"], "name": e["name"], "kind": e["kind"],
            "education_status": "promoted",
            "validation_status": e.get("validation_status", ""),
            "core_definition": sanitise(e["core_definition"], e["id"]),
            "intuitive_summary": sanitise(e["intuitive_summary"], e["id"]),
            "operating_principle": sanitise(e["operating_principle"], e["id"]),
            "engineering_purpose": sanitise(e["engineering_purpose"], e["id"]),
            "typical_inputs": plain_list(e.get("typical_inputs"), e["id"]),
            "typical_outputs": plain_list(e.get("typical_outputs"), e["id"]),
            "key_assumptions": plain_list(e.get("key_assumptions"), e["id"]),
            "applications_display": sanitise(e.get("applications_display", ""), e["id"]),
            "limitations": sanitise(e.get("limitations", ""), e["id"]),
            "prerequisites": prereqs(e.get("prerequisites_structured"), e["id"]),
            "worked_example_refs": list(e.get("worked_example_refs") or []),
            "comparison_refs": list(e.get("comparison_refs") or []),
            "pathway_refs": list(e.get("pathway_refs") or []),
            "evidence_label": evidence_label(e, True),
        }
        # Iteration 30 (I29-01): the generated display label is a student-facing
        # field; log its assignment per entry like every other transformation.
        SANITISATIONS.append("%s: evidence_label set to %r (generated display label, I29-01)" % (e["id"], ent["evidence_label"]))
        if e.get("disentangle_or_note"):
            ent["disentangle_note"] = sanitise(e["disentangle_or_note"], e["id"])
        if e.get("validation_caveat"):
            ent["validation_caveat"] = sanitise(e["validation_caveat"], e["id"])
        if e.get("basis_label"):
            ent["basis_label"] = sanitise(e["basis_label"], e["id"])
        if e.get("numeric_basis"):
            nb = e["numeric_basis"]
            ent["numeric_basis_not_displayed"] = {
                "statement": nb.get("statement", ""), "basis": nb.get("basis", ""),
                "display_rule": nb.get("display_rule", ""),
                "note": "Traceability only. Never rendered; the public page shows basis_label instead (contract G §2/§3).",
            }
        entries.append(ent)

    for e in frag_src:
        # Contract §6: explanation primary; core==purpose scope phrase shown at most
        # once, so core_definition is dropped from the public package entirely.
        bad = re.search(r"\b(?:CLM|SRC)-", json.dumps(e.get("educational_explanation") or ""))
        if bad:
            failures.append("%s educational_explanation contains internal ID" % e["id"])
        if e.get("applications_display"):
            failures.append("%s fragment has non-empty applications_display in source" % e["id"])
        ent = {
            "id": e["id"], "name": e["name"], "kind": e["kind"],
            "education_status": "fragment_draft",
            "validation_status": "FRAGMENT_DRAFT",
            "educational_explanation": sanitise(e["educational_explanation"], e["id"]),
            "intuitive_summary": sanitise(e.get("intuitive_summary", ""), e["id"]),
            "engineering_purpose": sanitise(e.get("engineering_purpose", ""), e["id"]),
            "typical_inputs": plain_list(e.get("typical_inputs"), e["id"]),
            "typical_outputs": plain_list(e.get("typical_outputs"), e["id"]),
            "key_assumptions": plain_list(e.get("key_assumptions"), e["id"]),
            "limitations": sanitise(e.get("limitations", ""), e["id"]),
            "prerequisites": prereqs(e.get("prerequisites_structured"), e["id"]),
            "worked_example_refs": [], "comparison_refs": [], "pathway_refs": [],
            "evidence_label": evidence_label(e, False),
        }
        SANITISATIONS.append("%s: evidence_label set to %r (generated display label, I29-01)" % (e["id"], ent["evidence_label"]))
        if e["id"] == "MTH-047":
            ent["endpoint_selection_only"] = True
        # I27-04: log the by-design fragment field drop like every other transformation.
        SANITISATIONS.append("%s: core_definition dropped from public package (fragment scope-phrase duplication, contract G §6)" % e["id"])
        entries.append(ent)

    # Iteration 26/28 gate: banned production-narration / shorthand patterns must not
    # survive. evidence_label is a legitimate public draft label and is excluded by
    # field classification; numeric_basis_not_displayed is non-rendered traceability.
    for e in entries:
        blob = json.dumps({k: v for k, v in e.items()
                           if k not in ("numeric_basis_not_displayed", "evidence_label")}, ensure_ascii=False)
        for pat in banned_hits(blob):
            failures.append("%s banned pattern %r survived sanitisation" % (e["id"], pat))

    if failures:
        for f in failures:
            print("ERROR:", f)
        raise SystemExit("FAIL CLOSED: %d transfer errors" % len(failures))

    # ---- Guide bodies: worked examples (B), comparisons (C), pathways (D) ----
    vocab = json.loads(read(os.path.join(ROOT, "Site", "src", "data", "vocab.json")))
    vocab_ids = {x["id"] for x in vocab["methods"] + vocab["technologies"]}
    field_ids = {x["id"] for x in json.loads(read(os.path.join(ROOT, "Site", "src", "data", "fields.json")))}
    allowed_ids = vocab_ids | field_ids

    def related_ids(*texts):
        found = []
        for t in texts:
            for m in re.finditer(r"\b(?:MTH|TEC)-\d{3}\b|\bFLD-[A-Z]{2}-\d{2}\b", t or ""):
                if m.group(0) in allowed_ids and m.group(0) not in found:
                    found.append(m.group(0))
        return found

    guides = []          # metadata for the package
    guide_files = {}     # slug -> (frontmatter dict, body)

    def add_guide(gid, gtype, title, body, link_texts, correction_note=None):
        body = sanitise_guide_body(body.strip(), "guide:%s" % gid)
        if re.search(r"\b(?:CLM|SRC)-", body):
            raise SystemExit("FAIL CLOSED: internal ID in guide %s" % gid)
        for pat in banned_hits(body):
            raise SystemExit("FAIL CLOSED: banned pattern %r in guide %s (I25-01/I25-02/I27-03)" % (pat, gid))
        for dep in DEFERRED:
            if re.search(r"\b%s\b" % dep, body):
                raise SystemExit("FAIL CLOSED: deferred %s appears in guide %s" % (dep, gid))
        rel = related_ids(title, *link_texts)
        guides.append({"id": gid, "type": gtype, "title": title, "slug": slug(gid),
                       "related_ids": rel, "correction_note": correction_note,
                       "synthetic_label": gtype == "worked_example"})
        guide_files[slug(gid)] = (
            {"id": gid, "title": title, "type": gtype, "related_ids": ",".join(rel)}, body)

    # Worked examples from I19 B (WE-1..WE-7; WE-4 split a/b per I20 review)
    b_text = read(os.path.join(I19, "B_worked_examples.md"))
    we_sections = re.split(r"(?m)^## (WE-\d)\s+—\s+(.*)$", b_text)
    # re.split with groups: [pre, id, title, body, id, title, body, ...]
    we_map = {}
    for i in range(1, len(we_sections), 3):
        body = re.split(r"(?m)^## ", we_sections[i + 2])[0]  # drop trailing coverage note etc.
        we_map[we_sections[i]] = (we_sections[i + 1].strip(), body)
    if sorted(we_map) != ["WE-1", "WE-2", "WE-3", "WE-4", "WE-5", "WE-6", "WE-7"]:
        raise SystemExit("FAIL CLOSED: worked-example sections %s" % sorted(we_map))
    corrections = {
        "WE-4b": ("Convention disclosure: the molar volume 22 414 cm³/mol used in "
                  "this example is the old STP convention (0 °C, 1 atm). At the modern 100 kPa STP the "
                  "molar volume is about 22 711 cm³/mol (about 1.3% difference). The convention travels "
                  "with the number; do not mix conventions."),
        "WE-5": ("Convention disclosure: the gas-volume figure in this example uses "
                 "the same old-STP convention (22.414 L/mol) as WE-4b. The convention must travel with "
                 "the figure wherever it is reused."),
    }
    for wid in ["WE-1", "WE-2", "WE-3", "WE-5", "WE-6", "WE-7"]:
        title, body = we_map[wid]
        add_guide(wid, "worked_example", "%s — %s" % (wid, title), body,
                  [title, body[:700]], corrections.get(wid))
    t4, b4 = we_map["WE-4"]
    parts = re.split(r"(?m)^### (WE-4[ab])\b[^\n]*—\s+(.*)$", b4)
    sub = {}
    for i in range(1, len(parts), 3):
        sub[parts[i]] = (parts[i + 1].strip(), parts[i + 2])
    # The WE-4 lead-in (before WE-4a) is dropped from display but used for links.
    we4_intro = parts[0]
    if sorted(sub) != ["WE-4a", "WE-4b"]:
        raise SystemExit("FAIL CLOSED: WE-4 sub-sections %s" % sorted(sub))
    for wid in ["WE-4a", "WE-4b"]:
        title, body = sub[wid]
        add_guide(wid, "worked_example", "%s — %s" % (wid, title), body,
                  [t4, title, we4_intro, body[:900]], corrections.get(wid))

    # Comparisons from I19 C (C-1..C-8), with the two Iteration 20 corrections.
    c_text = read(os.path.join(I19, "C_method_comparisons.md"))
    c_parts = re.split(r"(?m)^## (C-\d)\b[^\n—]*—\s+(.*)$", c_text)
    c_map, not_made = {}, ""
    for i in range(1, len(c_parts), 3):
        cid, ctitle, cbody = c_parts[i], c_parts[i + 1].strip(), c_parts[i + 2]
        if cid == "C-8":
            # C-8 is followed by "Comparisons deliberately NOT made" (no C- id).
            bits = re.split(r"(?m)^## ", cbody)
            cbody = bits[0]
            if len(bits) > 1:
                not_made = bits[1]
        c_map[cid] = (ctitle, cbody)
    if sorted(c_map) != ["C-%d" % n for n in range(1, 9)]:
        raise SystemExit("FAIL CLOSED: comparison sections %s" % sorted(c_map))

    c2_body = c_map["C-2"][1]
    c2_new, n2 = re.subn(
        r"SHAP MTH-016 can afterwards\s+explain either model's output — explaining the \*model\*, not the process",
        "SHAP (MTH-016) may afterwards audit the PLS predictor; PCA monitoring diagnosis instead uses "
        "scores/loadings and T²/Q contribution analysis — explaining the *model*, not directly the process",
        c2_body, flags=re.S)
    if n2 != 1:
        raise SystemExit("FAIL CLOSED: C-2 SHAP sentence not found for patch (n=%d)" % n2)
    c_map["C-2"] = (c_map["C-2"][0], c2_new)
    SANITISATIONS.append("guide:C-2: SHAP sentence corrected per Iteration 20 E review (SHAP audits a PLS predictor; PCA diagnosis uses scores/loadings and T²/Q contributions)")

    c4_body = c_map["C-4"][1]
    c4_new, n4 = re.subn(
        r"Characterise in chain order — isotherm supplies the\s+equilibrium input, BET ranks candidate solids,\s+"
        r"breakthrough converts\s+equilibrium into a demonstrable working capacity, and only then is a cycle\s+"
        r"\(TEC-013\) designed\. Skipping a stage does not save time; it moves the missing\s+measurement into the plant\.",
        "Characterise in chain order — the isotherm supplies the equilibrium input; BET is an independent "
        "ranking comparator run alongside isotherm work (a solid can be breakthrough-tested without a BET "
        "area, and vice versa — BET is not a prerequisite gate); breakthrough converts equilibrium into a "
        "demonstrable working capacity, and only then is a cycle (TEC-013) designed. Skipping a stage does "
        "not save time; it moves the missing measurement into the plant.",
        c4_body, flags=re.S)
    if n4 != 1:
        raise SystemExit("FAIL CLOSED: C-4 decision-rule sentence not found for patch (n=%d)" % n4)
    c_map["C-4"] = (c_map["C-4"][0], c4_new)
    SANITISATIONS.append("guide:C-4: BET placement clarified per Iteration 20 E review (independent comparator, not a prerequisite gate)")

    c_corrections = {
        "C-2": ("Correction applied in this public package: SHAP may audit the "
                "PLS predictor; PCA diagnosis uses scores/loadings and T²/Q contributions, not SHAP values "
                "on scores."),
        "C-4": ("Clarification applied in this public package: BET is an "
                "independent ranking comparator alongside isotherm work, not a prerequisite gate before "
                "breakthrough testing."),
    }
    for cid in ["C-%d" % n for n in range(1, 9)]:
        title, body = c_map[cid]
        add_guide(cid, "comparison", "%s — %s" % (cid, title), body,
                  [title, body[:700]], c_corrections.get(cid))

    # Pathways from I19 D §2 only (LP-1..LP-6); §3/appendix excluded (deferred IDs live there).
    d_text = read(os.path.join(I19, "D_learning_prerequisites.md"))
    lp_parts = re.split(r"(?m)^### (LP-\d)\s+—\s+(.*)$", d_text)
    lp_map = {}
    for i in range(1, len(lp_parts), 3):
        body = re.split(r"(?m)^## ", lp_parts[i + 2])[0]  # §3 extract + appendix stay out
        lp_map[lp_parts[i]] = (lp_parts[i + 1].strip(), body)
    if sorted(lp_map) != ["LP-%d" % n for n in range(1, 7)]:
        raise SystemExit("FAIL CLOSED: pathway sections %s" % sorted(lp_map))
    for lpid in ["LP-%d" % n for n in range(1, 7)]:
        title, body = lp_map[lpid]
        add_guide(lpid, "pathway", "%s — %s" % (lpid, title), body,
                  [title, body[:700]], None)

    if failures:
        for f in failures:
            print("ERROR:", f)
        raise SystemExit("FAIL CLOSED: %d guide sanitisation errors" % len(failures))

    not_made_lines = []
    if not_made:
        nm = sanitise_guide_body(not_made, "guide:not-made").strip()
        nm = nm.split("\n", 1)[1] if "\n" in nm else nm  # drop the heading line itself
        not_made_lines = [ln.strip(" -*") for ln in nm.splitlines() if ln.strip()]

    prerequisite_rules = [
        "STRICT prerequisite: the method cannot be meaningfully used or interpreted without this concept — removing it makes the operating principle unintelligible or the result uninterpretable.",
        "HELPFUL background: learning is faster or safer with it, but the method can be operated without it (the instrument or software may encapsulate it).",
        "ADVANCED follow-up: builds on this method; listed so you know where the road goes next — never as a prerequisite.",
        "Co-occurrence is not a prerequisite: appearing together in field documents or related-concept lists does not prove a conceptual dependency, and no prerequisite here was inferred that way.",
        "Order in prose is not strictness, and being able to run software is not the same as satisfying a STRICT item.",
    ]

    package = {
        "package_id": "EDUCATIONAL-LAYER-1.2-PUBLIC",
        "package_version": "1.2.0",
        "source": {
            "layer_id": "EDUCATIONAL-LAYER-1.2",
            "version": "1.2",
            "source_sha256": sha256(src_path),
            "source_path": "EDUCATIONAL-LAYER-1.2 (hash-verified at transfer; internal source not copied)",
            "release_manifest_sha256": "7c19042e31e353d1e7edfbb29850c1ed4259ec0977de6727aaf400a65703af9a",
            "predecessor_sha256": pred_hash,
            "predecessor_id": "EDUCATIONAL-LAYER-1.1",
            "base_release": "CONTENT-RELEASE-1.10",
            "site_data_release": "CONTENT-RELEASE-1.11",
            "audit": "Independent audit PASS_WITH_QUALIFICATIONS; successor corrections for TEC-007, TEC-008 and MTH-041 independently verified",
            "note": ("Public package contains displayable fields only. Internal claim/source identifiers, "
                     "provenance fields and audit artifacts are excluded by design; see Data/EducationalLayer/README.md."),
        },
        "counts": {"promoted": 28, "fragment_drafts": 16, "deferred_excluded": 6,
                   "worked_examples": 7, "worked_example_display_units": 8,
                   "comparisons": 8, "pathways": 6},
        "excluded_deferred_ids": DEFERRED,
        "entries": entries,
        "guides": guides,
        "prerequisite_rules": prerequisite_rules,
        "comparisons_deliberately_not_made": not_made_lines,
        "sanitisations": _public_log(SANITISATIONS),
    }

    # ---- Write outputs (deterministic) ----
    def write_text(path, text):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)

    # Explicit, narrowly scoped cleanup (Iteration 39, AUD38-06): the
    # superseded Layer 1.1 package data file at this exact path is removed
    # deterministically. No other file is touched by this step.
    stale_11 = os.path.join(ROOT, "Site", "src", "data", "educational-layer-1.1.json")
    if os.path.exists(stale_11):
        os.remove(stale_11)
        print("removed superseded Site/src/data/educational-layer-1.1.json")

    pkg_path = os.path.join(ROOT, "Site", "src", "data", "educational-layer-1.2.json")
    write_text(pkg_path, json.dumps(package, ensure_ascii=False, indent=1, sort_keys=False) + "\n")

    guides_dir = os.path.join(ROOT, "Site", "src", "content", "guides")
    os.makedirs(guides_dir, exist_ok=True)
    for existing in os.listdir(guides_dir):
        if existing.endswith(".md"):
            os.remove(os.path.join(guides_dir, existing))
    for gslug, (fm, body) in sorted(guide_files.items()):
        head = "---\n" + "".join('%s: %s\n' % (k, json.dumps(v, ensure_ascii=False)) for k, v in fm.items()) + "---\n\n"
        write_text(os.path.join(guides_dir, gslug + ".md"), head + body + "\n")

    out_hashes = [{"path": os.path.relpath(pkg_path, ROOT).replace(os.sep, "/"), "sha256": sha256(pkg_path)}]
    for gslug in sorted(guide_files):
        p = os.path.join(guides_dir, gslug + ".md")
        out_hashes.append({"path": os.path.relpath(p, ROOT).replace(os.sep, "/"), "sha256": sha256(p)})

    transfer_manifest = {
        "iteration": 37,
        "package_id": package["package_id"], "package_version": package["package_version"],
        "source_verified": {
            "manifest_files_verified": len(verified), "manifest": verified,
            "predecessor_sha256": pred_hash, "predecessor_ok": True,
            "audit_verdict": "Iteration 36 independent audit: PASS_WITH_QUALIFICATIONS",
            "contract": "G_public_integration_contract.md (Iteration 23) applied as amended by Iteration 37 guide-body replacements (I37 rules)",
        },
        "source_sha256": sha256(src_path),
        "counts": package["counts"],
        "excluded_deferred_ids": DEFERRED,
        "outputs": out_hashes,
        "sanitisations": _public_log(SANITISATIONS),
        "excluded_fields_note": ("All source fields not in the display whitelist were excluded, including "
                                 "core_definition_1_9, operating_principle_superseded_1_9, limitations_superseded_1_9, "
                                 "definition_field_1_9, source_links_claims_moved_from_prose, source_ids_1_9, "
                                 "evidence_basis, change summaries, sources_consulted, "
                                 "registry_action_required_before_registration, operating_principle_corrected "
                                 "and raw numeric_basis (kept only as non-displayed traceability)."),
    }
    dl_dir = os.path.join(ROOT, "Data", "EducationalLayer")
    write_text(os.path.join(dl_dir, "TRANSFER_MANIFEST.json"),
               json.dumps(transfer_manifest, ensure_ascii=False, indent=1) + "\n")
    write_text(os.path.join(dl_dir, "README.md"), README_TEXT)

    print("OK package_version=%s entries=%d guides=%d outputs=%d sanitisations=%d"
          % (package["package_version"], len(entries), len(guides), len(out_hashes), len(SANITISATIONS)))
    print("promoted:", [e["id"] for e in entries if e["education_status"] == "promoted"])
    print("fragments:", [e["id"] for e in entries if e["education_status"] == "fragment_draft"])


README_TEXT = """# Educational Layer 1.2 — public package

Versioned public-facing package derived from **EDUCATIONAL-LAYER-1.2**
(successor to Layer 1.1; independently audited).
The internal repository remains the authoritative scientific source and is
never modified by the transfer. This package supersedes the Layer 1.1 public
package; the stale `educational-layer-1.1.json` data file is removed by the
transfer.

## Contents

- `Site/src/data/educational-layer-1.2.json` — the public package
  (`EDUCATIONAL-LAYER-1.2-PUBLIC`, package version `1.2.0`): 28 promoted
  entries, 16 fragment drafts, guide metadata (7 worked examples shown as 8
  display units because WE-4 splits WE-4a/WE-4b, 8 comparisons, 6 pathways).
- `Site/src/content/guides/*.md` — worked-example, comparison and pathway
  bodies transferred from the source guide documents with the specified
  corrections, the logged sanitisations, and the guide-body replacements
  (C-2 steady-state wording, C-2 closing, C-6 closing, LP-1 guardrail,
  WE-5 STP convention note and superlative removal).
- `TRANSFER_MANIFEST.json` — source/output SHA-256 inventory, counts,
  exclusions and the sanitisation log for this transfer.
- `Scripts/transfer_educational_layer_1_2.py` — the fail-closed transfer
  (hash verification, audit-verdict gate, token census). Re-running it
  regenerates the outputs deterministically.
- `Scripts/validate_educational_layer.py` — public-side fail-closed
  validation of the package, guide bodies and (after a build) rendered HTML.

## Mapping rules (contract G)

- Displayable promoted fields only: definition, intuitive summary, operating
  principle, purpose, inputs/outputs, assumptions, applications, limitations,
  disentangle note, basis label, caveat, structured prerequisites.
- Fragment drafts render explanation-first; the duplicated scope phrase
  (`core_definition` == `engineering_purpose`) is not carried into the public
  package, and the empty applications section is omitted, never back-filled.
- The six deferred concepts (MTH-038/045/046/048/054/056) have no educational
  entry and no guide content.
- No internal claim/source identifiers (`CLM-`, `SRC-`) appear in any
  student-facing field or rendered educational section. Taxonomy IDs
  (MTH-/TEC-/FLD-) are intentional cross-references and render as links.
- Caveats stay adjacent to their statements: TEC-002 after its definition,
  TEC-008's basis label with its operating principle, TEC-010's
  necessary-but-not-sufficient limits with its operating principle.
- TEC-008's structured numeric basis is kept in the package as non-displayed
  traceability only; the page shows the basis label, never the raw statement.
- Worked examples keep their illustrative/synthetic labelling; synthetic
  values are teaching assumptions, not measurements.
- MTH-047 renders as endpoint-selection logic only (no test protocols).

## Version note

Layer 1.2 was authored against CONTENT-RELEASE-1.10 vocabulary and is paired
with CONTENT-RELEASE-1.11 on this site. Explanations are attributed to the
educational layer, not to the site's data release, and no registry claim
status is upgraded by displaying them. Educational explanations are labelled
as textbook synthesis or educational drafts; they are not independent
scientific verification of the underlying claims.
"""


if __name__ == "__main__":
    main()
