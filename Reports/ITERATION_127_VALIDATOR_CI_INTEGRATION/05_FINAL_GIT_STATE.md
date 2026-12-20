# 05 — Final Git State

HEAD **`b644fbf`** on `main`, in sync with `origin/main`. No commit/push/deploy.

## Staged — 167 lines, exactly as at I126 (untouched by I127)

- 164 deletions (I123 untracking) + 3 renames (I125 archival) — **byte-for-byte the pre-existing index state**; I127 staged nothing.

## Unstaged modifications — 15

Prior (12): `.gitignore`, `Site/package.json`, I118–I121 set
(`Scripts/_hashing.py`, `Scripts/build_website_data.py`, `Scripts/regression_current.py`,
`Scripts/validate_term_glosses.py`, `Site/src/lib/publicLabels.ts`,
`Site/src/pages/explore/index.astro`, `Site/src/scripts/compare.ts`, `Site/src/scripts/search.ts`).
I127 adds 3: `.github/workflows/pages.yml` (+6), `CONTRIBUTING.md` (+16),
`Scripts/validate_navigation_integrity.py` (+3/−1).

## Untracked — 369

363 pre-existing (all prior iteration reports + preserved user work incl. untracked
`Scripts/transfer_educational_layer_1_1.py`) + **6** I127 reports in
`Reports/ITERATION_127_VALIDATOR_CI_INTEGRATION/`.

## Explicit non-changes

`Scripts/validate_faculty_topic_register.py` — empty diff, still manual-only, still reports the
known F05 drift. No payload/manifest/frozen-data modifications. `git diff --check` clean (both).

**C-03 integration complete. Awaiting owner commit decision; C-04/C-05 not begun.**
