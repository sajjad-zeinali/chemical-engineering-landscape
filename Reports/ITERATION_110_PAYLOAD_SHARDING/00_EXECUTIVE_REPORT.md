# Iteration 110 — Controlled Payload Sharding (Roadmap Step 7)

**Type:** implementation of Step 7 only from the Iteration 103 roadmap,
after reading Iterations 103–109 and inspecting the extracted
Compare/Search modules. **Date:** 2026-12-20.
**Baseline:** HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, 26 tracked
modifications at start (23 prior + compare/search templates from I109 +
`regression_current.py` R11c follow-up), all preserved except the
explicitly authorized Step-7 files below.

## Verdict: PASS

**What was sharded:** the Discovery graph. The former single
`discovery-index.json` (2,472,313 B; nodes ~0.98 MB + edges ~1.49 MB)
is now a main file (980,286 B: nodes, counts, `edge_shards` map) plus
13 per-source-type edge shards under `discovery-edges/<type>.json`
(1,965 B–475,762 B). Explore lazy-loads only the shards for node types
actually traversed (cached promises, fail-closed panel on error);
`render()` and all traversal semantics are unchanged. Compare was
**verified already sharded** (manifest 25,474 B + per-type shards
fetched on demand — field-only compare downloads `field.json` 522 KB,
no unrelated shards) and needed no change. Search was left as-is:
it is outside Step 7’s discovery/compare scope, and its eager
all-shard load is behavioural (instant all-type search) — deferral
would change observable intermediate results, so it was not improvised.

**Users download less (browser-measured, roadmap gate):**

| Workflow | Before | After | Saving |
|---|---|---|---|
| Explore picker (no start) | 0 requests / 0 B | 0 / 0 B | — (already lazy at page level) |
| Start `FLD-EN-01` | 1 request · 2,472,613 B | 2 requests · 1,456,648 B | **−41%** |
| …then step to a faculty record | (already local) 2,472,613 B | +`faculty.json` → cumulative 1,533,948 B | **−38%** |
| Deep link `?path=FLD-PS-03` | 1 · 2,472,313 B | 2 · 1,456,048 B | **−41%** |

All user-visible results are identical (same cards/groups/counts/URLs,
desktop + mobile, 0 console errors); a deliberately removed shard
(404) produces the existing graceful “Relationship index unavailable”
panel with no crash (then restored byte-identically).

**Exact files changed:** builder (`build_website_data.py`, already
tracked), `Site/src/pages/explore/index.astro` (already tracked),
`Scripts/validate_discovery_relationships.py` and
`Scripts/regression_iteration_96.py` (newly tracked-modified, shard
merge + completeness asserts), `Scripts/regression_iteration_99.py`
(untracked; same merge adaptation, original preserved in the I104
snapshot), regenerated `Site/public/discovery-index.json` +
`Site/src/data/website-data-manifest.json` + new
`Site/public/discovery-edges/*.json` (13 files), and the validator
report’s derived-count line (142 → 155). Tracked count 26 → 28,
exactly the two adapted validators. Scientific data and Release 1.12
are unchanged (merged graph = 2,997 nodes / 15,127 edges, `skipped 0`).

**Step 7 is complete; the next roadmap step is safe to begin** (none is
defined beyond Step 7 in the I103 roadmap — the cleanup programme’s
enumerated steps 0–7 are now all executed). No commit, push or deploy.

| File | Content |
|---|---|
| 01_IMPLEMENTATION_AND_DESIGN.md | Design rationale, shard format, loader changes, adaptation inventory |
| 02_BEHAVIOUR_AND_PERFORMANCE_VERIFICATION.md | Browser before/after payloads & requests, parity, failure scenario |
| 03_INTEGRITY_AND_REGRESSION_RESULTS.md | Hash gates, merged-graph equivalence, full battery |
| 04_DIFF_AND_SCOPE_AUDIT.md | Final diff, preservation of the 26, limitations/trade-offs, readiness |
