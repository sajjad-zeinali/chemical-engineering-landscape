---
id: FLD-EN-07
title: Water and Wastewater Engineering
domain: DOM-EN
domain_name: Energy, Environment and Sustainability
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 9
claim_count: 13
subfields_covered: 5
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All five assigned subfields are covered and the ten quality gates are met. Biological treatment,
  membrane reuse and advanced oxidation rest on reviews and guidance; electrocoagulation now has a
  verified sacrificial-anode mechanism and removal/energy data (CLM-EN00087-CLM-EN00089), and
  desalination has a sourced thermodynamic limit and plant-scale specific-energy ranges
  (CLM-EN00090-CLM-EN00092). Electrocoagulation figures are laboratory/simulated-wastewater values,
  not full-scale plant guarantees. Membrane science remains the home field FLD-SE-05.
  No exhaustive search is claimed.
---

# FLD-EN-07 — Water and Wastewater Engineering

## A. Overview and scope

This field studies the **treatment of water and wastewater, and the recovery of water and resources from them**. Its object is the treatment train and the transformations within it — biological conversion, separation, oxidation and the resulting water quality — rather than the membrane as a material (FLD-SE-05) or the bioreaction kinetics as a biochemical-engineering object (FLD-BI-01). Per taxonomy Rule 6, biological wastewater treatment is primarily FLD-EN-07 with a cross-link to FLD-BI-01/02.

Assigned subfields: activated sludge/MBR (`SUB-EN-07-01`), AOPs (`SUB-EN-07-02`), electrocoagulation (`SUB-EN-07-03`), desalination (`SUB-EN-07-04`) and resource recovery (`SUB-EN-07-05`). Membrane-based processes (MF/UF/NF/RO and MBRs) are used in municipal wastewater treatment for reuse [CLM-EN00038]. Electrocoagulation and desalination are now evidenced at mechanism and performance level [CLM-EN00087][CLM-EN00090], while membrane materials remain the home field FLD-SE-05.

The field's central definition: wastewater reuse is the use of treated or untreated wastewater under controlled conditions for beneficial purposes; historically this was mainly irrigation, but treatment technologies now support a much wider range of applications [CLM-EN00039].

**Out of scope:** drinking-water distribution networks, stormwater hydrology, and brine-mining chemistry as a minerals-processing object (FLD-PI-08). **Why it matters:** UN and EPA guidance both treat wastewater as a resource [CLM-EN00039][CLM-EN00040], and AOPs are central to removing refractory micropollutants that conventional biological treatment misses [CLM-EN00041].

## B. Scientific and engineering foundations

### 1. Biological substrate removal (Monod kinetics)

$$\mu = \mu_{\max}\frac{S}{K_s+S},\qquad r_s = \frac{\mu X}{Y}$$

`μ` specific growth rate (d⁻¹), `μ_max` maximum rate, `S` limiting-substrate concentration (mg L⁻¹), `K_s` half-saturation constant (mg L⁻¹), `X` biomass concentration, `Y` yield coefficient, `r_s` substrate removal rate. **Assumptions:** single limiting substrate, steady state, no inhibition. **Significance:** the hyperbolic dependence explains why biological treatment becomes less efficient at low substrate concentrations — the mechanistic reason polishing steps (membrane filtration, AOP) are needed for reuse [CLM-EN00038].

### 2. Membrane flux and fouling

$$J = \frac{\Delta P}{\mu\,(R_m+R_f)}$$

`J` permeate flux (m s⁻¹), `ΔP` transmembrane pressure (Pa), `μ` permeate viscosity, `R_m` clean-membrane resistance, `R_f` fouling resistance. **Assumptions:** Darcy-law behaviour, cake/Gel layer lumped into `R_f`. **Significance:** fouling raises `R_f` and therefore requires more pressure for the same flux; this is the causal basis of fouling-control research in MBR reuse systems [CLM-EN00042][CLM-EN00038].

### 3. Advanced oxidation (radical chemistry)

$$\mathrm{H_2O_2 + h\nu \rightarrow 2\,\cdot OH},\qquad
\mathrm{S_2O_8^{2-} + e^-_{aq}/heat/UV \rightarrow SO_4^{\cdot-} + SO_4^{2-}}$$

$$\cdot\mathrm{OH} + \text{organic} \rightarrow \text{intermediates} \rightarrow \mathrm{CO_2 + H_2O + salts}$$

`·OH` hydroxyl radical, `SO₄·−` sulfate radical. **Assumptions:** radical generation rate exceeds scavenging; matrix (carbonate, NOM) effects are secondary. **Significance:** AOPs generate highly reactive oxidants that attack refractory organics non-selectively [CLM-EN00041]; sulfate-radical AOPs offer alternatives with different selectivity and pH dependence [CLM-EN00032]. The crucial caveat is that transformation products may be more toxic than parents, so effluent safety must be verified [CLM-EN00060].

### 4. Reuse and guideline frameworks

EPA and WHO maintain separate water-reuse guidelines; EPA's 2012 guidelines explicitly note WHO was revising its guidelines at publication time [CLM-EN00040]. **Significance:** reuse projects must satisfy multiple, time-stamped guideline regimes; citing a guideline without its year is an evidence error.

### 5. Electrocoagulation

A sacrificial anode (Al or Fe) dissolves under applied current and the released metal ions hydrolyse to hydroxides that destabilise and aggregate colloids; hydrogen evolved at the cathode promotes mixing and floats the flocs [CLM-EN00087]. **Assumptions:** electrode material, pH, current density and conductivity set the dominant pathway; real matrices introduce competing ions. **Significance:** because the coagulant is generated in situ, chemical dosing is reduced but electrode consumption and electricity become the operating cost — the causal reason a 2025 systematic review reports >90% COD/turbidity/organics removal with Al or Al–Fe electrodes while noting higher cost than conventional treatment and lower sludge generation [CLM-EN00088]. An original laboratory study with an Al anode and H₂-evolving screen cathode reported 4.43–75.71 kWh kg⁻¹ and 34.56–100% metal removal depending on conditions, with Cu²⁺ above Ni²⁺ because of additional cathodic deposition [CLM-EN00089]. These are simulated-wastewater results, not full-scale guarantees.

### 6. Desalination energy

The thermodynamic floor sets the benchmark. At 35,000 mg L⁻¹ TDS and 50% recovery the minimum specific energy for seawater desalination is 1.07 kWh m⁻³; reported SWRO consumption is 2.5–4.0 kWh m⁻³ for the membrane step and about 3.5–4.5 kWh m⁻³ for real plants including pre- and post-treatment, which add close to 1 kWh m⁻³ [CLM-EN00090][CLM-EN00091]. **Assumptions:** salinity, recovery and system boundary must be stated; SEC values are not interchangeable across boundaries. **Significance:** isobaric energy-recovery devices and efficient pumps narrow the gap to the limit, while higher salinity raises demand and temperature effects remain unclear [CLM-EN00092]. This is why desalination is used where no conventional source exists rather than as a default water supply.

## C. Subfields and research topics

| Subfield (ID) | Object | Evidence status |
|---|---|---|
| Activated sludge/MBR (`SUB-EN-07-01`) | Biological treatment + membrane separation | Well evidenced [CLM-EN00038][CLM-EN00042] |
| AOPs (`SUB-EN-07-02`) | Radical-based oxidation of micropollutants | Well evidenced [CLM-EN00041][CLM-EN00032] |
| Electrocoagulation (`SUB-EN-07-03`) | In-situ coagulant generation by sacrificial anodes | Mechanism and performance evidenced [CLM-EN00087][CLM-EN00088][CLM-EN00089] |
| Desalination (`SUB-EN-07-04`) | Saline water separation | Energy benchmark evidenced [CLM-EN00090][CLM-EN00091]; membrane science home FLD-SE-05 |
| Resource recovery (`SUB-EN-07-05`) | Water, nutrients and energy recovery | Scope-level; no quantitative claim retrieved |

**Topics:** `TOP-EN-14` (MBR/reuse) — `QST-EN-27` (fouling control — partly addressed) and `QST-EN-28` (potable-reuse train reliability — open). `TOP-EN-15` (AOPs) — `QST-EN-29` (radical identity vs matrix — partly addressed) and `QST-EN-30` (transformation-product toxicity — open). `TOP-EN-23` (electrocoagulation and desalination energy) adds `QST-EN-45` (reduce EC energy while retaining >90% removal — open) and `QST-EN-46` (approach the 1.07 kWh m⁻³ SWRO limit including pre/post-treatment — partly addressed). The reuse definition [CLM-EN00039], AOP radical identity [CLM-EN00041] and SWRO energy benchmark [CLM-EN00090] are established facts, not questions.

## D. Research methods

- **MTH-030 reactor experimentation** — lab/pilot activated-sludge and MBR systems. Limitation: short campaigns miss seasonal microbiome shifts.
- **MTH-027 chromatography** — micropollutant quantification and transformation-product identification [CLM-EN00032]. Limitation: standards are unavailable for many transformation products.
- **MTH-023 FTIR / MTH-022 NMR** — organic characterisation of foulants and natural organic matter. Limitation: bulk spectra conflate many compounds.
- **MTH-028 adsorption isotherms** — activated-carbon or sorbent post-treatment screening (home field FLD-SE-04). Limitation: equilibrium capacity overestimates column performance.
- **MTH-031 LCA / MTH-032 TEA** — compare reuse trains (shared with FLD-EN-09). Limitation: energy and membrane-replacement assumptions dominate.
- **MTH-001 CFD** — membrane-module hydrodynamics and fouling distribution. Limitation: biofilm mechanics are not resolved.
- **Electrochemical coagulation tests** — vary anode material, current density, pH and conductivity to measure removal and energy per mass removed [CLM-EN00088][CLM-EN00089]. Limitation: simulated wastewater overstates selectivity attainable in real effluents.
- **Specific-energy benchmarking** — compares measured SEC with the salinity/recovery-dependent thermodynamic minimum [CLM-EN00090][CLM-EN00092]. Limitation: plant boundaries differ, so membrane-only and whole-plant SEC must not be mixed.

## E. Technologies and engineering systems

Technologies: activated-sludge basins, membrane bioreactors (`TEC-003` membrane module), NF/RO trains with isobaric energy-recovery devices [CLM-EN00092], UV/H₂O₂ and ozone AOP reactors, and electrocoagulation cells with sacrificial Al/Fe anodes and H₂-evolving cathodes [CLM-EN00087][CLM-EN00089]. *Schematic synthesis of cited reviews/guidelines:*

```text
Raw wastewater → [primary clarification] → [activated sludge / MBR] → [AOP: UV/H2O2 or ozone/peroxide]
              → [NF/RO if required] → disinfection → reuse
Alternative: → [electrocoagulation: Al/Fe anode + H2 cathode] → solids separation → reuse/polishing
Saline feed → [SWRO + energy recovery] → product water (+ concentrate management)
```

The train is illustrative; the consulted sources support the individual unit roles [CLM-EN00038][CLM-EN00041] but not a universal sequence.

## F. Industrial applications

**Established commercial:** municipal activated-sludge treatment and membrane-based reuse [CLM-EN00038]; conventional irrigation reuse [CLM-EN00039]; seawater reverse osmosis is the widespread large-scale desalination option [CLM-EN00092]. **Pilot/demonstration:** potable reuse with MBR + AOP + RO trains [CLM-EN00042]. **Laboratory:** sulfate-radical AOP optimisation [CLM-EN00032] and electrocoagulation cells with reported 4.43–75.71 kWh kg⁻¹ and up to 100% simulated metal removal [CLM-EN00089]. **Case study (documented):** UN *World Water Development Report 2017* frames wastewater as an untapped resource [CLM-EN00039]; EPA 2012 guidelines provide the regulatory reference [CLM-EN00040]. *Barriers documented:* fouling [CLM-EN00042], transformation-product toxicity [CLM-EN00060], differing guideline regimes [CLM-EN00040], EC operating cost versus conventional treatment [CLM-EN00088] and the SWRO gap to the 1.07 kWh m⁻³ thermodynamic floor [CLM-EN00090]. Broader reuse-train cost figures remain **no citable data in the consulted sources** in this source set.

## G. Current research and open problems

Open questions: `QST-EN-27`–`QST-EN-30` and `QST-EN-45`–`QST-EN-46`. Established limitations: membrane fouling [CLM-EN00042], the toxicity caveat for AOP effluents [CLM-EN00060], and the strong operating-condition dependence of EC energy and removal [CLM-EN00089]. Scale-up challenges: long-term MBR operation and reliable pathogen/micropollutant removal (`QST-EN-28`) and translation of EC results from simulated to real wastewater (`QST-EN-45`). Economic constraints: EC cost above conventional treatment [CLM-EN00088] and the extra ~1 kWh m⁻³ for SWRO pre/post-treatment [CLM-EN00091]; whole-train cost remains uncited here. Environmental constraints: indirect effects of transformation products [CLM-EN00060]. Safety constraints: reuse guidelines must be applied with their publication year [CLM-EN00040]. Electrocoagulation and desalination are now supported by retrieved mechanism/performance sources rather than recorded as no citable data in the consulted sources.

## H. Recent developments and future directions

Recent reviews (2019–2025) consolidate membrane-based reuse [CLM-EN00038], advanced oxidation [CLM-EN00041][CLM-EN00032], electrocoagulation performance [CLM-EN00088] and SWRO energy benchmarking [CLM-EN00092], while the toxicological check on AOP effluent is a recent research emphasis [CLM-EN00060]. Foundational guideline documents (UN 2017, EPA 2012) remain current references [CLM-EN00039][CLM-EN00040]. **Interpretive future directions:** next-generation secondary treatment for potable reuse, lower-energy desalination closer to the thermodynamic floor (`QST-EN-46`) and resource-oriented treatment (water + nutrients + energy) — plausible, but not established as commercial outcomes by the consulted sources.

## I. Learning and literature pathway

**Introductory:** UN *World Water Development Report 2017: Wastewater - The Untapped Resource* (SRC-EN0029). **Authoritative guidance:** EPA *2012 Guidelines for Water Reuse* (SRC-EN0030). **Review:** Yang et al., *Membranes* 10(6):131 (2020, SRC-EN0028) for membrane reuse. **Electrocoagulation:** Castillo et al., *Research, Society and Development* 14(5):e2814548700 (2025, SRC-EN0057) and El-Ashtoukhy et al., *Chem. Eng. Process.* 154:108026 (2020, SRC-EN0059). **Desalination energy:** Kim et al., *Applied Energy* 254:113652 (2019, SRC-EN0058). **Advanced:** AOP review (SRC-EN0031) and SR-AOP review (SRC-EN0032); toxicology check (SRC-EN0048). **Gap note:** no dedicated desalination textbook was retrieved here; membrane materials are covered in FLD-SE-05.

## Cross-references and evidence

| Related entity (ID) | Relation type | Reason |
|---|---|---|
| FLD-SE-05 | related_to | Home field for membrane materials and RO/NF/UF/MF science |
| FLD-BI-01 / FLD-BI-02 | related_to | Biological reactor and enzyme/microbe context (Rule 6) |
| FLD-EN-09 | related_to | LCA/TEA of reuse trains |
| FLD-EN-08 | related_to | Sludge and solid-residue interface |
| MTH-027, MTH-023, MTH-031 (vocab) | uses_method | Chromatography, FTIR, LCA |
| TEC-003 (vocab) | employs_technology | Membrane module |
| APP-004, APP-005 (vocab) | serves_application | Water reuse, wastewater treatment |

**Claim IDs used:** CLM-EN00038, CLM-EN00039, CLM-EN00040, CLM-EN00041, CLM-EN00042, CLM-EN00060, CLM-EN00087, CLM-EN00088, CLM-EN00089, CLM-EN00090, CLM-EN00091, CLM-EN00092.
