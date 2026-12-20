# 05 — Performance and Optimization Assessment

All sizes measured on the current tree (raw bytes; gzip-9 shown because GitHub Pages serves compressed responses — raw-byte comparisons overstate wire savings, a nuance I110's localhost measurements did not need but a release decision does).

## 1. Discovery (Explore) — sharding done; remaining payload is the node monolith

| Payload | Raw | Gzip-9 |
|---|---:|---:|
| Main index (`discovery-index.json`: 2,997 nodes + counts + shard map) | 980,286 | 176,284 |
| Edge shards, total (13 files) | 1,492,950 | 50,240 |
| Largest shard (`field.json`) | 475,762 | 15,419 |
| Former monolith at HEAD (2,454,958 B; pre-I99 graph) | — | 234,448 |

Workflow costs (browser-verified in replica, §4 of `04_…md`):

| Workflow | Requests (discovery) | Raw bytes | Reading |
|---|---|---|---|
| Picker page, no start | 0 | 0 | already lazy (I14) |
| Start / deep-link a field (e.g. FLD-EN-01, FLD-PS-05) | 2 (main + that type's shard) | ~1.46 MB | −41% raw vs monolith (I110); **≈−18% gzipped** (234K → 192K) — parse/memory saving is the larger real win |
| Step into another type (e.g. →faculty) | +1 per new type, cached | +77,000 raw each | sequential by traversal, no refetch in session |
| Exhaustive cross-type traversal (all 13 shards) | 14 | 2,473,236 raw / 230,524 gzip | ≈ monolith (±0.5 KB/file wrapper overhead) — sharding is never worse, just deferred |

Remaining structural cost: the **980 KB node payload** is fetched on every trail start because `render()` resolves arbitrary target nodes (titles/types for step options). Sharding nodes by type as well could cut a field-start to main-map + field nodes (~55 KB of the 980K) + field edges, but step rendering would then need on-demand node-shard loads before every render (15 types, claims = 397 KB of nodes), deep-link loading would fetch more small files, and the picker/start resolution semantics change. Saving ≈ 0.4–0.9 MB raw (≈160 KB gzip) per start, at medium complexity and new failure modes.

**Classification: potentially useful but not yet justified.** Revisit only if Explore start latency becomes a reported problem. The trivial sub-fix worth folding into any future touch: parallelise `ensurePathEdges` (currently sequential `await` per type).

## 2. Compare — already optimally lazy for its purpose

Manifest 25,474 B (2,919 gzip) + per-type shards fetched only for viewed records' types (browser-verified: two-field shared link = manifest + `field.json` 522,110 B only). Worst case (one record of each of the 6 types) = 4.46 MB raw total; per-record payloads are rich by design (question shard 1,382 KB / 406 records ≈ 3.4 KB each). Compare is an opt-in, low-frequency tool with an explicit loading/error/retry UX; trimming fields would cut rendered comparison content, not waste.

**Classification: low-value / unnecessary. Do not pursue.**

## 3. Search — the special assessment

### 3.1 Current behaviour (measured, browser-verified)

Search has been lazily sharded since I14; I109 moved the code verbatim. Landing loads **only** the manifest (2,666 B) + tier-3 contexts (1,922 B); zero record shards download to show the guidance/examples state. Cost is incurred only on user intent (typing a ≥2-char query, restoring a URL with filters, or choosing a filter):

| Scenario | Shards loaded | Raw | Gzip |
|---|---|---:|---:|
| Landing / idle | none (manifest only) | 2,666 | 908 |
| Type filter = field (67 records) | 1 of 15 | 113,452 | 24,252 (+manifest) |
| Type filter = claim (largest) | 1 of 15 | 732,071 | 110,164 |
| **Unfiltered-type query (default)** | **all 15, in parallel, once per session** | **2,175,604** | **376,095** |
| Domain/advanced filters without type | all 15 (shards are by type, not domain) | 2,175,604 | 376,095 |

After loading, everything is instant and cached: memoised stemming/prep (I84) removed the former ~320 ms/query rescoring; filtering, sorting (score → type order → title), counts ("60 shown of 185" + per-type summary), expansions disclosure, URL state (`writeUrl`/`readUrl`/popstate), and the shortlist toggles all operate locally with no further network. Failure of the manifest/shard load shows a clear unavailable panel (with the P3 no-retry caching noted in `02_…md` §3).

### 3.2 What further optimization would have to change

Any scheme that avoids loading all shards for the default unfiltered query must give up at least one currently-guaranteed behaviour:

- **Exact counts and global ranking.** "60 shown of 185" and the per-type summary over *all* matches, ordered by the I51 scorer across types, require scoring every record. A "lite index" (id/type/title/aliases/facets only, dropping `text`/`ctx`/`rels`/`sub` — the dominant bytes: claim shard is text 208K + title 145K + ctx 83K of 732K) changes scores for description/context matches, i.e. changes *results*, not just speed. Hydrating full records for the top-60 afterwards adds a second fetch wave and still needs lite-index scores to be final.
- **Stable intermediate results.** Progressive per-shard rendering would show counts/rankings that mutate as shards arrive — the exact observable behaviour I110 cited when deferring Search. On a static host with 15 parallel fetches of ≈376 KB gzipped total, the intermediate state would be visible mainly on slow networks, i.e. precisely for the users it purports to help, as flickering wrong counts.
- **Cross-type card enrichment.** `pathwayLine`/`contextLine` resolve related-record titles via `byId`; partial loads already degrade this to IDs in filtered mode (§3.3 of `02_…md`). A lite/progressive design must re-specify this degradation deliberately.
- **URL/filter semantics.** Domain-only and advanced-only filters (no type) currently load all shards because facets span types; sharding by domain instead would multiply files (15 types × 9 domains), complicate the manifest, and still load everything for unfiltered queries.

Feasible-safe variants were considered and sized: shipping a precomputed inverted index saves little (tokens dominate the same bytes); a single compressed bundle saves request count only (already parallel, gzip already applied by the host); encouraging type-first UX is a product choice, not an optimization, and would change the default all-type search promise. None survives a cost/benefit test against ≈0.38 MB gzipped, once per session, gated behind explicit user intent with a loading indicator.

### 3.3 Classification and study recommendation

**Further Search payload optimization: potentially useful but not yet justified. Progressive/lite-index redesigns that alter counts, ranking, or intermediate results: unsafe / not recommended.** A dedicated feasibility/design study is **not justified now**: there is no usage telemetry, complaint, or latency evidence in the repository to size the problem, and the measurement groundwork a study would produce already exists above (per-shard and per-key byte attribution).

Revisit triggers (any one reopens a *measurement-first* study, still not an implementation): (a) record count grows ≳3× (unfiltered gzip ≳1 MB); (b) credible user reports of Search load latency/slowness on target devices; (c) Search becomes a default landing/entry surface rather than an intent-driven page; (d) a future backend/query service becomes available (changes the architecture entirely).

## 4. Classification summary

| Opportunity | Class |
|---|---|
| Fix `validate_website` exit code; add discovery validator to CI | **High-value / justified** (gate integrity, not bytes) |
| Parallelise `ensurePathEdges`; failure-cache consistency (Explore main, Search shards) | Potentially useful, trivial — fold into next client touch; not a standalone iteration |
| Shard discovery *nodes* by type | Potentially useful but not yet justified |
| Any Search payload redesign | Not yet justified (see §3.3); progressive variants unsafe |
| Compare payload trimming | Low-value / unnecessary |
| Deeper sharding (by domain, per-field files) anywhere | Low-value / unnecessary — request/file proliferation for ≤14-request worst cases |
| Removing direct `katex` dependency | **Not recommended** — actually used via CSS `@import` |
| Consolidating §8↔regression-15, historical hash copies, `load()` helpers | **Not recommended** — re-affirmed I108; defence-in-depth / historical guards |
| New optimization roadmap | **Not justified** — I103 Steps 0–7 are complete; remaining work is the §4 gate fix |

Build-time performance is a non-issue for release purposes: builder seconds, Astro ~52 s for 3,022 pages, full local battery ≈1–2 minutes. No build optimization is warranted.
