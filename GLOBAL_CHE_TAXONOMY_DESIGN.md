# Global Chemical Engineering Taxonomy — Design

**Status:** Proposed taxonomy architecture and classification logic. Field definitions and subfield lists are **design-level scope statements only**; the scientific content is Phase 1 work and is not written here.

---

## 1. Design principles

1. **Object of study, not vocabulary.** A field is classified by what it studies, not by the words used to describe it or by the technique used to study it.
2. **Dimensions are separate.** Scientific fields, research topics, research questions, methods, technologies, industrial processes, applications and publications are distinct entities linked by explicit relations (§2). They are never merged into one flat list.
3. **Comprehensive before selective.** Traditional, established, interdisciplinary, emerging and industrially important areas all appear. Inclusion is independent of current fashion and of the owner's interests.
4. **Bounded granularity.** Nine top-level domains, with fields as the main content unit and subfields as internal structure. A subfield is added only when it has a distinct object, method set or literature — not for every keyword.
5. **Stable identifiers.** `DOM-xx`, `FLD-xxx`, `SUB-xxxx`, `TOP-xxxx`, `QST-xxxx`, and separate prefixes for other entity types. IDs are never reused; renames keep the ID and record an alias.
6. **Overlap is explicit.** Cross-listed fields carry a primary home and secondary tags; every non-obvious overlap gets a disambiguation rule (§6).
7. **Owner-independence.** No "core/adjacent/exploratory" or importance labels exist in this taxonomy. The parent project's personalized labels are not inherited (§7).

## 2. The conceptual dimensions (mandatory separation)

| Dimension | Question it answers | Entity/prefix | Example |
|---|---|---|---|
| Scientific/engineering domain | Broad area of the discipline? | `DOM` | Reaction Engineering |
| Research field | What is studied at field level? | `FLD` | Heterogeneous Catalysis |
| Subfield | Internally distinct branch? | `SUB` | Zeolite catalysis |
| Research topic | Specific active problem area? | `TOP` | CO₂ hydrogenation to methanol over Cu-ZnO |
| Research question | Precise unanswered question? | `QST` | How does support interaction affect selectivity at industrial pressure? |
| Scientific method / technique | How is it studied? | `MTH` (kind: experimental / computational / analytical / theoretical / data-driven) | CFD-DEM; XPS; DFT; RSM; PINN |
| Technology / equipment | What engineered artefact is used? | `TEC` | Fluidized-bed reactor; anion-exchange membrane |
| Industrial process | What plant-scale operation? | `PRC` | Steam reforming; vacuum distillation |
| Industrial application / use case | Where is value created? | `APP` | Green hydrogen supply; petrochemical light olefins |
| Scaling level | At what scale? | controlled attribute | molecular / pore / particle / equipment / plant / supply chain |
| Publication / source / claim | What is the evidence? | `PUB`, `SRC`, `CLM` | DOI record; claim-level links |

**Worked example showing the separation:**

- *Field:* Chemical Reaction Engineering (`FLD`).
- *Method:* machine learning (`MTH`, data-driven) — **not** a field on its own in this dimension, although there is also a legitimate interdisciplinary *field* "AI-driven Chemical Engineering" (`EM-01`) whose object of study is the development of such methods for chemical systems.
- *Topic:* reactor optimization using machine learning (`TOP`) — links field + method.
- *Technology:* a specific reactor configuration, e.g. microstructured/loop reactor (`TEC`).
- *Industrial application:* its use in a petrochemical process (`APP`), via the industrial process `PRC`.

These five entities are connected but not interchangeable.

## 3. Top-level domains and proposed fields

The proposed design contains **nine domains and 67 fields**. The number is a consequence of the inclusion rules and the explicit enumeration below, not a target to pad or shrink. Subfields listed are indicative starting points to be validated and extended during Phase 1 against the literature.

### DOM-TF — Foundations and Transport Phenomena

| Field | Scope (design-level) | Indicative subfields |
|---|---|---|
| FLD-TF-01 Fluid Mechanics and Multiphase Flow | Flow of single and multiphase systems; governing balances | single-phase, gas–liquid, gas–solid, liquid–liquid, granular flow, porous-media flow, turbulence |
| FLD-TF-02 Heat and Mass Transfer | Transport rates, mechanisms and couplings | conduction/convection/radiation, boiling and condensation, diffusion, interphase transfer, coupled heat–mass transfer |
| FLD-TF-03 Thermodynamics and Statistical Mechanics | Equilibrium, properties and molecular foundations | phase equilibria, equations of state, solution thermodynamics, statistical thermodynamics, interfacial thermodynamics |
| FLD-TF-04 Reaction Kinetics and Catalysis Fundamentals | Rate laws, mechanisms and catalytic principles | homogeneous kinetics, heterogeneous kinetics, surface chemistry, transport–reaction coupling |
| FLD-TF-05 Rheology and Complex Fluids | Deformation/flow of non-Newtonian and structured fluids | polymer melts, suspensions, gels, emulsions, viscoelasticity |
| FLD-TF-06 Particle and Powder Technology | Particulate solids behaviour and processing | particle formation, size reduction/classification, agglomeration, fluidization, powder handling, dust hazards |

### DOM-RE — Reaction Engineering and Catalysis

| Field | Scope | Indicative subfields |
|---|---|---|
| FLD-RE-01 Reactor Design and Analysis | Reactor types, non-ideal flow and selection | ideal reactors, RTD, mixed/plug flow, reactor networks, residence and scale effects |
| FLD-RE-02 Heterogeneous Catalysis and Catalytic Reactors | Solid catalysts in reacting systems | supported catalysts, fixed/fluidized beds, diffusion–reaction, catalyst testing |
| FLD-RE-03 Photocatalysis, Electrocatalysis and Plasma Catalysis | Non-conventional activation of reactions | photocatalytic water splitting, electrocatalytic CO₂ reduction, plasma-driven reactions |
| FLD-RE-04 Biocatalysis and Enzymatic Reaction Engineering | Enzymes/biocatalysts in reactors (cross-link DOM-BI) | immobilized enzymes, enzyme kinetics, biocatalytic reactors, cofactor systems |
| FLD-RE-05 Microreactors and Process Intensification | Small-scale and intensified reaction systems | microreactors, monoliths, spinning disc, oscillatory flow, modular plants |
| FLD-RE-06 Polymerization Reaction Engineering | Reaction engineering of polymer production | chain/growth mechanisms, emulsion/suspension, MWD control, polymerization reactors |
| FLD-RE-07 Catalyst Materials, Synthesis and Deactivation | Catalyst design, preparation and lifetime | Synthesis routes, characterization, poisoning, coking, sintering, regeneration |

### DOM-SE — Separation Processes and Unit Operations

| Field | Scope | Indicative subfields |
|---|---|---|
| FLD-SE-01 Distillation | Vapour–liquid separation and columns | binary/multicomponent, azeotropic/extractive, batch, column internals, energy integration |
| FLD-SE-02 Absorption and Gas Treating | Gas–liquid contacting and sweetening | alkanolamines, acid-gas removal, stripping, packed/trayed columns |
| FLD-SE-03 Liquid–Liquid Extraction | Solvent-based separation | solvent selection, agitated columns, stagewise design, reactive extraction |
| FLD-SE-04 Adsorption and Swing Processes | Solid adsorbents and cyclic operation | PSA/VSA/TSA, adsorbents (zeolites, MOFs, activated carbon), breakthrough, regeneration |
| FLD-SE-05 Membrane Separations | Membrane materials, modules and processes | RO/NF/UF/MF, gas separation, pervaporation, membrane contactors, fouling |
| FLD-SE-06 Crystallization and Solid–Liquid Separation | Crystal formation and recovery | nucleation/growth, CSD control, precipitation, washing, mother liquor |
| FLD-SE-07 Mechanical Separations, Filtration and Drying | Particulate/thermal solid–fluid separations | filtration, centrifugation, cyclones, drying, evaporation, agglomeration |
| FLD-SE-08 Mixing and Agitation | Homogenization and contacting | impellers, baffling, power/scale-up, static mixers, mixing-sensitive reactions |
| FLD-SE-09 Cryogenics and Industrial Gas Separation | Low-temperature and bulk gas processing | air separation, LNG/NGL, liquefaction, refrigeration cycles, helium/hydrogen |

### DOM-PS — Process Systems, Design and Control

| Field | Scope | Indicative subfields |
|---|---|---|
| FLD-PS-01 Process Synthesis and Design | Flowsheets, equipment selection and design | conceptual design, heat/mass integration, debottlenecking, process simulation |
| FLD-PS-02 Process Modelling and Simulation | Steady-state/dynamic models and flowsheeting | equation-oriented/sequential, compartmental models, digital twins, model validation |
| FLD-PS-03 Process Control and Dynamics | Regulation and dynamic operation | PID, MPC, adaptive/fuzzy control, control structure, state estimation |
| FLD-PS-04 Optimization and Multi-Agent Systems | Static/dynamic optimization and distributed systems | MINLP, scheduling, supply/energy networks, multi-agent coordination, RL for control |
| FLD-PS-05 Process Safety and Risk | Hazard identification and risk management | HAZOP/LOPA, relief systems, consequence modelling, inherently safer design |
| FLD-PS-06 Process Integration and Intensification | Cross-unit efficiency and intensified equipment | pinch analysis, heat exchanger networks, reactive/reverse-flow separation, modularization |
| FLD-PS-07 Process Monitoring, Soft Sensing and Fault Diagnosis | Data-driven plant surveillance | soft sensors, fault detection/diagnosis, time-series models, explainable monitoring |

### DOM-MA — Materials, Polymers and Product Engineering

| Field | Scope | Indicative subfields |
|---|---|---|
| FLD-MA-01 Polymer Science and Engineering | Synthesis, structure and properties | polymerization mechanisms, molecular weight/distribution, blends, characterization |
| FLD-MA-02 Polymer Processing and Composites | Shaping and reinforced systems | extrusion, injection/compression moulding, fibre composites, rheology of processing |
| FLD-MA-03 Nanomaterials and Nanotechnology | Nanoscale synthesis and application | nanoparticles, nanofibres, nanozymes, nanocarriers, toxicity/handling |
| FLD-MA-04 Porous and Framework Materials | Designed porosity and adsorption/catalysis support | MOFs/ZIFs, zeolites, activated carbons, hierarchical pores |
| FLD-MA-05 Carbon and Two-Dimensional Materials | Graphitic and 2D layered materials | graphene/GO/rGO, MXenes, layered double hydroxides, intercalation |
| FLD-MA-06 Functional Materials and Hydrogels | Responsive and soft functional systems | stimuli-responsive polymers, hydrogels, self-healing, conductive/triboelectric materials |
| FLD-MA-07 Coatings, Adhesives and Formulation | Surface/interface products | anticorrosion/antifouling coatings, adhesives, inks, detergents, rheology modifiers |
| FLD-MA-08 Additive and Advanced Manufacturing | Layer-by-layer and novel fabrication | FFF/SLS, 4D printing, printed electronics, bioprinting (cross-link DOM-BI) |

### DOM-BI — Biotechnology, Pharmaceutical and Biomedical Engineering

| Field | Scope | Indicative subfields |
|---|---|---|
| FLD-BI-01 Biochemical Engineering and Bioreactors | Biological process engineering | reactor design, mass transfer in bioreactors, scale-up, sterile operation |
| FLD-BI-02 Fermentation and Enzyme Technology | Microbial/enzymatic production | strain/process development, enzyme stability, media, downstream integration |
| FLD-BI-03 Bioseparations and Downstream Processing | Recovery/purification of bioproducts | cell separation, chromatography, membrane bioseparations, formulation |
| FLD-BI-04 Systems, Metabolic and Synthetic Biology | Engineered biological systems | pathway engineering, genome-scale models, synthetic circuits, systems biology |
| FLD-BI-05 Pharmaceutical Engineering and Drug Delivery | Dosage forms and delivery systems | nanocarriers, liposomes, micelles, controlled release, process validation |
| FLD-BI-06 Biomedical Engineering, Biomaterials and Tissue Engineering | Medical devices and regenerative systems | biocompatibility, scaffolds, bioprinting, microfluidic cell analysis, biosensors |
| FLD-BI-07 Food Engineering | Food processing and product engineering | unit operations, preservation, packaging, nutraceuticals, safety |

### DOM-EN — Energy, Environment and Sustainability

| Field | Scope | Indicative subfields |
|---|---|---|
| FLD-EN-01 Electrochemical Energy Conversion and Storage | Electrochemical devices | HER/ORR/OER, PEM/fuel cells, redox-flow batteries, electrolysers, membrane-electrode assemblies |
| FLD-EN-02 Hydrogen Technologies | H₂ production, storage and use | reforming, electrolysis, storage (chemical/materials), utilization, safety/economics |
| FLD-EN-03 Renewable Energy and Bioenergy | Solar/wind/biomass/geothermal conversion | photobioreactors, pyrolysis/gasification, biofuels, geothermal systems |
| FLD-EN-04 Thermal Energy Storage and Integration | Heat storage and recovery | latent/sensible storage, phase-change materials, thermochemical storage |
| FLD-EN-05 Carbon Capture, Utilization and Storage | CO₂ management across chain | absorption/adsorption capture, conversion to fuels/chemicals, geological storage |
| FLD-EN-06 Air Pollution Control | Gaseous and particulate emissions | scrubbing, filtration, NOx/SOx control, VOC abatement, monitoring |
| FLD-EN-07 Water and Wastewater Engineering | Water treatment and reuse | activated sludge/MBR, AOPs, electrocoagulation, desalination, resource recovery |
| FLD-EN-08 Solid Waste, Recycling and Circular Economy | Waste processing and material recovery | e-waste, bioleaching, plastics recycling/upcycling, waste-to-energy |
| FLD-EN-09 Sustainability, LCA and Green Chemistry | Assessment and sustainable design | life-cycle assessment, industrial ecology, green solvents/processes, circular design |

### DOM-PI — Petroleum, Minerals and Heavy Process Industries

| Field | Scope | Indicative subfields |
|---|---|---|
| FLD-PI-01 Reservoir Engineering and Porous Media Flow | Subsurface flow and characterization | reservoir simulation, upscaling, LBM/pore-scale, history matching, digital rock |
| FLD-PI-02 Enhanced Oil Recovery and Improved Recovery | Recovery mechanisms and injection | WAG, low-salinity water, surfactant/foam, chemical EOR, thermal methods |
| FLD-PI-03 Petroleum Characterisation and Geochemistry | Composition and origin of hydrocarbons | asphaltenes, oil shale, biomarkers, TGA-FTIR, molecular characterization |
| FLD-PI-04 Drilling, Completion and Well Integrity | Wells and near-wellbore | drilling fluids, cement slurries, formation damage, fines migration, stimulation |
| FLD-PI-05 Refining, Petrochemicals and Gas Processing | Downstream conversion and processing | distillation/cracking/reforming, gas sweetening, petrochemical intermediates |
| FLD-PI-06 Heavy Oil and Residue Upgrading | Converting low-value feeds | hydrocracking, visbreaking, solvent deasphalting, residue catalysis |
| FLD-PI-07 Hydrates, Unconventional Resources and Underground Storage | Non-conventional systems | gas hydrates, shale/coalbed methane, underground H₂/CO₂/natural-gas storage |
| FLD-PI-08 Minerals Processing and Bulk Chemicals | Extractive and bulk production | beneficiation, hydrometallurgy, fertilizers, cement, acids/bases, pulp and paper |

### DOM-EM — Emerging and Interdisciplinary Frontiers

| Field | Scope | Indicative subfields |
|---|---|---|
| FLD-EM-01 AI-Driven Chemical Engineering | Development of learning-based models/methods for chemical systems (object = the method) | PINNs, surrogates, generative models, interpretable ML, ML screening |
| FLD-EM-02 Molecular and Multiscale Simulation Engineering | Molecular/statistical modelling as an object of study | MD/MC/GCMC, DFT, COSMO-RS/SAFT, quantum chemistry, coarse-graining |
| FLD-EM-03 Microfluidics and Lab-on-Chip | Miniaturized fluidic systems and analysis | droplet/single-phase chips, pore-on-chip, organ-on-chip, sensing integration |
| FLD-EM-04 Flexible, Wearable and Printed Sensors/Electronics | Chemical/physical sensing in flexible formats | epidermal sensors, triboelectric generators, printed electronics, e-skins |
| FLD-EM-05 Materials Informatics and Data-Driven Discovery | Data-driven materials/process discovery | high-throughput screening, descriptor design, active learning, autonomous search |
| FLD-EM-06 Autonomous Laboratories and Digital Twins | Self-steering experimentation and plant twins | robotic labs, Bayesian optimization, online model updating, cyber-physical systems |

**Note on field status:** `DOM-EM` fields are equal members of the map, not a "hot topics" section. Their methods may be used by any field, and established fields may use those methods without being reclassified.

## 4. Subfield rules

- A subfield appears when there is a distinct literature, object or method set (e.g., `FLD-SE-05` → RO/NF/UF/MF). Keyword synonyms are aliases, not subfields.
- Subfields inherit the parent field's ID prefix and are linked by `subset_of` relations.
- A subfield may be cross-listed to another field via a secondary relation; its primary ID remains unique.
- Phase 1 validates each indicative subfield against actual literature and may merge or split it, with a logged reason.

## 5. Cross-cutting controlled vocabularies (method / technology / process / application / scale)

These are **not fields**; they are dimensions used by fields and topics. Initial vocabularies:

- **Methods (`MTH`, kind in parentheses):** CFD, CFD-DEM, DEM, LBM, DNS/LES (computational); molecular dynamics, Monte Carlo, GCMC, DFT, COSMO-RS, SAFT (computational/theoretical); RSM/DoE, ANOVA, PCA, PLS (analytical/statistical); PINN, CNN/Transformer, LSTM, GAN, KAN, XGBoost/RF, SHAP, surrogate models, active learning (data-driven); XPS, SEM/TEM, XRD, NMR, FTIR, TGA-FTIR, BET, rheometry, chromatography, adsorption isotherms, breakthrough tests, reactor experimentation (experimental); LCA, TEA, HAZOP, pinch analysis (analytical/engineering).
- **Technologies (`TEC`):** fluidized/spouted bed, microreactor, membrane module, packed column, agitated extractor, heat exchanger, electrolyser, fuel cell, redox-flow battery, photocatalytic reactor, microfluidic chip, 3D printer, adsorbent contactor, digital-twin platform.
- **Industrial processes (`PRC`):** steam reforming, hydrocracking, distillation, VSA/PSA, RO desalination, activated-sludge treatment, WAG injection, gasification, crystallization, injection moulding.
- **Applications (`APP`):** green hydrogen, CO₂ utilization, light olefins, water reuse, wastewater treatment, pharmaceutical manufacturing, energy storage, food packaging, soil remediation.
- **Scale:** molecular | pore | particle | equipment | plant | supply-chain | societal.

Vocabularies are versioned; additions require a canonical name, aliases, a definition and at least one source. Aliases (e.g., "ML"→machine-learning methods) are stored for search but never as separate entities.

## 6. Overlap and disambiguation rules

**Rule 1 — Primary home by object of study.** A membrane studied for separation performance belongs to `FLD-SE-05`; the same membrane studied as a new material belongs to `FLD-MA-03/05`; a membrane bioreactor belongs primarily to `FLD-EN-07` or `FLD-BI-01` depending on whether treatment or bioconversion is the object. Secondary tags record the other fields.

**Rule 2 — Method ≠ field.** Using CFD, ML or MD does not move a work into `DOM-EM`. Only work whose *objective is developing the method for chemical systems* enters `FLD-EM-01`/`FLD-EM-02`.

**Rule 3 — Application ≠ field.** A CO₂-capture project belongs to its scientific field (absorption `FLD-SE-02`, adsorption `FLD-SE-04`, membrane `FLD-SE-05`) and is tagged with the application `APP: CO₂ capture`; it is not automatically in `FLD-EN-05`.

**Rule 4 — Energy storage device vs energy system.** An electrolyser/fuel-cell material or device is `FLD-EN-01`; the plant/integrated energy system is `FLD-EN-02/03` or `FLD-PS-04`.

**Rule 5 — Petroleum context.** Porous-media flow in a reservoir is `FLD-PI-01`; fundamental transport in porous media is `FLD-TF-01`; molecular thermodynamics of hydrocarbons is `FLD-TF-03`.

**Rule 6 — Biological context.** Wastewater treatment with a biological core is `FLD-EN-07` with cross-link to `FLD-BI-01/02`; enzyme/biocatalyst development is `FLD-RE-04` / `FLD-BI-02`; drug delivery is `FLD-BI-05`.

**Overlap register:** every cross-listed field pair gets an entry with primary home, secondary tags, rule applied and an example. The register is audited in Phase 3 for inconsistent decisions.

## 7. Relation to the parent project's taxonomy (seed crosswalk)

The parent project's `phase3/02_Research_Area_Taxonomy.md` defines 16 faculty clusters (`C01`–`C16`) with **primary/secondary cluster membership and personalized relevance labels**. It is a *faculty-portfolio clustering*, not a discipline taxonomy: it mixes fields with methods (e.g., C03 AI/ML, C02 CFD) and carries "Core/Adjacent/Exploratory" labels relative to the owner's established direction. It is reused **only as a seed vocabulary and crosswalk**, never as the global structure.

| Parent cluster | New taxonomy seed mapping (fields / methods) | Treatment |
|---|---|---|
| C01 Process Systems, Optimization & Control | `FLD-PS-01..04`, `FLD-PS-07` | Field cluster; drop relevance labels |
| C02 Computational ChE, CFD & Multiphysics | `FLD-TF-01`, `FLD-RE-01/05`, methods CFD/DEM/LBM | Field + **methods**; methods must be stored as `MTH`, not fields |
| C03 AI, ML & Data-Driven Modeling | `FLD-EM-01`, `FLD-EM-05`, `FLD-PS-07`, methods ML | Method-heavy cluster; split field vs method carefully |
| C04 Electrochemical, Batteries & Hydrogen | `FLD-EN-01`, `FLD-EN-02` | Field cluster |
| C05 Catalysis, Reaction Engineering & Reactors | `FLD-RE-01..07`, `FLD-TF-04` | Field cluster |
| C06 Energy Systems & Renewable Energy | `FLD-EN-02/03/04`, `FLD-PS-04` | Field cluster |
| C07 Separations, Membranes & Adsorption | `FLD-SE-01..09` | Field cluster |
| C08 Environmental, Water & Wastewater | `FLD-EN-06/07/08` | Field cluster |
| C09 Nanotechnology & Advanced Materials | `FLD-MA-03..07` | Parent had zero primary members; still a valid global field |
| C10 Polymers, Petrochemicals & Materials | `FLD-MA-01/02/08`, `FLD-PI-05` | Field cluster |
| C11 Biotechnology & Biochemical | `FLD-BI-01..04`, `FLD-RE-04` | Field cluster |
| C12 Petroleum, Reservoir & Hydrocarbon | `FLD-PI-01..07` | Field cluster |
| C13 Process Design, Equipment & Industrial | `FLD-PS-01/05/06`, `FLD-PI-05` | Field cluster |
| C14 Food, Pharmaceutical & Biomedical | `FLD-BI-05/06/07` | Field cluster |
| C15 Thermodynamics, Molecular Simulation | `FLD-TF-03`, `FLD-EM-02`, methods MD/MC/DFT | Split field vs method |
| C16 Other Specialized | `FLD-PI-08`, unmapped cases | Retain as unresolved flag, not a field |

The crosswalk is many-to-many and is validated in Phase 2. Personalized columns (`Preliminary Relevance`, scores, `Priority Tier`) are blacklisted from import.

## 8. Coverage audit checklist (anti-omission)

Phase 1 must confirm that each of the following has a home field or an explicit reason for exclusion. This is the defence against fashion bias and against over-representing computationally fashionable topics:

- [ ] Distillation, absorption, extraction, crystallization, drying, filtration, mixing (established core)
- [ ] Heat exchanger design, refrigeration, cryogenics, industrial gas separation
- [ ] Particle technology, powder handling, fluidization, dust/safety
- [ ] Polymerization reactors, polymer processing, rubber/elastomers
- [ ] Petrochemicals, refining, heavy oil/upgrading, gas processing
- [ ] Fertilizers, bulk chemicals, cement, ceramics, minerals processing, pulp and paper
- [ ] Corrosion, fouling, materials durability — these are **topics/subfields with existing homes**, not missing fields: `FLD-MA-07` (protective coatings/adhesives), `FLD-SE-05` (membrane fouling), `FLD-PS-01`/`FLD-PS-06` (equipment and heat-exchanger design); process safety has its own field `FLD-PS-05`
- [ ] Nuclear chemical engineering / fuel-cycle processing — **Q2 boundary item**: no standalone field in taxonomy v1; reserved ID `FLD-PI-09` is a **conditional addition, not counted among the 67 v1 fields**, and is activated only if the owner confirms the adjacent-discipline boundary includes it. This is a pending scope decision, not an omission overlooked by the design.
- [ ] Food, pharmaceutical manufacturing, detergents/formulation, coatings
- [ ] Water/wastewater, air pollution, solid waste, remediation
- [ ] Foundational thermodynamics, transport, kinetics (all retained despite age)
- [ ] Emerging/interdisciplinary areas (AI, molecular simulation, microfluidics, flexible sensors, autonomy)

A field is not excluded because it is mature, industrial, traditional or low-publication-volume.

## 9. Versioning and change control

- Taxonomy v1 is frozen at Gate G1; later changes require a logged proposal with reason, affected IDs and re-mapping impact.
- Content documents declare `taxonomy_version` in front matter; stale versions are detected by the validation script.
- Aliases and merged fields keep their old IDs as aliases so existing links do not break.

## 10. What this document is not

It contains no scientific explanations, no literature review, no claim that a listed topic is important or active, and no ranking. Those conclusions are produced in Phase 1 from evidence, under `RESEARCH_METHODOLOGY.md`.
