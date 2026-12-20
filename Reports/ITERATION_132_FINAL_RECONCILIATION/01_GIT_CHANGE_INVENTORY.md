# 01 — Git Change Inventory

Re-verified live (this audit): HEAD `b644fbf`, branch `main`, `main...origin/main` in sync.
**Staged 171 · Unstaged 18 · Untracked 387.** No file appears in both staged and unstaged
sets (path-set intersection empty) — zero conflicting states.

## Staged (171) — exactly the authorized index state, unchanged since I130

| Group | Count | Iteration |
|---|---|---|
| `D Site/src/data/*.json` | 32 | I123 untracking (29 present + I118's 3 already-deleted) |
| `D Site/public/` payloads (excl. downloads/favicon) | 43 | I123 |
| `D Site/src/content/{fields,guides}/*.md` | 89 | I123 |
| `R Scripts/transfer_release_1_11.py → Scripts/archive/…` | 1 | I125 |
| `R Scripts/transfer_release_1_12.py → Scripts/archive/…` | 1 | I125 |
| `R Scripts/transfer_educational_layer_1_2.py → Scripts/archive/…` | 1 | I125 |
| `R <4 planning docs> → Reports/PLANNING_BASELINE_2026-12-12/…` | 4 | I130 |

164 deletions + 7 renames, all detected (`R` in porcelain). Nothing else staged; counts
evolved monotonically 164 → 167 → 171 across I123/I125/I130 with no other index writes.

## Unstaged modifications (18), attributed

| Iteration | Files |
|---|---|
| I118 | `Scripts/build_website_data.py`, `Site/src/lib/publicLabels.ts` (manifest absorbed into staged deletion) |
| I119 | `Scripts/_hashing.py`, `Scripts/regression_current.py`, `Scripts/validate_term_glosses.py` |
| I121 | `Site/src/scripts/compare.ts`, `Site/src/scripts/search.ts`, `Site/src/pages/explore/index.astro` |
| I123 | `.gitignore`, `Site/package.json` |
| I125 | `Scripts/archive/README.md`, `Data/EducationalLayer/README.md` |
| I127 | `.github/workflows/pages.yml`, `CONTRIBUTING.md`, `Scripts/validate_navigation_integrity.py` |
| I130 | `DATA_AND_WEBSITE_ARCHITECTURE.md`, `README.md` |
| I131 | `RESEARCH_METHODOLOGY.md` |

## Untracked (387)

- **385 under `Reports/`**: pre-campaign audit evidence (I80–I116 era dirs, governance stages,
  screenshots/CSVs) + this campaign's report directories I117 (6) … I131 (4), I132 pending (+5 with this audit → 392 total after reports).
- **2 under `Scripts/`**: `transfer_educational_layer_1_1.py` (pre-existing untracked user work,
  deliberately never moved) and `check_generated_payloads.py` (I123 guard, awaiting commit with the batch).

No accidental generated files: all builder outputs are either tracked-unchanged, staged-deleted-but-present-and-ignored (I123), or in ignored `dist/`/`.astro`. No unexplained modifications found; every entry above traces to an authorized iteration report.
