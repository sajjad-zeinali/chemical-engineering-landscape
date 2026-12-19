# Validation Summary

Foreground execution sequence per workstream + combined suite:

| Check | Result |
|---|---|
| Internal records commit verification | 41/41 blobs byte-identical to I67 manifest; working tree clean |
| `npm run check` (astro check) | **Crashes upstream** (`convertToTsx is not a function`, @astrojs/language-server 2.17.4 vs @astrojs/astro2tsx 0.1.6 on astro 5.18.2) — zero project diagnostics; documented in `02_…` |
| `npm run build` (×2 after all changes) | PASS 3005 pages; **0 differing files / 3,117** between builds; 0 HTML comments; 0 duplicate hint IDs (8,494) |
| `validate_faculty_topic_register.py` | **14/14 PASS** (F12 duplicate fixture, F13 group guard, F14 DOI guard green post-dedup) |
| `validate_question_researcher_relevance.py` | **11/11 PASS** |
| `regression_current.py` | **22/22 PASS** (incl. R00b refreshed release manifest, R02 over 218 pubs) |
| `validate_navigation_integrity.py` | **OK** — 160,150 links checked, 0 broken (7 initial PUB-0166 links found and fixed via evidence scrub + superseded link target) |
| `validate_website.py` | **0 errors, 0 warnings** — 3,006 pages* (*3005 dist HTML + validator counting; publication expectation updated to active count) |
| `verify_freeze_checksums.py` | **PASS** — canonical-data 89/89 verified, 0 problems (release-scoped dedup does not touch freeze-protected paths; builder/validator edits are not in protected checksum set) |
| Browser (Playwright, base-path local serve) | Search: behavior→TOP-RE-04 ✓, fertiliser→TOP-PI-32 ✓, CFD golden 60 ✓; faculty/question pages as I69 |
| Search goldens / compare / shortlist | CFD verified live; PSE/emissions shards untouched (search code change limited to stemmer equivalences); compare/shortlist code untouched, builds green |

## Size/performance

Dist 66,494,589 bytes (I70: 66,520,231; −25,642 from dedup removal).
Question corpus unchanged 7,859,876. Build ~25–37s. No new assets.

## Failures encountered and resolved within scope

1. Navigation: 7 broken PUB-0166 links → evidence scrub (builder) +
   superseded-target linking (faculty template) → 0 broken.
2. Website validator: expected 219 publication pages from frozen
   working canonical → expectation now counts non-superseded release
   records (218) → green.
3. Register builder: AUT-009 record would have dropped at the screen
   post-dedup → verdict-bearing preservation added; record persists
   with collapsed supporting set.
4. Records commit: autocrlf blob normalization on 2 .txt files →
   exact-byte plumbing amend; final blobs identical.
5. `astro check` upstream crash → **unresolved within authorization**
   (see `02_…`); no workaround attempted beyond the exact pins.
