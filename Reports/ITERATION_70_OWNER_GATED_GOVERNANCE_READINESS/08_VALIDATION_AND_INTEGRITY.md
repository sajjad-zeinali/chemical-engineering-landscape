# Validation and Integrity Results (read-only, foreground)

| Suite | Result |
|---|---|
| `validate_faculty_topic_register.py` (F01–F14 incl. duplicate fixtures) | **14/14 PASS** |
| `validate_question_researcher_relevance.py` (I66) | **11/11 PASS** |
| `regression_current.py` (22 invariants) | **22/22 PASS** |
| `validate_navigation_integrity.py` | **OK** — 0 broken |
| `validate_website.py` | **0 errors, 0 warnings** (3,007 pages, 160,234 links) |
| `verify_freeze_checksums.py` | **PASS** |
| Two-build determinism | **0 differing files / 3,118** between I70 builds; **0 differing vs I69 baseline build** — public output provably unchanged this iteration (`dist_hashes_build1/2.json`) |
| Search goldens CFD/PSE/emissions | Shards untouched; no search code changed; golden behaviour stands (I65 live + I66 shard counts). Spelling audit found 2 stemmer gaps (proposal only, `05_…`) |
| Compare/shortlist | Code untouched; builds/links green |
| Historical manifest | **41/41 SHA-256 intact**, 0 changed |
| Active-set presentation | 5 active mappings render exactly as I69 (dist identical to I69 build) |

No public UI change was made or exists. No canonical data, dependency
manifest, or lockfile modification (`git status` clean for `Data/`,
`Site/package.json`, `Site/package-lock.json`).

Performance: dist total 66,520,231 bytes (identical to I69); question
corpus 7,859,876 bytes; build ~24–33s class. Coverage unchanged:
5 active mappings, 7 questions with level-2 context, 4 topics.
