/**
 * Contextual terminology glosses for markdown documents (Iteration 53).
 *
 * Approved entries come from the builder-derived data file
 * `term_glosses.json` (canonical vocabulary definitions passing the
 * quality gate; scope-phrase and limitation-only records publish no
 * gloss). For each approved term, the FIRST occurrence in document
 * prose is wrapped in a button + expandable note carrying the
 * recorded definition and a link to the full vocabulary record.
 *
 * Guardrails:
 * - first occurrence per term per page; at most MAX_PER_PAGE glosses;
 * - never inside links, code, pre/script/style, headings, math
 *   (KaTeX output), or an existing gloss;
 * - all-caps acronym keys match case-sensitively; other keys
 *   case-insensitively, always on word boundaries;
 * - hrefs are relative to the two-level document URL depth
 *   (/fields/<id>/, /guides/<slug>/), mirroring linkify-ids.mjs;
 * - presentation only: no document wording is changed, only wrapped.
 *
 * Behaviour (toggle/Escape/outside-click) lives in
 * Site/src/scripts/term-gloss.ts; popovers are `hidden` until opened,
 * so gloss text is not default-visible content.
 */
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { buildKeys, findMatches } from '../lib/glossMatch.mjs';

const DATA_DIR = join(dirname(fileURLToPath(import.meta.url)), '..', 'data');
const MAX_PER_PAGE = 8;

function loadEntries() {
  try {
    const pkg = JSON.parse(readFileSync(join(DATA_DIR, 'term_glosses.json'), 'utf-8'));
    return Array.isArray(pkg.entries) ? pkg.entries : [];
  } catch {
    return [];
  }
}

const ENTRIES = loadEntries();
// Shared matcher (lib/glossMatch.mjs) — also used by the template
// component, so markdown and template surfaces cannot drift.
const KEYS = buildKeys(ENTRIES);

function classList(node) {
  const c = node.properties?.className;
  return Array.isArray(c) ? c : typeof c === 'string' ? String(c).split(/\s+/) : [];
}



function glossNode(matched, entry) {
  const gid = 'tg-' + entry.id.toLowerCase();
  return {
    type: 'element',
    tagName: 'span',
    properties: { className: ['term-gloss'] },
    children: [
      {
        type: 'element', tagName: 'button',
        properties: {
          type: 'button', className: ['term-gloss-btn'],
          'aria-expanded': 'false', 'aria-describedby': gid, 'data-gloss': entry.id,
        },
        children: [{ type: 'text', value: matched }],
      },
      {
        type: 'element', tagName: 'span',
        properties: { className: ['term-gloss-pop'], id: gid, role: 'note', hidden: true },
        children: [
          { type: 'text', value: entry.gloss + ' ' },
          {
            type: 'element', tagName: 'a',
            properties: { href: '../../' + entry.href },
            children: [{ type: 'text', value: 'Full record →' }],
          },
        ],
      },
    ],
  };
}

function splitTextNode(value, state) {
  const matches = findMatches(value, KEYS, state);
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

function walk(node, inSkip, state) {
  if (!node || !Array.isArray(node.children)) return;
  const classes = node.type === 'element' ? classList(node) : [];
  const skip = inSkip
    || (node.type === 'element' && SKIP_TAGS.has(node.tagName))
    || classes.some((c) => String(c).startsWith('math-') || String(c).startsWith('katex'))
    || classes.includes('term-gloss');
  for (let i = 0; i < node.children.length; i++) {
    const child = node.children[i];
    if (skip) { walk(child, true, state); continue; }
    if (child.type === 'text') {
      const parts = splitTextNode(child.value || '', state);
      if (parts) {
        node.children.splice(i, 1, ...parts);
        i += parts.length - 1;
      }
      continue;
    }
    walk(child, false, state);
  }
}

export default function glossTerms() {
  return (tree) => {
    if (!KEYS.length) return;
    walk(tree, false, { seen: new Set(), count: 0, max: MAX_PER_PAGE });
  };
}
