# Reports Publication Assessment — Iteration 11.1

Inventory measured this iteration (22 groups + 22 root files). Goal:
credible public transparency (conclusions, audits, methods) without
dumping internal working history. **No report altered.**

## Include in public repository (final-form reports)

| Group | Files / size | Rationale |
|---|---|---|
| `PRODUCT_IMPROVEMENT_ITERATION_10/` | 16 / 0.47 MB | Accessibility evidence + WCAG matrix — directly supports README accessibility wording |
| `PRODUCT_IMPROVEMENT_ITERATION_11/` + `11_1/` | 11+ / small | GitHub-readiness/licensing record — explains publication choices |
| Root finals: `PHASE{1,2,3,4}_COMPLETION_REPORT.md`, `PHASE{1,2,3}_VALIDATION_REPORT.md`, `FINAL_WEBSITE_QA_REPORT.md`, `WEBSITE_VALIDATION_REPORT.md`, `INTEGRATED_*.md`, `FACULTY_QC_REPORT.md`, contradiction register (`Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.{md,json}`) | ~0.1 MB total | Phase gates + QA verdicts; scientific audit trail |

## Include in summarized form (publish summaries/verdicts; keep bulk internal)

| Group | Files / size | Rationale |
|---|---|---|
| `PRODUCT_IMPROVEMENT_ITERATION_{1,2,3,5,6,6_1,7,7_1,7_2,8,8_1,8_2,9}` + `PRODUCT_IMPROVEMENT_UX_ACCESSIBILITY_CONTENT/` | 6–24 files each, ~2.6 MB total | Useful iteration history in executive-summary/verdict docs; screenshot folders optional |
| `WEBSITE_AUDIT_RELEASE_1_2/` | 58 / 2.73 MB | Historical audit conclusions valuable; `_working/` backups internal |
| `CORRECTION_INTEGRATION/` | 21 / 0.86 MB | Release-1.2 correction record; `_evidence/` bulk internal |

## Reviewed individually before publication

| Group | Files / size | Watch items |
|---|---|---|
| `INDEPENDENT_CONTENT_AUDIT/` | 38 / 3.94 MB | Independent audit = high transparency value; `_evidence/*.json` (bulk crosschecks) summarized/internal |
| `POST_CORRECTION_AUDIT_5_2/` | 276 / 16.20 MB | Post-correction audit conclusions publishable; `_scratch_*`, `_claims_features.json`, **`_external_cache.json` (3.89 MB) internal** |
| `CORRECTION_INTEGRATION_1_2/` | 351 / 16.48 MB | Final correction reports publishable; `_scratch_12/`, `_working_release/`, `_scratch_reports12/` duplicate release trees — internal |
| `FINAL_EDITORIAL_POLISH/` | 166 / 6.40 MB | Final polish report publishable; `screenshots/` + `_working/` review/internal |

## Kept internal (exclude from public snapshot; files untouched locally)

- All `**/_scratch*/`, `**/_working*/` working-copy trees (duplicate data, large)
- `**/_external_cache.json`, `_evidence/` bulk JSON caches, `_claims_features.json`
- Diagnostic/research-log intermediates at root (`PHASE*_RESEARCH_LOG.md`, gap matrices) — summarized by completion reports instead

## Personal/machine-specific check

Reports were inventoried by name/size, not line-audited. Before publishing
any B-group, owner (or a follow-up targeted scan) should grep for absolute
local paths (`<user-profile>`) and personal identifiers in prose. Screenshots:
glance for browser-chrome paths/URLs. No such content was exposed in this
iteration's outputs. Root register/JSON files are small and factual.

## Net effect

Public `Reports/` ≈ final summaries + audits (≈3–5 MB) instead of 51 MB —
auditable without being a development dump.
