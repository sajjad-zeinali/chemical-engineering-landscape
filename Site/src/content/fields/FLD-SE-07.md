---
id: FLD-SE-07
title: Mechanical Separations, Filtration and Drying
domain: DOM-SE
domain_name: Separation Processes and Unit Operations
taxonomy_version: "1.0"
status: PARTIAL
last_reviewed: 2026-12-12
source_count: 7
claim_count: 11
subfields_covered: 6
coverage_notes: "All six SUB-SE-07-* subfields are covered with governing mechanisms and variables; two post-2014 sources now supply cross-flow filtration mechanism detail and a named semi-pilot case (olive-mill wastewater). Remaining gaps: no full-scale plant dataset for a named mechanical-separation installation, no quantitative washing/dryer energy case, and no post-2014 source for centrifugation, cyclones or evaporation beyond the cross-flow literature."
---

# FLD-SE-07 — Mechanical Separations, Filtration and Drying

## A. Overview and scope

This field removes liquid from solids or separates particles from fluids by mechanical and thermal means: filtration, centrifugation, cyclone separation, drying, evaporation and size enlargement. The separation is driven by a pressure gradient, a body force (gravity or centrifugal) or a temperature-driven phase change rather than by a second separating phase [CLM-SE00058][CLM-SE00060][CLM-SE00061]. It is the downstream half of most solids processes: crystallization (`FLD-SE-06`) produces the particles, and this field recovers, washes and dries them [CLM-SE00054].

**Role in Chemical Engineering.** Particle mechanics and multiphase flow come from `FLD-TF-06` and `FLD-TF-01`; heat and mass transfer for drying and evaporation from `FLD-TF-02`. Heat integration with multiple-effect evaporation links to `FLD-PS-06`. Membrane-based cross-flow filtration is treated in `FLD-SE-05`, with the overlap at the equipment level [CLM-SE00063].

**Objectives.** (i) Achieve target cake moisture or product dryness at minimum energy; (ii) choose the separator that exploits the available size/density difference; (iii) avoid counterproductive operating changes (e.g. over-compressing a cake); (iv) integrate dewatering with upstream particle formation and downstream handling [CLM-SE00059][CLM-SE00062].

**Boundaries and out of scope.** Membrane separation processes are `FLD-SE-05`; crystallization reactions and CSD control are `FLD-SE-06`; reactor cyclones and fluidized-bed reactors are `FLD-RE-*`. Dust explosion and occupational safety are covered under process safety (`FLD-PS-05`) rather than here.

## B. Scientific and engineering foundations

### 1. Cake filtration resistance

Cake filtration resistance is the sum of medium and cake resistance; because cake resistance grows with deposited solids per unit area, filtrate rate declines with time at constant pressure drop, or pressure must rise at constant rate [CLM-SE00058]. The Darcy-law form is

$$\frac{dV}{dt} = \frac{A\,\Delta P}{\mu\left(\alpha\,c\,\frac{V}{A} + R_m\right)},$$

where $V$ is filtrate volume, $t$ time, $A$ filter area, $\Delta P$ applied pressure difference, $\mu$ filtrate viscosity, $\alpha$ specific cake resistance (m kg$^{-1}$), $c$ solids concentration in the feed (kg m$^{-3}$) and $R_m$ medium resistance (m$^{-1}$). **Assumptions:** laminar flow, uniform cake, constant $\alpha$. **Engineering significance:** the denominator grows with $V/A$, so a filtration that looks adequate at the start slows down — a causal reason to use constant-rate control or precoat/body aid.

### 2. Compressible cakes

Compressible filter cakes decrease in porosity and increase in specific resistance as pressure drop rises, so simply increasing pressure can reduce throughput; preconditioning by flocculation or filter aids alters cake structure instead [CLM-SE00059]. A common representation is $\alpha = \alpha_0(\Delta P)^n$ with $n$ a compressibility index ($n=0$ for an incompressible cake). **Assumptions:** empirical power law over the operating range. **Significance:** it reverses the intuitive "more pressure, more flow" rule and motivates cake-conditioning research (`QST-SE-31`).

### 3. Centrifugal and cyclone separations

Centrifugal and cyclone separations exploit density difference and body forces; settling velocity in a centrifugal field scales with particle diameter squared and density difference, setting the cut size and throughput trade-off [CLM-SE00060]. Using Stokes form $v_t = d_p^2(\rho_p-\rho_f)\,a/(18\mu)$, $d_p$ is particle diameter, $\rho_p$ and $\rho_f$ particle and fluid densities, $a$ the acceleration ($g$ in gravity settling, $\omega^2 r$ in a centrifuge) and $\mu$ fluid viscosity. **Assumptions:** small Reynolds number, dilute suspension, spherical particles. **Significance:** the $d_p^2$ dependence explains why fine particles require high acceleration and why cut size improves at the cost of energy and wear.

### 4. Drying rate periods

Drying proceeds through a constant-rate period controlled by surface vaporization and a falling-rate period controlled by internal moisture diffusion or capillary flow; the critical moisture content marks the transition and determines dryer residence time [CLM-SE00061]. **Mechanism:** while the surface is saturated, external heat/mass transfer limits the rate; once it dries below the critical content, internal transport limits it. The governing mechanism for a given microstructure is still an open question (`QST-SE-33`).

### 5. Cross-flow filtration

Cross-flow filtration sweeps the membrane or filter surface tangentially to limit cake build-up, linking mechanical filtration with membrane operation [CLM-SE00063]. The causal trade-off is extra pumping energy versus reduced cake resistance and longer run length; when cross-flow beats dead-end filtration for fine or biological suspensions is only partly addressed (`QST-SE-32`). A 2020 review updates the mechanism: single-mechanism fouling fits are inferior to models that combine intermediate pore blocking with cake filtration, and the *threshold flux* marks the boundary below which cake build-up is negligible and above which cake filtration dominates [CLM-SE00094]. The same review reports a cited water-treatment comparison in which cross-flow remained stable at 100 LMH while dead-end mode saved energy at 60–80 LMH, so the answer to `QST-SE-32` depends on the operating flux and feed rather than on a universal ranking [CLM-SE00094]. Unsteady shear is identified as a mitigation route that reduces concentration polarisation and fouling [CLM-SE00094].

### 6. Evaporation and multiple effects

Evaporation concentrates solutions by boiling; arranging effects in series lets vapour from one stage heat the next, reducing steam consumption at the cost of more equipment and larger total temperature-driving-force requirements [CLM-SE00064]. The gain is therefore bought with capital and with the available temperature drop across the train.

### 7. Size enlargement

Particle size enlargement and agglomeration are explicit unit operations used to improve handling, dust control and downstream separation of fine solids [CLM-SE00065]. Agglomeration changes the effective $d_p$ in the settling relation above, connecting it back to subfield 3.

## C. Subfields and research topics

| Subfield ID | Name | Characteristic objects | Status |
|---|---|---|---|
| `SUB-SE-07-01` | filtration | cake/medium resistance, compressibility, washing, cross-flow | Established, active |
| `SUB-SE-07-02` | centrifugation | cut size, G-force, scroll/disc/basket machines | Established |
| `SUB-SE-07-03` | cyclones | cut diameter, pressure drop, vortex finder | Established |
| `SUB-SE-07-04` | drying | constant/falling rate, critical moisture, dryer selection | Established, active |
| `SUB-SE-07-05` | evaporation | multiple effects, vapour recompression, heat integration | Established |
| `SUB-SE-07-06` | agglomeration | granulation, briquetting, dust control | Established |

**Research topics (objects of study).**

- `TOP-SE-19` Cake filtration physics and filter selection [CLM-SE00058][CLM-SE00059].
- `TOP-SE-20` Drying rate periods and energy intensity [CLM-SE00061][CLM-SE00062].
- `TOP-SE-21` Integrated particulate solid–fluid separations — sedimentation, centrifugation, cyclones, evaporation and agglomeration in one solids flowsheet [CLM-SE00060][CLM-SE00064][CLM-SE00065].

**Representative research questions.** `QST-SE-31` (predict compressible-cake resistance from particle properties — open); `QST-SE-32` (when cross-flow beats dead-end filtration — partly addressed); `QST-SE-33` (which internal moisture mechanism controls the falling-rate period — open); `QST-SE-34` (recoverable drying energy across dryer types — partly addressed); `QST-SE-35` (design crystallization/filtration/centrifugation/drying as one flowsheet — open).

**Established vs emerging.** All six subfields are established unit operations; the active questions concern prediction, integration and energy recovery. Cross-flow has moved from scope-level mention to a documented mechanism/data pair [CLM-SE00094][CLM-SE00095]; `QST-SE-32` remains partly addressed because the cross-flow advantage is flux- and feed-dependent. A *known limitation* is cake compressibility [CLM-SE00059] and drying energy intensity [CLM-SE00062]; an *open question* is the internal transport mechanism in a given product (`QST-SE-33`).

## D. Research methods

- **Filter-leaf and pilot filtration tests** — measure $\alpha$, $R_m$ and cake compressibility; limitation: small-area tests may not reproduce industrial cake formation [CLM-SE00058][CLM-SE00059].
- **Cross-flow flux-decline and Hermia-model fitting** — fits single- and multistage pore-blocking/cake models to measured permeate flux and quantifies cleaning efficiency; limitation: fitted mechanism is membrane-, feed- and pressure-specific [CLM-SE00095][CLM-SE00094].
- **Drying-rate curves (gravimetric)** — locate the critical moisture content and rate periods; limitation: lab-scale heat transfer differs from production dryers [CLM-SE00061].
- **MTH-026 rheometry / particle-size analysis** — characterize slurry and cake-forming properties; characterization, not a direct throughput prediction.
- **MTH-020 SEM–TEM / MTH-021 XRD** — cake microstructure and solid form; supports mechanism identification [CLM-SE00061].
- **MTH-001 CFD** — resolves cyclone flow and dryer gas–solid contact; limitation: closure models for turbulence and drag.
- **MTH-034 pinch analysis** — targets heat recovery around evaporator trains; does not size the evaporator itself [CLM-SE00064].
- **MTH-032 TEA** — compares dryer and evaporation options on total cost; sensitive to energy-price assumptions [CLM-SE00062].

## E. Technologies and engineering systems

Filter presses and rotary vacuum filters; centrifuges (scroll, disc, basket); cyclones; tray, belt, spray and fluid-bed dryers (`TEC-001` fluidized/spouted bed); multiple-effect evaporators and heat exchangers (`TEC-006`); granulators and agglomerators [CLM-SE00065][CLM-SE00061][CLM-SE00064].

Schematic synthesis of cited sources (not a plant drawing):

```
Slurry -> [filter or centrifuge] -> wet cake -> [washer] -> [dryer] -> dry product
Filtrate / centrate -> clarification -> recycle or treatment
Cyclone: gas+solids -> [tangential inlet] -> solids underflow | cleaned gas overflow
Evaporation: feed -> effect 1 -> effect 2 -> ... (vapour of n heats n+1)
```

The causal link across the train is that upstream particle size (from `FLD-SE-06`) sets $\alpha$ and cut size, which set filter/centrifuge duty, which sets the moisture load entering the dryer [CLM-SE00054][CLM-SE00058].

## F. Industrial applications

**Established commercial.** Dewatering, drying and evaporation are widely encountered unit operations; drying is described as one of the most energy-intensive, so dryer selection and heat recovery dominate operating cost and product quality [CLM-SE00062]. Reference processes include crystallization downstream handling (`FLD-SE-06`) and bulk-solid processing.

**Pilot/demonstration.** A named semi-pilot case now exists: cross-flow microfiltration of olive-mill wastewater compared PVDF, zirconia and alpha-alumina membranes at transmembrane pressures up to 1.7 bar, with alpha-alumina reaching 35.4 ± 1.6 L m−2 h−1 at 1.2 bar, zirconia giving the best cleaning efficiency (74%) and PVDF performing poorly (5.3 L m−2 h−1; 8% cleaning efficiency) [CLM-SE00095]. This is a semi-pilot study on a real industrial effluent, not a full-scale plant guarantee; no citable data in the consulted sources remains for a named full-scale mechanical-separation installation with a complete performance dataset.

**Laboratory.** Cake compressibility and drying-period measurements [CLM-SE00059][CLM-SE00061]; cross-flow flux-decline and fouling-model fitting on real and model suspensions [CLM-SE00094][CLM-SE00095].

**Barriers documented.** Compressible-cake resistance can rise with pressure [CLM-SE00059]; drying is highly energy-intensive [CLM-SE00062]; multiple-effect evaporation needs greater temperature driving force and more equipment [CLM-SE00064]; membrane material choice strongly changes flux and cleanability in cross-flow service [CLM-SE00095]. Where no barrier was documented, none is asserted.

## G. Current research and open problems

**Open questions:** `QST-SE-31`–`QST-SE-35`. Predicting compressible-cake resistance from particle properties without pilot tests is open [CLM-SE00059]; the falling-rate transport mechanism depends on an unidentified microstructure-specific path [CLM-SE00061]; integrated solids-flowsheet design remains open [CLM-SE00054].

**Established limitations (not open questions):** cake compressibility [CLM-SE00059], the $d_p^2$ scaling penalty for fine particles [CLM-SE00060], and drying energy intensity [CLM-SE00062]. These are known constraints that research must work around, not unresolved questions about whether they exist.

## H. Recent developments and future directions

**Foundations stratum.** Coulson & Richardson Vol. 2 [SRC-SE0012] provides particle motion, sedimentation, filtration (including compressible cakes and cross-flow), centrifugal separation and drying; Treybal [SRC-SE0003] and Seader et al. [SRC-SE0001] give the separation-process context; Barron [SRC-SE0011] covers low-temperature equipment adjacent to cold-service solids handling.

**Recent-research stratum (≈2016–2026).** The *Handbook of Industrial Drying*, 4th ed. (2014) [SRC-SE0013] — just outside the usual window — includes CFD simulation, heat-pump drying and sludge-drying chapters, indicating active methodological development [CLM-SE00062]. A 2020 crossflow-microfiltration review [SRC-SE0045] supplies threshold-flux and combined-fouling-model reasoning [CLM-SE00094], and a 2022 semi-pilot study [SRC-SE0046] supplies membrane-material performance data on a real wastewater [CLM-SE00095]. no citable data in the consulted sources remains for post-2014 sources on centrifugation, cyclones and evaporation within this register.

**Latest stratum.** no citable data in the consulted sources for 2024–2026 original research specific to `FLD-SE-07`; the newest retrieved field-specific sources are 2020 and 2022. Directions such as heat-recovery/heat-pump drying and integrated solids-flowsheet design are stated as open questions (`QST-SE-34`, `QST-SE-35`), not as demonstrated savings; unsteady-shear fouling mitigation is a review-identified direction [CLM-SE00094].

## I. Learning and literature pathway

**Foundations (any date).** Coulson & Richardson's *Chemical Engineering Volume 2: Particle Technology and Separation Processes*, 5th ed., Butterworth-Heinemann, 2002 [SRC-SE0012] — the primary source for the equations and mechanisms above. Treybal, *Mass-Transfer Operations*, 3rd ed., McGraw-Hill, 1980 — drying and mechanical separations context [SRC-SE0003]. Seader, Henley & Roper, *Separation Process Principles*, 3rd ed., Wiley, 2011 — evaporation and separation selection [SRC-SE0001]. Barron, *Cryogenic Systems*, 2nd ed., OUP, 1985 — low-temperature equipment adjacency [SRC-SE0011].

**Advanced.** Mujumdar (ed.), *Handbook of Industrial Drying*, 4th ed., CRC Press/Taylor & Francis, 2014 — fundamentals, dryer classification and selection, transport properties, CFD, heat-pump and sludge drying [SRC-SE0013].

**Recent reviews and case data.** Chew, Kilduff & Belfort, "The behavior of suspensions and macromolecular solutions in crossflow microfiltration: An update", *Journal of Membrane Science* 601, 117865 (2020), doi:10.1016/j.memsci.2020.117865 — fouling models, threshold flux and module modernisation [SRC-SE0045]. Poerio et al., "Identification of fouling mechanisms in cross-flow microfiltration of olive-mills wastewater", *Journal of Water Process Engineering* 49, 103058 (2022), doi:10.1016/j.jwpe.2022.103058 — semi-pilot cross-flow data [SRC-SE0046].

**Gap.** no citable data in the consulted sources for a recent (2020–2026) review dedicated to filtration/drying intensification outside cross-flow microfiltration, and for post-2014 sources on centrifugation, cyclones and evaporation in the consulted SE register; the pathway therefore rests on the handbooks above for those subfields.

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-TF-06` | related_to | particle technology and powder handling [CLM-SE00060] |
| `FLD-SE-06` | related_to | CSD governs filtration, washing and drying [CLM-SE00054] |
| `FLD-SE-05` | related_to | cross-flow filtration and membrane overlap [CLM-SE00063] |
| `FLD-PS-06` | related_to | heat integration around evaporator trains [CLM-SE00064] |
| `TEC-001` | employs_technology | fluidized/spouted-bed dryer and agglomerator [CLM-SE00061] |
| `TEC-006` | employs_technology | heat exchanger for evaporation/drying duty [CLM-SE00064] |
| `MTH-034` | uses_method | pinch analysis for evaporation heat recovery [CLM-SE00064] |

**Claim IDs used:** CLM-SE00058, CLM-SE00059, CLM-SE00060, CLM-SE00061, CLM-SE00062, CLM-SE00063, CLM-SE00064, CLM-SE00065, CLM-SE00094, CLM-SE00095; CLM-SE00054 is used for a cross-field link to `FLD-SE-06`.

**Uncertainty statement.** Most quantitative relationships here are scaling laws or textbook mechanisms, not plant measurements; the cross-flow fluxes and cleaning efficiencies are semi-pilot measurements on one effluent and three membrane materials [CLM-SE00095]. Compressibility exponents, critical moisture contents and cut sizes remain system-specific and no uncited numeric values are asserted. No full-scale plant dataset, no quantitative dryer-energy case and no post-2014 sources for centrifugation, cyclones or evaporation were found; these gaps are recorded as `no citable data in the consulted sources`.
