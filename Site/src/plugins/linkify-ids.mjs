/**
 * Cross-reference linkification for field documents (Iteration 15).
 *
 * Release field documents refer to sibling records by ID in three ways:
 * inline code chips (`FLD-RE-01`), plain text (TOP-PS-20 …), and ranges
 * (`QST-TF-01`–`QST-TF-05`). None of these rendered as links, so readers
 * could not follow a prerequisite or sibling reference without copying the
 * ID into Search. This rehype plugin turns validated IDs into links:
 *
 * - only IDs that exist in the generated website data are linked;
 * - bracketed citation markers are handled earlier by
 *   strip-inline-citations (they remain collected in the references panel);
 * - shorthand forms such as `FLD-SE-06/07` or `MTH-006/007` are left as
 *   text rather than guessed at;
 * - hrefs are relative to the field-page URL depth
 *   (`/fields/FLD-X/`), so they resolve correctly under any base path.
 *
 * Presentation only: no document text is changed, only wrapped in <a>.
 */
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const DATA_DIR = join(dirname(fileURLToPath(import.meta.url)), '..', 'data');

function loadIds(file, pick) {
  try {
    const rows = JSON.parse(readFileSync(join(DATA_DIR, file), 'utf-8'));
    return new Set(pick(rows));
  } catch {
    return new Set();
  }
}

const VALID = {
  FLD: loadIds('fields.json', (r) => r.map((x) => x.id)),
  TOP: loadIds('topics.json', (r) => r.map((x) => x.id)),
  QST: loadIds('questions.json', (r) => r.map((x) => x.id)),
  SUB: loadIds('fields.json', (r) => (r || []).flatMap((f) => (f.indicative_subfields || []).map((s) => s.id))),
  MTH: loadIds('vocab.json', (r) => (r.methods || []).map((x) => x.id)),
  TEC: loadIds('vocab.json', (r) => (r.technologies || []).map((x) => x.id)),
  // Iteration 79 (I78-F02): industrial processes anchor on /processes/.
  PRC: loadIds('vocab.json', (r) => (r.processes || []).map((x) => x.id)),
  SRC: loadIds('sources.json', (r) => r.map((x) => x.id)),
  CLM: loadIds('claims.json', (r) => r.map((x) => x.id)),
};

// Iteration 152/153 (F-09): migrated subfields (builder-generated registry:
// consolidated + retired) link to their parent field's Section C anchor
// instead of the retired subfield route. Fail-safe: missing registry =
// previous routing.
function loadMigration() {
  try {
    const pkg = JSON.parse(readFileSync(join(DATA_DIR, 'subfield_migration.json'), 'utf-8'));
    return new Set(pkg.migrated || [...(pkg.consolidated || []), ...(pkg.retired || [])]);
  } catch { return new Set(); }
}
const CONSOLIDATED_SUBS = loadMigration();
const SUB_PARENT = new Map();
try {
  for (const f of JSON.parse(readFileSync(join(DATA_DIR, 'fields.json'), 'utf-8'))) {
    for (const s of (f.indicative_subfields || [])) SUB_PARENT.set(s.id, f.id);
  }
} catch { /* keep empty; consolidated routing then falls back to subfield pages */ }

const ROUTES = {
  FLD: (id) => `../${id}/`,
  TOP: (id) => `../../topics/${id}/`,
  QST: (id) => `../../questions/${id}/`,
  SUB: (id) => (CONSOLIDATED_SUBS.has(id) && SUB_PARENT.has(id)
    ? `../${SUB_PARENT.get(id)}/#c-subfields-and-research-topics`
    : `../../subfields/${id}/`),
  MTH: (id) => `../../methods/${id}/`,
  TEC: (id) => `../../technologies/${id}/`,
  PRC: (id) => `../../processes/#${id}`,
  SRC: (id) => `../../sources/${id}/`,
  CLM: (id) => `../../claims/${id}/`,
};

const ID_RE = /\b(FLD|TOP|QST|SUB|MTH|TEC|SRC|CLM|PRC)-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*/g;
const EXACT_CODE_RE = /^(FLD|TOP|QST|SUB|MTH|TEC|SRC|CLM|PRC)-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*$/;

function linkFor(id) {
  const prefix = id.split('-')[0];
  const route = ROUTES[prefix];
  return route && VALID[prefix]?.has(id) ? route(id) : null;
}

function classList(node) {
  const c = node.properties?.className;
  return Array.isArray(c) ? c : typeof c === 'string' ? String(c).split(/\s+/) : [];
}

function textOf(node) {
  if (node.type === 'text') return node.value || '';
  return (node.children || []).map(textOf).join('');
}

function linkNode(id, href, asCode) {
  const inner = asCode
    ? { type: 'element', tagName: 'code', properties: {}, children: [{ type: 'text', value: id }] }
    : { type: 'text', value: id };
  return {
    type: 'element',
    tagName: 'a',
    properties: { href, className: ['xref-id'] },
    children: [inner],
  };
}

function splitTextNode(value) {
  const out = [];
  let last = 0;
  let m;
  ID_RE.lastIndex = 0;
  while ((m = ID_RE.exec(value)) !== null) {
    const href = linkFor(m[0]);
    if (!href) continue;
    // Skip shorthand tails such as the "007" in MTH-006/007 (not a full ID).
    if (m.index > 0 && value[m.index - 1] === '/') continue;
    if (m.index > last) out.push({ type: 'text', value: value.slice(last, m.index) });
    out.push(linkNode(m[0], href, false));
    last = m.index + m[0].length;
  }
  if (!out.length) return null;
  if (last < value.length) out.push({ type: 'text', value: value.slice(last) });
  return out;
}

function walk(node, inSkip) {
  if (!node || !Array.isArray(node.children)) return;
  const skip = inSkip
    || (node.type === 'element' && (node.tagName === 'a' || node.tagName === 'script' || node.tagName === 'style'))
    || (node.type === 'element' && classList(node).some((c) => String(c).startsWith('math-')));
  for (let i = 0; i < node.children.length; i++) {
    const child = node.children[i];
    if (skip) { walk(child, true); continue; }
    if (child.type === 'element' && child.tagName === 'code') {
      const text = textOf(child).trim();
      const href = EXACT_CODE_RE.test(text) ? linkFor(text) : null;
      if (href) {
        node.children[i] = linkNode(text, href, true);
        continue;
      }
      walk(child, true);
      continue;
    }
    if (child.type === 'text') {
      const parts = splitTextNode(child.value || '');
      if (parts) {
        node.children.splice(i, 1, ...parts);
        i += parts.length - 1;
      }
      continue;
    }
    walk(child, false);
  }
}

export default function linkifyIds() {
  return (tree) => walk(tree, false);
}
