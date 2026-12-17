# Content Corrections — Product Improvement Iteration 7

**Project:** Chemical Engineering Research Landscape
**Authoritative release:** `CONTENT-RELEASE-1.2` (immutable — not modified)
**Successor release:** `CONTENT-RELEASE-1.3` (documented corrections)
**Date:** 2026-12-16

This document records the actual content corrections delivered in Iteration 7, with before-and-after examples showing how the educational content improved. Corrections are separated into (A) website-level rendering fixes (no source files modified) and (B) a documented successor data release (IS-003). No frozen content was overwritten.

---

## A. IS-001 / IS-002 — Multi-line LaTeX math rendering (website level)

### Problem

Two field pages in `CONTENT-RELEASE-1.2` contain multi-line `$$…$$` display-math blocks whose opening and closing `$$` sit on separate lines:

- `FLD-EN-07` lines 51–52 (hydrogen peroxide / persulfate radical equations)
- `FLD-EN-08` lines 53–54 (iron bioleaching equation)

The micromark-extension-math parser consumed by `remark-math` merged such adjacent multi-line blocks into a single hast element and swallowed the remainder of the document into it. `rehype-katex` then emitted one giant `<span class="katex-error">` containing thousands of characters of raw markdown. The effect: **most of the page (sections C–I: subfields, methods, technologies, applications, research questions, references) was trapped inside a red parse-error box and invisible to readers**, and the equations themselves did not render.

This was confirmed in the built site: `FLD-EN-07` and `FLD-EN-08` each contained a single `katex-error` span of ~11,271 / ~8,610 characters that swallowed everything after the math block.

### Fix

Created `Site/src/plugins/normalize-math.mjs`, a rehype plugin registered before `rehype-katex` in `Site/astro.config.mjs`. For each math element it:

1. Collapses internal whitespace.
2. If the element still contains raw `$$` delimiters (the garbled/merged case), splits the text at `$$`, recovers each LaTeX segment as its own KaTeX `<span class="math-display">` (which `rehype-katex` renders), and formats any trailing recovered prose as real HTML (headings, paragraphs, bold, inline code) — so the page content stays visible instead of being hidden in an error box.
3. Otherwise applies the original whitespace-normalization behavior.

It changes **only presentation whitespace and structure** — never scientific content, variable names, or equation structure. Source Markdown files are **never modified** (CONTENT-RELEASE-1.2 remains immutable).

### Before / After

| | Before (broken) | After (corrected) |
|---|---|---|
| `FLD-EN-07` Advanced Oxidation equations | Raw LaTeX source trapped inside a red `katex-error` box; sections C–I invisible | Equations render as KaTeX; `H_2O_2` photolysis and persulfate reduction render correctly; sections C–I (subfields, methods, technologies, applications, research questions, references) visible as formatted HTML |
| `FLD-EN-08` Iron bioleaching equation | Raw LaTeX source inside a red error box; sections C–I invisible | Equation renders as KaTeX; sections C–I visible |
| Whole-site KaTeX errors | 2 pages with giant error boxes (~20,000 chars trapped) | **0 `katex-error` spans across all 2,960 pages** |

### Verification

- `npm run build`: 2,960 pages, 0 errors.
- Post-build scan of every `index.html` in `Site/dist/`: 0 `katex-error` spans.
- Verified equations render as `<span class="katex">`/`<span class="katex-display">` with MathML, not error spans.
- Regressions checked: all other math-containing pages (FLD-PS-03, FLD-TF-01, FLD-MA-04, etc.) render with no change in math-span count.

### Source traceability

- Code: `Site/src/plugins/normalize-math.mjs`; `Site/astro.config.mjs` (remark/rehype plugin registration).
- No source Markdown files modified; CONTENT-RELEASE-1.2 untouched.

---

## B. IS-003 — Dangling topic→source and question→source references (successor release)

### Problem

The Iteration 6 register described IS-003 as "42 unresolved topic→source reference edges" in `relations.jsonl`. Direct inspection of `CONTENT-RELEASE-1.2` showed this description was inaccurate:

- `relations.jsonl` contains **no** topic→source edges at all (the relation types are `related_to`, `implemented_as`, `serves_application`, `uses_method`, `employs_technology`, `subset_of`).
- The real structure is `topics[].source_ids` and `questions[].source_ids`.
- A full integrity scan found **21 dangling references** to **six source IDs that have no record anywhere** in `sources.json`, no claim, no field page, and no crosswalk entry:

| Missing source ID | Referenced by (topics) | Referenced by (questions) | Total refs |
|-------------------|------------------------|---------------------------|------------|
| SRC-BI0010 | TOP-BI-06 | QST-BI-11 | 2 |
| SRC-BI0040 | TOP-BI-27 | QST-BI-44, QST-BI-45 | 3 |
| SRC-MA0001 | TOP-MA-01, TOP-MA-02, TOP-MA-03, TOP-MA-05 | QST-MA-01, QST-MA-02, QST-MA-03, QST-MA-05, QST-MA-09, QST-MA-10 | 10 |
| SRC-MA0034 | TOP-MA-29 | QST-MA-57 | 2 |
| SRC-PI0067 | TOP-PI-31 | QST-PI-034 | 2 |
| SRC-RE0020 | TOP-RE-08 | QST-RE-15 | 2 |
| **Total** | **9** | **12** | **21** |

These IDs appear nowhere else in the release (not in claims, field pages, or the source crosswalk) — they are pure broken references with no evidence of what source was intended.

### Fix (successor release CONTENT-RELEASE-1.3)

Per the integrity rules (never fabricate sources; never silently modify frozen content), a **versioned successor release** `CONTENT-RELEASE-1.3` was created. `CONTENT-RELEASE-1.2` is untouched. In 1.3:

- Removed all 21 dangling `source_id` references (9 in `taxonomy/topics.json`, 12 in `taxonomy/questions.json`).
- Topics/questions retain all other metadata (name, description, field, question_ids); they render gracefully without sources (the topic page already shows "No source is registered for this topic in the current release" when none apply).
- Added correction entry `CORR-0021` to `CORRECTION_HISTORY.jsonl` with full evidence, confidence, and decision.
- Wrote `VERSION.json` (1.3), `RELEASE_MANIFEST.json` (133 files with SHA-256 checksums, manifest written last and self-excluded), `MANIFEST_SELF_SHA256.txt`, and updated `README.md`.
- Updated the Site's derived data view (`Site/src/data/topics.json`, `questions.json`, `meta.json`) to track 1.3 and rebuilt the site (2,960 pages, 0 errors).

### Verification

- Post-fix integrity scan of `CONTENT-RELEASE-1.3`: **0 dangling topic→source references, 0 dangling question→source references, 0 dangling relation endpoints** (with the complete entity set including subfields/methods/technologies/processes/applications).
- No topic page in the built site references any of the six removed source IDs.
- Release checksums regenerated; `MANIFEST_SELF_SHA256.txt` records the manifest hash.

### Why source records were not added

No bibliographic metadata (title, authors, year, DOI, tier) exists for any of the six IDs. Inventing source records would violate the evidence and provenance policy. The honest, integrity-preserving action is to remove the dangling references and document the gap, which is what CORR-0021 records.

---

## C. Corrections NOT made (and why)

| Item | Reason |
|------|--------|
| Scientific corrections to field-page prose | None required: all 13 reviewed pages were scientifically correct and well-qualified. |
| Add source records for SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020 | No evidence exists; fabricating sources would violate provenance policy. Documented as removed in CORR-0021. |
| Add method/technology/process/application definitions (IS-008) | All 56 methods, 14 technologies, 10 processes, 9 applications lack definitions. No source-backed definitions available to add without fabrication. Documented as a documented enrichment gap for a future release (`REMAINING_LIMITATIONS.md`). |
| Modify CONTENT-RELEASE-1.2 | Prohibited: immutable. All corrections went into 1.3. |

---

## D. Before-and-after summary

| Defect | Before | After |
|--------|--------|-------|
| FLD-EN-07 / FLD-EN-08 math rendering | Giant KaTeX error box hid sections C–I; equations exposed as raw LaTeX | Equations render as KaTeX; full page visible |
| Dangling source refs (IS-003) | 21 references to 6 non-existent sources (broken integrity) | 0 dangling references; documented removal in CORR-0021 / release 1.3 |
| Relation integrity | — (already zero defects with complete entity set) | Confirmed zero defects |
