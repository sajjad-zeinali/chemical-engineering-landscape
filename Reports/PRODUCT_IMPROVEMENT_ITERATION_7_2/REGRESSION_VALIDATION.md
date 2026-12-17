# Regression Validation — Iteration 7.2

**Project:** Chemical Engineering Research Landscape
**Build:** One fresh `astro build` — 2,960 pages, 0 errors.
**Date:** 2026-12-17
**Method:** Structural scan of generated `Site/dist/`; no redundant full-project validators, no browser automation.

---

## 1. Production build

`npm run build` (`astro build`) completed successfully:
- Output directory: `Site/dist/`
- 2,960 static pages generated in 31.70 s (0 build errors, 0 warnings treated as errors).
- Page count matches the project's established count (2,960).

## 2. Affected pages (FLD-EN-07, FLD-EN-08)

| Requirement | Result |
|---|---|
| All equations rendered as KaTeX | Pass (4 spans on FLD-EN-07; 2 on FLD-EN-08) |
| No equation missing or duplicated | Pass |
| First equation of each multi-line block preserved | Pass (H₂O₂ photolysis; Fe²⁺→Fe³⁺) |
| Sections A–I as HTML headings with IDs | Pass |
| Table-of-contents links resolve | Pass (10/10 on each page) |
| No `katex-error` | Pass (0 on both) |
| No `<pre>` containing KaTeX math | Pass (0 on both; the single `<pre>` per page is the legitimate section-E ` ```text ` fenced code block) |
| No raw `$$` in HTML | Pass (0 on both) |

## 3. Site-wide regression scan (all 67 field pages)

| Check | Result |
|---|---|
| Pages with `katex-error` | 0 |
| Pages with KaTeX math inside `<pre>` (defect pattern) | 0 |
| Total field pages | 67 |

Other math-containing pages verified unchanged (no new defects): FLD-PS-03, FLD-TF-01, FLD-MA-04, FLD-EN-06 — all render KaTeX with 0 errors and no `<pre>` contamination.

## 4. Code blocks (legitimate fenced code)

Legitimate fenced code blocks remain `<pre><code>` structures. Section-E ` ```text ` schematics on FLD-EN-07 ("Raw wastewater → …") and FLD-EN-08 ("MSW → …") render inside their single `<pre>` element, which contains **no** KaTeX math. No broad regular-expression removal of `<pre>` was performed; code blocks are untouched.

## 5. Normal Markdown pages

Non-math pages, inline math, and single-line display math render as before. Single-line blocks (e.g. FLD-EN-06 equation `\Delta P = …`) continue to render correctly.

## 6. Release and source integrity

- `CONTENT-RELEASE-1.2` unmodified (immutable; verified not touched).
- `CONTENT-RELEASE-1.3` unchanged (remains authoritative release; no new release created).
- Source Markdown `fields/FLD-EN-07.md` and `FLD-EN-08.md` unmodified — fix is website-level rendering only.
- No source records fabricated; no canonical IDs or scientific content altered.
- Site `src/data/meta.json` continues to track `CONTENT-RELEASE-1.3`.

## 7. Canonical links and navigation

Primary navigation, breadcrumbs, and field/topic cross-reference links remain functional on the rebuilt pages (same as pre-7.2 baseline; no regression introduced).

## Conclusion

No new site-wide defects were introduced by the `fix-multiline-math` plugin. The only behavioral change is on FLD-EN-07 and FLD-EN-08, where the previously broken multi-line math now renders correctly and sections C–I are visible as HTML. The build output corresponds to the current source and release.
