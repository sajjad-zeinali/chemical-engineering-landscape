# 04 — Preservation Check (final Git verification)

Verified after all edits, builder run, build, and validations (validator report side-effect
restored — see `03_…md`):

| # | Requirement | Evidence | ✓ |
|---|---|---|---|
| 1 | HEAD remains `b644fbf` | `git rev-parse --short HEAD` → `b644fbf`; no new commit objects created by this iteration | ✓ |
| 2 | Nothing staged | `git diff --cached --stat` empty; status shows only unstaged ` M`/` D` | ✓ |
| 3 | No commit created | HEAD hash unchanged from baseline | ✓ |
| 4 | No push / deployment | No remote operations performed; `origin/main` untouched | ✓ |
| 5 | 305 pre-existing untracked files unchanged | Untracked count before reports: 311 (= 305 original + 6 Iteration 117 reports), all still present; none read-modified, moved, or deleted by this iteration | ✓ |
| 6 | Only authorized changes exist | Tracked: **3 modified + 3 deleted** (list below). New: **5** report files in `Reports/ITERATION_118_DEAD_CODE_REMOVAL/` | ✓ |
| 7 | Release 1.12 source unchanged | `git status` over `Data/` empty; builder's runtime checksum gate verified all 125 manifest files before generating | ✓ |

## Exact final counts

- **Modified tracked (3):** `Scripts/build_website_data.py` · `Site/src/data/website-data-manifest.json` · `Site/src/lib/publicLabels.ts`
- **Deleted tracked (3):** `Site/src/data/authorship_status.json` · `Site/src/data/crosswalk.json` · `Site/src/data/fieldcov.json`
- **Newly created (5):** `Reports/ITERATION_118_DEAD_CODE_REMOVAL/{README,01_IMPLEMENTATION,02_GENERATED_OUTPUT_DIFF,03_VALIDATION_RESULTS,04_PRESERVATION_CHECK}.md`
- **Untracked pre-existing (311):** unchanged (305 original + 6 Iteration 117 reports)
- **Staged:** 0 · **Commits created:** 0

`git diff --stat` (tracked): 6 files changed, 6 insertions(+), 1,358 deletions(-) — deletions are
the 3 removed generated files (1,340 lines) + 15 manifest lines + 2 builder load lines; insertions
are the 5-line crosswalk-skip guard/comment and the 1-line manifest/label edits recorded in §01/§02.

## Scope compliance

Internal repository untouched. No `.env`/credential files inspected. No destructive or wildcard
deletion (three exact-path `Remove-Item` calls for the authorized generated files only).
No Batch 2 work begun. **Batch 1 complete — awaiting further authorization.**
