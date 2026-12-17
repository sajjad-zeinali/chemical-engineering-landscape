# Executive Summary — Iteration 10: Accessibility & Inclusive Usability

**Project:** Chemical Engineering Research Landscape
**Iteration:** 10 (accessibility; no scientific-data changes)
**Date:** 2026-12-17
**Baseline:** Iteration 9 site on `CONTENT-RELEASE-1.5` (unchanged, manifest-verified)

---

## Headline result

The inherited Iteration 9 qualification — *status explanations exist only as mouse-hover
`title` text, and no screen-reader session was ever run* — is addressed on both fronts
as far as this environment allows: badge explanations are now native-button disclosures
usable by keyboard, touch, and screen readers (verified in Chromium's accessibility
tree), and the one genuine keyboard defect found (a skip link that dumped focus to
`<body>`) is fixed and verified. A real NVDA/JAWS session **could not** be performed —
neither is installed in this environment — so validation rests on keyboard walks,
Chrome's accessibility tree (the same tree assistive technology consumes), axe-core
automated scans, computed contrast ratios, and reflow checks. That boundary is stated
plainly rather than papered over.

**Verdict: `PASS_WITH_QUALIFICATIONS`** — major accessibility objectives achieved;
qualifications are the missing real-screen-reader session and two partially-verified
WCAG criteria documented in `WCAG_MATRIX.md`.

## What was wrong (baseline, reproduced before fixing)

1. **Skip link broken (critical).** Activating "Skip to content" scrolled marginally and
   left focus on `<body>` — `<main>` had no `tabindex`, so keyboard users were dumped
   at the top of the tab order instead of the content. (CDP: `mainFocused=false`.)
2. **Status hints were hover-only.** `StatusBadge` explanations lived exclusively in the
   `title` attribute — unreachable by keyboard and touch, inconsistently announced by
   screen readers. Dynamically rendered badges (Search/Explore) had no hints at all.
3. **320 px reflow failure.** At 320 CSS px (WCAG 1.4.10 width / 400% zoom), the field
   page overflowed horizontally (364 px) because badge pills were `white-space: nowrap`
   (one pill measured 329 px wide).

Everything else measured *well* and was left alone: landmarks, headings, labels,
focus visibility (solid 2 px outline on every walked stop), contrast (all 18 computed
pairs ≥ 6.02:1), and axe-core reported **0 violations** on all 10 representative pages
before any change.

## What changed (5 files; zero data files; zero new project dependencies)

- **`BaseLayout.astro`** — `<main tabindex="-1">` so the skip link actually delivers focus.
- **`StatusBadge.astro`** — the badge is now a native `<button>` (`aria-expanded`,
  `aria-controls`, `aria-describedby`) with an associated hint element: revealed on
  keyboard focus (`:focus-within`), pinnable by click/tap/Enter/Space, dismissed by
  Escape (focus returns to the badge), one open at a time. The `title` attribute is gone.
  Codes without a known hint still render as plain text badges.
- **`global.css`** — `.status-wrap`/`.status-hint` disclosure styles, `.sr-only` utility,
  `main:focus` outline suppression for the skip target, badge text allowed to wrap,
  label↔code spacing.
- **`search/index.astro`, `explore/index.astro`** — dynamically rendered badges now carry
  the same hint texts as screen-reader-only spans (69 found in a test query), since
  turning every result-card badge into a button would explode the tab order.

## Validation highlights

- **Keyboard walks (CDP, element-identity tracking):** homepage 38/38 focusables,
  Researchers-equivalent pages complete, claim page 28/28, Explore 32/32 — no traps,
  visible outline on every stop. The only "unvisited" elements site-wide are correctly
  inside closed `<details>` (Search advanced filters; field evidence list).
- **Skip link:** after the fix, activation focuses `<main id="main">` (verified).
- **Badge interactions:** focus reveals hint; Enter and Space pin it open; Escape closes
  it and keeps focus on the badge; touch tap pins it. (An early CDP Enter failure was a
  harness artifact — missing key `text` — and passed once dispatched puppeteer-style;
  both episodes are recorded in `KEYBOARD_RESULTS.md`.)
- **Accessibility tree:** badge buttons expose name "Partially supported
  PARTIALLY_SUPPORTED" with the hint as accessible **description**; landmarks/headings
  as expected; KaTeX math ships MathML alternatives (30/30 on the sampled field page).
- **axe-core:** 0 violations on 10 representative pages, before **and** after.
- **Contrast:** 18/18 computed pairs pass WCAG AA thresholds (body text 16.27:1;
  weakest badge 6.02:1; focus outline 9.67:1).
- **Reflow:** no page overflow at 320 px or 640 px on home/search/field/claim after the fix.
- **Regression:** build 2,960 pages / 0 errors; validator 0 errors / 0 warnings /
  96,385 links; math scan clean; Release 1.5 manifest intact (133 files, 0 mismatches);
  derived-data checksums unchanged (95/95) — **no scientific data modified**.

## Honest boundary

No NVDA, JAWS, or Firefox exists in this environment (checked: program files, PATH,
local app data). Windows Narrator is present but cannot be driven or captured
headlessly with any reliability, so no Narrator session is claimed either.
`SCREEN_READER_RESULTS.md` contains the accessibility-tree evidence actually gathered
plus a precise manual NVDA protocol for a later human verification pass.
