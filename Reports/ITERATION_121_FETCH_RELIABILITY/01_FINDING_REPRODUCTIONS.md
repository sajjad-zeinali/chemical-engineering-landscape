# 01 — Finding Reproductions (pre-fix, measured)

Method: local `astro preview` of the I120-built site; Playwright/Chromium with route
interception (delay/abort) and performance-resource counting. Console clean on success paths.

## F-1 — Compare duplicate concurrent shard requests

Setup: `compare-index/field.json` delayed 2 s. Navigate `?ids=FLD-EN-01` (initial
`ensureTypesFor` starts the field fetch), then at +600 ms push `?ids=FLD-EN-01,FLD-EN-02` and
dispatch `popstate` (second `ensureTypesFor` while the first fetch is still in flight;
`loadedTypes` not yet updated).

**Result pre-fix: `field.json` requested 2 times concurrently** (rendering still correct thanks
to the `loadSeq` guard — the defect is purely duplicate network/parse work).

## F-2 — Explore discovery-index failure cached

Setup (from I120 B11, re-confirmed by code): `discovery-index.json` aborted on every attempt;
click Start twice.

**Result pre-fix: 1 index attempt total.** `ensureDiscovery`'s `.catch(() => false)` stored a
settled-false promise in `discoveryPromise` that was never reset — while edge shards (same file,
`ensureTypeEdges`) correctly evict (`delete shardPromises[type]`) and retry. The inline comment
claimed "Failures are not cached" for both; only the edge half was true.

## F-3 — Search failed shard never retried

Setup: `search-index/claim.json` aborted on every attempt; query `electrolyser`, then change
query to `catalysis` (a second deliberate search).

**Result pre-fix: 1 claim attempt across both queries;** results stuck on "Index unavailable".
`loadShard` retained the rejected promise in `shardPromises[type]` forever (per session).

## Baselines captured for post-fix comparison (success paths, pre-fix)

- Search landing: manifest + tier3 only, zero shards. Query `electrolyser`: **13 results**; with type=field: **1 result**.
- Compare deep link: manifest + needed type shard(s) only.
- Explore landing: zero discovery fetches (desktop and 390 px).
- Evidence: untouched by I121 (no F-item); behavior re-verified unchanged by battery only.
