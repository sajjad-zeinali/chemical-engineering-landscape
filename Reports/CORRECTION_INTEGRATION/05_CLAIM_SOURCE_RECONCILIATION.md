# 05 — Claim–Source Link Count Reconciliation (1,093 vs 1,301)

## 1. Question

The Phase 3 freeze manifest records `claim_source_links: 1,093`. The independent Stage 5 audit recomputed **1,301** from the frozen claim files. This note reconciles the two figures without deleting or merging any record.

## 2. Reconciliation table

| Item | Value | Method |
|---|---:|---|
| Original manifest count | **1,093** | `Data/PHASE3_DATA_FREEZE_MANIFEST.json` → `record_counts.claim_source_links` |
| Master file `claims.jsonl` — link rows | **1,301** | Sum of `len(source_ids)` over all 1,000 claims |
| Per-domain files `claims_<DOM>.jsonl` — link rows | **1,301** | Sum of `len(source_ids)` over the nine per-domain files (232+78+129+179+211+128+103+149+92) |
| Unique logical (claim_id, source_id) pairs | **1,301** | Set of pairs from master file |
| Duplicate link records | **0** | Unique pairs equals total link rows |
| Claims with no source | **16** | Recorded as explicit gaps/assumptions |
| Invalid source references | **0** | Every `source_id` resolves in `sources.json` |
| Invalid claim IDs | **0** | 1,000 unique IDs in master and per-domain files |
| Master vs per-domain `source_ids` differences | **0** | Same 1,000 claim IDs, byte-identical `source_ids` lists |
| Final authoritative count | **1,301** | Reproducible from both independent file sets |

## 3. Explanation of the difference

- The value 1,093 is **hard-coded** in `Scripts/build_phase3_freeze_manifest.py` (line 52: `"record_counts": {..., "claim_source_links": 1093, ...}`). It was not computed from the claim registries at freeze time.
- Both the master registry and the nine per-domain registries independently contain 1,301 links, and their `source_ids` are identical claim by claim. There is therefore **no evidence of post-freeze modification**: the 90 frozen-file SHA-256 checksums still match, and the underlying claim data is unchanged.
- The most plausible cause is an earlier extraction or merge step whose link count was carried forward as a constant into the freeze-manifest builder. This is a **baseline metadata defect**, not a data defect.
- No records were deleted, merged or altered to make the numbers agree, and the original manifest is left untouched.

## 4. Downstream effects

- The new release carries its own correct count (`claim_source_links: 1301`) in `09_CONTENT_RELEASE_MANIFEST.json` and its release-level metadata.
- `Site/src/data/meta.json` also repeats 1,093. The website is strictly out of scope; this is recorded as an integration requirement for the next stage, not changed here.
- All derived validation scripts that compared against 1,093 would report a false mismatch; the release manifest is authoritative for the corrected dataset.
- Claim and source totals are unchanged (1,000 claims; 516 sources); only the link count is corrected.

## 5. Conclusion

`CORR-0005` is **ACCEPTED**: the manifest value is demonstrably stale and the authoritative link count is **1,301**. The correction is applied in the new release manifest only; the frozen `PHASE3_DATA_FREEZE_MANIFEST.json` remains byte-identical to the baseline.
