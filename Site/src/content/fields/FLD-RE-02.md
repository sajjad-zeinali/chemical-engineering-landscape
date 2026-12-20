---
id: FLD-RE-02
title: Heterogeneous Catalysis and Catalytic Reactors
domain: DOM-RE
domain_name: Reaction Engineering and Catalysis
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 11
claim_count: 16
subfields_covered: 4
coverage_notes: "Fixed-bed pressure-drop design now has a sourced two-term Ergun correlation with stated validity limits, and a numerical packed-bed design case is documented. A recent review supplies a fixed/fluidized/slurry reactor comparison. Remaining limits: the Ergun review concerns packed beds of crushed rock, not catalyst pellets; the design case uses explicitly illustrative teaching parameters; fluidized-bed hydrodynamic correlations (e.g. minimum-fluidization velocity) remain housed in the particle-technology field (FLD-TF-06) and are not reproduced here; no independently verified plant dataset was retrieved."
---

# FLD-RE-02 — Heterogeneous Catalysis and Catalytic Reactors

## A. Overview and scope

This field studies solid catalysts acting in reacting systems, and the reactors that contain them: how a reaction occurs at a solid surface, how reactants reach that surface, how products leave, and how these coupled steps determine observed rate and selectivity. It is the systems counterpart to the surface-chemistry foundations in `FLD-TF-04` and shares catalyst materials with `FLD-RE-07`. The object of study is the *catalytic reactor system*, not the synthesis of the catalyst itself [CLM-RE00008].

The field is industrially central: catalysis is widely cited as used in roughly 90% of chemical processes, with heterogeneous catalysts accounting for roughly 80% of catalytic industrial processes [CLM-RE00008]. These shares are long-standing secondary estimates (tracing to Hegedus, 1987, via the US National Research Council, 1992, and repeated in later reviews and roadmaps) without a modern primary census or a consistently defined denominator (processes versus products), so they should be read as order-of-magnitude context rather than a measured current statistic. It matters scientifically because it is where intrinsic chemistry and transport become inseparable — a measured rate is a property of the *pellet-plus-fluid* system, not just of the active site [CLM-RE00009].

**Out of scope:** photocatalytic, electrocatalytic and plasma-driven activation (`FLD-RE-03`); enzyme catalysts (`FLD-RE-04`); catalyst preparation and deactivation mechanisms in depth (`FLD-RE-07`); downstream separation (`DOM-SE`). A catalytic membrane contactor belongs primarily to `FLD-SE-05` with a secondary tag here.

## B. Scientific and engineering foundations

**Multiple steps in series.** For a porous catalyst pellet the observed conversion requires: external transfer of reactant from bulk fluid to the outer surface, diffusion into the pores, adsorption, surface reaction, desorption, and reverse diffusion of products. The slowest of these controls the observed rate. This series structure is the causal reason that kinetic data can be distorted by transport [CLM-RE00009] [CLM-RE00015].

**Effectiveness factor.** Define

  eta = (actual overall rate of reaction) / (rate that would occur if the entire interior surface were exposed to the external surface conditions C_As, T_s),

with 0 < eta <= 1 [CLM-RE00009]. Interpretation: eta measures how far reactant penetrates into the pellet before reacting; eta = 1 means the whole internal area is effectively used.

**Thiele modulus and its limits.** For an isothermal first-order reaction in a spherical pellet of radius R:

  phi_1 = R sqrt(k / D_eff),
  eta = (3 / phi_1^2) [phi_1 coth(phi_1) - 1],

where k is the first-order rate constant (s^-1), D_eff is the effective diffusivity (m^2/s), and phi_1 is dimensionless [CLM-RE00010]. Assumptions: isothermal pellet, first-order irreversible kinetics, uniform active-site distribution, constant D_eff, spherical geometry, steady state. Significance: phi_1 is the ratio of a reaction time scale to a diffusion time scale. Small phi_1 gives eta near 1 (surface-reaction control); large phi_1 gives eta approximately 3/phi_1 (internal diffusion control) [CLM-RE00011].

**Why D_eff is smaller than molecular diffusivity.** Pores reduce cross-section and lengthen the path:

  D_eff = D_AB * phi_p * sigma_c / tau,

with phi_p the void fraction (<1), sigma_c the constrictivity (<1) accounting for molecule size relative to pore diameter, and tau the tortuosity (>1) [CLM-RE00012]. This relation explains why small pores and large molecules push a catalyst into the diffusion-limited regime.

**External transport.** For a sphere, the Sherwood correlation

  Sh = 2 + 0.6 Re^(1/2) Sc^(1/3)

relates the mass-transfer coefficient to flow velocity and fluid properties [CLM-RE00013]. When external transfer limits, the observed rate depends on flow rate and particle diameter rather than following the intrinsic Arrhenius law.

**Diagnostic consequence.** In the internal-diffusion-limited regime the apparent activation energy is roughly half the intrinsic value, and apparent reaction orders shift (a second-order reaction appears as 3/2, a zero-order reaction as 1/2) [CLM-RE00014]. Therefore a kinetic fit that ignores eta produces systematically biased constants [CLM-RE00015].

**Fixed-bed pressure drop (now sourced).** The Ergun correlation gives

  delta_P/L = A*(1-eps)^2/eps^3 * mu*U_s/D_p^2 + B*(1-eps)/eps^3 * rho*U_s^2/D_p,

with the particle Reynolds number Re_p = rho*U_s*D_p/(mu*(1-eps)) and friction factor f = delta_P*D_p*eps^3/(L*rho*U_s^2*(1-eps)) [CLM-RE00071]. Here delta_P is pressure drop (Pa), L bed length (m), eps bed voidage, U_s superficial velocity (m/s), D_p particle diameter (m), mu viscosity (Pa s) and rho density (kg/m^3); A and B are Ergun constants (A approximately 150, B approximately 1.75 in the standard form). **Assumptions:** a packed bed of near-uniform particles, single-phase flow and isotropic packing. **Significance:** the viscous term dominates at low Re_p and the inertial term at high Re_p, so halving particle diameter raises pressure drop strongly while shortening the diffusion path inside the pellet — the central fixed-bed design trade-off.

**Limits of the correlation.** A 2024 review reports Ergun's relation valid only for voidages of about 0.38-0.47, underestimating pressure drop for non-spherical particles and differing from measured dense rock-bed drops by 10-30%; modified forms use Reynolds-dependent constants, sphericity and wall corrections, with some correlations applied up to Re_p of roughly 60000 [CLM-RE00072]. These limits are a known engineering limitation, not an open scientific question.

**Coupled design consequence.** In a first-order packed-bed example the mole balance dX/dW = -r_A'/F_A0 is integrated with dp/dW = -(alpha/(2p))*(1+eps*X), where p = P/P0; at 1000 kg of illustrative catalyst the no-pressure-drop conversion is about 0.939 versus 0.928 with pressure drop, and p has fallen to about 0.86 [CLM-RE00073]. **Assumptions and status:** isothermal gas-phase reaction with changing mole number, teaching-level illustrative kinetic and Ergun parameters; these numbers demonstrate the method, not plant performance.

**Fluidized-bed contacting.** A review-cited comparison for direct dimethyl ether synthesis reports CO conversion of 48.5% in a fluidized bed versus 10.7% in a fixed bed and 17% in a slurry reactor, with DME selectivity of 97%, 91.9% and 70% respectively; the fluidized bed's advantages are good mixing and near-isothermal operation, low pressure drop, short diffusion paths in fine particles and easy catalyst circulation for regeneration, offset by catalyst attrition against vessel walls [CLM-RE00074].

> **no citable data in the consulted sources:** quantitative fluidized-bed hydrodynamic correlations (for example minimum-fluidization velocity or bubble-growth laws) were not reproduced in the consulted sources and are not asserted here; see `FLD-TF-06`.

## C. Subfields and research topics

| Subfield (from `fields.json`) | Scope | Evidence |
|---|---|---|
| `SUB-RE-02-01` supported catalysts | Active phase dispersed on a support; diffusion occurs inside the support pores | [CLM-RE00010] [CLM-RE00012] |
| `SUB-RE-02-02` fixed/fluidized beds | Principal contacting configurations for solid catalysts | [CLM-RE00008] [CLM-RE00013] |
| `SUB-RE-02-03` diffusion-reaction | Thiele modulus, effectiveness factor, transport-limited regimes | [CLM-RE00009] [CLM-RE00011] |
| `SUB-RE-02-04` catalyst testing | Demonstrating kinetic control before fitting intrinsic parameters | [CLM-RE00015] |

Topics registered in `this collection`:
- `TOP-RE-03` Diffusion-reaction coupling in porous catalyst pellets — `QST-RE-04`, `QST-RE-05`.
- `TOP-RE-04` Catalytic fixed- and fluidized-bed reactor behaviour — `QST-RE-06`.

**Open question:** how to recover intrinsic kinetics reliably from transport-distorted pellet data (`QST-RE-04`). **Established limitation:** eta and the limiting regimes are known relationships, not unresolved science [CLM-RE00011].

## D. Research methods

- **Pellet-scale reaction experimentation** (`MTH-030`): vary particle size to test for internal diffusion; vary flow rate to test for external transfer [CLM-RE00010] [CLM-RE00013].
- **Effectiveness-factor analysis** (`MTH-001` CFD where detailed profiles are needed): apply eta–phi relations to interpret rates [CLM-RE00011].
- **Dispersion/pore characterization** (`MTH-025` BET, `MTH-028` adsorption isotherms): supply phi_p and pore geometry that control D_eff [CLM-RE00012]; detailed characterization belongs to `FLD-RE-07`.
- **Fixed/fluidized-bed testing** (`MTH-030`): measure conversion and selectivity under realistic contacting; a pressure-drop review now supplies general packed-bed correlations and their validity limits [CLM-RE00071] [CLM-RE00072], and a review-cited case compares fixed, fluidized and slurry contacting [CLM-RE00074]; limitation is that fluidized-bed hydrodynamic correlations are scale- and powder-specific and were not reproduced here — `no citable data in the consulted sources`.
- ** stirred-cell / rotating-disc kinetic screening** — not documented in the consulted sources; `no citable data in the consulted sources`.

## E. Technologies and engineering systems

Principal technologies are the catalytic packed bed (fixed bed) and the fluidized bed (`TEC-001`); the monolith and wash-coated structured contactor are treated in `FLD-RE-05`. A supported catalyst pellet is itself an engineered artefact: the active phase is dispersed on a porous support to maximise accessible area while keeping pressure drop acceptable [CLM-RE00010] [CLM-RE00012].

Schematic causal chain (synthesis of cited sources, not a copied figure):

```
bulk fluid --external transfer--> pellet surface --pore diffusion--> active site
     --adsorption / surface reaction / desorption--> product
     --reverse diffusion--> pellet surface --external transfer--> bulk fluid
```

The relative time scales of these steps determine which one limits the observed rate [CLM-RE00009] [CLM-RE00011].

## F. Industrial applications

**Established commercial:** catalytic processes dominate chemical manufacturing, with heterogeneous catalysts the most widely used class [CLM-RE00008]. Industrial sectors whose catalyst dependence is documented in authoritative pages include petrochemicals/refining, pharmaceuticals, polymers, fuel processing and emissions control [CLM-RE00064]. The ammonia, methanol and Fischer-Tropsch routes are prominent catalytic processes referenced in the consulted reviews and roadmaps, though process-specific operating data were not retrieved here.

**Pilot/demonstration:** a 2022 review reports a comparative study of fixed-bed, fluidized-bed and slurry reactors for direct dimethyl ether synthesis with quantitative conversions and yields [CLM-RE00074]; this is a review-cited comparative study, not an independently verified plant campaign. No plant-scale dataset with full operating conditions was retrieved — `no citable data in the consulted sources` for plant-scale validation.

**Laboratory:** pellet diffusion–reaction experiments and intrinsic kinetic measurement are standard laboratory practice [CLM-RE00010] [CLM-RE00015].

**Status of economic figures:** estimates that catalysis contributes 20-40% of GDP differ by source and denominator; these are preserved as a disagreement rather than merged [CLM-RE00064]. A commissioned Innovate UK/KTN market study (SRC-RE0036) estimates a global catalyst market of USD 34.1 bn in 2019 and UK consumption of USD 433m; these are market-study estimates, not independent scientific measurements.

## G. Current research and open problems

Open questions: recovery of intrinsic kinetics under transport distortion (`QST-RE-04`); non-isothermal effectiveness-factor behaviour (`QST-RE-05`); criteria for demonstrating kinetic control at industrial conditions (`QST-RE-06`).

Established limitations: transport can halve the apparent activation energy and change apparent order [CLM-RE00014]; D_eff depends on pore structure and molecular size [CLM-RE00012]. Documented constraints include catalyst lifetime and cost at plant scale [CLM-RE00064] and the multi-billion-dollar replacement/shutdown cost of deactivation (treated in `FLD-RE-07`; CLM-RE00059). No plant-specific emissions or safety numbers were retrieved for this field.

## H. Recent developments and future directions

**Foundations:** Thiele/effectiveness theory and transport correlations are long-established [CLM-RE00010] [CLM-RE00013].
**Recent research (5-10 years):** an ACS overview (2013) frames modern heterogeneous catalyst design as combining synthesis, in-situ characterization and computational kinetics [CLM-RE00062]; institutional catalysis programmes (2025) emphasise non-conventional energy input and alternative feedstocks [CLM-RE00064].
**Recent research additions:** a 2022 review compares fixed, fluidized and slurry catalyst contacting for dimethyl ether synthesis and documents deactivation/regeneration coupling at reactor level [CLM-RE00074]; a 2024 open-access review evaluates packed-bed pressure-drop correlations and their limits [CLM-RE00071] [CLM-RE00072].
**Latest advances:** `no citable data in the consulted sources` for verified 2024-2026 catalytic-reactor design developments beyond general packed-bed pressure-drop correlations in the consulted sources.

Speculative directions, explicitly labelled: coupling pellet-resolved transport models with plant digital twins (`FLD-PS-02`); designing pellet pore architecture to place active sites within the effectiveness-limited region. Neither is presented as established.

## I. Learning and literature pathway

**Foundational textbook:** Fogler, *Elements of Chemical Reaction Engineering*, diffusion and reaction chapters [CLM-RE00010] (SRC-RE0001, SRC-RE0002).
**Supporting teaching material:** University of Michigan ChE 528 lectures on internal/external mass transport [CLM-RE00012] [CLM-RE00013] (SRC-RE0044).
**Landscape reviews:** ACS Symposium Series overview of heterogeneous catalyst design [CLM-RE00062] (SRC-RE0039); Bartholomew's deactivation review for lifetime context [CLM-RE00055] (SRC-RE0005).
**Authoritative context:** University of Manchester at Harwell and University of Oxford catalysis pages [CLM-RE00064] (SRC-RE0034, SRC-RE0035); Innovate UK/KTN report [CLM-RE00064] (SRC-RE0036).
**Packed-bed design and reactor comparison:** Hassan & Hoffmann, *Discover Applied Sciences* 6:126 (2024), pressure-drop correlations and validity limits [CLM-RE00071] [CLM-RE00072] (SRC-RE0055); Sobczak et al., *Energies* 15(15):5420 (2022), fixed/fluidized/slurry reactor comparison [CLM-RE00074] (SRC-RE0058); HSM University CHE-345 Lesson 4, coupled mole-balance and Ergun example [CLM-RE00073] (SRC-RE0054).
**Introductory → advanced:** derive eta for a first-order sphere, then vary particle size experimentally and explain the observed change in apparent order [CLM-RE00014]; then integrate the mole balance with the Ergun pressure relation and compare fixed- and fluidized-bed contacting [CLM-RE00073] [CLM-RE00074].

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-TF-04` Reaction Kinetics and Catalysis Fundamentals | related_to | supplies intrinsic surface kinetics [CLM-RE00010] |
| `FLD-TF-02` Heat and Mass Transfer | related_to | external transfer correlation [CLM-RE00013] |
| `FLD-RE-01` Reactor Design and Analysis | related_to | RTD and contacting patterns [CLM-RE00009] |
| `FLD-RE-07` Catalyst Materials, Synthesis and Deactivation | related_to | pore structure and lifetime [CLM-RE00012] [CLM-RE00059] |
| `FLD-RE-05` Microreactors and Process Intensification | related_to | structured catalytic contactors [CLM-RE00010] |
| `TEC-001` fluidized/spouted bed | employs_technology | catalytic contacting [CLM-RE00008] |
| `MTH-025`, `MTH-028`, `MTH-030` | uses_method | pore characterization and reactor testing [CLM-RE00012] [CLM-RE00015] |
| `APP-003` light olefins; `APP-001` green hydrogen | serves_application | refining and energy catalytic routes [CLM-RE00008] |

**Claim IDs used:** CLM-RE00008, CLM-RE00009, CLM-RE00010, CLM-RE00011, CLM-RE00012, CLM-RE00013, CLM-RE00014, CLM-RE00015, CLM-RE00062, CLM-RE00064, CLM-RE00071, CLM-RE00072, CLM-RE00073, CLM-RE00074.
