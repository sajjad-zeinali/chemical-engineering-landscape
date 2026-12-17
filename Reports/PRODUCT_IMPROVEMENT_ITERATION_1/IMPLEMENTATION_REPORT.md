# Implementation Report — Product Improvement Iteration 1

**Date:** 2026-12-14
**Verdict:** `PASS_WITH_QUALIFICATIONS`

## 1. Scope and safeguards

Work was confined to `Site/` and this report directory. No scientific data, release file, checksum, historical release, Phase 3 freeze or parent project was touched. No routes were removed, no dependency was installed, no backend/tracking/AI service was added, and nothing was deployed or published.

`Data/Releases/CONTENT-RELEASE-1.2/` was treated as read-only. Post-build checks confirm all 133 release checksums, all 109 frozen inputs and all 92 derived website inputs remain valid.

## 2. Selected improvements and why

The initial audit (`INITIAL_UX_AUDIT.md`) ranked six weaknesses. Four were selected because they affect nearly every first visit and can be delivered with reusable, low-risk changes:

1. **Homepage as an intentional entrance** — the old page led with eight large statistics. It now leads with a short purpose statement and three primary actions, then a quieter "collection at a glance" strip, then a 3×3 domain map and a 3×2 "Where to begin" set. This is the highest-impact change for a first-time visitor.
2. **Navigation and responsive shell** — the primary navigation is now a single scrollable row on mobile with a clearer active pill; the release label is hidden on small screens where it consumed a full row. Cards/stat grids reflow to two columns on phones instead of a long single column. These changes apply to every route through `global.css` and `BaseLayout.astro`.
3. **Field-page reading experience** — field documents are the platform's core content but repeated the page title and had no section navigation. A local rehype plugin adds stable heading IDs; the field template builds an "On this page" list from the document's own H2s; CSS hides the duplicate document H1, constrains reading measure and improves table/heading rhythm.
4. **Consistent filter feedback** — taxonomy, faculty, trends, search and evidence previously showed only a result count, and only two had a reset control. An additive client module now renders active filters as removable chips with a "Clear all" action and a consistent "Reset filters" button on all five pages. Search empty states now have a heading and guidance.

## 3. What changed

### Files modified
| File | Change |
|---|---|
| `Site/astro.config.mjs` | Registered the local `headingIds` rehype plugin (no new package). |
| `Site/src/styles/global.css` | Added design tokens (stronger border, stronger text, `--measure`, hero/domain/TOC/chip styles); refined header, navigation, cards, stats, badges, tables, panels, empty states; added responsive rules at 900 px and 640 px; preserved reduced-motion handling and all existing class names. |
| `Site/src/layouts/BaseLayout.astro` | Imports the shared filter-feedback script so every route gets it; no change to navigation routes, breadcrumbs or footer. |
| `Site/src/pages/index.astro` | New hero, compact stat strips, 3×3 domain cards with restrained per-domain accent colours, and numbered "Where to begin" entry points. |
| `Site/src/pages/fields/[id].astro` | Builds a table of contents from the document's raw Markdown H2s using the shared slug function; inserts the TOC panel; uses the compact stat-strip style. |
| `Site/src/pages/taxonomy/index.astro`, `faculty/index.astro`, `trends/index.astro` | Wrapped controls in `[data-filterbar]`, added status region and a Reset filters button. |
| `Site/src/pages/search/index.astro`, `evidence/index.astro` | Wrapped controls in `[data-filterbar]`, tagged existing reset buttons, added status region; search empty states improved. |

### Files added
- `Site/src/plugins/heading-ids.mjs` — dependency-free rehype plugin plus a shared `slugify()` used by both the plugin and the field template. Adds anchor IDs only; no scientific text is edited.
- `Site/src/scripts/filter-ui.ts` — additive filter-feedback layer. It observes existing controls and dispatches the same input/change events the page scripts already use, so filtering logic is not duplicated.

### Deliberately not changed
- All 67 field Markdown documents, all data JSON files, `search-index.json`, and the KaTeX/citation presentation plugin.
- Route structure, `base`, `site`, output mode, deployment workflow.
- Shared Astro components (`Stat`, `Badge`, `FieldCard`, `FacultyCard`, `TrendCard`, `Related`, `Limitations`, `CoverageBars`, `StatusBadge`) — their behaviour is unchanged; styling comes from the shared stylesheet.

## 4. Defect found and fixed during QA

The first browser pass exposed a genuine interaction bug: clicking a chip's × failed on the first attempt. Focusing the button blurred the `<input type="search">`, firing a `change` event that re-rendered and replaced the chip mid-click, so no `click` event completed. The render function was made idempotent with a value-signature guard; the interaction then passed on all filter pages.

A second issue — 6 px horizontal overflow on the mobile overview caused by the hero glow pseudo-element — was fixed by anchoring that glow to the right edge at ≤640 px.

## 5. Testing summary

| Check | Result |
|---|---|
| `npm run build` (Astro static) | Complete — 1,658 pages, 0 errors |
| `python Scripts/verify_freeze_checksums.py` | 109 verified, 0 problems |
| `python Scripts/validate_website.py` | 0 errors, 0 warnings; 1,658 pages, 30,289 internal links, 0 broken |
| `python Scripts/regression_1_2.py` | 22/22 pass |
| `npm run check` (`astro check`) | Not run — requires installing `@astrojs/check` and `typescript`; deliberately skipped to honour the no-new-dependencies rule |
| Headless Chrome (10 representative visits) | 10/10 HTTP 200; 0 console errors; 0 failed non-icon requests |
| Interactions | 4/4 pass: TOC jump, search chip + clear, taxonomy URL restore + clear all, evidence DOI filter |
| Responsive overflow | 12/12 pass at desktop 1440×900, tablet 820×1180, mobile 390×844 across overview, field, faculty, evidence |

## 6. Postponed work

- Entity detail templates (source/topic/question/method/technology) beyond shared CSS.
- A single unified search/filter experience replacing the separate search and evidence explorer.
- Line-level editorial rework of field documents; inherited malformed math in `FLD-EN-07` and `FLD-EN-08`.
- GitHub Pages base/site finalisation and deployment workflow (see `GITHUB_PAGES_READINESS_NOTES.md`).
- Knowledge-graph visualisation, backend, authentication or external services.
