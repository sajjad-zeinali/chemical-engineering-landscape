# Claim Verification Depth Audit — Independent Audit of Iteration 8

**Project:** Chemical Engineering Research Landscape  
**Audit:** Product Improvement — Iteration 8.1 (Independent Verification)  
**Date:** 2026-12-17  
**Evidence inspected:** `Data/Releases/CONTENT-RELEASE-1.4/AUDIT_OVERLAY.json`; `Data/Releases/CONTENT-RELEASE-1.4/registry/claims.jsonl` (and per-domain claims_*.jsonl); `Site/src/data/audit_semantics.json` (derived); `Site/src/pages/fields/[id].astro` and `Site/src/pages/claims/[id].astro` (templates); generated HTML for CLM-BI00001, CLM-EN00024, CLM-EN00016.

---

## A. Verification-depth distribution (independently recomputed)

**Independent verification method:** Parsed `AUDIT_OVERLAY.json`'s `claim_audit_status` object (1,000 claim records), tallied each record's `verification_depth` field, and compared to the Iteration 8 claim of "921/1,000 REGISTRY_METADATA_ONLY."

**Results:**
| Verification depth | Count | % of 1,000 |
|---|---|---|
| REGISTRY_METADATA_ONLY | 921 | 92.1% |
| REGISTRY_FULL_TEXT_STATUS | 37 | 3.7% |
| METADATA_ONLY | 12 | 1.2% |
| GAP_RECORD | 9 | 0.9% |
| ASSUMPTION_ONLY | 2 | 0.2% |
| METADATA_AND_ABSTRACT | 1 | 0.1% |
| REGISTRY_PLUS_SOURCE_CONTEXT | 1 | 0.1% |
| INTERNALLY_INCONSISTENT_RECORD | 1 | 0.1% |
| PARTIAL_METADATA | 1 | 0.1% |
| INTERPRETATION_ONLY | 1 | 0.1% |
| SOURCE_TYPE_OFFICIAL | 1 | 0.1% |
| OFFICIAL_SOURCE | 1 | 0.1% |
| REGISTRY_PLUS_DOMAIN_KNOWLEDGE | 1 | 0.1% |
| ASSUMPTION_OR_INTERPRETATION_ONLY | 4 | 0.4% |
| PARTIAL_BIBLIOGRAPHIC | 1 | 0.1% |
| PUBLISHER_PDF | 1 | 0.1% |
| BIBLIOGRAPHIC_ONLY | 1 | 0.1% |
| PUBLISHER_PAGE_CONFIRMED | 1 | 0.1% |
| REGISTRY_PLUS_PUBLISHER_SUMMARY | 1 | 0.1% |
| FULL_TEXT_CONFIRMED | 1 | 0.1% |
| REGISTRY_PLUS_CROSS_FIELD_CHECK | 1 | 0.1% |
| **Total** | **1,000** | **100.0%** |

**Verification against Iteration 8 claim:**
- "921 of 1,000 claims have REGISTRY_METADATA_ONLY depth": **CONFIRMED** (exactly 921).
- Total claims = 1,000: **CONFIRMED**.
- "Only 37 carry REGISTRY_FULL_TEXT_STATUS": **CONFIRMED** (exactly 37).
- The remaining 79 claims (1,000 − 921) do NOT all have "full-text" depth. They span ~20 distinct depth categories, of which only REGISTRY_FULL_TEXT_STATUS (37) and FULL_TEXT_CONFIRMED (1) indicate full-text engagement. The rest are GAP_RECORD, ASSUMPTION_ONLY, METADATA_ONLY, etc.

**Assessment:** The Iteration 8 figure "921/1,000 metadata-only" is numerically accurate. However, the report's framing — "921 metadata-only vs. 79 others" with an implication that the 79 are meaningfully deeper — is a simplification. Of the 79 non-921 claims, only 38 (37 REGISTRY_FULL_TEXT_STATUS + 1 FULL_TEXT_CONFIRMED) indicate any full-text engagement; the remaining 41 are gap/assumption/bibliographic/metadata-only variants. The report's phrase "a handful carry abstract/publisher-level depths" understates the diversity of the 79 categories but does not misstate the headline number.

**Evidence status cross-check (independently recomputed):**
| Evidence status | Count |
|---|---|
| VERIFIED_WITH_QUALIFICATIONS | 693 |
| PARTIALLY_SUPPORTED | 291 |
| UNVERIFIABLE | 9 |
| UNSUPPORTED | 7 |
| **Total** | **1,000** |
This matches Iteration 8's reported distribution exactly. No claim is presented as unqualifiedly verified.

## B. Source of the classifications

**Origin:** `AUDIT_OVERLAY.json` (Release 1.4), which carries `claim_audit_status` (normalized audit_status codes) and `claim_audit_status_raw` (full records with `verification_depth` and `findings`). The overlay `release` field = CONTENT-RELEASE-1.4; all statuses/assessments are untouched from 1.3 (only the `release` field and a note changed).

**Derived website data:** `Scripts/build_website_data.py` copies the overlay verbatim into `Site/src/data/audit_semantics.json`, normalizing `claim_audit_status` to the canonical audit_status code while preserving `claim_audit_status_raw` (with `verification_depth`). No status is upgraded, merged, or hidden (per the script's own note).

**Conclusion:** The depth classifications originate from the release audit overlay, are copied verbatim to the website data, and are not fabricated or upgraded. **`PASS`.**

## C. Website presentation of verification depth

**Templates inspected:**
- `Site/src/pages/fields/[id].astro` (lines 45–47, 133, 142)
- `Site/src/pages/claims/[id].astro` (lines 20, 73, 75)

**Field page behavior:** Each evidence row renders `{r.depth && <span class="small mono muted">depth: {r.depth}</span>}`. The panel preamble states: "Verification depth is shown per claim: for most claims it is REGISTRY_METADATA_ONLY — the registry metadata was checked, which is weaker than reading the source full text."

**Claim page behavior:** Each claim page renders `Verification depth: {depth}` with the gloss: when depth === 'REGISTRY_METADATA_ONLY', "— the registry metadata was checked; the source full text was not independently re-read for this assessment."

**Generated HTML verification (independently inspected):**
- CLM-BI00001 page: depth = REGISTRY_METADATA_ONLY; metadata-only gloss present; release 1.4 footer present; evidence status badge present. ✓
- CLM-EN00024 page: depth = REGISTRY_METADATA_ONLY; gloss present; release 1.4 footer present. ✓
- CLM-EN00016 page: depth shown (claim page exists; claim not deleted, just uncited by EN-04). ✓

**Conclusion:** The website presents verification depth per claim on both field evidence panels and claim pages, with an explicit, accurate gloss distinguishing metadata-only checking from full-text reading. **`PASS`.**

## D. Could a visitor mistake metadata verification for full-text scientific verification?

**Assessment:** The risk is low but not zero.
- The field-page preamble explicitly says REGISTRY_METADATA_ONLY means "the registry metadata was checked, which is weaker than reading the source full text."
- The claim-page gloss for REGISTRY_METADATA_ONLY explicitly says "the source full text was not independently re-read for this assessment."
- However, the evidence *status* badge (e.g., "Verified with qualifications") is displayed prominently alongside the depth, and a visitor skimming might read "Verified with qualifications" and infer full support without noticing the smaller "depth: REGISTRY_METADATA_ONLY" annotation. The gloss mitigates but does not eliminate this.

**Conclusion:** The distinction is disclosed clearly on every claim page and field evidence panel, but the prominence of the status badge vs. the depth annotation leaves residual ambiguity for a skimming visitor. **`PASS_WITH_QUALIFICATIONS`.**

## E. What the depth distribution does NOT prove

- `REGISTRY_METADATA_ONLY` (921 claims) does NOT mean the source's full text was read or that the source supports the statement; it means the registry metadata was checked.
- `REGISTRY_FULL_TEXT_STATUS` (37 claims) does not necessarily mean a full independent re-read was performed by this project; the overlay semantics define what it means within this project's policy.
- The 16 source-less claims (9 UNVERIFIABLE gap records + 7 UNSUPPORTED assumption/interpretation records) are correctly badged and not presented as sourced findings.
- DOI status stands at 375 REAL_DOI / 136 DOI_NOT_AVAILABLE / 5 DOI_NOT_VERIFIED; no DOI was fabricated (per Iteration 8; not independently re-verified at source level in this audit).

**Overall verification-depth verdict:** The 921/1,000 figure is accurate; depth is transparently displayed with an accurate gloss; the simplification of the 79 non-921 claims is minor. **`PASS_WITH_QUALIFICATIONS`.**
