# 02 — Implementation Details

Three independent edits (`git diff --numstat`: explore +3/−3, compare +15/−5, search +5/−1). No shared helper,
no framework, no cross-page abstraction — each fix is local to its page's existing pattern.

## F-1 — `Site/src/scripts/compare.ts`: in-flight dedup in `ensureTypesFor`

Added beside `loadedTypes`:

```ts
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
```

`Promise.all(needed.map(t => fetchShardOnce(t)))` replaces the inline per-type fetch.
Semantics preserved: entries exist **only while in flight** (`.finally` evicts on success *and*
failure, before awaiters resume); `loadedTypes` remains the success record; a failed batch still
merges nothing (all-or-nothing) and records nothing, so the next attempt re-fetches; manifest
Retry (`loadIndex`, which clears `loadedTypes`) untouched — an in-flight entry survives it
harmlessly since it represents the same URL fetch. Different types remain independent keys.

## F-2 — `Site/src/pages/explore/index.astro`: evict failed index promise

```ts
}).catch(() => { discoveryPromise = null; return false; });
```

(one line, mirroring the edge-shard catch directly below it). Successful index stays cached
(resolved-true promise retained); concurrent Starts still share the single in-flight promise;
edge-shard logic untouched. Inline comment corrected to state the now-true policy:
"Failures are not cached (index or edge shard): a later navigation retries the fetch. (Iteration 121, F-2.)"

## F-3 — `Site/src/scripts/search.ts`: evict failed shard promise in `loadShard`

```ts
.catch(err => { delete shardPromises[type]; throw err; });
```

appended to the shard promise chain (with explanatory comment). Semantics: concurrent callers
still share one fetch and all receive the rejection identically; on failure the entry is deleted
*before* awaiters resume, so the **next deliberate** `run()` (new query/filter input) issues
exactly one fresh fetch for that type; successes remain pinned by `loadedTypes` + retained
promise. No timers, no automatic loop — retries are bounded by user actions, one per action.
Manifest path deliberately unchanged (narrow F-3 scope): a failed manifest still shows
"Index unavailable" until reload, exactly as before; shard retry applies once the manifest loaded.
Landing/too-short queries still fetch zero shards (guard at l.536 untouched); first-query loading
(unfiltered → all missing shards in parallel) unchanged.
