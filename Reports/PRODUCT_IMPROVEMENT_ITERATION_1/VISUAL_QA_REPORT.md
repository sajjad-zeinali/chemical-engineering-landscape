# Visual QA Report — Product Improvement Iteration 1

**Date:** 2026-12-14
**Tooling:** Headless Chrome via the already-installed `playwright-core` in `<project-root>/AppData\Local\Temp\opencode\qa\`, serving a copy of the final `Site/dist/` through Python's static HTTP server at `/che-research-landscape/`. No project dependency was added.

## 1. Pages inspected

Representative pages from every major category were visited:

| Category | Route(s) |
|---|---|
| Overview | `/` |
| Taxonomy | `/taxonomy/` (including a URL-filtered state) |
| Field | `/fields/FLD-SE-01/` and the PARTIAL field `/fields/FLD-RE-05/` |
| Faculty | `/faculty/` |
| Trends | `/trends/` |
| Evidence | `/evidence/` |
| Publication | `/publications/PUB-0113/` (unverified-attribution case) |
| Search | `/search/` |
| Error | `/404.html` |

All 10 visits returned HTTP 200 and produced no page errors.

## 2. Viewports and overflow

Three widths were checked on overview, field, faculty and evidence: desktop 1440×900, tablet 820×1180 and mobile 390×844.

- 12/12 viewport–page combinations had `documentElement.scrollWidth <= innerWidth + 1`.
- The first pass found 396 px scroll width on the 390 px overview; the cause was the hero glow pseudo-element extending 20 px past the shell. It was anchored inside the shell at ≤640 px and re-tested clean.
- The primary navigation at 390 px now occupies one scrollable row (measured height ≈40 px) instead of the previous two wrapped rows (~100 px). A partially visible next item indicates that the row scrolls.

## 3. Interactions

- **Field TOC:** clicking the third "On this page" link produced hash `#c-subfields-and-research-topics`, and a matching heading with that id exists on the page.
- **Search:** typing `membrane` produced 57 results and an active-filter chip; clearing the chip returned the "Ready to search" empty state.
- **Taxonomy:** opening `?domain=DOM-SE&status=PARTIAL` restored both filters and showed "1 field shown"; "Clear all" restored 67 fields.
- **Evidence:** selecting DOI status `REAL_DOI` produced a chip and 375 rows shown.
- A first-pass defect in which a chip's × click was cancelled by a mid-click re-render was fixed and re-verified.

## 4. Screenshots

Saved in `screenshots/`:

- `desktop-overview.png` (full page), `desktop-taxonomy.png`, `desktop-field.png`, `desktop-search.png`
- `mobile-overview.png`, `mobile-field.png`
- `tablet-field.png`

Earlier comparison screenshots from `Reports/FINAL_EDITORIAL_POLISH/screenshots/` were used as the "before" state.

## 5. Visual assessment

- **Overview:** now reads as an entrance — purpose, eyebrow, three actions, quieter statistics, a symmetric 3×3 domain map with restrained colour coding, and a numbered 3×2 set of entry paths. Scientific caveats remain visible in the "How to read this site" panel.
- **Field:** the duplicate document title is no longer rendered; "On this page" gives immediate orientation; long-form text has a comfortable measure; KaTeX display equations retain horizontal scrolling; tables keep their horizontal-scroll behaviour.
- **Faculty / Evidence / Taxonomy / Trends / Search:** structure and data are unchanged; the new chip strip makes active filters explicit and the reset action is available everywhere. No visual regressions were observed in representative screenshots.
- **Mobile:** two-column stat grids substantially shorten the overview and field pages; long titles wrap; navigation no longer consumes two lines.

## 6. Limits of this QA

Browser QA covered **representative pages, not all 1,658 routes by eye**. Automated link validation covered all routes. The inherited malformed display math in `FLD-EN-07` / `FLD-EN-08` was not re-inspected in this iteration and remains a known editorial issue from the previous QA report. Reduced-motion and keyboard-focus behaviour were preserved in CSS but not exhaustively exercised in the browser run.

Raw browser results are in `_qa_browser_results.json`.
