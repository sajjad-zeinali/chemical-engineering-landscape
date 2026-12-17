# Visual QA Report — Iteration 3

**Date:** 2026-12-16
**Tooling:** Headless Chrome via the existing `playwright-core` in `<project-root>/AppData\Local\Temp\opencode\qa\`, serving a copy of the final `Site/dist/` at `/che-research-landscape/` through Python's static HTTP server. No project dependency was added.

## 1. Pages inspected

Eleven representative routes returned HTTP 200: overview, explore, Research Explorer, Evidence Explorer, field, subfield, claim, source, faculty, publication and trend. Discovery was exercised from entry selection through multi-step paths, direct URL, refresh, Back/Forward and invalid IDs.

## 2. Visual assessment

- **Guided Discovery:** follows Iteration 1/2 tokens — clear heading and purpose, entry panel with a single grouped select, readable trail pills, a current-entity card with status badges, and relationship-labelled step options. Steps are ordered conceptually (subfields, topics, faculty, publications, claims, sources) so the experience reads as a path rather than an alphabetical list.
- **Subfield page:** compact header and statistics, an explicit note where the release has no subfield prose, claim list with evidence badges, sources table, sibling subfields and clearly labelled parent-field context. No dense wall of text.
- **Claim page:** the scientific statement and the evidence assessment are visually separate panels; status code and label remain visible; supporting sources are a readable table. No promotional framing.
- **Existing pages:** claim IDs are now links; no layout regression was observed in representative visits.

## 3. Responsive and accessibility

Desktop 1440×900, tablet 820×1180 and mobile 390×844 were checked on a discovery path, a subfield page and a claim page: 9/9 combinations had `scrollWidth <= innerWidth + 1`. Native controls, visible focus from the shared stylesheet, `aria-current` on the trail, `role="status"` for notices, and reduced-motion-aware scrolling were used; assistive-technology testing was not performed. No console errors or failed non-icon requests were recorded.

## 4. Screenshots

- `screenshots/desktop-explore.png`
- `screenshots/mobile-explore.png`
- `screenshots/desktop-subfield.png`
- `screenshots/desktop-claim.png`

Comparison baseline: Iteration 1/2 screenshots in `Reports/PRODUCT_IMPROVEMENT_ITERATION_1/screenshots/` and `Reports/PRODUCT_IMPROVEMENT_ITERATION_2/screenshots/`. Raw results are in `_qa_browser_results.json`.

## 5. Limits

QA covered representative routes and states, not all 2,960 pages by eye; automated link validation covered all routes. Inherited malformed display math in `FLD-EN-07`/`FLD-EN-08` was out of scope and not re-inspected.
