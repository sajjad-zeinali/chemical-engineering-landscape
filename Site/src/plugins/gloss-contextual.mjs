/**
 * Tier-3 contextual explanations for field documents (Iteration 55).
 *
 * Separate governed inventory (tier3_contextual_explanations.json):
 * explanations derived from exact passages in canonical field
 * documents, NOT canonical vocabulary definitions. Presentation is
 * visibly distinct (.ctx popovers are labelled "Contextual
 * explanation" with a link back to the source section) while reusing
 * the same matcher library, toggle script and accessibility
 * foundations as the canonical gloss plugin.
 *
 * Scoping is strict: an entry renders only inside the field document
 * named in its scope.fields, determined from the markdown file path.
 * If the file path is unavailable the entry does not render
 * (fail-safe). Status != approved entries never render.
 */
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { buildKeys, findMatches } from '../lib/glossMatch.mjs';

const DATA_DIR = join(dirname(fileURLToPath(import.meta.url)), '..', 'data');
const MAX_PER_PAGE = 3;

function loadApproved() {
  try {
    const pkg = JSON.parse(readFileSync(join(DATA_DIR, 'tier3_contextual_explanations.json'), 'utf-8'));
    return (pkg.entries || []).filter((e) => e.status === 'approved');
  } catch {
    return [];
  }
}

const APPROVED = loadApproved();

function classList(node) {
  const c = node.properties?.className;
  return Array.isArray(c) ? c : typeof c === 'string' ? String(c).split(/\s+/) : [];
}

function glossNode(matched, entry) {
  const gid = 'tg3-' + entry.id.toLowerCase();
  const sectionLetter = String(entry.source?.section || '').trim().charAt(0) || '?';
  return {
    type: 'element',
    tagName: 'span',
    properties: { className: ['term-gloss', 'ctx'] },
    children: [
      {
        type: 'element', tagName: 'button',
        properties: {
          type: 'button', className: ['term-gloss-btn', 'ctx-btn'],
          'aria-expanded': 'false', 'aria-describedby': gid, 'data-gloss': entry.id,
        },
        children: [{ type: 'text', value: matched }],
      },
      {
        type: 'element', tagName: 'span',
        properties: { className: ['term-gloss-pop', 'ctx-pop'], id: gid, role: 'note', hidden: true },
        children: [
          {
            type: 'element', tagName: 'span',
            properties: { className: ['term-gloss-kind'] },
            children: [{ type: 'text', value: `Contextual explanation · ${entry.source.document} §${sectionLetter}` }],
          },
          { type: 'text', value: entry.explanation + ' ' },
          {
            type: 'element', tagName: 'a',
            properties: { href: `../../fields/${entry.source.document}/#${entry.source.anchor}` },
            children: [{ type: 'text', value: 'Source context →' }],
          },
        ],
      },
    ],
  };
}

function splitTextNode(value, keys, state) {
  const matches = findMatches(value, keys, state);
  if (!matches.length) return null;
  const out = [];
  let last = 0;
  for (const m of matches) {
    if (m.start > last) out.push({ type: 'text', value: value.slice(last, m.start) });
    out.push(glossNode(m.matched, m.entry));
    last = m.end;
  }
  if (last < value.length) out.push({ type: 'text', value: value.slice(last) });
  return out;
}

const SKIP_TAGS = new Set(['a', 'code', 'pre', 'script', 'style', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'button', 'textarea', 'title']);

function walk(node, inSkip, keys, state) {
  if (!node || !Array.isArray(node.children)) return;
  const classes = node.type === 'element' ? classList(node) : [];
  const skip = inSkip
    || (node.type === 'element' && SKIP_TAGS.has(node.tagName))
    || classes.some((c) => String(c).startsWith('math-') || String(c).startsWith('katex'))
    || classes.includes('term-gloss');
  for (let i = 0; i < node.children.length; i++) {
    const child = node.children[i];
    if (skip) { walk(child, true, keys, state); continue; }
    if (child.type === 'text') {
      const parts = splitTextNode(child.value || '', keys, state);
      if (parts) {
        node.children.splice(i, 1, ...parts);
        i += parts.length - 1;
      }
      continue;
    }
    walk(child, false, keys, state);
  }
}

function fieldIdOf(file) {
  const carriers = [file?.path, ...(file?.history || [])];
  for (const c of carriers) {
    const m = /FLD-[A-Z]{2}-\d{2}/.exec(String(c || ''));
    if (m) return m[0];
  }
  return null;
}

export default function glossContextual() {
  return (tree, file) => {
    const fid = fieldIdOf(file);
    if (!fid || !APPROVED.length) return;
    const scoped = APPROVED.filter((e) => (e.scope?.fields || []).includes(fid));
    if (!scoped.length) return;
    const keys = buildKeys(scoped);
    walk(tree, false, keys, { seen: new Set(), count: 0, max: MAX_PER_PAGE });
  };
}
