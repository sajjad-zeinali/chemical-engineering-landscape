/**
 * Repair multi-line `$$…$$` display-math blocks that `remark-math` v6 swallows.
 *
 * `remark-math` extends the micromark *parser*. Its `mathFlow` construct cannot
 * terminate a multi-line display-math block (a newline between the opening and
 * closing `$$`). It therefore stores only the first line in `node.meta` and
 * swallows the closing `$$`, every subsequent equation, and all following
 * document content (headings, tables, paragraphs, more math) into
 * `node.value`. `mdast-util-to-hast` then wraps that single node in
 * `<pre><code class="math-display">`, losing `meta` (the first equation fragment)
 * and trapping the rest of the page as raw text inside `<pre>`.
 *
 * This remark plugin runs *after* `remark-math`, when the mdast tree exists but
 * before `mdast-util-to-hast`. For each swallowed `math` node it:
 *   1. Re-reads the node's exact source range from the raw markdown.
 *   2. Splits that source on `$$` into display-math blocks and prose segments.
 *   3. Replaces the single swallowed node with one clean `math` node per block
 *      (full LaTeX preserved) plus properly parsed markdown blocks for the
 *      intervening prose (headings, tables, paragraphs, …).
 *
 * Because the LaTeX between `$$`…`$$` is re-extracted directly from the source,
 * no equation fragment is lost and no prose is mistaken for math. It is not
 * page-specific and preserves normal single-line math, inline math, fenced code
 * blocks, and all other Markdown.
 */
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkMath from 'remark-math';

// Sub-parser for the prose segments that sit between recovered math blocks.
// remark-math is included so inline `$…$` math inside prose still parses.
// Segments contain no `$$` (they were split out), so multi-line swallowing
// cannot recur here.
const subParser = unified().use(remarkParse).use(remarkMath);

function splitByDollar(text) {
  const parts = [];
  let i = 0;
  while (i < text.length) {
    const open = text.indexOf('$$', i);
    if (open === -1) {
      if (i < text.length) parts.push({ kind: 'text', value: text.slice(i) });
      break;
    }
    if (open > i) parts.push({ kind: 'text', value: text.slice(i, open) });
    const close = text.indexOf('$$', open + 2);
    if (close === -1) {
      parts.push({ kind: 'text', value: text.slice(open) });
      break;
    }
    parts.push({ kind: 'math', value: text.slice(open + 2, close) });
    i = close + 2;
  }
  return parts;
}

function makeMathNode(latex) {
  const code = {
    type: 'element',
    tagName: 'code',
    properties: { className: ['language-math', 'math-display'] },
    children: [{ type: 'text', value: latex }]
  };
  return {
    type: 'math',
    meta: null,
    value: latex,
    position: undefined,
    data: {
      hName: 'pre',
      hChildren: [code]
    }
  };
}

function rebuild(source) {
  const replacements = [];
  for (const part of splitByDollar(source)) {
    if (!part.value) continue;
    if (part.kind === 'math') {
      replacements.push(makeMathNode(part.value));
    } else {
      // Re-parse the prose segment as real Markdown blocks (headings, tables,
      // paragraphs, …) so they become proper HTML elements, not literal text.
      const sub = subParser.parse(part.value);
      for (const child of sub.children) {
        if (child.type === 'text' && !child.value.trim()) continue;
        replacements.push(child);
      }
    }
  }
  return replacements;
}

export default function fixMultilineMath() {
  return (tree, file) => {
    const raw = file.data?.raw ?? file.toString();
    function walk(node, index, parent) {
      if (
        node.type === 'math' &&
        parent &&
        Array.isArray(parent.children) &&
        node.position &&
        ((node.value || '').includes('$$') || (node.meta || '').includes('$$'))
      ) {
        const start = node.position.start.offset;
        const end = node.position.end.offset;
        const source = raw.slice(start, end);
        const replacements = rebuild(source);
        if (replacements.length) {
          parent.children.splice(index, 1, ...replacements);
        }
        return; // do not recurse into replaced nodes
      }
      if (Array.isArray(node.children)) {
        for (let i = 0; i < node.children.length; i++) {
          walk(node.children[i], i, node);
        }
      }
    }
    walk(tree, null, null);
  };
}
