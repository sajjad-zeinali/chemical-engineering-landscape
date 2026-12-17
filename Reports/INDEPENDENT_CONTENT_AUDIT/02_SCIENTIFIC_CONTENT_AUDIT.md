# 02 — Scientific Content Audit: All 67 Field Documents

**Scope:** every Markdown field document in `Global_Research_Taxonomy/fields/` (67 documents, nine domains).
**Method:** independent reading of each document's scope, scientific foundations (equations, variables, assumptions, boundary conditions), technologies/applications, quantitative statements, open questions, evidence-gap markers and `status` frontmatter. Equations were checked for dimensional consistency and physical correctness from chemical-engineering first principles; material numerical statements were checked against their registered source records and, for high-priority items, against the accessible source text.
**Critical stance:** prior validation reports and `status: COMPLETE` frontmatter were treated as *claims to audit*, not as authority.
**Verification depth:** scientific-core review of 67/67 documents; targeted full-text verification of 9 flagged quantitative statements; **not** a line-by-line proof of every sentence and **not** full-text verification of every cited source.

Status key: `PASS`, `PASS_WITH_QUALIFICATIONS`, `NEEDS_CORRECTION`, `INCOMPLETE`, `BLOCKED`.

---

## 1. Overall scientific assessment

**The foundational science is largely correct.** Across all 67 documents the governing equations, variable definitions, units and stated assumptions are technically sound in the great majority of cases. The audit did **not** find systemic fabrication of equations or invented physical laws. The characteristic failure mode is different and more subtle: **a correct equation or literature number is presented with insufficient conditions, at the wrong maturity level, or with a source whose bibliographic record is weaker than the confidence label implies.**

Summary of findings:

| Finding class | Count | Severity |
|---|---:|---|
| Confirmed technical equation error | 1 (`FLD-EN-06`) | Category A |
| Confirmed textual corruption | 1 (`FLD-MA-02`) | Category A (minor) |
| Confirmed broken LaTeX rendering | 1 (`FLD-PS-03`) | Category A (minor) |
| Cross-field numerical inconsistency requiring qualification | 1 (`FLD-SE-05` ↔ `FLD-EN-07`) | Category B |
| Statements losing a source's time/scope qualifier | 2 (`FLD-BI-05`, `FLD-EN-02`) | Category B |
| Literature numbers whose source metadata is defective | 1 (`FLD-RE-04` via `SRC-RE0023`) | Category A (source) / B (claim) |
| Maturity/commercial-status overreach risks | 4 (`FLD-RE-03`, `FLD-RE-05`, `FLD-SE-09`, `FLD-PI-06`) | Category B |
| Field status `COMPLETE` with acknowledged gaps (qualification, not automatic error) | 12 | Category B |
| Scientifically sound with no material exception found | remainder | PASS |

---

## 2. Per-domain assessment

### DOM-TF — Foundations and Transport Phenomena (6 fields)

All six fields are legitimately chemical-engineering core. Equation sets are correct and assumptions are explicitly stated — a notable strength.

| Field | Status | Audit finding |
|---|---|---|
| `FLD-TF-01` Fluid Mechanics and Multiphase Flow | `PASS` | Continuity, Navier–Stokes (constant-μ/incompressible form with assumptions stated), Reynolds number, Stokes/Newton drag, Darcy law and multiphase coupling mechanisms are correct. Drag coefficient form uses projected area as written. Scope boundaries (reactor hydrodynamics → RE, reservoir flow → PI, cyclone separators → SE) are correctly maintained. |
| `FLD-TF-02` Heat and Mass Transfer | `PASS` | Fourier, Newton cooling, Stefan–Boltzmann and Fick forms are dimensionally consistent (`q` denotes flux; h in W m⁻² K⁻¹; σ in W m⁻² K⁻⁴). Chilton–Colburn analogy conditions and Stefan-flow caveats are correctly stated. Radiation view-factor assumption is explicit. |
| `FLD-TF-03` Thermodynamics and Statistical Mechanics | `PASS` | Fundamental relation, Gibbs differential, fugacity phase-equilibrium criterion, Peng–Robinson-type cubic EOS denominator `v²+2bv−b²`, canonical partition function/A = −kT ln Q, and SAFT-style residual Helmholtz decomposition are correct. Scope (thermo foundations vs process thermodynamics in PS) preserved. |
| `FLD-TF-04` Reaction Kinetics and Catalysis Fundamentals | `PASS` | Power-law/Arrhenius, CSTR mole balance, Langmuir–Hinshelwood coverage, effectiveness factor with Thiele modulus `φ = Lₚ√(k/Dₑ)`, and BEP relation are correct. This is a foundations field; reactor design proper is correctly housed in RE-01. |
| `FLD-TF-05` Rheology and Complex Fluids | `PASS_WITH_QUALIFICATIONS` | Power-law/Bingham/Maxwell models and reptation scalings (`τ_rep ∼ N³`, `a ∼ Nₑ^½b`) are correct. The 1 wt% Carbopol numerical set (`G = 420 Pa`, `τ_y = 92 Pa`, `K = 57 Pa·s^m`, `m = 0.38`, negative `N₂`) derives from a single 2024 study and is presented as a specific protocol-dependent result — acceptable, but must not be read as a material constant. |
| `FLD-TF-06` Particle and Powder Technology | `PASS` | Terminal-velocity force balance and bed-pressure-drop-at-fluidization form are correct; Geldart-group usage is appropriate. Minor cosmetic artefact (`/1` in the pressure-gradient expression) has no dimensional effect. |

### DOM-RE — Reaction Engineering and Catalysis (7 fields)

| Field | Status | Audit finding |
|---|---|---|
| `FLD-RE-01` Reactor Design and Analysis | `PASS_WITH_QUALIFICATIONS` | Mole balances and RTD concepts are correct. The worked RTD case (τ = 270.3 s, mean 274.06 s, 17.8% exiting within 30.8 s) is explicitly laboratory-scale; correctly not presented as plant data. |
| `FLD-RE-02` Heterogeneous Catalysis and Catalytic Reactors | `PASS_WITH_QUALIFICATIONS` | Ergun equation and the self-consistent Reynolds/friction-factor definitions are correct. Validity window (ε ≈ 0.38–0.47, 10–30% underprediction for non-spherical particles) is review-cited. The illustrative packed-bed case (X ≈ 0.939 vs 0.928 at 1000 kg catalyst, p ≈ 0.86) is labelled illustrative. **Qualification needed:** the "global catalyst market USD 34.1 bn (2019) / UK USD 433 m" figures come from a commissioned Innovate UK/KTN market study and must be labelled market-study estimates, not independent scientific measurements. |
| `FLD-RE-03` Photocatalysis, Electrocatalysis and Plasma Catalysis | `NEEDS_CORRECTION` (qualification) | Thermodynamics are correct: ΔG ≈ +237 kJ mol⁻¹ for water splitting, 1.23 V/1.23 eV theoretical minimum, Fujishima–Honda λ < 415 nm ≈ 3.0 eV. **Problem:** the "conversions above thermal equilibrium" claim (25.5% vs 22% at 400 °C for Au/CeO₂; 70% conversion/96% CH₄ yield at ~150 °C vs >350 °C thermally) is drawn from an optimistic review and is stated as an established result. The field does register a counter-source on plasma synergy, but the field narrative does not carry that qualification into the numerical statement. This is a Category B overreach: it must be attributed to the review and qualified as system-specific and contested. The USD 102 m⁻² cost is a *target*, not a demonstrated cost (claim notes say so; field prose should repeat it). |
| `FLD-RE-04` Biocatalysis and Enzymatic Reaction Engineering | `NEEDS_CORRECTION` (source metadata) | NAD⁺ ≈ 663 g mol⁻¹ and the BASF immobilised-CALB example (ee > 99%, < 60 °C) are sound. The "2.5 kg Lipozyme RM IM converts one tonne of crude oil in 60 min at 50 °C" statement was checked against full text and **is supported** by the 2019 RSC review. **Defect:** the registered source `SRC-RE0023` carries `DOI_NOT_AVAILABLE` and `NOT_STATED_IN_RETRIEVED_PAGE` although the paper's DOI is `10.1039/C9RE00301K` and authors are Abdelraheem, Busch, Hanefeld & Tonin. Correct the source record; retain the claim as `VERIFIED_WITH_QUALIFICATIONS` (review-cited, original ref. 88 not independently checked). |
| `FLD-RE-05` Microreactors and Process Intensification | `PASS_WITH_QUALIFICATIONS` | Status `PARTIAL` is appropriate and honestly justified. Dimensions, surface-to-volume ratio (up to 10⁵ m² m⁻³), Re 100–500 and the 9.3 kg day⁻¹ [BMIM]Br example are source-reported; the field explicitly says the last is a published continuous example, **not** confirmed commercial capacity. Good practice. |
| `FLD-RE-06` Polymerization Reaction Engineering | `PASS` | Chain/step distinction, PRE objectives, compartmentalisation variables, moment methods and population balances are correct; polymer properties cross-referenced rather than duplicated. |
| `FLD-RE-07` Catalyst Materials, Synthesis and Deactivation | `PASS_WITH_QUALIFICATIONS` | Bartholomew's six deactivation classes are correct. TGA temperature bands, coke combustion 640–750 °C and Cu crystallite growth 8.5 → 15 nm are review-cited and labelled as such; no deactivation kinetic constants asserted. Correctly unmapped to faculty (see deliverable 05). |

### DOM-SE — Separation Processes and Unit Operations (9 fields)

| Field | Status | Audit finding |
|---|---|---|
| `FLD-SE-01` Distillation | `PASS` | McCabe–Thiele operating lines and Rayleigh batch relation are correct. Historical dates are explicitly flagged as resting on one restricted lead and labelled context — appropriate. |
| `FLD-SE-02` Absorption and Gas Treating | `PASS_WITH_QUALIFICATIONS` | 0.5 mol CO₂/mol amine carbamate limit is correct. TCM pilot figures (30 wt% MEA, 18 m packing, 3.67 GJ t⁻¹ at 86–89%, ~2 ppm emissions) are correctly labelled **pilot**, and the PZ/AMP 22%/15% avoidance-cost figures are attributed to an assessment, not asserted as plant results. |
| `FLD-SE-03` Liquid–Liquid Extraction | `PASS` | Distribution coefficient and selectivity logic are correct; a source unit inconsistency is preserved as `UNCERTAIN` rather than silently corrected — good practice. |
| `FLD-SE-04` Adsorption and Swing Processes | `PASS` | Langmuir isotherm and packed-column mass balance are correct. The petrochemical PSA case (≈800,000 t yr⁻¹, 73.9% CO₂ feed, 96% recovery, 98% purity, ≈56 kWh t⁻¹) is a peer-reviewed case analysis; correctly not generalised. |
| `FLD-SE-05` Membrane Separations | `NEEDS_CORRECTION` (qualification) | Solution–diffusion `Jᵢ = PᵢΔpᵢ/δ`, `Pᵢ = DᵢSᵢ` is correct. **Cross-field inconsistency:** this field states "modern seawater RO near 1.8 kWh m⁻³", while `FLD-EN-07` states 2.5–4.0 kWh m⁻³ for the membrane step and 3.5–4.5 kWh m⁻³ for real plants (with the 1.07 kWh m⁻³ thermodynamic floor). Both are sourced, but the definitions/system boundaries are not reconciled. The field must state the basis of 1.8 kWh m⁻³ (membrane-only, ideal salinity/recovery, review-level) or the knowledge base presents two different numbers for the same nominal quantity. |
| `FLD-SE-06` Crystallization and Solid–Liquid Separation | `PASS` | Nucleation kinetics and population balance are correct; paracetamol/solvent-specific figures are labelled as such; no full-scale CSD dataset is asserted. |
| `FLD-SE-07` Mechanical Separations, Filtration and Drying | `PASS` | Status `PARTIAL` appropriate. Cake-filtration equation `dV/dt = AΔP/[μ(αcV/A + Rₘ)]` and Stokes settling velocity are dimensionally correct. Cross-flow numbers are labelled semi-pilot. |
| `FLD-SE-08` Mixing and Agitation | `PASS` | Power number `Nₚ = P/(ρN³d⁵)`, impeller Reynolds number, torque relation, laminar/turbulent scaling and Froude number are correct; published exponent disagreement is preserved rather than averaged. |
| `FLD-SE-09` Cryogenics and Industrial Gas Separation | `PASS_WITH_QUALIFICATIONS` | Cryogenic principles, Joule–Thomson/turbo-expander cycles and the argon-related purity penalty above ~97 mol% O₂ are correct. Energy figures are carefully tiered: 250 kWh t⁻¹ O₂ as independent benchmark, 0.53 kWh Nm⁻³ single-column as **simulation**, 0.364 kWh Nm⁻³ / 65,000 Nm³ h⁻¹ as **INDUSTRY_CLAIMED**. Arithmetic check passed: 0.364 kWh Nm⁻³ ≈ 255 kWh t⁻¹ O₂. This is an exemplar of correct maturity labelling. |

### DOM-PS — Process Systems, Design and Control (7 fields)

| Field | Status | Audit finding |
|---|---|---|
| `FLD-PS-01` Process Synthesis and Design | `PASS` | Component/energy balances, TAC objective, MINLP formulation and pinch targets are correct. |
| `FLD-PS-02` Process Modelling and Simulation | `PASS_WITH_QUALIFICATIONS` | DAE system, tearing, sparse Newton and weighted least-squares formulations are correct. Vendor-derived digital-twin capability statements are labelled `INDUSTRY_CLAIMED`; no independent pilot is asserted. Appropriate. |
| `FLD-PS-03` Process Control and Dynamics | `NEEDS_CORRECTION` (rendering) | PID, MPC objective/constraints and Kalman filter equations are correct. **Defect:** the MPC objective contains mismatched TeX delimiters (`\bigl\| … \right\|_R^2` and a line break inside `$$`), which will fail to render in MathJax/KaTeX. Cosmetic but a genuine content defect; correct to `\bigl\| … \bigr\|`. |
| `FLD-PS-04` Optimization and Multi-Agent Systems | `PASS` | NLP/MINLP, KKT conditions, scheduling inventory balance, Bellman optimality and consensus gradient step are correct. |
| `FLD-PS-05` Process Safety and Risk | `PASS` | LOPA frequency product, choked/incompressible release form `ṁ = C_d A√(2ρΔP)`, Gaussian plume with reflection and HAZOP guide-word chain are correct. |
| `FLD-PS-06` Process Integration and Intensification | `PASS` | Pinch targets, `A_total = ΣQ/(UΔT_lm)` and reactive-distillation Le Chatelier logic are correct. Modularization explicitly retained as `ASSUMPTION` — good. |
| `FLD-PS-07` Process Monitoring, Soft Sensing and Fault Diagnosis | `PASS` | PCA `T²`/SPE, Kalman update and SHAP decomposition are correct; author-reported numerical results are labelled as not independently reproduced. |

### DOM-MA — Materials, Polymers and Product Engineering (8 fields)

| Field | Status | Audit finding |
|---|---|---|
| `FLD-MA-01` Polymer Science and Engineering | `PASS` | Carothers `X̄ₙ = 1/(1−p)`, most-probable distribution, `Đ = 1+p`, Mayo–Lewis copolymer equation, ATRP `DPₙ = Δ[M]/[RX]₀` and Flory–Huggins free energy are all correct. |
| `FLD-MA-02` Polymer Processing and Composites | `NEEDS_CORRECTION` (textual) | Power-law shear thinning statement is correct. **Defect:** corrupted sentence in section B: "a fully or partially filled screw channel, wall slip often neglected, and a melts In This field the power law …". This is a generation artefact and must be repaired. |
| `FLD-MA-03` Nanomaterials and Nanotechnology | `PASS` | 1–100 nm scope definition, nanozyme Michaelis–Menten form and environmental-risk framing are correct; general colloidal synthesis routes explicitly marked `NO_CITABLE_DATA_FOUND`. |
| `FLD-MA-04` Porous and Framework Materials | `PASS` | BET isotherm and its linearisation are correct. MOF-5 `Zn₄O(BDC)₃`, ~300 °C stability, 61% porosity and BET 2320 m² g⁻¹ (Langmuir 2900 m² g⁻¹) match the foundational report. |
| `FLD-MA-05` Carbon and Two-Dimensional Materials | `PASS` | Hall carrier density ~10¹³ cm⁻² and mobility ~10⁴ cm² V⁻¹ s⁻¹, Hummers oxidation, MAX-phase A-layer etching to MXenes and the LDH general formula are correct. The unresolved layer-charge/spacing trend is retained as an open question — good. |
| `FLD-MA-06` Functional Materials and Hydrogels | `PASS` | Flory–Rehner osmotic terms, Henderson–Hasselbalch, phase-separation curvature criterion and triboelectric-nanogenerator voltage expression are correct. PNIPAM LCST ~32 °C and the 230 V/15.5 µA cm⁻²/128 mW cm⁻³ device figures are explicitly device-specific. |
| `FLD-MA-07` Coatings, Adhesives and Formulation | `PASS` | Labyrinth permeability model, mixed-potential condition, Herschel–Bulkley form and Dupré work of adhesion are correct. |
| `FLD-MA-08` Additive and Advanced Manufacturing | `PASS` | Volumetric energy density, thermal-stress scaling, strain-rate estimate, MOSFET linear-region mobility extraction and pipe wall shear stress `τ_w = 4μQ/(πR³)` are correct. No invented SLS window; `NO_CITABLE_DATA_FOUND` retained. |

### DOM-BI — Biotechnology, Pharmaceutical and Biomedical Engineering (7 fields)

| Field | Status | Audit finding |
|---|---|---|
| `FLD-BI-01` Biochemical Engineering and Bioreactors | `PASS_WITH_QUALIFICATIONS` | OTR, Monod and Luedeking–Piret forms are correct. Numerical ranges (OUR 0.05–1.5 mmol L⁻¹ h⁻¹, kLa 0.25–7 h⁻¹, 40–90 m³ vessels, 32.4 ± 4.4 Pa CHO stress limit) are source-reported and the field explicitly warns they are cell-line/flow-regime specific. Good. |
| `FLD-BI-02` Fermentation and Enzyme Technology | `PASS` | Michaelis–Menten correct; boundary with `FLD-RE-04` correctly stated. |
| `FLD-BI-03` Bioseparations and Downstream Processing | `PASS` | `K = C_s/C_m` and `k′ = (t_R−t₀)/t₀` correct. HCP LRV/productivity figures are explicitly step-specific; no single universal number asserted. |
| `FLD-BI-04` Systems, Metabolic and Synthetic Biology | `PASS` | `Sv = 0`, FBA and FVA formulations are correct. The 110.4 g L⁻¹ / 0.42 g g⁻¹ / 2.30 g L⁻¹ h⁻¹ 1,3-propanediol result corresponds to a real 2022 *Metabolic Engineering* paper (DOI verified via CrossRef and author/journal/year matched). Full text not accessed; abstract-level verification. |
| `FLD-BI-05` Pharmaceutical Engineering and Drug Delivery | `NEEDS_CORRECTION` (qualification) | Higuchi planar-matrix equation and PEGylation/clearance mechanisms are correct. **Problem:** field prose says "a recent nanoscience review reports 13 approved liposome/lipid-based therapeutics". The underlying claim (`CLM-BI00183`) correctly says "**at the time of publication**" (2021); the field dropped that qualifier. By 2026 the count is no longer current. Restore the time qualifier or state the count as historical. |
| `FLD-BI-06` Biomedical Engineering, Biomaterials and Tissue Engineering | `PASS` | `D_eff = D·ε/τ` correct; ISO 10993-1:2023 framing appropriate. Scope overlaps with biomaterials are cross-referenced. |
| `FLD-BI-07` Food Engineering | `PASS` | Status `PARTIAL` appropriate; decimal-reduction kinetics correct; foundational references deliberately retained regardless of age. |

### DOM-EN — Energy, Environment and Sustainability (9 fields)

| Field | Status | Audit finding |
|---|---|---|
| `FLD-EN-01` Electrochemical Energy Conversion and Storage | `PASS` | Butler–Volmer, Nernst and flow-battery capacity expressions are correct; no unsupported durability/cost numbers asserted. |
| `FLD-EN-02` Hydrogen Technologies | `NEEDS_CORRECTION` (qualification) | SMR/WGS reactions, `E_rev = ΔG/nF`, thermoneutral voltage, van't Hoff and LCOH structure are correct. Hydrogen safety numbers (4–75 vol%, ~0.02 mJ) are correct. **Problems:** (1) the USD 0.65–1.15 kg⁻¹ figure and "green hydrogen as traded commodity" are explicitly agency scenarios but the field's summary wording can be read as a forecast — keep the scenario label adjacent to the number. (2) Source `SRC-EN0052` is a live web page with no publication year; the registry assigns year = 2026 (access year). That must be marked as an access-year surrogate, not a publication year. |
| `FLD-EN-03` Renewable Energy and Bioenergy | `PASS` | Kinetic/LCOE/productivity definitions correct; IRENA statistics attributed and methodology warnings (do not compare across inconsistent databases) preserved. |
| `FLD-EN-04` Thermal Energy Storage and Integration | `PASS` | Sensible/latent/thermochemical storage expressions and van't Hoff relation correct; solar salt 60/40 NaNO₃/KNO₃ and 290–565 °C window correct. |
| `FLD-EN-05` Carbon Capture, Utilization and Storage | `PASS` | Amine–CO₂ chemistry, loading definition, methanol synthesis and >800 m supercritical-injection reasoning are correct; a genuine IEA capture-capacity disagreement is preserved rather than silently resolved. |
| `FLD-EN-06` Air Pollution Control | `NEEDS_CORRECTION` | SCR stoichiometries and removal-efficiency definition are correct. **Confirmed equation error:** `ΔP = μ u (Rₘ + R_c)/A` is dimensionally inconsistent. With `u` the superficial velocity (Q/A) and `Rₘ`, `R_c` in m⁻¹ (as implied by `R_c ∝ α_c M_c/A`), the correct cake-filtration form is `ΔP = μ u (Rₘ + R_c)`; the extra `/A` yields Pa m⁻² instead of Pa. The registered source is an EPA fact sheet that describes mechanisms, not this equation, so the error is document-level, not a source transcription. Correct the equation and re-check downstream prose. |
| `FLD-EN-07` Water and Wastewater Engineering | `PASS_WITH_QUALIFICATIONS` | Monod/substrate-utilisation, membrane flux and AOP radical chemistry correct. SWRO figures (1.07 kWh m⁻³ thermodynamic floor at 35 g L⁻¹/50% recovery; 2.5–4.0 membrane-step; 3.5–4.5 real plant) are internally coherent and correctly scoped; the cross-field conflict is with `FLD-SE-05` (see above). Electrocoagulation 4.43–75.71 kWh kg⁻¹ is explicitly laboratory. |
| `FLD-EN-08` Solid Waste, Recycling and Circular Economy | `PASS` | Status `PARTIAL` appropriate. Recycling-rate definition and the denominator inconsistency are handled explicitly; UNEP 2.1 → 3.8 Gt and USD 252/361 bn figures are attributed to the correct institutional reports. |
| `FLD-EN-09` Sustainability, LCA and Green Chemistry | `PASS` | Impact-index summation, atom economy and functional-unit dependency are correct; DES extraction values are source-specific and labelled; institutional USD 108.5 bn yr⁻¹ figure attributed. |

### DOM-PI — Petroleum, Minerals and Heavy Process Industries (8 fields)

| Field | Status | Audit finding |
|---|---|---|
| `FLD-PI-01` Reservoir Engineering and Porous Media Flow | `PASS` | Darcy law, gravity term, multiphase extension, phase conservation and regularised history-matching objective are correct. Correct distinction from `FLD-TF-01` (fundamental porous-media transport stays in TF). |
| `FLD-PI-02` Enhanced Oil Recovery and Improved Recovery | `PASS` | Mobility-ratio definition correct; the 5–20% OOIP increment is explicitly source-reported, not universal. Wettability/low-salinity mechanisms correctly presented as debated. |
| `FLD-PI-03` Petroleum Characterisation and Geochemistry | `PASS` | First-order thermal-decomposition form correct; island/archipelago and Ro/biomarker disagreements preserved as open scientific questions rather than fabricated consensus. |
| `FLD-PI-04` Drilling, Completion and Well Integrity | `PASS` | Hydrostatic pressure, Bingham rheology and radial Darcy flow correct; the 6–19% clay and 40,000–45,000 mg L⁻¹ values explicitly flagged as one formation's measurements. |
| `FLD-PI-05` Refining, Petrochemicals and Gas Processing | `PASS_WITH_QUALIFICATIONS` | Relative volatility and amine–H₂S chemistry correct; 3.3 GJ t⁻¹ regeneration duty and product specs are textbook/review values. Catalytic reforming correctly marked `NO_CITABLE_DATA_FOUND` rather than given invented operating data. |
| `FLD-PI-06` Heavy Oil and Residue Upgrading | `PASS_WITH_QUALIFICATIONS` | First-order conversion expression correct. The ≈80% conversion / 5% coke / 98% HDS / 73% asphaltene-reduction and <0.8 wt% coke results are explicitly system-specific batch/slurry experimental values. Commercial process names are labelled reviewed/licensed names, not rankings. |
| `FLD-PI-07` Hydrates, Unconventional Resources and Underground Storage | `PASS_WITH_QUALIFICATIONS` | Field tests distinguished from commercial production; recovery and adsorbed-gas ranges labelled source-reported. **Qualification needed:** `k_app = k∞(1 + b/p)` is presented without derivation or stated validity regime; it is not a standard universal apparent-permeability form. Verify against the cited source or mark as source-specific. |
| `FLD-PI-08` Minerals Processing and Bulk Chemicals | `PASS` | Solvent-extraction distribution ratio/recovery, Haber–Bosch and contact-process chemistry correct; raw-material/energy figures plausible and attributed. The 1995 US sulfuric-acid end-use snapshot is correctly labelled dated, and the Haber–Bosch condition disagreement is preserved. Nuclear fuel-cycle processing remains a cross-referenced chemical-processing topic — scope-compliant. |

### DOM-EM — Emerging and Interdisciplinary Frontiers (6 fields)

| Field | Status | Audit finding |
|---|---|---|
| `FLD-EM-01` AI-Driven Chemical Engineering | `PASS` | Supervised-learning objective, PINN residual and composite loss, and hybrid grey-box form are correct. Commercial-status statements explicitly qualified as review-reported. |
| `FLD-EM-02` Molecular and Multiscale Simulation Engineering | `PASS` | Canonical ensemble, MD Newton equations, Metropolis acceptance, Kohn–Sham DFT, SAFT and COSMO-RS forms, and coarse-graining mapping are correct. Boundaries vs application fields are clearly stated. |
| `FLD-EM-03` Microfluidics and Lab-on-Chip | `PASS` | Reynolds, Péclet and Poiseuille expressions correct; the L² diffusion-time argument is correctly used to justify faster assays. Organ-on-chip replacement of animal testing remains an open question. |
| `FLD-EM-04` Flexible, Wearable and Printed Sensors/Electronics | `PASS` | Plate bending stiffness, gauge factor, triboelectric charge/voltage and Ohnesorge number correct and dimensionally consistent. |
| `FLD-EM-05` Materials Informatics and Data-Driven Discovery | `PASS` | Feature-map regression and expected-improvement definition correct. Unmapped to faculty — appropriate if no demonstrated research link exists. |
| `FLD-EM-06` Autonomous Laboratories and Digital Twins | `PASS` | Bayesian acquisition functions and Kalman update correct; maturity deliberately unassigned where no TRL data were found — appropriate. |

---

## 3. Scope and classification audit

- **Chemical-engineering identity:** all 67 fields sit within chemical engineering's central scope. The most peripheral fields (`FLD-EM-04`, `FLD-EM-05`, `FLD-BI-06`) are justified by explicit process/product-engineering objects, not merely by trend-following. `PASS`.
- **Nuclear topics:** confined to chemical-processing, separation and fuel-cycle/waste-treatment contexts inside `FLD-SE-02/04/05`, `FLD-EN-07/08` and `FLD-PI-08`, with `FLD-PI-09` reserved and inactive. No standalone nuclear field activated. `PASS` — scope decision respected.
- **Duplicate/over-broad subfields:** no clear case found. Adjacent-field boundaries (TF↔RE, TF↔PI, RE-04↔BI-02, PS↔EM-06, SE↔EN) are explicitly cross-referenced rather than duplicated. `PASS`.
- **Established vs emerging methods:** consistently separated in the method tables and maturity sections. `PASS`.

## 4. Completeness and research relevance

- Main scientific foundations represented in all 67 fields. `PASS`.
- Explicit `NO_CITABLE_DATA_FOUND` markers retained in at least 12 fields (e.g. RE-05, RE-07, MA-03, MA-05, MA-08, PI-05, PS-05, SE-07, EM-04, EM-05, BI-07, EN-08) rather than filled with plausible numbers. `PASS` — this is a strength.
- Commercial applications are generally correctly tiered. Two fields need explicit qualification (`FLD-RE-03`, `FLD-SE-05`); `FLD-SE-09`, `FLD-RE-05`, `FLD-PI-06` are good examples of correct tiering.
- **Status labels:** `status: COMPLETE` is used in 63 documents and `PARTIAL` in 4 (`FLD-BI-07`, `FLD-EN-08`, `FLD-RE-05`, `FLD-SE-07`). Several `COMPLETE` documents acknowledge unresolved gaps in their own `coverage_notes`. Under the project's stated definition (ten Phase 1 quality gates satisfied from retrieved evidence) this is defensible, **but** a reader could mistake `COMPLETE` for "no evidence gaps". Recommend a frontmatter note distinguishing `COMPLETE (gates met)` from evidentiary completeness. Category B, not an error.

## 5. Numerical verification summary

Independent checks performed (units, denominators, conditions, arithmetic):

| Checked statement | Field | Result |
|---|---|---|
| Navier–Stokes, Darcy, Ergun, Bessel/Thiele, BET, Flory–Huggins, power number, Kalman, Gaussian plume, LOPA, Higuchi, van't Hoff, KKT, Bellman | multiple | dimensionally and physically correct |
| Peng–Robinson denominator `v²+2bv−b²` | TF-03 | correct |
| 0.364 kWh Nm⁻³ ↔ ≈255 kWh t⁻¹ O₂ | SE-09 | arithmetic correct |
| ΔG = +237 kJ mol⁻¹, 1.23 V/eV | RE-03 | correct |
| NAD⁺ ≈ 663 g mol⁻¹ | RE-04 | correct |
| SWRO 1.07 kWh m⁻³ floor | EN-07 | correct for stated conditions |
| `ΔP = μu(Rₘ+R_c)/A` | EN-06 | **wrong** — extra `/A` |
| Catalyst market figures | RE-02 | source-type problem (market study) |
| 2.5 kg lipase / 1 t oil / 60 min / 50 °C | RE-04 | supported by full text; source metadata defective |
| 110.4 g L⁻¹ 1,3-PDO | BI-04 | paper verified; abstract-level values |
| 13 approved liposome therapeutics | BI-05 | time qualifier lost in field prose |
| RO 1.8 kWh m⁻³ vs 2.5–4.0 kWh m⁻³ | SE-05 / EN-07 | **unreconciled cross-field conflict** |
