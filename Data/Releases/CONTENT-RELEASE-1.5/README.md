# CONTENT-RELEASE-1.5 — Iteration 8.2 Source Alias Resolution & Provenance Recovery

**Previous release:** `CONTENT-RELEASE-1.4` (left immutable)
**Baseline:** `PHASE3-FREEZE-2026-12-12` (unchanged)
**Integration:** source alias resolution and provenance recovery, 2026-12-17 (Product Improvement Iteration 8.2)

## Applied corrections (CORR-0023)

1. **Source-alias normalization and provenance restoration (21 relationships).** Iteration 8.1 found that the six
   source IDs cited in CORR-0021/CORR-0022 as "non-existent" with "no record in sources.json"
   (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020) actually exist in
   `registry/sources.json` as aliases of six real primary records, each with a `REAL_DOI`:

   - SRC-BI0010 -> SRC-RE0019 "Industrial applications of immobilized enzymes - A review" (DOI 10.1016/j.mcat.2019.110607)
   - SRC-BI0040 -> SRC-EM0013 "Microfluidic organs-on-chips" (DOI 10.1038/nbt.2989)
   - SRC-MA0001 -> SRC-RE0024 "Principles of Polymerization, 4th Edition" (DOI 10.1002/047147875X)
   - SRC-MA0034 -> SRC-EM0016 "Triboelectric nanogenerators as new energy technology..." (DOI 10.1021/nn404614z)
   - SRC-PI0067 -> SRC-SE0022 "Solvent extraction: the coordination chemistry behind extractive metallurgy" (DOI 10.1039/C3CS60275C)
   - SRC-RE0020 -> SRC-BI0056 "New frontiers in enzyme immobilisation..." (DOI 10.1039/d1cs00015b)

   They were unresolvable because the Builder matches `source_ids` against primary IDs only. The 21 topic→source and
   question→source relationships removed by CORR-0021/CORR-0022 have been restored by normalizing each alias ID to its
   canonical primary source ID. All 21 relationships are topically defensible (the source title matches the
   topic/question). No valid source was removed; no duplicates introduced; no evidence status or confidence level
   changed. Canonical `taxonomy/topics.json` / `taxonomy/questions.json` and the per-domain split files
   (`topics_BI.json`, `topics_MA.json`, `topics_PI.json`, `topics_RE.json`) were updated consistently.

2. **All CORR-0021 and CORR-0022 corrections from Release 1.4 are retained unchanged** (21 split-file references
   previously removed; field-document corrections: SHAP form, Hawkins radius, orifice assumption, EN-04 claim
   markers, stale superseded-gap alignments, typographic fixes, BI-06 footer).

## Documentation correction

CORR-0021/CORR-0022 and Iteration 7/8 reports incorrectly characterized the six alias IDs as nonexistent sources
with no record in sources.json. This was inaccurate: the IDs exist as alias entries within real source records.
An alias identifier existing in the registry is not the same as being resolvable by the primary-ID-only Builder.
The CORR-0023 entry documents this correction.

## What is NOT changed

`CONTENT-RELEASE-1.4`, `CONTENT-RELEASE-1.3`, `CONTENT-RELEASE-1.2`, `CONTENT-RELEASE-1.1`, the frozen baseline, the
parent project, all canonical entity IDs, all claim/source records, all evidence statuses and confidence levels,
and all genuine scientific contradictions are unchanged.

See `VERSION.json`, `CORRECTION_HISTORY.jsonl`, `RELEASE_MANIFEST.json` and `MANIFEST_SELF_SHA256.txt`
for provenance and checksums.
