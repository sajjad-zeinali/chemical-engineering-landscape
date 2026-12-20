# 01 — Scope and File Inventory (preflight verified)

## Preflight reconciliation (matches I122 audit exactly)

- Repo `D:\ChE_MSc_Selection\chemical-engineering-landscape`, branch `main`, HEAD **`b644fbf`**,
  `main...origin/main` in sync, **nothing staged** at start.
- Tracked modifications at start: the 12-file I118–I121 set (9 modified + 3 deleted generated
  jsons from I118). Untracked: **341** files (incl. I117–I122 reports created by prior iterations
  of this session are already counted therein). No intervening commits. Baseline differed in no
  material way from the I122 audit → proceeded.

## Exact classification against the Git index (`git ls-files`)

| Group | In index | Untrack candidates | Explicitly kept tracked |
|---|---|---|---|
| `Site/src/data/*.json` | 32 | **32** (all generated; 29 present + I118's 3 already-deleted) | — |
| `Site/public/` | 58 | **43** (search-index 16, compare-index 7, discovery-index+edges 14, evidence-data 5, tier3 1) | `favicon.svg` + `downloads/` ×14 = **15 kept** |
| `Site/src/content/fields/*.md` | 67 | **67** (builder-sanitized release copies) | — |
| `Site/src/content/guides/*.md` | 22 | **22** (builder-written from educational package) | — |
| **Total** | | **164 index entries** (161 present on disk, 15,189,349 B) | 15 |

No hand-authored files, configuration, source code, or non-generated assets are in the candidate
sets (verified file-by-file against the I122 inventory; `favicon.svg` is the sole hand-authored
file under `Site/public/` and is excluded). Release snapshots/manifests under `Data/` are untouched.
Enumeration was explicit (per-file list from `git ls-files`, fed to `git rm --cached` in batches) —
no broad directory deletion, and `--cached` guarantees working-tree files are preserved.
