# 02 — Cross-Iteration Reconciliation

Spot-verified against the live tree this audit (17/17 checks pass; hashes re-computed):

## Builder chain (I118 + I119 + I123)
- Checksum gate intact: builder re-verified 125/125 release files at I123 (post-untracking rerun);
  `builder_io.ReleaseIO` delegates to `_hashing.sha256_file` (I119 extension `sha256_bytes` is
  additive — `sha256_file` semantics untouched; direct KATs passed in I119).
- Generated outputs byte-identical across every rerun (176-file census: I118 175/176 with only the
  authorized manifest delta, I119 176/176, I123 176/176). Manifest entries 152, consistent everywhere.
- Untracking (I123) ∩ builder: payloads ignored-but-present; `.gitignore` verified live via
  `git check-ignore` (src/data, public shards, content fields ignored; `downloads/` + `favicon.svg`
  explicitly **not** ignored, still tracked = 15 files, byte-identical to HEAD).
- Guard (I123): `Scripts/check_generated_payloads.py` exists; npm `prebuild` wired in
  `Site/package.json`; fires in CI's `npm run build` after the builder step; induced-failure
  behavior proven in I123 (direct + through npm).
- No interaction conflicts: I131/I130 doc moves and I125 script moves touched no builder inputs.

## Fetch reliability (I121) in the untracked-payload world (I123)
- Dedup (`fetchShardOnce`), index-eviction (F-2), shard-eviction (F-3) code present verbatim
  (spot-checked). I123 changed only index/ignore state + package.json script — browser evidence
  from I121 remains valid for the identical site code (no `Site/src` changes since I121;
  I127 build of the same sources passed).

## Validators (I126/I127)
- All three CI steps present exactly once in `pages.yml` (parsed step list, I127), after build,
  before regressions; faculty-register validator **absent** from CI (verified) and unmodified.
- Navigation repair present (`Site/src/scripts/search.ts` scan target); validator green at I127.
- I119's `validate_term_glosses` consolidation sits inside the I127 CI chain indirectly
  (via `validate_website` subprocess) with byte-identical output proven at I119.

## Archives & references (I125/I130/I131)
- All 7 archived files hash-identical to pre-move records (recomputed this audit: 3 scripts + 4 docs ✓).
- Live references resolve: Architecture→Master Plan (new path), Methodology→Risks ×2 (new paths),
  EduLayer README→archived script, README→planning archive pointer, CONTRIBUTING validator guide.
  Remaining old-path strings are historical only (CHANGELOG, transfer manifests, archived scripts).

**Conclusion: no change invalidates another iteration's assumptions.** The campaign composes cleanly.
