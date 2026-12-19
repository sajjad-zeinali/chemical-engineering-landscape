# 05 — Conceptual clarity, differentiation, redundancy, internal consistency

## Differentiation: strong where written, weak where templated

Field documents differentiate *excellently* when authors wrote boundary sections: FLD-EM-01's object-of-study rule (method-developers → EM-01; method-users stay home), FLD-TF-01's out-of-scope homes list, FLD-PI-08's SX-method-vs-extractive-object split. The failures are structural, at taxonomy-label level:

### P2 — DIF-C1: taxonomy labels do not differentiate
`fields.json` indicative subfields are lowercase fragments ("single-phase", "gas–liquid", "conduction/convection/radiation") — slugs, not names a student can compare. Neighbouring fields with genuinely confusable boundaries rely entirely on prose: FLD-RE-04 vs FLD-BI-02 (biocatalysis), FLD-TF-04 vs FLD-RE-02/07 (catalysis fundamentals vs reactors vs materials), FLD-PS-01 vs PS-06 vs PS-02 (synthesis/integration/modelling), FLD-EM-01 vs EM-05 vs PS-04/07 (AI method vs discovery vs optimisation/monitoring), FLD-SE-04 vs FLD-EN-05 (adsorption vs CCUS). FLD-PI-08 is a scope grab-bag (flotation, hydrometallurgy, Haber–Bosch, cement, sulfuric acid, nuclear SX, pulp) whose one-line `scope_design` ("Extractive and bulk production") cannot signal these are six industries sharing unit operations. **Correction (existing evidence):** display-name subfields + one-line boundary rule per confusable pair, harvested from field-doc §A text. No taxonomy change (names already exist in docs). **Confidence: high.**

### P2 — DIF-C2: "candidate MTH addition" workflow language on student pages
FLD-MA-01/02/03/04/05/06/07/08 and FLD-PS-07 §D tables list methods as "(candidate MTH addition)" — 4–7 per MA field (e.g. FLD-MA-07: coating formulation, joint testing, electrochemical tests, ink testing, detergent evaluation). Students meet internal taxonomy-process jargon for unnamed methods (rheometry variants, EIS/polarisation, lap-shear testing) with no ID, no definition, and no explanation of why they are candidates. This also blurs the method/topic/technology distinction the corpus elsewhere teaches carefully. **Correction (existing evidence):** either register minimal vocabulary entries from the passages already written, or demote to prose without candidate language. Owner decision needed on which; both are evidence-neutral. **Confidence: high.**

### P2 — CLAR-C1: method/technology/process confusion at tag level
The same word exists at multiple entity levels with no linking record: *distillation* (FLD-SE-01 + PRC-003), *crystallization* (FLD-SE-06 + PRC-009), *membrane module* (TEC-003) vs *membrane separations* (FLD-SE-05), *microreactor* (TEC-002) vs FLD-RE-05. Field docs handle this correctly in prose; the bare PRC/APP records (see §04 P3) leave index pages ambiguous. **Correction:** cross-link sentences harvested from field docs ("PRC-003 is implemented by FLD-SE-01…"), no new entities.

## Redundancy (consolidate pointers, do not delete content)

- **Triple explanation of the same methods:** field-doc §D tables + vocabulary educational payloads + promoted edu panels (+ guides) explain e.g. CFD in up to four places at four depths. Value is real (each context differs) but unlinked duplication invites drift (already visible: MTH-053 definition vs fragment explanation vs PS-03 §D). Recommendation: single-source the definition sentence; let contexts link rather than restate. **P2, grouped with EDU-C2.**
- **`Data/taxonomy/topics.json` duplicates the nine domain topic files content-identically** (248 duplicates, 0 content diffs). Internal redundancy only — Site payload has 248 distinct topics, so no student duplication. Recommend generating one from the other at build time. **P3.**

## Internal consistency (stale text after evidence additions)

### P2 — CON-C1/C2/C3 (grouped consistency batch)
- **CON-C1:** FLD-PI-08 §A still states pulp-and-paper "is not populated" / `no citable data`, contradicting its own §C table + coverage notes ("former gap is closed", CLM-PI00150/51). Classic superseded-gap residue.
- **CON-C2:** three different `claim_count` definitions are *described* across documents — distinct-in-doc (TF-01/06, BI-06), target_id-based registry definition (PI-08 notes), target-based 11-claim note (MA-07 footer, while its frontmatter 19 = distinct-in-doc). Counts are correct (66/67 verified); the *notes* disagree with each other and, for PI-08/MA-07, with the counts. Students/instructors cannot reproduce the numbers from the stated rules.
- **CON-C3:** FLD-EN-04 frontmatter claim_count off by one (7 vs 6). Trivial alone; grouped here as the builder's count-note fix covers it.
- Acronym load: field docs use unglossed acronyms beyond the 51-term gloss set (SX, DAO, BAT, TRL, GANEX, HLB in PI-08/MA-07…) while tier-3 glosses cover only scoped terms (e.g. numbering-up in RE-05). **P3** — extend glosses from field-doc passages opportunistically during other batches; do not run a standalone acronym campaign.

## Net judgement on clarity

Within-document clarity is a strength to preserve (assumptions/variables/significance discipline on every equation in sampled docs). Cross-document clarity — labels, tags, dual panels, workflow jargon — is where a student actually gets lost. All fixes above are harvesting/labelling work on existing text.
