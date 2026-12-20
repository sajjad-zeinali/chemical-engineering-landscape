# 03 — Integrity and regression results

## Generated-output gate (builder run)

SHA-256 of every `website-data-manifest.json`-listed file was recorded
before the Step-7 builder change and after re-running
`python Scripts/build_website_data.py` (exit 0; release verified 125
files; nodes 2,997, edges 15,127, skipped 0):

- **Changed:** only `Site/public/discovery-index.json` (intended).
- **Added:** exactly the 13 `Site/public/discovery-edges/<type>.json`
  shards (manifest 142 → 155 entries; the manifest file itself is
  regenerated to list them — its own bytes change by design and are
  guarded by website §2 + regression-101 F04 equivalence over all
  155 entries).
- **Removed:** none. **Every other generated file byte-identical**,
  including `meta.json` (same-day generation, same counts) and all
  scientific derived data. No builder-produced file outside the
  discovery set moved a single byte.

Merged-graph equivalence (independent recomputation): nodes 2,997;
merged edges 15,127 == declared `edge_count`; 2,981 unique sources;
0 duplicate sources across shards; 0 sources whose node type differs
from their shard; `skipped_edges` 0 preserved in the main index.

## Full battery (post-change, rebuilt dist)

| Command | Result |
|---|---|
| `verify_freeze_checksums.py` | PASS — verified 92, amended 17, problems 0 |
| `validate_educational_layer.py` | PASS — `VERDICT: PASS` |
| `transfer_release_1_12.py --verify-only` | PASS — source 133, public 125, exclusions absent |
| `validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, errors 0, warnings 0 (incl. new shard-completeness asserts: merge check recorded) |
| `regression_iteration_15.py` | PASS — all current-release checks |
| `regression_iteration_96.py` | PASS — 13/13 (shard-merged loader) |
| `regression_iteration_99.py` | PASS — 24/24 (shard-merged loader; all B01 closure checks over the merged graph) |
| `regression_current.py` | PASS — 27/27 |
| `regression_iteration_101.py` | PASS — 17/17 (F04 now reproduces all 155 website-manifest entries incl. shards) |
| `validate_website.py` | PASS — errors 0, warnings 0, pages 3,023, links 164,981; derived files **155/155** |

Astro production build (rebuilt for the Explore template change):
**PASS — 3,022 pages in 33.65 s**, exit 0, existing `node_modules`
(nothing installed). `Reports/WEBSITE_VALIDATION_REPORT.md` diff vs
HEAD is solely the I101 lines plus `142/142 → 155/155`.

## Release and manifest integrity

- `Data/Releases` diff vs HEAD: empty; Release 1.12 manifest,
  self-hash and transfer pins unchanged (transfer `--verify-only` +
  website §2b green).
- No canonical scientific record, relation, attribution or taxonomy
  changed: builder changes touch only the *serialization* of the
  discovery graph; merged content is node/edge-identical (counts and
  per-shard type checks above; regression-99’s independent undirected
  closure recomputation passes over the merged graph).
