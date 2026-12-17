# Validation Results — Iteration 12

| # | Check | Result |
|---|---|---|
| V1 | Phase 3 freeze (`verify_freeze_checksums.py`) | **PASS** 109/109, before and after corrections |
| V2 | Release 1.5 manifest integrity | **133/133, 0 mismatches** (post-1.6 confirmed untouched) |
| V3 | Release 1.6 manifest + self-hash | 133 files recomputed; verify pass; self-hash `4a46885d…` |
| V4 | Counts/referential integrity (all collections) | 0 dup IDs; 0 unresolved (claims 1,302 · topics 668 · questions 679 · faculty links 488 · pub links 234) |
| V5 | Builder on 1.6 (in place) | exit 0 — 133 verified; 23 data files; 2,959 records; edges 14,181 (0 skipped); links 1,302 |
| V6 | Derived-data diff | 8/29 files changed (expected set); PRE/POST hashes in this directory |
| V7 | Production build | **2,960 pages, 0 errors** (24.8s) |
| V8 | Site validator | **0 errors / 0 warnings / 2,960 pages / 96,388 links** (+3 vs 1.5, consistent with new claim edge) |
| V9 | External spot-checks | 3/3 Crossref metadata exact matches (Higuchi 1963; García-Ochoa 2009; Whitaker 1986) |
| V10 | Equation re-examination | Hawkins ✓, Higuchi ✓ (form+assumptions), SHAP entries ✓ caveated |
| V11 | Preservation | No historical release/freeze/report modified; backups taken before every edit (builder, both READMEs); derived regeneration is the only in-place overwrite class (generated output) |

Math rendering: build compiles all KaTeX pages (Astro build exit 0);
no rendering errors reported. Search/navigation exercised by validator
route/link checks (96,388 links, 0 broken).
