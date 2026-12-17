# Implemented Changes — Iteration 10

5 files changed. No data files, no builder re-run, no new project dependencies
(axe-core was installed only into a temp folder for testing and is not referenced
by the site).

## 1. `Site/src/layouts/BaseLayout.astro` — working skip link (F1)
```html
<main id="main" class="shell" tabindex="-1">
```
Verified: Enter on "Skip to content" now focuses `<main>`; next Tab enters content.

## 2. `Site/src/components/StatusBadge.astro` — accessible disclosure badges (F2)
- Known-hint badges render as native `<button type="button">` with
  `aria-expanded` / `aria-controls` / `aria-describedby` and a hint `<span role="note">`.
- Removed the `title` attribute entirely.
- Small delegated script (bundled once per page by Astro): click toggles pin,
  one-open-at-a-time, outside-click closes, Escape closes + refocuses the badge.
- Unknown codes keep the previous plain-pill rendering.

## 3. `Site/src/styles/global.css` — disclosure, utility, reflow, spacing (F2, F3, F5)
- `.status-wrap` / `.status-hint` (inline-flow disclosure card, revealed by
  `:focus-within` or `.is-open`; no absolute positioning → no table clipping),
  `button.status-toggle` overrides (badge height preserved, hover border).
- `.sr-only` utility added (did not exist).
- `main[tabindex="-1"]:focus { outline: none }` — programmatic skip target gets no
  viewport-sized outline; interactive elements keep the global focus style.
- `.badge` no longer `white-space: nowrap` — pills wrap inside narrow cells
  (fixes 320 px overflow; verified scrollWidth 364 → 320).
- `.status-code { margin-left: .35em }` — visible gap between label and code
  (Astro trims the template space; screenshot-verified).

## 4. `Site/src/pages/search/index.astro` — dynamic badge hints (F2)
Added `STATUS_HINTS` (18 codes) and appends `<span class="sr-only"> — {hint}</span>`
inside `badge()` output. Verified: 69 sr-only hints present in a `type=claim&q=polymer`
result set; zero visual change.

## 5. `Site/src/pages/explore/index.astro` — dynamic badge hints (F2)
Same hint map; `badgeSpan()` helper appends sr-only hints (and now consistently
includes the status code, as Search already did). Verified present in the trail
current-card (`Documentation is complete for this collection.` for COMPLETE).

## Explicitly unchanged
- All scientific content, statuses, codes, and hint *wording* (reused verbatim from the
  previous `title` texts / `StatusBadge` label map).
- `Badge.astro` (plain pills: field COMPLETE/PARTIAL, tiers — explained in adjacent
  prose; no hint data exists to disclose).
- Routing, URLs, filters logic, Search/Explore behaviour (only badge internals changed).
- Visual identity (dark theme, pill colours, type scale) — verified by screenshots.

## Files changed (5)
```
Site/src/layouts/BaseLayout.astro
Site/src/components/StatusBadge.astro
Site/src/styles/global.css
Site/src/pages/search/index.astro
Site/src/pages/explore/index.astro
```
