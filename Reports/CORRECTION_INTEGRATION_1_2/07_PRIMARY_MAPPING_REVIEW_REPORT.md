# 07 — PRIMARY Mapping Evidence Review (Stage E)

**Correction:** `PC-0011` (`CATEGORY_B_IMPORTANT`)
**Inputs:** all 79 Stage 5.1-retained PRIMARY mappings whose sole publication evidence carries a placeholder DOI.

---

## 1. Method and rules

For each mapping the supporting publication's canonical `authorship_status`, `doi_status`, `authors`, `authorship_source_url` and `authorship_note` were inspected, together with the mapping's declared/core-area hits, evidence-row count and source-ID count. A placeholder DOI was **not** treated as proof of wrong attribution, and a title/subject match was **not** treated as proof of authorship.

| Rule | Applied classification |
|---|---|
| All cited publications have an author-token match and declared/core corroboration | `VERIFIED_ATTRIBUTION` — retain PRIMARY |
| At least one `AUTHORSHIP_PARTIALLY_VERIFIED` publication (title-search candidate, DOI not assigned) | `ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS` — retain PRIMARY |
| No cited publication has any author-token match (placeholder / ambiguous / unverifiable / identity-unverified) | `UNVERIFIED_ATTRIBUTION` — downgrade to SECONDARY |
| No declared/core corroboration or fewer than two evidence rows | `INSUFFICIENT_EVIDENCE_TO_ASSESS` — downgrade to SECONDARY |

## 2. Outcome — all 79 adjudicated

| Action | Count |
|---|---:|
| Retained PRIMARY (`VERIFIED_ATTRIBUTION` 51 + `ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS` 17) | **68** |
| Downgraded to SECONDARY (`UNVERIFIED_ATTRIBUTION` 10 + `INSUFFICIENT_EVIDENCE_TO_ASSESS` 1) | **11** |
| Deleted mappings | **0** |

Full row-level detail: `06_PRIMARY_MAPPING_EVIDENCE_REVIEW.csv` (79 rows). Each canonical link now carries `attribution_status`, `evidence_basis` (publication → authorship/DOI status), and `primary_evidence_review`; the corresponding `faculty.json` array entry was synchronised with the canonical link. All 11 tier changes are in `_e_changes.jsonl` with reason and evidence.

**Important qualification:** `VERIFIED_ATTRIBUTION` here means the canonical `authorship_status = AUTHORSHIP_VERIFIED` (faculty surname-token match against a CrossRef title-search candidate with similarity 1.000; the candidate DOI was used as author-list evidence only and never assigned as the publication DOI). It is not full-text or experimental verification. The `AUTHORSHIP_VERIFIED` label itself was kept exactly as in the release; no competing terminology was introduced for authorship status.

## 3. Recalculated counts after the 11 downgrades

| Measure | Before (1.1) | After (1.2) |
|---|---:|---:|
| Total mappings | 488 | 488 |
| PRIMARY | 161 | **150** |
| SECONDARY | 203 | **214** |
| OCCASIONAL | 124 | 124 |
| Fields with any mapping | 63 | 63 |
| Fields with PRIMARY mapping | 48 | **47** |
| Fields with PRIMARY/SECONDARY mapping | 60 | 60 |

The 48→47 change is a genuine consequence of one downgrade removing a field's last PRIMARY link; it was **not** forced back to 48. Coverage tables (`field_coverage.json`, `institution_coverage.json`, `mapping_summary.json`) were deterministically regenerated from canonical links.

Institution primary/secondary links: UT 68/102 → 64/106, SUT 38/40 → 32/46, AUT 55/61 → 54/62. These shifts correspond exactly to the 11 downgrades by faculty.

## 4. Distinguished states

The release now distinguishes, at mapping level:

- `VERIFIED_ATTRIBUTION` — canonical author-token match (51 mappings);
- `ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS` — partial authorship match (17);
- `UNVERIFIED_ATTRIBUTION` — no author-token match (10; tier downgraded, explicit note);
- `INSUFFICIENT_EVIDENCE_TO_ASSESS` — weak corroboration (1; tier downgraded).

Additionally, `PUB-0113/SUT-019` carries the canonical `UNVERIFIED_ATTRIBUTION` state established under `PC-0009`.

## 5. Limitations

- No new author list, DOI or external source was invented; the 35 publications without author strings remain so.
- 17 "qualified" mappings still rest on a title-search candidate whose DOI was never assigned; this is flagged, not hidden.
- Tier changes are evidence-based reclassifications of **claims about a faculty member's research specialisation**, not judgements about the publications' scientific validity.

**Evidence:** `_e1_analyze.py`, `_e_rows.json`, `_e2_apply.py`, `06_PRIMARY_MAPPING_EVIDENCE_REVIEW.csv`, `_e_summary.json`, `_e_changes.jsonl`.
