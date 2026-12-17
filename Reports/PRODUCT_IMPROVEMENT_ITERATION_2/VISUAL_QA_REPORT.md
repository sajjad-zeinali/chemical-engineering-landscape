# Visual QA Report — Iteration 2

**Date:** 2026-12-14
**Tooling:** Headless Chrome (existing `playwright-core` in `<project-root>/AppData\Local\Temp\opencode\qa\`), serving a copy of the final `Site/dist/` at `/che-research-landscape/` through Python's static HTTP server. No project dependency was added.

## 1. Pages inspected

Nine representative routes returned HTTP 200: overview, Research Explorer, Evidence Explorer, field (`FLD-SE-01`), faculty (`UT-002`), trend (`TRD-0009`), source (`SRC-BI0001`), publication (`PUB-0113`) and taxonomy. All result categories were additionally exercised through the explorer.

## 2. Visual assessment

- **Research Explorer (desktop):** clear heading and purpose, prominent search field, compact basic controls, a collapsed "Advanced filters" panel, active-filter chips, grouped result cards with type badges, domain/institution context, status badges and restrained discovery links. The layout follows Iteration 1 tokens; no new visual language was introduced.
- **Research Explorer (mobile 390×844):** search field remains full-width and prominent; type, domain and reset stack cleanly; advanced filters occupy one collapsed row; result cards are single-column with wrapped titles and no horizontal overflow.
- **Detail pages:** the new "Continue exploring" panels use the existing `Related.astro` component, so their appearance is consistent with the site. No template layout was otherwise changed.
- **Evidence Explorer:** unchanged layout with one added cross-link paragraph; it remains independently usable.

## 3. Responsive results

Three viewports (1440×900, 820×1180, 390×844) were checked on `search/?q=distillation`, `search/?type=claim&domain=DOM-SE` and `evidence/?entity=claims&q=CLM`. All 9 viewport–page combinations satisfied `scrollWidth <= innerWidth + 1`. No console errors and no failed non-icon requests were recorded.

## 4. Screenshots

- `screenshots/desktop-explorer.png`
- `screenshots/mobile-explorer.png`

Raw browser results, including every category, filter, URL and negative check, are in `_qa_browser_results.json`.

## 5. Limits

Browser QA covered representative routes and states, not every one of the 1,658 pages by eye; automated link validation covered all routes. Keyboard focus, screen-reader announcement and reduced-motion behaviour were preserved through existing CSS and native controls but were not exhaustively tested with assistive technology. Inherited malformed display math in `FLD-EN-07` / `FLD-EN-08` was outside this iteration's scope and was not re-examined.
