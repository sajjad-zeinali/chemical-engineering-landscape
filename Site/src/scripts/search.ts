import { statusInfoFor, statusLabel, institutionLabel } from '../lib/publicLabels';
const basePath = import.meta.env.BASE_URL.replace(/\/?$/, '/');
const ids = ['q','type','domain','uni','evidence','confidence','authorship','doi'] as const;
type Key = typeof ids[number];
const controls = Object.fromEntries(ids.map(k => [k, document.getElementById(k) as HTMLInputElement | HTMLSelectElement])) as Record<Key, HTMLInputElement | HTMLSelectElement>;
const count = document.getElementById('count')!;
const resultsEl = document.getElementById('results')!;
const advanced = document.getElementById('advanced') as HTMLDetailsElement;
const indexCount = document.getElementById('index-count')!;

const TYPE_LABELS: Record<string,string> = {
  domain: 'Domain', field: 'Field', subfield: 'Subfield', topic: 'Research topic',
  question: 'Research question', faculty: 'Researcher', publication: 'Publication',
  trend: 'Research trend', claim: 'Scientific claim', source: 'Source / reference',
  method: 'Method', technology: 'Technology', application: 'Application area',
  process: 'Industrial process',
  guide: 'Guide (example / comparison / pathway)',
};
const TYPE_ORDER = ['domain','field','subfield','topic','question','faculty','publication','trend','claim','source','method','technology','application','process','guide'];
// Iteration 86: status labels/classes/hints and institution names are
// resolved via the canonical src/lib/publicLabels.ts (statusInfoFor /
// statusLabel / institutionLabel); the former page-local copies are
// removed so the surfaces cannot drift apart again.
const REL_LABELS: Record<string,string> = {
  sources: 'Sources', fields: 'Fields', faculty: 'Researchers', publications: 'Publications',
  topics: 'Topics', claims: 'Claims', trends: 'Trends', subfields: 'Subfields', questions: 'Questions',
  processes: 'Processes',
};
const REL_ORDER = ['sources','fields','faculty','publications','topics','claims','trends','subfields','questions','processes'];
const ADV_KEYS: Key[] = ['uni','evidence','confidence','authorship','doi'];

let index: any[] = [];
let byId: Record<string, any> = {};
let domainNames: Record<string,string> = {};
let restoring = false;
let urlTimer: number | undefined;
// Iteration 14: lazy per-type shards. The page first fetches only the
// small manifest (search-index.json with facet lists); record shards are
// downloaded on first use — one shard when a type is selected, all shards
// (in parallel, cached afterwards) for an unfiltered-type search.
let manifest: any = null;
let manifestReady: Promise<void> | null = null;
let interacted = false;
let runSeq = 0;
const loadedTypes = new Set<string>();
const shardPromises: Record<string, Promise<void>> = {};

// Iteration 50: explicit record-type -> canonical route map.
// (The previous type+'s' construction produced /technologys/….)
// Unknown types return null and render without a link.
const RECORD_ROUTES: Record<string,string> = {
  field: 'fields/', subfield: 'subfields/', topic: 'topics/', question: 'questions/',
  faculty: 'faculty/', publication: 'publications/', trend: 'trends/', claim: 'claims/',
  source: 'sources/', method: 'methods/', technology: 'technologies/', guide: 'guides/',
};
const REL_ROUTES: Record<string,string> = {
  sources: 'sources/', fields: 'fields/', faculty: 'faculty/', publications: 'publications/',
  topics: 'topics/', claims: 'claims/', trends: 'trends/', subfields: 'subfields/',
  questions: 'questions/', technologies: 'technologies/', methods: 'methods/', guides: 'guides/',
};
function hrefForRecord(x: any) {
  // Iteration 51: domains now have their own browse pages; the
  // taxonomy anchor section remains linked from each domain page.
  if (x.type === 'domain') return basePath + 'domains/' + x.id + '/';
  if (x.type === 'application') return basePath + 'applications/#' + x.id;
  if (x.type === 'process') return basePath + 'processes/#' + x.id;
  const route = RECORD_ROUTES[x.type];
  return route ? basePath + route + x.id + '/' : null;
}
function relHref(key: string, rid: string) {
  if (key === 'processes') return basePath + 'processes/#' + rid;
  const route = REL_ROUTES[key];
  return route ? basePath + route + rid + '/' : null;
}
async function loadShard(type: string) {
  if (loadedTypes.has(type)) return;
  if (!shardPromises[type]) {
    shardPromises[type] = fetch(basePath + 'search-index/' + type + '.json')
      .then(r => { if (!r.ok) throw new Error('shard ' + type + ' HTTP ' + r.status); return r.json(); })
      .then((rows: any[]) => {
        loadedTypes.add(type);
        for (const row of rows) { index.push(row); byId[row.id] = row; }
      })
      // Iteration 121 (F-3): evict a failed shard promise so the next
      // deliberate search retries it once. Successful shards stay cached
      // via loadedTypes above; there is no automatic retry loop.
      .catch(err => { delete shardPromises[type]; throw err; });
  }
  await shardPromises[type];
}
async function ensureForRun() {
  if (!manifest && manifestReady) await manifestReady;
  if (!manifest) throw new Error('manifest unavailable');
  const wanted = controls.type.value ? [controls.type.value]
    : TYPE_ORDER.filter(t => manifest.types && manifest.types[t]);
  const missing = wanted.filter(t => !loadedTypes.has(t));
  if (missing.length) {
    resultsEl.innerHTML = '<div class="empty"><strong>Loading search records…</strong><span>Downloading the record set this search needs; later searches reuse it.</span></div>';
    count.textContent = 'Loading…';
    await Promise.all(missing.map(loadShard));
  }
}

function esc(s: any) { return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c] || c)); }
function norm(v: any) {
  return String(v ?? '').toLowerCase().normalize('NFKD')
    .replace(/[\u2010-\u2015\u2212]/g, '-')
    .replace(/[-/_,.،؛]+/g, ' ')
    .replace(/\s+/g, ' ').trim();
}
function values(x: any, key: string): string[] {
  const v = x?.[key];
  if (v == null || v === '') return [];
  return Array.isArray(v) ? v.map(String) : [String(v)];
}
function badge(code: string, label?: string) {
  if (!code) return '';
  const info = statusInfoFor(code);
  const text = label || info.label;
  const hint = info.hint ? `<span class="sr-only"> — ${esc(info.hint)}</span>` : '';
  return `<span class="badge ${info.cls}" data-status="${esc(code)}">${esc(text)}${hint}</span>`;
}
function populateSelect(el: HTMLSelectElement, pairs: {value:string,label:string}[], allLabel: string) {
  const current = el.value;
  el.replaceChildren();
  const all = document.createElement('option'); all.value = ''; all.textContent = allLabel; el.appendChild(all);
  for (const p of pairs) { const o = document.createElement('option'); o.value = p.value; o.textContent = p.label; el.appendChild(o); }
  if (pairs.some(p => p.value === current)) el.value = current;
}

function hideIrrelevantAdvanced() {
  // Facet availability comes from the manifest (per record type), so this
  // works before any shard is downloaded.
  for (const key of ADV_KEYS) {
    const wrapper = (controls[key] as HTMLElement).closest('.adv-control') as HTMLElement | null;
    if (!wrapper || !manifest) continue;
    const vals = controls.type.value
      ? ((manifest.facets_by_type && manifest.facets_by_type[key] && manifest.facets_by_type[key][controls.type.value]) || [])
      : ((manifest.facets && manifest.facets[key]) || []);
    if (!vals.length) {
      if (controls[key].value) { controls[key].value = ''; controls[key].dispatchEvent(new Event('change', { bubbles: true })); return; }
      wrapper.hidden = true;
    } else wrapper.hidden = false;
  }
}

// Iteration 51 scorer: morphology- and spelling-variant-aware token
// matching, phrase/title-sequence bonuses scaled by title brevity,
// coverage bonuses, generic-suffix-aware entity intent, method-category
// intent, and a domain-prefix hierarchy boost (applied in run()).
// Weights were evaluated against the 35-query suite in the Iteration 51
// audit (internal report); no query-specific exceptions exist here.
const STOPWORDS = new Set(['and','of','the','a','an','in','for','to','on','with','how','do','does','what','is','are']);
const GENERIC_SUFFIX = new Set(['engineering','science']);
const METHOD_STEMS = new Set(['method','technique']);
const ENTITY_TYPES = new Set(['domain','field','subfield','topic','method','technology','application']);
function stemToken(t: string): string {
  let s = t.replace(/ization/g, 'isation').replace(/izing/g, 'ising');
  if (s.length > 4 && s.endsWith('ize')) s = s.slice(0, -3) + 'ise';
  if (s.endsWith('lling')) s = s.slice(0, -5) + 'ling';
  // Iteration 71 (AUTH-SEARCH-1): measured spelling equivalences.
  // behaviour (corpus spelling) and behavior converge; the -izer
  // rule below (after plural stripping) likewise converges
  // fertilizer/fertiliser. Exact-token mapping only; no fuzzy match.
  if (s.startsWith('behaviour')) s = 'behavior' + s.slice('behaviour'.length);
  if (s.length > 4 && s.endsWith('ies')) s = s.slice(0, -3) + 'y';
  if (s.length > 3 && s.endsWith('s') && !s.endsWith('ss')) s = s.slice(0, -1);
  if (s.length > 4 && s.endsWith('izer')) s = s.slice(0, -4) + 'iser';
  return s;
}
// Iteration 84: stemmed token lists are a pure function of the loaded
// shard strings, which never change during a page session, yet every
// keystroke re-scored all loaded records from scratch (~320 ms/query
// measured over the full 3,003-record index). Memoising by source
// string (callers never mutate the returned arrays: they filter,
// slice, Set-build or join them) removes the repeated norm/stem work;
// prepRecord below additionally caches the per-record token sets.
const _stemCache = new Map<string, string[]>();
function stemToks(v: any): string[] {
  if (typeof v === 'string') {
    const hit = _stemCache.get(v);
    if (hit) return hit;
    const out = norm(v).split(' ').filter(Boolean).map(stemToken);
    _stemCache.set(v, out);
    return out;
  }
  return norm(v).split(' ').filter(Boolean).map(stemToken);
}
function filtToks(ts: string[]): string[] { return ts.filter(t => !STOPWORDS.has(t)); }
// Iteration 61 (AUD60-03): small vocabulary-grounded expansion.
// Every alternate is a term that occurs in the collection's own
// vocabulary (application names e.g. APP-002 "CO₂ utilization", field
// names e.g. FLD-EN-05 "Carbon Capture…", FLD-EN-06 "Air Pollution
// Control", APP-006 "pharmaceutical manufacturing"). Expansion only
// widens coverage — original stems still score highest — and the
// applied expansions are shown to the user above the results.
const EXPANSIONS: Record<string, string[]> = {
  emission: ['capture', 'co2'],
  carbon: ['co2'],
  climate: ['carbon', 'capture'],
  pollution: ['emission', 'capture'],
  medicine: ['pharmaceutical'],
  drug: ['pharmaceutical'],
  plastic: ['polymer'],
};
const EXPANSION_DISPLAY: Record<string, string> = { co2: 'CO₂' };
function prepQuery(raw: string) {
  const phraseRaw = norm(raw);
  let stems = phraseRaw.split(' ').filter(Boolean).map(stemToken);
  if (stems.length >= 3) { const f = filtToks(stems); if (f.length) stems = f; }
  const core = [...stems];
  while (core.length > 1 && GENERIC_SUFFIX.has(core[core.length - 1])) core.pop();
  const alts = new Map<string, string[]>();
  const applied: { from: string; to: string[] }[] = [];
  for (const t of new Set(stems)) {
    const ex = EXPANSIONS[t];
    if (ex?.length) { alts.set(t, ex); applied.push({ from: t, to: ex }); }
  }
  return { phraseRaw, stems, core, alts, applied };
}
function isSubseq(needle: string[], hay: string[]): boolean {
  if (!needle.length) return true;
  let i = 0;
  for (const h of hay) { if (h === needle[i]) i++; if (i === needle.length) return true; }
  return false;
}
function containsPhrase(hayToks: string[], phrase: string): boolean {
  return (' ' + hayToks.join(' ') + ' ').includes(' ' + phrase + ' ');
}
type Scored = { s: number; why: string[] };
// Iteration 84: every per-record derived value scoreRecord needs is
// query-independent, so it is computed once per loaded record object
// and cached in a WeakMap (records are stable objects for the page
// session; no caller mutates these arrays/sets). The computations
// themselves are byte-for-byte the previous scoreRecord head,
// including the unfiltered alias/ctx/text token sets.
type PrepRecord = {
  titleTAll: string[]; titleT: string[]; titleSet: Set<string>;
  aliasStrs: string[]; aliasT: string[][]; aliasSet: Set<string>;
  ctxT: string[]; ctxSet: Set<string>; textT: string[]; textSet: Set<string>;
  titleAlias: Set<string>; allSet: Set<string>;
  titleN: string; idN: string;
};
const _prepCache = new WeakMap<any, PrepRecord>();
function prepRecord(x: any): PrepRecord {
  const hit = _prepCache.get(x);
  if (hit) return hit;
  const titleTAll = stemToks(x.title), titleT = filtToks(titleTAll), titleSet = new Set(titleTAll);
  const aliasStrs = values(x, 'aliases').map(norm);
  const aliasT = aliasStrs.map(a => filtToks(stemToks(a)));
  const aliasSet = new Set<string>();
  for (const a of aliasStrs) for (const t of stemToks(a)) aliasSet.add(t);
  const ctxStr = (x.ctx || '') + ' ' + (x.sub || '');
  const ctxT = filtToks(stemToks(ctxStr));
  const ctxSet = new Set(stemToks(ctxStr));
  const textT = filtToks(stemToks(x.text));
  const textSet = new Set(stemToks(x.text));
  const idSet = new Set(stemToks(x.id));
  const titleAlias = new Set([...titleSet, ...aliasSet]);
  const allSet = new Set([...titleAlias, ...ctxSet, ...textSet, ...idSet]);
  const P: PrepRecord = {
    titleTAll, titleT, titleSet, aliasStrs, aliasT, aliasSet,
    ctxT, ctxSet, textT, textSet, titleAlias, allSet,
    titleN: norm(x.title), idN: norm(x.id),
  };
  _prepCache.set(x, P);
  return P;
}
function scoreRecord(x: any, pq: { phraseRaw: string; stems: string[]; core: string[]; alts?: Map<string, string[]> }): Scored {
  const qstems = pq.stems, core = pq.core, phraseRaw = pq.phraseRaw;
  const n = qstems.length, qset = new Set(qstems), coreSet = new Set(core);
  const P = prepRecord(x);
  const { titleTAll, titleT, titleSet, aliasSet, ctxSet, textSet, titleAlias, allSet } = P;
  // Iteration 61: a stem counts as covered by its own token or by one
  // of its vocabulary-grounded alternates (see EXPANSIONS above).
  const altHit = (set: Set<string>, t: string) => set.has(t) || (pq.alts?.get(t) || []).some(a => set.has(a));
  const covTitle = n ? [...qset].filter(t => titleAlias.has(t)).length / n : 0;
  const covCoreTitle = coreSet.size ? [...coreSet].filter(t => altHit(titleAlias, t)).length / coreSet.size : 0;
  const covAll = n ? [...qset].filter(t => altHit(allSet, t)).length / n : 0;
  const sPhrase = qstems.join(' ');
  const phraseInTitle = containsPhrase(titleT, sPhrase);
  const phraseInAlias = P.aliasT.some(toks => containsPhrase(toks, sPhrase));
  const phraseInCtx = containsPhrase(P.ctxT, sPhrase);
  const phraseInText = containsPhrase(P.textT, sPhrase);
  const why: string[] = [];
  if ([...qset].some(t => titleSet.has(t))) why.push('title');
  if (phraseInTitle || phraseInAlias) why.push('exact phrase');
  if ([...qset].some(t => aliasSet.has(t))) why.push('also known as');
  if ([...qset].some(t => ctxSet.has(t))) why.push('domain / field context');
  if ([...qset].some(t => textSet.has(t))) why.push('description');
  if (covAll === 0) return { s: 0, why };
  if (n > 1) {
    let ok = covAll === 1 || covCoreTitle >= 0.5 || phraseInTitle || phraseInAlias;
    if (n >= 4) ok = ok || (covAll >= 0.6 && [...qset].some(t => titleAlias.has(t) || ctxSet.has(t)));
    if (!ok) return { s: 0, why };
  }
  const tw = Math.max(titleTAll.length, 1);
  const ef = tw <= 8 ? 1.25 : (tw <= 16 ? 1.0 : 0.6);
  let s = 0;
  for (const t of qstems) {
    const alts = pq.alts?.get(t) || [];
    if (titleAlias.has(t)) s += 50;
    else if (alts.some(a => titleAlias.has(a))) { s += 30; if (!why.includes('related collection term')) why.push('related collection term'); }
    else if (ctxSet.has(t)) s += 25;
    else if (alts.some(a => ctxSet.has(a))) s += 15;
    else if (textSet.has(t)) s += 8;
    else if (alts.some(a => textSet.has(a))) s += 5;
  }
  if (n > 1) {
    const seq = (ef >= 1.0 && isSubseq(qstems, titleT)) ? (titleT[0] === qstems[0] ? 300 : 200) : 0;
    const titlePhrase = Math.max(phraseInTitle ? 300 : 0, seq);
    if (titlePhrase) s += titlePhrase * ef;
    else if (phraseInAlias) s += 250 * ef;
    else if (phraseInCtx) s += 120;
    else if (phraseInText) s += 40;
  }
  const titleN = P.titleN;
  if (titleN === phraseRaw) s += 200;
  else if (phraseRaw && titleN.startsWith(phraseRaw + ' ')) s += 80;
  if (P.aliasStrs.includes(phraseRaw)) s += 150;
  s += covAll * 100 + covTitle * 150 * ef;
  if (n <= 4 && ENTITY_TYPES.has(x.type) && covCoreTitle >= 0.5) s += 120;
  if (n >= 2 && core.length >= 1 && titleTAll.slice(0, core.length).join(' ') === core.join(' ')) {
    s += core.length >= 2 ? 350 : 150;
  }
  if (x.type === 'method' && [...qset].some(t => METHOD_STEMS.has(t))) {
    s += 150 * covAll;
    const cat = core.filter(t => !METHOD_STEMS.has(t));
    if (cat.length && cat.every(t => ctxSet.has(t))) s += 100;
  }
  if (phraseRaw && P.idN === phraseRaw) s += 200;
  return { s, why };
}
function domainPrefixHit(core: string[]): string | null {
  if (core.length < 2) return null;
  const hit = index.find(x => x.type === 'domain'
    && stemToks(x.title).slice(0, core.length).join(' ') === core.join(' '));
  return hit ? hit.id : null;
}

function matchFilters(x: any) {
  if (controls.type.value && x.type !== controls.type.value) return false;
  for (const key of ['domain','uni','evidence','confidence','authorship','doi'] as Key[]) {
    const v = controls[key].value;
    // Index entries store institutions under `unis` and domains under
    // `domains` (the unit facet was previously read from a non-existent
    // `uni` key, so the institution filter could never match).
    const dataKey = key === 'domain' ? 'domains' : key === 'uni' ? 'unis' : key;
    if (v && !values(x, dataKey).includes(v)) return false;
  }
  return true;
}

function contextLine(x: any) {
  const parts: string[] = [];
  const doms = values(x, 'domains').map(d => domainNames[d] || d);
  if (doms.length) parts.push(doms.join(', '));
  if (values(x, 'unis').length) parts.push(values(x, 'unis').map(u => institutionLabel(u)).join(' · '));
  if (x.tier) parts.push('Tier ' + x.tier);
  if (values(x, 'fields').length) {
    const names = values(x, 'fields').slice(0, 2).map(f => byId[f]?.title || f);
    parts.push('Field: ' + names.join(', '));
  }
  return parts.length ? `<p class="small muted">${esc(parts.join(' · '))}</p>` : '';
}

function statusLine(x: any) {
  const badges: string[] = [];
  if (x.evidence) badges.push(badge(x.evidence));
  if (x.doc_status) badges.push(badge(x.doc_status));
  if (x.authorship) badges.push(badge(x.authorship));
  if (x.doi) badges.push(badge(x.doi));
  if (values(x, 'confidence').length) badges.push(`<span class="small muted">Confidence: ${esc(values(x, 'confidence').join(', '))}</span>`);
  return badges.length ? `<div class="result-status">${badges.join(' ')}</div>` : '';
}

// Iteration 58 (AUD57-05): scoped Tier-3 pointer note. Emits NO
// definition text — only a kind-labelled pointer to the defining
// field-document passage, gated by the record's own field context
// and the shared matcher rules (acronyms case-sensitive, word
// boundaries). Snippets therefore never imply a universal gloss.
let tier3Entries: any[] = [];
function tier3Note(x: any): string {
  if (!tier3Entries.length) return '';
  const fieldsFor = new Set<string>([
    ...(Array.isArray(x.fields) ? x.fields : []),
    ...(((x.rels || {}).fields) || []),
    ...(x.type === 'field' ? [x.id] : []),
  ]);
  const hay = `${x.title || ''} ${x.sub || ''} ${x.text || ''}`;
  const hayLower = hay.toLowerCase();
  for (const e of tier3Entries) {
    // Exact-context gate (Iteration 58): fire only when the record's
    // field set is a single field equal to the scope field. Multi-field
    // sources (78 records) are deliberately excluded — their context
    // is not unambiguously the scoped field's.
    if (fieldsFor.size !== 1 || !((e.scopeFields || []) as string[]).some(f => fieldsFor.has(f))) continue;
    for (const k of (e.keys || []) as string[]) {
      const sensitive = /^[A-Z][A-Z0-9+/\-.]*$/.test(k) && /[A-Z]/.test(k);
      const h = sensitive ? hay : hayLower;
      const ndl = sensitive ? k : k.toLowerCase();
      let idx = h.indexOf(ndl);
      while (idx >= 0) {
        const before = idx > 0 ? hay[idx - 1] : '';
        const after = hay[idx + k.length] || '';
        if (!/[A-Za-z0-9]/.test(before) && !/[A-Za-z0-9]/.test(after)) {
          return `<span>Term “${esc(e.display)}” — contextual explanation scoped to ${esc(e.fieldName)} (§${esc(e.sectionLetter || '')}) in this collection: <a href="${esc(basePath + 'fields/' + e.doc + '/#' + e.anchor)}">source context →</a></span>`;
        }
        idx = h.indexOf(ndl, idx + 1);
      }
    }
  }
  return '';
}

function pathwayLine(x: any) {
  const rel = x.rels || {};
  const links: string[] = [];
  for (const key of REL_ORDER) {
    const idsForRel = (rel[key] || []).slice(0, 2);
    if (!idsForRel.length) continue;
    const items = idsForRel.map((rid: string) => {
      const target = byId[rid];
      const href = target ? hrefForRecord(target) : relHref(key, rid);
      const label = esc(target?.title || rid);
      return href ? `<a href="${esc(href)}">${label}</a>` : `<span>${label}</span>`;
    });
    // Iteration 79 (I78-F06): a field card's publications are those of
    // its mapped researchers (derived via faculty links), not papers
    // registered directly against the field — label them as such.
    const relLabel = (x.type === 'field' && key === 'publications') ? 'Publications by mapped researchers' : (REL_LABELS[key] || key);
    links.push(`<span><span class="small muted">${relLabel}:</span> ${items.join(', ')}</span>`);
    if (links.length >= 3) break;
  }
  if (x.type === 'field' && (rel.faculty || []).length) {
    links.push(`<a href="${esc(basePath + 'faculty/?field=' + encodeURIComponent(x.id))}">Browse ${rel.faculty.length} mapped researchers →</a>`);
  }
  const t3note = tier3Note(x);
  if (t3note) links.push(t3note);
  if (x.type === 'claim' && !(rel.sources || []).length) {
    links.push('<span class="small status-note">Evidence-gap record — no source is cited.</span>');
  }
  if (x.type === 'publication' && x.authorship === 'AUTHORSHIP_UNVERIFIABLE' && !(rel.faculty || []).length) {
    links.push('<span class="small status-note">Attribution unverified — no active researcher link is shown.</span>');
  }
  return links.length ? `<div class="result-pathways">${links.join('')}</div>` : '';
}

// Iteration 56: shortlist toggle for research-direction record types.
// Behaviour (storage, aria state) lives in the shared shortlist script;
// this only renders the button and asks it to re-sync after each render.
const SHORTLIST_TYPES = new Set(['field','subfield','method','technology','topic','question']);
function shortlistToggleHTML(x: any) {
  if (!SHORTLIST_TYPES.has(x.type)) return '';
  const label = String(x.title || x.id).length > 90 ? String(x.title || x.id).slice(0, 90).replace(/\s+\S*$/, '') + '…' : String(x.title || x.id);
  return `<button type="button" class="shortlist-toggle compact no-print" data-shortlist-id="${esc(x.id)}" data-shortlist-type="${esc(x.type)}" data-shortlist-title="${esc(x.title || x.id)}" data-compact="true" aria-pressed="false" aria-label="Add ${esc(label)} to shortlist">+ Shortlist</button>`;
}

type Entry = { x: any; s: number; why: string[] };
function resultCard(x: any, why?: string[]) {
  const whyLine = why && why.length
    ? `<p class="small muted">Matches: ${esc(why.slice(0, 3).join(' · '))}</p>` : '';
  return `<article class="result-card">
    <div class="result-meta"><span class="badge primary">${esc(TYPE_LABELS[x.type] || x.type)}</span> <span class="mono small muted">${esc(x.id)}</span></div>
    <h3>${hrefForRecord(x) ? `<a href="${esc(hrefForRecord(x))}">${esc(x.title)}</a>` : esc(x.title)}</h3>
    ${x.sub ? `<p class="result-sub">${esc(x.sub)}</p>` : ''}
    ${whyLine}${contextLine(x)}${statusLine(x)}${pathwayLine(x)}${shortlistToggleHTML(x)}
  </article>`;
}

function render(matches: Entry[], shown: Entry[], terms: string[], notice?: string) {
  if (!shown.length) {
    const hasQuery = terms.length > 0;
    const filtered = ids.some(k => controls[k].value);
    resultsEl.innerHTML = !hasQuery && !filtered
      ? '<div class="empty"><strong>Ready to explore</strong><span>Type a topic, field, researcher, publication, trend, claim or source — or choose a record type or domain above to browse. You can also paste an identifier such as FLD-SE-01.</span><br /><span class="small muted">Try:</span> <button type="button" class="button small example-search" data-q="polymer">polymer</button> <button type="button" class="button small example-search" data-q="heat transfer">heat transfer</button> <button type="button" class="button small example-search" data-q="computational methods">computational methods</button> <button type="button" class="button small example-search" data-q="enzyme">enzyme</button><br /><span class="small muted">Browse:</span> <a href="' + esc(basePath + 'domains/') + '">Domains</a> · <a href="' + esc(basePath + 'taxonomy/') + '">Fields</a> · <a href="' + esc(basePath + 'methods/') + '">Methods</a> · <a href="' + esc(basePath + 'technologies/') + '">Technologies</a> · <a href="' + esc(basePath + 'topics/') + '">Research topics</a> · <a href="' + esc(basePath + 'applications/') + '">Applications</a> · <a href="' + esc(basePath + 'processes/') + '">Industrial processes</a></div>'
      : hasQuery && terms.join('').length < 2
        ? '<div class="empty"><strong>Keep typing</strong><span>Enter at least two characters, or paste an identifier such as FLD-SE-01.</span></div>'
        : '<div class="empty"><strong>No matches in this collection</strong><span>Try a shorter term, a different spelling, or remove an active filter.</span><br /><button type="button" class="button" id="empty-reset">Clear all filters</button></div>';
    document.querySelectorAll<HTMLButtonElement>('.example-search').forEach(b => b.addEventListener('click', () => {
      controls.q.value = b.dataset.q || '';
      run(); writeUrl(true);
      (controls.q as HTMLElement).focus();
    }));
    document.getElementById('empty-reset')?.addEventListener('click', () => {
      for (const k of ids) {
        controls[k].value = '';
        controls[k].dispatchEvent(new Event(k === 'q' ? 'input' : 'change', { bubbles: true }));
      }
      run(); writeUrl(true);
    });
    window.dispatchEvent(new CustomEvent('cerl:shortlist-refresh'));
    return;
  }
  if (terms.length) {
    // Iteration 51: a text query shows one relevance-ordered list
    // (no fixed type grouping), with a per-type count summary so the
    // mix of record types stays visible.
    const counts = new Map<string, number>();
    for (const e of matches) counts.set(e.x.type, (counts.get(e.x.type) || 0) + 1);
    const summary = TYPE_ORDER.filter(t => counts.has(t))
      .map(t => `${esc(TYPE_LABELS[t] || t)} ${counts.get(t)}`).join(' · ');
    // Iteration 61 (AUD60-03): no silent dead ends — expansion is
    // disclosed, and a very small result set says so with next steps.
    const fewNote = matches.length > 0 && matches.length <= 4
      ? `<p class="small muted">Few matches in this collection (${matches.length}). The collection may use different wording for this idea — try a single broader term, or browse <a href="${esc(basePath + 'applications/')}">Applications</a> and <a href="${esc(basePath + 'taxonomy/')}">Fields</a>.</p>`
      : '';
    resultsEl.innerHTML = `${notice ? `<p class="small muted">${esc(notice)}</p>` : ''}${fewNote}<p class="small muted">${summary}</p><div class="result-grid">` +
      shown.map(e => resultCard(e.x, e.why)).join('') + '</div>';
  } else {
    const groups = new Map<string, any[]>();
    for (const e of shown) { if (!groups.has(e.x.type)) groups.set(e.x.type, []); groups.get(e.x.type)!.push(e.x); }
    const ordered = TYPE_ORDER.filter(t => groups.has(t));
    resultsEl.innerHTML = ordered.map(type => {
      const items = groups.get(type)!;
      return `<section class="result-group"><h2>${esc(TYPE_LABELS[type] || type)} <span class="mono small muted">${items.length}</span></h2><div class="result-grid">` +
        items.map(x => resultCard(x)).join('') + '</div></section>';
    }).join('');
  }
  if (matches.length > shown.length) {
    const note = document.createElement('p');
    note.className = 'small muted';
    note.textContent = `Showing the first ${shown.length} of ${matches.length} matching records. Narrow the search or add a filter to see more.`;
    resultsEl.appendChild(note);
  }
  window.dispatchEvent(new CustomEvent('cerl:shortlist-refresh'));
}

async function run() {
  const seq = ++runSeq;
  hideIrrelevantAdvanced();
  if (seq !== runSeq) return;
  const raw = controls.q.value.trim();
  const terms = norm(raw).split(' ').filter(Boolean);
  const hasFilter = ids.some(k => controls[k].value);
  const hasOtherFilter = ids.some(k => k !== 'q' && controls[k].value);
  const tooShort = terms.length === 1 && terms[0].length < 2 && !/^[a-z]+-/.test(norm(raw));
  // Landing / too-short states need no records at all: don't download
  // shards just to show guidance text.
  if ((!terms.length && !hasFilter) || (tooShort && !hasOtherFilter)) {
    count.textContent = (!terms.length && !hasFilter)
      ? 'Type to search — or choose a record type or domain above to browse'
      : 'Keep typing — at least two characters';
    render([], [], terms);
    return;
  }
  try {
    await ensureForRun();
  } catch {
    if (seq === runSeq) {
      resultsEl.innerHTML = '<div class="empty"><strong>Index unavailable</strong><span>The local search index could not be loaded. The rest of the site remains available.</span></div>';
      count.textContent = '';
    }
    return;
  }
  if (seq !== runSeq) return;
  let matched: Entry[] = [];
  let searchNotice = '';
  if (terms.length === 0 || tooShort) {
    // Empty query with a type/domain filter is ordinary browsing; a
    // lone 1-character query reaching here also has another filter.
    matched = index.filter(matchFilters).map(x => ({ x, s: 0, why: [] as string[] }));
  } else {
    const pq = prepQuery(raw);
    if (pq.applied.length) {
      const fmt = (t: string) => EXPANSION_DISPLAY[t] || t;
      searchNotice = 'Including results for related collection terms — ' + pq.applied.map(a => `${fmt(a.to[0])}${a.to.length > 1 ? ' / ' + a.to.slice(1).map(fmt).join(', ') : ''} (matched from your “${a.from}”)`).join('; ') + '. Your own terms still score highest.';
    }
    const hitDomain = domainPrefixHit(pq.core);
    const tord = (t: string) => { const i = TYPE_ORDER.indexOf(t); return i < 0 ? 99 : i; };
    matched = index.map((x, i) => {
      const r = scoreRecord(x, pq);
      let s = r.s;
      if (s > 0 && hitDomain && x.type !== 'domain' && values(x, 'domains').includes(hitDomain)) s += 150;
      return { x, i, s, why: r.why };
    })
      .filter(r => r.s > 0 && matchFilters(r.x))
      .sort((a, b) => b.s - a.s || tord(a.x.type) - tord(b.x.type)
        || String(a.x.title || '').toLowerCase().localeCompare(String(b.x.title || '').toLowerCase()) || a.i - b.i)
      .map(r => ({ x: r.x, s: r.s, why: r.why }));
  }
  const shown = matched.slice(0, terms.length ? 60 : 200);
  const label = matched.length === 1 ? '1 result' : `${matched.length} results`;
  count.textContent = (!terms.length && !hasFilter)
    ? 'Type to search — or choose a record type or domain above to browse'
    : (tooShort && !hasOtherFilter)
      ? 'Keep typing — at least two characters'
      : shown.length < matched.length ? `${shown.length} shown of ${matched.length}` : label;
  render(matched, shown, terms, searchNotice);
}

function writeUrl(push: boolean) {
  const url = new URL(location.href);
  for (const k of ids) {
    const v = controls[k].value.trim();
    if (v) url.searchParams.set(k, v); else url.searchParams.delete(k);
  }
  url.searchParams.delete('status');
  if (url.href === location.href) return;
  if (push) history.pushState(null, '', url); else history.replaceState(null, '', url);
}
function scheduleUrl() { window.clearTimeout(urlTimer); urlTimer = window.setTimeout(() => writeUrl(true), 350); }
function readUrl() {
  const p = new URLSearchParams(location.search);
  for (const k of ids) controls[k].value = p.get(k) || '';
  if (!p.get('evidence') && p.get('status')) controls.evidence.value = p.get('status') || '';
}

// Fetch only the manifest (a few KB: counts + facet lists). Record shards
// load lazily inside run() via ensureForRun().
// Small Tier-3 contexts index (scope/anchors only); failure simply
// leaves pathway notes absent — search itself is unaffected.
fetch(basePath + 'tier3-contexts.json').then(r => r.ok ? r.json() : null).then((d: any) => {
  tier3Entries = (d && d.entries) || [];
  if (tier3Entries.length && (controls.q.value || controls.type.value)) run();
}).catch(() => {});

manifestReady = fetch(basePath + 'search-index.json').then(r => r.json()).then((m: any) => {
  manifest = m;
  domainNames = m.domain_names || {};
  indexCount.textContent = String(m.total);
  const types = TYPE_ORDER.filter(t => m.types && m.types[t]);
  populateSelect(controls.type as HTMLSelectElement, types.map(t => ({ value: t, label: TYPE_LABELS[t] || t })), 'All record types');
  populateSelect(controls.domain as HTMLSelectElement, Object.entries(domainNames).map(([v, label]) => ({ value: v, label: String(label) })), 'All domains');
  for (const [key, allLabel] of [['uni','All institutions'],['evidence','Any evidence status'],['confidence','Any confidence level'],['authorship','Any authorship status'],['doi','Any DOI status']] as [Key,string][]) {
    const vals = (m.facets && m.facets[key]) || [];
    populateSelect(controls[key] as HTMLSelectElement, vals.map((v: string) => ({ value: v, label: key === 'uni' ? institutionLabel(v) : statusLabel(v) })), allLabel);
  }
  if (!interacted) {
    readUrl();
    if (ADV_KEYS.some(k => controls[k].value)) advanced.open = true;
    restoring = true;
    for (const k of ids) controls[k].dispatchEvent(new Event(k === 'q' ? 'input' : 'change', { bubbles: true }));
    restoring = false;
    writeUrl(false);
  }
  run();
}).catch(() => {
  resultsEl.innerHTML = '<div class="empty"><strong>Index unavailable</strong><span>The local search index could not be loaded. The rest of the site remains available.</span></div>';
});

for (const k of ids) {
  controls[k].addEventListener(k === 'q' ? 'input' : 'change', () => {
    if (restoring) return;
    interacted = true;
    run();
    if (k === 'q') scheduleUrl(); else writeUrl(true);
  });
}
document.getElementById('reset')?.addEventListener('click', () => {
  for (const k of ids) controls[k].value = '';
  run(); writeUrl(true);
});
window.addEventListener('popstate', () => {
  restoring = true;
  readUrl();
  for (const k of ids) controls[k].dispatchEvent(new Event(k === 'q' ? 'input' : 'change', { bubbles: true }));
  restoring = false;
  run();
});
