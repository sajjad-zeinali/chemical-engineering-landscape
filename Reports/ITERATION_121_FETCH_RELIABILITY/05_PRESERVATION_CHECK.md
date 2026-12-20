# 05 — Preservation Check (final Git verification)

| # | Requirement | Evidence | ✓ |
|---|---|---|---|
| 1 | HEAD remains `b644fbf` | `git rev-parse --short HEAD` → `b644fbf` | ✓ |
| 2 | Nothing staged | `git diff --cached` empty | ✓ |
| 3 | No commit / push / deployment | HEAD unchanged; local preview only (started/stopped for tests) | ✓ |
| 4 | I118/I119/I120 preserved | I118: builder/publicLabels/manifest modified + 3 generated deletions intact. I119: `_hashing`, `regression_current`, `validate_term_glosses` intact. I120: no code changes to disturb (its 7 reports present). Frozen suites unmodified (absent from status) | ✓ |
| 5 | Only authorized I121 changes added | Exactly 3 files: `Site/src/scripts/compare.ts` (F-1), `Site/src/pages/explore/index.astro` (F-2), `Site/src/scripts/search.ts` (F-3); plus 6 reports in this directory | ✓ |
| 6 | No unrelated generated-output change | `Site/src/data` + `Site/public` diffs are solely I118's; builder untouched (no re-run needed — no builder/data change); `dist/` is gitignored build output | ✓ |
| 7 | Pre-existing untracked preserved | All present (see counts); validator's incidental report artifact restored specifically | ✓ |

## Exact counts (cumulative working tree, post-I121)

- **Modified tracked (9):** I118 — `Scripts/build_website_data.py`, `Site/src/data/website-data-manifest.json`, `Site/src/lib/publicLabels.ts`; I119 — `Scripts/_hashing.py`, `Scripts/regression_current.py`, `Scripts/validate_term_glosses.py`; I121 — `Site/src/scripts/compare.ts`, `Site/src/scripts/search.ts`, `Site/src/pages/explore/index.astro`
- **Deleted tracked (3):** I118 — `Site/src/data/{authorship_status,crosswalk,fieldcov}.json`
- **Created by I121 (6):** `Reports/ITERATION_121_FETCH_RELIABILITY/{README,01..05}.md`
- **Untracked pre-existing:** 329 (305 original + I117 6 + I118 5 + I119 6 + I120 7) — unchanged
- **Staged:** 0 · **Commits:** 0

I121-only diff (`git diff --numstat`): 3 files, +23/−9 lines (explore +3/−3, compare +15/−5, search +5/−1; incl. comments). **F-1/F-2/F-3 complete; no C/D findings started — awaiting authorization.**
