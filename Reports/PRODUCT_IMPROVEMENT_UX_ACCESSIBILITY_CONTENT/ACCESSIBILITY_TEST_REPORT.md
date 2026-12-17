# Accessibility Test Report

**Date:** 2026-12-16
**Target:** WCAG 2.2 AA as a design and testing target — not a conformance claim.
**Tools:** axe-core 4.14.1 (temporary QA environment), Playwright keyboard automation, DOM/ARIA inspection.

## 1. Automated results

| Stage | Routes scanned | Violation instances | Rule IDs |
|---|---|---|---|
| Baseline | 15 | 1,540 | link-in-text-block (808), color-contrast (709), page-has-heading-one (1), heading-order (1) |
| Final | 15 | **0** | none |

Scanned routes: `/`, `/explore/`, `/taxonomy/`, field, subfield, claim, faculty index/detail, publication, trends index/detail, evidence, search, institutions, about. Tags: wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa, best-practice.

## 2. Manual and structural results

| Check | Result |
|---|---|
| One `<h1>` per checked page | 14/14 pass |
| No heading-level jumps | 14/14 pass |
| Header/main/footer landmarks present | 14/14 pass |
| All interactive controls have accessible names | 14/14 pass |
| All `<th>` have `scope` | 14/14 pass |
| Standalone controls ≥24 px | 14/14 pass |
| Skip link first in tab order, visible focus, Enter moves to `#main` | pass |
| Keyboard search: type query → results rendered; focus outline visible | pass |
| Reduced motion emulation → `scroll-behavior: auto` | pass |
| Console errors / failed non-icon requests | 0 / 0 |

## 3. Fixes verified by re-scan

- Prose link underlines removed all 808 `link-in-text-block` instances (including the final result-pathway case).
- Removing `opacity` from `.status-code` removed all 709 contrast failures.
- Claim page H1 and faculty index heading level removed the remaining structural violations.
- Table scopes added across shared components and all data-table templates, including Markdown-rendered field tables via the local rehype plugin.

## 4. Screen-reader-oriented checks

Browser accessibility structure was inspected for heading order, landmarks, ARIA labels on icon-only controls (`filter-ui.ts` chip buttons), `aria-current` on navigation and trail, `role="status"` on filter/discovery notices, native button/select semantics, and labelled form controls. No dedicated screen reader (NVDA/JAWS/VoiceOver) was available; those checks are not claimed.

## 5. Remaining limitations

- Inline links inside dense evidence tables remain small by design (WCAG 2.5.8 inline-link exception); standalone controls were enlarged.
- Full zoom/reflow matrix at 200%/400% and all 2,960 pages were not manually tested.
- Automated scanners cannot judge whether wording is understandable; that was assessed editorially and in the user-journey report.
