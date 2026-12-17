# Root Cause Analysis — Multi-line Mathematics Rendering

**Project:** Chemical Engineering Research Landscape
**Files analyzed:** `Site/src/plugins/normalize-math.mjs`, `Site/astro.config.mjs`, `Site/src/plugins/remark-math` (v6, node_modules), `mdast-util-math` (v3, node_modules), `micromark-extension-math` (v3, node_modules), `mdast-util-to-hast` (v13, node_modules)
**Date:** 2026-12-17
**Method:** AST-level inspection. A small Markdown fixture containing a normal paragraph, a multi-line `$$…$$` block, a heading, a table, another display-math block, and a following paragraph was processed through `remark-parse` + `remark-math`, then `mdast-util-to-hast`, with the hast tree dumped at each pipeline stage. Confirmed against the actual `Site/dist/` build output for FLD-EN-07 and FLD-EN-08.

---

## 1. The defect (as observed in the build)

On both FLD-EN-07 and FLD-EN-08, a multi-line `$$…$$` block (opening `$$` and closing `$$` on separate lines) caused:

- The **first equation of the block to be lost** (H₂O₂ photolysis on FLD-EN-07; Fe²⁺→Fe³⁺ on FLD-EN-08).
- **All content after the block** (sections 4/5 through I: subfields, methods, technologies, applications, research questions, references, cross-references) to be trapped inside one `<pre>` element as raw text.
- Heading IDs for those sections to be absent, breaking table-of-contents anchor navigation.
- `0 katex-error` spans despite the structural failure (the `katex-error` metric masks the `<pre>` trapping).

## 2. Processing pipeline

Astro's markdown pipeline (per `Site/astro.config.mjs`):

```
remarkPlugins:  [remarkMath, fixMultilineMath]   (fixMultilineMath added in 7.2)
rehypePlugins:  [stripInlineCitations, normalizeMath, headingIds, rehypeKatex]
```

Between remark and rehype, Astro converts mdast → hast via `mdast-util-to-hast`.

## 3. Where the defect originates

**The defect originates at Markdown parse time, in `remark-math` v6 / `micromark-extension-math` v3 — not in `rehype-katex` and not in the Iteration 7 `normalize-math` rehype plugin.**

`remark-math` does not merely transform the mdast tree; it extends the micromark parser:
- `micromarkExtensions.push(math(settings))` — changes how `$$…$$` is tokenized during `remark-parse`.
- `fromMarkdownExtensions.push(mathFromMarkdown())` — builds mdast `math`/`inlineMath` nodes from those tokens.

By the time any remark plugin transformer runs, the parse is already complete and the damage is done.

### Evidence: mdast after `remark-parse` + `remark-math`

For a fixture block:

```markdown
$$\mathrm{Fe^{2+} \rightarrow Fe^{3+}},
\qquad
\mathrm{M^0 + Fe^{3+} \rightarrow M^{n+} + Fe^{2+}}$$
```

the resulting `math` mdast node is:

```
math: { type: "math",
  meta: "mathrm{Fe^{2+} ",
  value: "ightarrow Fe^{3+}},\nqquad\nmathrm{M^0 + Fe^{3+} \rightarrow M^{n+} + Fe^{2+}}$$\n\n## A Heading After Math\n\n…table…\n\n$$x = y + z$$\n\nFinal paragraph." }
```

`remark-math`'s `mathFlowMeta` captures only the first line (`\mathrm{Fe^{2+} `) as `meta`. `mathFlowValue` does **not** terminate at the closing `$$`; it swallows the closing `$$`, the second equation, and all subsequent document content (heading, table, next math block, final paragraph) into `value`.

Two consequences:
1. **First equation fragment lost:** `node.meta` (`\mathrm{Fe^{2+} `) is not carried into the hast output — only `node.value` becomes the `<code>` text. So `\mathrm{Fe^{2+} ` (the start of the first equation) disappears.
2. **Document swallowed:** `node.value` contains the rest of the page, so the whole remainder is bound up with the math.

## 4. Why the hast conversion worsens it

`mdast-util-to-hast` renders a `math` node (which has `data.hName = 'pre'` and `data.hChildren = [<code>...]`) as:

```html
<pre><code class="language-math math-display">[node.value text]</code></pre>
```

So the swallowed content lands inside `<pre><code class="math-display">`, and because `value` holds everything after the first newline, the `<pre>`/`<code>` continues into the swallowed prose. The result is exactly the observed defect: math plus raw markdown prose inside `<pre>`.

## 5. Why the Iteration 7 rehype plugin could not fix it

`Site/src/plugins/normalize-math.mjs` runs at the **rehype (hast)** level, after `mdast-util-to-hast`. By then:

- `node.meta` (the first equation fragment) is already gone — unrecoverable from hast.
- The hast tree already has one `<pre><code>` node containing math + swallowed prose as flattened text.

The plugin splits that flattened text on `$$`, but:
- it cannot restore the lost `meta` fragment;
- prose between `$$` delimiters (headings, tables) gets classified as `math` by `splitByDollar` and wrapped in `<span class="math-display">` instead of proper HTML elements;
- the `<pre>` trapping remains.

A downstream string transformation cannot reconstruct document structure that the parser already destroyed. The repair must occur at the **mdast level**, before `mdast-util-to-hast`, where `meta`, `value`, and `position` are intact.

## 6. Root cause statement

**Root cause:** `remark-math` v6's `micromark-extension-math` `mathFlow` construct cannot recognize the closing `$$` of a multi-line display-math block (newline between delimiters). It swallows the remainder of the document into a single `math` node, loses `meta` at hast conversion, and `mdast-util-to-hast` wraps it in `<pre><code class="math-display">`. This is a parser-level defect in the remark-math/micromark stack, fixed by repairing the swallowed mdast nodes after `remark-math` parses.
