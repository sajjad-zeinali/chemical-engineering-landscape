# Iteration 99 — Targeted Residual Research Exploration Remediation

**Type:** narrow implementation pass on the verified residual findings of the
Iteration 95B audit (`Reports/ITERATION_95_RESEARCH_EXPLORATION_VISUALIZATION_AUDIT/`).
**Date:** 2026-12-20. **Baseline:** `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`
(release 1.12 candidate). No commit, push, deploy or publish was performed;
no dependency was added; no canonical release record was modified.
Iterations 95–98 were not repeated.

## Outcome

All six in-scope findings were addressed. Four are resolved in presentation /
builder code; the publication-integrity item (I95B-02) is resolved in the
derived website outputs with the canonical residue explicitly documented for
the next governed content amendment (releases are immutable, so its permanent
cleanup cannot be done here).

| Finding | Outcome |
|---|---|
| I95B-01 Discovery asymmetry (P2) | **Resolved (builder).** Discovery now traverses FLD↔FLD `related_to` symmetrically (175 reversed edges added; register untouched). PS-03/05/06 trails show Related fields matching their field pages. |
| I95B-02 PUB-0166 orphan (P3) | **Resolved in derived outputs; canonical cleanup deferred.** Evidence shows PUB-0166 is a documented superseded duplicate of PUB-0165 that the builder is intended to exclude everywhere; the one release publink lacked the exclusion flag. Builder now excludes superseded links → `skipped_edges` 9 → 0. Release records preserved verbatim. |
| I95B-03 Institutions ID join (P3) | **Resolved.** Cell now renders `FLD-EM-05, FLD-PI-06, FLD-RE-07, FLD-SE-07 / 67`. |
| I95B-04 Show-all focus (P3) | **Resolved.** Focus moves to the (now focusable) group heading before the control is disabled; keyboard-verified live. |
| I95B-05 Deep-link trail below fold (P3) | **Resolved.** `?path=` loads (and Start/popstate with a path) scroll the trail into view, reduced-motion aware; plain `/explore/` unchanged. |
| I95B-06 Mid-identifier truncation (P3) | **Resolved.** `short()` cuts at word boundaries site-wide; discovery nodes carry `sub_full` and the trail card exposes it via `title`. |

**Validation verdict: PASS** — new `regression_iteration_99.py` (24 checks),
`regression_iteration_96.py` (13), `regression_iteration_15.py` (25),
`validate_discovery_relationships.py` (0 errors / 0 warnings),
`validate_website.py` (exit 0; 0 errors, 0 warnings, 3,023 pages), plus live
browser verification at 1280×900 and 390×844 (details in
`02_VALIDATION_REPORT.md`).

| File | Content |
|---|---|
| 01_IMPLEMENTATION_REPORT.md | Investigation, semantics decisions, change-by-change mapping, exact files changed |
| 02_VALIDATION_REPORT.md | Test results, browser evidence, residual/deferred items, limitations |
| 03_FINDING_DISPOSITION.csv | One traceable row per finding |
| screenshots/ | 3 rendered-page screenshots (PS-03 trail desktop, institutions desktop, PS-05 trail mobile) |
