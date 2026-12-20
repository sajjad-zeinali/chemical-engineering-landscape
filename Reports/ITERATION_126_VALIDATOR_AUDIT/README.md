# Iteration 126 — C-03: Manual Validator Purpose and Necessity Audit

**Date:** 2026-12-20 · **Baseline:** `b644fbf` + uncommitted I118–I125 (167 staged verified intact) ·
**Mode: READ-ONLY.** No validator edited, wired, or removed; CI untouched. Each validator was *executed* (timed) as audit evidence.

## Verdicts (one per validator, per brief taxonomy)

| Validator | Today | Cost | Verdict |
|---|---|---|---|
| `validate_question_researcher_relevance.py` (I66) | **PASS 11/11** | 0.6 s | **ADD_TO_CI** |
| `validate_educational_layer.py` (I37) | **PASS errors 0** | 0.5 s | **ADD_TO_CI** |
| `validate_navigation_integrity.py` (I50) | **FAIL** — 12 false positives (stale template scan); substantive checks pass | 3.8 s | **KEEP_MANUAL** (repair prerequisite documented) |
| `validate_faculty_topic_register.py` (I67) | **FAIL 1/14** — F05 genuine register↔1.12 drift; activation guards pass | 1.3 s | **KEEP_MANUAL** (register-refresh prerequisite documented) |

No `REMOVE`: every validator has ≥1 check with no CI equivalent. Combined ADD_TO_CI cost: **≈+1.1 s** on the current CI battery. No `INSUFFICIENT_EVIDENCE`: all four were run against the current tree with measured outcomes.

| File | Purpose |
|---|---|
| `01_VALIDATOR_INVENTORY.md` | Path, purpose, inputs, outputs, invocation trace per validator |
| `02_OVERLAP_AND_FAILURE_MODE_ANALYSIS.md` | Equivalence vs CI checks; distinct failure modes; why two fail today |
| `03_EXECUTION_COST_AND_RISK.md` | Measured runtimes, side-effect audit (all read-only), CI-fit assessment |
| `04_RECOMMENDATIONS.md` | Classifications, prerequisites, sequencing for owner approval |
