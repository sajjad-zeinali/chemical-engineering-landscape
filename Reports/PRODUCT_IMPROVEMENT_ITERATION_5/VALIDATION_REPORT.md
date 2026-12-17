# Validation Report — Iteration 5

**Date:** 2026-12-16

## 1. Technical validation

| Check | Result |
|---|---|
| `python Scripts/build_website_data.py` | 133/133 release checksums verified; 2,959 search records; 2,959 nodes; 14,137 edges; 42 skipped edges |
| `npm run build` | 2,960 pages, 0 errors |
| `verify_freeze_checksums.py` | 109 verified, 0 problems |
| `validate_website.py` | 0 errors, 0 warnings; 2,960 pages; 95,102 internal links, 0 broken |
| `regression_1_2.py` | 22/22 pass |
| `validate_phase1.py` | 0 errors, 0 warnings; 67 docs, 516 sources, 1,000 claims |
| `validate_phase2.py` | 0 errors, 0 warnings; 101 faculty, 488 links |
| `validate_phase3.py` | 0 errors, 0 warnings; 7 accepted exceptions |
| `validate_discovery_relationships.py` | PASS; 0 errors; 1 warning (42 skipped topic→source edges) |
| `astro check` | Not run — requires new dev dependencies; deliberately skipped |

## 2. Content validation framework

| Dimension | Method | Result |
|---|---|---|
| Scientific accuracy | No scientific record edited; checksums unchanged; all added text traced to a JSON field or explicitly editorial role statement | Passed |
| Clarity | Representative pages read before/after in browser | Passed for sampled pages |
| Specificity | Topic/question descriptions retained verbatim; no generic replacement text | Passed |
| Completeness | Whole-corpus counts: 248 topic descriptions, 406 unique questions, 22 definitions for methods, 0 descriptions for technologies | Documented |
| Practical usefulness | Enrichment targeted the previously thinnest page types | Passed for sampled pages |
| Evidence traceability | Sources shown with title/tier/DOI status; claim statuses verbatim | Passed |
| Terminological consistency | Single wording for method/technology/application distinction across templates | Passed |
| Repetition | No new repeated paragraphs; absence statements used where data missing | Passed |
| Appropriate uncertainty | Verbatim statuses; no upgrade of partial/unsupported/unverified records | Passed |

Coverage categories:
- **Fully reviewed automatically:** 248 topics, 406 questions, 56 methods, 14 technologies, 1,000 claims, 301 subfield routes, 101 faculty routes, 219 publication routes (record-level checks/build).
- **Reviewed by eye:** 9 representative field pages (one per domain), one topic, one question, one method with/without definition, one technology, one publication (normal + excluded attribution), one trend (supported + unsupported), one subfield, taxonomy.
- **Unreviewed individually:** the majority of 1,000 claim pages and 301 subfield pages; they inherit template-level changes only.

## 3. Browser validation

| Check | Result |
|---|---|
| Representative route visits | 48/48 HTTP 200 |
| Content-enrichment checks | 17/17 pass |
| Mobile overflow (390×844) | 4/4 pass |
| Console errors | 0 |
| Failed non-icon requests | 0 |
| Research Explorer result rendering | Pass |
| Guided Discovery step rendering | Pass |
| Negative: partially supported claim | `PARTIALLY_SUPPORTED` retained |
| Negative: TRD-0009 | `UNSUPPORTED` retained |
| Negative: PUB-0113 | `UNVERIFIED_ATTRIBUTION` + exclusion retained |

Raw results: `_qa_results.json`. Screenshots: `screenshots/`.

## 4. Defects found and fixed

1. 40 broken `/fields/undefined/` links from a shadowed import in the publication template; renamed import, final link validation clean.
2. One QA assertion incorrectly searched innerText for an href; corrected test, no product change.

## 5. Limits

No dedicated screen reader, no external scientific review, and no full zoom/reflow matrix were part of this iteration. Automated content checks verify presence and provenance of text, not scientific peer review.
