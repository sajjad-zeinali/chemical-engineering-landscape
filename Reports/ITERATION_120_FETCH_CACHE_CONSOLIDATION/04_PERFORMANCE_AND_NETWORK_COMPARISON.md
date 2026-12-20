# 04 — Performance and Network Comparison

Since Iteration 120 made **no code changes**, pre- and post-change network behavior are identical
by construction; this report instead establishes the measured baseline (the values any future
F-1/F-3 change must be compared against) from the runtime traces in §05.

## Initial-load network cost per target page (payload fetches only)

| Page | On initial load | First interaction |
|---|---|---|
| Search | `search-index.json` (2,666 B) + `tier3-contexts.json` (1,922 B). **No shards.** | Unfiltered query → all 15 `search-index/<type>.json` shards in parallel (largest: claim 732 KB). Depth: type-filtered query → only that shard |
| Compare | `compare-index.json` (25,474 B). **No shards** (no initial ids) | Deep-link `?ids=FLD-EN-01,FLD-EN-02` → `compare-index/field.json` (522 KB) only |
| Explore | **Zero** discovery payloads | Start trail → `discovery-index.json` (980 KB) + one `discovery-edges/<type>.json` (field: 476 KB) |
| Evidence | **Zero** `evidence-data/*` (first pages server-rendered) | Show-more claims → `evidence-data/claims.json` (369 KB) only |

All counts verified via `performance.getEntriesByType('resource')` in Chromium (Playwright);
console errors: **0** on every successful-path check (desktop and 390 px mobile Explore load).

## Repeated / concurrent request counts (success path)

- Search: each shard fetched **exactly once** per session (15 shards = 15 requests on first
  unfiltered query; subsequent queries reuse `loadedTypes`).
- Compare: manifest once; each needed type shard once per `ensureTypesFor` batch that finds it
  unloaded (no in-flight dedup — see F-1).
- Explore: index once; each edge type once (promise-retained); subsequent trail steps reuse.
- Evidence: each section once (`shardData` short-circuit).

## Failure-path request counts (induced-abort tests, §05)

| Scenario | Attempts | UI outcome |
|---|---|---|
| Search `claim.json` aborted | **1** across two different queries | "Index unavailable" persists; no re-fetch |
| Explore `discovery-edges/field.json` aborted once | 2 (retry succeeds) | 1st: "Relationship index unavailable"; 2nd: trail renders |
| Explore `discovery-index.json` aborted | **1** across two Starts | "Relationship index unavailable" persists |

## Build cost

`npm run build` on the unchanged tree: **3,022 pages in 29.9 s** (I118 measured 40.1 s on the
same machine — variance only; no code changed between, so no improvement is claimed).
Generated outputs (`Site/src/data`, `Site/public`, `Site/src/content`) untouched by I120.
