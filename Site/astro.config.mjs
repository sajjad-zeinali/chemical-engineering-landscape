import { defineConfig } from 'astro/config';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import stripInlineCitations from './src/plugins/strip-inline-citations.mjs';
import linkifyIds from './src/plugins/linkify-ids.mjs';
import headingIds from './src/plugins/heading-ids.mjs';
import normalizeMath from './src/plugins/normalize-math.mjs';
import fixMultilineMath from './src/plugins/fix-multiline-math.mjs';
import glossTerms from './src/plugins/gloss-terms.mjs';
import glossContextual from './src/plugins/gloss-contextual.mjs';
import mermaidStatic from './src/plugins/mermaid-static.mjs';

export default defineConfig({
  output: 'static',
  // GitHub Pages project site for repository `chemical-engineering-landscape`
  // (Iteration 14: verified against the deployed site; canonical, sitemap and
  // robots URLs are derived from this value plus the base path below).
  site: 'https://sajjad-zeinali.github.io/chemical-engineering-landscape',
  base: '/chemical-engineering-landscape',
  markdown: {
    // fixMultilineMath runs after remark-math to repair the multi-line $$…$$
    // display-math blocks that remark-math v6 swallows at parse time.
    remarkPlugins: [remarkMath, fixMultilineMath],
    // Iteration 96 (I95-F02): mermaidStatic runs first so flowchart blocks
    // become static step visuals before ID linkification/gloss passes see
    // the diagram labels (the preserved source stays inside <details>).
    rehypePlugins: [mermaidStatic, stripInlineCitations, normalizeMath, linkifyIds, headingIds, rehypeKatex, glossTerms, glossContextual],
  },
  // Iteration 51: the Fields browse index lives at /taxonomy/ (its page
  // title is "Research fields"); /fields/ redirects there instead of
  // duplicating it. Domain pages live at /domains/<id>/.
  redirects: {
    '/fields/': '/chemical-engineering-landscape/taxonomy/',
  },
  build: { inlineStylesheets: 'auto' },
  vite: { build: { chunkSizeWarningLimit: 900 } },
});
