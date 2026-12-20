# 01 — Fetch/Cache Behavioral Inventory

All entry points traced in code **and** verified at runtime (local `astro preview`, Playwright,
performance-resource log + console capture; §05). `basePath` = `/chemical-engineering-landscape/`.

## Search — `Site/src/scripts/search.ts` (loaded by `pages/search/index.astro`)

| Fetch | Trigger | Cache | On failure |
|---|---|---|---|
| `tier3-contexts.json` (1.9 KB) | Script init, fire-and-forget (l.609) | none (single fetch) | Silent: `.catch(()=>{})`, `r.ok?json:null`; pathway notes simply absent; may re-run search when it arrives |
| `search-index.json` manifest (2.7 KB) | Script init (l.614) | `manifestReady` promise cached **forever** (catch swallows → resolves; `manifest` stays null) | "Index unavailable" panel (l.635); `ensureForRun` re-awaits the settled promise and throws `manifest unavailable` on every run — **no retry path in page** |
| `search-index/<type>.json` ×15 shards | First `run()` needing the type; unfiltered query → **all 15 in parallel** (`Promise.all`, l.96); landing/too-short queries fetch **nothing** (l.536) | `shardPromises[type]` promise + `loadedTypes` set; success short-circuits | **Rejected promise retained** → every later run re-awaits the same rejection; **never re-fetched** (empirically 1 attempt). UI: "Index unavailable" (l.547) |

Race guard: `runSeq` counter discards stale run results. HTTP: shards check `r.ok`; manifest does not (parse error lands in same catch).

## Compare — `Site/src/scripts/compare.ts` (loaded by `pages/compare/index.astro`)

| Fetch | Trigger | Cache | On failure |
|---|---|---|---|
| `compare-index.json` manifest (25 KB) | `loadIndex()` at init (l.737) **and explicit Retry button** (l.736) which resets `records`/`loadedTypes` | none (re-runnable function) | Error panel shown, content hidden; Retry re-fetches manifest + needed shards. Legacy single-file manifest fallback retained (l.708) |
| `compare-index/<type>.json` via manifest `shards` map | `ensureTypesFor(ids)` when viewed ids change (l.36) | `loadedTypes` set only — **no promise cache** | Nothing recorded → next `ensureTypesFor` **re-fetches (retry-by-recompute)**. Batch is all-or-nothing: `Promise.all` rejects → no shards merged |

Race guard: `loadSeq` at callers (l.677/695). HTTP `r.ok` checked for manifest and shards.
Consequence of no promise cache: two overlapping `ensureTypesFor` calls for the same type can
fetch the same shard twice (rendering is seq-guarded; fetching is not deduped).

## Explore — inline script in `Site/src/pages/explore/index.astro`

| Fetch | Trigger | Cache | On failure |
|---|---|---|---|
| `discovery-index.json` (~980 KB: nodes + `edge_shards` map) | **Lazy**: only on Start click or `?path=` deep link (`ensureDiscovery`, l.285) | `discoveryPromise` cached; catch resolves `false` and the settled promise is **retained → failure cached, no retry** (empirically 1 attempt across two Starts) | "Relationship index unavailable" in steps (l.319); Start re-enabled |
| `discovery-edges/<type>.json` (13 shards) | Per trail step, by node type (`ensureTypeEdges`, l.295); `ensurePathEdges` awaits types **sequentially** | `shardPromises[type]`; success merges into `edges` and stays cached | **Evicted**: `.catch(()=>{delete shardPromises[type]; return false})` → next navigation **retries** (empirically: attempt 2 renders trail) |

Note: the inline comment (l.282–283) "Failures are not cached" is accurate for edge shards only;
the discovery-index promise is never reset (see `03_…md` future candidate F-2). No `r.ok` check on
the index fetch (parse failure → same catch). No seq guard; Start button disabled during load.

## Evidence — inline script in `Site/src/pages/evidence/index.astro`

| Fetch | Trigger | Cache | On failure |
|---|---|---|---|
| `evidence-data/<section>.json` ×5 (claims 369 KB … topics 24 KB) | "Show more" button (l.305 path) or filter application needing the section (l.320); **nothing on initial load** (first pages are server-rendered) | `shardPromises[name]` + `shardData[name]` success store | **Rejected promise retained** (no eviction) → never re-fetched. Filtered mode: per-section note "Records could not be loaded; use Search instead." (l.328). Show-more path falls back to server rows |

Race guard: `applySeq`. HTTP `r.ok` checked. Concurrent same-section loads deduped by promise cache.

## Runtime traces (baseline, unchanged code — §05 for method)

| Page | Initial load payloads | After one interaction |
|---|---|---|
| Search | manifest + tier3 only (6 resources total) | query → all 15 shards, once each |
| Compare | manifest only | `?ids=FLD-EN-01,FLD-EN-02` → manifest + `field.json` only |
| Explore | **zero** discovery fetches | Start FLD-EN-01 → `discovery-index.json` + `discovery-edges/field.json` |
| Evidence | **zero** evidence-data fetches | Show more claims → `evidence-data/claims.json` only |
