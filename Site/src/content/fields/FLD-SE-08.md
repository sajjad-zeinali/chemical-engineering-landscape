---
id: FLD-SE-08
title: Mixing and Agitation
domain: DOM-SE
domain_name: Separation Processes and Unit Operations
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 12
subfields_covered: 5
coverage_notes: "All five SUB-SE-08-* subfields are treated. Impeller power/scale-up rests on S1/S3 sources with explicit equations and a preserved disagreement in published exponents; static-mixer and powder-mixing coverage now has two dedicated 2020–2022 reviews plus static-mixer performance data. Remaining gaps: no full-scale plant validation of a scale-up rule, no generalisable static-mixer performance correlation, and no single mixing index valid across powder systems; published exponent disagreement is retained. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-SE-08 — Mixing and Agitation

## A. Overview and scope

Mixing homogenizes composition and temperature, suspends solids, and disperses one phase into another so that interfacial area and mass transfer are created. It is an enabling operation rather than a separation in itself: the same impeller can serve a reactor, a crystallizer, a bioreactor or a dissolution tank [CLM-SE00074][CLM-SE00073]. Equipment spans mechanically agitated vessels, jet mixers, static/in-line mixers, tumbler mixers for powders and fluidized-bed mixing, each with distinct objectives from uniformity to dispersion [CLM-SE00074].

**Role in Chemical Engineering.** Turbulence and single-/multiphase hydrodynamics come from `FLD-TF-01`; reaction–mixing interaction from `FLD-TF-04` and `FLD-RE-*`; solid suspension and crystallization micromixing from `FLD-SE-06` and `FLD-SE-07`; aerated bioreactors from `FLD-BI-*`. Dynamic models are shared with `FLD-PS-02`.

**Objectives.** (i) Meet a uniformity or suspension criterion at minimum power; (ii) choose impeller flow pattern (radial vs axial) for the duty; (iii) avoid dead zones and excessive shear; (iv) transfer lab results to plant scale despite conflicting scale-up criteria [CLM-SE00068][CLM-SE00070][CLM-SE00073].

**Boundaries and out of scope.** Reactor kinetics and reactor configuration are `FLD-RE-*`; mixing-sensitive crystallization is `FLD-SE-06`; powder handling and dust safety are `FLD-TF-06`/`FLD-PS-05`. Pump and pipe hydraulics without a mixing objective are outside scope.

## B. Scientific and engineering foundations

### 1. Power number and impeller Reynolds number

Agitated-tank hydrodynamics are correlated by the power number $N_p = P/(\rho N^3 d^5)$ and impeller Reynolds number $Re = \rho N d^2/\mu$; torque measurement gives $P = 2\pi N\tau$, so $N_p$ collapses power across geometrically similar scales and fluids [CLM-SE00066]. Here $P$ is impeller power (W), $\rho$ fluid density, $N$ rotational speed (s$^{-1}$), $d$ impeller diameter, $\mu$ viscosity and $\tau$ torque. **Assumptions:** geometric similarity, single-phase, fully turbulent or explicitly laminar regime. **Engineering significance:** once $N_p(Re)$ is known, power at a new scale follows from $N$ and $d$ without re-measuring torque.

### 2. Regime dependence

In the turbulent regime $N_p$ becomes essentially independent of $Re$, whereas at low $Re$ it varies strongly with $Re$; laminar and turbulent scale-up therefore follow different rules [CLM-SE00067]. **Mechanism:** in laminar flow, viscous forces scale with $\mu N d^2$ and power with $\mu N^2 d^3$; in turbulent flow, inertial forces dominate and power scales with $\rho N^3 d^5$. Applying a turbulent rule to a viscous batch is a category error, not a small approximation.

### 3. Impeller flow pattern and shear

The Rushton disc turbine is a radial-flow, high-shear impeller widely used for gas dispersion, while pitched-blade and hydrofoil impellers are axial-flow and provide stronger pumping; radial impellers can produce segregated zones above and below the impeller [CLM-SE00068]. **Causal chain:** blade angle → radial vs axial discharge → number of circulation loops → local shear and dead-zone location. This is why high $k_L a$ can coexist with poor global homogeneity [CLM-SE00073].

### 4. Baffling

Baffles suppress tangential swirl and vortex formation, converting impeller energy into axial/radial circulation; unbaffled vessels are revisited as lower-shear alternatives when an appropriately designed impeller is used, especially for shear-sensitive products [CLM-SE00069]. **Assumptions:** standard wall baffles with appropriate width and spacing. **Significance:** the documented exception prevents treating "always baffle" as an absolute rule.

### 5. Scale-up criteria and a documented disagreement

Published scale-up exponents for specific power in suspension mixing range widely (reported from $-1$ to $0.5$); experimental work with axial impellers supports a Froude-based rule using relative particle size and concentration instead of a single universal $P/V$ exponent [CLM-SE00070]. With $Fr = N^2 d/g$, the Froude rule preserves the ratio of inertial to gravitational forces. **Engineering significance:** when sources disagree this widely, a scale-up exponent is a hypothesis to test, not a design constant [CLM-SE00070].

### 6. Experimental basis for suspension scale-up

Jirout et al. measured just-suspended agitator speeds in 290, 600 and 800 mm vessels with pitched four-blade and folded four-blade turbines at particle concentrations up to 20 vol%, and proposed a Froude-based scale-up rule for that geometry [CLM-SE00071]. **Assumptions:** those impellers, those vessel sizes and concentration range; extrapolation beyond them is not supported.

### 7. Low-shear alternatives and gas–liquid transfer

For a novel low-shear impeller, Jaszczur et al. measured power numbers roughly 6–10 times lower than a Rushton turbine at low Reynolds number and mixing efficiency (normalized pumping capacity divided by power number) up to about 10 times higher in selected configurations [CLM-SE00072]. This is one design in one vessel, not a general replacement for Rushton turbines. Gas–liquid studies show impeller choice changes both $k_L a$ and power draw, so mixing-sensitive reactions depend on local, not only global, hydrodynamics [CLM-SE00073].

### 8. Static (in-line) mixers: distributive and dispersive mixing

Static mixers create interface and homogeneity with no moving parts by splitting and recombining the flow in fixed elements. A 2022 review distinguishes distributive mixing (spatial rearrangement without droplet-size reduction) from dispersive mixing (breakup of droplets or aggregates) and places both within macro-/meso-/micromixing scales [CLM-SE00096]. Correlations for mean droplet size and pressure drop exist for liquid–liquid systems, but the review states that most predictive models are limited and cannot be generalised; pressure drop sets pumping energy and cost and is an indicator of efficacy, yet is not itself a measure of mixing quality [CLM-SE00096]. For a Kenics mixer, element aspect ratio trades mixing time against pressure drop: at $Re=100$ an aspect ratio of 2 gave about twenty times the mixing time of aspect ratio 0.2, while the low-aspect-ratio element produced a significantly larger pressure drop [CLM-SE00098]. **Engineering significance:** there is no geometry-independent "best" static mixer; selection is a constrained choice between homogeneity, pressure drop and length [CLM-SE00096][CLM-SE00098].

### 9. Powder-blend uniformity and mixing indices

For powders the objective is content uniformity at the blender outlet, which is hard to measure because sampling locations are inaccessible in a continuous blender [CLM-SE00097]. Many mixing indices have been proposed since the 1950s without a single accepted choice; a 2020 review classifies and compares them and concludes that index selection must be matched to the powder system and application, with DEM used to evaluate spatial uniformity and blade speed as a process variable [CLM-SE00097]. **Causal link:** particle-scale mechanisms (convection, shear, diffusion, segregation) determine whether an index based on concentration variance actually tracks product quality; an index appropriate for one formulation need not transfer to another [CLM-SE00097].

## C. Subfields and research topics

| Subfield ID | Name | Characteristic objects | Status |
|---|---|---|---|
| `SUB-SE-08-01` | impellers | Rushton, pitched-blade, hydrofoil, low-shear designs | Established, active |
| `SUB-SE-08-02` | baffling | wall baffles, vortex suppression, unbaffled exceptions | Established |
| `SUB-SE-08-03` | power/scale-up | $N_p$, $Re$, $P/V$, tip speed, Froude rule | Established, contested |
| `SUB-SE-08-04` | static mixers | in-line elements, low energy, no moving parts | Supported by recent reviews and performance data [CLM-SE00096][CLM-SE00098] |
| `SUB-SE-08-05` | mixing-sensitive reactions | micromixing, $k_L a$, dead zones | Active |

**Research topics (objects of study).**

- `TOP-SE-22` Impeller hydrodynamics and power characteristics: $N_p$–$Re$ regimes, radial vs axial flow, shear and pumping [CLM-SE00066][CLM-SE00068].
- `TOP-SE-23` Scale-up and multiphase mixing: conflicting criteria, just-suspended speed, gas–liquid dispersion [CLM-SE00070][CLM-SE00071].
- `TOP-SE-24` Mixing-sensitive operations and equipment diversity: local micromixing, static/jet mixing, powder mixing, low-shear alternatives [CLM-SE00074][CLM-SE00073].
- `TOP-SE-29` Static-mixer and powder-blend performance: distributive/dispersive mixing, pressure-drop trade-offs and mixing-index selection [CLM-SE00096][CLM-SE00098][CLM-SE00097].

**Representative research questions.** `QST-SE-36` (which impeller balances power, pumping and shear — partly addressed); `QST-SE-37` (reliability of $k$–$\varepsilon$ closures near impellers — open); `QST-SE-38` (valid scale-up criterion for solid suspension — partly addressed); `QST-SE-39` (gas–liquid patterns scaling from Rushton to axial impellers — open); `QST-SE-40` (predicting/controlling local micromixing — open); `QST-SE-48` (can mixing quality be inferred from static-mixer pressure drop — partly addressed); `QST-SE-49` (which mixing index predicts powder blend uniformity across systems — partly addressed).

**Established vs emerging.** Power correlations and impeller classification are established; Froude-based suspension rules and low-shear impellers are active refinements [CLM-SE00070][CLM-SE00072]. The exponent disagreement is a *documented contradiction*, while turbulence-closure reliability is an *open question*. Static mixers and powder blending now have dedicated reviews and static-mixer performance data, but no generalisable predictive correlation or universally valid mixing index (no citable data in the consulted sources for those specific generalisations).

## D. Research methods

- **Torque/power measurement** — obtains $N_p(Re)$ and pumping efficiency from shaft torque and speed [CLM-SE00066][CLM-SE00072]; limitation: requires geometrically similar lab rigs.
- **Just-suspended-speed ($N_{js}$) experiments** — visual or concentration criterion at defined solids loading [CLM-SE00071]; limitation: criterion and geometry specific.
- **MTH-001 CFD** — resolves flow patterns, shear and gas–liquid dispersion; limitation: turbulence closures near impellers are uncertain (`QST-SE-37`).
- **MTH-030 reactor experimentation / tracer homogeneity tests** — quantify mixing time and segregation; limitation: scale-specific and intrusive.
- **Static-mixer CoV / Z-factor testing** — coefficient of variation of a tracer and pressure-drop ratio quantify distributive mixing and energy cost; limitation: geometry- and Reynolds-specific, not a general correlation [CLM-SE00098][CLM-SE00096].
- **Powder mixing-index evaluation with DEM** — classifies and compares indices against spatially resolved blend uniformity; limitation: index choice remains powder-system-specific [CLM-SE00097].
- **MTH-026 rheometry** — supplies viscosity for $Re$ and power correlations; limitation: non-Newtonian and aerated systems complicate a single $\mu$.
- **MTH-006 RSM/DoE** — screens impeller type, speed and geometry; limited to the sampled domain.

## E. Technologies and engineering systems

Mechanically agitated vessels with shaft, impeller(s) and baffles; Rushton radial turbines; pitched-blade and hydrofoil axial impellers; low-shear alternatives; jet mixers; static/in-line mixers; tumbler mixers; fluidized-bed mixing [CLM-SE00074][CLM-SE00068][CLM-SE00072].

Flow-pattern schematic (schematic synthesis of cited sources, not a plant drawing):

```
Radial (Rushton):   impeller -> radial jet -> wall split -> upper + lower loops (risk of segregated zones)
Axial (pitched):    impeller -> downward flow -> single top-to-bottom circulation loop
Baffled:            tangential swirl suppressed -> energy to axial/radial circulation
Unbaffled variant:  swirl retained -> lower shear, used for shear-sensitive products with suitable impeller
```

The causal link is that flow pattern, not just power input, sets local shear and the presence of dead zones, which in turn control gas–liquid $k_L a$ and mixing-sensitive reaction selectivity [CLM-SE00073].

## F. Industrial applications

**Established commercial.** Mechanically agitated vessels are standard across the process industries for blending, suspension and gas dispersion [CLM-SE00074]; Rushton turbines remain a widely used gas-dispersion impeller [CLM-SE00068]. Static in-line mixers are established devices for mixing, heat transfer and emulsification in chemical, pharmaceutical and wastewater service, with commercial element families documented in the reviews [CLM-SE00096][CLM-SE00074]; continuous powder blending is an established pharmaceutical operation whose uniformity control is an active engineering problem [CLM-SE00097].

**Pilot/demonstration.** The suspension scale-up experiments in 290/600/800 mm vessels constitute a pilot-scale dataset for the tested geometries [CLM-SE00071]; Kenics aspect-ratio experiments provide element-scale performance data [CLM-SE00098]. no citable data in the consulted sources for a named full-scale plant validation of the proposed Froude rule or of an optimised static-mixer geometry.

**Laboratory.** Low-Reynolds impeller characterization [CLM-SE00072]; multiphase stirred-tank geometry studies [CLM-SE00068]; powder-blend index comparisons in DEM [CLM-SE00097].

**Barriers documented.** Conflicting published scale-up exponents [CLM-SE00070]; dead zones and segregated regions with radial impellers [CLM-SE00068][CLM-SE00073]; CFD closure uncertainty (`QST-SE-37`); static-mixer predictive correlations that cannot be generalised and pressure penalties for compact elements [CLM-SE00096][CLM-SE00098]; absence of a universally applicable powder-mixing index [CLM-SE00097]. Where no barrier was documented in the consulted sources, none is asserted.

## G. Current research and open problems

**Open questions:** `QST-SE-36`–`QST-SE-40` and `QST-SE-48`–`QST-SE-49`. Turbulence-closure reliability near impellers is open (`QST-SE-37`); low-shear/gas–liquid scale transfer is open [CLM-SE00073]; micromixing control is open (`QST-SE-40`); whether pressure drop alone can predict static-mixer quality and which powder index generalises are both only partly addressed [CLM-SE00096][CLM-SE00097].

**Established limitations (not open questions):** the documented spread of specific-power exponents [CLM-SE00070]; regime-dependent $N_p$ behaviour [CLM-SE00067]; radial-impeller dead zones [CLM-SE00068]; non-generalisable static-mixer correlations [CLM-SE00096]. These are measured or reviewed constraints, not questions about their existence.

## H. Recent developments and future directions

**Foundations stratum.** Harnby, Edwards & Nienow (eds.), *Mixing in the Process Industries*, 2nd ed. [SRC-SE0010] — equipment review, stirred-tank mixing, static mixers, gas–liquid dispersion and solids suspension [CLM-SE00069][CLM-SE00074].

**Recent-research stratum (≈2016–2026).** Jaszczur et al. (2020) [SRC-SE0029] provide power-number equations and low-shear impeller data [CLM-SE00066][CLM-SE00072]; Jirout et al. (2020) [SRC-SE0027] supply multi-vessel suspension data and a Froude rule [CLM-SE00071]; Böhm et al. (2019) [SRC-SE0028] discuss multiphase stirred-tank geometry and scale-up rules of thumb [CLM-SE00068]. A 2020 review classifies powder-mixing indices and DEM evaluation [SRC-SE0048][CLM-SE00097], a 2021 Kenics study quantifies the aspect-ratio/mixing-time/pressure-drop trade-off [SRC-SE0049][CLM-SE00098], and a 2022 review compiles static-mixer droplet-size and pressure-drop models [SRC-SE0047][CLM-SE00096].

**Latest stratum.** no citable data in the consulted sources for 2024–2026 original research specific to `FLD-SE-08` in the consulted SE register; the most recent retrieved sources are 2020–2022. Proposed directions — validated scale-up criteria, reliable turbulence closures, generalisable static-mixer models and micromixing control — are research directions (`QST-SE-37`, `QST-SE-38`, `QST-SE-40`, `QST-SE-48`), not demonstrated industrial outcomes.

## I. Learning and literature pathway

**Foundations (any date).** Harnby, Edwards & Nienow (eds.), *Mixing in the Process Industries*, 2nd ed., Butterworth-Heinemann, 1997, doi:10.1016/B978-0-7506-3760-2.X5020-3 [SRC-SE0010].

**Original research (recent).** Jaszczur, Młynarczykowska & Demurtas, "Effect of Impeller Design on Power Characteristics and Newtonian Fluids Mixing Efficiency in a Mechanically Agitated Vessel at Low Reynolds Numbers", *Energies* 13(3), 640 (2020), doi:10.3390/en13030640 [SRC-SE0029]. Jirout, Rieger & Ceres, "Scale-Up of Mixing Equipment for Suspensions", *Processes* 8(8), 909 (2020), doi:10.3390/pr8080909 [SRC-SE0027]. Böhm et al., "Multiphase Stirred Tank Bioreactors — New Geometrical Concepts and Scale-up Approaches", *Chemie Ingenieur Technik* (2019), doi:10.1002/cite.201900165 [SRC-SE0028].

**Recent reviews and original research.** Valdés, Kahouadji & Matar, "Current advances in liquid–liquid mixing in static mixers: A review", *Chemical Engineering Research and Design* 177, 694–731 (2022), doi:10.1016/j.cherd.2021.11.016 [SRC-SE0047]. Bhalode & Ierapetritou, "A review of existing mixing indices in solid-based continuous blending operations", *Powder Technology* 373, 195–209 (2020), doi:10.1016/j.powtec.2020.06.043 [SRC-SE0048]. Jiang, Yang & Wang, "Effect of Aspect Ratio on the Mixing Performance in the Kenics Static Mixer", *Processes* 9(3), 464 (2021), doi:10.3390/pr9030464 [SRC-SE0049].

**Gap.** no citable data in the consulted sources for a generalisable predictive static-mixer correlation, a single mixing index valid across powder systems, or a full-scale plant validation of any of the above scale-up rules in the consulted SE register.

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-TF-01` | related_to | turbulence and multiphase hydrodynamics around impellers [CLM-SE00067] |
| `FLD-RE-01` | related_to | reactor mixing and contacting [CLM-SE00073] |
| `FLD-SE-06` | related_to | micromixing affects crystallization nucleation and CSD |
| `FLD-SE-07` | related_to | solid suspension and particle handling overlap |
| `MTH-001` | uses_method | CFD of impeller flow and gas–liquid dispersion [CLM-SE00068] |
| `MTH-026` | uses_method | viscosity input to $Re$ and power correlations [CLM-SE00066] |

**Claim IDs used:** CLM-SE00066, CLM-SE00067, CLM-SE00068, CLM-SE00069, CLM-SE00070, CLM-SE00071, CLM-SE00072, CLM-SE00073, CLM-SE00074, CLM-SE00096, CLM-SE00097, CLM-SE00098.

**Uncertainty statement.** The published scale-up exponent disagreement is preserved rather than resolved [CLM-SE00070], and low-shear impeller gains come from a single geometry [CLM-SE00072]. Static-mixer performance data are element- and Reynolds-specific [CLM-SE00098] and most predictive models are explicitly non-generalisable [CLM-SE00096]; powder-mixing indices are system-dependent [CLM-SE00097]. No full-scale plant validation and no 2024–2026 field-specific source were found; those gaps are recorded as `no citable data in the consulted sources`.
