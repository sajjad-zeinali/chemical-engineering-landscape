# 05 — Mobile comparison fix (I78-F04)

## Root cause

The comparison table enforced `min-width: 640px` (cells 250px, row label
180px; 230/130px under 640px). On a 390px viewport the table forced
page-level horizontal overflow (671px content in a 375px viewport in I78),
clipping record columns off-screen — despite the wrapper's scroll region,
the page itself scrolled sideways.

## Fix (presentation only; desktop/tablet unchanged)

- **≤640px — stacked cards.** The table becomes block layout: each row
  (dimension) renders its row-label as a heading, followed by one card per
  shortlisted record. Every cell now begins with a record heading
  (`<span class="cmp-cell-head">Title ID</span>`, emitted by
  `renderTable` in `compare/index.astro`, `display:none` on desktop) so
  stacked content stays attributable without the hidden `<thead>`. All
  comparison information remains reachable by vertical scrolling — nothing
  is hidden beyond the desktop-only column-header treatment, and the
  record identity is repeated per cell.
- **>640px — unchanged.** Existing table, sticky row labels, wrapper
  scroll region + scroll cue + keyboard pan all preserved. Wrapper also
  gained `max-width: 100%` as a containment guard at all widths.

Files: `Site/src/pages/compare/index.astro` (cell-head emission),
`Site/src/styles/global.css` (`.cmp-cell-head` default-hidden + the
`@media (max-width:640px)` stacking block). No data/index changes.

## Viewport validation (Chromium, 2-record comparison SE-01 + EN-05)

| Width | Page overflow | Presentation | Evidence |
|---|---|---|---|
| 390px | **None** (`scrollWidth 375 = clientWidth 375`; wrapper 345=345) | Stacked: `thead display:none`, table `display:block`, cell heads `display:block` | Screenshot 02 — dimension headings + per-record cards, fully readable |
| 768px | None (753=753) | Table restored; wrapper-internal scroll only (750 vs 711 client) with existing scroll cue | DOM metrics |
| 1280px | None (1265=1265) | Desktop table byte-for-byte presentation as before; cell heads hidden | Screenshot 03 |

Controls re-checked at 390px: shortlist list, Remove buttons, copy/clear
controls, and the stacked cells' links all operable without horizontal
panning (page metrics above); the scroll-hint logic automatically hides
since the wrapper no longer overflows at narrow widths, and remains active
at tablet widths where the table still scrolls inside its wrapper.
