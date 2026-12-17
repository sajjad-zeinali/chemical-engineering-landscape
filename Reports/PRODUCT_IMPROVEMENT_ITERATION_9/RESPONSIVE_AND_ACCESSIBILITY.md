# Responsive & Accessibility Results — Iteration 9

## Method (and its honest boundary)

Real Chromium via CDP device emulation at **390×844 (mobile, DSF 2)**, **768×1024
(tablet)**, and **1280×900/1000 (desktop)** against the production preview build,
plus scripted keyboard events. This is genuine browser layout/interaction testing —
not source-code inference. It is **not** a screen-reader test: no assistive-technology
session was run, so AT-specific behaviour (announcement wording, virtual-cursor order)
remains unverified and is listed under limitations.

## Responsive results

| Check | 390 px | 768 px | 1280 px |
|---|---|---|---|
| Page-level horizontal overflow (`scrollWidth > clientWidth`) | **None** (390=390) on home, field, taxonomy | **None** (753=753) on field | None observed |
| Header/nav | Brand row + horizontally-scrollable nav (contained; Search/About reachable by scrolling the nav) | Single row | Single row; release label visible |
| Hero actions | Full-width stacked buttons | — | Inline |
| Field stats | 2×2 grid | 4-across | 4-across |
| Domain index (new) | Wraps within panel | Wraps | Inline list |
| Tables (researchers, sources) | Contained horizontal scroll inside table (pre-existing pattern, no page overflow) | Same | Same |

Screenshots: `screenshots/home-mobile-after.png`, `screenshots/field-after.png`.
No layout was "shrunk desktop": mobile already reflows grids to one column and
stacks controls (pre-existing CSS, verified intact after Iteration 9 edits).

## Accessibility results

| Check | Result |
|---|---|
| Skip link | Present on every page; **first Tab on the homepage focuses it** with a solid 2 px outline (CDP keyboard test) |
| Search autofocus removal | Verified: landing page no longer steals focus (`autofocus` absent in built HTML; initial `activeElement` is body) — keyboard order now starts at skip link → nav → controls |
| Visible focus | Global `:focus-visible` 2 px accent outline (pre-existing; confirmed computed outline on skip link) |
| Touch targets | Filter-chip dismiss buttons raised 24→36 px; nav/buttons already 44 px tall at ≤640 px (pre-existing media query) |
| Landmarks/labels | Header/nav/main/footer landmarks, labelled breadcrumb nav, aria-labels on filters — unchanged, spot-verified in interactive tests |
| Status meaning | Badges always show plain label **and** code as text (not colour-only); detailed hints remain `title=`-only (see limitations) |
| Motion | `prefers-reduced-motion` media query disables smooth scroll/transitions (pre-existing, untouched) |
| Live regions | Result counts and filter-status regions are `aria-live` (pre-existing Search/taxonomy/faculty-filter feedback verified working via CDP) |

## Regressions attributable to Iteration 9 changes

None found. The only changed interactive behaviours (Search landing/keep-typing states,
Explore option filtering) were exercised end-to-end in Chromium after the change, and
the full-site validator + math scan match Iteration 8 baselines (see
`VALIDATION_RESULTS.md`).
