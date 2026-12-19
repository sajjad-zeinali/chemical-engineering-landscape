---
id: FLD-EN-03
title: Renewable Energy and Bioenergy
domain: DOM-EN
domain_name: Energy, Environment and Sustainability
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 15
subfields_covered: 4
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All four assigned subfields are covered and the ten quality gates are met. Thermochemical conversion,
  product slates and deployment statistics rest on agency and review sources; the photobioreactor
  subfield (SUB-EN-03-01) is now supported by a dedicated 2024 review with verified configurations,
  productivity values and scale-up limitations (CLM-EN00074-CLM-EN00079, QST-EN-41/42). Reported PBR
  productivities are laboratory or pilot values and are not presented as industrial benchmarks.
  No exhaustive search is claimed.
---

# FLD-EN-03 — Renewable Energy and Bioenergy

## A. Overview and scope

This field studies the **conversion of renewable primary energy carriers into useful energy and fuels**, with chemical-engineering emphasis on biomass and other biologically derived feedstocks. Its object is the conversion route and its reactor/process, not the solar cell or wind turbine as electrical devices (which are outside this chemical-engineering taxonomy) and not the photovoltaic materials problem (FLD-MA-05). It includes thermochemical biomass conversion, biofuel production and geothermal energy systems.

Assigned subfields: photobioreactors (`SUB-EN-03-01`), pyrolysis/gasification (`SUB-EN-03-02`), biofuels (`SUB-EN-03-03`) and geothermal systems (`SUB-EN-03-04`). **Photobioreactor boundary:** algal cultivation is a legitimate bioenergy topic; it is now evidenced by a dedicated 2024 review of closed photobioreactor (PBR) configurations, with reported productivities and documented scale-up barriers [CLM-EN00074][CLM-EN00078][CLM-EN00079]. Its reaction/mixing foundations are shared with FLD-BI-01 (bioreactor design) and light-activated reaction principles with FLD-RE-03; thermal conversion routes remain the core of this field.

**Out of scope:** combustion turbines and power-cycle design (FLD-PS-04), catalyst materials development as a primary object (FLD-RE-07), carbon capture attached to biomass plants (FLD-EN-05), and LCA of bioenergy chains (FLD-EN-09).

**Why it matters:** IRENA's statistics show bioenergy supplied roughly 607 TWh of electricity in 2022, dominated by solid biofuels (429 TWh, 70%) with biogas (92 TWh, 15%) and renewable municipal waste (86 TWh, 14%) [CLM-EN00016]. Renewable conversion cost is therefore not a marginal question: IRENA puts 2023 geothermal LCOE at USD 0.071/kWh [CLM-EN00017].

## B. Scientific and engineering foundations

### 1. Thermal decomposition kinetics

Biomass conversion is commonly represented by a single-step conversion model

$$\frac{d\alpha}{dt}=k(T)\,f(\alpha),\qquad k(T)=A\exp\!\left(-\frac{E_a}{RT}\right)$$

`α` is fractional conversion (0–1), `k` the rate constant, `A` the pre-exponential factor (s⁻¹), `E_a` apparent activation energy (J mol⁻¹), `R` gas constant and `T` absolute temperature. **Assumptions:** one apparent reaction, first-order-like `f(α)`, constant `E_a` over the range — a simplification because cellulose, hemicellulose and lignin decompose over overlapping windows. **Significance:** the exponential dependence on T explains why small temperature changes shift product distribution sharply, which is the mechanistic basis for distinguishing pyrolysis from gasification [CLM-EN00057].

### 2. Temperature windows and product slates

Reviewed ranges place pyrolysis at roughly 300–700 °C and gasification at roughly 700–1200 °C [CLM-EN00057]; within pyrolysis, slow heating favours biochar while fast pyrolysis with short vapour residence time favours bio-oil [CLM-EN00012][CLM-EN00019]. Gasification adds a controlled oxidant/steam to produce syngas (CO + H₂) and biochar [CLM-EN00011][CLM-EN00020].

### 3. Pathways classification

Thermochemical routes are conventionally split into dry processes (torrefaction, combustion, gasification, pyrolysis) and wet processes (liquefaction, supercritical water gasification), with biochemical routes (fermentation, anaerobic digestion) as a separate family [CLM-EN00018]. **Assumptions:** this is a process taxonomy, not a statement of commercial maturity. **Significance:** feedstock moisture determines which family is thermodynamically sensible — wet feeds avoid the high drying penalty of dry routes, but the retrieved sources support this as a general process-design principle rather than a quantified threshold.

### 4. Cost metric

$$\text{LCOE}=\frac{\sum_t (I_t+M_t+F_t)/(1+r)^t}{\sum_t E_t/(1+r)^t}$$

with investment `I`, O&M `M`, fuel `F`, electricity output `E`, discount rate `r`. **Assumptions:** consistent system boundary and currency year. **Significance:** IRENA's reported global weighted-average geothermal LCOE of USD 0.071/kWh in 2023 is defined on this basis [CLM-EN00017]; comparing it to a different database's count or LCOE would be invalid (methodology rule).

### 5. Photobioreactor engineering foundations

Closed photobioreactors trade light delivery against gas–liquid mass transfer and mixing: volumetric productivity can be expressed as

$$P_v = \frac{\Delta X}{\Delta t}\quad (\text{g L}^{-1}\text{ d}^{-1}),\qquad P_A = 10^3\,P_v\,H\quad (\text{g m}^{-2}\text{ d}^{-1})$$

where `ΔX/Δt` is the biomass-concentration increase over the cultivation interval and `H` the illuminated culture depth [m] (the factor 10³ L·m⁻³ converts the volumetric rate to an areal rate). **Assumptions:** well-mixed culture and a stated illumination path; reported values depend on species, geometry and climate, so they are not transferable without those conditions. **Significance:** the review shows that geometry controls the two limiting transfers — stirred tanks have low volumetric mass transfer (0.064 g L⁻¹ d⁻¹ for *Chlorella sorokiniana* in a 2.4 L vessel [CLM-EN00077]), horizontal tubular reactors combine short light paths with controlled temperature (0.23 g L⁻¹ d⁻¹ for *Tetradesmus obliquus* in 119 L [CLM-EN00075]), and thin flat panels can reach 0.89 g L⁻¹ d⁻¹ but with phosphorus limitation and at 1.8 L scale [CLM-EN00076]. Self-shading, dead zones, temperature drift and contamination are the causal scale-up limits [CLM-EN00078]; these explain why productivity falls from laboratory panels to outdoor ponds even when the biology is unchanged [CLM-EN00074].

## C. Subfields and research topics

| Subfield (ID) | Object | Evidence status |
|---|---|---|
| Photobioreactors (`SUB-EN-03-01`) | Algal cultivation for biomass/biofuel | Evidenced by a 2024 PBR review with productivities and scale-up limits [CLM-EN00074][CLM-EN00075][CLM-EN00078] |
| Pyrolysis/gasification (`SUB-EN-03-02`) | Thermal decomposition and syngas/bio-oil/biochar | Well evidenced [CLM-EN00018][CLM-EN00057] |
| Biofuels (`SUB-EN-03-03`) | Liquid/gaseous fuels from biomass | Evidenced through generation statistics [CLM-EN00016] |
| Geothermal systems (`SUB-EN-03-04`) | Heat-to-power conversion from geothermal fluids | Evidenced through LCOE [CLM-EN00017] |

**Topics:** `TOP-EN-05` (biomass pyrolysis/gasification mechanism) asks how residence time controls the product split (`QST-EN-09`, partly addressed) and how to suppress tar while keeping syngas quality (`QST-EN-10`, open). `TOP-EN-06` (resource assessment/deployment) asks how far bioenergy can expand without indirect land-use change (`QST-EN-11`, open) and under what conditions geothermal is cost-competitive (`QST-EN-12`, partly addressed). `TOP-EN-21` (photobioreactor design/productivity) adds `QST-EN-41` (raise productivity without shading/dead zones/contamination — partly addressed) and `QST-EN-42` (which configuration scales best for a given product — open). The land-use question is an open research question; the measured 2022 generation mix [CLM-EN00016] and the PBR scale-up limits [CLM-EN00078] are established findings.

## D. Research methods

- **MTH-024 TGA-FTIR** — thermal analysis couples mass loss to evolved-gas identity; this is the standard way to obtain the kinetic parameters in §B.1. Limitation: kinetic parameters are apparatus- and heating-rate dependent.
- **MTH-030 reactor experimentation** — fixed/fluidized beds and entrained-flow reactors measure product yields [CLM-EN00011][CLM-EN00012]. Limitation: laboratory product tars are not identical to industrial condensates.
- **MTH-027 chromatography** — quantifies syngas and bio-oil composition. Limitation: bio-oil contains hundreds of compounds; incomplete identification biases elemental balances.
- **MTH-023 FTIR / MTH-021 XRD** — char and ash characterization (biochar applications). Limitation: surface functional groups change with storage.
- **MTH-031 LCA / MTH-032 TEA** — land-use and cost assessment (shared with FLD-EN-09). Limitation: allocation between biofuel and biochar co-products changes results strongly.
- **MTH-001 CFD / MTH-002 CFD-DEM** — reactor hydrodynamics for gasification. Limitation: heterogeneous tar chemistry is generally not resolved.
- **Photobioreactor cultivation experiments** — measure volumetric/areal productivity, light-path effects and gas transfer across stirred-tank, tubular, flat-panel and membrane configurations [CLM-EN00075][CLM-EN00077]. Limitation: laboratory and pilot values do not transfer directly to outdoor large-scale plants [CLM-EN00078].

## E. Technologies and engineering systems

Technologies: fixed-bed and fluidized-bed gasifiers (`TEC-001`), fast/slow pyrolysis reactors, torrefaction reactors, anaerobic digesters, geothermal binary/flash units, and photobioreactors in stirred-tank, horizontal/helical tubular, air-lift/bubble-column, flat-panel, membrane and biofilm configurations [CLM-EN00074]. *Schematic synthesis of cited reviews:*

```text
Biomass → [drying/size reduction] → {torrefaction | pyrolysis(300-700°C) → bio-oil + biochar + gas
                                      | gasification(700-1200°C, oxidant/steam) → syngas + biochar}
Syngas → [cleanup] → heat / power / fuel synthesis
CO2 + light + nutrients → [closed PBR: tubular | flat-panel | column | membrane] → algal biomass → biofuel / products
```

The sketch synthesises the reviewed pathway classifications [CLM-EN00018][CLM-EN00057]; it is not a reproduced flowsheet.

## F. Industrial applications

**Established commercial:** combustion of solid biofuels for heat and power — the dominant contributor to the 429 TWh solid-biofuel generation [CLM-EN00016]; biogas and renewable municipal-waste generation are also established [CLM-EN00016]; geothermal power is commercial [CLM-EN00017]. **Pilot/demonstration:** integrated pyrolysis–gasification and bio-oil upgrading are reviewed but not shown here to be commercial [CLM-EN00012][CLM-EN00013]; pilot-scale tubular and membrane PBRs have been operated at 1.5–15 m³ [CLM-EN00074]. **Laboratory:** co-processing plastics with biomass by pyrolysis–gasification and small closed PBRs, including the 0.89 g L⁻¹ d⁻¹ flat-panel and 0.064 g L⁻¹ d⁻¹ stirred-tank results [CLM-EN00076][CLM-EN00077]. **Case study (documented):** IRENA's 2023 statistics provide the benchmark deployment picture [CLM-EN00016]. *Barriers:* for geothermal, LCOE rose 23% in 2023 [CLM-EN00017]; for biomass, feedstock logistics and land-use competition are documented as an open question (`QST-EN-11`); for PBRs, high nutrient/energy cost, dewatering cost and lack of standardised operating guidelines are review-stated barriers [CLM-EN00079].

## G. Current research and open problems

Open questions: `QST-EN-09`–`QST-EN-12` and `QST-EN-41`–`QST-EN-42`. Established limitations: the temperature-window overlap between pyrolysis and gasification [CLM-EN00057], reactor-configuration dependence of bio-oil/biochar/syngas yields [CLM-EN00011][CLM-EN00012], and PBR scale-up limits from shading, dead zones, temperature drift and contamination [CLM-EN00078]. Scale-up challenges: tar suppression and feedstock variability (`QST-EN-10`) and translation of laboratory PBR productivity to outdoor scale (`QST-EN-41`); economic constraints: renewable LCOE competitiveness [CLM-EN00017] and PBR harvesting/dewatering cost [CLM-EN00079]; environmental constraints: indirect land-use change (`QST-EN-11`) — **no citable data in the consulted sources** for quantitative land-use values in this source set.

## H. Recent developments and future directions

Recent reviews (2022–2026) have systematised thermochemical pathways [CLM-EN00018][CLM-EN00057] and co-processing routes [CLM-EN00013], while IRENA's 2023/2024 statistics document deployment and cost [CLM-EN00016][CLM-EN00017]. A dedicated 2024 PBR review now covers closed cultivation systems, their productivity and commercialisation barriers [CLM-EN00074][CLM-EN00079]. Foundational pyrolysis-platform work remains cited on its merits [CLM-EN00019]. **Interpretive future directions (labelled):** modular PBR designs with sensors/automation and advanced light management [CLM-EN00079], coupling biomass conversion with carbon capture (FLD-EN-05) and using biochar for carbon removal; these are review-proposed directions, not established commercial outcomes.

## I. Learning and literature pathway

**Introductory:** IRENA *Renewable energy statistics 2023 - highlights* (SRC-EN0009) for the deployment picture. **Foundational review:** Laird et al. (2009) pyrolysis platform (SRC-EN0012). **Recent reviews:** Yao et al. (2018) gasification/biochar (SRC-EN0011); AIMS Energy 2022 pathway review (SRC-EN0013); the 2026 temperature-window review (SRC-EN0046). **Photobioreactors:** Penloglou, Pavlou & Kiparissides, *Processes* 12(6):1104 (2024, SRC-EN0054). **Cost/authoritative:** IRENA renewable power costs 2023 (SRC-EN0010). **Gap note:** no photobioreactor textbook was retrieved; bioreactor fundamentals also live in FLD-BI-01 and light-activated reactions in FLD-RE-03.

## Cross-references and evidence

| Related entity (ID) | Relation type | Reason |
|---|---|---|
| FLD-BI-01 | related_to | Bioreactor/biological conversion foundations, incl. photobioreactor boundary |
| FLD-RE-03 | related_to | Photocatalytic activation of reactions |
| FLD-EN-05 | related_to | Bioenergy with carbon capture and CO₂ utilisation |
| FLD-EN-09 | related_to | LCA and land-use assessment of bioenergy |
| FLD-MA-04 | related_to | Porous biochar/adsorbent materials as a materials object |
| MTH-024, MTH-027, MTH-031, MTH-032 (vocab) | uses_method | Thermal analysis, chromatography, LCA, TEA |
| TEC-001 (vocab) | employs_technology | Fluidized/spouted bed gasifier |
| PRC-008 (vocab) | implemented_as | Gasification |

**Claim IDs used:** CLM-EN00016, CLM-EN00017, CLM-EN00018, CLM-EN00019, CLM-EN00020, CLM-EN00057, CLM-EN00074, CLM-EN00075, CLM-EN00076, CLM-EN00077, CLM-EN00078, CLM-EN00079.
