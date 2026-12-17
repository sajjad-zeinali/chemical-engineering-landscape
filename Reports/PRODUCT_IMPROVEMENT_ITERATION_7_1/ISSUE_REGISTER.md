# Issue Register — Iteration 7.1 Independent Verification

**Project:** Chemical Engineering Research Landscape
**Date:** 2026-12-17
**Method:** Each issue identifies severity, exact affected file/page/record, evidence, consequence for users or scientific integrity, and recommended next action. Severity key: Critical (scientific error / user-facing content broken / misrepresented fix), High (significant content defect on specific pages), Moderate (documentation/report inaccuracy), Low (minor documentation inaccuracy), Info (observation).

---

## Severity key

| Severity | Definition |
|---|---|
| Critical | User-facing content broken or a reported fix is not actually present; could mislead readers |
| High | Significant content defect affecting specific pages |
| Moderate | Reporting/documentation inaccuracy |
| Low | Minor documentation inaccuracy |
| Info | Observation, no action required |

---

## Issues

### M-01 — Math rendering not fixed on FLD-EN-07 and FLD-EN-08 (CRITICAL)

- **Affected:** `Site/src/plugins/normalize-math.mjs`; built pages `Site/dist/fields/FLD-EN-07/index.html`, `Site/dist/fields/FLD-EN-08/index.html`; source `Data/Releases/CONTENT-RELEASE-1.3/fields/FLD-EN-07.md`, `FLD-EN-08.md`
- **Evidence:** Fresh `astro build` (2,960 pages, 0 errors). HTML inspection:
  - FLD-EN-07: first equation of the multi-line AOP block (`H₂O₂ + hν → 2·OH …`) LOST; persulfate equation renders but inside a `<pre>`; sections 4, C–I trapped in `<pre>` as raw text; heading IDs `id="4-reuse…"`, `id="c-subfields…"`, `id="d-research…"`, `id="i-learning…"` absent.
  - FLD-EN-08: first equation of the multi-line bioleaching block (`Fe²⁺ → Fe³⁺`) LOST; second equation inside `<pre>`; sections 5, C–I trapped in `<pre>`; heading IDs absent.
  - `0 katex-error` spans (true but misleading — masks the `<pre>` defect).
  - Defect isolated to these 2 pages; all other 65 field pages render correctly.
- **Consequence:** Users visiting FLD-EN-07/08 see incomplete/broken scientific content; sections C–I (subfields, methods, technologies, applications, research questions, references) are not visible as formatted HTML; anchor navigation to those sections is broken. Iteration 7 reported this as `CORRECTED`; it is not.
- **Recommended next action:** Fix `normalize-math.mjs` so multi-line `$$…$$` blocks render all equations as KaTeX without trapping subsequent content in `<pre>`; re-build; re-verify both pages (both equations per block, sections C–I as HTML elements with functional IDs, zero `<pre>` prose contamination, zero `katex-error`). Do not proceed to Iteration 8 until complete.

### M-02 — Iteration 7 reports falsely state the math fix is complete (CRITICAL)

- **Affected:** `Reports/PRODUCT_IMPROVEMENT_ITERATION_7/EXECUTIVE_SUMMARY.md`, `VALIDATION_REPORT.md`, `CONTENT_CORRECTIONS.md`, `ISSUE_REGISTER.md`
- **Evidence:** Claims "sections C–I now visible as formatted HTML" and "0 KaTeX errors = fixed" contradicted by the actual build (see M-01).
- **Consequence:** Stakeholders may rely on broken pages; the iteration's headline technical achievement is misrepresented.
- **Recommended next action:** Correct the reports or publish a verified addendum stating the math fix is pending. Do not silently rewrite historical reports — preserve the audit trail and record this correction alongside.

### A-02 — RELEASE_CHANGELOG.md "byte-identical" claim inaccurate (LOW)

- **Affected:** `Reports/PRODUCT_IMPROVEMENT_ITERATION_7/RELEASE_CHANGELOG.md`, section 3 (Checksums)
- **Evidence:** Manifest diff 1.2 → 1.3 shows 5 changed files (`taxonomy/topics.json`, `taxonomy/questions.json`, `CORRECTION_HISTORY.jsonl`, `VERSION.json`, `README.md`), not just the two taxonomy files.
- **Consequence:** Documentation inaccuracy only; release data integrity is unaffected (all 133 checksums verified).
- **Recommended next action:** Correct the changelog wording to reflect that 5 files changed (2 content + 3 metadata).

---

## Issues verified as NOT defects (accurate claims)

| ID | Report | Statement | Verification |
|---|---|---|---|
| V-01 | VALIDATION_REPORT, CONTENT_CORRECTIONS | 21 references removed (9 topics, 12 questions); 0 remaining | Verified exactly via JSON instance counting; all six missing IDs absent from sources.json |
| V-02 | VALIDATION_REPORT | No valid source reference removed | Verified — all non-missing source reference counts unchanged; topic/question counts unchanged (248/406) |
| V-03 | VALIDATION_REPORT | CONTENT-RELEASE-1.2 immutable | Verified — 1.2 untouched; manifest comparison confirms |
| V-04 | VALIDATION_REPORT | Site meta.json tracks release 1.3 | Verified — `release_id: CONTENT-RELEASE-1.3`, `data_source` points to 1.3 |
| V-05 | VALIDATION_REPORT | CORR-0021 recorded in CORRECTION_HISTORY.jsonl | Verified — appended as line 621 in 1.3 (620 in 1.2) |
| V-06 | RELATIONSHIP_INTEGRITY_REVIEW | 21 dangling refs to six nonexistent source IDs; relations.jsonl has no topic→source edges | Verified |
| V-07 | WEBSITE (this iteration) | No new regressions on unrelated pages | Verified — 65 other field pages render correctly |

---

## Status summary

| Severity | Count | Issues |
|---|---|---|
| Critical | 2 | M-01, M-02 |
| High | 0 | — |
| Moderate | 0 | — |
| Low | 1 | A-02 |
| Info | 7 | V-01…V-07 (verified accurate, no action) |
