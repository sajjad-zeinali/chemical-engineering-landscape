# Product Improvement — Iteration 7.2: Executive Summary

**Project:** Chemical Engineering Research Landscape
**Project root:** `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape`
**Iteration:** 7.2 — Root-Cause Repair of Multi-line Mathematics Rendering
**Date:** 2026-12-17
**Affected pages:** `FLD-EN-07` (Water and Wastewater Engineering), `FLD-EN-08` (Solid Waste, Recycling and Circular Economy)
**Authoritative release:** `CONTENT-RELEASE-1.3` (unchanged; `CONTENT-RELEASE-1.2` immutable)

---

## Headline verdict

Iteration 7.1 independently verified that Iteration 7's headline technical fix — the mathematical rendering correction for FLD-EN-07 and FLD-EN-08 — was **not actually present in the production build**. A fresh `astro build` reproduced the defect: the first equation of each multi-line `$$…$$` block was lost, and all content after the block (sections C–I) was trapped inside a `<pre>` element as raw text, despite `0 katex-error` spans.

Iteration 7.2 identifies the root cause, implements a minimal robust repair, and proves the result with a fresh production build. Both affected pages now render all equations as KaTeX and all sections (A–I) as proper HTML with functional anchor navigation. No new site-wide regressions.

**Iteration 7.2 acceptance: `PASS`** (all acceptance criteria met — see `FINAL_VERDICT.md`).

---

## Root cause (summary)

`remark-math` v6 extends the micromark **parser**. Its `mathFlow` construct cannot terminate a multi-line display-math block when a newline separates the opening and closing `$$`. It stores only the first line in `node.meta` and swallows the closing `$$`, remaining equations, and all subsequent document content into `node.value`. `mdast-util-to-hast` then wraps that node in `<pre><code class="math-display">`, losing `meta` (the first equation fragment).

The defect originates in **Markdown parsing**, not in `rehype-katex`, and cannot be fixed by a downstream rehype string transformation. It must be repaired at the **mdast level**, where `meta` + `value` and `position` are still available.

---

## The repair

Added one remark plugin, `Site/src/plugins/fix-multiline-math.mjs`, registered in `Site/astro.config.mjs` **after** `remark-math`:

```
remarkPlugins: [remarkMath, fixMultilineMath]
```

The plugin detects swallowed `math` nodes, re-reads their exact source range from the raw markdown, splits on `$$` into display-math blocks and prose segments, and replaces each swallowed node with clean `math` nodes (full LaTeX preserved, including the previously-lost first fragment) plus properly parsed Markdown blocks (headings, tables, paragraphs) for intervening prose. It is not page-specific and preserves normal single-line math, inline math, fenced code blocks, and all other Markdown.

## Results (fresh build: 2,960 pages, 0 errors)

| Check | FLD-EN-07 | FLD-EN-08 |
|---|---|---|
| `katex-error` spans | 0 | 0 |
| Equations rendered | 4 (incl. H₂O₂ photolysis + persulfate) | 2 (incl. Fe²⁺→Fe³⁺ + M⁰+Fe³⁺) |
| First equation of multi-line block | Preserved | Preserved |
| Sections A–I as HTML headings | Yes | Yes |
| TOC links resolve to heading IDs | 10/10 | 10/10 |
| Raw `$$` remaining in HTML | 0 | 0 |
| `<pre>` containing KaTeX math | 0 | 0 |

Site-wide: 0 pages with `katex-error`; 0 pages with KaTeX math inside `<pre>`; other math pages (FLD-PS-03, FLD-TF-01, FLD-MA-04, FLD-EN-06) unchanged; legitimate fenced code blocks intact.

---

## Audit trail

- Iteration 7 reports in `Reports/PRODUCT_IMPROVEMENT_ITERATION_7/` are **unchanged** (preserved).
- Addendum created: `Reports/PRODUCT_IMPROVEMENT_ITERATION_7/ITERATION_7_MATH_CORRECTION_ADDENDUM.md`.
- Iteration 7.2 reports in this directory: `ROOT_CAUSE_ANALYSIS.md`, `IMPLEMENTATION_REPORT.md`, `MATHEMATICS_RENDERING_VERIFICATION.md`, `REGRESSION_VALIDATION.md`, `FINAL_VERDICT.md`.

No content release was created; no source records fabricated; no protected data modified.
