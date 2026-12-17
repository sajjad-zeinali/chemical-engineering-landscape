# Implementation Report — Iteration 7.2

**Project:** Chemical Engineering Research Landscape
**Files changed:**
- `Site/src/plugins/fix-multiline-math.mjs` (new)
- `Site/astro.config.mjs` (modified: added `fixMultilineMath` to `remarkPlugins`)

**Date:** 2026-12-17
**No source Markdown, content-release, or protected-data files were modified.**

---

## 1. Design decision

The root cause (see `ROOT_CAUSE_ANALYSIS.md`) is at the **mdast level**, after `remark-math` parses but before `mdast-util-to-hast` converts. A downstream rehype plugin cannot restore the lost `meta` fragment or reconstruct document structure. The fix is therefore a **remark plugin** that runs after `remark-math` and repairs swallowed `math` nodes before hast conversion.

Alternatives considered and rejected:
- Pre-processing the raw Markdown string to collapse newlines inside `$$…$$`: not feasible, because remark plugins run after `remark-parse` has already tokenized the math; there is no clean hook to alter the raw string before parsing in Astro's markdown pipeline.
- Removing `normalize-math.mjs`: rejected — it still usefully normalizes whitespace in math text (e.g. collapsing newlines inside recovered multi-line LaTeX to spaces for KaTeX) and is harmless; removing it adds risk without benefit.
- Replacing `remark-math` or upgrading dependencies: out of scope (no new dependencies permitted).

---

## 2. New file: `Site/src/plugins/fix-multiline-math.mjs`

A remark plugin (default export returns `(tree, file) => {}`) that:

1. Reads the raw Markdown (`file.data.raw ?? file.toString()`).
2. Walks the mdast tree. For each `math` node whose `value` or `meta` contains `$$` (i.e. a swallowed multi-line block):
   - Re-reads the node's exact source range from the raw Markdown via `node.position.start.offset` / `node.position.end.offset`.
   - Splits that source on `$$` into display-math blocks and intervening prose segments.
   - Replaces the single swallowed node with:
     - one clean `math` node per `$$…$$` block, with `value` = the LaTeX re-extracted directly from source (so no equation fragment — including the previously-lost first fragment — is lost) and `data = { hName: 'pre', hChildren: [<code class="language-math math-display">latex</code>] }` (matching `remark-math`'s own hast structure);
     - properly re-parsed Markdown blocks (headings, tables, paragraphs, lists) for the prose between blocks, via a sub-parser (`remark-parse` + `remark-math`), so they become real HTML elements rather than literal text.
3. Is not page-specific; preserves normal single-line math, inline math, fenced code blocks, and all other Markdown. Uses AST transformation — no brittle string replacements on generated HTML, no `<pre>` removal, no mathematical content discarded or rewritten.

## 3. Modified file: `Site/astro.config.mjs`

Added `fixMultilineMath` to `remarkPlugins`, **after** `remark-math`:

```js
import normalizeMath from './src/plugins/normalize-math.mjs';
import fixMultilineMath from './src/plugins/fix-multiline-math.mjs';
...
markdown: {
  remarkPlugins: [remarkMath, fixMultilineMath],
  rehypePlugins: [stripInlineCitations, normalizeMath, headingIds, rehypeKatex],
},
```

`normalize-math.mjs`, `strip-inline-citations.mjs`, `heading-ids.mjs`, and `rehypeKatex` are unchanged in the rehype pipeline.

## 4. No content-release changes

- `CONTENT-RELEASE-1.2` untouched (immutable).
- `CONTENT-RELEASE-1.3` unchanged (remains authoritative release).
- `Data/Releases/CONTENT-RELEASE-1.3/fields/FLD-EN-07.md` and `FLD-EN-08.md` unmodified — the fix is website-level rendering only.
- No source records fabricated; no canonical IDs altered.

## 5. Verification of the implementation itself

The plugin was validated on an isolated fixture before the production build (see `MATHEMATICS_RENDERING_VERIFICATION.md`): a multi-line `$$…$$` block followed by a heading, table, another math block, and a paragraph was split into correct `math` nodes and parsed Markdown blocks, with both equations preserved and all structure intact.
