# Regression & Build Results — Iteration 10

## Build and site gates (final production build)

| Check | Result |
|---|---|
| `npm run build` | **PASS** — 2,960 pages, 0 errors (final build after last CSS change) |
| `Scripts/validate_website.py` | **PASS** — 0 errors / 0 warnings / 96,385 internal links; routes 67/67 fields, 101/101 faculty, 248/248 topics, 22/22 trends, 56/56 methods, 219/219 publications |
| Frozen baseline | **PASS** — 90/90 files SHA-256 verified |
| Derived data unchanged | **PASS** — 95/95 derived files match manifest (builder not re-run; only templates edited) |
| Math rendering scan | **PASS** — 0 `katex-error`, 0 raw `$$` site-wide (2,960 pages) |
| Release 1.5 integrity | **PASS** — independently recomputed: 133 entries, 0 missing, 0 mismatches, self-hash consistent |
| Release identity in output | **PASS** — header/footer `CONTENT-RELEASE-1.5` (screenshots) |

## Functional regressions exercised after changes

| Area | Test (Chromium, production preview) | Result |
|---|---|---|
| Search | Landing state, example button ("polymer" → 209), 1-char "Keep typing", `?type=field` browse (67), dynamic badge sr-only hints (69 in one query) | PASS (Iteration 9 behaviours intact; hints additive only) |
| Explore | Entry filter (29/853 for "polymer"), trail start FLD-TF-01, typed step groups, dynamic badge hints in current card | PASS |
| Evidence Explorer | Filters, legend open, human-labelled dropdowns, native `<details>` keyboard toggle | PASS |
| Navigation | Header/footer labels, active states, breadcrumbs (topic/question chains) | PASS (unchanged code paths; walks traversed them) |
| Skip link | First Tab + Enter → main focused | PASS (fixed; was FAIL) |
| Status badges | Focus-reveal, Enter/Space/touch pin, Escape close+refocus, outside-click close, AX description | PASS (see `KEYBOARD_RESULTS.md` for harness note) |
| Reflow | 320 px & 640 px on home/search/field/claim | PASS after badge-wrap fix (field was overflowing before) |

## Evidence inventory (what kind of testing backs each claim)

- **Automated scans:** axe-core violations = 0 on 11 pages, before and after
  (`AUTOMATED_SCAN_RESULTS.md`) — necessary, explicitly not sufficient.
- **Browser accessibility-tree inspection:** landmarks/headings/names/descriptions/states
  on field + claim pages (`SCREEN_READER_RESULTS.md`).
- **Manual (scripted) keyboard testing:** full Tab walks with element identity on
  5 pages + targeted activations (Enter/Space/Escape/touch/details) (`KEYBOARD_RESULTS.md`).
- **Actual screen-reader testing:** **none — no NVDA/JAWS/Firefox in this environment**
  (Narrator present but not scriptable/capturable). Manual NVDA protocol supplied for
  later human verification.
- **Contrast:** 18 pairs computed from palette values (WCAG luminance formula);
  not eyeballed.
- **Responsive/zoom:** CDP device emulation at 320/390/640/768/1280 px with overflow
  metrics (scrollWidth vs clientWidth), not window-size screenshots (which mislead
  without emulation — learned and avoided from Iteration 9).

## Screenshots in this report (`screenshots/`)
- `badge-hint-focused-after.png` — badge button focused, hint card visible, claim context
- `field-320-after.png` — 320 px reflow after wrap fix
- `search-mobile-after.png`, `field-mobile-after.png` — mobile layouts post-Iteration 9/10
