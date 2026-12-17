# 10 — Visual and Responsive QA (Stage G)

**Date:** 2026-12-12 · **Method:** actual browser automation — system Google Chrome (`<program-files>/Google\Chrome\Application\chrome.exe`) driven headlessly with `playwright-core` installed outside the project at `<project-root>/AppData\Local\Temp\opencode\qa`. No browser dependency was added to the production site. 31 screenshots saved under `screenshots/`.

## 1. Representative pages (desktop 1440 × 900)

| Page | HTTP | Result |
|---|---|---|
| Overview | 200 | Recomputed counts, 9 domain cards, scope panel, release label correct |
| Taxonomy | 200 | 67 field cards, COMPLETE/PARTIAL badges, controls visible |
| Complex field `FLD-TF-01` | 200 | Sections render, KaTeX equations present, evidence-status panel and mapping table visible |
| PARTIAL field `FLD-RE-05` | 200 | PARTIAL badge, limitation paragraph and evidence-status panel visible |
| Faculty detail `UT-002` | 200 | Confidence/attribution columns, audit notes, active publications and source table |
| `SUT-019` | 200 | Excluded unverified-attribution panel; PUB-0113 not in active list |
| Publication `PUB-0001` | 200 | Verified authorship badge, real DOI link, parent-text provenance |
| Publication `PUB-0113` | 200 | Unverified authorship + unverified attribution, exclusion note, no confirmed faculty link |
| Trend `TRD-0009` | 200 | QUALITATIVE badge, `UNSUPPORTED` support label, evidence limitation |
| Evidence Explorer | 200 | Structured DOI/evidence-status filters, show-all controls, explicit counts |
| Long source `SRC-BI0001` | 200 | Metadata, DOI status, 80-claim cap with explicit count and search link |
| Search `?q=membrane` | 200 | Grouped results, URL state, empty/result counts |
| 404 | 200* | Not-found page with navigation (static-preview servers serve `404.html` with 200; host may map it to 404) |

\* Static-host behaviour, not a broken route.

## 2. Viewports

Three viewports — **1440 × 900** (desktop), **820 × 1180** (tablet), **390 × 844** (mobile) — were applied to Home, Taxonomy, a field page, a faculty detail page, Evidence Explorer and 404: **18 page/viewport combinations**.

- **Horizontal overflow:** 0 / 18 (`scrollWidth == innerWidth` in every case).
- H1 computed size: 40 px desktop → scaled down at tablet/mobile via `clamp()`; long field titles wrapped cleanly.
- Navigation remained visible on mobile (wrapped to two rows) and all links remained reachable.
- Dark theme was consistent: body background `rgb(11, 15, 20)`, text `rgb(230, 237, 243)` on all checked pages.
- Tables use a scrollable container; badges and status labels wrapped rather than clipping. KaTeX display equations have their own horizontal scroll.
- Mobile filter controls are full-width and usable; the mobile faculty filter test returned 31 professors with no overflow.
- No broken images/assets were observed. `favicon.svg` was explicitly re-checked over HTTP and returned 200 `image/svg+xml`.

## 3. Console and network

- **Console errors:** 0.
- **JavaScript exceptions:** 0.
- **Failed requests:** 6 entries, all `favicon.svg :: net::ERR_ABORTED` caused by navigating away before the optional icon fetch completed; the asset itself returns HTTP 200. No local asset failed to load.

## 4. Defects found and fixed

- Institutional coverage bars initially rendered `[object Object]` and `width:NaN%` after migration; fixed in `institutions/index.astro` by deriving a numeric field count. Re-checked visually and via route audit.
- Claim status badges initially rendered `[object Object]` because the overlay stores status objects; fixed by normalising the derived status map. Verified 0 occurrences in built HTML.
- No other reproducible visual or responsive defect was found.

## 5. Limitations

- Screenshots are viewport captures reviewed directly; this is automated visual verification, not extended human interactive use.
- Only representative pages were visually inspected; the full 1,658-route set was smoke-tested over HTTP and by DOM markers (see Stage E and Stage J).
- KaTeX rendering was confirmed by element counts and reviewed screenshots; equation *scientific correctness* is inherited from the immutable release documents and was not re-derived here.

## 6. Verdict

Visual and responsive QA **PASS** for the tested desktop, tablet and mobile combinations: consistent dark theme, readable typography, working equations/tables/badges, no overflow, no console errors and no failed local assets.
