# Evidence and Provenance Audit — Product Improvement Iteration 6

**Project:** Chemical Engineering Research Landscape
**Authoritative release:** `Data/Releases/CONTENT-RELEASE-1.2` (frozen, immutable)
**Audit scope:** Sources, claims, claim-source relationships, evidence assessments, confidence labels, DOI statuses, faculty-publication mappings, trend evidence, topic-source relationships
**Coverage:** Complete inspection of AUDIT_OVERLAY.json, sources.json, claims.json, relations.jsonl, CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json, trend_signals.json, publications.json, faculty.json

---

## 1. Evidence system overview

| Metric | Value |
|--------|-------|
| Sources | 516 |
| Claims | 1,000 |
| Claim–source links | 1,301 |
| Claims with no source (gap records) | 16 |
| Contradiction/evidence gap issues | 30 |

---

## 2. Claim audit status distribution

The audit overlay (`AUDIT_OVERLAY.claim_audit_status`) assesses all 1,000 claims:

| Status | Count | Meaning |
|--------|-------|---------|
| VERIFIED_WITH_QUALIFICATIONS | 693 | Supported with stated qualifications; not fully verified |
| PARTIALLY_SUPPORTED | 291 | Evidence is partial or weak; not fully verified |
| UNVERIFIABLE | 9 | Evidence could not be verified |
| UNSUPPORTED | 7 | Sources did not support the finding |

**Schema classification:** 16 claims are `NOT_APPLICABLE` (intentional evidence-gap/governance records exempt from "claim without source" validation).

**Key finding:** The website consistently distinguishes evidence levels. Every claim page shows:
- Claim type (registry self-description, NOT an audit outcome)
- Evidence status badge with plain-language label and hint
- Confidence (separate from evidence status)
- Source table with DOI status and verification status

Qualified, partial, unverifiable, and unsupported statuses are never shown as fully verified.

---

## 3. Known qualifications — verification

### 3.1 PUB-0113 exclusion

**Status: Properly preserved.**

`PUB-0113` ("Simulating Carbon Mineralization at Pore Scale in Capillary Networks of Digital Rock", DOI 10.1007/s11242-025-02193-1):
- `faculty_id: null`
- `attribution_status: UNVERIFIED_ATTRIBUTION`
- `active_attribution: false`
- `legacy_faculty_id: SUT-019` (retained as provenance only)
- Excluded from active statistics
- No replacement faculty guessed

CrossRef verification confirmed the DOI resolves, but no linked faculty surname token matched. The exclusion is correct and transparently disclosed.

### 3.2 TRD-0009 unsupported status

**Status: Corrected in CONTENT-RELEASE-1.2.**

The original off-topic citations (SRC-PS0050 debottlenecking 2016, SRC-PS0051 compartmental modelling 2019) were replaced with SRC-PS0055 (CCPS Guidelines for Pressure Relief and Effluent Handling Systems, 2nd ed., 2017) and SRC-PS0056 (Huff, "Relief system design scope of CCPS effluent handling guidelines", Plant/Operations Progress 11(2):53–55, 1992 — CrossRef-verified).

Current state:
- `source_ids: ["SRC-PS0055", "SRC-PS0056"]`
- `status: DOCUMENTED`
- `evidence_note: "Standards/practice evidence; not a global adoption measure."`

The signal is about standards/practice scope, not deployment data. The "UNSUPPORTED" classification from earlier reports no longer applies to the current release data. The qualification ("not a global adoption measure", "STPA case studies not retrieved") is preserved.

### 3.3 Partially supported claims

**Status: Preserved and clearly displayed.**

291 claims are PARTIALLY_SUPPORTED. Each claim page shows:
- Evidence status badge: "Partially supported — Evidence is partial or weak; the claim is not fully verified."
- Source identifiers recorded directly on the claim
- No source added by keyword or field similarity

The claim page template explicitly states: "This page separates the scientific statement from its evidence assessment. The status below is carried verbatim from the release audit overlay; it is not a new judgement."

### 3.4 Unresolved topic-to-source references (42 edges)

**Status: Disclosed as a known limitation.**

From the Iteration 3 Relationship Validation Report: "42 proposed edges were skipped because the target has no canonical node. All are topic↔source references where the cited SRC-* identifier is not present in sources.json (examples: TOP-BI-06 → SRC-BI0010, TOP-MA-01 → SRC-MA0001)."

**Verification:** My inspection of the combined `topics.json` found 1 topic (TOP-BI-33, "Nutraceuticals and functional foods") with no `source_ids` array. The 42 figure refers to relation edges in `relations.jsonl` where a topic is linked to a source ID that doesn't exist in the source registry. These are dangling references that were skipped during index building, not silently resolved.

**Cannot fix:** Requires a new documented content release. Do not edit CONTENT-RELEASE-1.2 in place. Do not invent source records.

---

## 4. Source metadata quality

| Attribute | Status |
|-----------|--------|
| Source tiers (S1–S8) | Present on all sources |
| DOI status | `REAL_DOI`, `DOI_NOT_VERIFIED`, `DOI_NOT_AVAILABLE` — all shown as explicit statuses |
| 136 DOI_NOT_AVAILABLE | Preserved, never presented as clickable identifiers |
| 5 DOI_NOT_VERIFIED | Preserved, never presented as verified |
| Access dates | Present on sources |
| Verification status | Present, including sentinels (INDUSTRY_CLAIMED, PREPRINT, ASSUMPTION, UNCERTAIN, DERIVED, NO_CITABLE_DATA_FOUND) |

**Source crosswalk:** `source_crosswalk.json` maps parent project source IDs (PP-SRC-*, U-UT-*, etc.) to canonical SRC-* IDs. This preserves provenance while using stable canonical IDs.

---

## 5. Faculty-to-research mapping

| Metric | Value |
|--------|-------|
| Faculty | 101 (UT 42, SUT 31, AUT 28) |
| Faculty–field links | 488 |
| PRIMARY links | 150 |
| SECONDARY links | 214 |
| OCCASIONAL links | 124 |
| UNVERIFIED_ATTRIBUTION | Excluded from active counts |

**Attribution statuses on faculty–field links:**
- VERIFIED_ATTRIBUTION — canonical author-token match
- ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS — partial/uncertain author match
- UNVERIFIED_ATTRIBUTION — no author-token match
- INSUFFICIENT_EVIDENCE_TO_ASSESS — weak corroboration

These describe the **attribution**, not the scientific validity of the publication.

---

## 6. Trend evidence

| Metric | Value |
|--------|-------|
| Trend signals | 22 |
| All qualitative | Yes — no growth rates, rankings, market sizes, or forecasts |
| TRD-0009 | Corrected with on-topic sources (see §3.2) |

All trend signals carry explicit evidence notes stating limitations (e.g., "not a global adoption measure", "review-level evidence; maturity is described, not assigned by intuition or TRL guess").

---

## 7. Can ordinary visitors understand the difference between verified and uncertain statements?

**Yes.** The site uses multiple mechanisms:
1. Status badges with plain-language labels (e.g., "Verified with qualifications", "Partially supported", "Unsupported")
2. Status codes always shown alongside labels (no silent normalization)
3. Hint text explaining each status
4. Evidence Explorer with filterable statuses
5. About page documents the full status vocabulary
6. Field pages show evidence status distributions for linked claims
7. Limitations panels on every page remind readers that counts describe the collection, not scientific importance

---

## 8. Conclusion

The evidence system is robust and transparent. All known qualifications are preserved and properly displayed. The 42 unresolved topic-to-source references are a documented limitation requiring a future content release. No evidence was weakened or silently reclassified.
