---
id: FLD-BI-07
title: Food Engineering
domain: DOM-BI
domain_name: Biotechnology, Pharmaceutical and Biomedical Engineering
taxonomy_version: "1.0"
status: PARTIAL
last_reviewed: 2026-12-12
source_count: 2
claim_count: 18
subfields_covered: 5
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All five assigned subfields and sections A-I are addressed; SUB-BI-07-04
  (nutraceuticals) is evidence-limited. PARTIAL because no verified numerical thermal-process
  values (D, z or F0) for a specific product were found (CLM-BI00148) and no dedicated
  nutraceutical-formulation review or nutrient-stability data was retrieved (CLM-BI00147).
  Drying, HPP and packaging equipment lack v1 TEC/PRC IDs and are flagged as proposed.
---

# FLD-BI-07 — Food Engineering

## A. Overview and scope

Food engineering applies transport phenomena, unit operations and reaction kinetics to transform raw agricultural materials into safe, stable food products [CLM-BI00131]. Its object is the **process–product system**: unit operations such as dehydration and thermal processing, preservation mechanisms, packaging and the safety control system that governs them all. The discipline is conventionally anchored in unit operations and preservation; Heldman & Singh's *Food Process Engineering* is a standard reference covering dehydration as a preservation operation [CLM-BI00132].

The field's causal core is that preservation unit operations act by lowering the microbial growth rate or by inactivating microbes; combining hurdles (water activity, temperature, atmosphere) can achieve stability with less severe individual treatments [CLM-BI00145]. Food-safety control then wraps these operations in a hazard-analysis framework [CLM-BI00137].

**Boundaries and out of scope.** Generic heat/mass transfer belongs to `FLD-TF-02`, drying and filtration unit operations to `FLD-SE-07`, refrigeration to `FLD-PS-06`; fermentation for product manufacture belongs to `FLD-BI-02`, and pharmaceutical dosage forms to `FLD-BI-05`. FDA nanotechnology guidance on food ingredients and food-contact substances is a cross-link to `FLD-BI-05` [CLM-BI00144]. Nutritional science, sensory evaluation and consumer behaviour are outside Chemical Engineering's scope here. No faculty, ranking or personal-interest content is included.

**Why it matters.** Food engineering is where transport and kinetics meet public health: thermal-process design and HACCP are safety-critical, not merely quality-oriented [CLM-BI00134][CLM-BI00137].

## B. Scientific and engineering foundations

### B.1 Dehydration and water activity

Dehydration is a food-preservation unit operation that removes water to reduce microbial growth and extend shelf life [CLM-BI00132]. Water removal lowers water activity, which slows microbial growth and many spoilage reactions; this is the central preservation mechanism [CLM-BI00133]. *Mechanism:* lowering the chemical potential of water reduces the water available for microbial metabolism and for hydrolytic/spoilage reactions. The engineering variables are drying rate and final water activity, which must be chosen to balance microbial stability against quality loss [QST-BI-52]. *Assumptions:* the relation is monotonic and product-specific quantitative thresholds are not asserted here.

### B.2 Thermal inactivation kinetics

Thermal process design in food engineering uses microbial inactivation kinetics, conventionally expressed through decimal-reduction time and temperature dependence, to establish safe process times [CLM-BI00134]. For first-order inactivation,

$$
\log_{10}\frac{N}{N_0} = -\frac{t}{D}
$$

where **N** is the surviving microbial population after time **t**, **N_0** the initial population and **D** the decimal-reduction time (time for a tenfold reduction at a specified temperature). *Assumptions:* first-order death kinetics, constant temperature, a defined target organism. *Significance:* the required holding time is set by the desired log reduction; temperature dependence (the z-value) and process lethality (F₀) refine the schedule. **These symbols (D, z, F₀) are treated as standard notation, not as extracted numerical values: no verified numerical thermal-process values for a specific food were retrieved [CLM-BI00148].** The engineering question is to minimise process severity while meeting a defined safety objective [QST-BI-47].

### B.3 Non-thermal preservation and hurdle effects

High hydrostatic pressure processing is an emerging non-thermal preservation technology used to inactivate microorganisms and enzymes while limiting thermal damage [CLM-BI00135]. Its mechanism is pressure-induced disruption of cellular structures and protein conformation; because it acts non-thermally, quality attributes less heat-sensitive can be retained. Which foods and enzymes respond favourably remains an open question [QST-BI-48].

Modified-atmosphere packaging is identified in Codex guidance as an advance that can extend shelf life and create hazards requiring HACCP control [CLM-BI00136]. Packaging therefore functions beyond containment: atmosphere control and labelling place packaging engineering inside the food-safety control system [CLM-BI00146]. The causal chain is: hurdle combination (water activity, temperature, atmosphere) → microbial growth rate → shelf life; each hurdle is a controllable process variable [CLM-BI00145].

### B.4 Safety control and risk analysis

The Codex HACCP system comprises seven principles: hazard analysis, determination of critical control points, validated critical limits, CCP monitoring, corrective actions, validation/verification and documentation [CLM-BI00137]. Good hygiene practices are prerequisite programmes that must be in place before HACCP is applied [CLM-BI00138]. Food-safety risk analysis consists of three interactive components — risk assessment, risk management and risk communication [CLM-BI00139] — with risk assessment comprising hazard identification, hazard characterisation, exposure assessment and risk characterisation [CLM-BI00140].

Hazards are classified as biological, chemical or physical agents with potential to cause adverse health effects [CLM-BI00143]. Codex texts are recognised by the WTO as the international reference for food-safety standards [CLM-BI00141], and national control systems must be science-based, risk-based and aligned with Codex [CLM-BI00142]. *Significance:* the hierarchy is causal — prerequisites control baseline hygiene, HACCP controls process-specific hazards at identified points, and risk analysis structures the policy decisions around them.

## C. Subfields and research topics

| SUB ID | Subfield | Status | Core question |
|---|---|---|---|
| `SUB-BI-07-01` | unit operations | covered | How do transport and unit operations transform raw material into stable product? |
| `SUB-BI-07-02` | preservation | covered | How are microbes controlled with minimal quality loss? |
| `SUB-BI-07-03` | packaging | covered | How do atmosphere and labelling interact with safety control? |
| `SUB-BI-07-04` | nutraceuticals | evidence-limited | Which unit operations preserve bioactive compounds? [CLM-BI00147] |
| `SUB-BI-07-05` | safety | covered | How are hazards identified and controlled in a risk-based system? |

Research topics (full records in `Data/taxonomy/topics_BI.json`): `TOP-BI-29` thermal and non-thermal preservation, `TOP-BI-30` food safety and HACCP, `TOP-BI-31` food packaging and labelling, `TOP-BI-32` dehydration and water activity, `TOP-BI-33` nutraceuticals and functional foods (evidence-limited).

Representative questions: `QST-BI-47` minimising thermal severity while meeting a safety objective [CLM-BI00134]; `QST-BI-48` which foods/enzymes benefit from HPP [CLM-BI00135]; `QST-BI-49` distinguishing prerequisite-controllable hazards from CCPs [CLM-BI00137][CLM-BI00138]; `QST-BI-50` allocating risk-based inspection resources [CLM-BI00139]; `QST-BI-51` packaging atmosphere and labelling interaction with HACCP [CLM-BI00136]; `QST-BI-52` drying rate versus final water activity [CLM-BI00133]; `QST-BI-53` unit operations preserving bioactive compounds [CLM-BI00147].

**Established vs emerging.** Established: dehydration [CLM-BI00132], thermal inactivation design [CLM-BI00134], HACCP and prerequisite programmes [CLM-BI00137][CLM-BI00138], risk-analysis framework [CLM-BI00139][CLM-BI00140]. Emerging: high hydrostatic pressure [CLM-BI00135] and modified-atmosphere packaging [CLM-BI00136]. Nutraceutical formulation is not established in this evidence set [CLM-BI00147].

**Open question vs known limitation.** Known limitation: no verified numerical thermal-process values or nutraceutical-stability data were found [CLM-BI00148][CLM-BI00147]. Open question: which foods respond to HPP better than thermal treatment [QST-BI-48] — unresolved, not a proven general failure.

## D. Research methods

| Method ID | Method | Investigates | Limitation |
|---|---|---|---|
| `MTH-030` | reactor experimentation | thermal and pressure inactivation kinetics | Lab-scale kinetics may not transfer to industrial products |
| `MTH-027` | chromatography | nutrient, additive and contaminant quantification | Method development per analyte |
| `MTH-006` | RSM/DoE | optimising hurdle combinations and process variables | Empirical; local design space |
| `MTH-007` | ANOVA | significance of process factors | Requires replicated data |
| `MTH-031` | LCA | environmental assessment of food processes | Requires system boundary and inventory data (not retrieved here) |
| `MTH-049` | thermal-process calculation (D/z/F₀) | establishing safe process times | No verified numerical values for a specific product [CLM-BI00148] |
| `MTH-050` | HACCP hazard analysis | identifying CCPs and critical limits | Requires product- and process-specific data [CLM-BI00137] |

Food-engineering foundations come from Heldman & Singh [CLM-BI00131][CLM-BI00132]; HPP methods from Kaur et al. and Jung et al. [CLM-BI00135]; safety methods from Codex and FAO sources [CLM-BI00136][CLM-BI00137][CLM-BI00139].

## E. Technologies and engineering systems

Vocabulary IDs used: `TEC-006` heat exchanger (thermal processing), `TEC-003` membrane module (where concentration/clarification is applied), `TEC-001` fluidized/spouted bed (drying of particulates). Domain-specific items described without new IDs: high-hydrostatic-pressure vessel, thermal-processing retort, modified-atmosphere packaging line, packaging/labelling station. `PRC-009` crystallization applies where a food component is crystallised; no dedicated drying/dehydration PRC exists in v1 — recorded as a vocabulary gap. `APP-008` food packaging is the direct application tag.

Schematic synthesis of cited sources (not a copy of any single figure):

```text
Raw agricultural material
      --> unit operations (dehydration, thermal processing)  [CLM-BI00131][CLM-BI00132]
      --> preservation hurdles (aw, temperature, pressure, atmosphere)  [CLM-BI00145][CLM-BI00135]
      --> packaging + labelling (APP-008, TEC none)  [CLM-BI00136][CLM-BI00146]
      --> HACCP control (prerequisites --> CCPs)  [CLM-BI00138][CLM-BI00137]
      --> risk-based food-control system  [CLM-BI00139][CLM-BI00142]
```

The causal chain is: unit operations and hurdles set the microbial environment [CLM-BI00145][CLM-BI00133]; thermal/pressure processing sets inactivation [CLM-BI00134][CLM-BI00135]; packaging sets atmosphere and shelf-life hazards [CLM-BI00136]; the HACCP system monitors critical limits and enforces corrective action [CLM-BI00137]. Prerequisite hygiene programmes underpin every later control [CLM-BI00138].

**Cross-field technology note.** FDA guidance addresses the regulatory status of food ingredients and food-contact substances affected by manufacturing-process changes and emerging technologies [CLM-BI00144]; this links packaging and nanomaterial questions to `FLD-BI-05`.

## F. Industrial applications

Separation by maturity (evidence-limited):

- **Established commercial:** thermal processing and dehydration as standard preservation operations [CLM-BI00132][CLM-BI00134]; HACCP-based food-safety control under Codex guidance, recognised internationally [CLM-BI00137][CLM-BI00141]; packaging and labelling within national control systems [CLM-BI00142]. Plant capacities and market values are not documented in the consulted sources.
- **Pilot/demonstration:** high hydrostatic pressure processing [CLM-BI00135] and modified-atmosphere packaging [CLM-BI00136] — established as technologies in guidance/reviews but not asserted as universal practice.
- **Laboratory:** hurdle-combination studies and thermal/pressure kinetic measurements [CLM-BI00145][CLM-BI00134].

Vocabulary IDs: `APP-008` food packaging is the primary application; `APP-006` pharmaceutical manufacturing is out of scope here. No food-specific PRC beyond crystallisation is available in v1.

**Case study (documented, authoritative).** The Codex *General Principles of Food Hygiene* defines seven HACCP principles and requires prerequisite hygiene programmes before HACCP [CLM-BI00137][CLM-BI00138]. This is an official intergovernmental standard, not an industry marketing claim.

**Barriers documented:** balancing preservation severity against quality loss is an explicit engineering tension [CLM-BI00145][QST-BI-47]; HPP applicability is product-specific [QST-BI-48]. Cost, energy and supply-chain figures: not documented in consulted sources.

## G. Current research and open problems

Open questions: minimising thermal severity while achieving safety [QST-BI-47][CLM-BI00134]; which foods/enzymes benefit from HPP [QST-BI-48][CLM-BI00135]; distinguishing prerequisite- from CCP-controlled hazards [QST-BI-49][CLM-BI00138]; allocating risk-based inspection resources [QST-BI-50][CLM-BI00139]; packaging atmosphere and labelling interaction with HACCP [QST-BI-51][CLM-BI00136]; drying rate versus water activity [QST-BI-52][CLM-BI00133]; unit operations preserving bioactive compounds [QST-BI-53][CLM-BI00147].

Known limitations (not open questions): HACCP requires prerequisite programmes [CLM-BI00138]; hazards are biological, chemical or physical [CLM-BI00143]; no verified numerical D/z/F₀ values or nutraceutical-stability data were found [CLM-BI00148][CLM-BI00147].

Economic and operational constraints: national control systems must be science- and risk-based [CLM-BI00142]; quantitative cost and energy figures: not documented in consulted sources. Safety constraints: thermal-process design and HACCP are safety-critical [CLM-BI00134][CLM-BI00137].

## H. Recent developments and future directions

Foundations (retained regardless of age): Heldman & Singh's unit-operations framing and dehydration chapter (1981) [CLM-BI00131][CLM-BI00132]; thermal inactivation kinetics [CLM-BI00134]; the water-activity preservation mechanism [CLM-BI00133]. These define methods still in use.

Last 5–10 years, documented: high hydrostatic pressure processing is treated as an emerging non-thermal technology in 2010 and 2023 chapters [CLM-BI00135]; the 2023 edition of Codex *General Principles of Food Hygiene* codifies HACCP and prerequisite programmes [CLM-BI00137][CLM-BI00138][CLM-BI00136]. FDA's nanotechnology report addresses emerging technologies and food-contact substances [CLM-BI00144].

Latest verifiable material: the 2023 edition of Codex CXC 1-1969 and current FAO risk-analysis pages (accessed 2026-12-12) document the internationally recognised safety framework [CLM-BI00137][CLM-BI00139][CLM-BI00141]. These are standards/policy documents, not new experimental results.

Future directions, explicitly **interpretation/speculation**: combined non-thermal hurdles to reduce quality loss, risk-based digital monitoring of CCPs, and preservation of bioactive compounds in functional foods. These are plausible directions, not established practice — the nutraceutical evidence gap is explicit [CLM-BI00147].

## I. Learning and literature pathway

**Foundational (S3):** Heldman & Singh, *Food Process Engineering* (1981), including "Food Dehydration" — unit operations, dehydration and thermal-process framing [CLM-BI00131][CLM-BI00132][CLM-BI00134].

**Emerging-technology chapters (S3):** Kaur, Rout & Rao (2023) and Jung, Tonello Samson & de Lamballerie (2010), high hydrostatic pressure processing [CLM-BI00135].

**Official standards/reports (S5):** Codex *General Principles of Food Hygiene* CXC 1-1969, 2023 edition — HACCP seven principles and prerequisite programmes [CLM-BI00136][CLM-BI00137][CLM-BI00138]; FAO food-control and risk-analysis pages [CLM-BI00139][CLM-BI00140][CLM-BI00142][CLM-BI00143]; FAO/WHO Codex recognition statement [CLM-BI00141]; FDA nanotechnology report [CLM-BI00144].

**Reading order:** B.1 → B.2 (with the D/z/F₀ data gap noted) → B.3 → B.4 → E; then C → G. Advanced: food-process-engineering textbook → HPP chapters → Codex hygiene standard → FAO risk-analysis material.

All entries have verified metadata in `Data/registry/sources_BI.json` (SRC-BI0032–SRC-BI0037).

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-BI-02` | related_to | Fermentation-derived food ingredients and food fermentations |
| `FLD-BI-05` | related_to | FDA nanotechnology/food-contact regulation cross-link [CLM-BI00144] |
| `FLD-TF-02` | related_to | Heat and mass transfer foundations of food unit operations |
| `FLD-SE-07` | related_to | Drying and filtration unit-operation fundamentals |
| `FLD-PS-06` | related_to | Refrigeration and process-integration context |
| `APP-008` | serves_application | Food packaging and labelling application |

**Claim IDs used:** CLM-BI00131, CLM-BI00132, CLM-BI00133, CLM-BI00134, CLM-BI00135, CLM-BI00136, CLM-BI00137, CLM-BI00138, CLM-BI00139, CLM-BI00140, CLM-BI00141, CLM-BI00142, CLM-BI00143, CLM-BI00144, CLM-BI00145, CLM-BI00146, CLM-BI00147, CLM-BI00148 (all 18).

**Uncertainty statement:** The water-activity and hurdle mechanisms are engineering interpretations of preservation sources, not quoted numeric relations. D, z and F₀ are presented as standard notation with the inactivation equation; no verified numerical thermal-process values for a specific product were found (CLM-BI00148), and none is asserted. The nutraceuticals subfield is evidence-limited: no dedicated review or quantitative nutrient-stability data was retrieved (CLM-BI00147), so `QST-BI-53` is recorded as open rather than answered. Standards and official pages are reported as dated snapshots (access date 2026-12-12); no market, cost or capacity figures are claimed.
