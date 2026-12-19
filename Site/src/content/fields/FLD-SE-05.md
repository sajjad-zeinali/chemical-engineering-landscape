---
id: FLD-SE-05
title: Membrane Separations
domain: DOM-SE
domain_name: Separation Processes and Unit Operations
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 11
claim_count: 13
subfields_covered: 5
coverage_notes: "All five SUB-SE-05-* subfields are covered, with solution–diffusion transport, the pressure-driven spectrum, gas separation, pervaporation, contactors, concentration polarization, fouling and low-energy desalination sourced. A documented disagreement between transport descriptions is preserved as UNCERTAIN. Plant-specific performance figures are review-level, and no independent vendor or plant dataset was retrieved."
---

# FLD-SE-05 — Membrane Separations

## A. Overview and scope

A membrane is a thin selective barrier that separates by differences in sorption and mobility (dense membranes) or by size exclusion (porous membranes). A transmembrane driving force — pressure, partial pressure, concentration or chemical-potential difference — drives flux; the product streams are a permeate and a retentate/concentrate. The same transport formalism spans reverse osmosis (RO), nanofiltration (NF), ultrafiltration (UF), microfiltration (MF), gas separation and pervaporation [CLM-SE00037][CLM-SE00038][CLM-SE00039].

**Role in Chemical Engineering.** Transport rests on `FLD-TF-02` (diffusion and convective transport) and `FLD-TF-03` (solution thermodynamics, osmotic pressure). Module and process design are shared with `FLD-PS-02`; membrane materials connect to `FLD-MA-04`. Water treatment applications live in `FLD-EN-07`; carbon capture via membranes is an application tag on `FLD-EN-05`, not a reclassification. Cross-flow filtration overlaps mechanically with `FLD-SE-07` [CLM-SE00063].

**Objectives.** (i) Reach a target flux and selectivity/rejection; (ii) preserve performance against fouling and concentration polarization; (iii) minimize specific energy and cleaning frequency; (iv) package area into modules with high packing density and manageable pressure drop [CLM-SE00040][CLM-SE00042][CLM-SE00046].

**Boundaries and out of scope.** Bulk absorption and stripping (`FLD-SE-02`), solid adsorbents (`FLD-SE-04`) and distillation (`FLD-SE-01`) are separate operations even when they target the same mixture. Reactive membrane reactors belong to `FLD-RE-*`; electrodialysis and ion-exchange membranes are not treated here.

## B. Scientific and engineering foundations

### 1. Solution–diffusion transport

In the solution–diffusion model a permeant sorbs into the membrane, diffuses down its chemical-potential gradient and desorbs on the other side; flux is

$$J_i = \frac{P_i\,\Delta p_i}{\delta}, \qquad P_i = D_i S_i,$$

where $J_i$ is molar flux (mol m$^{-2}$ s$^{-1}$), $P_i$ permeability (mol m m$^{-2}$ s$^{-1}$ Pa$^{-1}$), $\Delta p_i$ the transmembrane partial-pressure difference, $\delta$ the selective-layer thickness, $D_i$ diffusivity and $S_i$ the solubility coefficient [CLM-SE00037]. **Assumptions:** dense, non-porous selective layer; sorption equilibrium at both interfaces; steady diffusion. **Engineering significance:** selectivity arises from differences in sorption ($S_i$) and mobility ($D_i$), so material design and thin-film fabrication are two independent levers.

### 2. Unification of membrane processes

The same equations describe gas separation, pervaporation and RO with different boundary pressures relative to the saturation vapour pressure: gas separation has both sides below saturation, pervaporation has a permeate vapour, and RO operates with both sides liquid above saturation [CLM-SE00038][CLM-SE00047]. **Assumption:** solution–diffusion applies and interfacial sorption is linear or Henry-like. This unification is the model's central engineering value, allowing one permeability coefficient to inform several processes.

### 3. Pressure-driven spectrum

Pressure-driven processes are differentiated by pore size and pressure: MF and UF remove particulates and macromolecules, NF rejects multivalent ions, and RO rejects dissolved salts by solution–diffusion [CLM-SE00039]. The causal chain is pore/Free-volume scale → dominant transport and rejection mechanism → required operating pressure → energy demand.

### 4. RO net driving force and concentration polarization

For water transport, $J_w = A(\Delta p - \Delta\pi)$, with $A$ the water permeability coefficient, $\Delta p$ the applied transmembrane pressure and $\Delta\pi$ the osmotic-pressure difference between feed and permeate. Concentration polarization raises solute concentration and therefore osmotic pressure at the membrane surface above bulk values, reducing the effective driving force and promoting scaling; it is thus a direct cause of flux decline beyond intrinsic membrane resistance [CLM-SE00041]. **Assumptions:** film model near the surface; $\pi$ increases with local solute concentration.

### 5. Fouling categories and consequences

RO fouling is categorized as organic, inorganic (scaling), colloidal/particulate and biological; each adds hydraulic resistance, raises required feed pressure, increases cleaning frequency and degrades rejection over time [CLM-SE00042]. The causal loop is: deposited layer → added resistance → higher pressure for constant flux → greater compaction and further deposition.

### 6. A preserved disagreement on transport description

Sources disagree on the descriptive adequacy of solution–diffusion for dense membranes. Baker and Mulder present it as the unifying standard model, whereas Freger and Ramon (2024) defend it explicitly against critiques favouring pore-flow or irreversible-thermodynamics descriptions; no citable consensus on a single universally valid description was found [CLM-SE00045]. Both positions are retained.

### 7. Thermodynamic limits of low-energy desalination

A low-energy SWRO review identifies three improvement axes: minimizing irreversible work in the high-pressure pump and energy-recovery devices, lowering feed osmotic pressure (only possible with additional low-salinity water), and recovering osmotic energy from the concentrate; each has a distinct practical limit [CLM-SE00043]. This frames energy reduction as a system problem, not only a membrane-material problem.

## C. Subfields and research topics

| Subfield ID | Name | Characteristic objects | Status |
|---|---|---|---|
| `SUB-SE-05-01` | RO/NF/UF/MF | rejection spectra, osmotic pressure, pore size | Established, active |
| `SUB-SE-05-02` | gas separation | permeability/selectivity, pressure ratio, modules | Established |
| `SUB-SE-05-03` | pervaporation | dense membrane, vapour-pressure driving force | Established, niche |
| `SUB-SE-05-04` | membrane contactors | non-dispersive interface, porous membrane | Emerging |
| `SUB-SE-05-05` | fouling | organic/inorganic/colloidal/biofouling, autopsies | Established, active |

**Research topics (objects of study).**

- `TOP-SE-13` Membrane transport theory and structure–performance relations: solution–diffusion versus pore-flow and the permeability–selectivity trade-off [CLM-SE00037][CLM-SE00045].
- `TOP-SE-14` Fouling mechanisms and antifouling membrane design [CLM-SE00042][CLM-SE00044].
- `TOP-SE-15` Low-energy desalination and emerging membrane processes, including contactors [CLM-SE00043][CLM-SE00048].

**Representative research questions.** `QST-SE-21` (which transport description is valid for a given dense membrane — open); `QST-SE-22` (shifting the permeability–selectivity upper bound without losing stability — open); `QST-SE-23` (dominant foulant–surface interaction under real multi-foulant feed — open); `QST-SE-24` (CFD fouling models across cost/accuracy — open); `QST-SE-25` (largest practically obtainable low-energy SWRO gain — partly addressed).

**Established vs emerging.** Spiral-wound RO modules and gas-separation modules are established; membrane contactors are treated explicitly in modern texts but are less mature [CLM-SE00046][CLM-SE00048]. A *known limitation* is fouling and its consequences [CLM-SE00042]; an *open question* is the correct transport description [CLM-SE00045].

## D. Research methods

- **Permeation cells / pressure–volumetric and chromatographic assays** — measure permeability and selectivity; limitation: pure-gas values may not predict mixture permeation [CLM-SE00037].
- **MTH-027 chromatography** — assay solute concentrations in feed, permeate and concentrate; limitation: sampling can disturb the boundary layer.
- **Membrane autopsies** — post-mortem surface analysis identifies fouling type and guides cleaning; limitation: reflects history, not real-time mechanism [CLM-SE00042].
- **MTH-019 XPS / MTH-020 SEM–TEM** — surface chemistry and morphology for antifouling design; characterization, not performance proof [CLM-SE00044].
- **MTH-001 CFD** — resolves concentration polarization and foulant deposition; limitation: closure choices dominate near-wall predictions [CLM-SE00041].
- **Process simulation (`FLD-PS-02`) and MTH-034 pinch analysis** — stage cut, recovery and energy integration; sensitive to property and fouling assumptions [CLM-SE00043].
- **MTH-032 TEA** — compares energy-recovery and pretreatment options; sensitive to electricity and membrane-replacement prices [CLM-SE00040].

## E. Technologies and engineering systems

`TEC-003` membrane modules: spiral-wound units dominate RO, UF and high-pressure gas separation, while hollow-fibre modules are used where high packing density and shell-side high-pressure operation are needed [CLM-SE00046]. Other elements: high-pressure pumps and energy-recovery devices, membrane contactor cascades, pretreatment and cleaning-in-place systems [CLM-SE00043][CLM-SE00048]. Reference process `PRC-005` RO desalination.

Schematic synthesis of cited sources (not a plant drawing):

```
SWRO:  seawater -> [pretreatment] -> [HP pump + ERD] -> [spiral-wound RO] -> permeate | concentrate -> ERD
Gas:   feed gas -> [compressor] -> [module bank] -> permeate | retentate (recycle/vent)
Contactor: gas phase | porous membrane | liquid absorbent  (no phase dispersion, no flooding)
```

The causal link in RO is that pretreatment controls fouling, fouling controls required pressure, and pressure together with energy recovery controls specific energy [CLM-SE00042][CLM-SE00043].

## F. Industrial applications

**Established commercial.** Reviews report RO at roughly 70% of installed desalination capacity and specific energy consumption near 1.8 kWh per cubic metre for modern seawater RO [CLM-SE00040]. These are review-level figures; plant-specific values vary with salinity, recovery and pretreatment. Gas separation and UF/MF are served by the same module families [CLM-SE00046].

**Pilot/demonstration.** Osmotically driven processes and membrane contactors are presented as emerging configurations in the reviewed texts; no citable data in the consulted sources for a named pilot plant or commercial installation of these configurations in the consulted SE sources [CLM-SE00048].

**Laboratory.** Antifouling surface engineering — increased hydrophilicity, reduced roughness, tuned charge, zwitterionic grafting and nanomaterial incorporation — is demonstrated at laboratory scale, aimed at weakening foulant–surface adhesion [CLM-SE00044]. The solution–diffusion debate is an active theoretical topic [CLM-SE00045].

**Barriers documented.** Fouling and scaling, concentration polarization, the permeability–selectivity trade-off, and cleaning/replacement cost are all documented in the consulted sources [CLM-SE00041][CLM-SE00042][CLM-SE00044]. Where no barrier was documented, none is asserted.

## G. Current research and open problems

**Open questions:** `QST-SE-21`–`QST-SE-25`. The transport-description disagreement is preserved rather than resolved [CLM-SE00045]; the dominant foulant interaction under real multi-foulant feeds is unresolved [CLM-SE00042]; whether CFD fouling models can serve all fouling types is open (`QST-SE-24`).

**Established limitations (not open questions):** fouling categories and their consequences [CLM-SE00042], concentration-polarization-driven flux decline [CLM-SE00041], and the practical limits of each low-energy SWRO axis [CLM-SE00043]. These constrain design today even if the open questions were answered.

## H. Recent developments and future directions

**Foundations stratum.** Mulder's transport and module-design chapters [SRC-SE0008] and Baker's 3rd edition [SRC-SE0007] establish solution–diffusion, the pressure-driven spectrum and module families; the 4th edition [SRC-SE0006] updates them and adds membrane contactors [CLM-SE00037][CLM-SE00039][CLM-SE00048].

**Recent-research stratum (≈2016–2026).** A 2020 review quantifies SWRO capacity share and energy use and structures the three low-energy axes [SRC-SE0024][SRC-SE0015]; 2020–2021 reviews systematize fouling types, autopsies and antifouling strategies [SRC-SE0017][SRC-SE0025] [CLM-SE00040][CLM-SE00042][CLM-SE00044]. A 2024 paper explicitly defends solution–diffusion against critique [SRC-SE0032].

**Latest stratum.** The 2024 Freger–Ramon contribution [SRC-SE0032] and the 2024 fouling/autopsy review [SRC-SE0017] are the most recent retrieved items. Antifouling surface design, multi-foulant realism and low-energy system integration are active directions; they are not claims of universal industrial adoption.

## I. Learning and literature pathway

**Foundations (any date).** Mulder, *Basic Principles of Membrane Technology*, 2nd ed., Kluwer/Springer, 1996 — transport, processes, polarization/fouling and module design [SRC-SE0008]. Baker, *Membrane Technology and Applications*, 3rd ed., Wiley, 2012 — solution–diffusion pressure profiles and module descriptions [SRC-SE0007]. Seader, Henley & Roper, *Separation Process Principles*, 3rd ed., Wiley, 2011 — membrane operations in context [SRC-SE0001]. Coulson & Richardson Vol. 2, 5th ed. — cross-flow filtration and membrane separation chapters [SRC-SE0012].

**Advanced.** Baker, *Membrane Technology and Applications*, 4th ed., Wiley, 2023, doi:10.1002/9781119686026 — updated transport theory, RO, gas separation and contactors [SRC-SE0006]. Blahušiak et al., *Sep. Purif. Technol.*, 2018 — separation-process selection framework [SRC-SE0023].

**Recent reviews/original research.** Park et al., "Towards a low-energy seawater reverse osmosis desalination plant", *J. Membr. Sci.* 595, 117607 (2020), doi:10.1016/j.memsci.2019.117607 [SRC-SE0015]. Philibert et al., *Desalination* (2024), doi:10.1016/j.desal.2024.118188 — fouling/scaling autopsies [SRC-SE0017]. Qrenawi & Abuhabib, *Desalination and Water Treatment* 208, 43–69 (2020) [SRC-SE0024]. Zhao et al., *Desalination* 499, 114857 (2021), doi:10.1016/j.desal.2020.114857 — antifouling design [SRC-SE0025]. Freger & Ramon, *Journal of Membrane Science Letters* (2024) — defence of solution–diffusion [SRC-SE0032].

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-TF-02` | related_to | diffusion and boundary-layer transport underpin flux [CLM-SE00041] |
| `FLD-TF-03` | related_to | osmotic pressure and sorption thermodynamics [CLM-SE00037] |
| `FLD-EN-07` | related_to | water and wastewater treatment application tag |
| `FLD-SE-07` | related_to | cross-flow filtration and cake control overlap [CLM-SE00063] |
| `FLD-SE-02` | related_to | alternative gas-treating route outside this field's scope |
| `FLD-MA-04` | related_to | membrane material and surface engineering [CLM-SE00044] |
| `TEC-003` | employs_technology | spiral-wound and hollow-fibre modules [CLM-SE00046] |
| `PRC-005` | implemented_as | RO desalination process [CLM-SE00040] |
| `MTH-001` | uses_method | CFD of concentration polarization and fouling [CLM-SE00041] |

**Claim IDs used:** CLM-SE00037, CLM-SE00038, CLM-SE00039, CLM-SE00040, CLM-SE00041, CLM-SE00042, CLM-SE00043, CLM-SE00044, CLM-SE00045, CLM-SE00046, CLM-SE00047, CLM-SE00048; CLM-SE00063 is used for a cross-field scope link.

**Uncertainty statement.** The capacity share and specific-energy figures are review-level with unspecified plant boundaries [CLM-SE00040], and the disagreement on the validity of solution–diffusion remains unresolved [CLM-SE00045]. No named commercial plant dataset, no vendor-verified performance guarantee and no citable pilot data for membrane contactors or osmotically driven processes were found; these gaps are recorded as `no citable data in the consulted sources` rather than filled with plausible values.
