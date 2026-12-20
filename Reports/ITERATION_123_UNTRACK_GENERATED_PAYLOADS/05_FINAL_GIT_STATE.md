# 05 — Final Git State

| Item | State |
|---|---|
| Branch / HEAD | `main` @ **`b644fbf`** (unchanged); `main...origin/main` in sync — no commits created |
| Staged | **164 deletions** — exactly the I123 untrack set (43 public payloads, 32 src/data, 89 content). Nothing else staged |
| Unstaged modifications | **10 files**: `.gitignore`, `Site/package.json` (I123) + I118–I121 set (`Scripts/_hashing.py`, `Scripts/build_website_data.py`, `Scripts/regression_current.py`, `Scripts/validate_term_glosses.py`, `Site/src/lib/publicLabels.ts`, `Site/src/pages/explore/index.astro`, `Site/src/scripts/compare.ts`, `Site/src/scripts/search.ts`) — all preserved verbatim |
| Untracked | 342 before reports (341 pre-existing + new `Scripts/check_generated_payloads.py`); payload files correctly **ignored**, not listed. +6 I123 reports → 348 |
| `git diff --check` (unstaged) | exit 0 — clean |
| `git diff --cached --check` (staged) | exit 0 — clean |
| Push / deploy / release / history rewrite | **none** |
| Release 1.12 data | untouched (builder gate re-verified 125/125; no `Data/` diff) |
| `downloads/` + `favicon.svg` | tracked, byte-identical to HEAD |

## Counts attributable to I123

- Index removals staged: **164 files** (15,189,349 B of present generated payloads; +3 index
  entries for I118-deleted files whose bytes are already gone from the worktree).
- Files created: **2** (`Scripts/check_generated_payloads.py` + reports are 6 → 7 created total;
  reports: `Reports/ITERATION_123_UNTRACK_GENERATED_PAYLOADS/{README,01..05}.md`).
- Files modified (unstaged): **2** (`.gitignore`, `Site/package.json`).
- Local generated files deleted: **0** (161 present candidates all remain on disk).

**C-01 execution complete within authorized scope. Awaiting owner commit decision; C-02 not begun.**
