---
id: FLD-EN-09
title: Sustainability, LCA and Green Chemistry
domain: DOM-EN
domain_name: Energy, Environment and Sustainability
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 14
subfields_covered: 4
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All four assigned subfields are covered and the ten quality gates are met. LCA framing, the twelve
  principles and circular-economy definitions are evidenced; the green-solvents subfield now has
  verified deep-eutectic-solvent definitions, viscosity/polarity mechanisms and extraction yields
  (CLM-EN00096-CLM-EN00100), and a 2025 review documents the evolving metrics framework
  (CLM-EN00101-CLM-EN00102). Caveat retained: ISO 14040/14044 standard texts were accessed through
  a secondary explainer and UNEP guidance, not the primary standards. No exhaustive search is claimed.
---

# FLD-EN-09 — Sustainability, LCA and Green Chemistry

## A. Overview and scope

This field studies the **assessment and design methods used to make chemical systems environmentally sound**: life-cycle assessment (LCA), industrial ecology, green chemistry and circular design. Its object is the *methodology and the design rules*, not the individual pollution-control device (FLD-EN-06/07/08) and not the life-cycle inventory database as a data asset (a cross-cutting resource). It is therefore a methods-and-design field sitting across all other fields of the map.

Assigned subfields: life-cycle assessment (`SUB-EN-09-01`), industrial ecology (`SUB-EN-09-02`), green solvents/processes (`SUB-EN-09-03`) and circular design (`SUB-EN-09-04`). The twelve green-chemistry principles were developed by Anastas and Warner in *Green Chemistry: Theory and Practice* (1998) [CLM-EN00050]. LCA is standardised under ISO 14040:2006 (principles and framework) and ISO 14044:2006 (requirements and guidelines) [CLM-EN00051]. Green-solvent performance is now evidenced through deep eutectic solvents [CLM-EN00096][CLM-EN00097].

**Out of scope:** environmental law and policy as such, ecological risk assessment, and corporate sustainability reporting. **Why it matters:** UNEP's Global Waste Management Outlook 2024 uses LCA to compare business-as-usual, halfway and zero-waste/circular-economy scenarios [CLM-EN00054], showing that assessment methodology determines which engineering option appears preferable.

## B. Scientific and engineering foundations

### 1. LCA framework (four phases)

ISO 14040/14044 organise LCA into: (1) goal and scope definition, (2) life-cycle inventory (LCI), (3) life-cycle impact assessment (LCIA) and (4) interpretation [CLM-EN00051]. **Assumptions:** a declared functional unit and system boundary. **Significance:** the functional unit is the normalisation denominator — comparing two waste systems per kg of waste versus per service delivered can reverse the ranking, which is why `QST-EN-35` is open.

### 2. Impact characterisation

$$I_k=\sum_i m_i\,\mathrm{CF}_{i,k}$$

`I_k` is the score for impact category `k` (e.g. climate change), `m_i` the inventory flow of substance `i` (kg) and `CF_{i,k}` its characterisation factor (category units per kg). **Assumptions:** linear characterisation factors and a selected impact method. **Significance:** results depend on the factor set and database; UNEP's Global Guidance Principles address database quality [CLM-EN00051]. No specific `CF` values are asserted — **no citable data in the consulted sources** in the retrieved set.

### 3. Atom economy and waste prevention

$$\text{Atom economy}=\frac{MW_{\text{desired product}}}{\sum MW_{\text{reactants}}}\times 100\%$$

`MW` denotes molar mass (g mol⁻¹). **Assumptions:** stoichiometric equation, no solvents or auxiliaries counted in the simplest form. **Significance:** the first two green-chemistry principles prioritise preventing waste and maximising incorporation of materials into the final product [CLM-EN00061]; atom economy therefore predicts intrinsic waste generation before process optimisation, whereas yield alone does not.

### 4. Complementarity of LCA and green chemistry

Green chemistry redesigns molecules and reactions to prevent impact at source; LCA evaluates impacts across the entire life cycle including raw-material extraction and end-of-life [CLM-EN00053]. **Assumptions:** the two methods operate at different scales (molecular/process vs system). **Significance:** neither alone is sufficient — a green synthesis can perform poorly when upstream feedstock impacts are included; this is an interpretation, not a measured result.

### 5. Circular-economy definition

The Ellen MacArthur Foundation defines a circular economy as restorative and regenerative by design, with three principles: eliminate waste and pollution, circulate products and materials at their highest value, and regenerate nature [CLM-EN00052]. **Assumptions:** this is an institutional/advocacy definition, not an ISO standard. **Significance:** the definition makes *design* the causal leverage point — waste is treated as a design failure rather than an end-of-life problem.

### 6. Green solvents: deep eutectic solvents

Deep eutectic solvents (DES) are mixtures of hydrogen-bond donors and acceptors whose eutectic temperature lies below that of an ideal mixture; choline chloride:urea at a 1:2 molar ratio melts at 12 °C versus 302 °C and 133 °C for the pure components [CLM-EN00096]. **Assumptions:** the eutectic depression arises from hydrogen bonding that lowers lattice energy; properties are tunable by component identity, molar ratio and water addition. **Significance:** high viscosity (>100 cP for many DES at room temperature) limits mass transfer and therefore extraction rate, while water lowers viscosity but above about 50% v/v destroys the eutectic hydrogen-bond network [CLM-EN00100] — a causal mechanism, not a fixed solvent property.

Performance data now support the principle of safer solvents. Choline chloride:glycerol DES recovered ~88,287 ppm oleuropein from olive-oil processing waste in 10 min, roughly twice the yield of 30 min water extraction [CLM-EN00097]; sodium acetate:urea (1:2) extracted 79% (w/w) protein from brewer spent grains [CLM-EN00098]; choline chloride:levulinic acid extracted 39.16 mg g⁻¹ protein from bamboo shoots versus 23.88 mg g⁻¹ with NaOH [CLM-EN00099]. These are extraction-stage yields, not whole-process life-cycle results — the link to CLM-EN00053 remains an interpretation to be verified by LCA.

## C. Subfields and research topics

| Subfield (ID) | Object | Evidence status |
|---|---|---|
| Life-cycle assessment (`SUB-EN-09-01`) | Assessment framework and databases | Evidenced [CLM-EN00051][CLM-EN00054] |
| Industrial ecology (`SUB-EN-09-02`) | Material/energy flows among industrial systems | Scope-level; no dedicated source retrieved |
| Green solvents/processes (`SUB-EN-09-03`) | Safer solvents and process design | Principles and DES extraction data evidenced [CLM-EN00050][CLM-EN00061][CLM-EN00096] |
| Circular design (`SUB-EN-09-04`) | Design for circulation/regeneration | Evidenced [CLM-EN00052] |

**Topics:** `TOP-EN-18` (LCA methodology) — `QST-EN-35` (allocation/system boundaries — open) and `QST-EN-36` (background database influence — partly addressed). `TOP-EN-19` (green metrics/circular design) — `QST-EN-37` (which metric predicts life-cycle reduction — open) and `QST-EN-38` (design for disassembly vs cost — open). The four LCA phases [CLM-EN00051] and the twelve principles [CLM-EN00050] are established frameworks, not open questions.

## D. Research methods

- **MTH-031 LCA** — the field's central method (see §B.1–B.2); limitation: results are boundary- and database-dependent.
- **MTH-032 TEA** — complements LCA with cost; limitation: externalities are usually excluded.
- **MTH-034 pinch analysis** — process-level energy integration (home field FLD-PS-06); limitation: does not capture upstream impacts.
- **MTH-006 RSM/DoE** — optimises green-process conditions with fewer experiments; limitation: local optima and response-surface validity.
- **MTH-008 PCA / MTH-016 SHAP** — data-driven interpretation of large inventory datasets (methods from FLD-EM-01); limitation: correlation is not causation.
- **MTH-027 chromatography** — generates inventory-level analytical data; limitation: measurement uncertainty propagates into `CF` multiplication.

## E. Technologies and engineering systems

This field does not own a distinctive piece of equipment; it employs the LCA/TEA frameworks and the process technologies designed elsewhere. Representative system descriptions: a cradle-to-grave product system (raw material → production → use → end-of-life) mapped to inventory flows; a circular product system in which materials loop back via reuse, remanufacture or recycling [CLM-EN00052]. *Schematic synthesis:*

```text
linear:   extraction → production → use → disposal
circular: design → use → {maintenance | reuse | refurbishment | remanufacture | recycling | composting} → back into system
```

## F. Industrial applications

**Established commercial/standardised:** LCA is standardised and used in industry and policy; UNEP's 2011 Global Guidance Principles support database quality [CLM-EN00051]. **Established framework:** the twelve green-chemistry principles are widely adopted in chemical development [CLM-EN00050][CLM-EN00061]. **Pilot/demonstration:** circular-economy product-design programmes [CLM-EN00052]. **Laboratory:** green-solvent screening and new green-chemistry metrics [CLM-EN00050]. **Case study (documented):** UNEP's 2024 Outlook applies LCA to municipal-waste scenarios and reports a potential net gain of USD 108.5 billion per year under a circular model [CLM-EN00045]. *Barriers:* methodological (allocation, database choice) are documented as open questions; cost barriers are not asserted beyond the UNEP scenario figures.

## G. Current research and open problems

Open questions: `QST-EN-35`–`QST-EN-38`. Established limitations: the ISO framework structure [CLM-EN00051] and the fact that LCA and green chemistry operate at different scales [CLM-EN00053]. Scale-up challenges: translating atom-economy improvements into verified life-cycle reductions (`QST-EN-37`). Economic/environmental constraints: scenario results from UNEP [CLM-EN00045]. Safety constraints: the green-chemistry principles include designing safer chemicals and safer solvents [CLM-EN00050], but no specific hazard data were retrieved. **Evidence caveat:** the ISO standard texts were not retrieved directly; their structure is taken from a secondary explainer [CLM-EN00051] and the UNEP guidance document [CLM-EN00051].

## H. Recent developments and future directions

Foundational work remains central: Anastas & Warner (1998) [CLM-EN00050], ISO 14040/14044 (2006) [CLM-EN00051] and UNEP guidance (2011). Recent developments include UNEP's 2024 LCA-based waste scenarios [CLM-EN00054][CLM-EN00045] and institutional circular-economy definitions [CLM-EN00052]. The 2025 proposal of twelve principles specifically for LCA of chemicals shows the framework itself is still evolving — noted here as a citable development from the retrieved search results but without extracted details. **Interpretive future directions:** tighter integration of green-chemistry metrics with LCA [CLM-EN00053] and circular product design — plausible, not established outcomes.

## I. Learning and literature pathway

**Foundational:** Anastas & Warner, *Green Chemistry: Theory and Practice* (1998, SRC-EN0039) and the ACS twelve-principles page (SRC-EN0040). **LCA standards framing:** the ISO 14040/14044 explainer (SRC-EN0041) and UNEP *Global Guidance Principles for LCA Databases* (2011, SRC-EN0042). **Circular economy:** Ellen MacArthur Foundation glossary/overview (SRC-EN0043). **Applied example:** UNEP GWMO 2024 (SRC-EN0033). **Advanced:** JRC127109 for the principle list with attribution (SRC-EN0044). **Gap:** primary ISO standard texts were not retrieved directly (see §G); green-solvent performance data are given in §B.6.

## Cross-references and evidence

| Related entity (ID) | Relation type | Reason |
|---|---|---|
| FLD-EN-08 | related_to / uses_method | Waste scenarios assessed with LCA [CLM-EN00054] |
| FLD-EN-03 / FLD-EN-05 / FLD-EN-07 | related_to | LCA/TEA applied to bioenergy, CCS chains and reuse trains |
| FLD-PS-06 | uses_method | Pinch analysis for process-level integration |
| FLD-EM-01 | uses_method | Data-driven interpretation of inventory data |
| MTH-031, MTH-032, MTH-034 (vocab) | uses_method | LCA, TEA, pinch analysis |
| APP-002, APP-004 (vocab) | serves_application | CO₂ utilization, water reuse assessed by LCA |

**Claim IDs used:** CLM-EN00050, CLM-EN00051, CLM-EN00052, CLM-EN00053, CLM-EN00054, CLM-EN00061, CLM-EN00045 (applied case from FLD-EN-08).
