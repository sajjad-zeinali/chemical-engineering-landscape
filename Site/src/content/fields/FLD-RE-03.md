---
id: FLD-RE-03
title: Photocatalysis, Electrocatalysis and Plasma Catalysis
domain: DOM-RE
domain_name: Reaction Engineering and Catalysis
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 11
claim_count: 15
subfields_covered: 3
coverage_notes: "Strong coverage of foundational photoelectrochemistry, band-structure requirements, Cu CO2-reduction mechanisms and plasma-catalysis evidence including an explicit counter-source on synergy. Commercial-scale photocatalytic hydrogen production is not documented; pilot-scale panel work is cited instead."
---

# FLD-RE-03 — Photocatalysis, Electrocatalysis and Plasma Catalysis

## A. Overview and scope

This field studies reactions driven by non-conventional energy inputs — photons, electrode potential and nonthermal plasma — rather than by heat alone. Its object of study is the *activation pathway*: how energy is deposited into molecules or catalysts, which excited or charged species are formed, and how those species enter catalytic cycles to make products. It is bounded by `FLD-RE-02` (thermally driven heterogeneous catalysis) and by `FLD-EN-01` (electrochemical energy-conversion devices); a CO2 electrolyser as a device belongs to `FLD-EN-01`, while the reaction engineering of CO2 conversion on Cu belongs here.

The three subfields share a common logic: an external field creates non-equilibrium populations (electron–hole pairs, surface adsorbed intermediates, vibrationally excited molecules or radicals) that can bypass thermal kinetic or equilibrium barriers. This makes the field scientifically important for activating strongly bonded molecules such as H2O, CO2, N2 and CH4 [CLM-RE00026]. Industrially, the field is at different maturity levels: plasma ozone synthesis is commercial, photocatalytic overall water splitting is at panel/pilot scale, and CO2 electroreduction to multicarbon products is demonstrated in flow cells [CLM-RE00019] [CLM-RE00024].

**Out of scope:** thermal catalytic reactor design (`FLD-RE-02`), catalyst synthesis and deactivation (`FLD-RE-07`), fuel-cell/electrolyser device engineering (`FLD-EN-01`), and solar-energy system integration (`FLD-EN-03`).

## B. Scientific and engineering foundations

### B1. Photocatalysis: band structure sets the thermodynamic window

A semiconductor absorbs a photon when hν >= E_g, promoting an electron from the valence band to the conduction band and leaving a hole. Overall water splitting is uphill, with ΔG ≈ +237 kJ/mol; the semiconductor band edges must straddle the H+/H2 and O2/H2O potentials (1.23 V separation at standard conditions), so the minimum band gap is 1.23 eV [CLM-RE00017]. In practice a single absorber needs roughly 1.5-2.5 eV because overpotentials are required for the hydrogen evolution reaction (HER) and the oxygen evolution reaction (OER), and OER is the harder step because it is a four-electron/four-proton process forming an O–O bond [CLM-RE00017].

The 1972 Fujishima–Honda experiment is the founding demonstration: under irradiation at wavelengths shorter than about 415 nm (≈3.0 eV, the TiO2 band gap), anodic current flowed; oxygen evolved at TiO2 and hydrogen at a Pt electrode connected through an external circuit [CLM-RE00016]. **Mechanism → consequence:** band-gap excitation creates holes that oxidise water at TiO2 while electrons reduce water at Pt; this is why a two-electrode photoelectrochemical cell can split water without an external bias under sufficient illumination.

### B2. Electrocatalysis: potential controls intermediate binding

At an electrode, the applied potential sets the free energy of electron-transfer steps. For CO2 reduction, CO2 is first reduced to CO or formate; on Cu, adsorbed CO can undergo C–C coupling to ethylene and ethanol. Copper is unique among heterogeneous catalysts in producing these hydrocarbon/alcohol products with useful Faradaic efficiency [CLM-RE00020].

The C–C coupling step is mechanistically contested. The conventional description is CO dimerisation; a 2025 study using a high-pressure, high-temperature cell reports a change to a Fischer–Tropsch-like chain-growth mechanism above about 125 °C and elevated pressure [CLM-RE00021]. Site heterogeneity adds further complexity: isotope-labelling work found product-specific sites on oxide-derived Cu (ethanol/acetate vs ethylene vs 1-propanol) but not on polycrystalline or oriented Cu [CLM-RE00022], while a 2023 study distinguished CuCO2 sites favouring CO2-to-CO from CuCO sites favouring further CO reduction, with CO on CuCO at least six times more active toward C2+ products [CLM-RE00023]. These are not mutually exclusive; they differ in catalyst preparation and operating conditions, and both are retained.

### B3. Plasma catalysis: non-equilibrium activation

Nonthermal plasmas have electron temperatures typically 0.01-16 eV, comparable to bond dissociation and ionisation energies, while the bulk gas remains much cooler [CLM-RE00025]. Energetic electrons generate radicals, ions, excited molecules and photons; vibrationally excited molecules can adsorb and react with lower barriers than ground-state molecules. This explains how N2 dissociation or CO2 splitting can be promoted at low bulk temperature [CLM-RE00026] [CLM-RE00027].

However, the field contains a live disagreement. System-specific individual experiments reported in a 2021 review (and disputed in parts of the literature; see the registered counter-source on plasma synergy) exceed thermal equilibrium (e.g., 25.5% vs 22% at 400 °C for reverse water–gas shift over Au/CeO2) and large temperature reductions for methanation (70% conversion, 96% CH4 yield at ~150 °C versus >350 °C thermally) [CLM-RE00027]. A 2025 critical review argues that such synergy cannot yet be unambiguously attributed to plasma–surface interaction because plasma-induced overheating has not been ruled out, and that surface hydrogenation/desorption steps still require elevated temperature once the plasma has activated the reactant [CLM-RE00029]. Whitehead's framing — plasma catalysis as conventional catalysis perturbed by a discharge, often locally — provides a neutral description compatible with both positions [CLM-RE00028].

## C. Subfields and research topics

| Subfield (from `fields.json`) | Scope | Evidence |
|---|---|---|
| `SUB-RE-03-01` photocatalytic water splitting | Particulate and photoelectrochemical H2 production | [CLM-RE00016] [CLM-RE00017] [CLM-RE00018] |
| `SUB-RE-03-02` electrocatalytic CO2 reduction | Cu catalysts, C-C coupling, flow cells | [CLM-RE00020] [CLM-RE00022] [CLM-RE00024] |
| `SUB-RE-03-03` plasma-driven reactions | N2, CO2, CH4 activation; VOC abatement | [CLM-RE00025] [CLM-RE00026] [CLM-RE00029] |

Topics/questions in `this collection`: `TOP-RE-05` (`QST-RE-07`, `QST-RE-08`), `TOP-RE-06` (`QST-RE-09`, `QST-RE-10`, `QST-RE-11`), `TOP-RE-07` (`QST-RE-12`, `QST-RE-13`).

**Open questions** include whether a single photocatalyst can combine a narrow gap with correct band edges (`QST-RE-07`) and whether plasma synergy is genuine (`QST-RE-12`). **Established limitations** include the reproducibility problem in photocatalysis [CLM-RE00018] and the contested attribution of plasma synergy [CLM-RE00029].

## D. Research methods

- **Photocatalytic activity measurement** (`MTH-030` adapted reactor experimentation; `MTH-027` chromatography for H2/O2 quantification): the 2023 Methods Primer documents pitfalls and best practice; limitation is false positives from inadequate controls [CLM-RE00018].
- **Spectroelectrochemistry and operando characterization** (`MTH-019` XPS, `MTH-023` FTIR, `MTH-022` NMR where used): identify adsorbed intermediates and oxidation state; limitation is that operando conditions differ from operando-relevant industrial current densities [CLM-RE00022] [CLM-RE00024].
- **Isotope labelling** (`MTH-022` NMR / mass-spectrometric detection): 13CO/12CO2 experiments distinguish product-specific sites [CLM-RE00022].
- **Electrochemical cell testing** (`TEC-007` electrolyser flow cells): current density and Faradaic efficiency are the key metrics [CLM-RE00024].
- **Plasma diagnostics and modelling** (`MTH-001` CFD, `MTH-005` DNS/LES where applied): measure electron temperature and species distributions; limitation is spatial/temporal inhomogeneity across scales [CLM-RE00025] [CLM-RE00028].

## E. Technologies and engineering systems

Technologies: `TEC-010` photocatalytic reactor (slurry, immobilised panel, panel array), `TEC-007` electrolyser (H-cell, flow cell, gas-diffusion electrode), dielectric-barrier-discharge and other nonthermal plasma reactors, often with catalyst packed or coated in the discharge zone [CLM-RE00019] [CLM-RE00024] [CLM-RE00026].

Schematic energy-input chain (synthesis of cited sources):

```
photon / electrode potential / plasma electrons
   -> excited charges, adsorbates or radicals
   -> surface elementary steps
   -> products (H2, O2, CO, C2+, NH3, syngas)
```

Photocatalyst panels of 1 × 1 m containing SrTiO3:Al sheets have been demonstrated, illustrating the move from powder suspensions to immobilised scalable reactors [CLM-RE00019]. Cost target for such systems is at most about USD 102 per square metre [CLM-RE00019].

## F. Industrial applications

**Established commercial:** plasma synthesis of ozone is documented as commercially realised, with mechanistic understanding needed for scale-up (SRC-RE0041); catalytic converters and emissions control are served by catalytic rather than plasma routes in the consulted sources [CLM-RE00064].

**Pilot/demonstration:** 1 × 1 m photocatalyst water-splitting panels [CLM-RE00019]; plasma-assisted CO2 methanation and RWGS studies at laboratory-to-pilot scale [CLM-RE00027].

**Laboratory:** TiO2 photoelectrochemical water splitting [CLM-RE00016]; Cu CO2 reduction in flow cells reaching 1.6 A/cm2 and ~80% C2+ Faradaic efficiency [CLM-RE00024]; plasma N2/CO2/CH4 activation studies [CLM-RE00026].

**Barriers:** low quantum efficiency in photocatalysis [CLM-RE00017]; reproducibility and false positives [CLM-RE00018]; disputed plasma synergy and surface kinetic barriers [CLM-RE00029]; cost and durability of flow-cell electrolysers — `no citable data in the consulted sources` for quantified durability data here.

## G. Current research and open problems

Open questions: `QST-RE-07` through `QST-RE-13`. The most consequential scientific disagreement is the origin of plasma synergy [CLM-RE00029] versus [CLM-RE00027]; both are retained with their scopes. The Cu active-site question is also unresolved in the sense that different preparations give different site distributions [CLM-RE00022] [CLM-RE00023].

Established limitations: thermodynamic band-gap and band-edge constraints [CLM-RE00017]; the need for rigorous measurement protocols [CLM-RE00018]; economic cost ceiling for solar-H2 systems [CLM-RE00019]. Safety, scale-up and regulatory constraints were not documented in the consulted sources for this field — `no citable data in the consulted sources`.

## H. Recent developments and future directions

**Foundations:** Fujishima–Honda 1972 [CLM-RE00016]; band-structure theory.
**Recent research (5-10 years):** large-area particulate photocatalyst panels and cost targets (2019) [CLM-RE00019]; product-specific Cu sites (2019) [CLM-RE00022] and distinct-site evidence (2023) [CLM-RE00023]; flow-cell performance at 1.6 A/cm2 (2020) [CLM-RE00024]; nonthermal plasma review (2019) [CLM-RE00026] and critical synergy assessment (2025) [CLM-RE00029].
**Latest advances:** high-temperature/pressure chain-growth mechanism on Cu (2025) [CLM-RE00021]; Methods Primer for reproducibility (2023) [CLM-RE00018].

Future directions, labelled as reasoned extrapolation: tandem/Z-scheme absorbers to decouple light absorption from redox potential; operando site-resolved electrocatalysis under industrial current density; plasma reactors designed so that surface steps, not only activation, are promoted. These are not presented as established results.

## I. Learning and literature pathway

**Foundational research:** Fujishima & Honda (1972) [CLM-RE00016] (SRC-RE0007).
**Reviews:** Hisatomi & Domen (2019) on reaction systems and cost [CLM-RE00019] (SRC-RE0008); Nitopi et al. (2019) Chem. Rev. on Cu CO2 reduction [CLM-RE00020] (SRC-RE0013); Gao et al. (2019) on catalyst/electrolyte design [CLM-RE00024] (SRC-RE0012); Mehta et al. (2019) on plasma activation [CLM-RE00026] (SRC-RE0010); Whitehead (2019) for a neutral framing [CLM-RE00028] (SRC-RE0011).
**Methods and user practice:** Nature Reviews Methods Primers (2023) [CLM-RE00018] (SRC-RE0009); Carreon tutorial [CLM-RE00025] (SRC-RE0041).
**Latest primary research:** 2023 distinct-sites study [CLM-RE00023] (SRC-RE0015); 2025 chain-growth study [CLM-RE00021] (SRC-RE0046); 2025 critical synergy review [CLM-RE00029] (SRC-RE0043).
**Introductory → advanced:** start with the band-edge argument [CLM-RE00017], then compare Cu product distributions across site-structure studies [CLM-RE00022] [CLM-RE00023], then evaluate the plasma-synergy dispute against both reviews [CLM-RE00027] [CLM-RE00029].

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-RE-02` Heterogeneous Catalysis | related_to | surface steps are shared; activation mode differs [CLM-RE00028] |
| `FLD-EN-01` Electrochemical Energy Conversion | related_to | electrolyser device and MEA engineering [CLM-RE00024] |
| `FLD-EN-05` Carbon Capture, Utilization and Storage | related_to | CO2 conversion to fuels/chemicals [CLM-RE00020] |
| `FLD-EN-02` Hydrogen Technologies | related_to | solar hydrogen [CLM-RE00019] |
| `FLD-MA-04` Porous and Framework Materials | related_to | MOF-supported plasma catalysts cited in review [CLM-RE00027] |
| `TEC-010`, `TEC-007` | employs_technology | photocatalytic reactor, electrolyser [CLM-RE00019] [CLM-RE00024] |
| `MTH-019`, `MTH-023`, `MTH-022` | uses_method | operando and isotopic characterization [CLM-RE00022] |
| `APP-001` green hydrogen; `APP-002` CO2 utilization | serves_application | [CLM-RE00019] [CLM-RE00020] |

**Claim IDs used:** CLM-RE00016, CLM-RE00017, CLM-RE00018, CLM-RE00019, CLM-RE00020, CLM-RE00021, CLM-RE00022, CLM-RE00023, CLM-RE00024, CLM-RE00025, CLM-RE00026, CLM-RE00027, CLM-RE00028, CLM-RE00029.
