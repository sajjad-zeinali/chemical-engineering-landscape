# 04 — Recommendation and Risk

## Recommendation: A (keep), with D-lite bundled into the next builder touch

1. **Do not extract as a standalone iteration.** No candidate module clears the brief's bar
   (measurable benefit > abstraction + risk): §5/§3 extractions are interface-heavy or
   duplication-shifting; §7/§6 save ≤7% of builder lines for +1 file and a new import seam in
   the only correctness-critical generator. I85's "diminishing returns" judgement (I117 C-04)
   is confirmed by measurement, not repeated by inertia.
2. **When the builder is next touched for content reasons**, bundle the two independently
   justified micro-improvements:
   - **C:** local `index_by(rows, key)` helper for the §3 grouping loops (−~20 lines).
   - **B (§7 only):** extract evidence-shards + downloads writers to `Scripts/builder_downloads.py`
     with the compare-pattern interface:
     `build_downloads(PUB, dump, dump_compact, RELEASE_ID)` reading the §2 dumps from
     `Site/src/data` (plus `files["crosswalk"]` equivalent from dumped crosswalk—note: crosswalk
     is no longer dumped post-I118; pass the in-memory dict entry or re-load via ReleaseIO —
     decide at implementation time against the byte-identical gate).
   - **Must remain in orchestration:** release resolution + checksum gate, `files` loading,
     §2 hygiene mutations + core dumps, §3 search-index construction, §5 discovery, §6 guides,
     §8 markdown copies, §9 glosses, manifest assembly, and all summary accounting. Entry point
     and CLI contract unchanged.
3. **Required gates for any future extraction:** (a) 176-file SHA-256 census byte-identical
   (same-day; manifest date field excepted cross-day), (b) full battery (validate_website,
   discovery, regression_current, I15/96/99/101, freeze verify), (c) builder exit-code/stdout
   shape unchanged, (d) `py_compile` + import smoke from repo root and `Scripts/` cwd.
   No freeze amendment needed (builder unpinned — verified).

## Risks

- **Status quo:** continued 1,453-line navigation cost; mitigated by section comments and the
  fact that the script runs top-to-bottom. No correctness risk observed (deterministic across
  I118/I119/I123 reruns, full battery green every iteration).
- **Extraction (if done later):** ordering/dict-iteration perturbations breaking byte-identity
  (caught by gate (a)); crosswalk-not-dumped subtlety for §7 (caught by gate (a) if mishandled);
  interface drift replicating globals as parameters. All bounded by the hash harness — which is
  precisely why bundling with a content change (already hash-gated) is the right vehicle.
- **Doing nothing forever:** if a future release adds major new sections, revisit §3/§5
  extraction then, with the same gates. The audit's section map (§01) is the reusable basis.

**Stop here for owner approval. No builder edits made in I128.**
