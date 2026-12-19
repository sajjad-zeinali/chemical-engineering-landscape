/**
 * Iteration 56: personal shortlist (client-side only, no account/backend).
 *
 * Storage: localStorage key `cerl-shortlist-v1` holding a JSON array of
 * record IDs in insertion order (max 6). Titles are never stored; they are
 * resolved from the compare index when needed, so a stored list cannot go
 * stale in wording. If storage is unavailable or unreadable the list is
 * kept in memory for the session and reported via `storageState` events;
 * nothing is silently discarded -- the compare page offers an explicit
 * recovery action for malformed data.
 *
 * API: window.CERLShortlist {getIds, has, toggle, setIds, clear, MAX}
 * Events: 'cerl:shortlist-change' {ids, storage} after every change;
 *         'cerl:shortlist-refresh' listeners re-sync toggle buttons
 *         (the Search page dispatches it after rendering result cards).
 * Toggle handling uses one delegated click listener, so dynamically
 * rendered buttons (Search results) work without re-binding.
 */

export const SHORTLIST_KEY = 'cerl-shortlist-v1';
export const SHORTLIST_MAX = 6;

type StorageState = 'local' | 'memory' | 'malformed';

let ids: string[] = [];
let storageState: StorageState = 'local';
let memoryOnly = false;

const live = document.createElement('div');
live.id = 'shortlist-live';
live.className = 'sr-only';
live.setAttribute('aria-live', 'polite');
live.setAttribute('role', 'status');
document.body.appendChild(live);

function announce(message: string) {
  live.textContent = '';
  // Re-setting after a tick lets repeated messages re-announce.
  window.setTimeout(() => { live.textContent = message; }, 30);
}

function shortTitle(title: string): string {
  const t = String(title || '').trim();
  return t.length > 90 ? t.slice(0, 90).replace(/\s+\S*$/, '') + '…' : t;
}

function cleanIds(value: unknown): string[] {
  if (!Array.isArray(value)) return [];
  const seen = new Set<string>();
  const out: string[] = [];
  for (const v of value) {
    if (typeof v !== 'string') continue;
    const id = v.trim();
    if (!id || seen.has(id)) continue;
    seen.add(id);
    out.push(id);
    if (out.length >= SHORTLIST_MAX) break;
  }
  return out;
}

function load(): void {
  try {
    const raw = window.localStorage.getItem(SHORTLIST_KEY);
    if (raw === null) {
      ids = [];
      storageState = 'local';
      return;
    }
    const parsed: unknown = JSON.parse(raw);
    if (!Array.isArray(parsed)) throw new Error('stored value is not an array');
    ids = cleanIds(parsed);
    storageState = 'local';
  } catch {
    // Unreadable or malformed: keep an in-memory list, flag the state so
    // the compare page can offer recovery instead of losing data quietly.
    try {
      const raw = window.localStorage.getItem(SHORTLIST_KEY);
      storageState = raw === null ? 'memory' : 'malformed';
    } catch {
      storageState = 'memory';
    }
    ids = [];
    memoryOnly = true;
  }
}

function save(): void {
  if (memoryOnly) return;
  try {
    window.localStorage.setItem(SHORTLIST_KEY, JSON.stringify(ids));
    if (storageState === 'malformed') storageState = 'local';
  } catch {
    memoryOnly = true;
    if (storageState !== 'malformed') storageState = 'memory';
  }
}

function emit() {
  window.dispatchEvent(new CustomEvent('cerl:shortlist-change', {
    detail: { ids: [...ids], storage: storageState },
  }));
  syncHeader();
  syncButtons();
}

function syncHeader() {
  const n = ids.length;
  for (const el of Array.from(document.querySelectorAll<HTMLElement>('[data-shortlist-count]'))) {
    el.textContent = String(n);
  }
  for (const el of Array.from(document.querySelectorAll<HTMLElement>('[data-shortlist-count-label]'))) {
    el.textContent = `Shortlist: ${n} of ${SHORTLIST_MAX} maximum. Open shortlist and comparison.`;
  }
}

function syncButtons(root: ParentNode = document) {
  for (const btn of Array.from(root.querySelectorAll<HTMLButtonElement>('.shortlist-toggle'))) {
    const id = btn.getAttribute('data-shortlist-id') || '';
    const title = btn.getAttribute('data-shortlist-title') || id;
    const compact = btn.getAttribute('data-compact') === 'true';
    const inside = ids.includes(id);
    btn.setAttribute('aria-pressed', String(inside));
    btn.setAttribute(
      'aria-label',
      `${inside ? 'Remove' : 'Add'} ${shortTitle(title)} ${inside ? 'from' : 'to'} shortlist`,
    );
    btn.textContent = inside
      ? (compact ? '✓ In shortlist' : 'In your shortlist')
      : (compact ? '+ Shortlist' : 'Add to shortlist');
  }
}

function toggle(id: string, title?: string): 'added' | 'removed' | 'full' {
  const label = shortTitle(title || id);
  const at = ids.indexOf(id);
  if (at >= 0) {
    ids.splice(at, 1);
    save();
    announce(`Removed ${label} from your shortlist. ${ids.length} of ${SHORTLIST_MAX} saved.`);
    emit();
    return 'removed';
  }
  if (ids.length >= SHORTLIST_MAX) {
    announce(`Your shortlist is full (${SHORTLIST_MAX} items). Remove one before adding ${label}.`);
    window.dispatchEvent(new CustomEvent('cerl:shortlist-full', { detail: { id, ids: [...ids] } }));
    return 'full';
  }
  ids.push(id);
  save();
  announce(`Added ${label} to your shortlist. ${ids.length} of ${SHORTLIST_MAX} saved.`);
  emit();
  return 'added';
}

function setIds(next: string[]): void {
  ids = cleanIds(next);
  save();
  emit();
}

function clearList(): void {
  ids = [];
  save();
  emit();
}

load();

(window as unknown as { CERLShortlist: unknown }).CERLShortlist = {
  getIds: () => [...ids],
  has: (id: string) => ids.includes(id),
  toggle,
  setIds,
  clear: clearList,
  recover: () => {
    try { window.localStorage.removeItem(SHORTLIST_KEY); } catch { /* memory mode */ }
    memoryOnly = false;
    ids = [];
    storageState = 'local';
    save();
    emit();
  },
  refresh: () => syncButtons(),
  storageState: () => storageState,
  MAX: SHORTLIST_MAX,
};

document.addEventListener('click', (ev) => {
  const target = ev.target as HTMLElement | null;
  const btn = target?.closest<HTMLButtonElement>('.shortlist-toggle');
  if (!btn) return;
  const id = btn.getAttribute('data-shortlist-id') || '';
  if (!id) return;
  toggle(id, btn.getAttribute('data-shortlist-title') || id);
});

window.addEventListener('cerl:shortlist-refresh', () => syncButtons());
window.addEventListener('storage', (ev) => {
  if (ev.key !== SHORTLIST_KEY) return;
  load();
  syncHeader();
  syncButtons();
  emit();
});

syncHeader();
syncButtons();
