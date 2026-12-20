# Modified Paths & Git State

## Public repository — HEAD before/after: `608c43499d9ea70ad46107eb43325403ddcc10da` (unchanged; nothing committed)
Tracked modifications (integration-caused only):
- Release pointer/docs: `Scripts/build_website_data.py`, `Scripts/regression_iteration_15.py`,
  `Scripts/validate_term_glosses.py`, `README.md`, `CHANGELOG.md`
- Validator output: `Reports/WEBSITE_VALIDATION_REPORT.md`
- Generated (via builder + site build, never hand-edited): `Site/src/data/*` (23 files incl.
  `meta.json` release 1.12, `term_glosses.json` 80 entries), `Site/src/content/fields/FLD-{BI-03,EM-02,EM-04,MA-01,MA-03,PI-08,PS-02,RE-02,SE-04}.md`,
  `Site/public/{search-index*,discovery-index.json,compare-index*,tier3-contexts.json,evidence-data/*,downloads/*}`
New untracked (integration): `Data/Releases/CONTENT-RELEASE-1.12/` (127 files on disk),
`Data/Transfer/CONTENT-RELEASE-1.12_MANIFEST.json`, `Scripts/transfer_release_1_12.py`,
`Reports/CONTENT_RELEASE_1_12_PUBLIC_TRANSFER/`.
Pre-existing untracked work (Stages 1–4 reports, I80+ reports, transfer_1_1 script): preserved untouched.

## Internal repository — untouched by this task
HEAD `38a1653…` before/after; 1.11 pin `7c19042e…` and 1.12 manifest `409fd521…` re-verified
post-transfer via `--verify-only` (source-side checks). No internal file modified, staged,
or committed by the transfer (script reads source only).

## Confirmations
No commit, push, fetch, pull, merge, rebase, checkout, reset, clean, or stash in either
repository. No remote write operation. No deployment/publication (live site still serves 1.11).
No dependencies installed; no lockfiles changed. No secrets opened.
