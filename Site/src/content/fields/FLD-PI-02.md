---
id: FLD-PI-02
title: Enhanced Oil Recovery and Improved Recovery
domain: DOM-PI
domain_name: Petroleum, Minerals and Heavy Process Industries
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 3
claim_count: 20
subfields_covered: 5
coverage_notes: "All five assigned SUB-PI-02 subfields covered. Wettability-alteration and low-salinity mechanisms are documented as debated rather than settled; a 5-20% OOIP increment is a source-reported range, not a universal expectation. Formation-damage coupling is cross-referenced to FLD-PI-04 rather than duplicated."
---

# FLD-PI-02 — Enhanced Oil Recovery and Improved Recovery

## A. Overview and scope

Enhanced oil recovery (EOR) studies how injected fluids and energy change the displacement of oil that remains after primary and waterflood production. Its object of study is the *displacement process in the reservoir*: the coupled interplay of interfacial tension, wettability, viscosity/mobility ratio, phase behaviour and heterogeneity. It is therefore a sub-discipline of multiphase flow in porous media with an additional chemical/thermal dimension [CLM-PI00019][CLM-PI00024].

The field's objectives are to (i) explain mobilisation of residual oil at the pore scale, (ii) improve macroscopic sweep at the field scale, (iii) design injection slugs and fluids that survive reservoir temperature, salinity and adsorption, and (iv) account for damage and economic constraints [CLM-PI00025][CLM-PI00028][CLM-PI00033]. EOR matters because much of the original oil in place remains after conventional production, and because several EOR schemes also provide CO₂ sequestration [CLM-PI00030][CLM-PI00021].

**Boundaries.** Governing porous-media flow is `FLD-PI-01`; the chemistry of surfactants and polymers as materials belongs to `FLD-MA-01`/`FLD-MA-07`; the surface thermodynamics of IFT and wettability to `FLD-TF-03`; gas processing and amine treating to `FLD-PI-05`; in-reservoir conversion of heavy oil to `FLD-PI-06`; CO₂ storage as an application to `FLD-EN-05`. Chemical/thermal recovery that primarily upgrades the oil's molecular weight is treated in `FLD-PI-06` and cross-referenced here [CLM-PI00036].

**Explicitly out of scope:** reservoir simulation algorithm development (`FLD-EM-02`, `FLD-PI-01`), well completion/stimulation design (`FLD-PI-04`), and project economics rankings (none are produced in this taxonomy).

## B. Scientific and engineering foundations

### B.1 Displacement efficiency, sweep efficiency and the mobility ratio

Recovery is the product of microscopic displacement efficiency and macroscopic sweep efficiency. WAG was introduced specifically to control injected-gas mobility and stabilise the displacement front, thereby attacking the sweep term, while gas flooding itself leaves less bypassed oil and can lower residual oil saturation in three-phase zones [CLM-PI00019][CLM-PI00020]. A mobility ratio $M$ comparing displacing and displaced phase mobilities governs frontal stability:

$$
M = \frac{\lambda_{\text{displacing}}}{\lambda_{\text{displaced}}} = \frac{k_{r,d}/\mu_d}{k_{r,o}/\mu_o}
$$

**Assumptions:** incompressible or slightly compressible flow, local relative permeability concept. **Significance:** $M>1$ favours viscous fingering and bypassing; polymer flooding adds viscosity to the aqueous phase so $M$ falls and the swept volume rises [CLM-PI00025]. This is a causal chain, not merely a correlation.

### B.2 Capillary forces and IFT reduction

The trapping of oil ganglia is governed by capillary number $N_c = \mu v/\gamma_{ow}$ (viscous versus capillary forces). Surfactants lower oil–water interfacial tension $\gamma_{ow}$ and can form microemulsions, raising $N_c$ and mobilising trapped oil [CLM-PI00024]. Alkali–surfactant–polymer systems add alkalinity to generate in-situ surfactant, but alkali causes formation fouling; alkali-free SP flooding was developed to avoid that damage [CLM-PI00026]. A review argues that emulsification capacity, not only equilibrium IFT, governs displacement in heterogeneous/heavy oils — so screening on IFT alone can mislead [CLM-PI00034].

### B.3 Wettability alteration and low-salinity effects

Low-salinity water injection is reported to alter rock wettability and to promote ion exchange and geochemical reactions at the brine/rock/oil interface [CLM-PI00023]. The exact dominant mechanism — wettability change, fines mobilisation, pH shift or ion exchange — remains debated; this is preserved as an open question rather than resolved [CLM-PI00023]. Hybrid low-salinity surfactant flooding combines wettability alteration with IFT reduction and is reported to reduce surfactant adsorption losses on rock surfaces [CLM-PI00035].

### B.4 Foam as a mobility-control fluid

Foam is gas dispersed in a surfactant-containing liquid; lamellae create an apparent viscosity that lowers gas mobility and reduces gravity segregation and sensitivity to permeability heterogeneity [CLM-PI00027]. Stability is governed by surfactant adsorption, drainage, coalescence and oil contact. Polymer addition increases film viscosity, slows drainage and reduces gas diffusion, extending foam half-life [CLM-PI00029]. Field use exists but remains constrained by stability and foamability under reservoir conditions [CLM-PI00028].

### B.5 Chemical retention and degradation

EOR polymers (partially hydrolyzed polyacrylamide, HPAM; biopolymers such as xanthan gum) are pseudoplastic under shear [CLM-PI00031]. Their usefulness depends on resistance to shear, thermal and chemical degradation and on salinity/hardness compatibility; these determine whether the designed viscosity survives residence in the reservoir [CLM-PI00032]. Injected chemicals and thermal fluids can also induce mechanically, chemically, biologically or thermally induced formation damage that offsets the recovery gain — the coupling to `FLD-PI-04` [CLM-PI00033].

## C. Subfields and research topics

| Subfield ID | Name | Evidence and treatment |
|---|---|---|
| SUB-PI-02-01 | WAG | Mobility control, front stabilisation, SAG/LS-WAG/NWAG/FWAG variants [CLM-PI00019][CLM-PI00021] |
| SUB-PI-02-02 | Low-salinity water | Wettability/ion-exchange mechanisms; hybrid LS-surfactant and LS-WAG [CLM-PI00023][CLM-PI00035] |
| SUB-PI-02-03 | Surfactant/foam | IFT, microemulsions, emulsification, foam stability [CLM-PI00024][CLM-PI00027][CLM-PI00034] |
| SUB-PI-02-04 | Chemical EOR | Polymer, SP, ASP; retention and degradation [CLM-PI00025][CLM-PI00031][CLM-PI00032] |
| SUB-PI-02-05 | Thermal methods | Steam/hot water, ISC and solvent-based improved recovery [CLM-PI00036] |

**Research topics.** `TOP-PI-05` WAG and gas-injection EOR [CLM-PI00019][CLM-PI00021]; `TOP-PI-06` Low-salinity water injection mechanisms [CLM-PI00023]; `TOP-PI-07` Surfactant–polymer and chemical EOR [CLM-PI00026][CLM-PI00034]; `TOP-PI-08` Foam EOR and mobility control [CLM-PI00027][CLM-PI00029]; `TOP-PI-09` Thermal and in-situ improved recovery [CLM-PI00036].

**Open questions.** `QST-PI-006` Which WAG variant best balances displacement, sweep and CO₂ retention for a given wettability/heterogeneity [CLM-PI00021]; `QST-PI-007` Which interfacial mechanism dominates low-salinity recovery in carbonates versus sandstones [CLM-PI00023]; `QST-PI-008` How to incorporate emulsification capacity into surfactant screening [CLM-PI00034]; `QST-PI-009` Which polymer architectures survive high salinity/hardness/temperature without chromatographic separation [CLM-PI00031][CLM-PI00032]; `QST-PI-010` How to keep foam stable at reservoir conditions for field conformance control [CLM-PI00028]; `QST-PI-011` Which thermal/chemical damage pathways most limit net recovery gain [CLM-PI00033].

**Established vs emerging.** Established: polymer flooding, surfactant–polymer flooding, WAG, steam/thermal methods [CLM-PI00025][CLM-PI00020][CLM-PI00036]. Emerging: low-salinity WAG, foam-assisted WAG, nanoparticle-assisted and hybrid chemical systems, alkali-free SP [CLM-PI00021][CLM-PI00026][CLM-PI00035]. Documented field-scale implementations of foam exist but are not equivalent to universal commercial maturity [CLM-PI00028].

## D. Research methods

| Method (vocabulary ID) | What it investigates | Limitation |
|---|---|---|
| Core flooding (`MTH-030`) | Incremental oil recovery, IFT, retention, foam flow | Cores may not represent field heterogeneity or wettability after aging |
| Interfacial tension / rheometry (`MTH-026`) | Surfactant IFT, polymer and foam viscosity | Bulk measurements may not transfer to porous-media confinement [CLM-PI00024][CLM-PI00031] |
| Chromatography (`MTH-027`) | Surfactant/polymer retention and degradation products | Requires representative rock and brine chemistry [CLM-PI00032] |
| Packed-column and multiphase flow tests (`MTH-029`-analogue, `MTH-030`) | Mobility ratio, breakthrough, sweep | Scale effects; difficult to upscale [CLM-PI00025] |
| Reservoir simulation with EOR physics (`MTH-001`-adjacent, `MTH-002`) | Slug design and field forecasting | Requires reliable phase behaviour and retention parameters [CLM-PI00019] |
| DoE/RSM (`MTH-006`) | Optimising slug size, concentration and WAG ratio | Local optimisation around the tested design space |
| CO₂/WAG hysteresis and three-phase relative-permeability measurement (`MTH-028`-adjacent) | Cycle-by-cycle injectivity and trapping | Hysteresis models are system-specific [CLM-PI00021] |

## E. Technologies and engineering systems

Engineered systems include surfactant/polymer mixing and injection facilities, WAG injection manifolds and slug-control systems, foam-generation equipment, steam generators and in-situ combustion air compressors, and produced-fluid treatment for chemical breakthrough. Relevant cross-cutting technologies: `TEC-004` packed column (surfactant/foam contact analogues), `TEC-005` agitated extractor (surfactant formulation), `TEC-006` heat exchanger (thermal EOR heat recovery), and `TEC-014` digital-twin platforms for injection optimisation.

**Schematic synthesis of cited sources** (based on [CLM-PI00019][CLM-PI00025][CLM-PI00027][CLM-PI00029][CLM-PI00033]):

```mermaid
flowchart LR
  A[Waterflood residual oil] --> B{Choose mechanism}
  B -->|mobility control| C[Polymer or foam slug]
  B -->|IFT / wettability| D[Surfactant / low-salinity / SP slug]
  B -->|gas displacement| E[WAG / CO2 with LS or foam variants]
  C --> F[Improved sweep]
  D --> G[Improved microscopic displacement]
  E --> F
  E --> G
  F --> H[Incremental recovery]
  G --> H
  H --> I[Check induced formation damage: FLD-PI-04]
```

## F. Industrial applications

- **Established commercial:** polymer flooding, surfactant–polymer flooding, WAG injection, steam-based thermal recovery and in-situ combustion are documented field methods with long application histories [CLM-PI00025][CLM-PI00020][CLM-PI00036]. FCC-derived light-olefin chains are downstream (`FLD-PI-05`), not part of this field.
- **Pilot/demonstration:** foam-assisted WAG, low-salinity WAG, CO₂-alternating-nanowater and surfactant-alternating-gas are described as recent variants with laboratory and field implementations, not yet default practice [CLM-PI00021][CLM-PI00028]. Field recovery increments are reported as 5–20% of OOIP for suitable reservoirs [CLM-PI00030].
- **Laboratory:** IFT measurement, core-flood screening, foam half-life tests, polymer degradation/rheology and emulsion-flow studies [CLM-PI00024][CLM-PI00031][CLM-PI00034].
- **Industrial processes (`PRC`):** `PRC-007` WAG injection is the assigned process ID; thermal and chemical floods are handled as EOR operations rather than invented PRC IDs. Relevant application tags: `APP-002` CO₂ utilisation when CO₂ is retained, and `APP-003` light olefins only indirectly through downstream refining [CLM-PI00021].

## G. Current research and open problems

**Open questions:** dominant low-salinity mechanism [CLM-PI00023]; WAG variant selection under coupled wettability/heterogeneity [CLM-PI00021]; surfactant design that uses emulsification rather than IFT alone [CLM-PI00034]; polymers stable under harsh salinity/temperature [CLM-PI00032]; foam stability at reservoir conditions [CLM-PI00028]; selective in-situ catalytic upgrading [CLM-PI00036].

**Established limitations:** chemical retention and chromatographic separation reduce effective concentration [CLM-PI00032][CLM-PI00035]; alkali causes formation fouling [CLM-PI00026]; solvent cost limits in-situ solvent methods relative to heavy-oil price [CLM-PI00036]; injected fluids can damage the near-wellbore zone [CLM-PI00033]; EOR increments are condition-dependent and the 5–20% figure is a review-reported range, not a guaranteed outcome [CLM-PI00030].

**Contradiction preserved.** Sources differ in emphasis: classical surfactant screening foregrounds IFT reduction and microemulsion formation [CLM-PI00024], whereas a 2025 review argues emulsification capacity is the decisive variable for heterogeneous and heavy oils [CLM-PI00034]. Both are retained; no silent resolution is made.

## H. Recent developments and future directions

Reviews from 2020–2025 document a shift toward hybrid systems: polymer-stabilised foam [CLM-PI00029], alkali-free SP [CLM-PI00026], low-salinity WAG and its variants [CLM-PI00021], and nanoparticle-assisted or biobased formulations [CLM-PI00035]. The latest verifiable direction couples EOR chemistry with CO₂ storage objectives, so recovery and containment are co-designed [CLM-PI00021]. A 2026 review of surfactant EOR covering 2014–2026 is noted in discovery results but is not used for load-bearing claims here because its full text was not retrieved in the sources consulted for this collection; no citable data in the consulted sources applies to any specific quantitative claim from it.

**Plausible future directions (speculative):** (a) surfactant molecules designed for emulsification under high salinity [CLM-PI00034]; (b) polymer/nanoparticle hybrid foams with field-validated half-life [CLM-PI00029][CLM-PI00028]; (c) coupled EOR–storage optimisation with damage constraints embedded [CLM-PI00033][CLM-PI00021]. No maturity or importance ranking is asserted.

## I. Learning and literature pathway

**Foundational:** start with the multiphase-flow basis in `FLD-PI-01` [CLM-PI00001] and the mobility-ratio/wettability concepts in surface thermodynamics (`FLD-TF-03`).

**Reviews (landscape maps):** Ma & James (2022) on CO₂–low-salinity WAG [CLM-PI00022]; Bello et al. (2023) on foam EOR, including laboratory and field implementations [CLM-PI00027][CLM-PI00028]; An et al. (2022) on SP synergy [CLM-PI00026]; Processes (2020) on polymeric-material evaluation [CLM-PI00032]; Yin et al. (2025) on emulsification [CLM-PI00034].

**Original research:** Teklu et al. (2016) on low-salinity WAG [CLM-PI00015]; Li et al. (2021) on in-situ upgrading [CLM-PI00036].

**Reading order:** displacement/sweep concepts → polymer and SP reviews [CLM-PI00025][CLM-PI00026] → foam review [CLM-PI00028] → low-salinity/WAG reviews [CLM-PI00022] → damage coupling [CLM-PI00033]. Advanced readers should add the interfacial/emulsification debate [CLM-PI00034] and the WAG-variant landscape [CLM-PI00021].

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-PI-01` Reservoir Engineering | `related_to` | Provides displacement/sweep and simulation framework [CLM-PI00019] |
| `FLD-PI-04` Drilling, Completion and Well Integrity | `related_to` | EOR-induced formation damage [CLM-PI00033] |
| `FLD-PI-06` Heavy Oil and Residue Upgrading | `related_to` | In-situ upgrading overlaps thermal EOR [CLM-PI00036] |
| `FLD-EN-05` Carbon Capture, Utilization and Storage | `related_to` | CO₂ WAG couples recovery to storage [CLM-PI00021] |
| `FLD-MA-01`, `FLD-MA-07` | `related_to` | Polymer/surfactant materials, not their primary home here [CLM-PI00031] |
| `FLD-TF-03` Thermodynamics | `uses_method` | IFT/wettability foundations [CLM-PI00024] |
| `PRC-007` WAG injection | `implemented_as` | Assigned industrial-process ID [CLM-PI00020] |
| `APP-002` CO₂ utilisation | `serves_application` | CO₂ retained during WAG [CLM-PI00021] |
| `MTH-006`, `MTH-026`, `MTH-027`, `MTH-030` | `uses_method` | See Section D |
| `TEC-004`, `TEC-005`, `TEC-014` | `employs_technology` | See Section E |

**Claim IDs used:** CLM-PI00019 – CLM-PI00036 (18 claims; sources SRC-PI0009 – SRC-PI0017 and SRC-PI0044).
