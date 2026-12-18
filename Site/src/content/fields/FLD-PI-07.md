---
id: FLD-PI-07
title: Hydrates, Unconventional Resources and Underground Storage
domain: DOM-PI
domain_name: Petroleum, Minerals and Heavy Process Industries
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 5
claim_count: 23
subfields_covered: 3
coverage_notes: "All three assigned SUB-PI-07 subfields covered. Hydrate field trials are distinguished from commercial production; recovery estimates (<25% gas, <5% oil) and the adsorbed-gas ranges are source-reported and system-specific. Underground CO2 storage is treated mainly through CH4-CO2 exchange and cross-referenced to FLD-EN-05; no standalone storage field is created."
---

# FLD-PI-07 — Hydrates, Unconventional Resources and Underground Storage

## A. Overview and scope

This field covers non-conventional hydrocarbon and subsurface-storage systems in which the standard Darcy reservoir picture is insufficient. Its objects of study are: (i) gas hydrates — crystalline clathrates whose formation and dissociation control both flow assurance and a potential resource; (ii) shale and coalbed methane, where gas is stored in multiple forms and transported by several simultaneous nanopore mechanisms; and (iii) underground storage of hydrogen, CO₂ and natural gas in depleted reservoirs, aquifers and caverns [CLM-PI00099][CLM-PI00111][CLM-PI00109].

Objectives are to: establish phase-equilibrium and kinetic controls on hydrates; model multi-mechanism transport and predict shale productivity; assess caprock and well integrity under cyclic storage operation; and evaluate combined energy-recovery/carbon-storage pathways [CLM-PI00104][CLM-PI00113][CLM-PI00110][CLM-PI00108]. The field matters because it addresses both a major pipeline-blockage hazard and resource/storage systems whose behaviour cannot be captured by classical porous-media flow [CLM-PI00102][CLM-PI00114].

**Boundaries and neighbours.** Classical reservoir flow and history matching are `FLD-PI-01`; this field *adds* mechanism terms rather than replacing that framework [CLM-PI00001]. Drilling/stimulation fluid damage is `FLD-PI-04`, with shared fluid–rock chemistry [CLM-PI00116]. Geological CO₂ storage as a CCUS chain is `FLD-EN-05`; this field supplies the subsurface containment and hydrate-exchange aspects [CLM-PI00108]. Hydrogen production and use are `FLD-EN-02`.

**Explicitly out of scope:** conventional oil/gas field development (`FLD-PI-01`), surface gas processing (`FLD-PI-05`), and any nuclear fuel-cycle topic — per owner decision Q2, nuclear chemical processing is handled by cross-reference from `FLD-PI-08` to `FLD-SE-03` and `FLD-EN-07/08`, not as a standalone field.

## B. Scientific and engineering foundations

### B.1 Hydrate structure and phase behaviour

Natural gas hydrates are solid, non-stoichiometric compounds in which hydrogen-bonded water molecules form a crystalline clathrate lattice around small guest gas molecules; they form when gas and water contact at low temperature and high pressure [CLM-PI00099][CLM-PI00100]. They are non-flowing solids denser than typical fluid hydrocarbons and effectively compress the guest gas [CLM-PI00101]. **Causal chain:** pressure/temperature condition → lattice stability → guest encapsulation → density increase. The same density that creates a flow-assurance hazard in pipelines [CLM-PI00102] is the basis for gas transportation and storage concepts [CLM-PI00103].

Production concepts are depressurization, thermal stimulation, chemical inhibitor injection and CH₄–CO₂ exchange, with modelling centred on phase equilibrium and dissociation kinetics in porous sediment [CLM-PI00104]. A useful driving-force expression is the departure from equilibrium,

$$
\Delta p = p_{\text{eq}}(T,\text{composition}) - p_{\text{system}}
$$

where $p_{\text{eq}}$ is the hydrate equilibrium pressure at the local temperature and $p_{\text{system}}$ the actual pressure. **Assumptions:** local thermodynamic equilibrium at the dissociation front and a known equilibrium curve. **Significance:** depressurization works by making $\Delta p>0$; thermal stimulation raises $p_{\text{eq}}$ so that the same system pressure becomes under-saturated. This is a modelling relation, not a value extracted from a cited source.

Hydrate thermodynamic and kinetic behaviour depends on promoting and inhibiting additives, and natural hydrates occur in geological sediments under specific stability conditions [CLM-PI00107]. CH₄–CO₂ replacement and hydrate-based CO₂ storage are actively reviewed pathways with field-scale replacement trials discussed in the literature [CLM-PI00108].

### B.2 Shale gas storage states and multi-mechanism transport

Shale gas exists as free gas in fractures and macropores, adsorbed gas on organic/mineral surfaces and dissolved gas in organic matter [CLM-PI00111]. A review reports adsorbed gas at 50–80% of original gas in place below 13.79 MPa and 30–50% above that pressure [CLM-PI00112] — source-reported, pressure-dependent ranges, not universal values. Gas transport combines viscous flow, slippage, Knudsen diffusion, surface diffusion of adsorbed gas and desorption [CLM-PI00113]. The apparent-permeability concept captures the slip contribution with a Klinkenberg-type correction

$$
k_{\text{app}} = k_\infty\left(1 + \frac{b}{p}\right)
$$

where $k_{\text{app}}$ is the pressure-dependent apparent permeability [m²], $k_\infty$ the intrinsic (high-pressure) permeability [m²], $b$ the slip factor [Pa] and $p$ pressure [Pa]. **Assumptions:** dilute-gas slip at the pore wall, a single effective pore size, and no concurrent surface diffusion in this simple form. **Significance:** as $p$ falls during production, $k_{\text{app}}$ rises — a mechanism absent from Darcy flow. Conventional Darcy models fail to match shale production because pore sizes of a few to hundreds of nanometres make rarefaction, slippage and Knudsen diffusion significant [CLM-PI00114]. Molecular dynamics, lattice-Boltzmann and pore-network models are used to study these mechanisms and upscale them [CLM-PI00115].

### B.3 Hydraulic fracturing as a chemical—transport coupling

Horizontal drilling with multi-stage hydraulic fracturing enabled commercial shale-gas development, and in one simulation study fracture parameters were more sensitive than reservoir parameters in forecasting — a single-study sensitivity, not a universal ranking [CLM-PI00118]. Fracturing-fluid additives react with shale minerals and organic matter, causing dissolution and precipitation that can either increase or reduce porosity, permeability and recovery [CLM-PI00116]. **Causal chain:** additive–mineral reaction → dissolution opens pores / precipitation plugs them → competing effect on conductivity. This is why stimulation design cannot be separated from geochemistry. A Chemical Reviews assessment estimates recovery below 25% for gas and below 5% for oil from tight hydraulically fractured shales [CLM-PI00117] — source-reported estimates for US tight shales.

### B.4 Underground storage: containment under cyclic operation

Underground hydrogen storage uses depleted hydrocarbon reservoirs, aquifers and man-made cavities such as salt caverns [CLM-PI00109]. Storage in depleted reservoirs raises caprock-integrity concerns because long-term cyclic injection and withdrawal perturb stress and can reactivate faults or fractures as leakage pathways [CLM-PI00110]. **Mechanism:** pressure cycling → effective-stress change on pre-existing discontinuities → shear reactivation → permeability increase along the seal. Biogeochemical reactions coupled to stress add a second, chemistry-driven pathway. This is a *research need*, not a demonstrated universal failure. CO₂ and natural-gas storage share the containment problem; CO₂ WAG couples recovery to retention [CLM-PI00021][CLM-PI00019].

## C. Subfields and research topics

| Subfield ID | Name | Treatment and evidence |
|---|---|---|
| SUB-PI-07-01 | Gas hydrates | Clathrate structure, production concepts, field trials, CO₂ exchange [CLM-PI00099][CLM-PI00104][CLM-PI00105] |
| SUB-PI-07-02 | Shale/coalbed methane | Storage states, apparent permeability, fracturing reactions [CLM-PI00111][CLM-PI00113][CLM-PI00116] |
| SUB-PI-07-03 | Underground H₂/CO₂/natural-gas storage | Depleted reservoirs/aquifers/caverns, caprock integrity [CLM-PI00109][CLM-PI00110][CLM-PI00108] |

**Research topics.** `TOP-PI-26` Gas hydrate fundamentals and flow assurance [CLM-PI00099][CLM-PI00102]; `TOP-PI-27` Natural gas hydrate production and CO₂ exchange [CLM-PI00104][CLM-PI00105][CLM-PI00108]; `TOP-PI-28` Shale and coalbed methane transport and stimulation [CLM-PI00111][CLM-PI00113][CLM-PI00118]; `TOP-PI-29` Underground hydrogen, CO₂ and natural-gas storage [CLM-PI00109][CLM-PI00110].

**Open questions.** `QST-PI-028` Which green kinetic inhibitors can replace thermodynamic inhibitors at deepwater pressure? [CLM-PI00107]; `QST-PI-029` Can CH₄–CO₂ replacement recover methane and store CO₂ at commercially relevant rates with stable hydrate mechanics? [CLM-PI00108][CLM-PI00106]; `QST-PI-030` How should apparent-permeability models integrate slip, Knudsen and surface diffusion so forecasts transfer between basins? [CLM-PI00113][CLM-PI00115]; `QST-PI-031` How do biogeochemical reactions and cyclic stress alter injectivity/seal integrity over many H₂ cycles? [CLM-PI00110][CLM-PI00109]; `QST-PI-032` What cushion-gas strategy minimises H₂ loss and separation cost while keeping deliverability? [CLM-PI00109].

**Established vs emerging.** Established: hydrate phase-equilibrium/inhibition practice, multi-mechanism shale transport concepts, horizontal/multi-stage fracturing, cavern and depleted-reservoir storage [CLM-PI00100][CLM-PI00114][CLM-PI00118][CLM-PI00109]. Emerging: CH₄–CO₂ exchange with storage, green kinetic inhibitors, pore-scale upscaling and cyclic-caprock integrity assessment [CLM-PI00108][CLM-PI00107][CLM-PI00115][CLM-PI00110]. An *open question* (commercial-rate exchange) is distinct from a *known limitation* (few hydrate exploitation technologies judged commercially usable) [CLM-PI00105].

## D. Research methods

| Method (vocabulary ID) | What it investigates | Principal limitation |
|---|---|---|
| High-pressure phase-equilibrium and kinetic cells (`MTH-030`) | Hydrate formation/dissociation conditions, additive effects | System-specific; extrapolation to sediment is non-trivial [CLM-PI00107] |
| Numerical reservoir simulation for hydrates (`MTH-001`-adjacent) | Production forecasts and resource assessment | Advanced capability but key data gaps remain [CLM-PI00106][CLM-PI00105] |
| Molecular dynamics / LBM / pore-network (`MTH-004`, `MTH-005`, `MTH-003`) | Nanopore gas transport and upscaling [CLM-PI00115] | Requires pore-scale inputs; field transferability unresolved |
| Adsorption isotherms and breakthrough (`MTH-028`, `MTH-029`) | Adsorbed-gas fraction, cushion-gas and injectivity [CLM-PI00112][CLM-PI00109] | Adsorbed fraction is pressure- and system-dependent |
| Geomechanical/chemical coupled modelling (positional) | Caprock reactivation under cycling [CLM-PI00110] | Long-term cycle data scarce |
| Core/fracturing-fluid reaction tests (`MTH-030`, `MTH-027`) | Dissolution/precipitation and conductivity change [CLM-PI00116] | Competing reactions make outcome system-specific |

## E. Technologies and engineering systems

Systems include hydrate inhibition/anti-agglomeration injection, depressurization and thermal-stimulation well completions, CH₄–CO₂ exchange facilities, horizontal multi-stage fracturing assemblies, and storage caverns/depleted-reservoir well systems with cushion-gas management. Cross-cutting IDs: `TEC-004` packed column for gas–liquid contact in sweetening/hydrate loops, `TEC-013` adsorbent contactor for swing/adsorption analogues, and `TEC-014` digital-twin platforms for storage monitoring.

**Schematic synthesis of cited sources** (based on [CLM-PI00104][CLM-PI00108][CLM-PI00113][CLM-PI00109][CLM-PI00110]):

```mermaid
flowchart LR
  A[Hydrate-bearing sediment] --> B{Depressurize / heat / inhibit / exchange?}
  B -->|depressurization| C[Dissociation -> gas production]
  B -->|CH4-CO2 exchange| D[Methane recovery + CO2 storage]
  E[Shale matrix] --> F[Free + adsorbed + dissolved gas]
  F --> G[Slip, Knudsen, surface diffusion]
  G --> H[Apparent permeability > intrinsic at low p]
  I[Hydrogen / CO2 / gas] --> J[Depleted reservoir, aquifer or cavern]
  J --> K[Cyclic injection and withdrawal]
  K --> L{Caprock integrity maintained?}
  L -- no --> M[Fault reactivation / leakage pathway]
  L -- yes --> N[Storage with cushion gas]
```

## F. Industrial applications

- **Established commercial:** underground natural-gas storage in depleted reservoirs/aquifers/caverns and cavern-based hydrogen storage concepts [CLM-PI00109]; hydrate inhibition for flow assurance is routine where hydrates form [CLM-PI00102]; horizontal/multi-stage fracturing is commercial shale development [CLM-PI00118].
- **Pilot/demonstration:** short-term hydrate production field tests in the Mackenzie Delta, Alaska North Slope and Nankai Trough; few technologies are judged commercially usable [CLM-PI00105]. Field-scale CH₄–CO₂ replacement trials are discussed in reviews [CLM-PI00108]. Underground H₂ storage in depleted reservoirs remains an active demonstration area with integrity questions [CLM-PI00110].
- **Laboratory:** phase-equilibrium cells, pore-scale simulation, adsorption tests and fracturing-fluid reaction experiments [CLM-PI00107][CLM-PI00115][CLM-PI00116].
- **Industrial processes/applications (`PRC`, `APP`):** no assigned PRC ID covers hydrate production or storage; `CLM-PI00021` connects CO₂-WAG to `APP-002` CO₂ utilisation only indirectly through `FLD-PI-02`. `APP-007` energy storage is the natural tag for underground H₂ storage [CLM-PI00109]. No new IDs are invented.

## G. Current research and open problems

**Open questions:** green kinetic inhibitors under deepwater conditions [CLM-PI00107]; commercially relevant CH₄–CO₂ exchange with stable mechanics [CLM-PI00108][CLM-PI00106]; transferable apparent-permeability models [CLM-PI00113][CLM-PI00115]; cyclic injectivity and seal integrity for H₂ [CLM-PI00110][CLM-PI00109]; cushion-gas strategy [CLM-PI00109].

**Established limitations:** few hydrate exploitation technologies judged commercially usable [CLM-PI00105]; recovery from tight shales estimated below 25% gas and 5% oil [CLM-PI00117]; adsorbed-gas fraction is pressure-dependent [CLM-PI00112]; caprock/fault reactivation is a documented concern under cycling [CLM-PI00110]; simulation capability is advanced but data gaps persist [CLM-PI00106].

**Contradiction/qualification preserved.** The fracture-parameter sensitivity ranking comes from one study and is not presented as universal [CLM-PI00118]; the recovery estimates are US-tight-shale specific [CLM-PI00117]. No silent generalisation is made.

## H. Recent developments and future directions

**Foundations:** Sloan's Nature review of hydrate fundamentals [CLM-PI00099][CLM-PI00100][CLM-PI00101]; the USGS/SPE assessment of hydrate production technology [CLM-PI00106].

**Last 5–10 years:** a 2020 Chemical Society Review maps hydrates in sustainable chemistry, including separation/desalination uses [CLM-PI00103][CLM-PI00107]; a 2021 underground-hydrogen-storage review classifies storage media [CLM-PI00109]; 2019–2021 reviews establish multi-mechanism shale transport and the failure of Darcy-only models [CLM-PI00113][CLM-PI00114]; a 2022 Chemical Reviews paper quantifies fracturing-fluid/mineral reactions and low recovery [CLM-PI00116][CLM-PI00117]; a 2023 modelling review and a 2025 caprock review add numerical and integrity detail [CLM-PI00105][CLM-PI00110].

**Latest:** a 2026 review couples hydrate production with CO₂ storage via clathrates [CLM-PI00108][CLM-PI00107]. It is used here only for the documented existence of reviewed pathways, not for a maturity claim.

**Plausible future directions (explicitly speculative):** (a) CH₄–CO₂ exchange co-designed with CCUS containment requirements [CLM-PI00108][CLM-PI00021]; (b) green inhibitors stable at deepwater pressure [CLM-PI00107]; (c) coupled geochemical–geomechanical models for many-cycle H₂ storage [CLM-PI00110][CLM-PI00109]. No maturity or importance ranking is asserted.

## I. Learning and literature pathway

**Foundational:** Sloan (2003), *Fundamental principles and applications of natural gas hydrates* [CLM-PI00099][CLM-PI00100]; Bear's porous-media text for the Darcy baseline that this field extends [CLM-PI00001].

**High-quality reviews:** Hassanpouryouzband et al. (2020) on hydrates in sustainable chemistry [CLM-PI00103][CLM-PI00107]; Li & Xu (2016) on hydrate production concepts and field tests [CLM-PI00104][CLM-PI00105]; Zhang et al. (2019) and the 2021 *Gas Flow Models of Shale* review for nanopore transport [CLM-PI00113][CLM-PI00114]; Zivar et al. (2021) on underground H₂ storage [CLM-PI00109].

**Original/assessment research:** Moridis et al. (USGS/SPE) simulation-based resource and technology assessment [CLM-PI00106]; the 2022 Chemical Reviews fracturing-chemistry paper [CLM-PI00116][CLM-PI00117]; the 2020 molecular-to-pore-scale simulation review [CLM-PI00115].

**Reading order:** hydrate structure/phase behaviour [CLM-PI00099][CLM-PI00100] → production concepts and trials [CLM-PI00104][CLM-PI00105] → shale storage states and transport [CLM-PI00111][CLM-PI00113] → fracturing chemistry [CLM-PI00116] → storage media and integrity [CLM-PI00109][CLM-PI00110] → CO₂ exchange [CLM-PI00108].

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-PI-01` Reservoir Engineering | `related_to` | Darcy baseline extended by slip/Knudsen/desorption [CLM-PI00001][CLM-PI00114] |
| `FLD-PI-04` Drilling, Completion and Well Integrity | `related_to` | Shared stimulation-fluid damage chemistry [CLM-PI00116] |
| `FLD-PI-02` Enhanced Oil Recovery | `related_to` | CO₂-WAG couples recovery and retention [CLM-PI00021][CLM-PI00019] |
| `FLD-EN-05` Carbon Capture, Utilization and Storage | `related_to` | Hydrate CO₂ storage and geological containment [CLM-PI00108][CLM-PI00110] |
| `FLD-EN-02` Hydrogen Technologies | `related_to` | H₂ supply side of underground storage [CLM-PI00109] |
| `FLD-EM-02` Molecular/Multiscale Simulation | `uses_method` | MD/LBM/pore-network as methods, not a reclassification [CLM-PI00115] |
| `APP-007` energy storage | `serves_application` | Underground H₂ storage [CLM-PI00109] |
| `MTH-004`, `MTH-028`, `MTH-029`, `MTH-030` | `uses_method` | See Section D |
| `TEC-004`, `TEC-013`, `TEC-014` | `employs_technology` | Gas contact, adsorption contactors, monitoring platforms |
| `SUB-PI-07-01` … `SUB-PI-07-03` | `subset_of` | Each listed subfield is a subset_of this field. All three assigned subfields treated |

**Claim IDs used:** CLM-PI00099, CLM-PI00100, CLM-PI00101, CLM-PI00102, CLM-PI00103, CLM-PI00104, CLM-PI00105, CLM-PI00106, CLM-PI00107, CLM-PI00108, CLM-PI00109, CLM-PI00110, CLM-PI00111, CLM-PI00112, CLM-PI00113, CLM-PI00114, CLM-PI00115, CLM-PI00116, CLM-PI00117, CLM-PI00118 (20 field claims; plus cross-field CLM-PI00001, CLM-PI00019 and CLM-PI00021 where indicated). All resolve in `the collection's source recordsl` to sources SRC-PI0050 – SRC-PI0062 and SRC-PI0001, SRC-PI0009, SRC-PI0014.

**Explicit uncertainty statement:** Field tests are not commercial production [CLM-PI00105]; the <25%/<5% recovery estimates and 50–80%/30–50% adsorbed-gas ranges are source-reported and system-specific [CLM-PI00117][CLM-PI00112]; the fracture-parameter sensitivity is one study's result [CLM-PI00118]. The $\Delta p$ and Klinkenberg expressions are standard modelling forms, not values extracted from cited sources. Underground CO₂ storage is covered through hydrate exchange and cross-reference; no standalone nuclear or storage field is created under Q2.
