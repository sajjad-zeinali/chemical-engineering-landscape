# 03 — Implementation Details (no changes made)

**No source files were modified in Iteration 120.** `git diff` for `Site/` is empty; the tracked
diff remains exactly the I118+I119 set (6 modified + 3 deleted). This section records what was
evaluated and rejected, so the decision is auditable and not re-litigated.

## Candidate helpers evaluated and rejected

### H1 — `fetchJson(url)` (ok-check + parse only)

```ts
export async function fetchJson(url: string) {
  const r = await fetch(url);
  if (!r.ok) throw new Error('HTTP ' + r.status);
  return r.json();
}
```

Replaces ≈2 lines at 5 sites (Search shards, Explore edges, Evidence shards, Compare manifest,
Compare shards) — but the sites keep all cache/merge/UI code, and two sites (Search manifest,
Explore index) deliberately do **not** ok-check today (their parse-error path is their failure
path; adding ok-checks preserves the catch outcome but is still a code-path change for zero gain).
Net: ≈10 lines saved, ≈14 lines added (helper + 3–4 import/call-site edits incl. 2 inline
`.astro` scripts). **Fails the brief's "smaller than it replaces" criterion.**

### H2 — `cachedJsonPromise(cache, key, url, {evictOnFailure})`

Parameterizes the one real policy difference (evict vs retain). Problems: (a) Search/Evidence
cache the *chained* promise (merge included) under the same key the helper would use for the raw
JSON promise — double-caching forces an awkward two-map or overwrite pattern, changing the code
shape at every site; (b) Explore needs boolean resolution (`true`/false-on-failure), requiring
caller-side `.then/.catch` wrappers that re-add the lines saved; (c) Compare cannot adopt it
without behavior change (dedup + eviction semantics); (d) manifests don't fit at all.
Net across 3 adoptable sites: ≈12 lines saved vs ≈25 added. **Rejected: abstraction larger than
the duplication, with behavior-preservation risk at every seam.**

### H3 — Manifest loader

Rejected outright: three incompatible lifecycles (permanent-cached, retry-button-reset,
lazy-boolean) plus Evidence has no manifest (§02).

## Future candidates (NOT implemented — each needs separate authorization)

- **F-1 (Compare dedup):** adding a promise cache to `ensureTypesFor` would stop possible
  concurrent double-fetches of the same shard. Network-visible behavior change → outside B-02's
  preserve-behavior mandate; recommend as a small standalone iteration with the browser
  concurrency test from §05 as its gate.
- **F-2 (Explore comment accuracy):** inline comment (l.282–283) says index failures are not
  cached; empirically the discovery-index failure *is* cached (edge shards are not). Fixing the
  code (reset `discoveryPromise` on failure) **or** the comment is a behavior/docs decision for
  the owner — recorded here, untouched.
- **F-3 (Search shard retry):** Search's retained-rejection means one transient shard failure
  disables search until reload. Evicting on failure would align it with Explore — again a
  behavior change requiring explicit authorization, not consolidation.

## Why "do nothing" is the correct B-02 outcome here

The brief's core principle — *consolidate only behaviorally equivalent implementations* — is
satisfied by none of the candidate groupings (§02). Every viable helper either (a) grows the
codebase, or (b) silently picks one page's failure policy for all pages. The four implementations
are small (fetch cores ≤9 lines), locally commented with their iteration rationale, and each is
covered by its page's regression checks. Preservation is the smaller, safer system.
