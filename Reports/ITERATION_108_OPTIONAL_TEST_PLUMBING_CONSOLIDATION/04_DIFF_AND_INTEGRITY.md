# 04 — Diff and integrity

## Zero-change proof

- **Files changed by Iteration 108: none.** `git diff HEAD` file list
  and combined hash are identical before and after every step of this
  iteration, including after the full validation battery:
  combined-diff SHA-256
  `c78f6be5c9cf23d012e2ea89b6ab89bb1a84b8fbb783fc08646567937dfdbed0`.
- Tracked modifications: **23** at start and 23 at close — the 20
  Iteration 99+101 files, `.github/workflows/pages.yml` (I104),
  `Site/src/styles/global.css` (I105) and
  `Scripts/transfer_educational_layer_1_2.py` (I106), with
  `Scripts/build_website_data.py` (I107 Step-4 hunks) inside the 20.
  Per-file hashes re-verified against the I104 snapshot manifest
  (tracked-20 excl. builder), the I104 `pages.yml` after-state
  (`afd28654…`), the I105 `global.css` after-state (`8c0c7d26…`) and
  the I106 transfer-script after-state (`721d2f81…`): all unchanged.
- **Count discrepancy:** the task brief states 25 pre-existing tracked
  modifications; the repository measurably contains 23 (listed above,
  `git diff --name-only HEAD`). Evidence governs: all 23 actual
  modifications were preserved; there is no 24th/25th file to account
  for, and none was manufactured to match the brief’s number.
- I104 snapshot intact (all five copies hash-match the manifest;
  originals unchanged except `release_counts.py`, modified by design at
  I107, and `build_website_data.py` among the tracked set).
- Historical/freeze-pinned files: zero diff (`Scripts/archive/**`,
  `validate_phase1/2/3.py`, regression suites incl. the declined
  hash-migration targets). Release 1.12 and all manifests unchanged
  (`Data/Releases` diff empty; transfer + §2b gates green).
- Generated scientific data: 142/142 files hash-identical to the I107
  after-state. HEAD `3eeaf50…` on `main`; nothing staged, committed,
  pushed or deployed. The only addition is this report folder.

## Answers to the required statements

- **Candidates examined:** (a) website §8 ↔ regression-15 merge/
  cross-references; (b) `regression_iteration_15.sha256` migration;
  (c) `regression_current.sha` migration; (d) `load()`-helper extraction.
- **Independent guarantees preserved?** Yes — both §8 (rendered-HTML +
  derived-consistency) and regression-15 (canonical recomputation)
  execute unchanged, locally and in CI; battery green (`03_…md`).
- **Exact files changed:** none.
- **Measurable benefit:** none available — declined upside quantified
  at ~12 lines / 0.00 s / 0 new detection (`02_…md`), against positive
  coupling and preservation-rule costs.
- **Step 5 complete?** Yes, as `NO_CHANGE_JUSTIFIED` — the optional
  step was assessed candidate-by-candidate and correctly declined
  under its own decision rules.
- **Step 6 safe to begin?** Yes — inline-script extraction is
  independent of test plumbing; proceed as its own iteration with its
  live-interaction gate.

Stop honoured: Step 5 only, no implementation. No commit, push, or
deployment.
