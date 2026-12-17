# Reconstruction & Classification of the 21 Removed Relationships — Iteration 8.2

**Project:** Chemical Engineering Research Landscape  
**Iteration:** 8.2  
**Date:** 2026-12-17

---

## 5. Reconstruction of all 21 original relationships

The 21 relationships were originally present in the per-domain taxonomy split files as `source_ids` entries citing the six alias IDs. CORR-0021 (Release 1.3) removed them from canonical `topics.json`/`questions.json`; CORR-0022 (Release 1.4) removed them from the split files. All 21 were reconstructed from the Release 1.3 → 1.4 taxonomy diff (each alias ID removed from a `source_ids` array), then verified against Release 1.4 canonical records.

**Verification that no valid source was accidentally removed:** For each of the 21 records, the set of non-alias `source_ids` is identical between Release 1.3 and Release 1.4 (only re-indexed). Only the alias IDs were removed. Independently confirmed.

The 21 reconstructed relationships, with original context:

| # | Record | Type | Field | Record name / statement | Alias removed | Other sources kept |
|---|---|---|---|---|---|---|
| 1 | TOP-BI-06 | topic | FLD-BI-02 | Enzyme stability and immobilisation | SRC-BI0010 | SRC-BI0011, SRC-BI0012 |
| 2 | QST-BI-11 | question | TOP-BI-06 | How do internal diffusion and support geometry interact with immobilisation chemistry | SRC-BI0010 | SRC-BI0011 |
| 3 | TOP-BI-27 | topic | FLD-BI-06 | Organs-on-chips and microfluidic cell analysis | SRC-BI0040 | (none) |
| 4 | QST-BI-44 | question | TOP-BI-27 | Which organ functions must be reproduced for a chip model to be predictive of a… | SRC-BI0040 | (none) |
| 5 | QST-BI-45 | question | TOP-BI-27 | How should perfusion and mechanical cues be scaled to match physiological transp… | SRC-BI0040 | (none) |
| 6 | TOP-MA-01 | topic | FLD-MA-01 | Chain-growth polymerization mechanisms and kinetics | SRC-MA0001 | SRC-MA0003, SRC-MA0004 |
| 7 | TOP-MA-02 | topic | FLD-MA-01 | Step-growth polymerization and molecular-weight distribution control | SRC-MA0001 | SRC-MA0003 |
| 8 | TOP-MA-03 | topic | FLD-MA-01 | Copolymer composition and sequence control | SRC-MA0001 | SRC-MA0002 |
| 9 | TOP-MA-05 | topic | FLD-MA-01 | Polymer blends and characterization | SRC-MA0001 | SRC-MA0003, SRC-MA0053, SRC-MA0054, SRC-MA0055, SRC-MA0056 |
| 10 | TOP-MA-29 | topic | FLD-MA-06 | Conductive and triboelectric functional materials | SRC-MA0034 | SRC-MA0032, SRC-MA0033, SRC-MA0035 |
| 11 | QST-MA-01 | question | TOP-MA-01 | How do initiation efficiency, propagation rate and termination/transfer pathways… | SRC-MA0001 | SRC-MA0003 |
| 12 | QST-MA-02 | question | TOP-MA-01 | Under what conditions does the steady-state assumption for radical concentration… | SRC-MA0001 | (none) |
| 13 | QST-MA-03 | question | TOP-MA-02 | Can MWD be tailored independently of conversion in step-growth systems using fee… | SRC-MA0001 | SRC-MA0003 |
| 14 | QST-MA-05 | question | TOP-MA-03 | How reliable are terminal-model reactivity ratios for predicting copolymer compo… | SRC-MA0001 | SRC-MA0002 |
| 15 | QST-MA-09 | question | TOP-MA-05 | Which characterization combination gives an unbiased molar-mass distribution for… | SRC-MA0001 | SRC-MA0003 |
| 16 | QST-MA-10 | question | TOP-MA-05 | What are the governing parameters of phase separation and compatibilization in p… | SRC-MA0001 | SRC-MA0053, SRC-MA0054, SRC-MA0055, SRC-MA0056 |
| 17 | QST-MA-57 | question | TOP-MA-29 | How do material pair tribopolarity and surface micropatterning determine TENG ou… | SRC-MA0034 | SRC-MA0032, SRC-MA0035 |
| 18 | TOP-PI-31 | topic | FLD-PI-08 | Hydrometallurgical leaching and solvent extraction | SRC-PI0067 | SRC-PI0068, SRC-PI0069, SRC-PI0070 |
| 19 | QST-PI-034 | question | TOP-PI-31 | Which extractant architectures improve selectivity between chemically similar ra… | SRC-PI0067 | SRC-PI0070 |
| 20 | TOP-RE-08 | topic | FLD-RE-04 | Enzyme kinetics and immobilization engineering | SRC-RE0020 | SRC-RE0016, SRC-RE0017, SRC-RE0019, SRC-RE0048 |
| 21 | QST-RE-15 | question | TOP-RE-08 | Which support and method combinations suppress fouling and leaching while preser… | SRC-RE0020 | SRC-RE0019 |

All 21 records exist in canonical Release 1.4 `topics.json`/`questions.json`. None contained an alias as an active reference at the start of this iteration (all had been removed). No primary ID was already present in any record's `source_ids` (no duplication risk on restoration).

---

## 6. Classification and justification for each relationship

Classification key (per mandate):
- **A — Safe normalization:** relationship valid; rewrite to canonical primary source ID
- **B — Safe alias resolution:** relationship valid; keep via alias-resolution mechanism
- **C — Invalid or misleading:** relationship should remain removed
- **D — Unresolved:** insufficient evidence for a defensible decision

**All 21 relationships classified as A — Safe normalization.**

Rationale (applies to all): Each primary source's title directly matches the topic/question subject matter (e.g., "Principles of Polymerization" for polymerization topics; "Solvent extraction: coordination chemistry" for solvent-extraction topics; "Industrial applications of immobilized enzymes" for enzyme-immobilisation topics), establishing topical relevance beyond mere source/DOI existence. Each relationship existed originally (project author intent). Each primary ID is resolver-able by the existing Builder. No primary ID was already present (no duplication). Cross-domain citation (e.g., a RE-domain source for a BI-domain topic) is an accepted pattern in this project's data model (sources carry a `fields` array that may span domains; `CONTRADICTION_AND_EVIDENCE_GAP_REGISTER` documents cross-domain duplicates).

| # | Record | Classification | Primary source (normalized to) | Justification |
|---|---|---|---|---|
| 1 | TOP-BI-06 | A | SRC-RE0019 | Immobilized-enzymes review directly supports "Enzyme stability and immobilisation" |
| 2 | QST-BI-11 | A | SRC-RE0019 | Same source; immobilisation-chemistry question |
| 3 | TOP-BI-27 | A | SRC-EM0013 | Organs-on-chips paper directly supports "Organs-on-chips and microfluidic cell analysis" |
| 4 | QST-BI-44 | A | SRC-EM0013 | Same source; organ-function chip question |
| 5 | QST-BI-45 | A | SRC-EM0013 | Same source; perfusion/scaling question |
| 6 | TOP-MA-01 | A | SRC-RE0024 | Odian "Principles of Polymerization" is the standard text for chain-growth polymerization |
| 7 | TOP-MA-02 | A | SRC-RE0024 | Standard text covers step-growth polymerization |
| 8 | TOP-MA-03 | A | SRC-RE0024 | Standard text covers copolymer composition |
| 9 | TOP-MA-05 | A | SRC-RE0024 | Standard text covers polymer blends/miscibility |
| 10 | TOP-MA-29 | A | SRC-EM0016 | TENG paper directly supports "Conductive and triboelectric functional materials" |
| 11 | QST-MA-01 | A | SRC-RE0024 | Standard text covers radical polymerization kinetics |
| 12 | QST-MA-02 | A | SRC-RE0024 | Standard text covers steady-state radical concentration |
| 13 | QST-MA-03 | A | SRC-RE0024 | Standard text covers MWD in step-growth |
| 14 | QST-MA-05 | A | SRC-RE0024 | Standard text covers terminal-model reactivity ratios |
| 15 | QST-MA-09 | A | SRC-RE0024 | Standard text covers polymer characterization |
| 16 | QST-MA-10 | A | SRC-RE0024 | Standard text covers phase separation/compatibilization |
| 17 | QST-MA-57 | A | SRC-EM0016 | TENG paper supports tribopolarity/TENG output question |
| 18 | TOP-PI-31 | A | SRC-SE0022 | Solvent-extraction coordination-chemistry paper directly supports hydrometallurgical SX |
| 19 | QST-PI-034 | A | SRC-SE0022 | Same source; extractant-selectivity question |
| 20 | TOP-RE-08 | A | SRC-BI0056 | Enzyme-immobilisation review directly supports "Enzyme kinetics and immobilization engineering" |
| 21 | QST-RE-15 | A | SRC-BI0056 | Same source; fouling/leaching/enantioselectivity question |

**No relationship was classified as C (invalid) or D (unresolved).** Every relationship is topically defensible and resolver-able.

**Limitation acknowledged:** Classification rests on source-title/topic topical matching and original author intent, not full-text re-reading of each source (consistent with the project's metadata-only verification-depth stance; see Iteration 8). A source's existence/DOI does not by itself prove it supports a specific claim, but here the title-topic correspondence is direct and specific.

---

## Machine-readable relationship mapping

`Reports/PRODUCT_IMPROVEMENT_ITERATION_8_2/relationships_restored.json` (concise):

```json
{
  "iteration": "8.2",
  "release": "CONTENT-RELEASE-1.5",
  "correction_id": "CORR-0023",
  "total_restored": 21,
  "alias_to_primary": {
    "SRC-BI0010": "SRC-RE0019",
    "SRC-BI0040": "SRC-EM0013",
    "SRC-MA0001": "SRC-RE0024",
    "SRC-MA0034": "SRC-EM0016",
    "SRC-PI0067": "SRC-SE0022",
    "SRC-RE0020": "SRC-BI0056"
  },
  "restorations": [
    {"record": "TOP-BI-06", "kind": "topic", "alias": "SRC-BI0010", "primary": "SRC-RE0019"},
    {"record": "QST-BI-11", "kind": "question", "alias": "SRC-BI0010", "primary": "SRC-RE0019"},
    {"record": "TOP-BI-27", "kind": "topic", "alias": "SRC-BI0040", "primary": "SRC-EM0013"},
    {"record": "QST-BI-44", "kind": "question", "alias": "SRC-BI0040", "primary": "SRC-EM0013"},
    {"record": "QST-BI-45", "kind": "question", "alias": "SRC-BI0040", "primary": "SRC-EM0013"},
    {"record": "TOP-MA-01", "kind": "topic", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "TOP-MA-02", "kind": "topic", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "TOP-MA-03", "kind": "topic", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "TOP-MA-05", "kind": "topic", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "TOP-MA-29", "kind": "topic", "alias": "SRC-MA0034", "primary": "SRC-EM0016"},
    {"record": "QST-MA-01", "kind": "question", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "QST-MA-02", "kind": "question", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "QST-MA-03", "kind": "question", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "QST-MA-05", "kind": "question", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "QST-MA-09", "kind": "question", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "QST-MA-10", "kind": "question", "alias": "SRC-MA0001", "primary": "SRC-RE0024"},
    {"record": "QST-MA-57", "kind": "question", "alias": "SRC-MA0034", "primary": "SRC-EM0016"},
    {"record": "TOP-PI-31", "kind": "topic", "alias": "SRC-PI0067", "primary": "SRC-SE0022"},
    {"record": "QST-PI-034", "kind": "question", "alias": "SRC-PI0067", "primary": "SRC-SE0022"},
    {"record": "TOP-RE-08", "kind": "topic", "alias": "SRC-RE0020", "primary": "SRC-BI0056"},
    {"record": "QST-RE-15", "kind": "question", "alias": "SRC-RE0020", "primary": "SRC-BI0056"}
  ],
  "classification": "all 21 = A (safe normalization)",
  "canonical_and_splits_updated": true
}
```
