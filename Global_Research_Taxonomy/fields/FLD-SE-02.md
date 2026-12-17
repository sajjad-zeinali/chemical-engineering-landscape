---
id: FLD-SE-02
title: Absorption and Gas Treating
domain: DOM-SE
domain_name: Separation Processes and Unit Operations
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 8
claim_count: 11
subfields_covered: 4
coverage_notes: "All four SUB-SE-02-* subfields covered with mechanisms, equations and assumptions. Quantitative solvent performance is no longer sole-sourced: an independent intergovernmental supplier comparison and an institutional pilot dataset now accompany the 2026 review. Remaining gaps: no named full-scale commercial plant dataset with a complete material/energy balance, and no independent corroboration of the biphasic-solvent energy savings at industrial scale; the excluded unverifiable screening article is still not cited. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-SE-02 — Absorption and Gas Treating

## A. Overview and scope

Absorption transfers a soluble component from a gas into a liquid solvent; stripping reverses the transfer to regenerate solvent and recover solute. Gas treating applies these operations to remove acid gases (CO2, H2S), water or vapours from process and fuel gases [CLM-SE00010][CLM-SE00011].

**Role.** The field combines `FLD-TF-02` interphase mass transfer, `FLD-TF-03` solution thermodynamics and, when a chemical solvent is used, reactive kinetics related to `FLD-TF-04`. Solvent regeneration links the field to `FLD-PS-06` (heat integration) and, for CO2, to the application of carbon capture (a cross-link to `FLD-EN-05`, not a reclassification).

**Objectives.** Meet a treated-gas specification with minimum solvent circulation and regeneration energy; select solvent chemistry; size absorbers/strippers and manage corrosion, degradation and foaming [CLM-SE00013][CLM-SE00017].

**Out of scope.** Physical adsorption on solids (`FLD-SE-04`), membrane gas separation (`FLD-SE-05`), and the geology/storage side of CCUS (`FLD-EN-05`). Distillation of the loaded solvent belongs to `FLD-SE-01`.

## B. Scientific and engineering foundations

### 1. Equilibrium driving force

For dilute gas absorption, Henry's law gives $p_i^* = H_i x_i$, where $p_i^*$ is the equilibrium partial pressure above liquid mole fraction $x_i$ and $H_i$ is the Henry constant (Pa). Absorption requires $p_i > p_i^*$; the driving force $(p_i - p_i^*)$ vanishes at equilibrium [CLM-SE00010]. **Assumptions:** dilute solute, isothermal, ideal gas; concentrated or reacting systems require activity-based models.

### 2. Two-film theory and rate expressions

Resistance is assumed to lie in stagnant gas and liquid films. With the overall gas-phase coefficient $K_G$ and interfacial area per volume $a$, the volumetric rate is $N_A a = K_G a (p_A - p_A^*)$. Equivalently $N_A a = K_L a (C_A^* - C_A)$ on the liquid basis. Increasing interfacial area through packing improves rate but increases pressure drop and moves the column toward flooding [CLM-SE00011]. **Significance:** distinguishes equilibrium limits (thermodynamics) from rate limits (transport), which determine column height.

### 3. Amine reaction chemistry

Aqueous primary and secondary amines form carbamate with a theoretical limit near 0.5 mol CO2 per mol amine; water-free organic media allow certain amines to approach 1:1 adduct formation, while bicarbonate-forming pathways in water provide a faster parallel route [CLM-SE00012]. Chemical reaction lowers the equilibrium CO2 partial pressure above the liquid, increasing capacity, but the reaction heat must be returned in the stripper.

### 4. Regeneration energy decomposition

The total regeneration duty is $Q_{reg} = Q_{des} + Q_{sen} + Q_{vap}$: reaction/desorption heat, sensible heat to warm the circulation, and latent heat of water vaporization in the stripper overhead. Biphasic systems that split into CO2-rich and CO2-lean phases send only the rich phase to the stripper, reducing the mass that must be heated and the associated sensible and vaporization terms [CLM-SE00013][CLM-SE00014].

### 5. Coupled absorber–stripper operation

Mass balance gives solvent circulation $\dot m_s = \dot n_{CO2}/(\alpha_{rich}-\alpha_{lean})$, so a larger cyclic loading difference reduces both pumping and reboiler duty. Stripping is achieved by lowering CO2 partial pressure (steam or reboiled vapour); the two columns therefore exchange lean/rich solvent and heat [CLM-SE00016].

## C. Subfields and research topics

| Subfield ID | Name | Characteristic objects | Status |
|---|---|---|---|
| `SUB-SE-02-01` | alkanolamines | MEA, DEA, AMP, piperazine blends, hindered amines | Established, active |
| `SUB-SE-02-02` | acid-gas removal | CO2/H2S selectivity, gas sweetening, natural-gas treating | Established |
| `SUB-SE-02-03` | stripping | lean/rich loading, reboiler duty, steam stripping | Established |
| `SUB-SE-02-04` | packed/trayed columns | random/structured packing, tray hydraulics, HTU/NTU | Established |

**Research topics.**
- `TOP-SE-04` Reactive absorption chemistry of acid gases — carbamate/bicarbonate product distribution [CLM-SE00012].
- `TOP-SE-05` Solvent regeneration energy and phase-change absorbents [CLM-SE00013][CLM-SE00014].
- `TOP-SE-06` Gas–liquid contactor design and stripping [CLM-SE00011][CLM-SE00016].

**Questions.** `QST-SE-06` (structure–product distribution — PARTLY_ADDRESSED); `QST-SE-07` (simultaneous rate/capacity/energy — OPEN); `QST-SE-08` (phase-change heat terms at industrial conditions — PARTLY_ADDRESSED); `QST-SE-09` (decanter kinetics/viscosity limits — OPEN); `QST-SE-10` (co-optimizing packing hydraulics and reaction — OPEN).

**Open question vs known limitation.** Corrosion, volatility and thermal degradation at typical regeneration temperatures are documented limitations [CLM-SE00013]; whether a solvent can overcome all trade-offs at once remains an open question [CLM-SE00017].

## D. Research methods

- **MTH-028 adsorption isotherms / equilibrium cells** — measure solubility and loading; limitation: lab equilibrium may not reflect column kinetics.
- **Wetted-wall and stirred-cell kinetics** — isolate intrinsic reaction rate; limitation: interfacial area differs from packing.
- **MTH-023 FTIR / MTH-022 NMR** — identify carbamate, bicarbonate and carbonate products [CLM-SE00012].
- **MTH-029 breakthrough tests** analogue (dynamic lab absorption) — gives mass-transfer-zone and cyclic capacity; limitation: small scale.
- **Rate-based process simulation** (`FLD-PS-02`) — couples VLE, kinetics and hydraulics; sensitive to property packages.
- **MTH-032 TEA** — captures cost consequences of regeneration energy [CLM-SE00013].

## E. Technologies and engineering systems

`TEC-004` packed absorber/stripper; tray towers; reboiler, condenser and lean/rich heat exchanger (`TEC-006`); phase separator/decanter for biphasic solvents [CLM-SE00014].

Schematic synthesis of a standard gas-treating loop:

```
Flue/source gas -> [Absorber: lean solvent in, CO2-rich gas out]
Rich solvent -> heat exchanger -> [Stripper: reboiler] -> CO2 + lean solvent
Lean solvent -> heat exchanger -> Absorber
Biphasic variant: rich phase only -> Stripper; lean phase bypasses reboiler
```

## F. Industrial applications

**Established commercial.** Alkanolamine gas sweetening and post-combustion CO2 capture are described as the most mature and widely applied large-scale chemical absorption routes in the reviewed literature [CLM-SE00013]; natural-gas and refinery gas treating is covered by the foundational texts [CLM-SE00011]. An independent intergovernmental assessment tabulates supplier-quoted reboiler duties of 2.2–3.6 GJ/t CO2 for MHI KS-1, Shell Cansolv, Fluor, Aker Solutions, BASF-Linde, Toshiba and Hitachi systems; the spread reflects different flue-gas CO2 levels and process configurations and is preserved rather than averaged [CLM-SE00085]. That assessment also adopts 40 wt% PZ/AMP (1:2 molar) as a new benchmark with 22% lower CO2 avoidance cost for coal and 15% for gas relative to 30 wt% MEA, and rates chemical absorption at technology-readiness level 9 [CLM-SE00086].

**Pilot/demonstration.** Biphasic absorbents: reported laboratory cyclic capacities and regeneration duties (e.g., 2.69 GJ/t CO2 for BZA/MAE/H2O/BDMA at 363 K; 2.70 mol/kg for TEPA/DGME/H2O) are **laboratory** results compiled in a review, not commercial guarantees [CLM-SE00015]. Industrial-scale pilot evidence exists for conventional MEA: at Technology Centre Mongstad, 30 wt% MEA with 18 m of packing and about 120,000 kg/h lean solvent reached a minimum specific reboiler duty of 3.67 GJ/t CO2 at 86–89% capture, with MEA emissions around 2 ppm [CLM-SE00087]. These are measured pilot data, not a plant guarantee.

**Laboratory.** Solvent screening, speciation studies and VLE measurement [CLM-SE00012].

**Barriers documented.** High regeneration cost, limited cyclic capacity, corrosion, volatility and thermal degradation [CLM-SE00013]; high rich-phase viscosity and slow phase disengagement for some biphasic formulations [CLM-SE00014][CLM-SE00017]. The consulted sources now include a multi-supplier benchmark and an institutional pilot campaign [CLM-SE00085][CLM-SE00087], but still contain no complete, independently audited dataset for a named full-scale plant and no plant-scale corroboration of biphasic-solvent savings; none is claimed.

## G. Current research and open problems

Open questions are `QST-SE-06`–`QST-SE-10`. Known limitations are the rate/capacity/energy trade-off [CLM-SE00017] and solvent degradation [CLM-SE00013]. A distinct unresolved issue is whether non-aqueous low-latent-heat systems can retain acceptable kinetics and viscosity at scale [CLM-SE00014].

## H. Recent developments and future directions

A 2026 open-access review systematizes aqueous versus non-aqueous biphasic absorbents, linking molecular polarity and dipole moment to phase-transition behaviour; it reports 30%–50% regeneration-energy reduction for phase-split systems and frames solvent design as a structure–property problem [CLM-SE00013][CLM-SE00014]. The 2019 IEAGHG assessment provides a parallel, non-vendor-affiliated snapshot in which chemical absorption is already at TRL 9 and a PZ/AMP blend displaces 30 wt% MEA as the reference solvent [CLM-SE00086], while the TCM pilot dataset anchors the conventional benchmark at 3.67 GJ/t CO2 under stated conditions [CLM-SE00087]. Future directions: standardized performance evaluation, degradation-mechanism studies and scale-up of phase-separation equipment [CLM-SE00017]. These are review-identified directions, not demonstrated commercial outcomes.

## I. Learning and literature pathway

**Introductory.** Treybal, *Mass-Transfer Operations*, 3rd ed., McGraw-Hill, 1980 — interphase transfer, gas absorption, absorption with reaction [SRC-SE0003]. Seader, Henley & Roper, *Separation Process Principles*, 3rd ed., Wiley, 2011 — mass transfer and diffusion [SRC-SE0001].

**Advanced.** Coulson & Richardson Vol. 2, 5th ed. — packed/trayed contactors and mass-transfer coefficients [SRC-SE0012]. Blahušiak et al., 2018 — minimum heat-duty framework for solvent process selection [SRC-SE0023].

**Recent.** Yuan, Gao, Yan, Wang et al., "Advancements in amine-based biphasic absorbents for efficient and low-energy CO2 capture: a review", *Carbon Neutrality* 5, article 33 (2026), doi:10.1007/s43979-026-00186-7 — includes explicit calculation equations for rate, loading, cyclic capacity and regeneration energy [SRC-SE0031]. Cousins, Feron, Hayward, Jiang & Zhai, "Further Assessment of Emerging CO2 Capture Technologies for the Power Sector and their Potential to Reduce Costs", IEAGHG Technical Report 2019-09 (2019) — independent supplier comparison and TRL/benchmark framework [SRC-SE0037]. Technology Centre Mongstad / Gassnova, "Collection 02: Operational Experience & Results" (2022) — measured pilot reboiler duty and emissions for 30 wt% MEA [SRC-SE0038].

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-TF-02` | related_to | two-film mass transfer [CLM-SE00011] |
| `FLD-TF-04` | related_to | reactive absorption kinetics [CLM-SE00012] |
| `FLD-SE-01` | related_to | solvent recovery by distillation [CLM-SE00016] |
| `FLD-SE-05` | related_to | alternative gas-separating membranes [CLM-SE00017] |
| `FLD-EN-05` | serves_application | CO2 capture application tag; scientific field remains `FLD-SE-02` |
| `TEC-004` | employs_technology | packed absorber/stripper [CLM-SE00011] |
| `MTH-023` | uses_method | product speciation by FTIR [CLM-SE00012] |

**Claim IDs used:** CLM-SE00010, CLM-SE00011, CLM-SE00012, CLM-SE00013, CLM-SE00014, CLM-SE00015, CLM-SE00016, CLM-SE00017, CLM-SE00085, CLM-SE00086, CLM-SE00087.
