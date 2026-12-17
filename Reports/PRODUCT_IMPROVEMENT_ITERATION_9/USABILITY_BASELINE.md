# Website Usability Baseline — Iteration 9 (before changes)

**Date:** 2026-12-17 · **Build examined:** Release 1.5 site (2,960 pages, Iteration 8.2 build)
**Method:** source review of all shared templates/components, plus headless-Chromium
(CDP) renders at 390/768/1280 px and scripted interactions on the Search, Explore, and
Faculty pages. Font/colour system was *not* in question (dark theme, `:focus-visible`
outline, skip link, underlined in-prose links already present); the baseline therefore
focused on information architecture, hierarchy, and interaction behaviour.

## What already worked (retained unchanged)

- **Trust architecture:** every claim/source status is shown with its code, qualifications
  preserved, verification depth disclosed (Iteration 8). Limitations panels on field,
  claim, trend, and faculty pages are honest and specific.
- **Field documents:** uniform A–I educational narrative on all 67 field pages.
- **Filters that work:** Taxonomy/Researchers/Trends/evidence live filters with URL sync,
  active-filter chips (`filter-ui.ts`), reset controls, and counts.
- **Search quality:** relevance scoring, type-ahead grouping, DOI/evidence badges,
  pathway links to related records, graceful empty states for no-match queries.
- **Guided discovery:** validated-connection trails with typed groups and URL-shareable paths.
- **Responsive foundations:** no page-level horizontal overflow at 390 px or 768 px
  (measured: `scrollWidth == clientWidth`); 44 px targets on mobile nav/buttons;
  `prefers-reduced-motion` respected.
- **404 page** already offered search + home routes.

## Baseline defects (each reproduced in a browser before fixing)

| # | Defect | Evidence |
|---|---|---|
| B1 | `/search/` landing renders 200 cards ("200 shown of 2959"); "Ready to explore" state unreachable | CDP: 200 `.result-card` elements, count text `200 shown of 2959`, `ready=false` |
| B2 | One-character search also dumps results instead of "Keep typing" | `run()` matches all records for `terms<2` without other filters |
| B3 | Naming drift: People/Researchers/Faculty Explorer; Search/Research Explorer; Explore/Guided Discovery/Fields & taxonomy/About & limitations | `BaseLayout.astro` header vs footer arrays; page `<h1>`s |
| B4 | Field document buried: stats → orientation (untruncated topic prose) → limitations → evidence → contents → document | Source order in `fields/[id].astro`; screenshot `screenshots/field-before.png` |
| B5 | Explore entry is an 853-option `<select>` with no filtering | CDP: 853 options, 6 optgroups |
| B6 | Faculty cards display field IDs only; field names unsearchable on that page | Card text sample `FLD-EM-06 · FLD-EN-02 …` |
| B7 | Topic/question breadcrumbs route via Evidence, omitting the parent field | `topics/[id].astro`, `questions/[id].astro` crumbs |
| B8 | `<title>`s lead with internal IDs (tabs/history unscannable); question pages' `<h1>` is the generic words "Research question" | Template literals; e.g. `FLD-TF-01 — Fluid Mechanics…` |
| B9 | About page hardcodes `CONTENT-RELEASE-1.2` as the authority (stale) | `about/index.astro` line 29 (string search) |
| B10 | Homepage domain cards show only a name + count; domains are indistinguishable without clicking; audience unstated; `UT · SUT · AUT` unexplained | Homepage screenshot (desktop + mobile) |
| B11 | Evidence Explorer opens with raw-code filter dropdowns and a collapsed legend; technical tables first | Page source + CDP option text |
| B12 | Search input `autofocus` hijacks keyboard order (skip link unreachable first) and pops mobile keyboards | CDP: first Tab focused the type `<select>` after autofocus |
| B13 | Filter-chip dismiss buttons are 24×24 px (below comfortable touch size) | `global.css .chip button` |

## Non-defects checked and deliberately left alone

- Horizontal scrolling *inside* the primary nav and data tables on mobile — intentional,
  contained, no page overflow (measured).
- Dark theme contrast, type scale, and card styling — coherent; redesigning would add
  risk without user benefit.
- IDs remain visible on record pages — they are the citation/provenance handle used by the
  Evidence Explorer and cross-references; Iteration 9 demotes them in titles/headings
  where they competed with names, but does not hide them.
- Inline ID codes inside field-document prose (e.g. `DOM-TF`, `FLD-TF-02`) — data-level
  content from the release (documented since Iteration 8); changing it requires a data
  release, out of scope here.
