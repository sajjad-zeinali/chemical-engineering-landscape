# CONTENT-RELEASE-1.6 — Iteration 12 Traceability & Metadata Patch

**Previous release:** `CONTENT-RELEASE-1.5` (left immutable)
**Baseline:** `PHASE3-FREEZE-2026-12-12` (unchanged)
**Integration:** independent pre-publication scientific & data-integrity audit, 2026-12-17 (Product Improvement Iteration 12)

## Applied corrections

1. **CORR-0024 — Higuchi equation claim sourced.** `CLM-BI00097` (Higuchi square-root
   relation, cited inline in `FLD-BI-05`) was `ASSUMPTION`/`LOW` with no sources,
   while sister claim `CLM-BI00179` already traced the relation to Higuchi (1963)
   (`SRC-BI0063`, DOI 10.1002/jps.2600521210) and stated it resolved the former
   ASSUMPTION-only status. The equation claim is now `VERIFIED_FACT`/`HIGH` with
   `source_ids=[SRC-BI0063]` in both `registry/claims.jsonl` and
   `registry/claims_BI.jsonl`. The DOI record was independently matched against
   Crossref in Iteration 12 (title, author, journal, volume/pages, year).
   Claim–source links: 1,301 → 1,302. Sourceless claims: 16 → 15 (remaining 15 are
   explicitly labelled gap/uncertainty markers).

2. **CORR-0025 — Mapping summary provenance stamp.** `faculty/mapping_summary.json`
   carried `release=CONTENT-RELEASE-1.2`, `generated=2026-12-12` inside Release 1.5,
   propagating a stale stamp into website derived data. Stamp corrected to
   `CONTENT-RELEASE-1.6` / `2026-12-17`. All counts in the file were recomputed in
   Iteration 12 and are unchanged/correct (tiers 150/214/124; unmapped fields
   FLD-EM-05, FLD-PI-06, FLD-RE-07, FLD-SE-07).

## What is NOT changed

All taxonomy, topics, questions, claims wording (except CLM-BI00097 classification),
sources, faculty, publications, trends, field documents, evidence statuses, and
all genuine scientific contradictions are unchanged from Release 1.5.
Releases 1.5, 1.4, 1.3, 1.2, 1.1, the Phase 3 freeze, and all manifests remain
byte-identical.

See `VERSION.json`, `CORRECTION_HISTORY.jsonl` (CORR-0024, CORR-0025),
`RELEASE_MANIFEST.json` and `MANIFEST_SELF_SHA256.txt` for provenance and checksums.
Full audit: `Reports/PRODUCT_IMPROVEMENT_ITERATION_12/`.
