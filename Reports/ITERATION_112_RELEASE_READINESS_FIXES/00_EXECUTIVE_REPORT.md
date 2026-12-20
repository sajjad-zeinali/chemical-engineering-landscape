# Iteration 112 — Minimal Release Readiness Fixes

**Type:** narrow implementation of exactly the two P1 findings from Iteration 111 (F-111-01 exit semantics, F-111-03/S-1 discovery CI step). No other code, data, or behaviour was changed. No commit, push, deploy, or staging was performed.
**Date:** 2026-12-20
**Baseline:** HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, branch `main`, 28 tracked modifications and 388 untracked files (381 pre-I111 + 7 I111 audit reports — all preserved; see `04_…md`).

## Verdict: PASS

Both P1s are resolved with minimal, evidence-gated changes, and the full battery (builder byte-identical regeneration, production build, website validation, freeze, discovery, tier-3/term-gloss/educational validators, and the 109-check CI regression battery) is green with the fixes in place. Focused positive **and** negative tests prove both failure paths now block success. Release 1.12 integrity and all generated/scientific data are unchanged.

## Exact files changed (3)

| File | Change | Size |
|---|---|---:|
| `Scripts/validate_website.py` | +4 lines at tail: `raise SystemExit(1 if errors else 0)` after the unchanged report write and prints (I112/F-111-01 comment) | +4 / −0 |
| `Scripts/regression_iteration_101.py` (untracked) | +2 checks + minimal-root fixture builder (`make_website_fixture`): clean root exits 0/report PASS; one injected defect (missing `about/index.html`) exits 1/errors 1/report FAIL | +~110 / −0 |
| `.github/workflows/pages.yml` | +2 lines: step "Validate discovery relationships" (`python Scripts/validate_discovery_relationships.py`) inserted immediately after "Validate built site", before the regression battery and artifact upload | +2 / −0 |

Plus this report folder. Nothing else was modified — verified by per-file SHA-256 comparison of all 416 pre-existing status paths before/after (`04_…md` §3): the only content changes are the three files above.

## Evidence highlights

- **Exit semantics:** persistent fixture tests in `regression_iteration_101` (now 19 checks, all PASS in-tree and in replica) prove PASS→0 and FAIL→1; an additional broken-root run (missing freeze manifest) exits 1 with traceback — exceptions never become success. Report contents and validation logic are byte-unchanged; the exit line runs after the report is written.
- **Discovery in CI:** YAML parses (PyYAML); step order is builder → build → `validate_website` → **discovery** → regressions → upload → deploy (`needs: build`); no `continue-on-error`. Tamper test in replica: `edge_count` +1 → discovery validator FAIL, exit 1; restored → PASS, exit 0.
- **No regressions:** complete battery green in an isolated replica with the fixes copied in (builder 155/155 byte-identical, build 3,022 pages, `validate_website` errors 0 exit 0, all suites exit 0). In-tree read-only checks (freeze, discovery, regression_101) also green.

## Readiness statement

**The repository is ready for owner-controlled staging and publication**, subject to the staging checklist in `04_…md` §4 (commit the critical untracked sources including the now-updated `regression_iteration_101.py`, the 7 I111 reports and these 5 I112 reports per the owner's reports decision) and observing the first hosted CI run after push (`validate_website` will now fail the job on any validation error, by design). Remaining known items are the deferred P2/P3 list from I111 (`06_…md` §2.3) — none blocks release.

| File | Content |
|---|---|
| `01_VALIDATOR_EXIT_SEMANTICS.md` | Fix design, caller compatibility, fixture-test construction, exception path |
| `02_DISCOVERY_CI_INTEGRATION.md` | Workflow placement rationale, validator CLI contract, YAML/order verification, tamper test |
| `03_REGRESSION_AND_INTEGRITY.md` | Full battery results with exit codes in replica + in-tree, Release 1.12/generated-data invariance |
| `04_DIFF_AND_SCOPE_AUDIT.md` | Exact diffs, 416-file preservation proof, staging checklist for the owner |
