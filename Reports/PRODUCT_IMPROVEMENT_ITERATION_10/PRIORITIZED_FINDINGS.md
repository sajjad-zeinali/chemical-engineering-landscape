# Prioritized Findings — Iteration 10

Severity = barrier impact for keyboard / screen-reader / touch / low-vision users.
`F#` from `ACCESSIBILITY_BASELINE.md`.

| Pri | Finding | Users blocked | Disposition |
|---|---|---|---|
| P1 | **F1 — Skip link does not deliver focus** to `<main>` (no `tabindex`) | Keyboard & SR users on every page (WCAG 2.4.1) | **Fixed & verified** — `tabindex="-1"`; activation now focuses main |
| P1 | **F2 — Status hints are `title`-only** (server badges) or absent (dynamic badges) | Keyboard, touch, many SR users (1.3.1, 4.1.2 in spirit; §5 of brief) | **Fixed** — native-button disclosure pattern + sr-only hints for dynamic badges (see `STATUS_BADGE_SOLUTION.md`) |
| P2 | **F3 — 320 px horizontal overflow** from nowrap badge pills | Low-vision zoom users (1.4.10 Reflow) | **Fixed & verified** — badges wrap; 320 px clean on field/claim/home/search |
| P3 | **F5 — No visual gap** between badge label and code | All readers (legibility) | **Fixed** — `.status-code` margin |
| P3 | **F4 — Evidence Explorer tab order is huge** | Keyboard users browsing that reference page | **Documented, not restructured** — filters/search exist precisely to shrink it; walks confirm order is logical and trap-free within the first 140 stops |
| P4 | Input-edge contrast relies on fill, not 3:1 boundary | Low-vision (1.4.11 partial) | **Documented as PARTIAL** in matrix — labels + fills identify controls; focus outline itself is 9.67:1 |
| P4 | No real screen-reader session possible here | SR users (validation gap, not a code defect) | **Documented** with AX-tree evidence + manual NVDA protocol (`SCREEN_READER_RESULTS.md`) |

## Investigated and cleared (no change needed)

- **Focus visibility:** solid 2 px `rgb(98,198,214)` outline computed on every sampled
  walk stop; contrast 9.67:1 (≥3:1 non-text). No stop lacked a visible indicator.
- **Keyboard traps:** none on home/search/explore/field/claim/evidence walks.
- **Unnamed controls:** 0 on all 13 sampled page types.
- **Heading structure:** one `<h1>`/page, no level skips in DOM or AX tree samples.
- **Colour independence:** status conveyed by text label + code, links underlined in
  prose; domain accent bars are decorative adjuncts to text names.
- **Reduced motion:** `prefers-reduced-motion` block pre-existing; no new motion added.
- **Target sizes:** ≥24 px everywhere measured (nav 30 px desktop / 44 px mobile,
  footer/breadcrumb 24 px, chips 36 px since Iteration 9, buttons 40 px).

## Considered and rejected

- **Custom tooltip/popover library or `title`+JS hybrid** — rejected: native button +
  associated note is simpler, deterministic, and testable; no dependency needed.
- **Making every dynamic result-card badge a button** — rejected: Search results can
  render 200 cards × several badges; that tab-order explosion would be a worse barrier
  than the sr-only hint + detail-page disclosure pattern chosen.
- **Roving tabindex / arrow-key grids for cards** — rejected: whole-card links are
  single native tab stops already; custom keyboard models would add risk, not access.
- **Accessibility overlay/widgets** — rejected per brief §8 (substitutes, not fixes).
