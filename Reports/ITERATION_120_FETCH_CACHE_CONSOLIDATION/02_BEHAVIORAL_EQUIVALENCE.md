# 02 — Behavioral Equivalence Analysis

## Pairwise classification

| Pattern | Verdict | Why |
|---|---|---|
| Search shards ↔ Evidence shards | **Similar but intentionally different aftermaths** | Same promise-cache idiom and same failure retention, but different post-fetch merging (global index/byId vs per-section store), different triggers (query run vs Show-more/filter), different failure UI (whole-results panel vs per-section note + server-row fallback). The shared kernel is fetch+`r.ok`+`json()` ≈ 2 lines/site. |
| Explore edges ↔ Search/Evidence shards | **Intentionally different** | Explore **evicts on failure** (retry works — empirically proven); Search/Evidence **retain the rejection** (empirically proven no-retry). Unifying either way changes user-visible recovery behavior on one page. |
| Compare shards ↔ all above | **Different mechanism** | No promise cache; `loadedTypes`-only bookkeeping; all-or-nothing `Promise.all` batch; retry-by-recompute. Adding a promise cache (dedup) changes network behavior under concurrent calls — a behavior change, excluded by stop condition (recorded as future candidate F-1). |
| Manifests (Search/Compare/Explore) | **All different** | Search: init-time, permanent failure, no retry UI. Compare: re-runnable `loadIndex()` + Retry button + state reset + legacy fallback. Explore: lazy boolean promise, failure cached. Evidence: no manifest exists. No common lifecycle to share. |
| Tier-3 fire-and-forget (Search only) | **Unique** | Best-effort enhancement fetch; no analogue. |

## The six mandated scenarios

1. **Concurrent requests, same resource:** Search ✓ deduped (promise cache), Evidence ✓ deduped,
   Explore edges ✓ deduped / index ✓ deduped (single promise), Compare ✗ can double-fetch
   (no promise cache; seq guard protects rendering only). *Different by construction.*
2. **Failed request followed by retry:** Search shards/manifest ✗ never re-fetched (proven: 1 attempt);
   Evidence ✗ never re-fetched (rejected promise retained, code-evident); Explore edges ✓ re-fetched
   (proven: attempt 2 succeeds); Explore index ✗ cached-false (proven: 1 attempt); Compare ✓ re-fetched
   on next `ensureTypesFor` / explicit manifest Retry. *Three distinct policies across four pages.*
3. **Different resource types concurrently:** Search parallel (`Promise.all` over missing types);
   Compare parallel per batch (all-or-nothing); Evidence parallel in filter mode (per-shard catch,
   partial success usable); Explore **sequential** (`ensurePathEdges` awaits each type — trail
   semantics: stop at first unavailable type, mid-trail). *Parallelism itself differs.*
4. **Navigation while pending:** Search `runSeq`, Compare `loadSeq`, Evidence `applySeq` stale-result
   guards; Explore has none (single-threaded trail clicks + disabled Start). Guards are page-specific
   state machines, not fetch logic.
5. **Lazy-loaded shards:** All four are lazy, but triggers differ materially — Search fetches nothing
   for landing/too-short queries yet **all 15 shards** on first unfiltered query; Compare fetches only
   viewed-id types; Explore fetches index+edges only on Start/deep-link; Evidence fetches per-section
   on demand. Any shared loader would have to preserve all four trigger policies verbatim — i.e. the
   "shared" part shrinks to the 2-line fetch core.
6. **Unavailable/error UI:** Search whole-panel "Index unavailable"; Compare error panel + Retry
   button + hidden content; Explore inline steps message, browsing/Search unaffected; Evidence
   per-section note with server-rendered fallback rows. *Four distinct degradation contracts.*

## Conclusion

No pair is **truly equivalent** end-to-end. The only identical kernel — `fetch(url)` + `r.ok` throw +
`r.json()` — is 2 lines; wrapping it (helper + imports + call-site rewrites in 2 `.ts` modules and
2 inline `.astro` scripts) exceeds the savings and, for any cache-policy unification, violates the
brief's stop conditions. Classification per brief taxonomy: four sites are *"similar but intentionally
different"*; the remainder is *"consolidation would introduce unnecessary abstraction"*.
