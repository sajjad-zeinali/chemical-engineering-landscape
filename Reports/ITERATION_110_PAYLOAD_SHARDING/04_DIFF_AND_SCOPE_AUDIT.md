# 04 — Diff and scope audit

## Final tracked diff: 28 files

26 preserved pre-existing modifications + 2 newly modified validators
(`Scripts/validate_discovery_relationships.py`,
`Scripts/regression_iteration_96.py`). Within those 26, the Step-7
changes land in already-modified files (`build_website_data.py`,
`explore/index.astro`, regenerated `discovery-index.json`,
`website-data-manifest.json`, `WEBSITE_VALIDATION_REPORT.md`).
Untracked additions: 13 shard files under `Site/public/discovery-edges/`
and the adapted untracked `Scripts/regression_iteration_99.py` (content
change only; original bytes preserved in the I104 snapshot).

| File | Step-7 change |
|---|---|
| `Scripts/build_website_data.py` | Discovery dump → main + 13 shards; manifest glob += shards |
| `Site/src/pages/explore/index.astro` | Lazy per-type shard loading (+65/−13); `render()` untouched |
| `Scripts/validate_discovery_relationships.py` | Shard merge + completeness asserts (+23/−1) |
| `Scripts/regression_iteration_96.py` | Shard merge at load (+6/−1) |
| `Scripts/regression_iteration_99.py` (untracked) | Shard merge at load (+6/−1) |
| `Site/public/discovery-index.json` | Regenerated sharded main (980,286 B) |
| `Site/public/discovery-edges/*.json` (13 new) | Per-type edge shards (1,965–475,762 B) |
| `Site/src/data/website-data-manifest.json` | Regenerated (155 entries) |
| `Reports/WEBSITE_VALIDATION_REPORT.md` | Regenerated (derived 155/155) |

Nothing else changed. No dependency was added or changed; no unrelated
performance work (Search loading, node splitting, bundling) was folded in.

## Preservation verification

- **26 pre-existing tracked modifications:** all byte-identical except
  the five files above whose Step-7 changes are the authorized ones
  (builder, explore, discovery main, data manifest, validation report);
  every other file hash-verified unchanged vs its prior after-state
  (I104 snapshot manifest for the original 20 excl. builder; I104
  `pages.yml afd28654…`, I105 `global.css 8c0c7d26…`, I106 edu script
  `721d2f81…`, I107 builder `18eecff8…` as the Step-7 starting point).
- **Snapshot:** intact — all copies hash-match `MANIFEST.json`;
  originals preserved (adapted `regression_iteration_99.py` original
  recoverable there).
- **Historical/freeze-pinned:** zero diff (`Scripts/archive/**`,
  `validate_phase1/2/3.py`, regression-15/current/101 scripts besides
  the disclosed 96/99 loader merges, transfer scripts).
- **Release 1.12 / canonical data:** `Data/Releases` diff empty;
  generated scientific data byte-identical except the discovery
  serialization (`03_…md` hash gate); merged graph content-identical.
- HEAD `3eeaf505…` on `main`; nothing committed/pushed/deployed.

## Limitations and trade-offs (carried forward, not hidden)

1. Worst-case traversal touching all 13 types downloads every shard
   (≈ monolith + small wrapper overhead, up to 14 requests instead of
   1) — typical measured trails save ~1 MB (−38…41%); exhaustive
   explorers pay marginally more. Accepted Step-7 trade-off.
2. `nodes` (~0.98 MB) still downloads whole on first Start (by design,
   §02 of `01_…md` rationale in `02_…md` limitations).
3. Search still eagerly loads all type shards (~2.35 MB) at init —
   identified, out of Step-7 scope, behaviour-preserving deferral
   would need its own design (progressive results change intermediate
   counts). Largest remaining payload opportunity.
4. One transient 183 s `regression_current` run during the battery
   (first-read contention after rebuild; immediate re-runs 1.7–2.8 s) —
   no check affected.

## Answers to the required statements

1. **Exact files changed and why:** table above — builder shard
   emission, Explore lazy loader, validator/regression shard merges,
   regenerated discovery artifacts + manifest + validation report.
2. **Before/after sizes & requests:** `02_…md` (Start 2,472,613 B/1 req
   → 1,456,648 B/2 req; deep-link −41%; +faculty step 1,533,948 B).
3. **Users download less for common workflows?** Yes — measured
   −38…41% on the common Explore workflows; picker still 0 B;
   Compare unchanged (already sharded).
4. **Deterministic + graceful failure?** Yes — type-keyed shard
   selection, sorted emission, merged equivalence 15,127/0-dup/
   0-wrong-shard; 404 shard test → existing unavailable panel, no
   crash, retryable (failures not cached).
5. **Regression/browser results:** full battery PASS on rebuilt dist;
   browser parity exact desktop+mobile, 0 console errors
   (`02_…md`, `03_…md`).
6. **Remaining limitations:** trade-offs above (worst-case requests,
   nodes monolith, Search eager load as future candidate).
7. **Verdict: `PASS`.**
8. **Step 7 complete; next step safe?** Step 7 is complete. The I103
   roadmap enumerates no Step 8; any follow-on (e.g. Search lazy
   loading, node sharding) needs its own scoped iteration/approval.

Stop honoured: Step 7 only. No commit, push, or deployment.
