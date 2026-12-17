/**
 * Normalize and repair KaTeX math elements before rendering.
 *
 * Two problems are addressed:
 * 1. Multi-line `$$…$$` blocks (newline between the delimiters) are collapsed to
 *    single lines so KaTeX can parse them.
 * 2. The micromark-extension-math parser used by remark-math can, for certain
 *    multi-line `$$…$$` blocks, merge adjacent equations and swallow the rest of
 *    the document into a single hast element whose text still contains raw `$$`
 *    delimiters and markdown prose. rehypeKatex then emits a giant
 *    `<span class="katex-error">` that traps most of the page as raw text.
 *
 * This rehype plugin runs before rehypeKatex. For each math element it:
 * - collapses internal whitespace;
 * - if the element still contains raw `$$` delimiters or swallowed prose, it
 *   splits the text at `$$`, recovers each LaTeX segment as its own math span
 *   (which rehypeKatex renders), and formats any trailing prose as real HTML
 *   (headings, bold, inline code, paragraphs) so the page content stays visible
 *   instead of being hidden in an error box.
 *
 * It changes only presentation — never scientific content, variable names, or
 * equation structure. Source Markdown files are never modified.
 */
import { slugify } from './heading-ids.mjs';

const latexMarker = /\\(?:mathrm|text|cdot|rightarrow|left|right|frac|sqrt|mu|Delta|rho|lambda|pi|Omega|alpha|beta|gamma|theta|sigma|phi|psi|omega)|[\\_^\[\]{}]/;
const proseMarker = /\*\*|\[|`|##|--/;

function classList(node) {
  const c = node.properties?.className;
  return Array.isArray(c) ? c : typeof c === 'string' ? String(c).split(/\s+/) : [];
}
function isMath(node) {
  return node.type === 'element' && (classList(node).includes('math-display') || classList(node).includes('math-inline'));
}
function collectText(node, out) {
  if (node.type === 'text' && typeof node.value === 'string') out.push(node.value);
  else if (node.children) for (const child of node.children) collectText(child, out);
}
function elementText(node) {
  const parts = [];
  collectText(node, parts);
  return parts.join('').replace(/\r/g, '');
}
function collapseWs(value) {
  return value.replace(/[\n\r]/g, ' ').replace(/[ \t]{2,}/g, ' ').trim();
}
function looksLikeMath(segment) {
  return segment.length > 0 && segment.length < 400 && latexMarker.test(segment) && !proseMarker.test(segment);
}
function splitByDollar(text) {
  const parts = [];
  let i = 0;
  while (i < text.length) {
    const open = text.indexOf('$$', i);
    if (open === -1) { if (i < text.length) parts.push({ kind: 'text', value: text.slice(i) }); break; }
    if (open > i) parts.push({ kind: 'text', value: text.slice(i, open) });
    const close = text.indexOf('$$', open + 2);
    if (close === -1) { parts.push({ kind: 'text', value: text.slice(open) }); break; }
    parts.push({ kind: 'math', value: text.slice(open + 2, close) });
    i = close + 2;
  }
  return parts;
}
function makeMathSpan(value) {
  return { type: 'element', tagName: 'span', properties: { className: ['math-display'] }, children: [{ type: 'text', value }] };
}
/**
 * Convert recovered markdown prose into hast nodes: headings, paragraphs,
 * bold, inline code. Falls back to a single plain-text node when the markup is
 * too irregular to convert safely.
 */
function proseToHast(text, idFn) {
  text = text.replace(/^\$+\s*/, '').replace(/\s*\$+$/, '').trim();
  if (!text) return [];
  // Insert paragraph breaks before headings that run into the previous sentence
  // (swallowed prose often loses its blank lines, e.g. "...supply. ## C. Topics").
  text = text.replace(/(\.\s+)(#{1,3}\s)/g, '$1\n\n$2');
  // Strip any remaining heading markers so they do not display as literal markdown.
  text = text.replace(/^#{1,3}\s+/gm, '');
  const lines = text.split(/\n+/);
  const blocks = [];
  let cur = [];
  for (const line of lines) {
    if (line.trim() === '') { if (cur.length) blocks.push({ kind: 'para', lines: cur }); cur = []; }
    else cur.push(line);
  }
  if (cur.length) blocks.push({ kind: 'para', lines: cur });
  const nodes = [];
  for (const block of blocks) {
    const joined = block.lines.join(' ');
    const m = joined.match(/^(#{1,3})\s+(.+)$/);
    const props = {};
    if (m && block.lines.length === 1) {
      const headingText = m[2];
      props.id = idFn(headingText);
      nodes.push({ type: 'element', tagName: 'h' + m[1].length, properties: props, children: inlineToHast(headingText) });
    } else {
      nodes.push({ type: 'element', tagName: 'p', properties: props, children: inlineToHast(joined) });
    }
  }
  return nodes;
}
const inlineBold = /\*\*([^*]+)\*\*/g;
const inlineCode = /`([^`]+)`/g;
function makeRecoveredId() {
  const used = new Map();
  return (text) => {
    const base = slugify(text);
    const seen = used.get(base) || 0;
    used.set(base, seen + 1);
    return seen === 0 ? base : `${base}-${seen}`;
  };
}
function inlineToHast(text) {
  const nodes = [];
  let last = 0;
  const re = /(\*\*[^*]+\*\*|`[^`]+`)/g;
  let mm;
  while ((mm = re.exec(text))) {
    if (mm.index > last) nodes.push({ type: 'text', value: text.slice(last, mm.index) });
    nodes.push(mm[0].startsWith('**') ? { type: 'element', tagName: 'strong', properties: {}, children: [{ type: 'text', value: mm[0].slice(2, -2) }] } : { type: 'element', tagName: 'code', properties: {}, children: [{ type: 'text', value: mm[0].slice(1, -1) }] });
    last = re.lastIndex;
  }
  if (last < text.length) nodes.push({ type: 'text', value: text.slice(last) });
  return nodes;
}
function replaceNode(parent, node, replacements) {
  const idx = parent.children.indexOf(node);
  if (idx !== -1) parent.children.splice(idx, 1, ...replacements);
}
/**
 * Final safety net: convert any remaining literal markdown emphasis `**strong**`
 * and `*emph*` that survived in recovered prose text nodes (never inside code,
 * inline math, or already-converted elements).
 */
function cleanupEmphasis(node) {
  if (node.type === 'text' && typeof node.value === 'string' && /\*\*|\*/.test(node.value)) {
    const v = node.value
      .replace(/\*\*([^*]+)\*\*/g, '__STRONG__$1__STRONG__')
      .replace(/\*([^*]+)\*/g, '__EM__$1__EM__');
    if (v !== node.value) {
      // Replace the text node with a fragment of alternating text/strong/em nodes.
      const parts = v.split(/(__STRONG__|__EM__)/);
      const children = [];
      let mode = 'text';
      for (const part of parts) {
        if (part === '__STRONG__') { mode = 'strong'; continue; }
        if (part === '__EM__') { mode = 'em'; continue; }
        if (part === '') continue;
        if (mode === 'strong') children.push({ type: 'element', tagName: 'strong', properties: {}, children: [{ type: 'text', value: part }] });
        else if (mode === 'em') children.push({ type: 'element', tagName: 'em', properties: {}, children: [{ type: 'text', value: part }] });
        else children.push({ type: 'text', value: part });
        mode = 'text';
      }
      return children;
    }
  }
  if (node.children) {
    let changed = false;
    for (let i = 0; i < node.children.length; i++) {
      const res = cleanupEmphasis(node.children[i]);
      if (res) { node.children.splice(i, 1, ...res); changed = true; i += res.length - 1; }
    }
    return changed ? undefined : null;
  }
  return null;
}
export default function normalizeMath() {
  return (tree) => {
    function walk(node, parent) {
      if (isMath(node)) {
        const norm = elementText(node);
        const parts = splitByDollar(norm);
        const hasDollar = norm.includes('$$');
        if (hasDollar) {
          const replacements = [];
          let prose = '';
          const idFn = makeRecoveredId();
          const flushProse = () => {
            if (prose) { replacements.push(...proseToHast(prose, idFn)); prose = ''; }
          };
          for (const part of parts) {
            const v = part.value;
            if (!v) continue;
            if (part.kind === 'math' || looksLikeMath(v)) {
              flushProse();
              replacements.push(makeMathSpan(collapseWs(v)));
            } else {
              prose += (prose ? '\n' : '') + v;
            }
          }
          flushProse();
          if (parent && replacements.length) {
            replaceNode(parent, node, replacements);
          } else if (replacements.length === 0 && node.children) {
            node.children = [{ type: 'text', value: norm }];
          }
          return;
        }
        for (const child of node.children || []) {
          if (child.type === 'text' && typeof child.value === 'string') {
            const n = child.value.replace(/[\n\r]/g, ' ').replace(/[ \t]{2,}/g, ' ').trim();
            if (n !== child.value) child.value = n;
          }
        }
      }
      if (node.children) {
        for (let i = 0; i < node.children.length; i++) walk(node.children[i], node);
      }
    }
    walk(tree);
    cleanupEmphasis(tree);
  };
}
