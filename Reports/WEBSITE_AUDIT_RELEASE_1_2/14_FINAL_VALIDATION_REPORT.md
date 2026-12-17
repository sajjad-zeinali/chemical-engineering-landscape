# 14 — Final Build and Independent Validation (Stage J)

**Date:** 2026-12-12 · **Mode:** Build Mode, single agent, sequential execution. No subagents, delegation or background research workers were used.
**Artifacts:** `15_FINAL_ROUTE_AND_DATA_COUNTS.csv`, `16_WEBSITE_RELEASE_MANIFEST.json`.

## 1. Clean production build

- `python Scripts/build_website_data.py` → verified **133/133** release files and the manifest self-hash, then regenerated all derived inputs.
- `cmd /c npm.cmd run build` → **1,658 static pages** built successfully, 0 errors.
- `python Scripts/regression_1_2.py` → **22/22 PASS**, exit 0.

## 2. Validator results (isolated copies)

The Phase 1–3 and website validators write their own report files, so they were re-run against an isolated copy at `<project-root>/AppData\Local\Temp\opencode\stage6_isolated\`, with the final `dist` copied in. The immutable release and parent project were never given write access by a validator.

| Validator | Result |
|---|---|
| `verify_freeze_checksums.py` | PASS — 109 verified, 0 problems, freeze `PHASE3-FREEZE-2026-12-12` |
| `validate_phase1.py` | 0 errors, 0 warnings; 67 docs, 516 sources, 1,000 claims; 63 COMPLETE / 4 PARTIAL |
| `validate_phase2.py` | 0 errors, 0 warnings; 101 faculty, 488 links |
| `validate_phase3.py` | 0 errors, 0 warnings, 7 accepted exceptions |
| CONTENT-RELEASE-1.2 validation | 133/133 file checksums + manifest self-hash verified |
| Website data validation | 92/92 derived files verified against `website-data-manifest.json` |
| `validate_website.py` | 0 errors, 0 warnings; 1,658 pages, 28,941 internal links checked, 0 broken |
| Route validation | 1,658/1,658 HTTP 200, 0 render-error markers, 0 duplicate routes |
| Search/filter tests | 38 browser interactions executed; all expected observations recorded |
| Browser smoke tests | representative + 9 cross-section routes, 0 HTTP errors |
| Responsive checks | 18 page/viewport combinations, 0 horizontal overflow |
| Critical display regression | 22/22 PASS |

## 3. Final validation orchestration

`_working/final_validation.py` performed 13 independent checks: **13 PASS, 0 FAIL**. It verified the release manifest, the 360-file pre-change immutability snapshot (all unchanged), the derived data manifest, equality of displayed and recomputed counts, tier counts, page count, route audit result, browser console/overflow/interaction results, non-icon failed requests and favicon HTTP status.

## 4. Recalculated final counts (not reused from any previous build)

| Group | Final values |
|---|---|
| Taxonomy | 9 domains, 67 fields, 301 indicative subfields, 67 field documents, 63 COMPLETE / 4 PARTIAL |
| Faculty | 101 unique faculty |
| Publications | 219 publications, 234 publication links; authorship 144 / 40 / 20 / 7 / 5 / 3 as in Stage C |
| Mappings | 488 total: 150 PRIMARY, 214 SECONDARY, 124 OCCASIONAL; 47 / 63 / 60 / 4 / 7 field-coverage figures |
| Evidence | 516 sources, 1,000 claims, **1,301** unique claim–source pairs, 248 topics, 406 questions, 585 relations, 30 issues |
| DOI | sources 375 REAL / 136 NOT_AVAILABLE / 5 NOT_VERIFIED; publications 96 REAL / 123 NOT_AVAILABLE |
| Trends | 22 qualitative signals; 5 SUPPORTED, 12 SUPPORTED_WITH_QUALIFICATIONS, 4 WEAKLY_SUPPORTED, 1 UNSUPPORTED |
| Build | 1,658 HTML pages, 1,658 search-index records, 28,941 internal links |
| Browser | 40 page visits, 38 interactions, 18 viewport checks, 31 screenshots, 0 console errors |

`15_FINAL_ROUTE_AND_DATA_COUNTS.csv` carries the full machine-readable list.

## 5. No stale data

- Every derived data file, field Markdown copy and the search index are regenerated on each build and checksummed.
- The obsolete 1,093 claim–source figure, `Primary` display for PUB-0113, literal DOI links for placeholders, `[object Object]` status text and pre-correction field equations are all absent from `Site/dist`.
- The release is read-only: all 133 checksums and the manifest self-hash still match the pre-change snapshot. The Phase 3 freeze, `CONTENT-RELEASE-1.1`, historical reports and the parent faculty project are unchanged (360/360 snapshot files).
- No deployment or publication was performed.
