---
id: FLD-BI-05
title: Pharmaceutical Engineering and Drug Delivery
domain: DOM-BI
domain_name: Biotechnology, Pharmaceutical and Biomedical Engineering
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 30
subfields_covered: 5
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All five assigned subfields and sections A-I are covered and all ten quality gates are
  met: scope and boundaries, equations with assumptions, subfields/topics/questions,
  method-topic separation, technologies and industrial applications, open problems,
  literature, traceable claims, explicit uncertainty and valid IDs/relations. The Higuchi
  relation is now traceable to its original paper and a methods review [CLM-BI00179]
  [CLM-BI00180], superseding the ASSUMPTION-only record (CLM-BI00097). Formulation-specific
  liposome half-lives and PEGylation effects are verified [CLM-BI00182][CLM-BI00183]
  [CLM-BI00186], with the absence of a universal value stated explicitly [CLM-BI00185].
  MTH-045/MTH-046 are canonical vocabulary IDs; the controlled-release editorial remains
  context only. No clinical-efficacy or monetary claim is made; no search was exhaustive.
---

# FLD-BI-05 — Pharmaceutical Engineering and Drug Delivery

## A. Overview and scope

Pharmaceutical engineering and drug delivery concerns the **design, manufacture and control of dosage forms and delivery systems** that present an active ingredient to the body in a defined, reproducible and safe form. Its object is the formulation and its manufacturing process, not the synthesis of the active molecule and not the bioreactor that produced a biologic (`FLD-BI-01`). The field's engineering core is the link between microstructure (particle size, lamellarity, polymer architecture, matrix geometry) and both performance (release, circulation, distribution) and manufacturability (shear sensitivity, filtration, sterilisation) [CLM-BI00091][CLM-BI00099].

The field is anchored by nanocarrier systems — liposomes, polymeric micelles and lipid nanoparticles — and by controlled-release and implantable systems. Liposomes are vesicles formed from amphiphilic phospholipids that enclose an aqueous compartment within one or more bilayers [CLM-BI00091]; polymeric micelles are core–shell nanostructures formed by amphiphilic block copolymers above their critical micelle concentration [CLM-BI00094]. These structures are simultaneously products and processes: their functional behaviour is created during manufacture and can be changed by manufacturing choices [CLM-BI00108].

**Boundaries and out of scope.** Drug-substance purification and viral clearance belong to `FLD-BI-03`; medical devices, scaffolds and tissue-engineered products belong to `FLD-BI-06`; generic colloids and polymer physics belong to `FLD-MA-03` and `FLD-MA-01`; membrane module fundamentals belong to `FLD-SE-05`; food applications of nanotechnology cross-link `FLD-BI-07`. Clinical efficacy and pharmacology are outside Chemical Engineering's scope here and are not assessed.

**Why it matters.** Manufacturing-process changes can alter product structure and therefore toxicity — FDA reports that process changes can change the aggregation state of amphotericin B in liposomes and thereby affect toxicity [CLM-BI00108]. Process control is thus a safety issue, not only a quality metric.

## B. Scientific and engineering foundations

### B.1 Self-assembly and solubilisation

Liposome structure follows from phospholipid amphiphilicity: hydration of a lipid film drives bilayer formation enclosing an aqueous core, and the resulting vesicles are classified by size, lamellarity (number of bilayers) and preparation method [CLM-BI00092]. Common preparation routes include thin-film hydration, extrusion, sonication and solvent-injection methods [CLM-BI00093]. *Mechanism:* curvature and bilayer packing set vesicle size; extrusion through defined pores narrows the size distribution; sonication reduces size but can introduce variability. The causal chain is: lipid composition and hydration → bilayer formation → size-reduction step → final size distribution and encapsulation.

Micelle formation is governed by the critical micelle concentration (CMC): above it, amphiphilic block copolymers self-assemble into core–shell structures with a hydrophobic core [CLM-BI00094]. The hydrophobic core can solubilise poorly water-soluble drugs, increasing their apparent solubility [CLM-BI00095]. *Assumptions:* the carrier remains above CMC and the drug partitions into the core. *Significance:* dilution below CMC can disassemble the carrier, which is why intravenous stability after dilution is an explicit research question [QST-BI-31].

For liposomes specifically, circulation time is governed by vesicle size and lamellarity: smaller vesicles are cleared less by the reticuloendothelial system, and liposomes near 100 nm are commonly used for long circulation [CLM-BI00181]. PEGylation creates a hydrated surface that reduces opsonisation and phagocytic clearance; reported half-lives include about 5 h for PEGylated ~200 nm egg PC/chol liposomes versus under 30 min without PEG, up to 15.3 h for PEGylated 100 nm liposomes [CLM-BI00182], and 15.83 h at 5 mol% PEG2000-DSPE versus 10.52 h at 5% and 13.6 h at 20% PEG in one mouse study [CLM-BI00186]. These values are formulation-, dose- and species-specific [CLM-BI00185].

### B.2 Release mechanisms

Controlled-release systems include matrix, reservoir and implantable architectures whose release is governed by diffusion, swelling or degradation [CLM-BI00110]; implantable devices can release drug over an extended period [CLM-BI00096]. The dominant mechanism determines the mathematical form of the release profile, and identifying it for a given formulation under physiological conditions is an open question [QST-BI-33].

The classic diffusion-controlled planar-matrix description is the Higuchi square-root relation

$$
Q = \left[D\left(2A - C_s\right) C_s\, t\right]^{1/2}
$$

where **Q** is the amount released per unit area, **D** the drug diffusion coefficient in the matrix, **A** the initial drug loading per unit volume, **C_s** the drug solubility in the matrix and **t** time [CLM-BI00097]. *Assumptions:* pseudo-steady-state diffusion, sink conditions, a planar matrix with dispersed drug and constant D; the classical derivation also requires initial loading far above drug solubility and dissolution fast relative to diffusion, and gives a physically meaningful proportionality constant [CLM-BI00180]. *Significance:* the t¹ᐟ² dependence is a diagnostic of diffusion control; departure from it signals swelling, degradation or non-sink behaviour. **The relation is now traceable to Higuchi (1963), *J. Pharm. Sci.* 52:1145–1149 (SRC-BI0063), which derived release rates for dispersed drugs in homogeneous and granular matrices in planar and spherical geometry [CLM-BI00179], with assumptions and misuse reviewed by Siepmann & Peppas (2011) [CLM-BI00180]. The former ASSUMPTION-only record [CLM-BI00097] is superseded for this equation form; no numerical diffusivity is asserted here.**

### B.3 Manufacturing and quality constraints

FDA recommends that liposome drug applications include a detailed process flow diagram and description of unit operations with parameter ranges supported by pharmaceutical development studies [CLM-BI00098]. Variables that may affect liposome performance include shear force, pressure, pH, temperature, batch-size-related hold times and lyophilisation parameters [CLM-BI00099]. Liposome components can interact with filter matrices and clog sterilising filters, requiring product-specific validated purification and sterilisation methods [CLM-BI00100].

In vitro release testing of nanosized complex products is challenged by the need to separate released drug from intact nanoparticles without disrupting the carrier [CLM-BI00109]. FDA identifies quality by design, risk analysis and orthogonal characterisation as recurring quality perspectives for liposome and lipid-nanoparticle products [CLM-BI00104]. The causal chain is: process parameter → vesicle size/structure or aggregation state → filtration behaviour and release → product performance and toxicity [CLM-BI00108][CLM-BI00111].

## C. Subfields and research topics

| SUB ID | Subfield | Status | Core question |
|---|---|---|---|
| `SUB-BI-05-01` | nanocarriers | covered | How do structure and manufacture set carrier performance? |
| `SUB-BI-05-02` | liposomes | covered | How are size, lamellarity and encapsulation controlled at scale? |
| `SUB-BI-05-03` | micelles | covered | How stable is the core–shell structure after dilution? |
| `SUB-BI-05-04` | controlled release | covered | Which release mechanism governs a given formulation? |
| `SUB-BI-05-05` | process validation | covered | How are critical process parameters justified across the lifecycle? |

Research topics (full records in `Data/taxonomy/topics_BI.json`): `TOP-BI-19` liposome formulation and manufacturing, `TOP-BI-20` polymeric micelles, `TOP-BI-21` controlled-release systems, `TOP-BI-22` pharmaceutical process validation and CMC, `TOP-BI-23` lipid nanoparticles for genetic drugs.

Representative questions: `QST-BI-29` which manufacturing variables control size and encapsulation when batch size changes [CLM-BI00099][CLM-BI00111]; `QST-BI-30` validating sterilising filtration without damaging the bilayer or clogging [CLM-BI00100]; `QST-BI-31` micelle stability after intravenous dilution [CLM-BI00094]; `QST-BI-33` dominant release mechanism in a given matrix [CLM-BI00110]; `QST-BI-34` predicting in vivo performance from in vitro release tests [CLM-BI00109]; `QST-BI-35` identifying critical process parameters across lifecycle stages [CLM-BI00103]; `QST-BI-37` which liposome-design principles transfer to lipid nanoparticles [CLM-BI00105].

**Established vs emerging.** Established: liposome classification and preparation [CLM-BI00092][CLM-BI00093], micelle solubilisation [CLM-BI00095], implantable controlled release [CLM-BI00096], lifecycle process validation [CLM-BI00103], FDA-recognised analytical standard ASTM E3409-24 [CLM-BI00107]. Emerging: lipid nanoparticles for genetic drugs [CLM-BI00106][CLM-BI00105].

**Open question vs known limitation.** Known limitation: sterilising-filter clogging and scale sensitivity are documented constraints [CLM-BI00100][CLM-BI00111]. Open question: translating liposome design rules to genetic-drug lipid nanoparticles [QST-BI-37], and identifying which design variables set circulation half-life for a given formulation [QST-BI-58] — unresolved, not proven impossible. Specific half-lives are verified [CLM-BI00182][CLM-BI00183][CLM-BI00186], but no universal value exists [CLM-BI00185]; the blanket NO_CITABLE_DATA_FOUND record [CLM-BI00112] is superseded for the cited formulations.

## D. Research methods

| Method ID | Method | Investigates | Limitation |
|---|---|---|---|
| `MTH-027` | chromatography | drug content, impurity and lipid composition | Method development per analyte |
| `MTH-026` | rheometry | viscosity of lipid/matrix formulations | Formulation-dependent, non-Newtonian behaviour |
| `MTH-022` | NMR | lipid and polymer structure/composition | Lower sensitivity than targeted assays |
| `MTH-023` | FTIR | functional groups and interactions in matrices | Mostly qualitative without calibration |
| `MTH-006` | RSM/DoE | optimising formulation and process variables | Empirical; local design space |
| `MTH-030` | reactor experimentation | batch-scale preparation and process-parameter studies | Scale-dependent shear and hold times |
| `MTH-045` | asymmetrical-flow field-flow fractionation | separating and sizing liposomal components | Recognised for a specific scope (ASTM E3409-24) [CLM-BI00107] |
| `MTH-046` | in vitro release testing of nanosized products | release-rate characterisation | Separation of released drug from intact carrier is unresolved [CLM-BI00109] |

The manufacturing-variable list and CMC expectations come from FDA guidance [CLM-BI00098][CLM-BI00099][CLM-BI00104]; the recognised analytical method is documented in a CDER standards sheet [CLM-BI00107]. MTH-045/MTH-046 are canonical vocabulary IDs. Recent liposome biophysics adds size/PEGylation-dependent circulation measurements as a characterisation target [CLM-BI00181][CLM-BI00182][CLM-BI00186].

## E. Technologies and engineering systems

Vocabulary IDs used: `TEC-003` membrane module (ultrafiltration/diafiltration and sterilising filtration), `TEC-011` microfluidic chip (small-scale mixing and formulation screening), `TEC-002` microreactor (continuous or intensified mixing studies). Domain-specific items described without new IDs: thin-film hydration vessel, extrusion device, sonicator, solvent-injection mixer, lyophiliser, implantable reservoir/matrix system. No v1 PRC applies to dosage-form manufacture — recorded as a vocabulary gap.

Schematic synthesis of cited sources (not a copy of any single figure):

```text
Lipid / polymer + drug --> hydration or self-assembly (TEC-011/TEC-002)  [CLM-BI00093][CLM-BI00094]
      --> size reduction / extrusion --> loading & purification  [CLM-BI00092][CLM-BI00093]
      --> buffer exchange / UF-DF (TEC-003) --> sterilising filtration (TEC-003)  [CLM-BI00100]
      --> optional lyophilisation  [CLM-BI00099]
      --> release + characterisation (MTH-045/12)  [CLM-BI00107][CLM-BI00109]
      --> lifecycle process validation  [CLM-BI00103]
```

The causal chain is: lipid/polymer chemistry and process energy input set vesicle or micelle size and structure [CLM-BI00092][CLM-BI00099]; structure sets encapsulation, circulation and release [CLM-BI00095][CLM-BI00106]; structure also sets filter compatibility and thus sterilisation feasibility [CLM-BI00100]; process changes can change aggregation state and toxicity [CLM-BI00108]. Manufacturing is therefore inseparable from product performance.

**Cross-field technology note.** FDA guidance for liposome drug products also informs the CMC expectations for `FLD-BI-03` therapeutic-protein products [CLM-BI00098]; the process-flow-documentation principle is shared.

## F. Industrial applications

Separation by maturity (evidence-limited):

- **Established commercial:** FDA-listed liposome drug products include Doxil (doxorubicin, intravenous, initial approval 11/17/1995) and AmBisome (amphotericin B, 08/11/1997), with lipid-nanoparticle development following from liposomal delivery [CLM-BI00101]. Liposomes comprise more than one third of nanotechnology submissions received by CDER [CLM-BI00102]. These are approvals and proportions recorded in FDA presentations/reports, not vendor claims. A 2021 nanoscience review reported 13 approved liposome/lipid-based therapeutics at the time of publication, Doxil at about 100 nm with a PEG surface and remote loading, and a Doxil half-life of 55 h versus 2.5 h for non-PEGylated Myocet [CLM-BI00183].
- **Pilot/demonstration:** lipid nanoparticles for genetic drugs, with FDA-identified target profiles around 100 nm or less, high encapsulation efficiency, circulation longevity, robust scalable manufacturing and stability [CLM-BI00106]. Scalable manufacture is a stated goal, not a universally achieved state.
- **Laboratory:** thin-film hydration, sonication and solvent-injection liposome preparation [CLM-BI00093]; polymeric micelle solubilisation studies [CLM-BI00095]; implantable controlled-release devices [CLM-BI00096].

Vocabulary IDs: `APP-006` pharmaceutical manufacturing is the primary application; `APP-008` food packaging is not the primary home here (food-contact and nanotechnology regulation cross-links `FLD-BI-07`). No dosage-form PRC exists in v1.

**Case study (documented, official source).** FDA reports that manufacturing process changes can alter the aggregation state of amphotericin B in liposomes and affect toxicity [CLM-BI00108]. This is an agency observation, not an industry marketing claim, and it directly demonstrates the process–structure–safety link.

**Barriers documented:** filter clogging and product-specific sterilisation [CLM-BI00100]; batch-size sensitivity of shear, hold times and filtration [CLM-BI00111]; difficulty of in vitro release testing for nanosized products [CLM-BI00109]. Monetary cost and market-share figures: NO_CITABLE_DATA_FOUND.

## G. Current research and open problems

Open questions: which manufacturing variables most strongly control liposome size and encapsulation when batch size changes [QST-BI-29][CLM-BI00111]; validating sterilising filtration without damaging the bilayer [QST-BI-30][CLM-BI00100]; micelle stability after intravenous dilution below CMC [QST-BI-31][CLM-BI00094]; tuning micelle core chemistry for reproducible loading at scale [QST-BI-32]; dominant release mechanism in a matrix [QST-BI-33][CLM-BI00110]; predicting in vivo performance from in vitro release [QST-BI-34][CLM-BI00109]; identifying critical process parameters across lifecycle stages [QST-BI-35][CLM-BI00103]; orthogonal analytical methods for size and lipid composition [QST-BI-36][CLM-BI00104]; transfer of liposome rules to genetic-drug lipid nanoparticles [QST-BI-37][CLM-BI00105].

Known limitations (not open questions): liposome components can clog sterilising filters [CLM-BI00100]; process scale changes shear and hold times [CLM-BI00111]; no universal numerical circulation half-life or encapsulation-efficiency value exists — formulation-specific values are verified in §B.1 [CLM-BI00112][CLM-BI00185].

Economic and operational constraints: scale-up is a regulatory concern requiring batch-size-specific justification [CLM-BI00111]; quantitative cost figures: not documented in consulted sources. Safety constraints: manufacturing changes can affect toxicity [CLM-BI00108].

## H. Recent developments and future directions

Foundations (retained regardless of age): liposome preparation routes and classification [CLM-BI00092][CLM-BI00093], micelle CMC and solubilisation [CLM-BI00094][CLM-BI00095], implantable controlled release [CLM-BI00096], the (assumption-labelled) Higuchi relation [CLM-BI00097].

Last 5–10 years, documented: FDA's 2018 liposome guidance codified process-flow and CMC expectations [CLM-BI00098][CLM-BI00099][CLM-BI00100]; FDA's 2020 nanotechnology report and 2023 NanoDay slides document a legacy of nanomedicine approvals and the transition from liposomes to lipid nanoparticles for genetic drugs [CLM-BI00101][CLM-BI00102][CLM-BI00105][CLM-BI00106]. Lifecycle process validation is formalised in FDA guidance [CLM-BI00103]. A controlled-release editorial (2018) provides context only [CLM-BI00110].

Latest verifiable advance: FDA recognition of ASTM E3409-24, a multidetector asymmetrical-flow field-flow fractionation method for separating and sizing liposomal components, is a concrete analytical-standard development [CLM-BI00107]. Recent (2021) nanoscience/biophysical review work quantifies how size and PEGylation set circulation time [CLM-BI00181][CLM-BI00182][CLM-BI00186] and documents accelerated blood clearance as a limitation of repeated PEGylated-liposome dosing [CLM-BI00184]; the Higuchi equation's origin [CLM-BI00179] and assumptions [CLM-BI00180] are now verified. Future directions, explicitly **interpretation/speculation**: continuous or intensified mixing for LNP manufacture, model-based scale-up of shear-sensitive processes, and better in vitro–in vivo correlation for complex dosage forms. These are plausible directions, not established practice.

## I. Learning and literature pathway

**Reviews (S2):** Akbarzadeh et al. (2013), liposome classification, preparation and applications [CLM-BI00091][CLM-BI00092][CLM-BI00093]; Aliabadi & Lavasanifar (2005) and Croy & Kwon (2006), polymeric micelles [CLM-BI00094][CLM-BI00095]; Danckwerts & Fassihi (1991), implantable controlled release [CLM-BI00096][CLM-BI00110]; Heng (2018) editorial used for context only [CLM-BI00110]. Recent: Liu, Castro Bravo & Liu (2021), nanoscience and biophysical perspective on targeted liposomal delivery [CLM-BI00181][CLM-BI00182][CLM-BI00183][CLM-BI00184][CLM-BI00186] (SRC-BI0065).

**Original research and methods (S1/S2):** Higuchi (1963), original matrix-release derivation [CLM-BI00179] (SRC-BI0063); Siepmann & Peppas (2011), Higuchi-equation derivation, applications and misuse [CLM-BI00180] (SRC-BI0064).

**Regulatory (S5):** FDA *Liposome Drug Products* guidance (2018) [CLM-BI00098][CLM-BI00099][CLM-BI00100]; FDA *Process Validation* guidance (2011) [CLM-BI00103]; FDA NanoDay 2023 slides [CLM-BI00101][CLM-BI00104][CLM-BI00105][CLM-BI00106][CLM-BI00108][CLM-BI00109]; FDA nanotechnology report (2020) [CLM-BI00102]; CDER Standards Information Sheet for ASTM E3409-24 [CLM-BI00107].

**Reading order:** B.1 → B.2 (with the Higuchi assumption noted) → B.3 → E; then C → G. Advanced: liposome guidance → NanoDay slides → analytical-standard sheet.

All entries have verified metadata in `Data/registry/sources_BI.json` (SRC-BI0025–SRC-BI0032, SRC-BI0048, SRC-BI0049, SRC-BI0063–SRC-BI0065).

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-BI-03` | related_to | Shared CMC, sterile-filtration and process-validation boundary |
| `FLD-BI-06` | related_to | Separate object: devices/tissues versus dosage forms |
| `FLD-BI-07` | related_to | FDA nanotechnology and food-contact regulation cross-link |
| `FLD-MA-03` | related_to | Nanomaterial/nanocarrier physics foundations |
| `FLD-SE-05` | employs_technology | Membrane filtration and sterilising filtration modules |
| `APP-006` | serves_application | Pharmaceutical manufacturing of dosage forms |
| `TOP-BI-38` | related_to | New topic: nanocarrier circulation and release characterisation |

**Claim IDs used:** CLM-BI00091–CLM-BI00112 (all 22) and CLM-BI00179–CLM-BI00186 (all 8 new).

**Uncertainty statement:** Approval dates, the CDER submission proportion and the recognised analytical standard are reported as recorded in FDA sources; no additional market figure is inferred. The Higuchi equation is now traceable to a verified original paper [CLM-BI00179] with assumptions confirmed by a methods review [CLM-BI00180]; the earlier ASSUMPTION-only record [CLM-BI00097] is superseded for that equation form, but no diffusivity or numerical release rate is asserted. Liposome half-lives are verified only for the specific formulations, doses and species cited in the retrieved review [CLM-BI00182][CLM-BI00183][CLM-BI00186]; no universal half-life or generic encapsulation-efficiency value exists, and the blanket gap record [CLM-BI00112] is retained only for that narrower universal claim. The controlled-release editorial remains context only, and clinical efficacy is outside the scope of this Chemical Engineering document.
