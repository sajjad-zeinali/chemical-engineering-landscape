---
id: FLD-EN-02
title: Hydrogen Technologies
domain: DOM-EN
domain_name: Energy, Environment and Sustainability
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 10
claim_count: 21
subfields_covered: 5
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All five assigned subfields are covered and the ten quality gates are met. Production, electrolysis
  families and delivered-cost drivers rest on agency reports; material-based storage now has
  thermodynamic relations and verified capacity/kinetic data (CLM-EN00062-CLM-EN00067), underground
  storage has a TRL-assigned review and a DOE state-of-knowledge report (CLM-EN00068, CLM-EN00069,
  CLM-EN00073), and safety limits have agency-backed values (CLM-EN00070-CLM-EN00072). Remaining
  items are open research questions (QST-EN-39/40), not missing required sections. No exhaustive
  search is claimed; material-storage values are laboratory-scale and are not presented as
  commercial system performance.
---

# FLD-EN-02 — Hydrogen Technologies

## A. Overview and scope

This field studies the **hydrogen chain**: production of H₂, its storage and conditioning, its delivery, and its use as an energy carrier or chemical feedstock, together with the safety and economic constraints that determine whether a route is deployable. Its object is the chain and its system boundaries, which distinguishes it from FLD-EN-01 (the electrochemical device that performs electrolysis or fuel-cell conversion) and FLD-RE-02 / FLD-PI-05 (the reactor/catalyst and refinery context of reforming).

Assigned subfields: reforming (`SUB-EN-02-01`), electrolysis (`SUB-EN-02-02`), storage chemical/materials (`SUB-EN-02-03`), utilization (`SUB-EN-02-04`) and safety/economics (`SUB-EN-02-05`). Reforming is the established industrial route; electrolysis coupled to renewable power produces so-called green hydrogen [CLM-EN00014]. The electrolysis technology families recognised in official assessments are alkaline, PEM, solid oxide and anion-exchange membrane [CLM-EN00013].

**Out of scope:** design of the electrolyser cell/MEA itself (FLD-EN-01), detailed subsurface reservoir geology and well integrity for underground storage (FLD-PI-07) — the storage-mode choice, cycling behaviour and maturity of underground options remain in this field [CLM-EN00068][CLM-EN00069] — ammonia/methanol synthesis as a catalytic reaction-engineering object (FLD-RE-01/02), and LCA of hydrogen pathways (FLD-EN-09, with a cross-link).

**Why it matters:** IRENA scenario analysis puts illustrative green-hydrogen production at roughly USD 0.65–1.15/kg H₂ by 2050 depending on location and scenario [CLM-EN00011], and sets explicit cost-reduction targets of about 40% short term and up to 80% long term [CLM-EN00056]. These numbers determine which applications become viable.

## B. Scientific and engineering foundations

### 1. Reforming and water-gas shift

Steam methane reforming is strongly endothermic:

$$\mathrm{CH_4 + H_2O \rightleftharpoons CO + 3H_2},\qquad \Delta H^\circ_{298} > 0$$

$$\mathrm{CO + H_2O \rightleftharpoons CO_2 + H_2},\qquad \Delta H^\circ_{298} < 0$$

Variables: stoichiometry as written; `ΔH°` reaction enthalpy. **Assumptions:** ideal-gas equilibrium estimates; real reformers are limited by heat transfer and catalyst kinetics, not only equilibrium. **Significance:** the first step produces H₂ but also CO; the exothermic shift step both raises H₂ yield and removes CO, and its equilibrium is favoured by lower temperature. Detailed reactor and catalyst design belongs to FLD-RE-01/02 and FLD-PI-05. [CLM-EN00014]

### 2. Electrolysis thermodynamics

For water electrolysis the reversible cell voltage is

$$E_{\text{rev}} = \frac{\Delta G}{nF},\qquad V_{\text{tn}} = \frac{\Delta H}{nF}$$

with `ΔG` Gibbs energy, `ΔH` enthalpy, `n = 2` electrons per mole H₂, `F` Faraday constant, and `V_tn` the thermoneutral voltage. **Assumptions:** reversible operation, pure liquid water, fixed T/P. **Significance:** `E_rev` is the minimum electrical work; operation below `V_tn` requires heat input, above it rejects heat. Voltage efficiency scales roughly as `η_V ≈ E_rev / V_cell`; therefore every volt of overpotential directly raises specific energy consumption. The low-temperature alkaline/PEM families and high-temperature solid-oxide family trade material durability against thermodynamic advantage [CLM-EN00013][CLM-EN00055].

### 3. Levelised cost of hydrogen (LCOH)

A transparent decomposition annualises the fixed costs and adds the electricity term per kilogram produced:

$$\text{LCOH} \approx \frac{\text{CAPEX}\cdot \text{CRF} + \text{OPEX}_{\text{fixed}}}{\dot m_{H_2}\,h_{\text{FLH}}} + c_e\,e_{\text{spec}}$$

where `CAPEX` is installed capital cost within the stated boundary [USD], `CRF` the capital-recovery factor [yr⁻¹], `OPEX_fixed` fixed operating cost excluding electricity [USD/yr], `c_e` electricity price [USD/kWh], `e_spec` specific electricity consumption within the same boundary [kWh/kg H₂], `$\dot m_{H_2}$` the full-load production rate [kg/h] and `$h_{\text{FLH}}$` full-load hours [h/yr], so `$\dot m_{H_2}\,h_{\text{FLH}}$` is annual production [kg/yr]. Every term is then in USD/kg: annualised fixed cost divided by annual production, plus electricity price times electricity per kilogram. Stack-replacement and degradation costs, if inside the boundary, must enter either as an annualised USD/yr term in the numerator or as a USD/kg term — never mixed into the other form. **Assumptions:** constant annual production and fixed efficiency. **Boundary:** stack-only, plant (including balance of plant and compression) and delivered-system LCOH are different quantities and must not be compared across boundaries. **Illustrative check (synthetic values):** annualised fixed cost of USD 1.20×10⁶/yr over annual production of 2.00×10⁵ kg/yr contributes USD 6.00/kg; at `c_e` = USD 0.05/kWh and `e_spec` = 50 kWh/kg the electricity term contributes USD 2.50/kg, giving LCOH ≈ USD 8.50/kg. **Significance:** IRENA identifies renewable-electricity price, electrolyser cost and operating hours as the governing drivers [CLM-EN00012]; this is why the same electrolyser has very different LCOH in different locations [CLM-EN00011].

### 4. Material-based storage chemistry and thermodynamics

A recent review supplies the missing quantitative basis for `SUB-EN-02-03`. Metal hydrides store H₂ by chemical absorption into a lattice, with equilibrium pressure governed by the Van't Hoff relation

$$\ln P = \frac{\Delta H}{R\,T} - \frac{\Delta S}{R}$$

where `P` is equilibrium H₂ pressure, `ΔH` and `ΔS` are hydride-formation enthalpy (J mol⁻¹) and entropy (J mol⁻¹ K⁻¹), `R` the gas constant and `T` absolute temperature. **Sign convention:** ΔH and ΔS here are signed formation (absorption) quantities and are negative for exothermic absorption, so the tabulated formation-enthalpy magnitudes of 20–40 kJ·mol⁻¹ (`|ΔH|`) below must be entered with a negative sign in this equation. Physical adsorption in microporous carbons follows the Dubinin–Astakhov micropore-filling model, and the isosteric heat follows from the Clausius–Clapeyron equation [CLM-EN00066]. **Assumptions:** reversible equilibrium, single dominant binding mechanism per material class. **Significance:** `ΔH` sets the release temperature — a large `|ΔH|` gives high volumetric density but demands heat input to desorb, whereas weak physisorption (isosteric heat 10–15 kJ mol⁻¹) is reversible but needs cryogenic conditions; metal-hydride formation-enthalpy magnitudes |ΔH| of 20–40 kJ mol⁻¹ sit between these limits [CLM-EN00067].

The capacity–temperature trade-off is explicit. Intermetallic hydrides (AB₅/AB₂/AB) work near ambient temperature and tolerate impurities but hold only ~1.5–2 wt.% H₂ [CLM-EN00063]; MgH₂ offers a theoretical 7.6 wt.% but needs 300–400 °C and has slow kinetics [CLM-EN00064]; laboratory doping lowers the barrier — a MgH₂ + 20 wt.% TiCrNbH composite released 5.8 wt.% at 230 °C in 700 s and retained 4.98 wt.% after 100 cycles [CLM-EN00065]. Current US DOE onboard light-duty **system** targets (2025: 5.5 wt.% usable; ultimate: 6.5 wt.% usable, minimum/maximum delivery temperature −40/85 °C) remain a development goal, not demonstrated system performance, and are complete-system targets (tank and balance of plant included), not material-only capacities [CLM-EN00062]. These are laboratory/composite results, not commercial storage performance.

### 5. Underground storage and safety limits

Salt caverns are the only commercially proven underground hydrogen mode (TRL 9), while depleted hydrocarbon reservoirs (TRL 7), engineered cavities (TRL 6), aquifers (TRL 4) and abandoned mines (TRL 2) are pre-commercial or difficult to implement in the cited assessment [CLM-EN00068]. **Assumptions:** TRLs are site-independent summary values from that review; local geology governs actual feasibility. **Significance:** mode choice couples to duty cycle — porous reservoirs allow about two injection–production cycles per year, salt caverns up to ten [CLM-EN00069] — so seasonal versus weekly storage implies different geology. Field experience is limited to a handful of salt-cavern sites (Teesside, Clemens Dome, Moss Bluff, Beaumont) with town-gas analogues at Beynes and Lobodice [CLM-EN00069]. A 2024 techno-economic review judges porous media the most economical option but pre-commercial [CLM-EN00073].

Safety limits are now sourced. Hydrogen is flammable in air over 4–75 vol.% and has a minimum ignition energy near 0.02 mJ, though near the lower flammability limit its ignition energy is comparable to methane or gasoline [CLM-EN00070][CLM-EN00071]. It embrittles some metals, requiring compatible materials and coatings; compressed storage uses up to 700 bar and liquefaction below −253 °C [CLM-EN00072]. **Assumptions:** limits are for ambient-condition air mixtures; temperature, pressure and inert dilution shift them, so they are design inputs, not process-specific margins.

## C. Subfields and research topics

| Subfield (ID) | Object | Maturity / status |
|---|---|---|
| Reforming (`SUB-EN-02-01`) | H₂ from fossil or bio-derived feedstocks | Established industrial |
| Electrolysis (`SUB-EN-02-02`) | H₂ from water using electricity | Commercial (alkaline/PEM); SOEC/AEM less mature [CLM-EN00013] |
| Storage chemical/materials (`SUB-EN-02-03`) | Compressed, liquid, material-based and underground storage | Compressed/liquid commercial [CLM-EN00072]; material-based laboratory-scale with thermodynamic data [CLM-EN00066][CLM-EN00065]; underground salt caverns TRL 9 [CLM-EN00068] |
| Utilization (`SUB-EN-02-04`) | H₂ in mobility, industry, power | Partly commercial; see FLD-EN-01 for the fuel-cell device |
| Safety/economics (`SUB-EN-02-05`) | Flammability, leakage, cost and policy | Active; economics [CLM-EN00011] and flammability/ignition limits [CLM-EN00070][CLM-EN00071] evidenced |

**Topics:** `TOP-EN-03` (low-carbon production routes) contains `QST-EN-05` (which architecture minimises LCOH under a given renewable capacity factor — PARTLY_ADDRESSED) and `QST-EN-06` (can the 40%/80% cost targets be met without critical-material constraints — OPEN). `TOP-EN-04` (storage, safety, delivery economics) contains `QST-EN-07` and `QST-EN-08`, both OPEN. The new `TOP-EN-20` (underground and material-based storage) adds `QST-EN-39` (can material storage meet the DOE ultimate onboard **system** target of 6.5 wt.% usable — OPEN) and `QST-EN-40` (which geological option gives acceptable cycling and cost — PARTLY_ADDRESSED). These are unanswered questions; the cost-driver structure [CLM-EN00012], the TRL ordering [CLM-EN00068] and the safety limits [CLM-EN00070][CLM-EN00071] are established findings, not questions.

## D. Research methods

- **MTH-032 TEA** — builds LCOH and discounted-cash-flow models; limitation: results are extremely sensitive to assumed full-load hours and discount rate.
- **MTH-031 LCA** — compares reforming with electrolysis on greenhouse-gas and other impacts (shared with FLD-EN-09); limitation: system boundary (grid mix, methane leakage) dominates the result.
- **MTH-030 reactor experimentation** — measures reformer/shift conversion and electrolyser polarization curves; limitation: laboratory cells do not capture stack-level gas management.
- **MTH-028 adsorption isotherms / MTH-029 breakthrough tests** — used for material-based H₂ storage screening; limitation: equilibrium capacity at cryogenic or high-pressure conditions is not the same as usable capacity in a cycling vessel.
- **MTH-033 HAZOP** — structured hazard identification for H₂ plants (FLD-PS-05 is the home field); limitation: qualitative without consequence modelling.
- **MTH-001 CFD** — dispersion and leakage modelling; limitation: validation data for large-scale releases are scarce.
- **Maturity/TRL assessment** — assigns a technology readiness level from the reviewed framework [CLM-EN00068]; limitation: TRL is site-independent, whereas underground storage feasibility and cost are strongly site-specific [CLM-EN00073].
- **Sorption equilibrium/kinetics testing** — measures isotherms, desorption temperature and cyclic capacity of hydrides and carbons [CLM-EN00065][CLM-EN00067]; limitation: gram-scale composite performance does not establish vessel- or system-level capacity.

## E. Technologies and engineering systems

Technologies: steam reformer + water-gas-shift train + pressure-swing adsorption (`PRC-001`, `TEC-013`); electrolyser stacks (`TEC-007`) of alkaline, PEM, solid-oxide and AEM type [CLM-EN00013]; Type I–V compressed-gas cylinders up to 700 bar and cryogenic liquid systems [CLM-EN00072]; (research scale) metal-hydride and nanoporous-carbon vessels governed by the Van't Hoff/Dubinin–Astakhov relations [CLM-EN00066][CLM-EN00065]; underground salt caverns, aquifers and depleted reservoirs as storage modes [CLM-EN00068]; fuel cells as the conversion endpoint (`TEC-008`, FLD-EN-01).

*Schematic synthesis of cited agency reports:*

```text
Renewable power → [electrolyser: alkaline / PEM / SOEC / AEM] → H2 → compression/storage → use
Natural gas + steam → [reformer + WGS + PSA] → H2 → (with CCS at the reformer: see FLD-EN-05)
Storage modes → {compressed (≤700 bar) | liquid (<−253 °C) | hydride/carbon (lab) | salt cavern/aquifer/depleted reservoir (subsurface)}
```

## F. Industrial applications

**Established commercial:** steam reforming supplies industrial hydrogen; alkaline electrolysers are a mature commercial technology and PEM electrolysis is commercially deployed at MW scale [CLM-EN00013][CLM-EN00055]; compressed (up to 700 bar) and liquid (below −253 °C) storage are established above-ground options [CLM-EN00072]; salt-cavern underground storage is a proven, sparsely implemented technology (TRL 9) with operating sites at Teesside, Clemens Dome, Moss Bluff and Beaumont [CLM-EN00068][CLM-EN00069]. **Pilot/demonstration:** solid-oxide electrolysis at MW demonstration scale [CLM-EN00013], green-hydrogen trade/pilot projects analysed by IRENA [CLM-EN00007], and pre-commercial underground options (depleted reservoirs TRL 7, aquifers TRL 4) [CLM-EN00068]. PEM's remaining challenges are stack durability, precious-metal loading/supply and dynamic operation rather than first demonstration [CLM-EN00055]. **Laboratory:** AEM electrolysis, doped MgH₂ composites [CLM-EN00065] and nanoporous-carbon adsorption [CLM-EN00066]. **Case study (documented):** IRENA's 2022 analysis is the authoritative worked example of locational LCOH variation [CLM-EN00011]. *Barriers documented:* electricity price, electrolyser capital cost and operating hours [CLM-EN00012]; the 40%/80% reduction targets show the gap still to be closed [CLM-EN00056]; hydrogen embrittlement and flammability constrain materials and siting [CLM-EN00072][CLM-EN00070].

## G. Current research and open problems

Open questions: `QST-EN-05`–`QST-EN-08` and `QST-EN-39`–`QST-EN-40`. Technical bottlenecks: dynamic operation of electrolysers under variable renewable input [CLM-EN00055], the cost gap between green and fossil-derived hydrogen [CLM-EN00011][CLM-EN00056], and the gap between hydride/carbon laboratory capacities and DOE system targets [CLM-EN00062][CLM-EN00065]. Scale-up challenges include gigawatt electrolyser manufacturing, material availability (`QST-EN-06`) and the site-specificity of underground storage [CLM-EN00073]. Established limitations: salt caverns allow up to ten cycles per year while porous reservoirs allow about two [CLM-EN00069]; MgH₂ needs 300–400 °C despite 7.6 wt.% theoretical capacity [CLM-EN00064]. Safety constraints are now quantified: 4–75 vol.% flammability in air and ~0.02 mJ ignition energy [CLM-EN00070][CLM-EN00071], plus embrittlement of susceptible metals [CLM-EN00072]. Economic constraints are documented [CLM-EN00011][CLM-EN00012]; environmental constraints are treated in FLD-EN-09.

## H. Recent developments and future directions

Recent (5–10 year) developments: IRENA's 2020–2022 cost analyses established explicit electrolyser cost-reduction targets [CLM-EN00056][CLM-EN00011], and official technology assessments now treat four electrolysis families on equal footing [CLM-EN00013][CLM-EN00055]. A 2022 DOE/NETL state-of-knowledge report mapped subsurface hydrogen storage research needs [CLM-EN00069]; a 2024 review assigned TRLs across underground options [CLM-EN00068]; a 2026 review consolidated metal-hydride and nanoporous-carbon storage thermodynamics and doping strategies [CLM-EN00066][CLM-EN00065]; and a 2025 World Bank brief supplied agency-level safety limits [CLM-EN00070][CLM-EN00072]. The growth of alkaline-membrane electrocatalysis research shares methods with FLD-EN-01 [CLM-EN00003]. **Speculative/interpretive (labelled):** green hydrogen could become a traded global commodity if best-location costs approach USD 0.65/kg [CLM-EN00011] — this is an agency scenario, not an observed market outcome.

## I. Learning and literature pathway

**Introductory:** IRENA electrolyser-costs topic page and the JRC technology assessment (SRC-EN0008) for the technology families. **Foundational:** DOE Fuel Cell Handbook (SRC-EN0001) for hydrogen fuel-cell context. **Recent authoritative:** IRENA *Global Hydrogen Trade, Part III* (2022, SRC-EN0007) and IRENA 2020 press release (SRC-EN0045) for cost targets and drivers. **Storage chemistry:** Lesbayev et al., *Nanomaterials* 16(17):1049 (2026, SRC-EN0049) for Van't Hoff/Dubinin–Astakhov thermodynamics and hydride-composite data. **Underground storage:** DOE/NETL-2022/3236 (2022, SRC-EN0051) and Gianni et al., *Open Research Europe* 4:17 (2024, SRC-EN0050). **Safety:** H2Tools (PNNL/DOE, SRC-EN0052) and World Bank Live Wire 2025/142 (SRC-EN0053). **Advanced:** Chem. Rev. alkaline electrocatalysis (SRC-EN0002) for electrolysis-side interfacial chemistry. **Gap note:** no dedicated textbook was retrieved; adsorption fundamentals also live in FLD-MA-04.

## Cross-references and evidence

| Related entity (ID) | Relation type | Reason |
|---|---|---|
| FLD-EN-01 | related_to | Electrolyser/fuel-cell device vs the hydrogen chain |
| FLD-PI-07 | related_to | Underground H₂ storage as a subsurface problem |
| FLD-RE-01 / FLD-PI-05 | related_to | Reforming reactor and refinery context |
| FLD-EN-09 | related_to | LCA of hydrogen pathways |
| MTH-031, MTH-032, MTH-033, MTH-001 (vocab) | uses_method | LCA, TEA, HAZOP, CFD |
| TEC-007, TEC-008, TEC-013 (vocab) | employs_technology | Electrolyser, fuel cell, adsorbent contactor |
| APP-001 (vocab) | serves_application | Green hydrogen |

**Claim IDs used:** CLM-EN00011, CLM-EN00012, CLM-EN00013, CLM-EN00014, CLM-EN00015, CLM-EN00055, CLM-EN00056, CLM-EN00062, CLM-EN00063, CLM-EN00064, CLM-EN00065, CLM-EN00066, CLM-EN00067, CLM-EN00068, CLM-EN00069, CLM-EN00070, CLM-EN00071, CLM-EN00072, CLM-EN00073.
