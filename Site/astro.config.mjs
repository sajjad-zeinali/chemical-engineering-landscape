import { defineConfig } from 'astro/config';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import stripInlineCitations from './src/plugins/strip-inline-citations.mjs';
import headingIds from './src/plugins/heading-ids.mjs';
import normalizeMath from './src/plugins/normalize-math.mjs';
import fixMultilineMath from './src/plugins/fix-multiline-math.mjs';

export default defineConfig({
  output: 'static',
  // GitHub Pages project site for repository `chemical-engineering-landscape`.
  // TODO(owner): replace `github-owner` below with your GitHub username/org login.
  // (Placeholder host is syntactically valid so local builds pass; it must be
  // replaced before the first Pages deployment — canonical URLs depend on it.)
  site: 'https://sajjad-zeinali.github.io/chemical-engineering-landscape',
  base: '/chemical-engineering-landscape',
  markdown: {
    // fixMultilineMath runs after remark-math to repair the multi-line $$…$$
    // display-math blocks that remark-math v6 swallows at parse time.
    remarkPlugins: [remarkMath, fixMultilineMath],
    rehypePlugins: [stripInlineCitations, normalizeMath, headingIds, rehypeKatex],
  },
  build: { inlineStylesheets: 'auto' },
  vite: { build: { chunkSizeWarningLimit: 900 } },
});
