---
id: FLD-EN-01
title: Electrochemical Energy Conversion and Storage
domain: DOM-EN
domain_name: Energy, Environment and Sustainability
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 6
claim_count: 10
subfields_covered: 5
coverage_notes: "All five assigned subfields are covered and every required section has traceable evidence. Limits: no dedicated source was retrieved for membrane-electrode-assembly manufacturing detail, and quantitative durability/cost numbers are deliberately not stated where the consulted sources did not provide them."
---

# FLD-EN-01 — Electrochemical Energy Conversion and Storage

## A. Overview and scope

This field studies devices that convert chemical energy directly into electrical energy (fuel cells) or electrical energy into chemical energy and back (electrolysers and rechargeable electrochemical batteries), together with the interfacial reactions, ion-transport media and electrode architectures that make those conversions possible. Its object of study is the **electrochemical cell and its interfaces**, not the energy system in which the cell is embedded (that belongs to FLD-EN-02, FLD-EN-03 or FLD-PS-04) and not the synthesis of the catalyst as a materials-science problem in its own right (FLD-MA-03/05, FLD-RE-07).

The field's five assigned subfields are: HER/ORR/OER (`SUB-EN-01-01`), PEM/fuel cells (`SUB-EN-01-02`), redox-flow batteries (`SUB-EN-01-03`), electrolysers (`SUB-EN-01-04`) and membrane-electrode assemblies (`SUB-EN-01-05`). [CLM-EN00009] The standard engineering reference is the U.S. DOE Fuel Cell Handbook, which defines the electrochemistry, interface requirements and performance framework for the area.

**Out of scope:** hydrogen production plant design and delivered-hydrogen economics (FLD-EN-02), photovoltaic/wind generation (FLD-EN-03), thermal storage (FLD-EN-04), CO₂ electrolysis as a utilisation route (FLD-EN-05, with a cross-link here), and the fundamental surface-science development of new catalyst materials where that is the primary object (FLD-RE-03, FLD-RE-07). Membranes studied purely for separation performance belong to FLD-SE-05 (taxonomy Rule 1).

**Why it matters:** the cathode oxygen-reduction reaction is slow enough to be the principal limitation on low- and moderate-temperature fuel-cell performance [CLM-EN00002], so progress in this field directly controls the practical efficiency and cost of electrochemical energy devices. Reviews of alkaline electrocatalysis and alkaline-membrane energy technologies show that the same interfacial questions recur across both electrolysers and fuel cells [CLM-EN00003], which is why they share one field.

## B. Scientific and engineering foundations

### 1. Reaction rate and overpotential (Butler–Volmer)

For a single electron-transfer step under activation control,

$$i = i_0\left[\exp\!\left(\frac{\alpha_a nF\eta}{RT}\right)-\exp\!\left(-\frac{\alpha_c nF\eta}{RT}\right)\right]$$

- `i` — net current density (A m⁻²); `i₀` — exchange current density (A m⁻²), a measure of intrinsic interfacial reactivity; `α_a`, `α_c` — anodic/cathodic charge-transfer coefficients (dimensionless, sum ≈ 1 for a symmetric barrier); `n` — electrons transferred; `F` — Faraday constant (96 485 C mol⁻¹); `η` — overpotential (V), the deviation of electrode potential from equilibrium; `R` — gas constant; `T` — absolute temperature.
- **Assumptions:** one rate-determining charge-transfer step, no mass-transport limitation, dilute solution, planar interface, constant transfer coefficients.
- **Engineering significance:** a low `i₀` forces a large `η` for a given `i`. ORR on even platinum has a low exchange current density, which is the mechanistic reason the cathode dominates fuel-cell voltage loss [CLM-EN00002]. Alkaline media allow different catalyst families and therefore different `i₀` values [CLM-EN00003].

### 2. Equilibrium voltage (Nernst)

$$E = E^\circ - \frac{RT}{nF}\ln Q$$

`E°` is the standard potential, `Q` the reaction quotient expressed with activities of reactants/products. **Assumptions:** reversible equilibrium, ideal-solution activities, fixed temperature. **Significance:** sets the thermodynamic ceiling for a cell; all real devices deliver less because of activation, ohmic and concentration losses. Redox-flow-battery open-circuit voltage is the difference between the two couples' Nernst potentials, which is why vanadium's two couples (V²⁺/V³⁺ and VO₂⁺/VO²⁺) determine the cell voltage [CLM-EN00005].

### 3. Electrode–electrolyte interface requirement

A working electrode must be simultaneously electronically conductive, ionically connected to the electrolyte and supplied with enough electrocatalyst at the three-phase boundary; the density and nature of those regions control the attainable rate [CLM-EN00009]. This is the causal basis for membrane-electrode assembly (MEA) design: reducing catalyst loading while keeping interfacial area high is a transport-and-kinetics optimisation, not simply a materials substitution.

### 4. Decoupling energy and power in flow batteries

For a flow cell, stored charge is

$$Q_{\text{cap}} = n F V_t c$$

where `V_t` is electrolyte tank volume, `c` the redox-active concentration and `n` the electrons per species; delivered energy is `E ≈ \bar{U} Q_cap` with `\bar{U}` the mean operating voltage. **Assumptions:** complete utilisation of active species, negligible crossover and side reactions. **Significance:** energy scales with tank volume/concentration while power scales with stack area, so the two can be sized independently [CLM-EN00006]. The practical penalty is low volumetric energy density, identified as the biggest challenge of the technology [CLM-EN00007], and the electrolyte itself strongly affects cell performance and cost [CLM-EN00010].

## C. Subfields and research topics

| Subfield (ID) | Object of study | Status |
|---|---|---|
| HER/ORR/OER (`SUB-EN-01-01`) | Interfacial kinetics of hydrogen and oxygen reactions | Established core; intensively researched |
| PEM/fuel cells (`SUB-EN-01-02`) | Polymer-electrolyte fuel-cell device and stack | Commercial in niche transport/back-up; engineering maturation ongoing |
| Redox-flow batteries (`SUB-EN-01-03`) | Liquid redox couples, membranes, stacks | Pilot-to-commercial for multi-hour storage |
| Electrolysers (`SUB-EN-01-04`) | Water electrolysis cells and stacks | Commercial across alkaline/PEM; see FLD-EN-02 |
| Membrane-electrode assemblies (`SUB-EN-01-05`) | Catalyst layer, ionomer and membrane integration | Established engineering practice; active degradation research |

**Topics and questions.** `TOP-EN-01` (ORR/OER electrocatalysis) asks how overpotential can be cut without iridium/platinum (`QST-EN-01`, open) and how alkaline media change active-site structure (`QST-EN-02`, partly addressed). `TOP-EN-02` (redox-flow batteries) asks which electrolytes raise energy density without crossover (`QST-EN-03`, open) and which degradation mechanisms dominate lifetime (`QST-EN-04`, partly addressed). These are genuine open/unresolved questions, distinct from the *known engineering limitation* of low energy density [CLM-EN00007].

Established directions: platinum-group catalysts, carbon supports, alkaline and PEM cell architectures, all-vanadium chemistry developed from the 1980s onward [CLM-EN00004]. Emerging directions: non-precious alkaline catalysts [CLM-EN00003], alternative redox couples beyond vanadium [CLM-EN00005].

## D. Research methods

- **MTH-030 reactor/electrochemical-cell experimentation** — half-cell rotating-disk experiments isolate intrinsic `i₀` and transfer coefficients; full-cell tests add transport and MEA effects. Limitation: half-cell performance often fails to predict stack performance because water and ion management differ.
- **MTH-019 XPS / MTH-020 SEM-TEM / MTH-021 XRD** — determine catalyst oxidation state, particle morphology and crystal phase before/after cycling. Limitation: ex-situ characterization can miss transient active states.
- **MTH-023 FTIR** — probes adsorbed intermediates and ionomer functionality. Limitation: weak surface sensitivity without subtraction protocols.
- **MTH-031 LCA and MTH-032 TEA** — evaluate cell and stack concepts at system level (shared with FLD-EN-09). Limitation: strongly boundary-dependent.
- **MTH-028 adsorption isotherms / MTH-029 breakthrough tests** — used when porous electrodes or adsorbent-like separators are characterised; limitation: equilibrium data do not fix dynamic crossover rates.
- **Data-driven screening (MTH-017 surrogate models, MTH-018 active learning)** — used in catalyst discovery; here they are *methods*, not a separate field (taxonomy Rule 2). Limitation: training sets are small and often inconsistent across laboratories.

## E. Technologies and engineering systems

Key technologies: PEM fuel cell (`TEC-008`), electrolyser (`TEC-007`), redox-flow battery (`TEC-009`), membrane module (`TEC-003`) and packed/flow electrode contactors. A fuel cell consists of anode flow field | anode catalyst layer | polymer electrolyte membrane | cathode catalyst layer | cathode flow field; reactants are fed and product water/heat removed. A redox-flow system circulates anolyte and catholyte from external tanks through the stack, with a separator membrane preventing crossover [CLM-EN00004].

*Schematic synthesis of cited sources (CLM-EN00001, CLM-EN00004, CLM-EN00006):*

```text
Fuel cell:   H2 → [anode: H2 → 2H+ + 2e−] → H+ through electrolyte
                 → [cathode: ½O2 + 2H+ + 2e− → H2O] → power
RFB:         tank(anolyte) ⇄ pump ⇄ stack(electrode|membrane|electrode) ⇄ pump ⇄ tank(catholyte)
```

The diagram is a schematic synthesis of the cited DOE handbook and flow-battery reviews, not a reproduced figure.

## F. Industrial applications

**Established commercial:** PEM fuel cells in backup power and some transport niches, alkaline water electrolysers for industrial hydrogen (the electrolyser device belongs here; the hydrogen plant belongs to FLD-EN-02) [CLM-EN00001]. Vanadium redox-flow batteries have progressed from invention to the most-developed flow-battery chemistry [CLM-EN00004].

**Pilot/demonstration:** multi-megawatt-hour vanadium flow installations; high-temperature and alternative-couple flow batteries remain at earlier stages [CLM-EN00005].

**Laboratory:** non-precious-metal alkaline OER/ORR catalysts and new redox species are predominantly laboratory-stage [CLM-EN00003].

**Case study (documented):** the DOE Fuel Cell Handbook documents stack-level performance conventions used in fuel-cell programmes [CLM-EN00009]; the all-vanadium system is the documented example of a flow battery reaching advanced development [CLM-EN00004]. *Barriers:* low energy density [CLM-EN00007], electrolyte cost [CLM-EN00010], and catalyst cost/durability; no single source consulted documented a complete barrier list, so this is not presented as exhaustive.

## G. Current research and open problems

Open questions are listed in `QST-EN-01`–`QST-EN-04`. Established limitations are different in kind: low flow-battery energy density [CLM-EN00007] and the ORR kinetic penalty [CLM-EN00002] are *known* constraints, not unresolved questions. Scale-up challenges include keeping MEA interfacial area high at lower precious-metal loading [CLM-EN00009], and preventing crossover/degradation while increasing redox-active concentration [CLM-EN00005]. Economic constraints are documented qualitatively (electrolyte affects overall battery cost [CLM-EN00010]); specific cost figures were **no citable data in the consulted sources** in the consulted sources and are not stated. Safety is treated mainly in FLD-EN-02.

## H. Recent developments and future directions

Over the last 5–10 years, alkaline-media electrocatalysis and alkaline membrane technologies have become a major research thrust [CLM-EN00002][CLM-EN00003], and flow-battery reviews have broadened from vanadium to a wider set of redox species [CLM-EN00005]. Earlier foundational work established the all-vanadium system [CLM-EN00004]. **Plausible future directions (explicitly interpretive):** lower precious-metal MEAs, non-aqueous or hybrid redox couples, and longer-duration flow storage integrated with variable renewables. These are labelled as interpretation, not established trends.

## I. Learning and literature pathway

**Introductory:** U.S. DOE Fuel Cell Handbook, 7th ed. (SRC-EN0001) — free, system-level electrochemistry and performance. **Foundational research:** Skyllas-Kazacos et al. (2011) flow-battery review (SRC-EN0004); Pan & Wang (2015) redox-species review (SRC-EN0005). **Advanced:** Yang et al., *Chem. Rev.* 122(6) 2022 (SRC-EN0002) for alkaline electrocatalysis; the 2015 *Chem. Soc. Rev.* catalyst-design review (SRC-EN0003) for mechanistic depth; the DOE electrocatalysis progress report (SRC-EN0006) for the ORR-limitation statement. Reading order: handbook → flow-battery reviews → mechanistic reviews → DOE programme report.

## Cross-references and evidence

| Related entity (ID) | Relation type | Reason |
|---|---|---|
| FLD-EN-02 | related_to | Electrolyser/fuel-cell device vs hydrogen production, storage and system economics |
| FLD-EN-05 | related_to | CO₂ electrolysis as a utilisation route shares interfacial electrocatalysis |
| FLD-RE-03 | related_to | Electrocatalysis, photocatalysis and plasma activation of reactions |
| FLD-MA-03 / FLD-MA-05 | related_to | Catalyst/support nanomaterials and 2D materials as *materials* objects |
| FLD-SE-05 | related_to | Membrane studied for separation performance, not as an MEA component |
| MTH-019, MTH-020, MTH-021, MTH-023 (vocab) | uses_method | Catalyst and electrode characterization |
| TEC-007, TEC-008, TEC-009 (vocab) | employs_technology | Electrolyser, fuel cell, redox-flow battery |
| APP-007 (vocab) | serves_application | Energy storage |

**Claim IDs used:** CLM-EN00001, CLM-EN00002, CLM-EN00003, CLM-EN00004, CLM-EN00005, CLM-EN00006, CLM-EN00007, CLM-EN00008, CLM-EN00009, CLM-EN00010. (CLM-EN00008 underpins the interpretation in section H.)
