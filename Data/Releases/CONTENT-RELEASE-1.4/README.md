# CONTENT-RELEASE-1.4 — Iteration 8 Successor Correction

**Previous release:** `CONTENT-RELEASE-1.3` (left immutable)
**Baseline:** `PHASE3-FREEZE-2026-12-12` (unchanged)
**Integration:** successor correction, 2026-12-17 (Product Improvement Iteration 8)

## Applied corrections (CORR-0022)

1. **Taxonomy split-file synchronisation (21 references).** CORR-0021 (release 1.3) removed 21
   dangling topic→source and question→source references to six non-existent source IDs
   (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020) from the canonical
   `taxonomy/topics.json` / `taxonomy/questions.json`. The per-domain split files
   (`topics_BI.json`, `topics_MA.json`, `topics_PI.json`, `topics_RE.json`) still carried the
   same 21 references. They are now removed there as well, so every taxonomy file in the
   release is internally consistent. No source records were fabricated.
2. **Field-document corrections** (details in `CORRECTION_HISTORY.jsonl` and
   `Reports/PRODUCT_IMPROVEMENT_ITERATION_8/`):
   - `FLD-PS-07`: SHAP additive form corrected to f(x) ≈ φ0 + Σφi (instance attributions).
   - `FLD-PI-04`: Hawkins skin radius corrected to the damaged-zone radius rd.
   - `FLD-PS-05`: incompressible-discharge assumption added to the orifice source term.
   - `FLD-EN-04`: five miscited `CLM-EN00016` markers (IRENA bioenergy claim) removed or
     replaced with the salt-PCM claim `CLM-EN00024`; parenthesis and duplicated-word typos fixed.
   - `FLD-TF-06`: stray `/1` removed from the fluidization pressure-drop balance.
   - `FLD-BI-04`, `FLD-BI-05`, `FLD-MA-07`, `FLD-PI-03`, `FLD-EN-09`: stale "superseded gap"
     sentences aligned with the verified evidence already present in each document body.
   - `FLD-BI-06`: claim-ID footer completed (CLM-BI00187–CLM-BI00192).
   - `FLD-SE-03`, `FLD-EN-01`, `FLD-EN-03`: missing-space typographic fixes.

## What is NOT changed

`CONTENT-RELEASE-1.3`, `CONTENT-RELEASE-1.2`, `CONTENT-RELEASE-1.1`, the frozen baseline, the
parent project, all canonical IDs, all claim/source/topic/question records, all evidence
statuses and confidence levels, and all genuine scientific contradictions are unchanged.

See `VERSION.json`, `CORRECTION_HISTORY.jsonl`, `RELEASE_MANIFEST.json` and `MANIFEST_SELF_SHA256.txt`
for provenance and checksums.
