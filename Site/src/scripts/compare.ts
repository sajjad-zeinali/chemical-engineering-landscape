import { statusInfoFor, tierLabel, humanizeCode as humanize } from '../lib/publicLabels';
import subfieldMigration from '../data/subfield_migration.json';
const basePath = import.meta.env.BASE_URL.replace(/\/?$/, '/');
const api = () => (window as any).CERLShortlist as any;
const noticesEl = document.getElementById('compare-notices')!;
const listEl = document.getElementById('sl-list')!;
const emptyEl = document.getElementById('sl-empty')!;
const countEl = document.getElementById('sl-count')!;
const statusEl = document.getElementById('sl-status')!;
const copyBtn = document.getElementById('sl-copy') as HTMLButtonElement;
const clearBtn = document.getElementById('sl-clear') as HTMLButtonElement;
const saveBtn = document.getElementById('sl-save') as HTMLButtonElement;
const copyRow = document.getElementById('copy-row')!;
const copyInput = document.getElementById('copy-input') as HTMLInputElement;
const loadingEl = document.getElementById('cmp-loading')!;
const errorEl = document.getElementById('cmp-error')!;
const cmpEmptyEl = document.getElementById('cmp-empty')!;
const promptEl = document.getElementById('cmp-prompt')!;
const wrapEl = document.getElementById('cmp-wrap')!;
const leadEl = document.getElementById('cmp-lead')!;
const headEl = document.getElementById('cmp-head')!;
const bodyEl = document.getElementById('cmp-body')!;
const dialog = document.getElementById('confirm-dialog') as HTMLDialogElement;
const confirmTitle = document.getElementById('confirm-title')!;
const confirmText = document.getElementById('confirm-text')!;
const confirmYes = document.getElementById('confirm-yes') as HTMLButtonElement;
const confirmNo = document.getElementById('confirm-no') as HTMLButtonElement;

let records: Record<string, any> | null = null;
// Iteration 62: per-type shard loading. The manifest
// (compare-index.json) carries idTypes + shard files; only shards
// holding currently-viewed records are fetched (measured: a fields
// comparison downloads ~0.5 MB instead of the full 4.4 MB index).
let idTypes: Record<string, string> = {};
let shardIndex: Record<string, string> = {};
const loadedTypes = new Set<string>();
// Iteration 121 (F-1): in-flight shard fetches only, keyed by type. Entries
// are evicted when the fetch settles (success or failure), so the
// loadedTypes/retry semantics in ensureTypesFor are unchanged.
const shardInflight: Record<string, Promise<any>> = {};
function fetchShardOnce(t: string): Promise<any> {
  if (!shardInflight[t]) {
    shardInflight[t] = (async () => {
      const res = await fetch(basePath + shardIndex[t]);
      if (!res.ok) throw new Error('HTTP ' + res.status);
      return res.json();
    })().finally(() => { delete shardInflight[t]; });
  }
  return shardInflight[t];
}
let loadSeq = 0;
async function ensureTypesFor(ids: string[]): Promise<void> {
  if (!records) records = {};
  const needed = [...new Set(ids.map(id => idTypes[id]).filter(Boolean))]
    .filter(t => !loadedTypes.has(t) && shardIndex[t]);
  if (!needed.length) return;
  const shards = await Promise.all(needed.map(t => fetchShardOnce(t)));
  shards.forEach((d: any, i: number) => {
    Object.assign(records as Record<string, any>, d.records || {});
    loadedTypes.add(needed[i]);
  });
}
let maxItems = 6;
let viewedIds: string[] = [];
let mode: 'personal' | 'shared' = 'personal';
let unknownIds: string[] = [];
let truncatedUrl = false;
let confirmAction: (() => void) | null = null;

const TYPE_LABELS: Record<string, string> = {
  field: 'Research field', subfield: 'Subfield', method: 'Method',
  technology: 'Technology', topic: 'Research topic', question: 'Research question',
};
// Iteration 86: status labels/classes/hints and tier labels resolve
// via the canonical src/lib/publicLabels.ts (statusInfoFor /
// tierLabel); the former page-local DOC/Q/CLAIM/TREND/TIER maps and
// regex badge classifier are removed.
// Iteration 154 (F-09 Stage 3B): migrated subfield ID -> parent field ID
// (builder-generated registry; the same source drives redirects, search and
// the compare shard exclusion). Used only to explain unavailable entries —
// never to substitute the parent record for the subfield.
const MIGRATED_PARENT: Record<string, string> = ((subfieldMigration as any).parents || {}) as Record<string, string>;
function esc(s: any) { return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c] || c)); }
function badgeFor(code: string | null | undefined) {
  if (!code) return '';
  const info = statusInfoFor(code);
  const hint = info.hint ? `<span class="sr-only"> — ${esc(info.hint)}</span>` : '';
  return `<span class="badge ${info.cls}">${esc(info.label)}${hint}</span>`;
}
function href(recHref: string) { return basePath + recHref; }
function linkItem(it: any, note?: string) {
  return `<a href="${esc(href(it.href))}">${esc(it.title)}</a>${note ? ` <span class="small muted">${esc(note)}</span>` : ''}`;
}
function moreLine(total: number, shown: number, recHref: string) {
  if (total <= shown) return '';
  return `<p class="small muted">Showing ${shown} of ${total} — <a href="${esc(href(recHref))}">full list on the record page →</a></p>`;
}
const NA = '<span class="cell-na" role="img" aria-label="Not applicable to this record type">—</span>';
const NOT_REC = '<span class="cell-na" role="img" aria-label="Not recorded in this collection">Not recorded in this collection</span>';
// Iteration 144 (F-06): keep provenance wording inspectable without
// dominating the primary reading path.
function sourceNote(text: string): string {
  return `<details class="small muted"><summary>Source of this wording</summary><span class="cell-kind">${esc(text)}</span></details>`;
}

function parseUrlIds(): string[] | null {
  const p = new URLSearchParams(location.search);
  if (!p.has('ids')) return null;
  const raw = p.get('ids') || '';
  const out: string[] = []; const seen = new Set<string>();
  for (const part of raw.split(',')) {
    let decoded = part;
    try { decoded = decodeURIComponent(part); } catch { decoded = part; }
    const id = decoded.trim();
    if (!id || seen.has(id)) continue;
    seen.add(id); out.push(id);
  }
  return out;
}
function writeUrlIds(list: string[]) {
  const url = new URL(location.href);
  if (list.length) url.searchParams.set('ids', list.join(','));
  else url.searchParams.delete('ids');
  history.replaceState(null, '', url);
}
function validate(candidate: string[]) {
  const known: string[] = []; const unknown: string[] = [];
  for (const id of candidate) {
    if (records && records[id]) known.push(id); else unknown.push(id);
  }
  truncatedUrl = known.length > maxItems;
  unknownIds = unknown;
  return known.slice(0, maxItems);
}
function announce(msg: string) { statusEl.textContent = msg; }

function renderNotices() {
  noticesEl.replaceChildren();
  const a = api();
  const storage = a?.storageState ? a.storageState() : 'local';
  const personalCount = a?.getIds ? a.getIds().length : 0;
  const add = (cls: string, html: string) => {
    const d = document.createElement('div');
    d.className = `panel ${cls} compare-notice`;
    d.innerHTML = html;
    noticesEl.appendChild(d);
    return d;
  };
  if (mode === 'shared') {
    add('info', `<p style="margin:0"><strong>Shared comparison.</strong> You are viewing the records named in the link. Your personal shortlist (${personalCount} of ${maxItems}) is unchanged.</p>`);
  }
  if (storage === 'memory') {
    add('warn', '<p style="margin:0"><strong>Browser storage unavailable.</strong> Shortlist changes are kept for this session only and will not persist after a refresh or restart. The rest of the comparison still works.</p>');
  }
  if (storage === 'malformed') {
    const d = add('warn', '<p style="margin:0"><strong>Saved shortlist could not be read.</strong> The unreadable saved data has not been deleted automatically. You can start fresh below; your browsing history is unaffected.</p><p><button type="button" class="button" data-action="recover">Start fresh — discard unreadable saved data</button></p>');
    d.querySelector('[data-action="recover"]')?.addEventListener('click', () => {
      api()?.recover?.();
      if (mode === 'personal') { viewedIds = validate(api()?.getIds?.() ?? []); }
      renderAll();
      announce('Unreadable saved shortlist discarded. Your shortlist starts empty.');
    });
  }
  if (unknownIds.length) {
    // Iteration 154 (F-09 Stage 3B): migrated subfields get a specific
    // consolidated-into-parent explanation; other unknown IDs keep the
    // generic not-recognised wording. One panel, one prune action.
    const migratedUnknown = unknownIds.filter(id => MIGRATED_PARENT[id]);
    const otherUnknown = unknownIds.filter(id => !MIGRATED_PARENT[id]);
    const plural = unknownIds.length > 1;
    const keepSentence = mode === 'shared'
      ? 'The valid records still compare normally.'
      : plural ? 'They remain saved until you remove them.' : 'It remains saved until you remove it.';
    const headBits: string[] = [];
    if (migratedUnknown.length) headBits.push(`${migratedUnknown.length} subfield${migratedUnknown.length > 1 ? 's' : ''} consolidated into ${migratedUnknown.length > 1 ? 'their' : 'its'} parent field`);
    if (otherUnknown.length) headBits.push(`${otherUnknown.length} entr${otherUnknown.length > 1 ? 'ies' : 'y'} not recognised`);
    const sentences: string[] = [];
    if (migratedUnknown.length) {
      const links = migratedUnknown.map(id => `<a class="mono" href="${esc(basePath + 'fields/' + MIGRATED_PARENT[id] + '/#c-subfields-and-research-topics')}">${esc(id)}</a> → <span class="mono">${esc(MIGRATED_PARENT[id])}</span>`).join(', ');
      sentences.push(`These subfields have been consolidated into their parent fields (Section C) and are no longer separate comparison records: ${links}.`);
    }
    if (otherUnknown.length) {
      sentences.push(`${mode === 'shared' ? 'The link named records that are not in this release' : 'Your saved shortlist names records that are not in this release'} and ${otherUnknown.length > 1 ? 'are' : 'is'} shown nowhere below: <span class="mono" id="unknown-ids"></span>.`);
    }
    const d = add('warn', `<p style="margin:0"><strong>${headBits.join(' · ')}.</strong> ${sentences.join(' ')} ${keepSentence}</p><p><button type="button" class="button" data-action="prune">${mode === 'shared' ? 'Clean the link to valid records only' : 'Remove unavailable entries from my shortlist'}</button></p>`);
    const span = d.querySelector('#unknown-ids');
    if (span) span.textContent = otherUnknown.join(', ');
    d.querySelector('[data-action="prune"]')?.addEventListener('click', () => {
      if (mode === 'personal') api()?.setIds?.(viewedIds);
      else writeUrlIds(viewedIds);
      unknownIds = [];
      renderAll();
      announce('Unavailable entries removed.');
    });
  }
  if (truncatedUrl) {
    add('warn', `<p style="margin:0"><strong>Comparison trimmed.</strong> The link listed more than ${maxItems} records; showing the first ${maxItems} only, so the comparison stays readable.</p>`);
  }
}

function renderList() {
  listEl.replaceChildren();
  const n = viewedIds.length;
  countEl.textContent = n ? `(${n} of ${maxItems})` : '';
  emptyEl.hidden = n > 0;
  copyBtn.disabled = n === 0;
  clearBtn.disabled = n === 0;
  clearBtn.textContent = mode === 'shared' ? 'Clear this comparison' : 'Clear shortlist';
  saveBtn.hidden = !(mode === 'shared' && n > 0);
  if (!records) return;
  for (const id of viewedIds) {
    const rec = records[id]; if (!rec) continue;
    const li = document.createElement('li');
    const span = document.createElement('span');
    span.innerHTML = `<a href="${esc(href(rec.href))}">${esc(rec.title)}</a> <span class="badge primary">${esc(TYPE_LABELS[rec.type] || rec.type)}</span>`;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'button compare-remove';
    btn.textContent = 'Remove';
    btn.setAttribute('aria-label', `Remove ${rec.title.length > 90 ? rec.title.slice(0, 90) + '…' : rec.title} from ${mode === 'shared' ? 'this comparison' : 'your shortlist'}`);
    btn.addEventListener('click', () => removeId(id));
    li.append(span, btn);
    listEl.appendChild(li);
  }
}

function removeId(id: string) {
  if (mode === 'personal') {
    api()?.setIds?.(viewedIds.filter(x => x !== id));
    viewedIds = validate(api()?.getIds?.() ?? []);
  } else {
    viewedIds = viewedIds.filter(x => x !== id);
    writeUrlIds(viewedIds);
  }
  renderAll();
  const heading = document.getElementById('sl-heading');
  heading?.focus();
  announce(`Removed. ${viewedIds.length} item${viewedIds.length === 1 ? '' : 's'} remaining.`);
}

// Iteration 58 (AUD57-03): nested-comparison deduplication.
// Parent-mode cells (data registered for the parent field) collapse
// to a compact reference when the parent field column — or an
// earlier sibling sharing the same parent — already shows the full
// list. Exact-duplicate direct cells collapse only when the earlier
// column is an ancestor of this record. Direct evidence is never
// hidden behind a reference to a non-ancestor, and references name
// their target column. Researchers parent cells stay full (short,
// and they carry the browse link).
function cellId(ctx: any, rec: any) { return `cmpc-r${ctx.rowIdx}-${rec.id}`; }
function isAncestor(a: any, b: any): boolean {
  if (!a || !b) return false;
  if (a.type === 'field' && b.parentField?.id === a.id) return true;
  if (a.type === 'topic' && b.parentTopic?.id === a.id) return true;
  return false;
}
function sigOf(ids: string[]): string { return [...new Set(ids)].sort().join('|'); }
function parentColRef(ctx: any, rec: any, label: string): string | null {
  const pf = rec.parentField;
  if (!pf || !ctx) return null;
  const parentRec = ctx.byId?.[pf.id];
  if (parentRec && ctx.colSet.has(pf.id)) {
    return `<p class="small muted" style="margin:2px 0">Same ${esc(label)} as the parent field column — <a href="#${esc(cellId(ctx, parentRec))}">${esc(parentRec.title)} (parent field)</a>. Registered for the parent field, not directly for this record; see that column.</p>`;
  }
  const firstId = ctx.parentRendered.get(pf.id);
  if (firstId && firstId !== rec.id) {
    const firstRec = ctx.byId?.[firstId];
    if (firstRec) {
      return `<p class="small muted" style="margin:2px 0">Same parent-field ${esc(label)} as <a href="#${esc(cellId(ctx, firstRec))}">${esc(firstRec.title)}</a> — context from ${esc(firstRec.parentField?.title || pf.title)}, not direct evidence for this record.</p>`;
    }
  }
  ctx.parentRendered.set(pf.id, rec.id);
  return null;
}
function exactRef(ctx: any, rec: any, sig: string, label: string, display: string): string | null {
  if (!ctx || !sig) return null;
  const hit = ctx.sigRendered.find((s: any) => s.sig === sig && isAncestor(s.rec, rec));
  if (!hit) return null;
  return `<p class="small muted" style="margin:2px 0">Same ${esc(label)} as <a href="#${esc(cellId(ctx, hit.rec))}">${esc(hit.rec.title)}</a>: ${esc(display)}.</p>`;
}
function rememberSig(ctx: any, rec: any, sig: string) {
  if (ctx && sig) ctx.sigRendered.push({ sig, rec });
}

function relCell(rel: any, kindLabel: string, pluralLabel: string, rec: any, ctx?: any) {
  if (!rel) return NA;
  if (rel.parent?.length && ctx) {
    const pref = parentColRef(ctx, rec, pluralLabel);
    if (pref) return pref;
  }
  const directSig = sigOf([...(rel.registered || []), ...(rel.docOnly || [])].map((it: any) => it.id));
  if (directSig && ctx) {
    const names = [...(rel.registered || []), ...(rel.docOnly || [])].map((it: any) => it.title).join(' · ');
    const eref = exactRef(ctx, rec, directSig, `${pluralLabel} (registered/document-named)`, names);
    if (eref) return eref;
  }
  const groups: string[] = [];
  const list = (items: any[]) => `<ul>${items.map(it => `<li>${linkItem(it, it.note)}</li>`).join('')}</ul>`;
  if (rel.registered?.length) groups.push(`<p class="small muted" style="margin:2px 0">Registered — ${kindLabel.toLowerCase()} relations</p>${list(rel.registered)}${moreLine(rel.registeredTotal || 0, rel.registered.length, rec.href)}`);
  if (rel.docOnly?.length) groups.push(`<p class="small muted" style="margin:2px 0">Also named in field documents (not registered relations)</p>${list(rel.docOnly)}${moreLine(rel.docOnlyTotal || 0, rel.docOnly.length, rec.href)}`);
  if (rel.parent?.length) groups.push(`<p class="small muted" style="margin:2px 0">Parent field (registered for ${esc(rec.parentField?.title || 'the parent field')}, not directly for this record)</p>${list(rel.parent)}${moreLine(rel.parentTotal || 0, rel.parent.length, rec.parentField?.href || rec.href)}`);
  if (!groups.length) {
    const applicable = rec.type === 'field' || rec.type === 'subfield' || rec.type === 'topic' || rec.type === 'question';
    return applicable ? NOT_REC : NA;
  }
  rememberSig(ctx, rec, directSig);
  return groups.join('');
}

function placeCell(rec: any) {
  const lines: string[] = [`<span class="badge primary">${esc(TYPE_LABELS[rec.type] || rec.type)}</span>`];
  if (rec.domain) lines.push(`Domain: <a href="${esc(href('domains/' + rec.domain.id + '/'))}">${esc(rec.domain.name)}</a>`);
  if (rec.parentField) lines.push(`Parent field: ${linkItem(rec.parentField)}`);
  if (rec.parentTopic) lines.push(`Topic: ${linkItem(rec.parentTopic)}`);
  if (rec.kindCode && rec.kindCode !== 'other') lines.push(`<span class="small muted">Vocabulary kind: ${esc(humanize(rec.kindCode))}</span>`);
  if (rec.type === 'field') lines.push(`<span class="small muted">A field is a documented area of chemical engineering research in this collection.</span>`);
  return lines.join('<br />');
}

function coversCell(rec: any) {
  const c = rec.covers || { kind: 'none', text: '' };
  const kindLabels: Record<string, string> = {
    sectionA: 'Opening of the field document (§A), excerpt — full text on the record page',
    scopeDesign: 'Short scope phrase as recorded in the release data',
    sectionC: 'Wording from §C of the parent field document, as recorded',
    definition: 'Definition as recorded in the vocabulary',
    scopePhrase: 'Short scope phrase as recorded — no fuller definition in the vocabulary',
    fragmentScope: 'Scope sentence from the explanation shown on the record page',
    description: 'Topic description as recorded',
    statement: 'Recorded question wording',
  };
  if (!c.text) return NOT_REC;
  let html = `<p style="margin:0">${esc(c.text)}</p>${sourceNote(kindLabels[c.kind] || 'As recorded')}`;
  if (c.kind === 'sectionA' && c.note) html += `<details class="small muted"><summary>Short scope as recorded</summary><p style="margin:4px 0 0">${esc(c.note)}</p></details>`;
  return html;
}

function statusCell(rec: any) {
  if (rec.type === 'field') return rec.docStatusCode ? badgeFor(rec.docStatusCode) : NOT_REC;
  if (rec.type === 'question') return rec.questionStatusCode ? `${badgeFor(rec.questionStatusCode)} <span class="small muted">— check the linked sources below before treating this as an open problem.</span>` : NOT_REC;
  return NA;
}

function purposeCell(rec: any) {
  if (rec.type !== 'method' && rec.type !== 'technology') return NA;
  if (!rec.purpose?.text) return NOT_REC;
  const labels: Record<string, string> = {
    educational: 'From the promoted educational explanation on the record page (excerpt)',
    fragment: 'From the fragment-draft explanation on the record page (excerpt)',
    vocabulary: 'From the vocabulary explanation on the record page (excerpt)',
  };
  return `<p style="margin:0">${esc(rec.purpose.text)}</p>${sourceNote(labels[rec.purpose.kind] || 'As recorded on the record page')}`;
}

function registeringCell(rec: any) {
  if (rec.type !== 'method' && rec.type !== 'technology') return NA;
  const rf = rec.registeringFields;
  const groups: string[] = [];
  const list = (items: any[]) => `<ul>${items.map(it => `<li>${linkItem(it, it.note)}</li>`).join('')}</ul>`;
  if (rf.registered?.length) groups.push(`<p class="small muted" style="margin:2px 0">Registered in the relation table</p>${list(rf.registered)}${moreLine(rf.registeredTotal || 0, rf.registered.length, rec.href)}`);
  if (rf.docOnly?.length) groups.push(`<p class="small muted" style="margin:2px 0">Also named in field documents (not registered)</p>${list(rf.docOnly)}${moreLine(rf.docOnlyTotal || 0, rf.docOnly.length, rec.href)}`);
  return groups.length ? groups.join('') : NOT_REC;
}

function topicsCell(rec: any, ctx?: any) {
  const t = rec.topics;
  if (!t || !t.mode) return NA;
  if (!t.items?.length) return NOT_REC;
  if (t.mode === 'parent' && ctx) {
    const pref = parentColRef(ctx, rec, 'topics');
    if (pref) return pref;
  }
  const tsig = sigOf((t.items || []).map((it: any) => it.id));
  if (ctx && t.mode !== 'parent') {
    const eref = exactRef(ctx, rec, tsig, 'topics', (t.items || []).map((it: any) => it.title).join(' · '));
    if (eref) return eref;
  }
  const prefix = t.mode === 'parent'
    ? `<p class="small muted" style="margin:2px 0">Parent-field topics (registered for ${esc(rec.parentField?.title || 'the parent field')})</p>`
    : t.mode === 'siblings' ? `<p class="small muted" style="margin:2px 0">Other topics in ${esc(rec.parentField?.title || 'the same field')}</p>` : '';
  rememberSig(ctx, rec, tsig);
  return `${prefix}<ul>${t.items.map((it: any) => `<li>${linkItem(it)}</li>`).join('')}</ul>${moreLine(t.total || 0, t.items.length, rec.href)}`;
}

function questionsCell(rec: any, ctx?: any) {
  const q = rec.questions;
  if (!q || !q.mode) return NA;
  if (!q.items?.length) return NOT_REC;
  if (q.mode === 'parent' && ctx) {
    const pref = parentColRef(ctx, rec, 'questions');
    if (pref) return pref;
  }
  const qsig = sigOf((q.items || []).map((it: any) => it.id));
  if (ctx && q.mode !== 'parent') {
    const first = (q.items || [])[0];
    const firstShort = first ? (first.title.length > 80 ? first.title.slice(0, 80).replace(/\s+\S*$/, '') + '…' : first.title) : '';
    const eref = exactRef(ctx, rec, qsig, 'questions', `${q.items.length} question${q.items.length === 1 ? '' : 's'} incl. “${firstShort}”`);
    if (eref) return eref;
  }
  const prefix = q.mode === 'parent'
    ? `<p class="small muted" style="margin:2px 0">Parent-field questions (context only)</p>`
    : q.mode === 'siblings' ? `<p class="small muted" style="margin:2px 0">Other questions in this topic</p>` : '';
  const items = q.items.map((it: any) => `<li><a href="${esc(href(it.href))}">${esc(it.title)}</a> ${badgeFor(it.statusCode)}</li>`).join('');
  rememberSig(ctx, rec, qsig);
  return `${prefix}<ul>${items}</ul>${moreLine(q.total || 0, q.items.length, rec.href)}`;
}

function applicationsCell(rec: any, ctx?: any) {
  if (rec.type === 'method' || rec.type === 'technology') {
    if (!rec.applicationsText) return NOT_REC;
    return `<p style="margin:0">${esc(rec.applicationsText)}</p>${sourceNote('Where it appears — explanation text (excerpt)')}`;
  }
  const a = rec.applications;
  if (!a?.mode) return NA;
  // Iteration 61 (AUD60-02): §F excerpt from the field document sits
  // below the registered application areas when present.
  const fText = rec.type === 'field' && rec.applicationsText
    ? `<p class="small" style="margin:6px 0 0"><span class="small muted">From §F of the field document:</span> ${esc(rec.applicationsText)}</p>`
    : '';
  if (!a.items?.length) return fText || NOT_REC;
  if (a.mode === 'parent' && ctx) {
    const pref = parentColRef(ctx, rec, 'application areas');
    if (pref) return pref;
  }
  const asig = sigOf((a.items || []).map((it: any) => it.id));
  if (ctx && a.mode !== 'parent') {
    const eref = exactRef(ctx, rec, asig, 'application areas', (a.items || []).map((it: any) => it.title).join(' · '));
    if (eref) return eref;
  }
  const prefix = a.mode === 'parent'
    ? `<p class="small muted" style="margin:2px 0">Application areas named for the parent field</p>` : '';
  rememberSig(ctx, rec, asig);
  return `${prefix}<ul>${a.items.map((it: any) => `<li><a href="${esc(href(it.href))}">${esc(it.title)}</a></li>`).join('')}</ul>${moreLine(a.total || 0, a.items.length, rec.href)}${fText}`;
}

function researchersCell(rec: any) {
  const r = rec.researchers;
  if (!r) return NA;
  if (r.mode === 'direct') {
    if (!r.total) return '<p style="margin:0">No researcher is mapped to this field in the current evidence — a coverage fact, not a judgement.</p>';
    const counts = Object.entries(r.byTier || {}).map(([code, n]) => `${esc(tierLabel(code))} ×${n}`).join(' · ');
    const items = (r.items || []).map((it: any) => `<li><a href="${esc(href(it.href))}">${esc(it.title)}</a> <span class="small muted">(${esc(tierLabel(it.tierCode || ''))})</span></li>`).join('');
    return `<p class="small muted" style="margin:2px 0">${r.total} researcher–field link${r.total === 1 ? '' : 's'}${counts ? ` — ${counts}` : ''}. Tiers state recorded evidence strength, not supervision or endorsement.</p><ul>${items}</ul>${moreLine(r.total, (r.items || []).length, rec.href)}`;
  }
  if (r.mode === 'parent') {
    const pf = rec.parentField;
    if (!pf) return NOT_REC;
    return `<p style="margin:0">${r.total || 0} researcher${(r.total || 0) === 1 ? '' : 's'} mapped to the parent field <a href="${esc(href(pf.href))}">${esc(pf.title)}</a> — parent-field context, not direct evidence for this record. <a href="${esc(href('faculty/?field=' + pf.id))}">Browse them →</a></p>`;
  }
  // viaFields (methods/technologies)
  return `<p style="margin:0">Researchers are mapped to fields in this collection, not directly to ${rec.type === 'method' ? 'methods' : 'technologies'}. See “Fields registering this record” above — no expertise is inferred for this record itself.</p>`;
}

function statusCountsText(counts: Record<string, number>) {
  const parts = Object.entries(counts || {}).map(([code, n]) => `${esc(statusInfoFor(code).label)} ×${n}`);
  return parts.length ? ` Statuses: ${parts.join(' · ')}.` : ' No evidence assessment is recorded for these claims.';
}
function claimsSampleHtml(rec: any) {
  if (!rec.claimsSample?.length) return '';
  const items = rec.claimsSample.map((c: any) => `<li><a href="${esc(href(c.href))}">${esc(c.title)}</a> ${badgeFor(c.statusCode)}</li>`).join('');
  const label = rec.type === 'question' ? 'Example claims for its topic:' : 'Example linked claims:';
  return `<p class="small muted" style="margin:6px 0 2px">${label}</p><ul>${items}</ul>`;
}

function plural(n: number, one: string, many: string) { return n === 1 ? one : many; }

function evidenceCell(rec: any) {
  const e = rec.evidence || {};
  if (rec.type === 'field') {
    return `<p style="margin:0">${e.linkedClaims || 0} linked ${plural(e.linkedClaims || 0, 'claim', 'claims')} (${e.directClaims || 0} direct + ${e.subfieldClaims || 0} against its subfields); ${e.linkedSources || 0} linked ${plural(e.linkedSources || 0, 'source', 'sources')}.${statusCountsText(e.statusCounts)}</p>${claimsSampleHtml(rec)}`;
  }
  if (rec.type === 'subfield') {
    if (!e.directClaims) return `<p style="margin:0">No claim is registered directly against this subfield in this collection — a coverage fact, not a judgement that the area is unimportant. Parent-field material elsewhere in this table is context only.</p>`;
    return `<p style="margin:0">${e.directClaims} claim${e.directClaims === 1 ? '' : 's'} registered directly for this subfield; ${e.directSources || 0} sources cited by them.${statusCountsText(e.statusCounts)}</p>${claimsSampleHtml(rec)}`;
  }
  if (rec.type === 'method' || rec.type === 'technology') {
    const expl = rec.explanationKind === 'promoted' ? 'A promoted educational explanation is shown on the record page.'
      : rec.explanationKind === 'fragment' ? 'A fragment-draft explanation is shown on the record page.'
      : rec.explanationKind === 'vocabulary' ? 'A vocabulary explanation is shown on the record page.'
      : rec.covers?.kind === 'scopePhrase' ? 'Only a short scope phrase is recorded (see “What it covers”).' : 'Explanation coverage is as shown on the record page.';
    return `<p style="margin:0">${e.vocabSources || 0} ${plural(e.vocabSources || 0, 'source', 'sources')} recorded in the vocabulary entry; ${e.registeringFields || 0} ${plural(e.registeringFields || 0, 'field registers', 'fields register')} this ${rec.type}; ${e.docOnlyFields || 0} more field ${plural(e.docOnlyFields || 0, 'document names', 'documents name')} it without a registered relation. No claim is registered directly against ${rec.type}s in this collection (claims target fields, subfields and topics). ${expl}</p>`;
  }
  if (rec.type === 'topic') {
    return `<p style="margin:0">${e.questions || 0} registered ${plural(e.questions || 0, 'question', 'questions')}; ${e.directClaims || 0} ${plural(e.directClaims || 0, 'claim targets', 'claims target')} this topic; ${e.sources || 0} ${plural(e.sources || 0, 'source', 'sources')}.${statusCountsText(e.statusCounts)}</p>${claimsSampleHtml(rec)}`;
  }
  // question
  return `<p style="margin:0">${e.sources || 0} ${plural(e.sources || 0, 'source', 'sources')} registered for this question; ${e.topicClaims || 0} ${plural(e.topicClaims || 0, 'claim targets', 'claims target')} its topic.${claimsSampleHtml(rec)}<span class="cell-kind">Check the linked sources before treating the question as an open problem.</span></p>`;
}

function sourcesCell(rec: any) {
  const s = rec.sources;
  if (!s) return NA;
  if (!s.total) return NOT_REC;
  if (!s.items?.length) return `<p style="margin:0">${s.total} sources — <a href="${esc(href(rec.href))}">listed on the record page →</a></p>`;
  return `<ul>${s.items.map((it: any) => `<li>${linkItem(it)}</li>`).join('')}</ul>${moreLine(s.total || 0, s.items.length, rec.href)}`;
}

function trendsCell(rec: any) {
  if (rec.type !== 'field') return NA;
  const t = rec.trends;
  if (!t?.items?.length) return NOT_REC;
  const items = t.items.map((it: any) => `<li><a href="${esc(href(it.href))}">${esc(it.title)}</a> ${badgeFor(it.statusCode)}</li>`).join('');
  return `<ul>${items}</ul>${moreLine(t.total || 0, t.items.length, rec.href)}`;
}

function relatedFieldsCell(rec: any) {
  if (rec.type !== 'field') return NA;
  const r = rec.relatedFields;
  if (!r?.items?.length) return NOT_REC;
  return `<ul>${r.items.map((it: any) => `<li>${linkItem(it)}</li>`).join('')}</ul>${moreLine(r.total || 0, r.items.length, rec.href)}`;
}

function limitationsCell(rec: any) {
  if ((rec.type === 'method' || rec.type === 'technology') && rec.limitationsText) {
    return `<p style="margin:0">${esc(rec.limitationsText)}</p><details class="small muted"><summary>Source of this wording</summary><span class="cell-kind">Limitations as recorded in the explanation on the record page (excerpt) — <a href="${esc(href(rec.href))}">record page →</a></span></details>`;
  }
  const page = `<a href="${esc(href(rec.href))}">record page</a>`;
  if (rec.type === 'field') {
    // Iteration 61 (AUD60-02): headline limitations excerpted verbatim
    // from §G of the field document at build time. Absent only when the
    // document section yields no usable prose.
    if (rec.limitationsText) {
      return `<p style="margin:0">${esc(rec.limitationsText)}</p><details class="small muted"><summary>Source of this wording</summary><span class="cell-kind">Headline limitations from §G of the field document (excerpt) — <a href="${esc(href(rec.href))}">record page →</a></span></details>`;
    }
    return rec.docStatusCode === 'PARTIAL'
      ? `<p style="margin:0">Documentation partial: the scientific core is documented, but some subfields, industrial-scale data or recent sources are still unavailable in this collection. See the scope notes on the ${page}.</p>`
      : `<p style="margin:0">No limitation text could be excerpted from this field's document (§G) — see the scope and evidence notes on the ${page}.</p>`;
  }
  if (rec.type === 'subfield' && !(rec.evidence?.directClaims)) {
    return `<p style="margin:0">Direct-evidence gap: no claim is registered for this subfield in this collection (coverage fact). Parent-field context in this table is not direct evidence.</p>`;
  }
  if (rec.type === 'question') {
    return `<p style="margin:0">An open question is not the same as a documented engineering limitation. No limitation text is recorded for this question — see the ${page} and its linked sources.</p>`;
  }
  return `<p style="margin:0">No limitation text is recorded as structured comparison data for this record — see the ${page}.</p>`;
}

// Iteration 144 (F-06): plain-language synthesis before the detailed matrix,
// derived only from registered comparison-index fields (no new claims).
function renderLead(recs: any[]) {
  if (!recs.length) { leadEl.hidden = true; leadEl.innerHTML = ''; return; }
  leadEl.hidden = false;
  const fields = recs.filter(r => r.type === 'field');
  let html = '<section class="panel info" aria-labelledby="cmp-lead-heading"><h3 id="cmp-lead-heading">In plain terms</h3>';
  if (fields.length >= 2) {
    const common = (get: (r: any) => string[]) => {
      const sets = fields.map(f => new Set(get(f)));
      return [...sets[0]].filter(t => sets.every(s => s.has(t)));
    };
    const shared = [
      ...common(r => (r.methods?.registered || []).map((x: any) => x.title)),
      ...common(r => (r.technologies?.registered || []).map((x: any) => x.title)),
      ...common(r => (r.applications?.items || []).map((x: any) => x.title)),
    ];
    html += '<p><strong>What they share:</strong> ';
    html += shared.length
      ? `${esc([...new Set(shared)].slice(0, 4).join('; '))} ${shared.length === 1 ? 'is' : 'are'} recorded in common across these fields.`
      : 'No shared registered methods, technologies or application areas are recorded for all selected fields; any overlap outside those records is not asserted here.';
    html += '</p>';
    const missingOverview = fields.some(f => !f.covers?.text && !f.covers?.note);
    html += '<p><strong>How the research differs:</strong></p><ul class="clean">';
    for (const f of fields) {
      const stmt = f.covers?.text || f.covers?.note || '';
      html += `<li><strong>${esc(f.title)}</strong>: ${stmt ? esc(stmt) : 'No recorded overview is available here — see the linked field page.'}</li>`;
    }
    html += '</ul>';
    if (fields.length <= 3) {
      const qLinks = fields.map(f => f.questions?.items?.[0]).filter(Boolean);
      if (qLinks.length === fields.length) {
        html += '<p class="small"><strong>Representative research questions:</strong> ' + fields.map((f, i) =>
          `<strong>${esc(f.title)}</strong>: <a href="${esc(href(qLinks[i].href))}">${esc(qLinks[i].title)}</a>`).join(' · ') + '</p>';
      }
    }
    if (missingOverview) html += '<p class="small muted">This collection does not record overview text for every selected field, so the distinction above is incomplete; check the linked field pages.</p>';
    html += '<p class="small muted">Each overview above is quoted from the field\'s recorded §A description in this collection. No field is ranked above another; the dimensions below show the registered methods, topics, questions, researchers and evidence behind these descriptions.</p>';
  } else {
    html += `<p><strong>Selected for comparison:</strong> ${recs.map(r => `<a href="${esc(href(r.href))}">${esc(r.title)}</a>`).join(' · ')}. The dimensions below show only what this collection records for each item; no scientific distinction is inferred where structured evidence is absent.</p>`;
  }
  html += '</section>';
  leadEl.innerHTML = html;
}

function renderTable() {
  const recs = viewedIds.map(id => records?.[id]).filter(Boolean) as any[];
  loadingEl.hidden = true;
  if (!records) { wrapEl.hidden = true; leadEl.hidden = true; return; }
  errorEl.hidden = true;
  cmpEmptyEl.hidden = recs.length > 0;
  promptEl.hidden = !(recs.length === 1);
  wrapEl.hidden = recs.length === 0;
  renderLead(recs);
  headEl.replaceChildren();
  bodyEl.replaceChildren();
  if (!recs.length) return;
  const headRow = document.createElement('tr');
  const corner = document.createElement('th');
  corner.setAttribute('scope', 'col');
  corner.innerHTML = '<span class="small muted">Record</span>';
  headRow.appendChild(corner);
  for (const rec of recs) {
    const th = document.createElement('th');
    th.setAttribute('scope', 'col');
    th.innerHTML = `<a href="${esc(href(rec.href))}">${esc(rec.title)}</a> <span class="badge primary">${esc(TYPE_LABELS[rec.type] || rec.type)}</span> <button type="button" class="button col-remove" data-remove="${esc(rec.id)}" aria-label="Remove ${esc(rec.title.length > 90 ? rec.title.slice(0, 90) + '…' : rec.title)} from the comparison">Remove</button>`;
    headRow.appendChild(th);
  }
  headEl.appendChild(headRow);
  headEl.querySelectorAll<HTMLButtonElement>('[data-remove]').forEach(b => {
    b.addEventListener('click', () => removeId(b.getAttribute('data-remove')!));
  });

  const has = (fn: (r: any) => boolean) => recs.some(fn);
  const rows: { label: string; fn: (r: any, ctx?: any) => string; show: boolean }[] = [
    { label: 'Place in the collection', fn: placeCell, show: true },
    { label: 'What it covers', fn: coversCell, show: true },
    { label: 'Documentation or question status', fn: statusCell, show: has(r => r.type === 'field' || r.type === 'question') },
    { label: 'Purpose in research use', fn: purposeCell, show: has(r => r.type === 'method' || r.type === 'technology') },
    { label: 'Methods', fn: (r, ctx) => relCell(r.methods, 'Method', 'methods', r, ctx), show: has(r => (r.methods?.registered?.length || r.methods?.docOnly?.length || r.methods?.parent?.length)) },
    { label: 'Technologies', fn: (r, ctx) => relCell(r.technologies, 'Technology', 'technologies', r, ctx), show: has(r => (r.technologies?.registered?.length || r.technologies?.docOnly?.length || r.technologies?.parent?.length)) },
    { label: 'Fields registering this record', fn: registeringCell, show: has(r => r.type === 'method' || r.type === 'technology') },
    { label: 'Research topics', fn: topicsCell, show: has(r => !!r.topics?.mode) },
    { label: 'Research questions', fn: questionsCell, show: has(r => !!r.questions?.mode) },
    { label: 'Applications / where it appears', fn: applicationsCell, show: has(r => r.type === 'method' || r.type === 'technology' || !!r.applications?.mode) },
    { label: 'Connected researchers', fn: researchersCell, show: true },
    { label: 'Evidence in this collection', fn: evidenceCell, show: true },
    { label: 'Sources', fn: sourcesCell, show: has(r => !!r.sources) },
    { label: 'Related fields', fn: relatedFieldsCell, show: has(r => r.type === 'field') },
    { label: 'Trend signals', fn: trendsCell, show: has(r => r.type === 'field') },
    { label: 'Limitations & gaps', fn: limitationsCell, show: true },
  ];
  let rowIdx = -1;
  for (const row of rows) {
    if (!row.show) continue;
    rowIdx++;
    const ctx: any = { byId: records, colSet: new Set(viewedIds), rowIdx, parentRendered: new Map(), sigRendered: [] };
    const tr = document.createElement('tr');
    const th = document.createElement('th');
    th.scope = 'row';
    th.className = 'row-label';
    th.textContent = row.label;
    tr.appendChild(th);
    for (const rec of recs) {
      const td = document.createElement('td');
      td.id = cellId(ctx, rec);
      td.tabIndex = -1;
      // Iteration 79 (I78-F04): record heading repeated in every cell;
      // hidden on desktop (thead carries it), shown as the card
      // heading when the table stacks on narrow viewports.
      td.innerHTML = `<span class="cmp-cell-head">${esc(rec.title)}</span>` + row.fn(rec, ctx);
      tr.appendChild(td);
    }
    bodyEl.appendChild(tr);
  }
  updateScrollCue();
}

// Iteration 58 (AUD57-04): horizontal-scroll discoverability.
// Hint + edge shadow appear only while the table actually overflows
// (and the shadow clears at the right edge); nothing is overlaid
// permanently and keyboard users can Tab into the scroll region.
const scrollHintEl = document.getElementById('cmp-scroll-hint');
const tableWrapEl = document.querySelector('.compare-table-wrap') as HTMLElement | null;
function updateScrollCue() {
  const w = tableWrapEl;
  if (!w || !scrollHintEl) return;
  const overflow = w.scrollWidth > w.clientWidth + 4;
  scrollHintEl.hidden = !overflow;
  const canRight = overflow && w.scrollLeft < w.scrollWidth - w.clientWidth - 4;
  w.classList.toggle('can-scroll-right', canRight);
}
tableWrapEl?.addEventListener('scroll', updateScrollCue, { passive: true });
window.addEventListener('resize', updateScrollCue);
// Keyboard pan for the focused scroll region (Chromium does not
// arrow-scroll a plain div reliably; Tab through cell controls
// also scrolls the region natively on focus).
tableWrapEl?.addEventListener('keydown', (ev) => {
  if (ev.key !== 'ArrowRight' && ev.key !== 'ArrowLeft') return;
  ev.preventDefault();
  tableWrapEl.scrollBy({ left: ev.key === 'ArrowRight' ? 180 : -180 });
});

function renderAll() {
  renderNotices();
  renderList();
  renderTable();
}

function openConfirm(title: string, text: string, confirmLabel: string, action: () => void) {
  confirmTitle.textContent = title;
  confirmText.textContent = text;
  confirmYes.textContent = confirmLabel;
  confirmAction = action;
  if (typeof dialog.showModal === 'function') dialog.showModal();
  else { action(); }
}
confirmYes.addEventListener('click', () => {
  dialog.close();
  const a = confirmAction; confirmAction = null;
  a?.();
});
confirmNo.addEventListener('click', () => dialog.close());

clearBtn.addEventListener('click', () => {
  if (mode === 'personal') {
    openConfirm('Clear your shortlist?', `This removes all ${viewedIds.length} saved record${viewedIds.length === 1 ? '' : 's'} from this browser. The records themselves are unaffected.`, 'Clear shortlist', () => {
      api()?.clear?.();
      viewedIds = validate(api()?.getIds?.() ?? []);
      renderAll();
      announce('Shortlist cleared.');
      document.getElementById('sl-heading')?.focus();
    });
  } else {
    openConfirm('Clear this comparison?', `This empties the shared comparison you are viewing (${viewedIds.length} record${viewedIds.length === 1 ? '' : 's'}). Your personal shortlist is not changed.`, 'Clear comparison', () => {
      viewedIds = [];
      writeUrlIds([]);
      renderAll();
      announce('Shared comparison cleared. Your personal shortlist is unchanged.');
      document.getElementById('sl-heading')?.focus();
    });
  }
});

saveBtn.addEventListener('click', () => {
  const personal = api()?.getIds?.() ?? [];
  openConfirm('Save as my shortlist?', `Replace your saved shortlist (${personal.length} item${personal.length === 1 ? '' : 's'}) with this comparison (${viewedIds.length} item${viewedIds.length === 1 ? '' : 's'})?`, 'Save comparison', () => {
    api()?.setIds?.(viewedIds);
    mode = 'personal';
    writeUrlIds([]);
    viewedIds = validate(api()?.getIds?.() ?? []);
    renderAll();
    announce('Comparison saved as your shortlist.');
  });
});

copyBtn.addEventListener('click', async () => {
  const url = new URL(location.href);
  url.search = '';
  url.searchParams.set('ids', viewedIds.join(','));
  const text = url.href;
  try {
    await navigator.clipboard.writeText(text);
    copyRow.hidden = true;
    announce('Comparison link copied. It contains record IDs only.');
  } catch {
    copyInput.value = text;
    copyRow.hidden = false;
    copyInput.select();
    announce('Copy the link from the box below.');
  }
});

window.addEventListener('cerl:shortlist-change', () => {
  if (mode === 'personal' && records) {
    const seq = ++loadSeq;
    const cand = api()?.getIds?.() ?? [];
    void ensureTypesFor(cand).then(() => {
      if (seq !== loadSeq) return;
      viewedIds = validate(cand);
      renderAll();
    }).catch(() => { if (seq === loadSeq) renderAll(); });
    return;
  }
  renderAll();
});
window.addEventListener('cerl:shortlist-full', () => {
  announce(`Your shortlist already holds ${maxItems} records (the maximum). Remove one on this page or on a record page before adding another.`);
});
window.addEventListener('popstate', () => {
  if (!records) return;
  const seq = ++loadSeq;
  const fromUrl = parseUrlIds();
  const cand = fromUrl !== null ? fromUrl : (api()?.getIds?.() ?? []);
  void ensureTypesFor(cand).then(() => {
    if (seq !== loadSeq) return;
    mode = fromUrl !== null ? 'shared' : 'personal';
    viewedIds = validate(cand);
    renderAll();
  }).catch(() => { if (seq === loadSeq) renderAll(); });
});

async function loadIndex() {
  loadingEl.hidden = false;
  errorEl.hidden = true;
  try {
    const res = await fetch(basePath + 'compare-index.json');
    if (!res.ok) throw new Error('HTTP ' + res.status);
    const data = await res.json();
    if (typeof data.max === 'number' && data.max > 0) maxItems = data.max;
    records = {};
    loadedTypes.clear();
    if (data.records && !data.shards) {
      // Legacy single-file manifest fallback (pre-shard index).
      records = data.records;
    } else {
      idTypes = data.idTypes || {};
      shardIndex = data.shards || {};
      const fromUrl0 = parseUrlIds();
      const initial = fromUrl0 !== null ? fromUrl0 : (api()?.getIds?.() ?? []);
      await ensureTypesFor(initial);
    }
    const fromUrl = parseUrlIds();
    if (fromUrl !== null) {
      mode = 'shared';
      viewedIds = validate(fromUrl);
    } else {
      mode = 'personal';
      viewedIds = validate(api()?.getIds?.() ?? []);
    }
    renderAll();
  } catch {
    records = null;
    loadingEl.hidden = true;
    wrapEl.hidden = true;
    errorEl.hidden = false;
    renderNotices();
    renderList();
  }
}
document.getElementById('cmp-retry')?.addEventListener('click', () => { void loadIndex(); });
void loadIndex();
