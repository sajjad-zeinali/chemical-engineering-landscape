# Visual QA Report

**Date:** 2026-12-16
**Tooling:** Headless Chrome via temporary `playwright-core`, serving the final `Site/dist/` at `/che-research-landscape/`.

## 1. Before/after screenshots

`before/` captures the baseline Iteration 3 state; `after/` captures the final state:

- `home-desktop.png`
- `field-desktop.png`
- `evidence-desktop.png`
- `explore-desktop.png`
- `claim-desktop.png`
- `home-mobile.png` (before only; after mobile is covered by the overflow journey and `after/home-mobile.png`)

## 2. Visual assessment

- **Homepage:** the eight-stat wall and six-entry card grid were replaced by a short purpose statement, two primary actions and one four-route panel. The nine domains remain the main browse entry point. The page is visibly simpler and prioritizes a first step.
- **Navigation:** seven short labels replace nine near-equal ones. The active pill follows related routes. Mobile remains a single scrollable row with larger targets; footer wayfinding covers the removed primary items.
- **Field page:** the Quick orientation panel gives a compact, scannable summary before the long document. The table of contents, limitations and evidence panels remain below. Text measure and heading rhythm unchanged.
- **Claim page:** a proper H1 presents the statement; claim-type explanation sits near the header; evidence assessment is a separate panel; source table has scoped headers and underlined prose links.
- **Evidence Explorer:** a collapsible legend explains status vocabulary before the dense tables; links in cells are now underlined and status codes readable.
- **Subfield / faculty / trend pages:** explicit context notes explain parent-field data and qualitative labels; wording is plainer without changing meaning.

## 3. Responsive and console

Mobile 390×844 checks passed on five key routes with no horizontal overflow. No console errors or failed non-icon requests were recorded in the final journey run. Reduced-motion emulation produced `scroll-behavior: auto`.

## 4. Limits

Representative pages were inspected by eye before and after; all 2,960 routes were checked only by automated link validation and accessibility scanning. Inherited malformed display math in `FLD-EN-07`/`FLD-EN-08` was out of scope and not re-examined.
