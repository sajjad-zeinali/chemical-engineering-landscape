---
id: FLD-EN-04
title: Thermal Energy Storage and Integration
domain: DOM-EN
domain_name: Energy, Environment and Sustainability
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 5
claim_count: 6
subfields_covered: 3
coverage_notes: All three assigned subfields are covered with authoritative DOE and peer-reviewed review evidence. Quantitative limits are reported only where a source gave them (solar-salt composition and operating window, silicon melting point). No thermal-conductivity or cost figures are asserted because none were retrieved.
---

# FLD-EN-04 — Thermal Energy Storage and Integration

## A. Overview and scope

This field studies the **capture, retention and recovery of thermal energy** across time and between processes. Its object is the storage medium and the storage cycle, together with the integration of that cycle into a heat-producing or heat-using plant. It is distinct from FLD-EN-01 (electrochemical storage), FLD-EN-03 (the solar/biomass source and conversion route) and FLD-PS-06 (general process heat integration/pinch analysis), though it uses the methods of the latter.

Assigned subfields: latent/sensible storage (`SUB-EN-04-01`), phase-change materials (`SUB-EN-04-02`) and thermochemical storage (`SUB-EN-04-03`). The principal classes are sensible, latent and thermochemical storage [CLM-EN00058], with molten salts, phase-change materials, cascaded latent systems and high-temperature solid media as the leading material options [CLM-EN00058].

**Out of scope:** battery and flow-battery storage (FLD-EN-01), underground thermal storage as a subsurface reservoir problem (FLD-PI-07), and the design of the power block (FLD-PS-04). **Why it matters:** concentrating solar power with storage is a documented dispatchable renewable configuration [CLM-EN00025], and molten salt is the commercially used medium in such plants [CLM-EN00021].

## B. Scientific and engineering foundations

### 1. Sensible heat storage

$$Q = m\,c_p\,\Delta T$$

`Q` stored heat (J), `m` medium mass (kg), `c_p` specific heat capacity (J kg⁻¹ K⁻¹), `ΔT` temperature swing (K). **Assumptions:** constant `c_p`, no phase change, no losses. **Significance:** energy density is set by `ρ c_p ΔT`, so raising the operating temperature is the direct route to smaller tanks — but material limits intervene. Commercially used 'solar salt' is 60 wt% NaNO₃ / 40 wt% KNO₃ [CLM-EN00021] and its practical operating window is about 290–565 °C [CLM-EN00022], bounded below by freezing and above by decomposition.

### 2. Latent heat storage

$$Q = m\,\Delta h_{\text{fus}}\quad(\text{or }m\,\Delta h_{\text{tr}})$$

for a solid–solid transition), with `\Delta h` specific latent heat (J kg⁻¹). **Assumptions:** complete phase transformation at (near) constant temperature, negligible subcooling. **Significance:** latent systems store more energy per mass over a narrow temperature band, which is why phase-change materials are investigated for high-temperature storage; a documented concept melts silicon at approximately 1400 °C and recovers latent heat on solidification, with a prototype operating from 2019 [CLM-EN00023]. Salt eutectics are examined as low-cost PCM candidates [CLM-EN00024].

### 3. Thermochemical storage

For a reversible reaction `A + heat ⇌ B`, the stored chemical energy is

$$Q = \Delta H_{\text{rxn}}\,\xi$$

with `\xi` the extent of reaction (mol) and `\Delta H_rxn` the reaction enthalpy (J mol⁻¹); the temperature dependence of equilibrium follows van't Hoff:

$$\frac{d\ln K}{dT}=\frac{\Delta H^\circ}{RT^2}$$

**Assumptions:** reversible reaction, equilibrium-controlled conversion, negligible sensible heat of the solid phases. **Significance:** because products can be stored separately at ambient temperature, thermochemical storage offers the prospect of near-lossless long-duration storage [CLM-EN00058]; the open question is whether sorbent/reaction stability survives thousands of cycles (`QST-EN-15`, open).

### 4. System integration

For a charging/discharging cycle the round-trip efficiency is

$$\eta_{\text{rt}}=\frac{Q_{\text{recovered}}}{Q_{\text{stored}}}\times 100\%$$

**Assumptions:** defined storage boundary, accounted standby losses. **Significance:** sensible two-tank systems have continuous standby losses proportional to tank surface and temperature difference; this is why material choice and temperature window dominate integration decisions [CLM-EN00021][CLM-EN00022].

## C. Subfields and research topics

| Subfield (ID) | Object | Evidence / maturity |
|---|---|---|
| Latent/sensible storage (`SUB-EN-04-01`) | Sensible media and two-tank systems | Commercial (solar salt) [CLM-EN00021] |
| Phase-change materials (`SUB-EN-04-02`) | Fusion/solid–solid transitions, salt eutectics | Pilot/prototype [CLM-EN00023] |
| Thermochemical storage (`SUB-EN-04-03`) | Reversible reactions/sorption | Mostly research-stage [CLM-EN00058] |

**Topics:** `TOP-EN-07` (molten-salt/high-temperature latent) contains `QST-EN-13` (extend the 290–565 °C window without freezing/corrosion — open) and `QST-EN-14` (when high-temperature latent beats two-tank salt — open). `TOP-EN-08` (thermochemical) contains `QST-EN-15` (cycle-stable reaction — open) and `QST-EN-16` (seasonal near-zero loss at acceptable cost — open). The 290–565 °C limitation [CLM-EN00022] is a *known engineering limitation*, deliberately kept distinct from these open questions.

## D. Research methods

- **MTH-024 TGA-FTIR** — measures decomposition onset and evolved gases of salts/PCMs; limitation: small-sample kinetics do not predict tank-scale degradation.
- **MTH-020 SEM/TEM / MTH-021 XRD** — characterize phase purity and cycling-induced morphology change. Limitation: ex-situ snapshots miss transient phases.
- **MTH-026 rheometry** — viscosity of molten salts, relevant to pumping power; limitation: high-temperature fixtures are specialised.
- **MTH-034 pinch analysis / MTH-032 TEA** — integrate storage into the plant and assess cost (FLD-PS-06 is the home of pinch analysis). Limitation: steady-state pinch does not capture time-shifting value.
- **MTH-001 CFD** — models natural convection and stratification in tanks. Limitation: turbulent buoyant flow at high Rayleigh number is difficult to validate.

## E. Technologies and engineering systems

Technologies: two-tank molten-salt systems (`TEC-006`, heat exchanger), single-tank thermocline, packed-bed latent storage, salt-eutectic PCM modules, high-temperature solid-particle/silicon systems and reversible chemical reactors. Historical progression: early parabolic troughs (SEGS I) used mineral oil as both heat-transfer and storage fluid, whereas Solar Two used molten salt [CLM-EN00025].

*Schematic synthesis of cited DOE sources:*

```text
Solar receiver/heat source → [hot salt tank ~565°C] → [steam generator] → [cold salt tank ~290°C] → receiver
Latent option: charge → melt PCM (e.g. Si ~1400°C) → discharge → solidify, recover latent heat
```

## F. Industrial applications

**Established commercial:** two-tank molten-salt storage in concentrating solar power plants using solar salt [CLM-EN00021][CLM-EN00025]. **Pilot/demonstration:** a high-temperature silicon latent-heat prototype began operating in 2019 [CLM-EN00023]; salt-eutectic PCMs remain under review [CLM-EN00024]. **Laboratory:** thermochemical/sorption storage [CLM-EN00058]. **Case study (documented):** Solar Two is the documented switch from mineral oil to molten salt [CLM-EN00025]. *Barriers documented:* freeze/decomposition window of solar salt [CLM-EN00022] and (for salt PCMs) the challenges noted in the 2024 review [CLM-EN00024]; cost figures were **no citable data in the consulted sources** and are not given.

## G. Current research and open problems

Open questions: `QST-EN-13`–`QST-EN-16`. Established limitations: solar-salt temperature window [CLM-EN00022] and the pilot (not commercial) status of high-temperature latent systems [CLM-EN00023]. Scale-up challenges: tank materials and freeze protection for molten salts [CLM-EN00021]; cycling stability for PCMs [CLM-EN00024]. Economic and safety constraints were **no citable data in the consulted sources** in the consulted set (no specific cost, toxicity or fire data retrieved) — they are not asserted.

## H. Recent developments and future directions

Recent reviews catalogue sensible, latent and thermochemical options and their deployment pathways [CLM-EN00058], while DOE assessments formalise the 60/40 solar-salt standard and its limits [CLM-EN00021][CLM-EN00022]. The high-temperature silicon prototype (2019) is the latest documented advance in latent systems [CLM-EN00023]. **Interpretive future directions:** extending salt windows and moving thermochemical storage toward seasonal duration — explicitly framed as plausible directions, not established outcomes.

## I. Learning and literature pathway

**Introductory:** U.S. DOE *Thermal Storage System — CSP Basics* (SRC-EN0017) for the solar-trough/tower history. **Authoritative:** DOE *Technology Strategy Assessment — Thermal Energy Storage* (2023, SRC-EN0014) for media and limits. **Applied:** Sandia DOE *Energy Storage Handbook* Ch.12 (SRC-EN0015) for high-temperature concepts. **Advanced review:** 2024 salt-PCM review (SRC-EN0016) and the 2026 CSP/TES review (SRC-EN0047). All entries have verifiable metadata in the source register.

## Cross-references and evidence

| Related entity (ID) | Relation type | Reason |
|---|---|---|
| FLD-EN-03 | related_to | Solar/biomass source and conversion route |
| FLD-EN-01 | related_to | Electrochemical storage as an alternative storage class |
| FLD-PS-06 | uses_method | Pinch/heat-exchanger network integration |
| FLD-MA-05 | related_to | High-temperature solid/2D materials as a materials object |
| MTH-024, MTH-026, MTH-034, MTH-032 (vocab) | uses_method | Thermal analysis, rheometry, pinch, TEA |
| TEC-006 (vocab) | employs_technology | Heat exchanger / storage tanks |
| APP-007 (vocab) | serves_application | Energy storage |

**Claim IDs used:** CLM-EN00021, CLM-EN00022, CLM-EN00023, CLM-EN00024, CLM-EN00025, CLM-EN00058. (CLM-EN00024 characterises salt-PCM challenges at medium confidence.)
