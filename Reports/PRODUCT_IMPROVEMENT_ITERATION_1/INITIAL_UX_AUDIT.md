# Initial UX Audit — Product Improvement Iteration 1

**Date:** 2026-12-14
**Scope:** `Site/` (Astro 5 static site). Authoritative scientific content is `Data/Releases/CONTENT-RELEASE-1.2/` and was not touched.
**Method:** Direct inspection of layout, global CSS, all shared components, nine representative route families, existing browser screenshots from `Reports/FINAL_EDITORIAL_POLISH/screenshots/`, and the Stage 6.1 editorial QA report. No new dependency was installed for the audit.

## What the site already does well

- The dark theme is coherent, restrained and credible; contrast and focus indicators are present.
- Base paths are derived from `import.meta.env.BASE_URL` everywhere, so subpath hosting works.
- Breadcrumbs, skip link, reduced-motion support and explicit evidence/sentinel statuses are already in place.
- Search runs fully client-side; filters restore from the URL; no backend or tracking exists.
- The editorial polish pass already fixed citation presentation and added a per-field reference panel.

## Weaknesses identified (prioritised by first-time-visitor impact)

| # | Weakness | Impact | Where observed |
|---|---|---|---|
| 1 | **The homepage reads as a statistics report, not an entrance to a knowledge platform.** Eight large number cards appear before any sense of purpose or path; the nine domains are small text-only cards; "Where to begin" is indistinguishable from the domain list. | High — first impression, orientation | `index.astro`, `desktop-overview.png` |
| 2 | **Global navigation is an undifferentiated 8-item list that wraps into two rows on mobile** and pushes page content down. The active state is a subtle background only. | High — navigation on every route | `BaseLayout.astro`, `mobile-overview.png`, `mobile-field.png` |
| 3 | **Field pages repeat the same title twice** (page H1 + document H1) and present long documents as uninterrupted walls of text with no in-page section navigation. Technical paragraphs, equations and tables have no reading measure or section rhythm. | High — the core content of the platform | `fields/[id].astro`, field Markdown, `desktop-field.png` |
| 4 | **Filter state is hard to see and reset is inconsistent.** Taxonomy, faculty and trends have no reset control; search and evidence have one. A count label ("N shown") is the only feedback; active filters are not shown as removable chips. | Medium–high — exploration and search | `taxonomy`, `faculty`, `trends`, `search`, `evidence` pages |
| 5 | **Mobile density:** `.grid.cols-4` collapses to one column below ~400 px, producing eight stacked stat cards; domain cards stay single-column; dense faculty/evidence tables rely on horizontal scroll without a visual cue. | Medium — mobile usability | `global.css`, `mobile-overview.png`, `mobile-field.png` |
| 6 | Cards, badges and panels use several near-identical border/shadow treatments; no small spacing scale, so page rhythm depends on inline `style` attributes. | Low–medium — consistency | `global.css`, all pages |

## Improvements selected for this iteration

1. **Homepage as an intentional entrance** — a compact hero with clear purpose and two primary actions, a quieter "collection at a glance" stat strip, richer nine-domain cards with visual differentiation, and a distinct "Where to begin" set of entry points. (Weakness 1)
2. **Navigation and responsive shell** — single-row scrollable mobile navigation, clearer active pill, slightly stronger brand mark, and two-column stat grids on mobile; reusable spacing/token additions in `global.css`. (Weaknesses 2, 5, 6)
3. **Field reading experience** — in-page "On this page" table of contents built from document H2s via a tiny local rehype heading-ID plugin, a de-duplicated document title, and improved reading measure/section rhythm for long documents and tables. (Weakness 3)
4. **Consistent filter feedback** — a reusable, additive filter-status layer that shows active filters as removable chips and provides a reset action on every filter page, with clearer empty states. (Weakness 4)

## Deliberately postponed

- Full content re-engineering of the 67 field documents (scientific text is authoritative).
- A knowledge graph, faceted search rewrite, or any backend.
- Changing `base`, `site`, or the deployment workflow (GitHub Pages stage).
- Reworking entity detail templates beyond shared components and CSS.
- Fixing inherited malformed math in `FLD-EN-07` / `FLD-EN-08` (outside visual iteration scope).
