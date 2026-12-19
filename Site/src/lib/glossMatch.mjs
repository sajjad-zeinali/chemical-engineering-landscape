/**
 * Shared approved-term matcher (Iterations 53–54).
 *
 * Single implementation of the key-matching rules used by both the
 * rehype plugin for markdown documents (gloss-terms.mjs) and the
 * TermGlossText template component, so the two surfaces cannot drift:
 * - all-caps acronym keys match case-sensitively; other keys
 *   case-insensitively; always on alphanumeric word boundaries;
 * - earliest match wins, longest key breaks ties at a position;
 * - first occurrence per approved entry per `state` (page or block);
 * - `state.count` enforces the caller's cap.
 *
 * `state` is `{ seen: Set<string>, count: number, max: number }`.
 * Returns matches as `{ start, end, matched, entry }` in text order.
 */

const ACRONYM_RE = /^[A-Z][A-Z0-9+/\-.]*$/;

export function buildKeys(entries) {
  const keys = [];
  for (const e of entries || []) {
    for (const k of e.keys || []) {
      keys.push({
        key: k,
        lower: k.toLowerCase(),
        sensitive: ACRONYM_RE.test(k) && /[A-Z]/.test(k),
        entry: e,
      });
    }
  }
  keys.sort((a, b) => b.key.length - a.key.length);
  return keys;
}

function isBoundaryChar(ch) {
  return !ch || !/[A-Za-z0-9]/.test(ch);
}

function findNext(text, keys, state) {
  let best = null;
  // Iteration 84: lowercase the haystack once per call instead of once
  // per insensitive candidate (125 keys x every text node). The lazy
  // ??= keeps the all-sensitive case allocation-free.
  let lowerText = null;
  for (const cand of keys) {
    if (state.seen.has(cand.entry.id)) continue;
    const hay = cand.sensitive ? text : (lowerText ??= text.toLowerCase());
    const needle = cand.sensitive ? cand.key : cand.lower;
    let idx = hay.indexOf(needle);
    while (idx >= 0) {
      const before = idx > 0 ? text[idx - 1] : '';
      const after = text[idx + cand.key.length] || '';
      if (isBoundaryChar(before) && isBoundaryChar(after)) {
        if (!best || idx < best.idx || (idx === best.idx && cand.key.length > best.cand.key.length)) {
          best = { idx, cand };
        }
        break;
      }
      idx = hay.indexOf(needle, idx + 1);
    }
  }
  return best;
}

export function findMatches(text, keys, state) {
  const out = [];
  let rest = String(text || '');
  let offset = 0;
  while (rest && state.count < state.max) {
    const hit = findNext(rest, keys, state);
    if (!hit) break;
    const start = offset + hit.idx;
    const end = start + hit.cand.key.length;
    out.push({ start, end, matched: rest.slice(hit.idx, hit.idx + hit.cand.key.length), entry: hit.cand.entry });
    state.seen.add(hit.cand.entry.id);
    state.count += 1;
    offset = end;
    rest = text.slice(end);
  }
  return out;
}
