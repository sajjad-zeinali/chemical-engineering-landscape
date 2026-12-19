---
id: FLD-EN-08
title: Solid Waste, Recycling and Circular Economy
domain: DOM-EN
domain_name: Energy, Environment and Sustainability
taxonomy_version: "1.0"
status: PARTIAL
last_reviewed: 2026-12-12
source_count: 7
claim_count: 11
subfields_covered: 4
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  Waste-generation/cost scenarios, plastics circularity and e-waste recovery are evidenced, and a
  consistent recent Eurostat dataset now gives EU thermal-treatment shares on a single stated
  denominator (CLM-EN00093, CLM-EN00095). The waste-to-energy contradiction is deliberately
  preserved (CLM-EN00094): the UNEP/ISWA figures in CLM-EN00049 mix collected-waste and
  jurisdiction-specific denominators, while Eurostat's MWRO-based 43.3% reuse-and-recycling rate
  differs from its 48.0% headline figure because reporting rules differ. No single global
  waste-to-energy rate is asserted, so status remains PARTIAL by honest self-assessment.
---

# FLD-EN-08 — Solid Waste, Recycling and Circular Economy

## A. Overview and scope

This field studies the **processing of solid waste and the recovery of materials and energy from it**. Its object is the waste-management system and its unit operations — collection logic, sorting, mechanical/chemical recycling, biological treatment, thermal treatment and residue management — not the design of the individual reactor as a reaction-engineering object (FLD-RE-01) and not the assessment methodology itself (FLD-EN-09).

Assigned subfields: e-waste (`SUB-EN-08-01`), bioleaching (`SUB-EN-08-02`), plastics recycling/upcycling (`SUB-EN-08-03`) and waste-to-energy (`SUB-EN-08-04`). UNEP projects municipal solid waste generation to grow from 2.1 billion tonnes in 2023 to 3.8 billion tonnes by 2050 [CLM-EN00043], making the field's engineering question one of scale and material routing rather than a marginal concern.

**Out of scope:** wastewater sludge treatment (FLD-EN-07), air emissions from incinerators (FLD-EN-06), LCA methodology (FLD-EN-09), and hydrometallurgical process chemistry as a primary object (FLD-PI-08). **Why it matters:** UNEP estimates 2020 direct waste-management cost at USD 252 billion, or USD 361 billion including hidden pollution, health and climate costs [CLM-EN00044].

## B. Scientific and engineering foundations

### 1. Material-flow accounting

$$R = \frac{M_{\text{recycled}}}{M_{\text{generated}}}\times 100\%$$

`R` recycling rate, `M_recycled` mass entering a recycling process, `M_generated` mass generated in the same boundary and year. **Assumptions:** consistent system boundary and dry mass basis; collection vs recycling must not be conflated. **Significance:** UNEP documentation reports that only about 19% of MSW is currently recycled in its accounting, and the distinction between *collected* and *recycled* is the reason different publications report different rates. No single global recycling percentage is asserted here beyond the UNEP scenario result.

### 2. Waste-hierarchy logic

Prevention > reuse > recycling > recovery (including energy recovery) > disposal. **Assumptions:** the hierarchy is a policy/engineering prioritisation, not a universal thermodynamic result; LCA is used to test exceptions [CLM-EN00054]. **Significance:** UNEP's 2024 Outlook explicitly applies the hierarchy and uses LCA to compare scenarios [CLM-EN00054], so the hierarchy's ordering is evidence-based at the system level rather than an intuition.

### 3. Mechanical vs chemical recycling of plastics

Mechanical recycling reprocesses the polymer without changing its backbone; chemical recycling (depolymerisation, pyrolysis, gasification) returns the material to monomers, intermediates or fuels; upcycling targets higher-value products. **Assumptions:** these are distinct routes with different feed tolerances. **Significance:** mechanical recycling is the most widely implemented route, with chemical recycling and upcycling reviewed as emerging complements [CLM-EN00048]. The causal reason is that mechanical recycling degrades polymer chains and cannot tolerate mixed/contaminated feeds, whereas chemical routes reset molecular weight — a mechanism-level explanation rather than a list.

### 4. Metal recovery and bioleaching

Bioleaching uses microorganisms (commonly Fe²⁺/Fe³⁺ oxidisers) to solubilise metals from e-waste:

$$\mathrm{Fe^{2+} \xrightarrow{\text{microbes}} Fe^{3+}},\qquad
\mathrm{M^0 + Fe^{3+} \rightarrow M^{n+} + Fe^{2+}}$$

`M` target metal (e.g. Cu). **Assumptions:** acidic, oxidising Conditions with active biomass. **Significance:** bio-assisted and green processing routes (bioleaching, deep eutectic solvents) are reviewed as low-impact alternatives for e-waste [CLM-EN00047]; the retrieved review supports the route concept but no specific recovery yield is asserted.

### 5. Thermal treatment and energy recovery

Incineration with energy recovery converts combustible waste to heat/electricity while reducing volume. UNEP/ISWA figures report about 15% of *collected* MSW incinerated with energy recovery, with thermal WtE shares of roughly 29% and 25% in the jurisdictions summarised there [CLM-EN00049]. A consistent recent dataset is now available: Eurostat reports that in 2023 the EU generated 511 kg of municipal waste per person, of which 129 kg (25.2% of *total generated*) was incinerated and 115 kg (22.5%) landfilled; incineration had fallen from 26.4% in 2013 and landfill from 29.7% [CLM-EN00093][CLM-EN00095]. **UNCERTAIN — contradiction preserved:** the UNEP/ISWA and Eurostat shares use different denominators (collected vs total generated) and different scopes (selected jurisdictions vs EU-27); Eurostat's own MWRO-based 2023 prepare-for-reuse-and-recycling rate is 43.3%, not the 48.0% headline figure, because reporting rules differ [CLM-EN00094]. These values are retained side by side; no single number is silently chosen and no global WtE rate is asserted.

## C. Subfields and research topics

| Subfield (ID) | Object | Evidence / maturity |
|---|---|---|
| E-waste (`SUB-EN-08-01`) | Generation, informal processing, recovery | Well reviewed [CLM-EN00047] |
| Bioleaching (`SUB-EN-08-02`) | Bio-assisted metal solubilisation | Review-level/emerging [CLM-EN00047] |
| Plastics recycling/upcycling (`SUB-EN-08-03`) | Material/monomer/product routes | Mechanical commercial; chemical/upcycling emerging [CLM-EN00048] |
| Waste-to-energy (`SUB-EN-08-04`) | Thermal/biological energy recovery | Commercial in some jurisdictions; UNEP/ISWA statistics UNCERTAIN [CLM-EN00049], EU shares consistent but scope-specific [CLM-EN00093] |

**Topics:** `TOP-EN-16` (plastics circularity) — `QST-EN-31` (break-even among mechanical/chemical/energy recovery — open) and `QST-EN-32` (stable markets for upcycled products — open). `TOP-EN-17` (e-waste/metals) — `QST-EN-33` (higher recovery without secondary residues — partly addressed) and `QST-EN-34` (unaccounted losses — open). `TOP-EN-24` (WtE statistics and denominator consistency) adds `QST-EN-47` (make shares comparable across jurisdictions — open). The 2.1→3.8 billion-tonne projection [CLM-EN00043] is an established scenario result, not a question.

## D. Research methods

- **MTH-031 LCA** — compares waste scenarios (UNEP's Outlook uses LCA for this [CLM-EN00054]). Limitation: allocation and avoided-burden assumptions dominate results.
- **MTH-032 TEA** — evaluates recycling/upcycling economics. Limitation: markets for secondary materials are volatile.
- **MTH-027 chromatography** — identifies polymer degradation products and e-waste leachate composition. Limitation: additive identification is incomplete.
- **MTH-024 TGA-FTIR** — thermal behaviour of mixed plastic waste and incinerator feeds. Limitation: heterogeneous samples give broad, hard-to-assign peaks.
- **MTH-020 SEM/TEM / MTH-021 XRD** — characterise bioleached residues and recovered metals. Limitation: secondary residues are heterogeneous.
- **MTH-030 reactor experimentation** — pyrolysis/gasification and leaching tests [CLM-EN00047][CLM-EN00048].

## E. Technologies and engineering systems

Technologies: material recovery facilities (sorting, optical/eddy-current separation), mechanical recyclers, depolymerisation/pyrolysis reactors, bioleaching reactors, incinerators with energy recovery (`PRC-008` is gasification, used for WtE variants), anaerobic digesters and engineered landfills. *Schematic synthesis of cited reports:*

```text
MSW → [sorting/MRF] → {reuse | mechanical recycling | chemical recycling/upcycling
                        | biological treatment | WtE (with energy recovery) | landfill}
E-waste → [manual/mechanical separation] → {pyrometallurgy | hydrometallurgy | bioleaching} → metals
```

## F. Industrial applications

**Established commercial:** mechanical plastics recycling, e-waste metal recovery, and incineration with energy recovery in jurisdictions where it is practised [CLM-EN00048][CLM-EN00047][CLM-EN00049]; the EU incinerated 129 kg of municipal waste per person in 2023 [CLM-EN00093]. **Pilot/demonstration:** chemical recycling and upcycling are reviewed as emerging [CLM-EN00048]. **Laboratory:** many bioleaching and deep-eutectic-solvent routes [CLM-EN00047]. **Case study (documented):** UNEP's *Turning off the Tap* concludes that only an integrated systemic shift from a linear to a circular plastics economy can keep plastics out of ecosystems [CLM-EN00046]; Eurostat provides a second, denominator-consistent worked example of EU treatment shares [CLM-EN00093]. *Barriers documented:* cost of waste management [CLM-EN00044], the gap between current and circular scenarios [CLM-EN00045], and inconsistent WtE statistics across sources [CLM-EN00049][CLM-EN00094]. Market barriers are raised as open questions (`QST-EN-32`).

## G. Current research and open problems

Open questions: `QST-EN-31`–`QST-EN-34` and `QST-EN-47`. Established limitations: scattered and inconsistent waste statistics — the contradiction between CLM-EN00049 (collected-waste and jurisdiction-specific bases) and CLM-EN00093/CLM-EN00094 (total-generated basis and differing reporting rules) is explicitly preserved rather than resolved — and the difference between collection and recycling rates. Scale-up challenges: informal-sector integration and secondary-residue management (`QST-EN-33`). Economic/environmental constraints are documented in UNEP scenarios [CLM-EN00044][CLM-EN00045]. Safety constraints were **no citable data in the consulted sources** in the consulted set and are not asserted. The 2026 e-waste statistics guidelines provide a classification framework rather than performance data [CLM-EN00047].

## H. Recent developments and future directions

Recent (5–10 year) work includes UNEP's 2023 plastics assessment [CLM-EN00046], the 2024 Global Waste Management Outlook with its LCA-based scenarios [CLM-EN00043][CLM-EN00045], 2024 e-waste recycling reviews [CLM-EN00047], 2026 reviews of chemical recycling/upcycling [CLM-EN00048] and Eurostat's 2025 release of consistent 2023 EU treatment shares [CLM-EN00093]. **Interpretive future directions:** higher-value upcycling, integrated policy/technology shifts and harmonised waste-statistics reporting (`QST-EN-47`) — plausible, but the sources do not establish them as commercial outcomes or a resolved global WtE rate.

## I. Learning and literature pathway

**Introductory/authoritative:** UNEP *Global Waste Management Outlook 2024* landing page and key findings (SRC-EN0033). **Policy context:** UNEP *Turning off the Tap* (2023, SRC-EN0034). **Reviews:** Elgarahy et al. (2024) e-waste (SRC-EN0035); 2026 chemical-recycling review (SRC-EN0037). **Statistics framework:** UNEP/ITU/ISWA E-waste Statistics Guidelines, 3rd ed. (SRC-EN0036). **Thermal WtE:** UNEP/ISWA summary (SRC-EN0038) — read with the denominator caveat in CLM-EN00049 and the contradiction record in CLM-EN00094. **Consistent recent dataset:** Eurostat *Municipal waste down by second consecutive year* (2025, SRC-EN0060; dataset env_wasmun).

## Cross-references and evidence

| Related entity (ID) | Relation type | Reason |
|---|---|---|
| FLD-EN-09 | related_to / uses_method | LCA-based scenario comparison [CLM-EN00054] |
| FLD-EN-07 | related_to | Sludge/residue interface with wastewater treatment |
| FLD-EN-06 | related_to | Air emissions from thermal treatment |
| FLD-PI-08 | related_to | Hydrometallurgy/bulk chemicals as a primary object |
| FLD-MA-01 / FLD-MA-02 | related_to | Polymer science/processing for recycled feedstocks |
| MTH-031, MTH-032, MTH-024, MTH-027 (vocab) | uses_method | LCA, TEA, thermal analysis, chromatography |
| PRC-008 (vocab) | implemented_as | Gasification for waste-to-energy/fuels |

**Claim IDs used:** CLM-EN00043, CLM-EN00044, CLM-EN00045, CLM-EN00046, CLM-EN00047, CLM-EN00048, CLM-EN00049, CLM-EN00054, CLM-EN00093, CLM-EN00094, CLM-EN00095. (CLM-EN00054 is a cross-field methodological link to FLD-EN-09; CLM-EN00094 preserves the waste-to-energy denominator contradiction.)
