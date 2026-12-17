# Phase 1 Coverage Baseline and Anti-Omission Audit

**Taxonomy version:** 1.0 · **Date:** 2026-12-12 · **Status:** baseline established before content batches.

## 1. Baseline confirmation

The approved structure is **9 domains / 67 fields**. Structured records were generated directly from `GLOBAL_CHE_TAXONOMY_DESIGN.md` by `Scripts/build_taxonomy_baseline.py` and are stored in `Data/taxonomy/domains.json`, `Data/taxonomy/fields.json`, `Data/config/vocabularies.json` and `Data/taxonomy/version.json`. No field was added, removed or renamed to improve appearance. Stable IDs from the approved design are preserved.

| Domain | Fields | Traditional/industrial weight | Emerging/interdisciplinary weight |
|---|---:|---|---|
| DOM-TF Foundations and Transport Phenomena | 6 | Very high — foundational core | Low |
| DOM-RE Reaction Engineering and Catalysis | 7 | Very high — core | Moderate (photocatalysis, plasma) |
| DOM-SE Separation Processes and Unit Operations | 9 | Very high — oldest industrial core | Moderate (advanced membranes, MOFs) |
| DOM-PS Process Systems, Design and Control | 7 | High — established core | High (data-driven monitoring, multi-agent) |
| DOM-MA Materials, Polymers and Product Engineering | 8 | High — polymers, coatings, formulation | High (nano/2D materials, additive manufacturing) |
| DOM-BI Biotechnology, Pharmaceutical and Biomedical | 7 | High — fermentation, bioprocess, food | High (synthetic biology, tissue engineering) |
| DOM-EN Energy, Environment and Sustainability | 9 | High — water/air/waste treatment | High — hydrogen, electrochemistry, CCUS, LCA |
| DOM-PI Petroleum, Minerals and Heavy Process Industries | 8 | Very high — traditional heavy industry | Moderate (unconventional resources, UHS) |
| DOM-EM Emerging and Interdisciplinary Frontiers | 6 | Low by definition | Very high |
| **Total** | **67** | — | — |

The intentional weighting is toward established core areas (TF, RE, SE, PS, PI = 37 fields), with emerging fields present but not dominant (EM = 6 fields). This satisfies the requirement not to over-represent fashionable topics.

## 2. Q2 disciplinary boundary — resolved

Owner decision Q2 is approved: adjacent disciplines are included **only where Chemical Engineering plays a central, substantive role**.

- Nuclear engineering as a whole is **not** an independent Chemical Engineering domain. `FLD-PI-09` remains **reserved and inactive**; the taxonomy stays at 67 fields.
- Relevant nuclear chemical-processing topics are placed inside existing fields:
  - solvent extraction / purification of actinides → `FLD-SE-03` (Liquid–Liquid Extraction) and `FLD-PI-08` (bulk/inorganic processing), via cross-reference;
  - radioactive wastewater / waste chemical treatment → `FLD-EN-07` (Water and Wastewater Engineering) and `FLD-EN-08` (Solid Waste, Recycling and Circular Economy), via cross-reference;
  - porous/framework materials for separations → `FLD-MA-04`, `FLD-SE-04`, `FLD-SE-05`.
- Advanced materials, bioprocesses, energy systems and environmental treatment already have dedicated fields (`DOM-MA`, `DOM-BI`, `DOM-EN`).
- No field was created merely because a topic is fashionable or interdisciplinary.

## 3. Coverage checklist (from approved taxonomy design §8)

| Checklist item | Home field(s) | Baseline status |
|---|---|---|
| Distillation, absorption, extraction, crystallization, drying, filtration, mixing | FLD-SE-01, 02, 03, 06, 07, 08 | Covered by approved fields |
| Heat exchanger design, refrigeration, cryogenics, industrial gas separation | FLD-TF-02, FLD-PS-01/06, FLD-SE-09 | Covered |
| Particle technology, powder handling, fluidization, dust/safety | FLD-TF-06, FLD-RE-01/02, FLD-SE-07 | Covered |
| Polymerization reactors, polymer processing, rubber/elastomers | FLD-RE-06, FLD-MA-01/02 | Covered |
| Petrochemicals, refining, heavy oil/upgrading, gas processing | FLD-PI-05, FLD-PI-06, FLD-SE-02/09 | Covered |
| Fertilizers, bulk chemicals, cement, ceramics, minerals processing, pulp and paper | FLD-PI-08 | Covered (single field; verify internal breadth in content) |
| Corrosion, fouling, materials durability, process safety | FLD-MA-07, FLD-SE-05, FLD-PS-01/06, FLD-PS-05 | Covered as topics/subfields, not standalone fields |
| Nuclear chemical engineering / fuel-cycle processing | FLD-SE-03/04/05, FLD-EN-07/08, FLD-PI-08 (cross-references) | Resolved by Q2; no standalone field |
| Food, pharmaceutical manufacturing, detergents/formulation, coatings | FLD-BI-07, FLD-BI-05, FLD-MA-07 | Covered |
| Water/wastewater, air pollution, solid waste, remediation | FLD-EN-06/07/08 | Covered |
| Foundational thermodynamics, transport, kinetics | FLD-TF-01/02/03/04 | Covered; retained despite age |
| Emerging/interdisciplinary areas | FLD-EM-01…06 plus cross-links from all domains | Covered without promotion over core fields |

## 4. Entity-dimension separation (verified in baseline records)

Domains (`DOM-`), fields (`FLD-`), subfields (`SUB-`) are structural. Topics (`TOP-`), research questions (`QST-`), methods (`MTH-`), technologies (`TEC-`), industrial processes (`PRC-`) and applications (`APP-`) are separate typed entities in `Data/config/vocabularies.json` and the per-domain topic registers. A method used by a field does not become a field; an application does not become a field. This is enforced in the field template and validated by `Scripts/validate_phase1.py`.

## 5. Known baseline limitations to be addressed by content batches

1. Indicative subfields (301) are design-level strings and must be validated against literature; some will merge or split with a logged reason.
2. Initial controlled vocabularies (34 methods, 14 technologies, 10 processes, 9 applications) are seeds; batches may add entries with canonical name, aliases and a source.
3. Cross-field overlap register entries will be produced from field-document cross-reference tables and merged into `Data/registry/relations.jsonl`.
4. Coverage status per field will be updated from field-document front matter after batches complete; no field is marked COMPLETE on the basis of this baseline alone.
