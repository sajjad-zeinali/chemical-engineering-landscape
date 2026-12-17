# Field-by-Field Scientific Audit — Iteration 8

Scope: the 54 previously unreviewed pages, each read in full in Release 1.3. Verdicts:
**PASS** = no scientific or educational defect found requiring correction ·
**PASS (corrected)** = defect found and corrected in Release 1.4 (CORR-0022) ·
**PASS*** = pass with a documented minor note (no correction made). The 13 Iteration-7 pages
are listed at the end with their retained verdicts.

## DOM-TF — Foundations and Transport Phenomena

- **FLD-TF-04 Reaction Kinetics and Catalysis Fundamentals — PASS.** Power-law + Arrhenius,
  mole balance, Langmuir coverage, Thiele modulus with first-order restriction stated,
  BEP/scaling/volcano narrative all correct with units and assumptions. The generalised
  Weisz–Prater remark is accurately scoped.
- **FLD-TF-05 Rheology and Complex Fluids — PASS*.** Power law, Bingham, Maxwell, Weissenberg,
  reptation τ ∝ N³ with stated idealisations all correct. Recent gel/suspension/microgel data
  (Carbopol G = 420 Pa, τ_y = 92 Pa) attributed with system scope. Minor note: the delayed-
  fracture shorthand t* = A·exp(−γσ) uses γ loosely; it is attributed to the cited review
  (CLM-TF00074) and not load-bearing — no correction.
- **FLD-TF-06 Particle and Powder Technology — PASS (corrected, typographic).** Terminal-
  velocity balance, fluidization-onset balance, Geldart groups, DEM description all correct.
  The onset balance carried a stray `/1` — removed in 1.4. Dust-hazard quantification honestly
  recorded as `NO_CITABLE_DATA_FOUND`.

## DOM-RE — Reaction Engineering and Catalysis

- **FLD-RE-02 Heterogeneous Catalysis and Catalytic Reactors — PASS*.** Effectiveness-factor
  pair for a first-order sphere internally consistent (φ₁ definition matches the η formula);
  apparent-activation-energy halving and order shift (n+1)/2 stated correctly; Ergun form
  correct with validity limits sourced; DME reactor-comparison numbers explicitly review-cited,
  not plant data; GDP-share disagreement preserved. Minor notes: equations are plain text
  (readability, not correctness); Ergun constants A/B left generic rather than numerically
  specified (150/1.75 not asserted because the cited review frames validity limits instead).
- **FLD-RE-03 Photocatalysis, Electrocatalysis and Plasma Catalysis — PASS (exemplary).**
  ΔG ≈ +237 kJ/mol, 1.23 V separation, TiO₂ ≈3.0 eV ↔ <415 nm, Cu C–C coupling dispute and
  plasma-synergy counter-evidence both retained with scopes — the strongest contested-mechanism
  handling in the set. Maturity separation (commercial ozone / pilot panels / flow-cell lab
  results) is explicit.
- **FLD-RE-05 Microreactors and Process Intensification — PASS.** PARTIAL status honest;
  1/d_h scaling, diffusion-time scaling, Dean-vortex and spinning-disc mechanisms correct;
  the 100–500 Reynolds range is attributed to its review's nanomaterial-synthesis scope.
  `NO_CITABLE_DATA_FOUND` for Nu/Sh correlations respected rather than filled.
- **FLD-RE-06 Polymerization Reaction Engineering — PASS.** Chain/step distinction, PBE/moment
  methods, four-component model structure correct. Minor educational gap: the emulsion rate
  expression's variables are defined in prose without displaying Smith's equation — incomplete
  but not incorrect; no equation was invented to fill it.
- **FLD-RE-07 Catalyst Materials, Synthesis and Deactivation — PASS.** Bartholomew's six
  intrinsic-deactivation classes correctly enumerated; r_d = r_f − r_g scoped to coke-insensitive
  systems; TGA/XRD/SEM characterisation values attributed as review-cited examples with
  differing conditions disclosed.

## DOM-SE — Separation Processes and Unit Operations

- **FLD-SE-02 Absorption and Gas Treating — PASS.** Henry's law scope, two-film rates, amine
  carbamate 0.5 mol/mol limit, Q_reg decomposition, circulation balance all correct. Supplier
  reboiler duties (2.2–3.6 GJ/t) and TCM pilot datum (3.67 GJ/t, 86–89% capture) preserved as
  scoped measurements, not guarantees; biphasic savings remain laboratory-level.
- **FLD-SE-03 Liquid–Liquid Extraction — PASS (corrected, typographic).** K and β definitions,
  single-stage balance, HETS variability, mutual-solubility causal chain all correct; the
  internally inconsistent cost figure in its source is preserved as UNCERTAIN rather than
  silently fixed. Missing space in "andOldshue–Rushton" fixed in 1.4.
- **FLD-SE-04 Adsorption and Swing Processes — PASS.** Langmuir form and the 1-D bed balance
  (ε∂c/∂t + (1−ε)ρ_p∂q/∂t + u∂c/∂z = D_L∂²c/∂z²) dimensionally correct; MOF purities
  (NbU-1, ZJU-74a) explicitly laboratory breakthrough results; PSA case and DOE/NETL cost
  figures labelled feed-specific / FEED-projection respectively.
- **FLD-SE-05 Membrane Separations — PASS.** Solution–diffusion flux Jᵢ = PᵢΔpᵢ/δ with
  Pᵢ = DᵢSᵢ, RO net driving force, and the solution–diffusion-vs-pore-flow disagreement all
  handled correctly. SWRO ~1.8 kWh/m³ is review-level modern-best; cf. EN-07's 2.5–4.0
  membrane-step range (different boundary/vintage; see taxonomy findings).
- **FLD-SE-06 Crystallization and Solid–Liquid Separation — PASS.** Supersaturation measures
  with basis caveat, Mullin J = kₙ(Δc_max)ⁿ flagged as apparent-order, population-balance
  schematic, wash-solvent anti-solvent precipitation trade-off (single-compound scope stated).
- **FLD-SE-07 Mechanical Separations, Filtration and Drying — PASS.** Cake-filtration Darcy
  form correct (αcV/A + R_m denominator); compressible-cake power law scoped as empirical;
  Stokes settling correctly generalised with acceleration a; olive-mill semi-pilot data
  attributed as one effluent/three membranes.
- **FLD-SE-08 Mixing and Agitation — PASS.** N_p and Re definitions correct; the laminar
  scaling claim was independently re-derived (N_p ∝ 1/Re ⇒ P ∝ μN²d³ ✓); published scale-up
  exponent disagreement (−1 to 0.5) preserved as a contradiction, as it should be.
- **FLD-SE-09 Cryogenics and Industrial Gas Separation — PASS.** μ_JT sign convention correct;
  purity/argon penalty correctly framed as thermodynamic; vendor ASU figures (65,000 Nm³/h,
  0.364 kWh/Nm³) labelled INDUSTRY_CLAIMED and cross-checked for magnitude consistency
  (0.364 kWh/Nm³ ≈ 255 kWh/t O₂ ✓ vs the ~250 kWh/t independent benchmark); all NGL/helium
  figures identified as simulation/TEA.

## DOM-PS — Process Systems, Design and Control

- **FLD-PS-01 Process Synthesis and Design — PASS.** Component/energy balances, TAC objective,
  MINLP superstructure formulation, pinch targets with cross-pinch mechanism all correct.
  Note: cites CLM markers only (no inline SRC); frontmatter `source_count: 0` honestly reflects
  cited SRC IDs in the document; traceability intact via claim registry (see evidence review).
- **FLD-PS-02 Process Modelling and Simulation — PASS.** DAE form, tearing residual,
  sequential-vs-equation-oriented characterisation, weighted least-squares estimation all
  correct; vendor capability statements labelled INDUSTRY_CLAIMED; digital-twin maturity
  explicitly unassigned.
- **FLD-PS-04 Optimization and Multi-Agent Systems — PASS.** NLP/KKT with constraint
  qualification stated, OA/GBD convexity caveat, Bellman optimality equation, consensus update
  — all correct. RL and LLM-MAS maturity honestly scoped as embryonic/early.
- **FLD-PS-05 Process Safety and Risk — PASS (corrected).** LOPA frequency product and
  Gaussian-plume form (with reflection terms) correct; STAMP presented as systems-theoretic
  framing, not algebra. **Defect:** the orifice source term ṁ = C_dA√(2ρΔP) was presented
  without stating its incompressible-discharge assumption — a student could misapply it to
  choked gas. Assumption added in 1.4.
- **FLD-PS-06 Process Integration and Intensification — PASS*.** HEN area/TAC trade-off and
  reactive-distillation quotient logic (Q_c < K_eq ⇒ forward) correct; Stankiewicz–Moulijn
  factor-of-two criterion correctly reported. Minor note: the pinch-target max-formula's sign
  depends on cumulative-enthalpy convention and reads opaquely; it is presented as a schematic
  target with assumptions, and the operative design rule (no cross-pinch transfer) is correct —
  no correction.
- **FLD-PS-07 Process Monitoring, Soft Sensing and Fault Diagnosis — PASS (corrected).**
  PCA T²/SPE, Kalman gain, autoencoder anomaly score all correct; TE benchmark figures correct.
  **Defect:** SHAP written as f(x) ≈ φ₀ + Σφᵢxᵢ. For a specific input the attributions already
  carry the feature values: f(x) = φ₀ + Σφᵢ (Lundberg & Lee local accuracy). Corrected in 1.4;
  externally verified.

## DOM-MA — Materials, Polymers and Product Engineering

- **FLD-MA-02 Polymer Processing and Composites — PASS.** Elementary-steps framework, die swell,
  short-shot causality, rule-of-mixtures assumptions all correctly scoped.
- **FLD-MA-03 Nanomaterials and Nanotechnology — PASS.** S/V = 3/r for a sphere; nanozyme
  Michaelis–Menten/ping-pong with the per-particle-vs-per-enzyme caveat retained; ROS toxicology
  mechanism with dose-metric limitation stated.
- **FLD-MA-04 Porous and Framework Materials — PASS.** BET equation and linearised form
  verified term-by-term; 0.05–0.35 linear-window limit and self-consistency criteria noted;
  MOF-5 areas (2,320 m²/g BET; 2,900 Langmuir) attributed with adsorbate/model dependence;
  hierarchical-pore selectivity trade-off preserved as a contradiction.
- **FLD-MA-05 Carbon and Two-Dimensional Materials — PASS.** Gate-charge relation, graphene
  carrier/mobility values flagged device-specific; LDH general formula correct; the
  charge-density-vs-spacing contradiction preserved rather than resolved.
- **FLD-MA-07 Coatings, Adhesives and Formulation — PASS (corrected, stale note).** Nielsen
  tortuosity τ ≈ 1 + (L/2t)φ_f, galvanic mixed-potential condition, Herschel–Bulkley and Dupré
  relations all correct, with honest provenance notes where forms are standard models rather
  than extracted claims. **Defect:** the closing uncertainty note still called adhesives/inks/
  detergents `NO_CITABLE_DATA_FOUND` although §B–§D present dedicated sources for each —
  aligned in 1.4.
- **FLD-MA-08 Additive and Advanced Manufacturing — PASS.** E_v = P/(vht), σ_res ~ EαΔT
  scaling, bilayer curvature κ ≈ Δε/h (prefactor caveat stated), TFT linear-regime mobility
  extraction, Hertz–Poiseuille wall shear τ_w = 4Qμ/(πR³) — all correct with stated regimes.

## DOM-BI — Biotechnology, Pharmaceutical and Biomedical Engineering

- **FLD-BI-01 Biochemical Engineering and Bioreactors — PASS (exemplary).** OTR = k_La(C*−C_L),
  Monod, Luedeking–Piret all correct with assumptions; the newer quantitative layer (OUR/k_La
  ranges, k_L fields, mixing times, CHO/Sp2/0 stress thresholds) is attributed per-study with
  the 2–4× method dependence of predicted OTR disclosed rather than hidden.
- **FLD-BI-03 Bioseparations and Downstream Processing — PASS.** K = C_s/C_m and
  k′ = (t_R−t_0)/t_0 correct; HCP LRV/capacity figures step- and medium-specific as stated;
  preprint-vs-journal-version provenance for the 3D-printed phase handled transparently.
- **FLD-BI-04 Systems, Metabolic and Synthetic Biology — PASS (corrected, stale sentence).**
  Sv = 0, FBA objective, FVA ranges correct; objective-dependence and underdetermination stated
  as limitations. **Defect:** §G still asserted "no verified engineered-strain titer/yield was
  retrieved" although §F presents verified fed-batch titers for a named strain. The retained
  gap claim CLM-BI00089 covers only *commercial deployment* numbers; §G aligned to that scope
  in 1.4.
- **FLD-BI-05 Pharmaceutical Engineering and Drug Delivery — PASS (corrected, stale sentence).**
  Higuchi Q = [D(2A−C_s)C_s t]^½ with A ≫ C_s and pseudo-steady-state caveats; PEGylation
  half-lives formulation/dose/species-specific; Doxil (1995) / AmBisome (1997) dates correct.
  **Defect:** §G repeated "no verified numerical circulation half-life … was retrieved" against
  §B.1's verified values. Aligned in 1.4 to the retained claim's actual scope (no *universal*
  value exists).
- **FLD-BI-06 Biomedical Engineering, Biomaterials and Tissue Engineering — PASS (corrected,
  footer).** D_eff = Dε/τ explicitly labelled interpretation; viability ranges review-attributed;
  ISO 10993-1 transition reported as an FDA-presentation statement. **Defect:** closing
  claim-ID list omitted CLM-BI00187–00192 cited in §B (frontmatter count 24 was correct).
  Footer completed in 1.4.
- **FLD-BI-07 Food Engineering — PASS.** PARTIAL status honest (no product-specific D/z/F₀
  values asserted); log₁₀(N/N₀) = −t/D correct; HACCP seven principles and prerequisite
  programmes correctly ordered.

## DOM-EN — Energy, Environment and Sustainability

- **FLD-EN-01 Electrochemical Energy Conversion and Storage — PASS (corrected, typographic).**
  Butler–Volmer, Nernst, and flow-battery Q_cap = nFV_tc with decoupling argument all correct.
  Missing space "withActivities" fixed in 1.4.
- **FLD-EN-02 Hydrogen Technologies — PASS (exemplary).** SMR/WGS enthalpy signs correct;
  E_rev = ΔG/nF vs V_tn = ΔH/nF distinction correctly drawn; hydride Van't Hoff sign convention
  consistent with formation ΔH/ΔS as defined; TRL assignments attributed to the cited review
  with site-independence caveat; flammability (4–75 vol%) and ignition (~0.02 mJ) sourced with
  conditions stated.
- **FLD-EN-03 Renewable Energy and Bioenergy — PASS (corrected, typographic).** Single-step
  kinetics explicitly labelled a simplification over overlapping decomposition windows;
  productivities (PBR 0.064–0.89 g L⁻¹ d⁻¹) scoped to vessel/species/scale; "andbiochar"
  spacing fixed in 1.4.
- **FLD-EN-04 Thermal Energy Storage and Integration — PASS (corrected).** Q = mc_pΔT,
  latent and van't Hoff forms correct; solar-salt 60/40 and 290–565 °C window attributed.
  **Defects:** five citations of CLM-EN00016 — the registry claim for IRENA 2022 bioenergy
  generation statistics (target FLD-EN-03) — attached to PCM pilot status, morphology
  characterisation, and salt-PCM challenges. Markers removed or replaced with CLM-EN00024
  (salt-PCM challenges) in 1.4. Plus a dropped parenthesis in the latent-heat equation and a
  duplicated word, both fixed.
- **FLD-EN-05 Carbon Capture, Utilization and Storage — PASS.** Carbamate/bicarbonate
  stoichiometry correct; >~800 m supercriticality stated with gradient assumptions; trapping
  sequence with timescales distinct from open rate questions; the IEA capacity-figure
  disagreement (40 / ~45 / >50 MtCO₂/yr) preserved with dates/scopes rather than averaged.
- **FLD-EN-06 Air Pollution Control — PASS.** Standard SCR (4NO+4NH₃+O₂→4N₂+6H₂O) and NO₂-SCR
  (6NO₂+8NH₃→7N₂+12H₂O) reactions verified element-balanced; fabric-filter design-vs-operating
  efficiency distinction drawn; RTO/RCO temperatures and removal ranges attributed to the 2025
  review; 40 CFR Part 75 scope correctly bounded (not a VOC mandate).
- **FLD-EN-09 Sustainability, LCA and Green Chemistry — PASS (corrected, stale cells).**
  Characterisation I_k = ΣmᵢCFᵢₖ and atom-economy forms correct; DES extraction yields
  explicitly extraction-stage, not life-cycle results; ISO-via-secondary-explainer caveat
  retained in §G. **Defects:** §C table and §I gap note still said green-solvent data were
  `NO_CITABLE_DATA_FOUND` although §B.6 presents verified DES data — aligned in 1.4.

## DOM-PI — Petroleum, Minerals and Heavy Process Industries

- **FLD-PI-01 Reservoir Engineering and Porous Media Flow — PASS.** Darcy and multiphase
  extensions with capillary pressure, mass conservation, and the regularised history-matching
  objective all correct; REV/closure discussion accurate. Presentation note: schematics are
  Mermaid blocks that render as code text on the site (readable, not diagrammed).
- **FLD-PI-02 Enhanced Oil Recovery and Improved Recovery — PASS.** Mobility ratio M and
  capillary number N_c correct; low-salinity dominant mechanism preserved as debated;
  5–20% OOIP increment qualified as a review-reported range for suitable reservoirs.
- **FLD-PI-03 Petroleum Characterisation and Geochemistry — PASS (corrected, stale cells).**
  Island-vs-archipelago controversy and R_o-vs-biomarker proxy conflict both preserved;
  δ¹³C definition correct. **Defects:** §C/§D/§E-adjacent tables still marked TGA-FTIR
  `NO_CITABLE_DATA_FOUND` although §E/§H present EGA-FTIR evidence (CLM-PI00146/47) — aligned
  in 1.4 with the gap claim retained for provenance.
- **FLD-PI-04 Drilling, Completion and Well Integrity — PASS (corrected).** Hydrostatic
  p = ρgD, Bingham mud model, cake Darcy flux all correct; critical-salinity values flagged
  single-formation. **Defect:** skin written as S ≈ (k/k_d−1)·ln(r_e/r_w) with r_e defined as
  *drainage* radius. Hawkins' form uses the damaged-zone radius: S = (k/k_d−1)·ln(r_d/r_w).
  Corrected in 1.4 (externally verified).
- **FLD-PI-05 Refining, Petrochemicals and Gas Processing — PASS.** α ≈ K_i/K_j, FCC
  heat-coupled riser/regenerator description, amine loading reaction, and unit-specific
  temperatures/specifications all correctly scoped; catalytic reforming honestly recorded as
  `NO_CITABLE_DATA_FOUND` rather than invented.
- **FLD-PI-06 Heavy Oil and Residue Upgrading — PASS.** Visbreaking conversion 1−exp(−kτ)
  is the correct first-order plug-flow form and is labelled a modelling form, not an extracted
  value; autoclave/slurry numbers system-specific; vendor (UOP) claims labelled
  INDUSTRY_CLAIMED with independent corroboration noted.
- **FLD-PI-07 Hydrates, Unconventional Resources and Underground Storage — PASS.**
  Klinkenberg k_app = k_∞(1+b/p) correct; adsorbed-gas ranges and <25%/<5% recovery estimates
  source-scoped; field trials explicitly distinguished from commercial production.

## DOM-EM — Emerging and Interdisciplinary Frontiers

- **FLD-EM-01 AI-Driven Chemical Engineering — PASS.** Surrogate empirical-risk form, PINN
  residual/loss decomposition, hybrid additive form all correct with distribution/smoothness
  assumptions stated; commercial-use claims explicitly review-level and uncorroborated.
- **FLD-EM-02 Molecular and Multiscale Simulation Engineering — PASS.** Ensemble average,
  Metropolis acceptance, Kohn–Sham equations, SAFT Helmholtz decomposition, and COSMO-RS
  σ-profile integral all correct. SAFT 1989-vs-1990 origin ambiguity preserved. The page
  itself reports the vocabulary gap (MD/MC/DFT/COSMO-RS/SAFT have no MTH IDs) instead of
  inventing IDs — honest, recorded as an open taxonomy item.
- **FLD-EM-03 Microfluidics and Lab-on-Chip — PASS.** Re = ρuD_h/μ with D_h = 4A/P,
  t_diff ~ L²/D, Pe = Re·Sc, Hagen–Poiseuille Q ∝ R⁴ all correct. Organ-chip platform
  percentages (Emulate 55.8% etc.) explicitly **not** market shares — exemplary.
- **FLD-EM-04 Flexible, Wearable and Printed Sensors/Electronics — PASS.** Plate rigidity
  D = Et³/[12(1−ν²)], gauge factor, TENG Q ≈ σA / V_OC ≈ Q/C (labelled approximation), and
  Ohnesorge number all correct.
- **FLD-EM-05 Materials Informatics and Data-Driven Discovery — PASS.** Expected-improvement
  acquisition correct; Materials Project DOI count attributed; the Materials Genome Initiative
  50% figure correctly framed as a policy target, not an outcome.
- **FLD-EM-06 Autonomous Laboratories and Digital Twins — PASS.** Closed-loop formalism,
  UCB/EI acquisitions, and recursive state-update form correct; maturity recorded as an
  explicit `NO_CITABLE_DATA_FOUND` gap rather than intuited.

## Iteration-7 pages (retained verdicts; Iteration-8 shared-issue rechecks only)

FLD-TF-01, FLD-TF-02, FLD-TF-03, FLD-RE-01, FLD-RE-04, FLD-MA-01, FLD-MA-06, FLD-SE-01 —
**PASS (Iteration 7)**, not re-read in full here; structural scans (A–I sections, marker
resolution, frontmatter counts, KaTeX rendering) pass. FLD-BI-02, FLD-PI-08 — **PASS
(Iteration 7)**; lone-line display-math rendering re-verified in dist (0 errors site-wide).
FLD-EN-07, FLD-EN-08 — **PASS (Iterations 7/7.1/7.2)**; sections and recovered equations
re-verified present. FLD-PS-03 — **PASS (Iteration 7)**; PS-domain citation style shared with
PS-01/02/04/05/06 and documented in the evidence review.
