# Mathematics Rendering Verification

**Project:** Chemical Engineering Research Landscape
**Files inspected:** `Site/src/plugins/normalize-math.mjs`, `Site/astro.config.mjs`, original source `Data/Releases/CONTENT-RELEASE-1.3/fields/FLD-EN-07.md` and `FLD-EN-08.md`, generated HTML `Site/dist/fields/FLD-EN-07/index.html` and `FLD-EN-08/index.html`
**Date:** 2026-12-17
**Verification method:** Side-by-side comparison of original Markdown math blocks vs. actual generated HTML; a fresh `astro build` was run to confirm the `Site/dist` output is produced by the current plugin (not a stale build); section-heading ID presence checked across both pages; all 67 field pages scanned for `<pre>` contamination and `katex-error` spans.

---

## 1. Original source math (from release 1.3 field documents)

### FLD-EN-07 — Water and Wastewater Engineering (source lines 39–54)

Block A (line 39, single-line `$$…$$`):
```
$$\mu = \mu_{\max}\frac{S}{K_s+S},\qquad r_s = \frac{\mu X}{Y}$$
```
Block B (line 45, single-line):
```
$$J = \frac{\Delta P}{\mu\,(R_m+R_f)}$$
```
Block C (lines 51–52, MULTI-LINE — opening `$$` and closing `$$` on separate lines — the IS-001 trigger):
```
$$\mathrm{H_2O_2 + h\nu \rightarrow 2\,\cdot OH},\qquad
\mathrm{S_2O_8^{2-} + e^-_{aq}/heat/UV \rightarrow SO_4^{\cdot-} + SO_4^{2-}}$$
```
Block D (line 54, single-line):
```
$$\cdot\mathrm{OH} + \text{organic} \rightarrow \text{intermediates} \rightarrow \mathrm{CO_2 + H_2O + salts}$$
```

### FLD-EN-08 — Solid Waste, Recycling and Circular Economy (source lines 37, 53–54)

Block A (line 37, single-line):
```
$$R = \frac{M_{\text{recycled}}}{M_{\text{generated}}}\times 100\%$$
```
Block B (lines 53–54, MULTI-LINE — the IS-002 trigger):
```
$$\mathrm{Fe^{2+} \xrightarrow{\text{microbes}} Fe^{3+}},\qquad
\mathrm{M^0 + Fe^{3+} \rightarrow M^{n+} + Fe^{2+}}$$
```

---

## 2. Actual generated HTML (fresh build with current plugin)

### FLD-EN-07 (Site/dist/fields/FLD-EN-07/index.html)

| Source block | Rendered? | HTML location | Status |
|---|---|---|---|
| Block A Monod (line 39) | Yes | `<p><span class="katex">…</span></p>` (MathML annotation `\mu = \mu_{\max}…`) | Correct |
| Block B membrane flux (line 45) | Yes | `<p><span class="katex">…</span></p>` (annotation `J = \frac{\Delta P}{…}`) | Correct |
| Block C multi-line AOP (lines 51–52) | PARTIAL — **first equation LOST** | Only `\mathrm{S_2O_8^{2-} + e^-… \rightarrow SO_4^{.-} + SO_4^{2-}}` renders, inside a `<pre>` | DEFECT |
| Block D OH radical chain (line 54) | **NOT rendered** (absent) | No KaTeX span for `·OH + organic → …` found | DEFECT |
| Sections 4 (Reuse), C–I | Trapped inside `<pre>` as raw text | `id="4-reuse…"`, `id="c-subfields…"`, `id="d-research…"`, `id="i-learning…"` all ABSENT as HTML elements | DEFECT |

The `<pre>` element (21,458 chars) starts with the persulfate KaTeX span and continues with raw text for sections 4, C, D, E, F, I (probes: "4. Reuse", "C. Subfields", "Cross-references", "Claim IDs used" all present inside the `<pre>`). The `<pre>` is never closed until the end of the document content, so the table-of-contents anchor links to sections C–I point to non-existent heading IDs.

### FLD-EN-08 (Site/dist/fields/FLD-EN-08/index.html)

| Source block | Rendered? | HTML location | Status |
|---|---|---|---|
| Block A recycling rate (line 37) | Yes | `<p><span class="katex">…</span></p>` (annotation `R = \frac{M_{recycled}}{…}`) | Correct |
| Block B multi-line bioleaching (lines 53–54) | PARTIAL — **first equation LOST** | Only `\mathrm{M^0 + Fe^{3+} \rightarrow M^{n+} + Fe^{2+}}` renders, inside a `<pre>` | DEFECT |
| Sections 5 (Thermal), C–I | Trapped inside `<pre>` as raw text | `id="5-thermal…"`, `id="c-subfields…"`, `id="d-research…"`, `id="i-learning…"` all ABSENT as HTML elements | DEFECT |

The `<pre>` element (12,470 chars) starts with the bioleaching KaTeX span and continues with raw text for sections 5, C, D, E, F, I.

### Regression check (all 67 field pages)

- `katex-error` spans: 0 on every page (including FLD-EN-07/08).
- `<pre>` containing KaTeX math (defective pattern): exactly 2 pages — FLD-EN-07 and FLD-EN-08. All other 65 field pages have only legitimate fenced-code-block `<pre>` tags (section E ` ```text ` schematics) and render correctly.
- Topic pages: 0 `<pre>` tags.

Conclusion: the defect is **isolated to FLD-EN-07 and FLD-EN-08** and is caused by the `normalize-math.mjs` plugin's handling of multi-line `$$…$$` blocks. It is NOT a stale build: a fresh `astro build` (2,960 pages, 0 errors) with the current plugin reproduces the identical broken output.

---

## 3. Comparison against Iteration 7 claims

| Iteration 7 claim | Actual finding | Verdict |
|---|---|---|
| "0 KaTeX errors site-wide (was 2 whole-page error boxes)" | True that `katex-error` count is 0, BUT the pages are still broken — content is now trapped in `<pre>` instead of an error box. The underlying defect (multi-line math breaks the page) is NOT resolved. | Misleading / NOT substantiated |
| "sections C–I of both pages now visible as formatted HTML" | FALSE. Sections C–I are trapped inside `<pre>` as raw text; their heading IDs do not exist as HTML elements. | NOT substantiated |
| "Equations render as KaTeX" | Partially. Only the second equation of each multi-line block renders; the first equation of each block (H₂O₂ photolysis on FLD-EN-07; Fe²⁺→Fe³⁺ on FLD-EN-08) is lost. | NOT substantiated |
| "No source Markdown files modified" | True — field Markdown is untouched (the fix is website-level only). | Substantiated |
| "Regressions on other math pages: PASS" | Substantiated — 65 other field pages render correctly. | Substantiated |

---

## 4. Plugin safety assessment

The plugin (`Site/src/plugins/normalize-math.mjs`) is registered before `rehype-katex` in `astro.config.mjs` (`rehypePlugins: [stripInlineCitations, normalizeMath, headingIds, rehypeKatex]`).

- It only transforms math elements whose text still contains `$$` (the garbled/merged multi-line case). Single-line, correctly formatted math (e.g. Monod, membrane flux, recycling rate) passes through unaffected.
- No temporary debugging code, deliberate page-specific exceptions, test artifacts, or obsolete implementations were found in the file. The implementation is self-contained and not page-specific.
- HOWEVER: the plugin's post-processing of the multi-line math element fails to (a) preserve the first equation of each two-equation block and (b) prevent the remainder of the document from being wrapped in `<pre>` as raw text. The origin of the `<pre>` wrapper was not fully isolated (it is not created by the plugin's own code or by `rehype-katex` for normal math), so a safe, minimal rewrite could not be confidently produced within this verification iteration.

Per the correction policy, because the exact root cause of the `<pre>` trapping could not be safely isolated and a rewrite risks breaking math rendering site-wide (2,960 pages), no code change was made. The defect is documented below and a successor fix is recommended.

---

## 5. Findings

| # | Severity | Affected file/page/record | Evidence | Consequence | Recommended next action |
|---|---|---|---|---|---|
| M-01 | Critical | `Site/src/plugins/normalize-math.mjs`; built `FLD-EN-07` and `FLD-EN-08` | Fresh `astro build`; HTML inspection; source Markdown comparison | First equation of each multi-line block lost; sections C–I (subfields, methods, technologies, applications, research questions, references) trapped in `<pre>` as raw text — invisible as formatted HTML; anchor navigation to C–I broken; users see broken/partial content on two field pages | Fix plugin; re-build; re-verify both pages (both equations render, sections C–I as HTML elements, zero `<pre>` prose contamination, zero `katex-error`) |
| M-02 | High | `Reports/PRODUCT_IMPROVEMENT_ITERATION_7/VALIDATION_REPORT.md`, `CONTENT_CORRECTIONS.md`, `ISSUE_REGISTER.md` | Claim "sections C–I now visible as formatted HTML" and "0 KaTeX errors = fixed" contradicted by actual build | Reports falsely state the headline fix is complete; users/stakeholders may rely on broken pages | Correct reports or publish an addendum; do not claim math fix is complete until re-verified |
| M-03 | Low | `RELEASE_CHANGELOG.md` (report-accuracy, cross-referenced in ITERATION_7_REPORT_ACCURACY.md) | See release verification R-02 | Documentation inaccuracy only; no data impact | Correct changelog wording |

**Mathematical rendering correctness verdict: `FAIL`** — the reported fix is not genuinely present in the production build for FLD-EN-07 and FLD-EN-08.
