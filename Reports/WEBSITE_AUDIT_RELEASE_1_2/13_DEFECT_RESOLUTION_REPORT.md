# 13 — Defect Resolution Report (Stage I)

**Date:** 2026-12-12 · **Artifact:** `12_DEFECT_REGISTER.csv` (15 entries, all resolved).

Only reproducible **website implementation** defects were corrected. No canonical release, field scientific content, faculty mapping, taxonomy, ID or uncertain record was changed. No redesign or new feature was introduced; fixes are limited to the data pipeline, derived views, templates and a small status component.

## 1. Critical defects

**D-02 — PUB-0113 / SUT-019.** Root cause: the generator copied uncorrected publication and publication-link records from `Data/` root, where the relationship was `Primary` and `faculty_id: SUT-019`. Fix: generator now reads the corrected release, where the link is `UNVERIFIED_ATTRIBUTION` with `exclude_from_active_statistics: true` and the publication has `faculty_id: null`, `attribution_status: UNVERIFIED_ATTRIBUTION`. The detail page shows the canonical status and note; the faculty page shows the record only in an excluded panel and computes the active count from non-excluded links. Regression R01a–R01f fails if the old display returns.

**D-05 — pre-correction field content.** Root cause: 57 of 67 field Markdown documents came from `Global_Research_Taxonomy/fields/`, not the corrected release. Fix: generator reads `CONTENT-RELEASE-1.2/fields/` and regenerates derived copies; R09 verifies byte identity for 65 documents and documents the single quoted scalar plus one line-ending normalisation.

## 2. Major defects

- **D-01** obsolete 1,093 claim–source count → recomputed 1,301; hard-coded fallback removed.
- **D-03** authorship status absent → status component and panel on all 219 publication pages.
- **D-04** DOI placeholders → structured statuses, links only for `REAL_DOI`.
- **D-06** confidence/attribution evidence lost → dedicated columns with canonical labels, evidence basis and audit notes.
- **D-09** institutional bars `NaN` / `[object Object]` → numeric count derived from the release-derived field map.
- **D-10** `[object Object]` claim statuses → normalised derived status code map, raw overlay preserved.
- **D-13** silent evidence truncation → explicit counts plus five working "Show all remaining" controls.

## 3. Minor defects and test-harness corrections

D-07 (evidence-status panels), D-08 (trend support classification), D-11 (URL-query persistence), D-12 (faculty title IDs) and D-14 (two Astro parse errors during implementation) were fixed with minimal local edits. D-15 covers false positives in the audit harness itself: a source ID `PSRC-1093` resembling the obsolete count, `NaNO3` containing the substring `NaN`, the word "undefined" inside canonical source notes, two invented smoke-test IDs and benign `ERR_ABORTED` favicon fetches during navigation. These were corrected in the test scripts after verifying the underlying assets and data; no product change was needed for them.

## 4. Regression evidence

- `Scripts/regression_1_2.py`: **22/22 PASS**, exit 0.
- Route audit: **1,658/1,658 HTTP 200**, 0 render-error markers, 0 duplicate routes.
- `validate_website.py`: 0 errors, 0 warnings after the final build (see Stage J for isolated reruns).
- Browser suite: 38 interactions executed; 18 viewport checks with 0 horizontal overflow; 0 console errors; 0 failed local assets except benign aborted icon fetches, with `favicon.svg` independently verified HTTP 200.
- No `[object Object]` remains anywhere in `Site/dist/**/*.html`.

## 5. Scope confirmation

| Constraint | Status |
|---|---|
| Phase 3 freeze modified | No |
| CONTENT-RELEASE-1.1 modified | No |
| CONTENT-RELEASE-1.2 modified | No — 133/133 checksums still verify |
| Parent project modified | No |
| Historical reports modified | No |
| IDs / mappings / taxonomy / scientific content edited | No |
| New backend / database / auth / tracking | No |
