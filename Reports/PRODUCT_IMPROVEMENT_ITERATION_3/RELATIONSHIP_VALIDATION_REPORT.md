# Relationship Validation Report — Iteration 3

**Tool:** `Scripts/validate_discovery_relationships.py --output Reports/PRODUCT_IMPROVEMENT_ITERATION_3/_relationship_validation.json`
**Verdict:** `PASS` (0 errors, 1 disclosed warning)

## 1. Checks executed

| Check | Result |
|---|---|
| Discovery nodes | 2,959 (matches the canonical search index) |
| Discovery edges | 14,137 |
| Relationship labels | 102 registered descriptive labels |
| Edge endpoints | Every source and target resolves to a canonical node among kept edges |
| Canonical routes | All 2,959 node `href` values resolve to a built HTML file in `Site/dist/` |
| Claim → source edges | All 1,301 checked against `claims.json` `source_ids`; no fabricated link |
| Qualification notes | Faculty edges retain tier/confidence; claim-status edges retain the exact evidence code |
| Excluded attribution | No `SUT-019 → PUB-0113` edge exists in the graph |
| Canonical node counts | 301 subfields, 1,000 claims |
| Skipped edges | 42 disclosed with examples (warning, not an error) |

## 2. Relationship families used

Direct authoritative: domain→field; field→subfield; subfield→parent field; field→topic; field→faculty (with tier/confidence); field→trend; field→related field/method/technology/topic (`relations.json`); topic→question/source; question→source; faculty→field; faculty→publication (active only); publication→faculty (active only); trend→field/source; claim→target field/subfield/topic; claim→source; source→field; method/technology→field (reverse of field-origin relation).

Derived and explicitly labelled: field→publication via mapped researchers (1,136 edges, note states it is not a direct field–publication link); sibling subfields sharing a parent field (note states it is not a direct scientific relation).

## 3. Skipped edges

42 proposed edges were skipped because the target has no canonical node. All are topic↔source references where the cited `SRC-*` identifier is not present in `sources.json` (examples: `TOP-BI-06 → SRC-BI0010`, `TOP-MA-01 → SRC-MA0001`). They are recorded in the generated index (`skipped_edges`, `skipped_examples`) and in `_relationship_validation.json`. No placeholder source page was invented.

## 4. Negatives confirmed

- No relationship was generated from word similarity or shared keywords.
- No unverified attribution enters the graph; PUB-0113 remains qualified on its own pages.
- No claim→source edge exists unless `claims.json` records that `source_id`.
- Edges without a built canonical destination are not rendered.

## 5. Defect found by this validator

The first validation run failed on 14 technology nodes: the generator produced `technologys/<id>/` instead of `technologies/<id>/`. The generator was fixed, data and site were regenerated, and the validator then passed. This defect also affected Iteration 2 search results and is corrected in the regenerated `search-index.json`.
