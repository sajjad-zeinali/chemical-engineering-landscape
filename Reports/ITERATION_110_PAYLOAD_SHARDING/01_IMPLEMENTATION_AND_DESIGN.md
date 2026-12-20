# 01 — Implementation and design

## Scope decision (from inspection, before editing)

Measured payloads and loading behaviour narrowed Step 7 (“discovery/
compare shard splitting”) to exactly one safe target:

- **Compare — already sharded, no change.** `compare-index.json`
  (25,474 B) maps types → `compare-index/<type>.json` shards; the
  extracted `compare.ts` fetches the manifest plus only the shards for
  types present in the comparison (server log at I109: `?ids=` two
  fields fetched only `field.json`, 522,110 B). Loading unrelated
  shards does not occur; nothing to implement without inventing scope.
- **Search — out of Step-7 scope, behaviour preserved by not touching
  it.** `search.ts` eagerly fetches all 15 type shards at init
  (manifest 2,666 B + shards) because the default all-types query
  needs them and intermediate partial counts would be a user-visible
  change. Step 7 names discovery/compare only.
- **Discovery — the monolith.** One 2,472,313 B file (nodes 979,619 B +
  edges 1,492,563 B serialized), fetched whole on Start/deep-link
  (already lazy at page level since Iteration 14). This is the sharding
  target.

## Shard design (deterministic, behaviour-preserving)

**Format.** Builder partitions `discovery_edges` by source-node type
(every edge source is a node — verified: 2,981 sources, 0 outside
`nodes`):

- `Site/public/discovery-index.json` — `{release, node_count,
  edge_count, skipped_edges, skipped_examples, nodes, edge_shards}`
  where `edge_shards` maps each type → `discovery-edges/<type>.json`
  (13 types with outgoing edges; `application` has none). 980,286 B.
- `Site/public/discovery-edges/<type>.json` — `{"type": t, "edges":
  {src: [edge, …]}}`, per-bucket order preserved from the monolith
  (buckets were already sorted by `(rel, id)`), types emitted in sorted
  order. Sizes: field 475,762 · source 294,044 · claim 210,321 ·
  subfield 204,640 · faculty 77,000 · topic 75,213 · question 73,637 ·
  publication 28,685 · method 27,229 · technology 13,064 · trend 7,309 ·
  domain 4,081 · process 1,965 B.

**Loading (Explore).** `ensureDiscovery()` still fetches only the main
file (now nodes-only, so deep-link ID validation works unchanged).
New `ensureTypeEdges(type)` fetches+caches one shard per type as a
shared promise (concurrent navigations join it; failures are **not**
cached, so the next navigation retries). It is awaited at exactly the
points where a new node becomes current: Start (seed type), step-option
click (target type), trail/back-step (already-cached in practice,
awaited defensively), popstate and deep-link initialisation
(`ensurePathEdges()` over the path’s distinct types). `render()` itself
is untouched and stays synchronous. A shard failure (non-OK response or
parse error) leaves the current trail unmutated and shows the existing
“Relationship index unavailable” panel — the same failure surface as a
main-index failure. A legacy monolith (`edges` key present) is still
accepted if ever served. No unrelated shards are ever requested:
selection is purely `nodes[id].type` of nodes actually visited.

**Integrity wiring.** The builder’s derived-file list now globs
`discovery-edges/*.json`, so `website-data-manifest.json` hashes every
shard (142 → 155 entries) and the existing website §2 checksum gate
guards them. `validate_discovery_relationships.py` merges shards with
new completeness assertions (no source in two shards; every source in
the shard named for its node type; merged total == declared
`edge_count`). `regression_iteration_96.py` and the untracked
`regression_iteration_99.py` merge shards at load (original bytes of
the latter remain in the I104 snapshot). No other consumer reads
`discovery-index.json` (grep-verified: current/101/15/website do not).

## Files changed (complete list)

| File | Change |
|---|---|
| `Scripts/build_website_data.py` | Shard emission (+ manifest glob) — 1 hunk at the discovery dump + 1 line in the derived list |
| `Site/src/pages/explore/index.astro` | Loader: shard state, `ensureTypeEdges/ensurePathEdges`, awaited navigation points (+65/−13) |
| `Scripts/validate_discovery_relationships.py` | Shard merge + completeness asserts (+23/−1) |
| `Scripts/regression_iteration_96.py` | Shard merge at load (+6/−1) |
| `Scripts/regression_iteration_99.py` (untracked) | Shard merge at load (+6/−1) |
| `Site/public/discovery-index.json` | Regenerated sharded main (980,286 B) |
| `Site/public/discovery-edges/*.json` (13, new) | Per-type edge shards |
| `Site/src/data/website-data-manifest.json` | Regenerated (155 entries incl. shards) |
| `Reports/WEBSITE_VALIDATION_REPORT.md` | Validator-regenerated (derived count 142→155) |

No scientific content, manifest schema (additive `edge_shards` key in a
derived file only), canonical data or release file was changed.
