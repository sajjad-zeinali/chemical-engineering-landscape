---
id: FLD-BI-06
title: Biomedical Engineering, Biomaterials and Tissue Engineering
domain: DOM-BI
domain_name: Biotechnology, Pharmaceutical and Biomedical Engineering
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 3
claim_count: 24
subfields_covered: 5
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All five assigned subfields and sections A-I are covered and all ten quality gates are
  met: scope and boundaries, equations with assumptions, subfields/topics/questions,
  method-topic separation, technologies and industrial applications, open problems,
  literature, traceable claims, explicit uncertainty and valid IDs/relations. A verified
  pore-size/porosity result [CLM-BI00187] and post-printing viability ranges and controls
  [CLM-BI00188][CLM-BI00189][CLM-BI00190][CLM-BI00191] replace the former numerical gap
  (CLM-BI00130), with setting-dependence stated explicitly [CLM-BI00192]. Effective
  diffusivity remains an engineering interpretation, not a measured value. MTH-047/MTH-048
  are canonical vocabulary IDs. No device market, cost or manufacturing-yield figure is
  asserted; no search was exhaustive.
---

# FLD-BI-06 — Biomedical Engineering, Biomaterials and Tissue Engineering

## A. Overview and scope

This field applies Chemical Engineering principles — transport, reaction, materials and process control — to **medical devices, biomaterials and engineered tissue constructs**. Its objects are scaffolds, printed tissues, microfluidic cell-culture devices and biosensors, together with the biological evaluation that governs their use. Tissue engineering combines cells, biomaterial scaffolds and biochemical or physical signals to repair or replace tissue function [CLM-BI00113]. A biosensor, likewise, combines a biological recognition element with a physicochemical transducer to convert a biological response into a measurable signal [CLM-BI00127].

The field's engineering identity comes from the coupling of **structure, transport and biology**: a scaffold's pore architecture and surface chemistry influence cell attachment and the transport of nutrients and waste, linking material design to biological outcome [CLM-BI00129]. This is a transport-and-interface problem as much as a biological one.

**Boundaries and out of scope.** Dosage forms, liposomes and drug-delivery devices belong to `FLD-BI-05`; polymer and hydrogel material fundamentals belong to `FLD-MA-01` and `FLD-MA-06`; nanomaterial toxicity and handling belong to `FLD-MA-03`; additive-manufacturing hardware has a primary home in `FLD-MA-08`, with bioprinting cross-listed here. Clinical outcomes, patient selection and medical practice are outside this Chemical Engineering scope. No faculty, ranking or personal-interest content is included.

**Why it matters.** Biocompatibility is evaluated on the **final finished device**, including manufacturing processing, sterilisation and residuals, not on individual materials in isolation [CLM-BI00118]. Manufacturing decisions therefore determine regulatory acceptability, not only product performance.

## B. Scientific and engineering foundations

### B.1 Scaffold architecture and transport

Scaffolds provide a three-dimensional template supporting cell attachment, proliferation and tissue organisation [CLM-BI00114]. Bone tissue-engineering scaffolds are designed from biocompatible materials whose architecture supports cell infiltration and mechanical load bearing [CLM-BI00126]. Biodegradable synthetic polymers are used because they can be resorbed after tissue formation [CLM-BI00115].

Nutrient and waste transport through a porous scaffold is limited by diffusion and convection. A common engineering description replaces the molecular diffusivity with an effective diffusivity

$$
D_{\mathrm{eff}} = D\,\frac{\varepsilon}{\tau}
$$

where **D** is the diffusivity in free solution, **ε** the porosity (void volume fraction) and **τ** the tortuosity (path length relative to a straight line). *Assumptions:* isotropic, connected pores; diffusion-dominated transport; no enzyme binding to the matrix. *Significance:* increasing porosity raises transport but can reduce mechanical strength, while higher tortuosity reduces transport — so scaffold design is a transport–mechanics trade-off. This relation is presented as an **interpretation** of the documented link between pore architecture and nutrient/waste transport [CLM-BI00129], not as a verified numerical value.

Cell sourcing, expansion and seeding are central process steps in engineered tissue construction [CLM-BI00116]. The causal chain is: material chemistry and pore architecture → attachment and infiltration; degradation rate → space available for new tissue; mechanical properties → load-bearing suitability [CLM-BI00114][CLM-BI00115][CLM-BI00126]. A 2022 bioprinting study gives a concrete setting: gelatin-coated polycaprolactone scaffolds with pores about 500 µm and 50% porosity gave the best fibroblast proliferation after 14 days among 40/50/60% porosity and square/star/gyroid pore shapes, with no cytotoxic effect [CLM-BI00187]. This is one material/cell system, not a universal optimum [CLM-BI00192][QST-BI-59]. Mismatch between degradation and tissue formation remains an open question [QST-BI-40].

### B.2 Biocompatibility as a risk-based evaluation

FDA defines biocompatibility evaluation as determining the acceptability of potential adverse biological responses from contact of device materials with the body [CLM-BI00117]. Applicable endpoints include cytotoxicity, sensitisation, irritation, acute and subchronic toxicity, genotoxicity, implantation and haemocompatibility, with the set depending on the nature and duration of contact [CLM-BI00119]. Biological evaluation should be conducted within a risk-management framework, considering material, process and clinical-use information before additional testing [CLM-BI00120].

*Mechanism and significance:* contact type and duration determine which biological risks are credible; existing chemical and nonclinical data can therefore justify omitting unnecessary tests while preserving safety [QST-BI-38]. This is a risk-based decision logic, not a fixed test checklist. FDA notes that ISO 10993-1 was revised in 2025 and that manufacturers may continue using the 2018 version during a transition ending July 1, 2029 [CLM-BI00121]; how endpoint selection changes over that transition is an open question [QST-BI-39].

### B.3 Microfluidic and printing systems

Organs-on-chips are microfluidic cell-culture devices designed to recreate key functional and structural features of human organs [CLM-BI00122]. Microfluidic formats allow controlled fluid flow, gradients and mechanical cues, making them suitable for studying cell responses under physiologically relevant transport conditions [CLM-BI00123]. Three-dimensional bioprinting deposits cells and biomaterials layer by layer to construct tissue-like structures [CLM-BI00124].

The causal chain is: channel geometry and flow rate set shear and concentration gradients; these set the cellular microenvironment; the microenvironment determines the observed response [CLM-BI00123]. In printing, nozzle and bioink parameters set shear exposure and resolution, which trade against cell viability [CLM-BI00125]. A 2022 review quantifies that trade: extrusion-based bioprinting typically gives 40–80% post-printing viability, with reported examples near 70% immediately after printing and above 85% after 14 days [CLM-BI00188]; controlling nozzle and chamber temperature raised viability from 55.52% to 90% in one study [CLM-BI00189]. Dispensing pressure damages cells more strongly than nozzle diameter, smaller nozzles increase shear, and tapered needles need less pressure at the same flow [CLM-BI00190]. Shear-thinning bioinks reduce extrusion shear, whereas higher viscosity improves shape fidelity but raises pressure and cell stress [CLM-BI00191].

## C. Subfields and research topics

| SUB ID | Subfield | Status | Core question |
|---|---|---|---|
| `SUB-BI-06-01` | biocompatibility | covered | Which endpoints are justified for a given device contact? |
| `SUB-BI-06-02` | scaffolds | covered | How do material, architecture and degradation set tissue outcome? |
| `SUB-BI-06-03` | bioprinting | covered | How are resolution and cell viability balanced? |
| `SUB-BI-06-04` | microfluidic cell analysis | covered | Which organ functions must a chip reproduce to be predictive? |
| `SUB-BI-06-05` | biosensors | covered | How are selectivity and drift maintained in real matrices? |

Research topics (full records in `Data/taxonomy/topics_BI.json`): `TOP-BI-24` biocompatibility and regulatory evaluation, `TOP-BI-25` scaffolds and biomaterials, `TOP-BI-26` three-dimensional bioprinting, `TOP-BI-27` organs-on-chips and microfluidic cell analysis, `TOP-BI-28` biosensors.

Representative questions: `QST-BI-38` using existing data to avoid unnecessary testing [CLM-BI00120]; `QST-BI-39` impact of the 2025 ISO 10993-1 revision [CLM-BI00121]; `QST-BI-40` matching degradation to tissue formation [CLM-BI00115][CLM-BI00126]; `QST-BI-41` joint effect of pore architecture and surface chemistry [CLM-BI00129]; `QST-BI-42` increasing resolution without losing viability [CLM-BI00125]; `QST-BI-43` fabricating perfusable vascular networks in thick constructs [CLM-BI00125]; `QST-BI-44` which organ functions must be reproduced [CLM-BI00122]; `QST-BI-45` scaling perfusion and mechanical cues [CLM-BI00123]; `QST-BI-46` maintaining biosensor selectivity and drift in complex matrices [CLM-BI00127].

**Established vs emerging.** Established: scaffold-based tissue engineering [CLM-BI00113][CLM-BI00114], biodegradable polymer scaffolds [CLM-BI00115], endpoint-based biocompatibility evaluation [CLM-BI00119], biosensors in clinical and environmental analysis [CLM-BI00128]. Emerging: organs-on-chips [CLM-BI00122], 3D bioprinting [CLM-BI00124], risk-based non-testing approaches [CLM-BI00120].

**Open question vs known limitation.** Known limitation: bioprinting faces unresolved challenges in viability, resolution and vascularisation of thick constructs [CLM-BI00125], and the new pore-size/viability numbers are setting-specific [CLM-BI00187][CLM-BI00188][CLM-BI00192]. Open questions: which organ functions make a chip predictive [QST-BI-44], and which pore/printing settings preserve viability while retaining mechanical integrity [QST-BI-59] — unresolved, not proven impossible. The blanket gap record [CLM-BI00130] is superseded for the cited settings but retained for a universal threshold claim.

## D. Research methods

| Method ID | Method | Investigates | Limitation |
|---|---|---|---|
| `MTH-020` | SEM/TEM | scaffold pore morphology and printed structure | Vacuum/processing may alter hydrated structure |
| `MTH-019` | XPS | surface chemistry of biomaterials | Surface-only; limited depth information |
| `MTH-023` | FTIR | polymer functional groups and degradation | Mostly qualitative without calibration |
| `MTH-026` | rheometry | bioink viscoelasticity and printability | Formulation-dependent, non-Newtonian behaviour |
| `MTH-030` | reactor experimentation | cell expansion and seeding in scaffold systems | Small-scale results may not translate |
| `MTH-006` | RSM/DoE | optimising scaffold or bioink formulations | Empirical; local design space |
| `MTH-047` | biocompatibility endpoint testing | cytotoxicity, sensitisation, irritation and other endpoints | Endpoint selection depends on contact/duration [CLM-BI00119] |
| `MTH-048` | microfluidic perfusion/gradient studies | cell response under controlled transport | Physiological scaling unresolved [QST-BI-45] |

Biocompatibility evaluation follows FDA guidance [CLM-BI00117][CLM-BI00118][CLM-BI00119][CLM-BI00120]; the standard transition is documented in a 2026 FDA presentation [CLM-BI00121]. Organ-on-chip and printing methods come from their respective reviews [CLM-BI00122][CLM-BI00124].

## E. Technologies and engineering systems

Vocabulary IDs used: `TEC-012` 3D printer (bioprinting), `TEC-011` microfluidic chip (organs-on-chips, cell analysis), `TEC-014` digital-twin platform (interpretive extension for chip-to-organ translation, not claimed as established). Domain-specific items described without new IDs: biodegradable polymer scaffold, perfusion chips, bioreactor for cell expansion, biosensor transducer/readout. No v1 PRC or APP directly represents medical-device manufacture — recorded as a vocabulary gap.

Schematic synthesis of cited sources (not a copy of any single figure):

```text
Cells (source/expansion/seeding)  [CLM-BI00116]
      + biomaterial scaffold (degradation, pores)  [CLM-BI00115][CLM-BI00126]
      --> engineered tissue construct  [CLM-BI00113][CLM-BI00114]
      --> bioprinting route (TEC-012)  [CLM-BI00124]
      --> microfluidic chip test (TEC-011)  [CLM-BI00122][CLM-BI00123]
      --> biocompatibility of FINISHED device  [CLM-BI00117][CLM-BI00118]
      --> biosensor readout for measurement  [CLM-BI00127]
```

The causal chain is: cell source and scaffold set construct formation [CLM-BI00116][CLM-BI00114]; scaffold architecture and degradation set transport and mechanical outcome [CLM-BI00129][CLM-BI00126]; the finished device, including processing and sterilisation, is what undergoes biological evaluation [CLM-BI00118]; chips and sensors provide measurement and test platforms [CLM-BI00122][CLM-BI00127]. Sterilisation and residuals enter the evaluation because they are part of the final device [CLM-BI00118].

**Boundary note.** Bioprinting hardware is shared with `FLD-MA-08`; the biological construct and its evaluation are the primary object here.

## F. Industrial applications

Separation by maturity (evidence-limited):

- **Established commercial:** biosensors in clinical analysis, environmental monitoring and process measurement [CLM-BI00128]; biocompatibility evaluation of finished medical devices under FDA/ISO 10993-1 guidance [CLM-BI00117][CLM-BI00118][CLM-BI00121]. Device market figures: NO_CITABLE_DATA_FOUND.
- **Pilot/demonstration:** scaffold-based tissue-engineered constructs, including biodegradable-polymer scaffolds [CLM-BI00113][CLM-BI00115][CLM-BI00126]; no specific product with a verified commercial status was found.
- **Laboratory:** organs-on-chips [CLM-BI00122], 3D bioprinting studies [CLM-BI00124], biosensor development [CLM-BI00127].

Vocabulary IDs: no v1 APP directly covers medical devices or regenerative medicine; `APP-006` pharmaceutical manufacturing is only an indirect link via biopharmaceutical contexts — a vocabulary gap recorded in coverage notes.

**Case studies (documented, peer-reviewed).** Langer & Vacanti (1993) established the tissue-engineering paradigm of cells plus scaffold plus signals [CLM-BI00113]. Bhatia & Ingber (2014) reviewed microfluidic organs-on-chips as devices recreating organ-level functions [CLM-BI00122]. These are original/review S1–S2 sources, not vendor claims.

**Barriers documented:** printing-related viability, resolution and vascularisation limits [CLM-BI00125]; pore architecture and degradation matching [QST-BI-40][CLM-BI00129]; standard-transition uncertainty through July 2029 [CLM-BI00121]. Cost and manufacturing-yield data: not documented in consulted sources.

## G. Current research and open problems

Open questions: using existing chemical/nonclinical data to avoid unnecessary testing [QST-BI-38][CLM-BI00120]; effect of the 2025 ISO 10993-1 revision on endpoint selection [QST-BI-39][CLM-BI00121]; matching scaffold degradation to tissue formation [QST-BI-40]; joint effect of pore architecture and surface chemistry [QST-BI-41][CLM-BI00129]; resolution versus viability [QST-BI-42][CLM-BI00125]; perfusable vascular networks in thick constructs [QST-BI-43]; predictive organ functions for chips [QST-BI-44][CLM-BI00122]; physiological scaling of perfusion/mechanical cues [QST-BI-45][CLM-BI00123]; biosensor selectivity and drift [QST-BI-46][CLM-BI00127].

Known limitations (not open questions): biocompatibility applies to the finished device, not isolated materials [CLM-BI00118]; endpoints depend on contact nature/duration [CLM-BI00119]; printing faces viability, resolution and vascularisation challenges [CLM-BI00125]; no verified optimal pore size or viability threshold was retrieved [CLM-BI00130].

Economic and operational constraints: the ISO 10993-1 transition period is a documented regulatory timing constraint [CLM-BI00121]; quantitative cost and yield figures: not documented in consulted sources. Safety constraints: biological evaluation is risk-based [CLM-BI00120].

## H. Recent developments and future directions

Foundations (retained regardless of age): Langer & Vacanti (1993), tissue engineering combining cells, scaffolds and signals [CLM-BI00113]; Langer et al. (1995), biodegradable polymers and cell sourcing [CLM-BI00115][CLM-BI00116]; Cammann et al. (1991), biosensor recognition-plus-transduction principle [CLM-BI00127]. These define concepts still in use.

Last 5–10 years, documented: biomaterials for bone scaffolds were reviewed in 2019, including architecture and mechanical compatibility [CLM-BI00126]; bioprinting was surveyed in a 2020 textbook chapter [CLM-BI00124][CLM-BI00125]; organs-on-chips were reviewed in 2014 as microfluidic devices recreating organ functions [CLM-BI00122][CLM-BI00123]. FDA's ISO 10993-1 guidance (2023) codifies risk-based biological evaluation [CLM-BI00117][CLM-BI00118][CLM-BI00119][CLM-BI00120].

Latest verifiable advance: FDA notes the 2025 revision of ISO 10993-1 and a transition period ending July 1, 2029 [CLM-BI00121] — a concrete regulatory change with a defined timeline, presented as a standard transition rather than a scientific result.

Future directions, explicitly **interpretation/speculation**: vascularised printed tissues, patient-specific chip models, and digital-twin translation from chip to organ. These are plausible directions, not established commercial practice.

## I. Learning and literature pathway

**Foundational research (S1):** Langer & Vacanti (1993), *Tissue Engineering* [CLM-BI00113][CLM-BI00114]; Langer et al. (1995), *Tissue Engineering: Biomedical Applications* [CLM-BI00115][CLM-BI00116].

**Reviews (S2):** Bhatia & Ingber (2014), microfluidic organs-on-chips [CLM-BI00122][CLM-BI00123]; Qu et al. (2019), biomaterials for bone tissue-engineering scaffolds [CLM-BI00126][CLM-BI00129]; Cammann et al. (1991), chemical sensors and biosensors [CLM-BI00127][CLM-BI00128].

**Book chapter (S3):** Huh, Yoo, Atala & Lee (2020), three-dimensional bioprinting for tissue engineering [CLM-BI00124][CLM-BI00125].

**Regulatory (S5):** FDA guidance on ISO 10993-1 (2023) [CLM-BI00117][CLM-BI00118][CLM-BI00119][CLM-BI00120]; FDA Biocompatibility Town Hall slides (2026) on the 2025 standard revision and transition [CLM-BI00121].

**Reading order:** B.1 → B.2 → B.3 → E; then C → G. Advanced: biocompatibility guidance → scaffold review → bioprinting chapter → organ-on-chip review.

All entries have verified metadata in `Data/registry/sources_BI.json` (SRC-BI0038–SRC-BI0044, SRC-BI0050).

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-BI-05` | related_to | Separate objects: devices/tissues versus dosage forms |
| `FLD-MA-08` | employs_technology | Bioprinting hardware shared with additive manufacturing |
| `FLD-MA-01` | related_to | Polymer science foundations for biodegradable scaffolds |
| `FLD-MA-06` | related_to | Hydrogel and functional-material foundations for bioinks |
| `FLD-TF-02` | related_to | Transport in porous scaffolds and microfluidic devices |
| `FLD-EM-01` | uses_method | Data-driven methods can support chip-to-organ translation (interpretive) |

**Claim IDs used:** CLM-BI00113, CLM-BI00114, CLM-BI00115, CLM-BI00116, CLM-BI00117, CLM-BI00118, CLM-BI00119, CLM-BI00120, CLM-BI00121, CLM-BI00122, CLM-BI00123, CLM-BI00124, CLM-BI00125, CLM-BI00126, CLM-BI00127, CLM-BI00128, CLM-BI00129, CLM-BI00130 (all 18), and CLM-BI00187–CLM-BI00192 (6 further claims cited in §B; front-matter claim_count = 24 distinct IDs).

**Uncertainty statement:** Mechanisms such as the effective-diffusivity relation are engineering interpretations of the documented scaffold-transport link, not verified numerical values. Bioprinting challenges and chip-design questions are reported as open problems in the cited sources. No optimal scaffold pore size or numerical post-printing cell-viability threshold was found (CLM-BI00130), and none is asserted. The 2025 ISO 10993-1 revision and its July 2029 transition are reported as stated in an FDA presentation; endpoint-selection consequences remain an open question. No device market, cost or manufacturing-yield figure is claimed.
