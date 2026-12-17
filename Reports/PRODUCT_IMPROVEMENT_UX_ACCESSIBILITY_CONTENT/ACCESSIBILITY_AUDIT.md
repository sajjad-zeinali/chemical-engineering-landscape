# Accessibility Audit — Baseline (WCAG 2.2 AA target)

**Date:** 2026-12-16
**Automated tool:** axe-core 4.14.1 (temporary QA environment only), 15 representative routes, tags `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`, `best-practice`.
**Manual methods:** DOM/ARIA inspection, keyboard focus traversal with Playwright, accessible-name checks on interactive controls, viewport overflow checks at 1440×900, 820×1180 and 390×844.

## Baseline results

| Rule | Instances | Pages affected | Cause |
|---|---|---|---|
| `link-in-text-block` | 808 | /, field, subfield, claim, faculty, trend, evidence, institutions, about | Links in prose have no underline; colour alone distinguishes them |
| `color-contrast` | 709 | field, faculty, publication, trend, evidence | `.status-code { opacity: .72 }` reduces small badge-code text below 4.5:1 |
| `page-has-heading-one` | 1 | claim pages | No `<h1>`; statement is a paragraph |
| `heading-order` | 1 | faculty index | `<h1>` followed by `<h3>` card headings |
| Custom target-size check | many standalone controls | all pages | Nav links ~17–35 px; chip × 18 px. Inline text links are WCAG 2.5.8-exempt but counted by the custom probe |

Zero axe violations on `/explore/`. No missing alt text (no content images); skip link, main landmark and breadcrumb landmark are present.

## Manual checks already passing

- Skip link moves focus to `#main`.
- Focus indicator: global `:focus-visible` 2 px accent outline.
- Native `<button>`, `<select>`, `<input type="search">` and `<details>` used; no custom popup widgets.
- Reduced motion media query disables transitions and smooth scrolling.
- Tables scroll horizontally rather than overflowing the viewport.

## Planned fixes

1. Underline links inside prose, ledes, list items and table cells with a subtle offset; keep card and navigation links undecorated.
2. Remove opacity from `.status-code`; inherit the badge text colour so contrast matches the passing label text.
3. Add an `<h1>` to claim pages using the claim statement; demote/remove the redundant "Scientific statement" h2.
4. Change faculty index card headings to `<h2>`.
5. Increase standalone control target sizes: header/nav links and buttons ≥24 px high (buttons target 44 px on mobile), chip remove buttons 24×24.
6. Add `scope="col"` / `scope="row"` to data tables in field, faculty, source, claim, subfield, evidence and coverage pages.
7. Add a plain-language evidence status legend and clarify "claim type" versus "audit status" on evidence and claim pages.

## Limits of this audit

This is not a claim of full WCAG 2.2 AA conformance. Automated scanning plus targeted manual checks cannot cover all assistive technologies, all zoom/reflow scenarios or every one of 2,960 pages. Practical screen-reader-oriented checks (accessibility tree, ARIA names, heading order) are reported in `ACCESSIBILITY_TEST_REPORT.md` after implementation.
