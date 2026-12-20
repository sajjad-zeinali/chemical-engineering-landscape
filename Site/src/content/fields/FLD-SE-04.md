---
id: FLD-SE-04
title: Adsorption and Swing Processes
domain: DOM-SE
domain_name: Separation Processes and Unit Operations
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 11
claim_count: 13
subfields_covered: 4
coverage_notes: "All four SUB-SE-04-* subfields are treated with mechanisms, equations and assumptions; a 2023 MOF review, a reported petrochemical PSA application case and a DOE/NETL MOF-sorbent engineering study now accompany the monographs. Remaining gaps: no operating plant data for a MOF-based swing cycle, no cycle-life or adsorbent-replacement dataset from a named installation, and no independently audited cost for MOF cycle operation; simulation-based costs are labelled as such. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-SE-04 — Adsorption and Swing Processes

## A. Overview and scope

Adsorption accumulates molecules from a gas or liquid onto a solid surface (adsorbent); a swing process regenerates the spent solid by changing a thermodynamic variable — pressure (PSA/VSA), temperature (TSA), or both — so the bed can be reused. Unlike distillation (`FLD-SE-01`) or absorption (`FLD-SE-02`), the separating agent is a *solid phase* whose affinity and pore geometry create selectivity, and the separator is operated cyclically rather than at steady state [CLM-SE00027][CLM-SE00029].

**Role in Chemical Engineering.** The field draws on solution thermodynamics and phase equilibria (`FLD-TF-03`) for isotherms, interphase and intraparticle transport (`FLD-TF-02`) for mass-transfer rates, and dynamic process models (`FLD-PS-02`) for cycle scheduling. Adsorbent materials connect to porous and framework materials (`FLD-MA-04`). Cryogenic distillation (`FLD-SE-09`) is the principal benchmark for difficult gas splits, and adsorption is often proposed as its lower-energy alternative — conditionally, as discussed below [CLM-SE00036].

**Objectives.** (i) Maximize *working capacity* (loaded minus regenerated amount) rather than saturation capacity alone; (ii) achieve selectivity at the feed composition of interest; (iii) keep the mass-transfer zone sharp so the bed is used efficiently; (iv) regenerate with acceptable energy, purge or vacuum and without loss of adsorbent over many cycles [CLM-SE00028][CLM-SE00029][CLM-SE00033].

**Boundaries and out of scope.** Absorption into a liquid solvent is `FLD-SE-02`; membrane gas separation is `FLD-SE-05`; chromatographic bioseparations belong to `FLD-BI-*`; catalytic use of porous solids belongs to `FLD-RE-*`. Ion-exchange resins are covered in the classical mass-transfer literature but are not treated as a separate subfield here. Thermal regeneration of a solid desiccant overlaps with drying (`FLD-SE-07`) only at the equipment level.

## B. Scientific and engineering foundations

### 1. Adsorption equilibrium and the isotherm

At fixed temperature, equilibrium is described by an isotherm relating the adsorbed amount $q$ to gas pressure $p$ or liquid concentration $c$; equilibrium is only one of three determinants of column performance, alongside mass-transfer kinetics and hydrodynamics [CLM-SE00027]. The Langmuir form

$$q_i = \frac{q_{i,\max}\, b_i p_i}{1 + b_i p_i}$$

defines $q_i$ (mol kg$^{-1}$) as adsorbed amount of component $i$, $q_{i,\max}$ as monolayer capacity, $b_i$ (Pa$^{-1}$) as the affinity constant and $p_i$ as partial pressure. **Assumptions:** equivalent sites, monolayer coverage, no adsorbate–adsorbate interaction. **Engineering significance:** the slope $dq/dp$ sets how sharply a concentration wave travels, and the difference $q(p_\text{high})-q(p_\text{low})$ is the working capacity a swing cycle can actually exploit.

### 2. Fixed-bed dynamics and breakthrough

In a packed bed the adsorbed zone travels toward the outlet; breakthrough occurs when its leading edge reaches the bed end, so unused bed capacity and curve sharpness depend on isotherm shape, flow rate, intraparticle diffusion and axial dispersion [CLM-SE00028]. A one-dimensional conservation statement is

$$\varepsilon\frac{\partial c}{\partial t} + (1-\varepsilon)\rho_p\frac{\partial q}{\partial t} + u\frac{\partial c}{\partial z} = D_L\frac{\partial^2 c}{\partial z^2},$$

where $c$ is fluid-phase concentration, $\varepsilon$ bed voidage, $\rho_p$ particle density, $q$ adsorbed amount, $u$ superficial velocity, $z$ axial position and $D_L$ an axial-dispersion coefficient; $q$ is coupled to $c$ through the isotherm and a kinetic law. **Assumptions:** isothermal, one-dimensional flow with lumped dispersion. **Significance:** it explains why a favourable isotherm and slow diffusion produce different breakthrough shapes and why lab breakthrough cannot be scaled by contact time alone.

### 3. Swing cycles and regeneration

PSA adsorbs at high pressure and desorbs at low pressure, so capacity is pressure-dependent and regeneration needs no heating; VSA uses vacuum to lower the desorption pressure, and TSA supplies heat to shift equilibrium and accelerate desorption [CLM-SE00029]. Each choice trades energy form, cycle time and equipment complexity: a vacuum pump and equalization tanks add capital, while a thermal swing adds heater/cooler duty and longer cycles. Regeneration completeness directly determines the next cycle's working capacity [CLM-SE00029].

### 4. Performance metrics for structured adsorbents

Metal–organic framework (MOF) separation performance is commonly assessed through adsorption capacity, isosteric heat $Q_{st}$, IAST selectivity derived from single-component isotherms, and mixed-gas breakthrough curves; pore size and functional sites control host–guest interactions [CLM-SE00030]. IAST (ideal adsorbed solution theory) predicts mixture loading from pure-component isotherms assuming an ideal adsorbed phase at equal spreading pressure — a convenience whose predictive accuracy for similarly sized molecules remains an open question [CLM-SE00030]. A 2023 review narrows the design statement: pore size is tuned for molecular sieving and binding sites are immobilised for specific molecular recognition, with recent work centred on C2 and C3 hydrocarbon splits and butadiene purification [CLM-SE00088]. The causal chain is therefore pore geometry/site chemistry → differential adsorption → breakthrough behaviour, with the caveat that the energy advantage over cryogenic distillation is presented as potential rather than demonstrated at plant scale [CLM-SE00088].

### 5. Non-rigid pore behaviour

Flexible MOFs can change pore size or shape on guest adsorption (e.g. interpenetrated ZU-62 for Xe/Kr), so a separation can arise from gate-opening or structural response rather than static size sieving alone [CLM-SE00035]. This introduces a coupling between adsorption thermodynamics and framework mechanics that fixed-pore isotherm models do not capture.

### 6. The capacity–selectivity trade-off

A central unresolved issue is the trade-off between high adsorption capacity and separation selectivity, compounded by the need for low-cost, stable, large-scale production [CLM-SE00032]. This is a documented research bottleneck, not a mere definitional distinction.

## C. Subfields and research topics

| Subfield ID | Name | Characteristic objects | Status |
|---|---|---|---|
| `SUB-SE-04-01` | PSA/VSA/TSA | pressure/vacuum/temperature cycles, equalization, purge | Established |
| `SUB-SE-04-02` | adsorbents (zeolites, MOFs, activated carbon) | pore size, open metal sites, functional groups | Established (MOFs emerging) |
| `SUB-SE-04-03` | breakthrough | mass-transfer zone, IAST validation, mixed-gas tests | Established, active |
| `SUB-SE-04-04` | regeneration | desorption, purge ratio, cycle life, heating/cooling | Established, active |

**Research topics (objects of study, not methods).**

- `TOP-SE-10` Adsorbent structure and host–guest interactions: how pore size, open sites, framework flexibility and functional groups set capacity, selectivity and $Q_{st}$ [CLM-SE00030][CLM-SE00035].
- `TOP-SE-11` Cyclic swing processes and regeneration: cycle design and the purity–recovery–productivity trade-off [CLM-SE00029].
- `TOP-SE-12` Breakthrough behaviour and difficult gas splits: light hydrocarbons and noble gases [CLM-SE00031].

**Representative research questions.** `QST-SE-16` (decoupling capacity and selectivity — open); `QST-SE-17` (water/acid stability for cyclic service — open); `QST-SE-18` (effect of equalization and purge on purity–recovery — partly addressed); `QST-SE-19` (when TSA beats PSA/VSA — open); `QST-SE-20` (predictiveness of IAST for similarly sized molecules — partly addressed).

**Established vs emerging.** Zeolites and activated carbons are established industrially, whereas MOFs offer designable pore chemistry but less mature scale-up [CLM-SE00034]. A *known limitation* is the capacity–selectivity trade-off [CLM-SE00032] and the list of prerequisites for industrial adsorbents [CLM-SE00033]; an *open question* is which framework features can satisfy them simultaneously (`QST-SE-17`).

## D. Research methods

- **MTH-028 adsorption isotherms** — measure $q$ versus $p$ or $c$ to obtain capacity, affinity and IAST inputs; limitation: pure-component equilibria need not predict mixtures [CLM-SE00030].
- **MTH-029 breakthrough tests** — pass a feed through a bed and record the outlet history; gives mass-transfer-zone length and cyclic capacity, but is scale- and condition-specific [CLM-SE00028].
- **Cycle simulation (linked to `FLD-PS-02`)** — integrates bed balances with switching logic to predict purity, recovery and productivity; sensitive to kinetic and dispersion parameters [CLM-SE00029].
- **MTH-025 BET / MTH-021 XRD / MTH-022 NMR** — surface area, framework structure and local environment; characterization, not direct performance prediction.
- **IAST estimation** — screens mixtures from single-component isotherms; its validity for close-sized molecules is unresolved [CLM-SE00030].
- **MTH-032 TEA** — compares cycle options on cost; depends on assumptions about adsorbent lifetime and replacement [CLM-SE00033].

## E. Technologies and engineering systems

`TEC-013` adsorbent contactor in fixed or moving beds; PSA/VSA trains with two or more beds, pressure-equalization tanks, vacuum pumps and purge lines; TSA trains with heaters, coolers and purge gas; prerefining adsorbers to protect downstream units [CLM-SE00029]. Reference process `PRC-004` VSA/PSA.

Schematic cycle logic (schematic synthesis of cited sources, not a plant drawing):

```
PSA:  Bed A: pressurise -> adsorb (product) -> equalise -> blowdown -> purge -> re-pressurise
      Bed B: [same steps offset]   <--- pressure equalisation connects A and B
VSA:  adsorb near ambient -> evacuate under vacuum -> re-pressurise with feed/product
TSA:  adsorb at ambient -> hot purge -> cool purge -> return to service
```

The causal link between steps is that blowdown/evacuation sets the low-pressure loading and therefore the next adsorption step's working capacity; incomplete regeneration propagates into product purity [CLM-SE00029].

## F. Industrial applications

**Established commercial.** PSA and VSA cycle families and TSA drying are treated as mature processes in the founding monographs, with zeolites and activated carbons described as established industrially [CLM-SE00029][CLM-SE00034]. A peer-reviewed case analysis now supplies plant-level performance for a petrochemical PSA installation: about 800,000 t/yr of medium-concentration CO2 from a coal-to-hydrogen purification and Rectisol unit, 73.9% CO2 feed, 96% recovery, 98% capture purity, H2S/CH4/CH3OH each below 0.015%, and about 56 kWh/t CO2 [CLM-SE00089]. These are reported case values for a specific feed and cycle, not a general specification; the source itself notes PSA becomes energy-penalised on dilute feeds.

**Pilot/demonstration / engineering design.** MOF-based gas separations: laboratory breakthrough remains the direct performance evidence. A 2023 DOE/NETL engineering study of a Svante MOF solid-sorbent rotary adsorption machine at a Linde SMR hydrogen plant sizes a unit for about 1.435 Mt CO2/yr and projects $146/t CO2 captured and stored in the base case, falling to about $124/t CO2 in an energy-optimised case [CLM-SE00090]. This is a FEED-level design and techno-economic estimate with stated financial assumptions, **not** commercial operating data and not proof of cycle life. no citable data in the consulted sources for a documented operating MOF-based commercial or pilot adsorption cycle in the consulted SE sources.

**Laboratory.** NbU-1 is reported to separate C2H2/C2H4 mixtures (50:50 and 1:99) giving C2H4 purity of 99.997%, attributed to open Cu(I) sites and Lewis adsorption sites; ZJU-74a is reported to reach 99.9995% C2H4 purity from a 1/99 mixture [CLM-SE00031]. These are small-scale breakthrough results and must not be read as product specifications.

**Barriers documented.** Water/acid stability, thermal stability, cycle life, greener synthesis with less organic solvent, lower raw-material cost and production scale-up are identified as prerequisites for industrial MOF adsorbents [CLM-SE00033]. Where no barrier was documented in the consulted sources, none is claimed.

## G. Current research and open problems

**Open questions:** `QST-SE-16`–`QST-SE-20`. In particular, whether IAST from single-component isotherms predicts mixed-gas breakthrough of similarly sized molecules remains partly addressed [CLM-SE00030]; whether a single framework can combine high capacity, high selectivity and cyclic stability is unresolved [CLM-SE00032].

**Established limitations (not open questions):** the capacity–selectivity trade-off [CLM-SE00032]; the prerequisite list of stability, cost and scale conditions [CLM-SE00033]; and the fact that equilibrium alone cannot determine breakthrough [CLM-SE00027]. Adsorption is presented as a lower-energy alternative to cryogenic distillation, but that claim is conditional on adsorbent stability and cycle engineering and is not proven generally [CLM-SE00036].

## H. Recent developments and future directions

**Foundations stratum.** Ruthven's equilibrium/diffusion/column-dynamics treatment [SRC-SE0004] and the PSA monograph [SRC-SE0005] define the isotherm-, diffusion- and cycle-level reasoning still used [CLM-SE00027][CLM-SE00029].

**Recent-research stratum (≈2016–2026).** Two 2022 reviews systematize MOF gas separation: one defines the evaluation metrics — capacity, $Q_{st}$, IAST selectivity, mixed-gas breakthrough — and gives specific light-hydrocarbon results [SRC-SE0018]; the other frames capacity–selectivity and scale-up as the central unresolved issues [SRC-SE0019] [CLM-SE00030][CLM-SE00032]. A 2023 review adds pore-size sieving versus immobilised binding-site recognition as the two design levers for gaseous-hydrocarbon separations [SRC-SE0039][CLM-SE00088]. Flexible/gate-opening adsorbents extend the separation mechanism beyond static sieving [CLM-SE00035].

**Latest stratum.** A 2024 petrochemical case analysis reports PSA performance at medium CO2 concentration [SRC-SE0040][CLM-SE00089], and a 2023 DOE/NETL study documents MOF-sorbent engineering design and cost projection [SRC-SE0041][CLM-SE00090]. These are an operating-case report and a design study respectively, not 2024–2026 original MOF breakthrough research; no citable data in the consulted sources for an operating MOF swing cycle with published cycle-life data. Reported future directions — decoupling capacity from selectivity, greener synthesis and stable large-scale production — remain review-identified directions, not demonstrated commercial outcomes [CLM-SE00032][CLM-SE00033].

## I. Learning and literature pathway

**Foundations (any date).** Ruthven, *Principles of Adsorption and Adsorption Processes*, Wiley, 1984 — equilibria, porous-media diffusion, packed-bed flow and column dynamics [SRC-SE0004]. Ruthven, Farooq & Knaebel, *Pressure Swing Adsorption*, Wiley, 1993 — equilibrium theory, dynamic modelling and PSA process families [SRC-SE0005]. Seader, Henley & Roper, *Separation Process Principles*, 3rd ed., Wiley, 2011 — adsorption within the wider separation menu [SRC-SE0001]. Treybal, *Mass-Transfer Operations*, 3rd ed., McGraw-Hill, 1980 — adsorption and ion exchange [SRC-SE0003]. Coulson & Richardson Vol. 2, 5th ed. — particulate contactors [SRC-SE0012].

**Recent reviews.** Jiang et al., "Recent advances in metal–organic frameworks for gas adsorption/separation", *Nanoscale Advances* 4(9), 2077–2089 (2022), doi:10.1039/D2NA00061J — metrics, difficult splits and outlook [SRC-SE0018]. Jia et al., "Progress and potential of metal-organic frameworks (MOFs) for gas storage and separation: A review" (2022), doi:10.1016/j.jece.2022.108300 — barriers and scale-up [SRC-SE0019]. Li, Chen, Lin & Chen, "Recent progress in metal–organic frameworks for the separation of gaseous hydrocarbons", *Materials Chemistry Frontiers* 7, 5693–5730 (2023), doi:10.1039/D3QM00430A — pore-size sieving and binding-site recognition for C2/C3 hydrocarbon splits [SRC-SE0039]. Blahušiak et al., *Sep. Purif. Technol.*, 2018 — where adsorption sits among separation options [SRC-SE0023].

**Industrial/engineering case literature.** Liu et al., "Research progress of pressure swing adsorption CO2 capture technology and case analysis of its application in petrochemical industry", *Southern Energy Construction* 11(5), 37–49 (2024), doi:10.16516/j.ceec.2024.5.04 — reported PSA application case [SRC-SE0040]. U.S. DOE NETL, "Engineering Study of Svante's Solid Sorbent CO2 Capture Technology at Linde's SMR H2 Plant" (2023) — MOF-sorbent design and cost projection, not operating data [SRC-SE0041].

**Advanced/specialist.** The single-component-to-mixture prediction problem and flexible-framework mechanisms are best approached through the two MOF reviews [SRC-SE0018] and the PSA monograph [SRC-SE0005].

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-TF-03` | related_to | isotherm thermodynamics and host–guest equilibrium [CLM-SE00027] |
| `FLD-TF-02` | related_to | intraparticle and column mass transfer set breakthrough sharpness [CLM-SE00028] |
| `FLD-SE-09` | related_to | adsorptive alternative to cryogenic gas splits, conditionally [CLM-SE00036] |
| `FLD-SE-02` | related_to | liquid-solvent gas treating is the complementary route out of scope here |
| `FLD-MA-04` | related_to | porous and framework adsorbent materials [CLM-SE00034] |
| `PRC-004` | implemented_as | VSA/PSA swing processes [CLM-SE00029] |
| `TEC-013` | employs_technology | adsorbent contactor and bed hardware [CLM-SE00029] |
| `MTH-028` | uses_method | equilibrium isotherm measurement [CLM-SE00027] |
| `MTH-029` | uses_method | breakthrough testing [CLM-SE00028] |

**Claim IDs used:** CLM-SE00027, CLM-SE00028, CLM-SE00029, CLM-SE00030, CLM-SE00031, CLM-SE00032, CLM-SE00033, CLM-SE00034, CLM-SE00035, CLM-SE00036, CLM-SE00088, CLM-SE00089, CLM-SE00090.

**Uncertainty statement.** Quantitative purity figures from MOF studies are laboratory breakthrough results [CLM-SE00031]; review-level cost and energy comparisons lack a common system boundary and are not transferred to any plant. The petrochemical PSA case figures are feed- and cycle-specific [CLM-SE00089], and the MOF cost figures are FEED/TEA projections with stated assumptions [CLM-SE00090]. No operating MOF adsorption cycle with published cycle-life data, and no independently audited MOF plant cost, was found in the consulted SE register; those gaps are recorded as `no citable data in the consulted sources` rather than filled by inference.
