# Equations and Mechanisms Review — Iteration 8

Every displayed equation on the 54 newly reviewed pages was checked for (i) structural and
dimensional correctness, (ii) variable/unit definitions, (iii) stated assumptions and validity
limits, and (iv) correct physical context. Mechanisms were checked for causal justification and
for separation of established mechanism from debated interpretation.

## Genuine defects found and corrected (Release 1.4 / CORR-0022)

| # | Page | Defect | Evidence | Correction (independently verified?) |
|---|------|--------|----------|----------------------------------------|
| E-1 | FLD-PS-07 §B.5 | SHAP written f(x) ≈ φ₀ + Σφᵢxᵢ. The φᵢ are already instance attributions; multiplying by xᵢ again is wrong | Lundberg & Lee (2017): additive explanation g(z′) = φ₀+Σφᵢz′ᵢ over presence indicators; for a specific input the coalition is all-present, giving f(x) = φ₀+Σφᵢ (local accuracy) | **Corrected** to Σφᵢ with φᵢ redefined as the contribution for this input. **Yes** — two independent web sources of the SHAP form consulted, plus the definition's internal logic |
| E-2 | FLD-PI-04 §B.4 | Hawkins skin S ≈ (k/k_d−1)·ln(r_e/r_w) with r_e defined as drainage radius | Hawkins (1956) form: S = (k/k_d−1)·ln(r_d/r_w), r_d = damaged-zone radius (confirmed in peer-reviewed Springer article and standard references) | **Corrected** to r_d with damaged-zone definitions. **Yes** — external verification against a journal source |
| E-3 | FLD-PS-05 §B.2 | Orifice source term ṁ = C_dA√(2ρΔP) listed under Gaussian-plume assumptions only; the form assumes incompressible discharge and is invalid for choked gas relief | Bernoulli/orifice theory: √ formula derives from incompressible flow through an orifice | **Corrected**: incompressibility assumption now stated, choked-gas exclusion explicit. Textbook-standard; no external lookup needed |
| E-4 | FLD-TF-06 §B.2 | Fluidization-onset balance carried a stray `/1` denominator | Dimensional inspection: (1−ε)(ρ_s−ρ_f)g already has units Pa/m | **Corrected** (typographic) |
| E-5 | FLD-EN-04 §B.2 | Latent-heat equation missing closing parenthesis: `(or m Δh_tr$$` | Inspection | **Corrected** (typographic) |

No other displayed equation on any of the 54 pages was found structurally or dimensionally
wrong. In particular, the following non-trivial forms were re-derived or cross-checked
independently during this review:

- **SE-08 laminar power scaling:** page claims P ∝ μN²d³ in laminar flow. From N_p ∝ 1/Re
  (laminar) and P = N_p·ρN³d⁵, P ∝ ρN³d⁵·μ/(ρNd²) = μN²d³ ✓.
- **SE-09 ASU energy consistency:** 0.364 kWh/Nm³ (vendor) × ~688 Nm³ per tonne O₂ ≈ 250 kWh/t,
  matching the ~250 kWh/t independent benchmark ✓ (page labels the vendor figure
  INDUSTRY_CLAIMED).
- **EN-02 hydride Van't Hoff:** ln P = ΔH/(RT) − ΔS/R is correct *for the formation-convention
  ΔH, ΔS as the page defines them* (both negative for hydride formation); the page defines its
  symbols, so the sign convention is internally consistent ✓.
- **RE-02 effectiveness-factor pair:** φ₁ = R√(k/D_eff) with η = (3/φ₁²)[φ₁cothφ₁ − 1] is a
  consistent generalised-Thiele pairing for a sphere; large-φ limit η ≈ 3/φ₁ ✓. Apparent order
  under strong pore-diffusion control is (n+1)/2: 2nd→3/2, 0th→1/2 as stated ✓.
- **EN-06 SCR stoichiometry:** 4NO + 4NH₃ + O₂ → 4N₂ + 6H₂O ✓; 6NO₂ + 8NH₃ → 7N₂ + 12H₂O ✓
  (both element-balanced).
- **PI-06 visbreaking:** conversion = 1 − exp(−kτ) is the first-order plug-flow result; the
  page states the plug-flow/well-mixed assumption and labels the form a modelling expression,
  not a measured value ✓.
- **MA-04 BET linearisation:** X/[n(1−X)] = (C−1)/(n_mC)·X + 1/(n_mC) is the correct rearrangement
  of the BET equation ✓.
- **EM-02 COSMO-RS:** μᵢ = μᵢ^ref + ∫pᵢ(σ)μ_surf(σ)dσ is the standard σ-profile integral form ✓.

## Equation-presentation quality (no correction, documented)

- **Assumptions are stated with equations almost everywhere** — the single systematic exception
  was E-3. Several pages (TF-05, PI-03, PI-07) explicitly label expressions as "standard
  modelling forms, not values extracted from cited sources," which is the right discipline.
- **FLD-RE-02** presents its equations in plain text (`eta = …`, `phi_1 = R sqrt(k / D_eff)`)
  rather than KaTeX, unlike most of the site. The mathematics is correct; the presentation is
  less readable and inconsistent with neighbouring pages. Documented as a minor presentation
  item (I8-18); converting the block to KaTeX was judged out of scope for a correction release
  because it changes rendering, not content, and would need its own visual check.
- **FLD-PS-06 §B.1** pinch-target formula `Q_H^min = max_T(H_cold(T) − H_hot(T+ΔT_min))`:
  sign depends on the cumulative-enthalpy convention, which the page does not pin down. The
  operative, correct statements (targets as thermodynamic bounds; cross-pinch transfer raises
  both utilities) are given, so this is an opacity note, not an error.
- **FLD-RE-06** defines the emulsion-polymerisation rate variables in prose without displaying
  Smith's equation. An educational incompleteness, not an incorrectness; per the iteration
  mandate ("do not invent equations"), none was added.
- **Idealised vs validated:** pages consistently distinguish textbook/model forms (labelled as
  such) from measured values (attributed per-study). No page presents a fitted correlation as a
  law of nature; apparent-order and method-dependence caveats (SE-06 nucleation, BI-01 k_La
  2–4× method spread, MA-04 BET window) are stated where they matter.

## Mechanisms

Contested mechanisms are preserved as contested throughout: plasma-catalysis synergy
(RE-03, with the 2025 counter-review), Cu C–C coupling pathways (RE-03), low-salinity dominant
mechanism (PI-02), asphaltene island-vs-archipelago (PI-03), LDH charge-vs-spacing trend
(MA-05), solution–diffusion validity (SE-05), scale-up exponents (SE-08), graphene
barrier-vs-galvanic-accelerator (MA-07). In each case both positions, their scopes, and the
open question are recorded. Causal chains are stated mechanistically (not as correlations)
and, where the evidence is only correlational, the pages say so (PS-02/PS-07 correlation-not-
causation warnings; EM-01 distribution-shift framing). No oversimplified or physically
backwards mechanism was found.
