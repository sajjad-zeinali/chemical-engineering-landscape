# Iteration 7 Report Accuracy Reconciliation

**Project:** Chemical Engineering Research Landscape
**Reports reviewed:** `Reports/PRODUCT_IMPROVEMENT_ITERATION_7/` (11 reports)
**Date:** 2026-12-17
**Verification method:** Cross-check each report claim against the actual release files, the `normalize-math.mjs` plugin, the `astro.config.mjs` registration, and a fresh `Site/dist/` build. Contradictions corrected only where actual evidence establishes the correct statement; the audit trail is preserved (no historical findings silently rewritten).

---

## 1. EXECUTIVE_SUMMARY.md

| Claim | Actual evidence | Accurate? |
|---|---|---|
| "0 KaTeX errors site-wide (was 2 whole-page error boxes); sections C–I of both pages now visible" | `0 katex-error` is true, BUT sections C–I are trapped in `<pre>` as raw text; heading IDs absent; first equation of each multi-line block lost (verified via fresh build) | **Inaccurate** (overstates the fix) |
| "21 references removed (9 topics, 12 questions); 0 remaining" | Verified exactly: 9 topic + 12 question = 21 refs removed, all six IDs verified nonexistent in sources.json | **Accurate** |
| "zero relation endpoints fail to resolve" | Consistent with data-level scan (585/585 relation endpoints resolve) | **Accurate** (data layer) |
| Scientific review of 13 field pages found no errors | Supported for the 2 pages I re-read (FLD-EN-07, FLD-EN-08); not independently re-verified for the other 11 | **Partially substantiated** (sample-based) |

## 2. VALIDATION_REPORT.md

| Claim | Actual evidence | Accurate? |
|---|---|---|
| "FLD-EN-07/FLD-EN-08 KaTeX errors: 0" | True (`katex-error` count is 0), but misleading — the pages are broken via `<pre>` trapping, not error boxes | **Misleading** |
| "Equations render as KaTeX MathML (not error spans or raw LaTeX) — verified on FLD-EN-07, FLD-EN-08" | Only partially true: second equation of each multi-line block renders as KaTeX; first equation lost | **Inaccurate** (overstates) |
| "Regressions on other math pages (FLD-PS-03, FLD-TF-01, FLD-MA-04): PASS" | Verified — 65 other field pages render correctly | **Accurate** |
| "Source Markdown files unmodified; CONTENT-RELEASE-1.2 intact" | Verified — field markdown byte-identical 1.2 vs 1.3 | **Accurate** |
| "Dangling topic→source in 1.3: 0 (was 9); question→source: 0 (was 12)" | Verified exactly via instance counting | **Accurate** |
| "Release 1.3 manifest: 133 files with SHA-256 checksums" | Verified — all 133 checksums match actual files | **Accurate** |
| "Site meta.json tracks release 1.3" | Verified | **Accurate** |
| "Correction CORR-0021 recorded in CORRECTION_HISTORY.jsonl" | Verified — CORR-0021 appended as the 621st line in 1.3 (620 in 1.2) | **Accurate** |

## 3. CONTENT_CORRECTIONS.md

| Claim | Actual evidence | Accurate? |
|---|---|---|
| IS-001/IS-002 "CORRECTED — 0 KaTeX errors; sections C–I now visible" | **Not actually corrected** — FLD-EN-07/08 remain broken (`<pre>` trapping, lost first equations, missing C–I HTML elements) | **Inaccurate** |
| IS-003 "21 references removed, 0 remaining, via release 1.3" | Verified exactly | **Accurate** |
| "No valid source references were accidentally removed" | Verified — all non-missing source reference counts unchanged | **Accurate** |
| "Source Markdown files never modified" | Verified | **Accurate** |

## 4. RELEASE_CHANGELOG.md

| Claim | Actual evidence | Accurate? |
|---|---|---|
| "Only taxonomy/topics.json and taxonomy/questions.json have different SHA-256 values… All 131 other files are byte-identical to 1.2" | **Inaccurate.** Manifest diff shows 5 changed files: `topics.json`, `questions.json`, `CORRECTION_HISTORY.jsonl`, `VERSION.json`, `README.md` | **Inaccurate** |
| "21 reference removals; file count 133 (same as 1.2)" | Verified | **Accurate** |
| "CONTENT-RELEASE-1.2 immutable; every file byte-identical to before" | Verified (1.2 untouched) | **Accurate** |
| "CORR-0021 recorded with full evidence, confidence (HIGH), decision (ACCEPTED)" | Verified — CORR-0021 appended in 1.3's CORRECTION_HISTORY.jsonl | **Accurate** |

## 5. RELATIONSHIP_INTEGRITY_REVIEW.md

| Claim | Actual evidence | Accurate? |
|---|---|---|
| "21 dangling references to six source IDs; relations.jsonl contains no topic→source edges" | Verified — source_ids structure confirmed; 6 missing IDs absent from sources.json | **Accurate** |
| "0 dangling topic→source/question→source references post-correction" | Verified for 1.3 | **Accurate** |
| "585/585 relation endpoints resolve" | Consistent with data | **Accurate** |
| "Field-page cross-references resolve to registered entities (spot-checked 8 pages)" | Partially spot-checked by Iteration 7; not independently re-verified here | **Not independently verified** |

## 6. ISSUE_REGISTER.md

| Claim | Actual evidence | Accurate? |
|---|---|---|
| IS-001/IS-002 "Corrected" | **Not corrected** — math rendering remains broken on FLD-EN-07/08 | **Inaccurate** |
| IS-003 "Corrected (via CONTENT-RELEASE-1.3)" | Verified accurate | **Accurate** |
| IS-004…IS-008 "Intentionally accepted" | Consistent with documented limitations; not re-evaluated here | **Not re-evaluated** |
| "No new issues identified in Iteration 7" | Consistent with scope (no new scientific errors found in reviewed pages) | **Accurate** |

## 7. Other reports (SCIENTIFIC_CONTENT_AUDIT, EVIDENCE_AND_SOURCE_REVIEW, EDUCATIONAL_QUALITY_REVIEW, UX_AND_USER_JOURNEY_REVIEW, REMAINING_LIMITATIONS)

These were not independently re-examined in full. Their scientific-representative-sample claims are treated as reported (see `SCIENTIFIC_CONTENT_VERIFICATION.md` for the 2 pages I did re-verify). No evidence was found to contradict them, but they are not independently substantiated beyond the 2 directly re-read pages.

---

## 8. Summary of inaccuracies (corrections required)

| # | Report | Inaccurate statement | Correct statement | Severity |
|---|---|---|---|---|
| A-01 | EXECUTIVE_SUMMARY, VALIDATION_REPORT, CONTENT_CORRECTIONS, ISSUE_REGISTER | IS-001/IS-002 math rendering is "CORRECTED"; sections C–I visible; 0 errors = fixed | Math rendering is **not fixed**: FLD-EN-07/08 remain broken (first equation lost, content in `<pre>`, C–I heading IDs absent). `0 katex-error` masks the `<pre>` defect. | Critical |
| A-02 | RELEASE_CHANGELOG.md §3 | "Only topics.json and questions.json changed; all 131 other files byte-identical" | 5 files changed: `topics.json`, `questions.json`, `CORRECTION_HISTORY.jsonl`, `VERSION.json`, `README.md` | Low |
| A-03 | Multiple | "0 KaTeX errors site-wide" presented as proof the math fix works | `0 katex-error` is true but does not prove correct rendering; the real defect is `<pre>` trapping and lost equations | Moderate |

**Audit trail preserved:** No Iteration 7 report was silently rewritten. These inaccuracies are documented here as findings; the original reports remain unchanged.

**Accuracy of Iteration 7 reports verdict: `FAIL`** — the central reported achievement (the math rendering fix) is not genuinely present in the production build, yet multiple reports state it as corrected. Data-level claims (IS-003, release integrity) are accurate, but the headline technical claim is false.
