---
id: FLD-BI-04
title: Systems, Metabolic and Synthetic Biology
domain: DOM-BI
domain_name: Biotechnology, Pharmaceutical and Biomedical Engineering
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 5
claim_count: 32
subfields_covered: 4
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All four assigned subfields and sections A-I are covered and all ten quality gates are
  met: scope and boundaries, equations with assumptions, subfields/topics/questions,
  method-topic separation, technologies and industrial applications, open problems,
  literature, traceable claims, explicit uncertainty and valid IDs/relations. Verified
  fed-batch titers, yields and productivities for a named engineered strain [CLM-BI00173]
  [CLM-BI00174] address the earlier evidence gap for that strain (CLM-BI00089).
  The FBA primer bibliographic record and publisher page were checked [CLM-BI00176]; its
  full text is subscription-only, so the FBA/FVA equations remain standard formulations
  with stated assumptions. A recent synthetic-biology review and its reported titres were
  added [CLM-BI00177][CLM-BI00178]. MTH-041–MTH-044 are canonical vocabulary IDs. No
  commercial-deployment number or monetary figure is asserted; no search was exhaustive.
---

# FLD-BI-04 — Systems, Metabolic and Synthetic Biology

## A. Overview and scope

This field treats the **engineered biological system as the object of design**: the metabolic network, its genome-scale reconstruction, the circuits that regulate it and the omics data that characterise it. Its engineering purpose is to redirect cellular flux toward a desired product or behaviour in a predictable way. It differs from `FLD-BI-02`, whose object is the production process and enzyme/strain performance metrics, and from `FLD-BI-01`, whose object is the bioreactor vessel. Systems biology integrates genomic, transcriptomic, proteomic and metabolomic data to model cellular behaviour as a network [CLM-BI00082].

The field's central causal proposition is that phenotype follows from network structure and constraints: if reactions, stoichiometry and bounds are specified, fluxes can be predicted and interventions (knockouts, expression changes) can be designed before laboratory work [CLM-BI00085][CLM-BI00083]. Genome-scale models have been applied to predict biological capabilities across metabolism, regulation and signalling [CLM-BI00083].

**Boundaries and out of scope.** Biocatalyst kinetics and reactor implementation have their primary home in `FLD-RE-04` and `FLD-BI-01`; fermentation execution and titre/rate/yield evaluation belong to `FLD-BI-02`; protein-level scaffold engineering as a biocatalyst is shared with `FLD-RE-04`. Medical-device and tissue-engineering uses of circuits are `FLD-BI-06`; no faculty, ranking or personal-interest content is included. The field does not assert that a predicted design has been commercially implemented — such performance numbers are explicitly absent [CLM-BI00089].

**Why it matters.** Rational strain design reduces the number of construct-and-test iterations, but its predictions are conditional on model assumptions; recognising that conditionality is the field's central engineering discipline [CLM-BI00086].

## B. Scientific and engineering foundations

### B.1 Genome-scale reconstruction as a stoichiometric matrix

A genome-scale metabolic reconstruction represents metabolism as a stoichiometric matrix **S**, whose rows are metabolites and columns are reactions, with reactions linked to gene products [CLM-BI00065]. Elemental balance at steady state gives

$$
S\,v = 0
$$

where **v** is the vector of reaction fluxes (typically mmol gDW⁻¹ h⁻¹). *Assumptions:* intracellular metabolites are in steady state, biomass is treated as a composite reaction, and the network is mass- and charge-balanced. *Significance:* the homogeneous balance means internal fluxes must form a closed circulation — production of every intermediate is matched by consumption — so the feasible flux space is a convex cone constrained by reaction bounds.

Constructing a high-quality reconstruction follows a multi-step protocol — draft generation, gap filling and quality assessment [CLM-BI00069] — and requires extensive manual curation because genome annotation alone leaves reaction gaps and uncertain gene-function assignments [CLM-BI00088]. The causal chain is: genome annotation → draft network → gap-filled network → validated model; an error at the annotation stage propagates into every flux prediction.

### B.2 Flux balance analysis and its limits

Flux balance analysis solves an optimisation

$$
\max\; c^{\mathsf{T}} v \quad \text{subject to}\quad S v = 0,\; v_{\min} \le v \le v_{\max}
$$

where **c** is the objective-function coefficient vector, **v** the flux vector, and **v_min**/**v_max** the lower and upper flux bounds [CLM-BI00066]. The biomass objective function aggregates precursor and energy requirements of growth and is commonly maximised [CLM-BI00068]. *Assumptions:* steady state, a specified objective, and fixed bounds from uptake/thermodynamic data. *Significance:* optimisation selects one flux distribution from the feasible set; the chosen objective is therefore a modelling assumption, not a measurement, and conclusions are conditional on it [CLM-BI00086]. Bibliographic and publisher-page verification of the FBA primer (SRC-BI0016) confirms Orth, Thiele & Palsson, *Nature Biotechnology* 28:245–248 (2010), and that it covers the theoretical basis, examples and a toolbox; the full text is subscription-only, so the equations here remain standard formulations with assumptions stated, not a newly read result [CLM-BI00176].

Constraint-based models are underdetermined: different internal flux distributions can reproduce the same measured growth phenotype [CLM-BI00067]. Flux variability analysis examines the range of each flux over the set of alternative optimal solutions [CLM-BI00071]. Thermodynamic constraints can eliminate thermodynamically infeasible loops and shrink the solution space [CLM-BI00070]. Together these methods quantify what the model cannot determine, which is as important as what it predicts.

$$
\text{FVA:}\quad v_i^{\min} = \min_{v \in \Omega} v_i,\qquad v_i^{\max} = \max_{v \in \Omega} v_i
$$

where **Ω** is the set of (near-)optimal feasible flux distributions. *Assumptions:* a defined optimality tolerance. *Significance:* a wide range for a flux signals that the available constraints do not fix that reaction — a direct guide to which measurements would be most informative.

### B.3 Flux measurement and model-guided design

13C-based metabolic flux analysis uses isotope labelling to estimate intracellular fluxes that cannot be obtained from stoichiometry alone [CLM-BI00072]. Constraint-based modelling provides a related family of methods — FBA, FVA, elementary modes and minimisation of metabolic adjustment [CLM-BI00084]. Stoichiometric flux balance models quantitatively predict growth and by-product secretion in wild-type *E. coli* [CLM-BI00085].

OptKnock is a bilevel programming framework that identifies gene-knockout strategies coupling product formation to biomass growth [CLM-BI00073]: the outer problem chooses knockouts, the inner problem assumes the cell then optimises growth. *Significance:* a growth-coupled design makes product formation unavoidable for a growing cell, reducing the chance that the strain simply bypasses the pathway. Whether such designs remain stable after implementation is an open question [QST-BI-24].

## C. Subfields and research topics

| SUB ID | Subfield | Status | Core question |
|---|---|---|---|
| `SUB-BI-04-01` | pathway engineering | covered | How is flux redirected toward a target product? |
| `SUB-BI-04-02` | genome-scale models | covered | How are reconstructions built, constrained and validated? |
| `SUB-BI-04-03` | synthetic circuits | covered | How are switch/oscillator behaviours designed and measured? |
| `SUB-BI-04-04` | systems biology | covered | How do multi-omics data constrain network models? |

Research topics (full records in `Data/taxonomy/topics_BI.json`): `TOP-BI-14` genome-scale metabolic reconstruction, `TOP-BI-15` flux analysis and model validation, `TOP-BI-16` model-guided strain design, `TOP-BI-17` synthetic circuits and genome engineering, `TOP-BI-18` dynamic regulation and systems biology.

Representative questions: `QST-BI-20` minimum evidence to assign a reaction to a gene [CLM-BI00088]; `QST-BI-21` standardisation of alternative reconstructions [CLM-BI00069]; `QST-BI-22` which objective/constraint set best predicts measured fluxes [CLM-BI00086]; `QST-BI-23` combining 13C data with FBA to resolve alternative optima [CLM-BI00072]; `QST-BI-24` evolutionary stability of growth-coupled designs [CLM-BI00073]; `QST-BI-26` circuit robustness to growth-rate and context changes [CLM-BI00074][CLM-BI00075]; `QST-BI-27` limits of multiplex editing in non-model hosts [CLM-BI00076]; `QST-BI-28` sensor-regulator design for dynamic flux redirection [CLM-BI00081].

**Established vs emerging.** Established: genome-scale reconstruction protocol [CLM-BI00069], FBA [CLM-BI00066], growth-coupled knockout design [CLM-BI00073], toggle switch and repressilator [CLM-BI00074][CLM-BI00075]. Emerging: systems metabolic engineering integrating models, omics and gene editing [CLM-BI00082][CLM-BI00087], dynamic regulation [CLM-BI00081], transfer of predictions to industrial strains [QST-BI-25].

**Open question vs known limitation.** Known limitation: models are underdetermined and objective-dependent [CLM-BI00067][CLM-BI00086]; the FBA primer full text was not freely accessible [CLM-BI00176]. Open question: how broadly genome-scale predictions transfer between laboratory and industrial strains [QST-BI-25], and which fed-batch titer/yield values a named engineered strain actually reaches [QST-BI-57] — unresolved, not a proven universal failure.

## D. Research methods

| Method ID | Method | Investigates | Limitation |
|---|---|---|---|
| `MTH-041` | flux balance analysis | feasible flux distributions and growth-coupled designs | Underdetermined; objective-dependent [CLM-BI00067][CLM-BI00086] |
| `MTH-042` | flux variability / thermodynamic constraints | range and infeasible loops in the solution space | Requires extra constraints and curations [CLM-BI00070][CLM-BI00071] |
| `MTH-043` | 13C metabolic flux analysis | intracellular fluxes not fixed by stoichiometry | Requires labelling experiments and model fitting [CLM-BI00072] |
| `MTH-044` | design-build-test-learn cycles | accelerated strain development | Depends on screening throughput and model quality [CLM-BI00087] |
| `MTH-017` | surrogate models (data-driven) | mapping genotype/process to phenotype | Extrapolation risk outside training space |
| `MTH-006` | RSM/DoE | tuning expression levels in pathway modules | Empirical, local design space |
| `MTH-027` | chromatography | quantifying metabolites and labelled isotopomers | Method development per analyte |

Systems-level design is documented in the strain-engineering review [CLM-BI00082][CLM-BI00087]; the reconstruction and flux methods have dedicated protocol/primer sources [CLM-BI00069][CLM-BI00066]. MTH-041–MTH-044 are canonical vocabulary IDs for FBA, FVA with thermodynamic constraints, ¹³C-MFA and design–build–test–learn cycles; their limitations remain as listed.

## E. Technologies and engineering systems

Vocabulary IDs used: `TEC-011` microfluidic chip (high-throughput strain/circuit screening), `TEC-002` microreactor (small-scale cultivation for model validation). Domain-specific items described without new IDs: genome-scale model reconstruction pipeline, bilevel optimisation solver, isotope-labelling flux-analysis platform, multiplex genome-engineering workflow, biosensor-regulator circuit.

Schematic synthesis of cited sources (not a copy of any single figure):

```text
Genome annotation --> draft reconstruction --> gap-fill + curation (TEC none)  [CLM-BI00069][CLM-BI00088]
      --> S matrix --> FBA / FVA / thermodynamic constraints  [CLM-BI00065][CLM-BI00066][CLM-BI00070]
      --> knockout targets (OptKnock)  [CLM-BI00073]
      --> build strain (MAGE / modular pathways)  [CLM-BI00076][CLM-BI00077]
      --> test (13C-MFA, omics)  [CLM-BI00072][CLM-BI00082]
      --> learn / iterate (DBTL)  [CLM-BI00087]
```

The causal chain is: annotation quality determines reconstruction completeness [CLM-BI00088]; reconstruction defines the feasible flux space [CLM-BI00065][CLM-BI00067]; the objective and constraints select a predicted flux state [CLM-BI00066][CLM-BI00086]; design algorithms choose interventions [CLM-BI00073]; genome engineering implements them [CLM-BI00076][CLM-BI00077]; omics and isotope data test the prediction [CLM-BI00072][CLM-BI00082]. A gap at any earlier stage undermines later validation.

**Boundary note.** The engineered strain supplies the biological part of the production process in `FLD-BI-02`, and the circuit behaviour is characterised as a system here rather than as a vessel operation in `FLD-BI-01`.

## F. Industrial applications

Separation by maturity (evidence-limited):

- **Established commercial:** no specific engineered-strain product with a verified commercial deployment number was found; no verified commercial-deployment figure is asserted in the consulted sources [CLM-BI00089]. Laboratory/fed-batch performance is now verified for a named strain: *Corynebacterium glutamicum* produced 110.4 g/L 1,3-propanediol at 0.42 g/g glucose and 2.30 g/L/h [CLM-BI00173], and 98.2 g/L at 0.38 g/g sugars from glucose plus xylose [CLM-BI00174], built by glycerol-module optimisation, re-consumption and toxicity reduction, and NADPH/anaplerotic engineering [CLM-BI00175]. The general capability of genome-scale models to predict biological behaviour is documented, but specific commercial deployment numbers are not asserted [CLM-BI00083].
- **Pilot/demonstration:** model-guided design where predictions precede experimental implementation [CLM-BI00083]; synthetic toggle switch and repressilator as laboratory demonstrations of circuit behaviour [CLM-BI00074][CLM-BI00075].
- **Laboratory:** MAGE multiplex editing [CLM-BI00076], modular pathway engineering [CLM-BI00077], scaffold-guided enzyme organisation [CLM-BI00079], transporter and cofactor engineering [CLM-BI00080][CLM-BI00078], dynamic pathway regulation [CLM-BI00081].

Vocabulary IDs: `APP-006` pharmaceutical manufacturing is a plausible downstream application via engineered production strains; no dedicated bio-based-chemicals APP exists in v1 — a vocabulary gap recorded in coverage notes. No field-specific PRC applies.

**Case study (documented, peer-reviewed).** The genetic toggle switch implements bistability in *E. coli* using two mutually repressing transcriptional regulators [CLM-BI00074]; the repressilator is a three-repressor oscillatory network producing periodic expression [CLM-BI00075]. These are original S1 papers demonstrating designed circuit behaviour, not vendor claims. Their robustness to context remains an open question [QST-BI-26].

**Barriers documented:** objective/constraint dependence of predictions [CLM-BI00086]; underdetermination [CLM-BI00067]; manual-curation burden [CLM-BI00088]; multiplex-editing limits in non-model hosts [QST-BI-27]. Economic and supply-chain barriers: not documented in consulted sources.

## G. Current research and open problems

Open questions: minimum evidence for gene–reaction assignment without overfitting [QST-BI-20][CLM-BI00088]; standardisation of reconstructions [QST-BI-21][CLM-BI00069]; objective/constraint selection for flux prediction [QST-BI-22][CLM-BI00086]; integrating 13C data with FBA [QST-BI-23][CLM-BI00072]; stability of growth-coupled designs [QST-BI-24][CLM-BI00073]; transferability to industrial strains [QST-BI-25][CLM-BI00083]; circuit robustness [QST-BI-26][CLM-BI00090]; multiplex editing limits [QST-BI-27][CLM-BI00076]; dynamic-control design [QST-BI-28][CLM-BI00081].

Known limitations (not open questions): steady-state FBA cannot represent transient dynamics without extensions [CLM-BI00066]; multiple flux distributions reproduce the same growth phenotype [CLM-BI00067]; conclusions depend on the chosen objective [CLM-BI00086]; no verified commercial-deployment titer/yield for an engineered strain was retrieved — the laboratory/fed-batch values in §F are not commercial deployment figures [CLM-BI00089].

Economic and operational constraints: design-build-test-learn cycles are the practical cost driver [CLM-BI00087]; quantitative cost or cycle-time figures are not documented in the consulted sources. Safety and ethical constraints: not documented in consulted sources.

## H. Recent developments and future directions

Foundations (retained regardless of age): FBA primer and stoichiometric flux balancing [CLM-BI00066][CLM-BI00085], reconstruction protocol [CLM-BI00069], toggle switch and repressilator (2000) [CLM-BI00074][CLM-BI00075], MAGE (2009) [CLM-BI00076], OptKnock (2003) [CLM-BI00073] — each defines a method still in current use.

Last 5–10 years, documented: systems biology integrates multi-omics into network models [CLM-BI00082]; genome-scale models are used to predict biological capabilities [CLM-BI00083]; constraint-based methods are organised as a phylogeny with FVA and thermodynamic constraints [CLM-BI00084]; design-build-test-learn cycles combine model guidance with high-throughput screening [CLM-BI00087]; 13C flux analysis remains a complement to stoichiometric models [CLM-BI00072]. A 2022 systems-metabolic-engineering study supplies a concrete achieved titer/yield [CLM-BI00173][CLM-BI00174][CLM-BI00175], and a 2021 review maps heterologous natural-product pathways with illustrative titres [CLM-BI00177][CLM-BI00178].

Latest verifiable direction: dynamic sensor-regulator control that redirects flux only when precursor supply permits is an active research question rather than a settled technology [QST-BI-28][CLM-BI00081]. Future directions, explicitly **interpretation/speculation**: tighter integration of kinetic and constraint-based models, machine-learned objective functions, and circuits robust to industrial-scale physiological variability. These are plausible, not established.

## I. Learning and literature pathway

**Foundational research (S1):** Varma & Palsson (1994), stoichiometric flux balancing [CLM-BI00085]; Burgard, Pharkya & Maranas (2003), OptKnock [CLM-BI00073]; Gardner, Cantor & Collins (2000), toggle switch [CLM-BI00074]; Elowitz & Leibler (2000), repressilator [CLM-BI00075]; Wang et al. (2009), MAGE [CLM-BI00076].

**Reviews and primers (S2):** Orth, Thiele & Palsson (2010), FBA primer [CLM-BI00065][CLM-BI00066]; Lewis, Nagarajan & Palsson (2012), constraint-based method phylogeny, FVA, thermodynamic constraints [CLM-BI00067][CLM-BI00070][CLM-BI00071][CLM-BI00084]; Sauer (2006), 13C flux analysis [CLM-BI00072]; Nielsen & Keasling (2016), engineering cellular metabolism [CLM-BI00077][CLM-BI00078][CLM-BI00079][CLM-BI00080][CLM-BI00081][CLM-BI00082][CLM-BI00087]; O'Brien et al. (2015), predicting biological capabilities [CLM-BI00083][CLM-BI00086].

**Protocol and book (S2/S3):** Thiele & Palsson (2010), reconstruction protocol [CLM-BI00069][CLM-BI00088]; Palsson (2006), *Systems Biology: Properties of Reconstructed Networks* [CLM-BI00068][CLM-BI00086].

**Recent original research and review (S1/S2):** Li et al. (2022), systems metabolic engineering of *C. glutamicum* for 1,3-propanediol [CLM-BI00173][CLM-BI00174][CLM-BI00175] (SRC-BI0061); Li et al. (2021), synthetic biology of natural drugs [CLM-BI00177][CLM-BI00178] (SRC-BI0062).

**Reading order:** B.1 → B.2 → B.3 → E; then C (topics/questions) → G. Advanced: FBA primer → constraint-based review → 13C flux analysis → strain-design review.

All entries have verified metadata in `Data/registry/sources_BI.json` (SRC-BI0013–SRC-BI0024, SRC-BI0061–SRC-BI0062).

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-BI-02` | related_to | Engineered strains feed fermentation and titre/rate/yield evaluation |
| `FLD-BI-01` | related_to | Designed strains are cultivated in the bioreactor system |
| `FLD-RE-04` | related_to | Enzyme/cofactor and scaffold engineering shared boundary |
| `FLD-BI-05` | related_to | Engineered biological systems supply biopharmaceutical production |
| `FLD-EM-01` | uses_method | Data-driven surrogate and active-learning methods are shared |
| `APP-006` | serves_application | Pharmaceutical manufacturing via engineered production strains |
| `TOP-BI-37` | related_to | New topic: achieved production metrics of engineered strains |

**Claim IDs used:** CLM-BI00065–CLM-BI00090 (all 26) and CLM-BI00173–CLM-BI00178 (all 6 new).

**Uncertainty statement:** This document presents genome-scale and synthetic-biology methods at the level supported by their cited primer, protocol and review sources. The FBA and FVA equations are standard formulations; the primer's bibliographic record and publisher page were verified [CLM-BI00176], but its full text is subscription-only, so equations are given with assumptions stated rather than as newly read numerical results. An achieved titer/yield is now verified for a named fed-batch strain [CLM-BI00173][CLM-BI00174], but no commercial-deployment number is asserted (CLM-BI00089 retained for that narrower claim). Review-reported heterologous titres [CLM-BI00178] are attributed to the primary studies cited within the review. Objective-function and constraint choices are modelling assumptions, so every model-based conclusion here is conditional; underdetermination and curation burden are established limitations, while transferability to industrial strains and circuit robustness remain open questions.
