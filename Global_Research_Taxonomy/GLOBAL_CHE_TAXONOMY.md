# Global Chemical Engineering Taxonomy — Phase 1 Final Record

**Taxonomy version:** 1.0  **Baseline date:** 2026-12-12  **Phase 1 record date:** 2026-12-12
**Status:** Frozen baseline for Phase 1. This document consolidates the structured records in `Data/taxonomy/` and the binding rules in `GLOBAL_CHE_TAXONOMY_DESIGN.md`; it introduces no new fields and renames nothing.

## 1. Baseline confirmation

- Domains: **9**; fields: **67**; indicative subfields: **301**.
- Stable IDs from the approved design are preserved exactly; no ID was reused, renamed or retired.
- Reserved but inactive: `FLD-PI-09` (nuclear fuel cycle). It is not counted among the 67 fields.
- Structured sources of truth: `Data/taxonomy/domains.json`, `fields.json`, `topics_*.json`, `version.json`; `Data/config/vocabularies.json`.

## 2. Domains and fields

### DOM-TF — Foundations and Transport Phenomena

| Field | Name | Design-level scope | Indicative subfields |
|---|---|---|---|
| `FLD-TF-01` | Fluid Mechanics and Multiphase Flow | Flow of single and multiphase systems; governing balances | SUB-TF-01-01, SUB-TF-01-02, SUB-TF-01-03, SUB-TF-01-04, SUB-TF-01-05, SUB-TF-01-06, SUB-TF-01-07 |
| `FLD-TF-02` | Heat and Mass Transfer | Transport rates, mechanisms and couplings | SUB-TF-02-01, SUB-TF-02-02, SUB-TF-02-03, SUB-TF-02-04, SUB-TF-02-05 |
| `FLD-TF-03` | Thermodynamics and Statistical Mechanics | Equilibrium, properties and molecular foundations | SUB-TF-03-01, SUB-TF-03-02, SUB-TF-03-03, SUB-TF-03-04, SUB-TF-03-05 |
| `FLD-TF-04` | Reaction Kinetics and Catalysis Fundamentals | Rate laws, mechanisms and catalytic principles | SUB-TF-04-01, SUB-TF-04-02, SUB-TF-04-03, SUB-TF-04-04 |
| `FLD-TF-05` | Rheology and Complex Fluids | Deformation/flow of non-Newtonian and structured fluids | SUB-TF-05-01, SUB-TF-05-02, SUB-TF-05-03, SUB-TF-05-04, SUB-TF-05-05 |
| `FLD-TF-06` | Particle and Powder Technology | Particulate solids behaviour and processing | SUB-TF-06-01, SUB-TF-06-02, SUB-TF-06-03, SUB-TF-06-04, SUB-TF-06-05, SUB-TF-06-06 |

### DOM-RE — Reaction Engineering and Catalysis

| Field | Name | Design-level scope | Indicative subfields |
|---|---|---|---|
| `FLD-RE-01` | Reactor Design and Analysis | Reactor types, non-ideal flow and selection | SUB-RE-01-01, SUB-RE-01-02, SUB-RE-01-03, SUB-RE-01-04, SUB-RE-01-05 |
| `FLD-RE-02` | Heterogeneous Catalysis and Catalytic Reactors | Solid catalysts in reacting systems | SUB-RE-02-01, SUB-RE-02-02, SUB-RE-02-03, SUB-RE-02-04 |
| `FLD-RE-03` | Photocatalysis, Electrocatalysis and Plasma Catalysis | Non-conventional activation of reactions | SUB-RE-03-01, SUB-RE-03-02, SUB-RE-03-03 |
| `FLD-RE-04` | Biocatalysis and Enzymatic Reaction Engineering | Enzymes/biocatalysts in reactors (cross-link DOM-BI) | SUB-RE-04-01, SUB-RE-04-02, SUB-RE-04-03, SUB-RE-04-04 |
| `FLD-RE-05` | Microreactors and Process Intensification | Small-scale and intensified reaction systems | SUB-RE-05-01, SUB-RE-05-02, SUB-RE-05-03, SUB-RE-05-04, SUB-RE-05-05 |
| `FLD-RE-06` | Polymerization Reaction Engineering | Reaction engineering of polymer production | SUB-RE-06-01, SUB-RE-06-02, SUB-RE-06-03, SUB-RE-06-04 |
| `FLD-RE-07` | Catalyst Materials, Synthesis and Deactivation | Catalyst design, preparation and lifetime | SUB-RE-07-01, SUB-RE-07-02, SUB-RE-07-03, SUB-RE-07-04, SUB-RE-07-05, SUB-RE-07-06 |

### DOM-SE — Separation Processes and Unit Operations

| Field | Name | Design-level scope | Indicative subfields |
|---|---|---|---|
| `FLD-SE-01` | Distillation | Vapour–liquid separation and columns | SUB-SE-01-01, SUB-SE-01-02, SUB-SE-01-03, SUB-SE-01-04, SUB-SE-01-05 |
| `FLD-SE-02` | Absorption and Gas Treating | Gas–liquid contacting and sweetening | SUB-SE-02-01, SUB-SE-02-02, SUB-SE-02-03, SUB-SE-02-04 |
| `FLD-SE-03` | Liquid–Liquid Extraction | Solvent-based separation | SUB-SE-03-01, SUB-SE-03-02, SUB-SE-03-03, SUB-SE-03-04 |
| `FLD-SE-04` | Adsorption and Swing Processes | Solid adsorbents and cyclic operation | SUB-SE-04-01, SUB-SE-04-02, SUB-SE-04-03, SUB-SE-04-04 |
| `FLD-SE-05` | Membrane Separations | Membrane materials, modules and processes | SUB-SE-05-01, SUB-SE-05-02, SUB-SE-05-03, SUB-SE-05-04, SUB-SE-05-05 |
| `FLD-SE-06` | Crystallization and Solid–Liquid Separation | Crystal formation and recovery | SUB-SE-06-01, SUB-SE-06-02, SUB-SE-06-03, SUB-SE-06-04, SUB-SE-06-05 |
| `FLD-SE-07` | Mechanical Separations, Filtration and Drying | Particulate/thermal solid–fluid separations | SUB-SE-07-01, SUB-SE-07-02, SUB-SE-07-03, SUB-SE-07-04, SUB-SE-07-05, SUB-SE-07-06 |
| `FLD-SE-08` | Mixing and Agitation | Homogenization and contacting | SUB-SE-08-01, SUB-SE-08-02, SUB-SE-08-03, SUB-SE-08-04, SUB-SE-08-05 |
| `FLD-SE-09` | Cryogenics and Industrial Gas Separation | Low-temperature and bulk gas processing | SUB-SE-09-01, SUB-SE-09-02, SUB-SE-09-03, SUB-SE-09-04, SUB-SE-09-05 |

### DOM-PS — Process Systems, Design and Control

| Field | Name | Design-level scope | Indicative subfields |
|---|---|---|---|
| `FLD-PS-01` | Process Synthesis and Design | Flowsheets, equipment selection and design | SUB-PS-01-01, SUB-PS-01-02, SUB-PS-01-03, SUB-PS-01-04 |
| `FLD-PS-02` | Process Modelling and Simulation | Steady-state/dynamic models and flowsheeting | SUB-PS-02-01, SUB-PS-02-02, SUB-PS-02-03, SUB-PS-02-04 |
| `FLD-PS-03` | Process Control and Dynamics | Regulation and dynamic operation | SUB-PS-03-01, SUB-PS-03-02, SUB-PS-03-03, SUB-PS-03-04, SUB-PS-03-05 |
| `FLD-PS-04` | Optimization and Multi-Agent Systems | Static/dynamic optimization and distributed systems | SUB-PS-04-01, SUB-PS-04-02, SUB-PS-04-03, SUB-PS-04-04, SUB-PS-04-05 |
| `FLD-PS-05` | Process Safety and Risk | Hazard identification and risk management | SUB-PS-05-01, SUB-PS-05-02, SUB-PS-05-03, SUB-PS-05-04 |
| `FLD-PS-06` | Process Integration and Intensification | Cross-unit efficiency and intensified equipment | SUB-PS-06-01, SUB-PS-06-02, SUB-PS-06-03, SUB-PS-06-04 |
| `FLD-PS-07` | Process Monitoring, Soft Sensing and Fault Diagnosis | Data-driven plant surveillance | SUB-PS-07-01, SUB-PS-07-02, SUB-PS-07-03, SUB-PS-07-04 |

### DOM-MA — Materials, Polymers and Product Engineering

| Field | Name | Design-level scope | Indicative subfields |
|---|---|---|---|
| `FLD-MA-01` | Polymer Science and Engineering | Synthesis, structure and properties | SUB-MA-01-01, SUB-MA-01-02, SUB-MA-01-03, SUB-MA-01-04 |
| `FLD-MA-02` | Polymer Processing and Composites | Shaping and reinforced systems | SUB-MA-02-01, SUB-MA-02-02, SUB-MA-02-03, SUB-MA-02-04 |
| `FLD-MA-03` | Nanomaterials and Nanotechnology | Nanoscale synthesis and application | SUB-MA-03-01, SUB-MA-03-02, SUB-MA-03-03, SUB-MA-03-04, SUB-MA-03-05 |
| `FLD-MA-04` | Porous and Framework Materials | Designed porosity and adsorption/catalysis support | SUB-MA-04-01, SUB-MA-04-02, SUB-MA-04-03, SUB-MA-04-04 |
| `FLD-MA-05` | Carbon and Two-Dimensional Materials | Graphitic and 2D layered materials | SUB-MA-05-01, SUB-MA-05-02, SUB-MA-05-03, SUB-MA-05-04 |
| `FLD-MA-06` | Functional Materials and Hydrogels | Responsive and soft functional systems | SUB-MA-06-01, SUB-MA-06-02, SUB-MA-06-03, SUB-MA-06-04 |
| `FLD-MA-07` | Coatings, Adhesives and Formulation | Surface/interface products | SUB-MA-07-01, SUB-MA-07-02, SUB-MA-07-03, SUB-MA-07-04, SUB-MA-07-05 |
| `FLD-MA-08` | Additive and Advanced Manufacturing | Layer-by-layer and novel fabrication | SUB-MA-08-01, SUB-MA-08-02, SUB-MA-08-03, SUB-MA-08-04 |

### DOM-BI — Biotechnology, Pharmaceutical and Biomedical Engineering

| Field | Name | Design-level scope | Indicative subfields |
|---|---|---|---|
| `FLD-BI-01` | Biochemical Engineering and Bioreactors | Biological process engineering | SUB-BI-01-01, SUB-BI-01-02, SUB-BI-01-03, SUB-BI-01-04 |
| `FLD-BI-02` | Fermentation and Enzyme Technology | Microbial/enzymatic production | SUB-BI-02-01, SUB-BI-02-02, SUB-BI-02-03, SUB-BI-02-04 |
| `FLD-BI-03` | Bioseparations and Downstream Processing | Recovery/purification of bioproducts | SUB-BI-03-01, SUB-BI-03-02, SUB-BI-03-03, SUB-BI-03-04 |
| `FLD-BI-04` | Systems, Metabolic and Synthetic Biology | Engineered biological systems | SUB-BI-04-01, SUB-BI-04-02, SUB-BI-04-03, SUB-BI-04-04 |
| `FLD-BI-05` | Pharmaceutical Engineering and Drug Delivery | Dosage forms and delivery systems | SUB-BI-05-01, SUB-BI-05-02, SUB-BI-05-03, SUB-BI-05-04, SUB-BI-05-05 |
| `FLD-BI-06` | Biomedical Engineering, Biomaterials and Tissue Engineering | Medical devices and regenerative systems | SUB-BI-06-01, SUB-BI-06-02, SUB-BI-06-03, SUB-BI-06-04, SUB-BI-06-05 |
| `FLD-BI-07` | Food Engineering | Food processing and product engineering | SUB-BI-07-01, SUB-BI-07-02, SUB-BI-07-03, SUB-BI-07-04, SUB-BI-07-05 |

### DOM-EN — Energy, Environment and Sustainability

| Field | Name | Design-level scope | Indicative subfields |
|---|---|---|---|
| `FLD-EN-01` | Electrochemical Energy Conversion and Storage | Electrochemical devices | SUB-EN-01-01, SUB-EN-01-02, SUB-EN-01-03, SUB-EN-01-04, SUB-EN-01-05 |
| `FLD-EN-02` | Hydrogen Technologies | H₂ production, storage and use | SUB-EN-02-01, SUB-EN-02-02, SUB-EN-02-03, SUB-EN-02-04, SUB-EN-02-05 |
| `FLD-EN-03` | Renewable Energy and Bioenergy | Solar/wind/biomass/geothermal conversion | SUB-EN-03-01, SUB-EN-03-02, SUB-EN-03-03, SUB-EN-03-04 |
| `FLD-EN-04` | Thermal Energy Storage and Integration | Heat storage and recovery | SUB-EN-04-01, SUB-EN-04-02, SUB-EN-04-03 |
| `FLD-EN-05` | Carbon Capture, Utilization and Storage | CO₂ management across chain | SUB-EN-05-01, SUB-EN-05-02, SUB-EN-05-03 |
| `FLD-EN-06` | Air Pollution Control | Gaseous and particulate emissions | SUB-EN-06-01, SUB-EN-06-02, SUB-EN-06-03, SUB-EN-06-04, SUB-EN-06-05 |
| `FLD-EN-07` | Water and Wastewater Engineering | Water treatment and reuse | SUB-EN-07-01, SUB-EN-07-02, SUB-EN-07-03, SUB-EN-07-04, SUB-EN-07-05 |
| `FLD-EN-08` | Solid Waste, Recycling and Circular Economy | Waste processing and material recovery | SUB-EN-08-01, SUB-EN-08-02, SUB-EN-08-03, SUB-EN-08-04 |
| `FLD-EN-09` | Sustainability, LCA and Green Chemistry | Assessment and sustainable design | SUB-EN-09-01, SUB-EN-09-02, SUB-EN-09-03, SUB-EN-09-04 |

### DOM-PI — Petroleum, Minerals and Heavy Process Industries

| Field | Name | Design-level scope | Indicative subfields |
|---|---|---|---|
| `FLD-PI-01` | Reservoir Engineering and Porous Media Flow | Subsurface flow and characterization | SUB-PI-01-01, SUB-PI-01-02, SUB-PI-01-03, SUB-PI-01-04, SUB-PI-01-05 |
| `FLD-PI-02` | Enhanced Oil Recovery and Improved Recovery | Recovery mechanisms and injection | SUB-PI-02-01, SUB-PI-02-02, SUB-PI-02-03, SUB-PI-02-04, SUB-PI-02-05 |
| `FLD-PI-03` | Petroleum Characterisation and Geochemistry | Composition and origin of hydrocarbons | SUB-PI-03-01, SUB-PI-03-02, SUB-PI-03-03, SUB-PI-03-04, SUB-PI-03-05 |
| `FLD-PI-04` | Drilling, Completion and Well Integrity | Wells and near-wellbore | SUB-PI-04-01, SUB-PI-04-02, SUB-PI-04-03, SUB-PI-04-04, SUB-PI-04-05 |
| `FLD-PI-05` | Refining, Petrochemicals and Gas Processing | Downstream conversion and processing | SUB-PI-05-01, SUB-PI-05-02, SUB-PI-05-03 |
| `FLD-PI-06` | Heavy Oil and Residue Upgrading | Converting low-value feeds | SUB-PI-06-01, SUB-PI-06-02, SUB-PI-06-03, SUB-PI-06-04 |
| `FLD-PI-07` | Hydrates, Unconventional Resources and Underground Storage | Non-conventional systems | SUB-PI-07-01, SUB-PI-07-02, SUB-PI-07-03 |
| `FLD-PI-08` | Minerals Processing and Bulk Chemicals | Extractive and bulk production | SUB-PI-08-01, SUB-PI-08-02, SUB-PI-08-03, SUB-PI-08-04, SUB-PI-08-05, SUB-PI-08-06 |

### DOM-EM — Emerging and Interdisciplinary Frontiers

| Field | Name | Design-level scope | Indicative subfields |
|---|---|---|---|
| `FLD-EM-01` | AI-Driven Chemical Engineering | Development of learning-based models/methods for chemical systems (object = the method) | SUB-EM-01-01, SUB-EM-01-02, SUB-EM-01-03, SUB-EM-01-04, SUB-EM-01-05 |
| `FLD-EM-02` | Molecular and Multiscale Simulation Engineering | Molecular/statistical modelling as an object of study | SUB-EM-02-01, SUB-EM-02-02, SUB-EM-02-03, SUB-EM-02-04, SUB-EM-02-05 |
| `FLD-EM-03` | Microfluidics and Lab-on-Chip | Miniaturized fluidic systems and analysis | SUB-EM-03-01, SUB-EM-03-02, SUB-EM-03-03, SUB-EM-03-04 |
| `FLD-EM-04` | Flexible, Wearable and Printed Sensors/Electronics | Chemical/physical sensing in flexible formats | SUB-EM-04-01, SUB-EM-04-02, SUB-EM-04-03, SUB-EM-04-04 |
| `FLD-EM-05` | Materials Informatics and Data-Driven Discovery | Data-driven materials/process discovery | SUB-EM-05-01, SUB-EM-05-02, SUB-EM-05-03, SUB-EM-05-04 |
| `FLD-EM-06` | Autonomous Laboratories and Digital Twins | Self-steering experimentation and plant twins | SUB-EM-06-01, SUB-EM-06-02, SUB-EM-06-03, SUB-EM-06-04 |

## 3. Controlled cross-cutting vocabularies (not fields)

**Methods (`MTH`) (34):** MTH-001 CFD; MTH-002 CFD-DEM; MTH-003 DEM; MTH-004 LBM; MTH-005 DNS/LES; MTH-006 RSM/DoE; MTH-007 ANOVA; MTH-008 PCA; MTH-009 PLS; MTH-010 PINN; MTH-011 CNN/Transformer; MTH-012 LSTM; MTH-013 GAN; MTH-014 KAN; MTH-015 XGBoost/RF; MTH-016 SHAP; MTH-017 surrogate models; MTH-018 active learning; MTH-019 XPS; MTH-020 SEM/TEM; MTH-021 XRD; MTH-022 NMR; MTH-023 FTIR; MTH-024 TGA-FTIR; MTH-025 BET; MTH-026 rheometry; MTH-027 chromatography; MTH-028 adsorption isotherms; MTH-029 breakthrough tests; MTH-030 reactor experimentation; MTH-031 LCA; MTH-032 TEA; MTH-033 HAZOP; MTH-034 pinch analysis

**Technologies (`TEC`) (14):** TEC-001 fluidized/spouted bed; TEC-002 microreactor; TEC-003 membrane module; TEC-004 packed column; TEC-005 agitated extractor; TEC-006 heat exchanger; TEC-007 electrolyser; TEC-008 fuel cell; TEC-009 redox-flow battery; TEC-010 photocatalytic reactor; TEC-011 microfluidic chip; TEC-012 3D printer; TEC-013 adsorbent contactor; TEC-014 digital-twin platform.

**Industrial processes (`PRC`) (10):** PRC-001 steam reforming; PRC-002 hydrocracking; PRC-003 distillation; PRC-004 VSA/PSA; PRC-005 RO desalination; PRC-006 activated-sludge treatment; PRC-007 WAG injection; PRC-008 gasification; PRC-009 crystallization; PRC-010 injection moulding.

**Applications (`APP`) (9):** APP-001 green hydrogen; APP-002 CO₂ utilization; APP-003 light olefins; APP-004 water reuse; APP-005 wastewater treatment; APP-006 pharmaceutical manufacturing; APP-007 energy storage; APP-008 food packaging; APP-009 soil remediation.

**Scaling levels (7):** molecular; pore; particle; equipment; plant; supply-chain; societal

> A method, technology, process or application used by a field is not thereby a field. Only work whose object of study is the development of a method for chemical systems enters `FLD-EM-01`/`FLD-EM-02`.

## 4. Entity dimensions and identifier scheme

| Dimension | Prefix | Role |
|---|---|---|
| Domain | DOM-xx | broad area |
| Field | FLD-xxx | main content unit |
| Subfield | SUB-xxxx | internal structure |
| Research topic | TOP-xxxx | specific active problem area |
| Research question | QST-xxxx | precise unanswered question |
| Method | MTH-xxxx | how it is studied |
| Technology | TEC-xxxx | engineered artefact |
| Industrial process | PRC-xxxx | plant-scale operation |
| Application | APP-xxxx | where value is created |
| Source | SRC-xxxx | evidence metadata |
| Claim | CLM-xxxxx | claim-level evidence link |
| Relation | — | typed edge between entities |

## 5. Overlap and disambiguation rules (binding)

1. Primary home is determined by object of study, not by vocabulary or technique.
2. A method used by a field is an `MTH` relation, not a reason to reclassify the field into `DOM-EM`.
3. An application is an `APP` tag; a CO2-capture project stays in its scientific field (SE-02/04/05).
4. An electrolyser/fuel-cell device is `FLD-EN-01`; the integrated plant/system is `FLD-EN-02/03` or `FLD-PS-04`.
5. Porous-media flow: reservoir context `FLD-PI-01`; fundamental transport `FLD-TF-01`; hydrocarbon molecular thermodynamics `FLD-TF-03`.
6. Biological context: wastewater with biological core `FLD-EN-07`; enzyme/biocatalyst development `FLD-RE-04`/`FLD-BI-02`; drug delivery `FLD-BI-05`.

## 6. Q2 disciplinary boundary — resolved

Adjacent disciplines included only where chemical engineering is central. Nuclear chemical-processing topics are placed inside existing fields (separation/purification FLD-SE-02/04/05, waste treatment FLD-EN-07/08, bulk/minerals FLD-PI-08); no standalone nuclear field activated.

Adjacent disciplines (advanced materials, bioprocess engineering, energy systems, environmental treatment, chemical processing in nuclear fuel cycles) are included only where chemical engineering is central and substantive. Nuclear engineering as a whole is not an independent domain.

## 7. Coverage audit and change control

- Anti-omission checklist and field homes: `Global_Research_Taxonomy/COVERAGE_BASELINE.md`.
- Per-field coverage and status: `Global_Research_Taxonomy/PHASE1_PROGRESS.md`.
- Terminology/vocabulary additions are logged with canonical name, aliases and a source in `Data/config/vocabularies.json`.
- Taxonomy v1 changes after freeze require a logged proposal with reason, affected IDs and re-mapping impact. No such changes were made in Phase 1.

