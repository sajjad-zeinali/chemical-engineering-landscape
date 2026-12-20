# Iteration 96 — Research Discovery Experience Remediation

**Type:** focused implementation pass on verified Iteration 95 findings.
**Date:** 2026-12-20. **Repository:**
`D:\ChE_MSc_Selection\chemical-engineering-landscape` (legacy repository
untouched). No commit, push, deploy or publish was performed; no
dependency was installed and no lockfile changed.

## Scope and outcome

All six in-scope findings (I95-F01, F04, F05, F06, F07, F02) were
re-verified against current code/data, then fixed in the presentation /
builder layer. **No canonical release data, identifiers or scientific
records were changed** — regenerated files are confined to builder-derived
outputs (`field_guides.json`, `discovery-index.json`, compare/search
shards, data manifest; no `content/fields/*.md` churn). I95-F03 is
deferred per brief (see `03_DEFERRED_ITEMS.md`).

| Finding | Outcome |
|---|---|
| I95-F01 Explore ordering/caps (P1) | **Implemented** — Methods/Technologies/Processes/Related before Faculty/Publications; per-group cap of 10 with "Show all N" expansion; EM-02 doc-named Methods group added |
| I95-F04 Silent truncation (P2) | **Implemented** — row cap removed; all registered methods/technologies listed (max 11/field), counts always agree |
| I95-F05 Methods grouping (P2) | **Implemented** — CFD family (MTH-001…005) grouped under computational methods with recorded-kind disclosure; no "other methods" section remains |
| I95-F06 Registered semantics (P2) | **Implemented** — typed `uses_method`/`employs_technology` matching in builder, compare builder, and all templates; prefix matching removed; regression tests updated + added |
| I95-F07 Trail notes (P2) | **Implemented** — neutral per-relation student-facing notes in discovery builder; raw provenance no longer rendered in trails (0 occurrences verified) |
| I95-F02 Mermaid rendering (P2) | **Implemented without new dependency** — new static rehype plugin renders flowchart blocks as accessible step visuals with preserved source fallback; all 8 PI diagrams verified desktop + mobile |

**Validation verdict: PASS.** New `Scripts/regression_iteration_96.py`
(13 checks) and updated `Scripts/regression_iteration_15.py` pass;
`Scripts/validate_website.py` exits 0 (0 errors, 0 warnings, 3,017 pages,
164,661 links); browser verification covers EN-01, SE-05, EM-02, PI-01/03,
methods index and field EN-01 at desktop + mobile (details in
`02_VALIDATION_RESULTS.md`). One parser defect found during verification
(plain `-->` edges) was fixed and re-validated before completion.

| File | Content |
|---|---|
| 01_IMPLEMENTATION_SUMMARY.md | Change-by-change mapping to I95 IDs, with exact files |
| 02_VALIDATION_RESULTS.md | Focused tests, existing validations, browser checks |
| 03_DEFERRED_ITEMS.md | Deferred/blocked items and reasons (incl. F03) |
| screenshots/ | 7 rendered-page screenshots (desktop + mobile) |
