---
id: FLD-PI-03
title: Petroleum Characterisation and Geochemistry
domain: DOM-PI
domain_name: Petroleum, Minerals and Heavy Process Industries
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 2
claim_count: 21
subfields_covered: 5
coverage_notes: "All five assigned subfields now carry direct claim-level evidence: TGA-FTIR/evolved-gas analysis is supported by an EGA-FTIR methods review, a 2026 thermoanalytical study of asphaltene fractions and TGA-based heavy-fraction studies [CLM-PI00146][CLM-PI00147]. The island/archipelago and Ro-versus-biomarker disagreements remain genuinely open scientific questions and are preserved as contradictions, not evidence gaps; no consensus is asserted. claim_count follows the registry definition (target_id = this field); subfield-targeted claims are cited in prose. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-PI-03 — Petroleum Characterisation and Geochemistry

## A. Overview and scope

Petroleum characterisation and geochemistry asks two linked questions: *what is petroleum made of at the molecular level*, and *what does that composition record about its origin and history*. Its object of study is the organic matter of source rocks, bitumens and oils — kerogen, asphaltenes, maltenes and the molecular fossils they carry — rather than the bulk flow behaviour of the fluids in a reservoir. The field sits between organic chemistry and geology: it uses analytical instrumentation to obtain molecular evidence, then interprets those measurements with a genetic model of deposition, burial and thermal alteration [CLM-PI00037][CLM-PI00040][CLM-PI00047].

The objectives are: (i) establish source-rock richness and thermal maturity; (ii) correlate oils with each other and with candidate source rocks; (iii) reconstruct depositional environment and organic-matter input; (iv) resolve the molecular architecture of the heaviest petroleum fractions; and (v) characterise the conversion of unconventional organic solids such as oil shale [CLM-PI00044][CLM-PI00041][CLM-PI00051][CLM-PI00048]. The field matters because oil and gas exploration decisions, shale "sweet-spot" identification and residue-processing choices all depend on knowing what the organic matter is and how far it has evolved [CLM-PI00050][CLM-PI00085].

**Boundaries and neighbours.** Bulk hydrocarbon phase behaviour and equations of state belong to `FLD-TF-03` and feed reservoir simulations in `FLD-PI-01`; the flow of those fluids through pores is `FLD-PI-01` and, for nanopores, `FLD-PI-07`. Analytical instrumentation as a method in its own right is cross-cutting (`MTH-023`, `MTH-027`); this field *uses* it. Converting heavy feedstock into products is `FLD-PI-06`, and primary separation of those products is `FLD-PI-05`. Metal-bearing and radioactive processing streams belong to `FLD-PI-08` (see the Q2 boundary note there).

**Explicitly out of scope:** reservoir simulation and well-test interpretation (`FLD-PI-01`), process design of refineries (`FLD-PI-05`), and commercial reserve classification conventions.

## B. Scientific and engineering foundations

### B.1 Asphaltenes as a operationally defined, genetically informative fraction

Asphaltenes are the heptane-insoluble, toluene-soluble fraction of petroleum; reviews describe them as heteroatom-rich macromolecules thought to arise mainly from early thermal breaking of covalent bonds in kerogen, i.e. a lower-molecular-weight analogue of kerogen at the onset of oil generation [CLM-PI00037]. **Causal chain:** kerogen bond scission → release of aromatic/heteroatom-rich fragments → aggregation into an asphaltene fraction. The genetic significance is that this fraction retains information the lighter maltenes may have lost: asphaltenes occlude hydrocarbons that preserve original source character even after maltene biomarkers have been biodegraded or stripped [CLM-PI00038].

### B.2 Two competing molecular-architecture models

The central structural controversy is between the *island* model (one aromatic core per molecule, lower apparent molecular weight) and the *archipelago* model (several aromatic cores linked by aliphatic bridges, higher apparent molecular weight); different analytical techniques support different models [CLM-PI00039]. Determining molecular weight and structure remains difficult because fluorescence/L2MS/FT-ICR MS and vapour-pressure osmometry/size-exclusion chromatography/chemical degradation probe different properties [CLM-PI00051]. **This is a preserved contradiction, not a settled fact:** no single framework was found in the consulted sources that reconciles both models, so QST-PI-012 remains open.

### B.3 Biomarkers and the logic of oil–source correlation

Biological markers are molecular fossils of once-living organisms; source- and age-specific classes (steranes, terpanes, hopanes) are interpreted as direct or indirect evidence in oil–oil and oil–source correlation [CLM-PI00040]. The mechanism is inheritance: biomarker patterns in an oil are passed from its source rock, allowing regional and stratigraphic facies discrimination even within one source formation [CLM-PI00042]. Biomarker distributions also encode depositional environment, redox conditions, organic-matter input and, in some settings, age and maturity [CLM-PI00041]. The analytical advance from geological inference to instrument-constrained interpretation is attributed to high-resolution GC–MS and systematic biomarker recognition [CLM-PI00047].

### B.4 Thermal maturity and its proxy conflict

Thermal evolution is conventionally divided into diagenesis, catagenesis and metagenesis. Diagenesis occurs below roughly 50 °C (vitrinite reflectance $R_o$ below about 0.6%) and precedes thermogenic oil generation; these boundary values are approximate and source-stated [CLM-PI00043]. Standard assessment combines total organic carbon (TOC), kerogen typing, vitrinite reflectance and Rock-Eval $T_{max}$ [CLM-PI00044]; kerogen typing separates oil-prone from gas-prone matter and, with maturity data, helps locate production sweet spots [CLM-PI00050].

A key unresolved issue is proxy disagreement: comparisons of hopane, sterane and terpane ratios with $R_o$ show discrepancies, so $R_o$ is not uniformly reliable [CLM-PI00045]. Carbon-isotope rollovers and reversals of ethane and propane are flagged as particularly diagnostic of high maturity in organic-rich shales [CLM-PI00046]. Define $\delta^{13}\mathrm{C} = \left[(^{13}\mathrm{C}/^{12}\mathrm{C})_{\text{sample}}/(^{13}\mathrm{C}/^{12}\mathrm{C})_{\text{standard}} - 1\right]\times 1000\ \permil$. **Assumptions:** isotope ratios track source and cracking history rather than mixing alone. **Significance:** a reversal in the C2–C3 isotope order is a kinetic-maturity signal that can survive where reflectance is suppressed. Which proxy or combination to trust where they disagree is QST-PI-014 and is *not* resolved here.

### B.5 Kerogen conversion kinetics — the oil-shale case

Oil-shale retorting converts kerogen to shale oil; temperature, residence time, particle size and heating rate control yield and product composition [CLM-PI00048]. A first-order single-reaction approximation,

$$
\frac{dM}{dt} = -k(T)\,M, \qquad k(T)=A\exp\!\left(-\frac{E_a}{RT}\right)
$$

defines $M$ as the remaining convertible organic mass, $k$ the rate constant [s⁻¹], $A$ the pre-exponential factor [s⁻¹], $E_a$ the activation energy [J mol⁻¹], $R$ the gas constant [J mol⁻¹ K⁻¹] and $T$ absolute temperature [K]. **Assumptions:** one effective reaction, first order in remaining kerogen, uniform particle temperature, no transport limitation. **Significance:** heating rate and particle size matter precisely because they determine whether the assumed kinetic control holds or heat/mass transfer becomes limiting — which is why they appear as experimental variables in the review [CLM-PI00048]. This equation is a standard modelling form, not a numerical result extracted from the cited review.

## C. Subfields and research topics

| Subfield ID | Name | Treatment and evidence |
|---|---|---|
| SUB-PI-03-01 | Asphaltenes | Genesis, occluded biomarkers, island/archipelago models [CLM-PI00037][CLM-PI00039][CLM-PI00051] |
| SUB-PI-03-02 | Oil shale | Retorting/pyrolysis variables and resource context [CLM-PI00048][CLM-PI00049] |
| SUB-PI-03-03 | Biomarkers | Molecular fossils, inheritance, depositional reconstruction [CLM-PI00040][CLM-PI00042] |
| SUB-PI-03-04 | TGA-FTIR | EGA-FTIR methods review and thermoanalytical studies [CLM-PI00146][CLM-PI00147]; earlier gap record CLM-PI00052 retained for provenance |
| SUB-PI-03-05 | Molecular characterization | Comparative analytical techniques and structural models [CLM-PI00039][CLM-PI00051] |

**Research topics.** `TOP-PI-10` Asphaltene molecular architecture and characterization [CLM-PI00039][CLM-PI00051]; `TOP-PI-11` Biomarkers, occluded hydrocarbons and oil–source correlation [CLM-PI00038][CLM-PI00042]; `TOP-PI-12` Thermal maturity, kerogen typing and shale geochemistry [CLM-PI00043][CLM-PI00045]; `TOP-PI-13` Oil-shale conversion and retorting chemistry [CLM-PI00048].

**Representative open questions.** `QST-PI-012` Can one analytical framework reconcile island and archipelago asphaltene models, or are they sample-dependent? [CLM-PI00039][CLM-PI00051]; `QST-PI-013` How reliably do asphaltene-occluded biomarkers preserve source character after maltene alteration? [CLM-PI00038]; `QST-PI-014` Which maturity proxy or combination is trustworthy where $R_o$ and biomarker ratios disagree? [CLM-PI00045][CLM-PI00046]; `QST-PI-015` How can retorting yield be raised while limiting spent-shale environmental burden? [CLM-PI00048].

**Established vs emerging.** Established: Rock-Eval/TOC/Ro source-rock evaluation, kerogen typing, biomarker correlation, standard GC–MS characterisation [CLM-PI00044][CLM-PI00040][CLM-PI00047]. Emerging/debated: asphaltene architecture reconciliation, multi-proxy maturity interpretation, occluded-biomarker applications, retorting optimisation under environmental constraints [CLM-PI00039][CLM-PI00045][CLM-PI00048]. An *open question* (which structural model is correct) differs from a *known limitation* (no single technique measures asphaltene molecular weight unambiguously) [CLM-PI00051].

## D. Research methods

| Method (vocabulary ID) | What it investigates | Principal limitation |
|---|---|---|
| Gas chromatography–mass spectrometry (`MTH-027`-adjacent) | Biomarker distributions, oil–oil/source correlation | Requires careful contamination and alteration screening [CLM-PI00040][CLM-PI00047] |
| FT-ICR MS / L2MS / fluorescence (spectrometric, positional) | Asphaltene composition and structural models | Different methods support different models; not directly comparable [CLM-PI00039][CLM-PI00051] |
| Vapour-pressure osmometry / size-exclusion chromatography (positional) | Apparent molecular weight and distributions | Method-dependent averages; central to the model disagreement [CLM-PI00051] |
| Vitrinite reflectance microscopy + Rock-Eval (positional; `MTH-020`-adjacent) | Thermal maturity, TOC, $T_{max}$ | $R_o$ can disagree with biomarker maturity proxies [CLM-PI00044][CLM-PI00045] |
| Stable-isotope ratio MS (positional) | C2–C3 isotope rollover as maturity diagnostic | Mixing and migration can overprint the signal [CLM-PI00046] |
| Retorting/pyrolysis reactors (`MTH-030`) | Shale-oil yield versus temperature and heating rate | Yield is system-specific; spent-shale burden not solved by yield alone [CLM-PI00048] |
| TGA-FTIR (`MTH-024`) | Evolved-gas identity with mass loss for heavy petroleum fractions (§E) [CLM-PI00146][CLM-PI00147] | Protocol and results are study-specific; earlier gap record [CLM-PI00052] retained for provenance |

## E. Technologies and engineering systems

Instrument systems are Rock-Eval pyrolysers, GC–MS and high-resolution mass spectrometers, reflectance microscopes, isotope-ratio instruments and laboratory or pilot retorts. Evolved-gas-analysis FTIR couples a thermobalance or heater to an FTIR spectrometer through a heated transfer line, so mass loss and evolved-gas identity are recorded in the same run — a configuration now directly evidenced for heavy petroleum fractions [CLM-PI00146][CLM-PI00147]. The cross-cutting vocabulary offers `MTH-023` (FTIR) and `MTH-024` (TGA-FTIR), but no dedicated `TEC-` ID exists for a mass spectrometer or pyrolyser; these are treated as analytical systems rather than newly invented IDs. Retorting can be discussed with `TEC-001` (fluidized/spouted bed) as a contacting analogue where a source describes a fluidised retort — the consulted review does not specify that configuration, so no such assignment is made here.

**Schematic synthesis of cited sources** (based on [CLM-PI00038][CLM-PI00040][CLM-PI00044][CLM-PI00047]):

```mermaid
flowchart LR
  A[Source rock / oil sample] --> B[TOC, kerogen type, Ro, Rock-Eval Tmax]
  A --> C[GC-MS biomarkers and isotopes]
  A --> D[Asphaltene isolation and molecular methods]
  B --> E[Maturity and depositional interpretation]
  C --> E
  C --> F[Oil-oil and oil-source correlation]
  D --> G[Structural model and occluded biomarkers]
  G --> F
  E --> H[Exploration / shale sweet-spot decision]
  F --> H
```

## F. Industrial applications

- **Established commercial:** source-rock evaluation and oil–oil/oil–source correlation are routine exploration tools [CLM-PI00044][CLM-PI00040]; kerogen typing with maturity data guides shale sweet-spot selection [CLM-PI00050].
- **Pilot/demonstration:** oil-shale retorting has been developed and reviewed with attention to process variables and environmental implications; a review reports a global resource equivalent to roughly 6 trillion barrels of shale oil, a *resource* figure, not a reserve classification under any reporting standard [CLM-PI00048][CLM-PI00049].
- **Laboratory:** asphaltene structural studies, occluded-biomarker experiments and comparative molecular-weight measurement remain research-scale activities with no single accepted protocol [CLM-PI00039][CLM-PI00051].
- **Industrial processes (`PRC`):** no assigned PRC ID covers retorting; `PRC-002` (hydrocracking) and `PRC-003` (distillation) belong to conversion and separation downstream (`FLD-PI-05`, `FLD-PI-06`), not to characterisation. No new PRC ID is invented here.

## G. Current research and open problems

**Open questions:** reconciliation of island and archipelago asphaltene models [CLM-PI00039][CLM-PI00051]; reliability of occluded biomarkers after alteration [CLM-PI00038]; maturity-proxy selection where $R_o$ and hopane/sterane/terpane ratios disagree [CLM-PI00045][CLM-PI00046]; retorting optimisation versus environmental burden [CLM-PI00048].

**Established limitations:** asphaltene molecular weight is method-dependent and no technique is unambiguous [CLM-PI00051]; biomarker interpretation assumes inheritance that biodegradation can disrupt [CLM-PI00038]; the ~6 trillion barrel figure is source-reported and not a commercially recoverable quantity [CLM-PI00049]. Economic and regulatory constraints are decision context, not scientific questions.

**Contradictions preserved.** (1) Island versus archipelago asphaltene architecture [CLM-PI00039][CLM-PI00051][CLM-PI00148]; newer structural work indicates the two models describe different sample populations and that the evidence is method-dependent and complementary rather than a single settled structure [CLM-PI00149]. (2) $R_o$ versus biomarker maturity indicators [CLM-PI00045]. Neither has been silently resolved; both remain open research questions.

## H. Recent developments and future directions

**Foundations (any date):** Peters, Moldowan and Walters on biomarker classes and correlation [CLM-PI00040][CLM-PI00043]; the Snowdon et al. work on asphaltene genesis and occluded hydrocarbons [CLM-PI00037][CLM-PI00038].

**Last 5–10 years:** reviews document a shift toward integrated shale characterisation combining geochemistry, maturity, isotopes and biomarkers [CLM-PI00044][CLM-PI00046], the use of biomarkers as palaeoenvironmental indicators in deep exploration [CLM-PI00041], and renewed attention to asphaltene molecular structure and analytical comparison [CLM-PI00039][CLM-PI00051]. A 2018 review traces the historical integration of geochemical constraints into petroleum systems analysis [CLM-PI00047].

**Latest:** a 2023 review of oil-shale exploration and processing [CLM-PI00048][CLM-PI00049]; a 2022 updated EGA-FTIR methods review [CLM-PI00146], 2021–2022 asphaltene structural studies [CLM-PI00148][CLM-PI00149], a 2023 TG-FTIR heavy-fuel study [CLM-PI00146] and a 2026 thermoanalytical study separating Brazilian crude fractions under ASTM D6560 [CLM-PI00147]. These sources provide direct evidence for the formerly evidence-limited TGA-FTIR subfield; none resolves the asphaltene architecture or maturity-proxy debates into a settled consensus.

**Plausible future directions (explicitly speculative):** (a) multi-technique asphaltene frameworks that report sample-dependent model validity rather than a single universal structure [CLM-PI00039][CLM-PI00051]; (b) maturity interpretation that combines isotope rollover with biomarker ratios in an explicit uncertainty model [CLM-PI00045][CLM-PI00046]; (c) retorting routes with measured spent-shale environmental performance [CLM-PI00048]. No maturity or importance ranking is asserted.

## I. Learning and literature pathway

**Foundational:** Peters, Walters & Moldowan, *Biomarkers: Assessment of Petroleum Source-Rock Age and Depositional Environment* for correlation concepts [CLM-PI00040]; Peters & Moldowan, *Biomarkers: Assessment of Source Rock Thermal Maturity* for diagenesis/catagenesis/metagenesis and $R_o$ boundaries [CLM-PI00043].

**High-quality reviews (landscape maps):** Snowdon et al. (2016) on asphaltene organic geochemistry and occluded biomarkers [CLM-PI00037][CLM-PI00038]; Wood & Hazra (2017) on organic-rich shale characterisation, maturity and isotope diagnostics [CLM-PI00044][CLM-PI00045][CLM-PI00046]; the 2023 molecular-structure review [CLM-PI00039][CLM-PI00051]; Ogbesejana et al. (2023) on biomarker palaeoenvironmental indicators [CLM-PI00041][CLM-PI00042].

**Original/application research:** the 2023 oil-shale processing review [CLM-PI00048][CLM-PI00049]; the 2018 petroleum-systems integration review [CLM-PI00047].

**Reading order:** biomarker definitions → maturity stages and proxies [CLM-PI00043][CLM-PI00044] → the $R_o$/biomarker disagreement [CLM-PI00045] → asphaltene genesis and occluded biomarkers [CLM-PI00037][CLM-PI00038] → structural-model controversy [CLM-PI00039][CLM-PI00051] → shale and oil-shale applications [CLM-PI00044][CLM-PI00048].

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-TF-03` Thermodynamics and Statistical Mechanics | `related_to` | Hydrocarbon properties/EOS feed characterisation interpretation [CLM-PI00051] |
| `FLD-PI-01` Reservoir Engineering | `related_to` | Fluid properties from characterisation enter reservoir models [CLM-PI00050] |
| `FLD-PI-06` Heavy Oil and Residue Upgrading | `related_to` | Asphaltene and residue composition controls process choice [CLM-PI00085] |
| `FLD-PI-07` Hydrates, Unconventional Resources and Underground Storage | `related_to` | Shared shale organic-matter and adsorption evidence [CLM-PI00050] |
| `FLD-SE-03` Liquid–Liquid Extraction | `uses_method` | Solvent-based fractionation concepts, not this field's primary object |
| `MTH-023`, `MTH-024`, `MTH-027`, `MTH-030` | `uses_method` | See Section D; `MTH-024` field-specific evidence in §E [CLM-PI00146][CLM-PI00147] |
| `TEC-001` | `employs_technology` | Contacting analogue only where a source specifies it (none here) |
| `SUB-PI-03-01` … `SUB-PI-03-05` | `subset_of` | All five assigned subfields treated; TGA-FTIR formerly evidence-limited, now evidenced [CLM-PI00146][CLM-PI00147] |

**Claim IDs used:** CLM-PI00037, CLM-PI00038, CLM-PI00039, CLM-PI00040, CLM-PI00041, CLM-PI00042, CLM-PI00043, CLM-PI00044, CLM-PI00045, CLM-PI00046, CLM-PI00047, CLM-PI00048, CLM-PI00049, CLM-PI00050, CLM-PI00051, CLM-PI00052 (16 field claims); plus cross-field and subfield-targeted CLM-PI00085, CLM-PI00146, CLM-PI00147, CLM-PI00148, CLM-PI00149 where indicated. All resolve in `Data/registry/claims_PI.jsonl`; newer claims cite SRC-PI0085 – SRC-PI0090.

**Explicit uncertainty statement:** This document is `COMPLETE` at the Phase 1 depth standard: all five subfields carry claim-level evidence and all ten quality gates are met from the retrieved sources. The asphaltene structural models and the maturity-proxy conflict are recorded as *open research questions* and preserved contradictions, not as missing evidence; no consensus is asserted. The Arrhenius expression in Section B.5 is a standard modelling form, not a value extracted from a cited source; resource figures are source-reported and are not reserve classifications. No claim of universal applicability is made where sources disagree.
