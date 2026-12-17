# Validation Results — Iteration 11

**Date:** 2026-12-17 · All checks targeted; originals never mutated
(clean-room copy used for anything that writes).

| # | Check | Where | Result |
|---|---|---|---|
| V1 | Phase 3 freeze checksums (`verify_freeze_checksums.py`) | in-place, read-only | **PASS** — `PHASE3-FREEZE-2026-12-12`, 109 verified, 0 problems |
| V2 | Release 1.5 manifest | in-place, read-only inspection | `CONTENT-RELEASE-1.5`, **133 files** listed; builder re-verified all 133 SHA-256 + self-hash in clean room (exit 0) |
| V3 | Data builder (`build_website_data.py`) | clean room | exit 0 — 23 data files, 2,959 records, 14,179 edges (0 skipped), 67 docs, 1,301 links, tiers 150/214/124 |
| V4 | Clean install (`npm ci`, lockfile) | clean room | exit 0 (allow-scripts warnings only) |
| V5 | Production build (`npm run build`) | clean room | exit 0 — **2,960 pages, 0 errors, 32.06s** (matches Iteration 10 baseline) |
| V6 | Site validator (`validate_website.py`) | clean room (full copy incl. `Global_Research_Taxonomy/`) | **0 errors / 0 warnings / 2,960 pages / 96,385 links** |
| V7 | README accuracy | root `README.md` (new) vs `package.json`/`astro.config.mjs`/builder header/`meta.json` counts | Consistent (Node 24+, Python 3.11+, `npm ci`, builder→build order, base-path note). Known stale file: `Site/README.md` (Release 1.2) — flagged, not edited |
| V8 | Security pattern scans | `Scripts/`, `Site/src/` | No credential assignments; no machine absolute paths; no `.env*` files; no external CDN refs |
| V9 | Licensing evidence | `Data/registry/sources.json` field inspection | 516 records; keys = metadata only, **no abstract field** |
| V10 | Size audit | whole tree excl. `node_modules`/`dist` | Largest file 3.89 MB; public-tree estimate <100 MB |
| V11 | Release 1.5 authority | `meta.json` (`release_id`, manifest sha) + builder `RELEASE_ID` | `CONTENT-RELEASE-1.5` confirmed sole website source; Phase 3 freeze untouched (V1) |
| V12 | Preservation | file register (this dir) | **No existing file deleted/moved/renamed/overwritten.** Only new files created |

## Notes

- V6 initially reported a missing-file error in the clean room because the
  first copy omitted `Global_Research_Taxonomy/`; after completing the copy
  the validator returned 0/0. Recorded here for honesty — an artifact of
  the test harness, not of the project.
- In-place `validate_website.py` was deliberately **not** run because it
  writes `Reports/WEBSITE_VALIDATION_REPORT.md`; the clean-room run
  exercised identical inputs/outputs.
- No scientific data was modified at any point: builder ran only inside the
  temporary clean room; in-place checks were read-only.
