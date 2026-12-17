# Final Website Visual QA — Phase 4 Release Check

**Date:** 2026-12-12 · **Target:** `Site/` Astro static site · **Freeze:** `PHASE3-FREEZE-2026-12-12`

## 1. Browser and automation method

An actual browser was used. Google Chrome (`<program-files>/Google\Chrome\Application\chrome.exe`) was driven headlessly with **playwright-core** installed in a temporary directory outside the project (`<project-root>/AppData\Local\Temp\opencode\qa`). No project dependency, website feature, frozen dataset or parent file was changed to enable testing. The preview server was `cmd /c npm.cmd run preview -- --port 4322`, serving `/che-research-landscape/`.

Automated checks captured console errors, failed requests, HTTP status, DOM markers, computed styles and screenshots. Screenshots were reviewed directly for visual rendering.

## 2. Pages tested (16, all HTTP 200)

| Page | Result |
|---|---|
| Home | Counts, domain cards and scope panel render correctly |
| Taxonomy overview | 67 field cards with COMPLETE/PARTIAL badges; filters functional after fix |
| Field: `FLD-TF-01` (COMPLETE) | Full sections A–I, 30 KaTeX elements, 4 tables, 39 internal links |
| Field: `FLD-BI-07` (PARTIAL) | PARTIAL badge and explicit limitation panel visible; no content hidden |
| Field: `FLD-RE-01` (COMPLETE) | Equations and reactor-engineering content render; related navigation present |
| Faculty explorer | 101 professor cards; university/tier/field filters present |
| Professor: `UT-001`, `SUT-015`, `AUT-002` | Tiered mapping tables, confidence/evidence columns, publications, sources |
| Institutional coverage | Reconciled definitions and bars render; no ranking language |
| Trends overview + `TRD-0001` detail | Qualitative label, dimension/maturity badges, supporting sources, limitation statement |
| Evidence explorer | 196 internal links, 3 tables, contradictions and sentinels visible |
| Global search | Build-time index loads; query-state restore works |
| About | Freeze metadata, authority policy and disclosures |
| 404 | Not-found message with navigation (served at 404.html with HTTP 200 by the static preview server, normal for static hosts) |

## 3. Interactions tested (16)

| Interaction | Observed result |
|---|---|
| Search exact `Mostoufi` | 1 result; URL `?q=Mostoufi` |
| Search partial `membr` | 57 results; URL updated |
| Search result navigation | Clicked result → `/fields/FLD-SE-05/`, correct H1 |
| URL query-state restore | `?q=hydrogel&type=field` restored query and type; 1 result |
| Taxonomy domain filter `DOM-SE` | 9 fields shown / 9 visible cards |
| Taxonomy status filter `PARTIAL` (within DOM-SE) | 1 field shown — correct, only `FLD-SE-07` is PARTIAL in that domain |
| Taxonomy text filter `membrane` (cumulative) | 0 shown — correct given PARTIAL+DOM-SE constraints |
| Faculty university filter `AUT` | 28 professors shown |
| Faculty tier filter `PRIMARY` | 25 shown |
| Faculty field filter `FLD-SE-05` | 10 shown |
| Trend dimension filter `enabling method` | 3 signals shown |
| Trend maturity filter `emerging` | 3 signals shown |
| Breadcrumbs | 3 links on field page; click returned to home |
| Related-content navigation | Clicked related field → `/fields/FLD-EM-03/`, correct page |
| Evidence row filter `DOI_NOT_AVAILABLE` | 2 rows shown after fix |
| Console / failed requests | **0 console errors, 0 failed local asset requests** |

## 4. Viewports tested (12 page/viewport combinations)

Desktop 1440×900, tablet 820×1180, mobile 390×844 — each tested on Home, a field page, Faculty explorer and Institutional coverage. **No horizontal overflow** in any combination (`scrollWidth == innerWidth`). H1 scaled 40 → 32.8 → 28.8 px; navigation remained visible and wrapped cleanly on mobile. Visual inspection confirmed dark background `rgb(11,15,20)`, light text `rgb(230,237,243)`, readable contrast, clean typography, KaTeX equations, tables and status badges. Mobile field and institutions screenshots showed stacked cards without clipping.

## 5. Confirmed defects and fixes

1. **Taxonomy statuses rendered as `UNKNOWN` (reproducible UI defect).** The page read field statuses from frozen Markdown at build time using `import.meta.url`-derived paths; bundling made the path resolve incorrectly, so all 67 cards showed `UNKNOWN` and the status filter returned zero results. **Fix:** `Scripts/build_website_data.py` now derives `Site/src/data/field_status.json` from frozen front matter, and the taxonomy page imports that generated record. After rebuild: first badge `COMPLETE`, status filter works.
2. **Evidence row filter missed sentinel text (reproducible interaction defect).** Filtering `DOI_NOT_AVAILABLE` returned 0 rows although the status was visible, because `data-text` omitted `verification_status`/`notes`. **Fix:** included those fields in the row `data-text` for source and sentinel rows. After rebuild: 2 matching rows.

No other reproducible defect was found. No redesign was performed; both fixes are localized to two site files plus one data-generation script.

## 6. Remaining limitations

- No browser was available for Playwright's bundled browser download; the installed system Chrome was driven via `playwright-core` in headless mode. Rendering was verified through DOM inspection and reviewed screenshots, not by human interactive use.
- Evidence Explorer tables deliberately show the first 30–40 rows per section; full records are reachable through search and detail pages.
- The knowledge graph was intentionally omitted; list-based related records are provided.
- Trend signals remain qualitative; no growth or popularity charts exist by design.
- Search requires JavaScript; all substantive content is reachable through static navigation.
- No modification of frozen scientific data, taxonomy, faculty mappings, freeze manifest or parent project was performed.

## 7. Final build and validation results

| Check | Result |
|---|---|
| Freeze checksum verification | **109 / 109 files match**, freeze ID `PHASE3-FREEZE-2026-12-12` |
| `validate_phase1.py` | 0 errors, 0 warnings; 67 docs, 516 sources, 1,000 claims; 63 COMPLETE / 4 PARTIAL |
| `validate_phase2.py` | 0 errors, 0 warnings; 101 faculty, 488 links |
| `validate_phase3.py` | 0 errors, 0 warnings, 7 accepted exceptions |
| Website rebuild after fixes | **1,658 static pages**, completed successfully |
| `validate_website.py` | **0 errors, 0 warnings**; 1,658 pages, 26,384 internal links, 0 broken |
| Browser re-test after fixes | 16 pages, 16 interactions, 12 viewport checks; 0 console errors, 0 failed requests |

**Release verdict:** the website passes final visual and interactive QA in a real headless Chrome browser. The two reproducible defects found were fixed and verified by rebuild and re-test. No Phase 5 work was started.
