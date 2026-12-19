---
id: FLD-TF-01
title: Fluid Mechanics and Multiphase Flow
domain: DOM-TF
domain_name: Foundations and Transport Phenomena
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 15
subfields_covered: 7
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All seven assigned subfields are covered and all ten quality gates are met: scope and boundaries,
  governing equations with assumptions, subfields/topics/questions, method-topic separation,
  technologies and industrial applications, open problems, literature, traceable claims, explicit
  uncertainty and valid IDs/relations. Coverage is strongest for single-phase fundamentals and
  gas-solid systems; granular kinetic theory and gas-liquid/liquid-liquid regime maps rest on fewer
  retrieved sources and are marked where evidence thins. No claim is made that the search was exhaustive.
---

# FLD-TF-01 — Fluid Mechanics and Multiphase Flow

## A. Overview and scope

This field studies the motion of single-phase and multiphase fluids and the governing balance laws that describe them. It is the momentum-transport pillar of `DOM-TF`, alongside heat and mass transfer (`FLD-TF-02`) and thermodynamics (`FLD-TF-03`). Its object of study is **how a fluid (or several coexisting fluids and a dispersed solid phase) moves, deforms and exchanges momentum**, not the chemical transformation of the material or the design of a particular reactor.

The unifying idea is that momentum, energy and species mass obey the same three-level balance structure — molecular, microscopic (differential) and macroscopic (integral) — with transport expressed as flux driven by a gradient plus generation by sources [CLM-TF00001]. The same structure reappears in `FLD-TF-02`, which is why the two fields share a foundational text [SRC-TF0001].

**Scope includes:** single-phase laminar and turbulent flow; gas–liquid, gas–solid and liquid–liquid flow regimes; bubbling and spouting; granular flow; flow in porous and packed media; interfacial momentum exchange; and the coupling between a continuous carrier phase and a dispersed phase [CLM-TF00004].

**Explicitly out of scope, with homes elsewhere:**

- Chemical reaction and reactor hydrodynamics coupled to kinetics → `FLD-RE-01`, `FLD-RE-02`.
- Reservoir-scale porous-media flow, upscaling and history matching → `FLD-PI-01` (Rule 5 of the taxonomy design); fundamental transport in porous media stays here.
- Separation equipment performance (cyclones as separators,columns) → `FLD-SE-07`, `FLD-SE-01`; the fluid mechanics of cyclones is cross-referenced, not duplicated.
- Non-Newtonian constitutive behaviour as the primary object → `FLD-TF-05`; Newtonian flow here uses a constant viscosity.
- Development of CFD/DEM/LBM as numerical methods for chemical systems → `FLD-EM-01`; this field *uses* those methods (`MTH-001`, `MTH-002`, `MTH-003`, `MTH-004`).

**Why it matters:** flow determines mixing, residence, heat and mass transfer coefficients, pressure drop and solids suspension in nearly every chemical process. In multiphase systems the stochastic distribution of the dispersed phase makes the problem intrinsically harder than single-phase flow [CLM-TF00004], and this is where most open problems lie.

## B. Scientific and engineering foundations

### 1. Conservation of mass (continuity)

$$\frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{u}) = 0$$

- $\rho$ — fluid density (kg m⁻³); $\mathbf{u}$ — velocity vector (m s⁻¹); $t$ — time (s).
- **Assumptions:** continuum hypothesis; no mass creation. For incompressible flow, $\rho$ is constant and the equation reduces to $\nabla\cdot\mathbf{u}=0$.
- **Significance:** any velocity field proposed for reactor, pipe or bed design must satisfy this constraint; it is the first check on a CFD solution [SRC-TF0001].

### 2. Conservation of momentum — Navier–Stokes

$$\rho\left(\frac{\partial\mathbf{u}}{\partial t}+\mathbf{u}\cdot\nabla\mathbf{u}\right) = -\nabla p + \mu\nabla^{2}\mathbf{u} + \rho\mathbf{g}$$

- $p$ — pressure (Pa); $\mu$ — dynamic viscosity (Pa s); $\mathbf{g}$ — gravitational acceleration (m s⁻²).
- **Assumptions:** Newtonian constitutive relation $\tau = \mu\,\dot{\gamma}$; incompressible flow; continuum; no-slip at solid walls (except where rarefaction matters). The left-hand side is inertia (local + convective); the right-hand side is pressure, viscous and body forces [CLM-TF00002] [SRC-TF0001] [SRC-TF0002].
- **Significance:** the balance explains *why* boundary layers form: no-slip creates a velocity gradient at the wall, viscous diffusion transports vorticity away from it, and the ratio of convection to diffusion sets the layer thickness [CLM-TF00012]. This in turn controls wall shear, heat transfer and mass transfer.

### 3. Reynolds number and regime

$$Re = \frac{\rho u L}{\mu}$$

- $L$ — characteristic length (m), e.g. pipe diameter or particle diameter.
- **Assumptions:** a single length and velocity scale represent the flow.
- **Significance:** $Re$ compares inertial to viscous transport. Low $Re$ gives reversible, laminar, diffusion-dominated flow; high $Re$ gives turbulence, with a cascade of scales and greatly enhanced mixing [CLM-TF00003] [SRC-TF0002]. Turbulence is not a separate physics but a consequence of inertial nonlinearity in the same balance equation.

### 4. Interphase momentum exchange

For an isolated small sphere at low particle Reynolds number, Stokes drag is $F_D = 3\pi\mu d_p u_{rel}$; at higher $Re_p$ a drag coefficient form $F_D = \tfrac{1}{2} C_D \rho_f A_p u_{rel}^2$ is used, with $C_D$ depending on $Re_p$ and shape.

- $d_p$ — particle diameter (m); $u_{rel}$ — relative velocity (m s⁻¹); $A_p$ — projected area (m²); subscripts $f$, $p$ denote fluid and particle.
- **Assumptions:** Stokes form requires creeping flow, a rigid sphere, infinite dilution and no wall effects.
- **Significance:** drag is the mechanism by which the carrier phase accelerates particles; Newton's third law gives the equal and opposite reaction on the fluid, which is the origin of two-way coupling [CLM-TF00005] [SRC-TF0003].

### 5. Flow in porous media

At macroscopic scale, pore geometry is replaced by a permeability and a volumetric drag:

$$\mathbf{u}_{superficial} = -\frac{k}{\mu}\nabla p$$

- $k$ — permeability (m²); $\mathbf{u}_{superficial}$ — volumetric flux per unit area (m s⁻¹).
- **Assumptions:** laminar flow at pore scale, a representative elementary volume larger than pores but smaller than the equipment, and a isotropic medium for a scalar $k$.
- **Significance:** this upscaling is what lets a packed bed be designed without resolving every pore, but it loses pore-scale detail such as channeling and local velocity distributions [CLM-TF00010] [SRC-TF0001].

### 6. Multiphase coupling mechanisms

The retrieved review organises turbulent dispersed flow around three coupled mechanisms: (i) **preferential concentration**, in which inertial particles accumulate in particular regions of the turbulent carrier; (ii) **two-way coupling**, the exchange of momentum between phases; and (iii) **modulation** of carrier turbulence by the dispersed phase [CLM-TF00005]. The causal chain matters: preferential concentration changes local particle number density, which changes the local momentum exchange, which in turn alters the turbulence that produced the concentration pattern — a feedback loop rather than a one-way forcing [CLM-TF00006] [SRC-TF0003].

## C. Subfields and research topics

Using the assigned `SUB-` IDs and the topics/questions registered in `this collection`:

| Subfield ID | Name | Representative topics / questions |
|---|---|---|
| `SUB-TF-01-01` | single-phase | Boundary layers, turbulence structure (`QST-TF-05`, partially addressed) |
| `SUB-TF-01-02` | gas–liquid | Bubble-laden turbulent flow, preferential concentration (`TOP-TF-01`) |
| `SUB-TF-01-03` | gas–solid | Fluidization regimes (`TOP-TF-02`), Geldart groups |
| `SUB-TF-01-04` | liquid–liquid | Droplet-laden flow and interphase exchange (`TOP-TF-01`) |
| `SUB-TF-01-05` | granular flow | Contact force networks and particle-resolved DEM [CLM-TF00008] (`TOP-TF-17`) |
| `SUB-TF-01-06` | porous-media flow | Upscaled pressure-drop description (`TOP-TF-03`) |
| `SUB-TF-01-07` | turbulence | Carrier-phase turbulence and its modulation (`TOP-TF-01`) |

**Established directions:** single-phase turbulence theory [SRC-TF0002]; macroscopic porous-media flow [SRC-TF0001]; gas-fluidization regime classification [CLM-TF00007].

**Emerging/active directions:** preferential concentration and two-way/two-way-plus-four-way coupling in turbulence [SRC-TF0003]; particle-resolved simulation that follows contacts and particle motion individually [CLM-TF00008], validated against photoelastic experiment [CLM-TF00009]; reassessment of established empirical classifications after fifty years [SRC-TF0005].

**Open research question vs known engineering limitation:** whether a single closure can represent two-way coupling across Stokes numbers is an open question (`QST-TF-02`, open). That Stokes' law is invalid outside creeping flow is a known, established limitation, not an open question.

## D. Research methods

| Method ID | Name | What it investigates | Principal limitation |
|---|---|---|---|
| `MTH-001` | CFD | Continuum velocity/pressure fields, regime transition, scale-up | Requires closure models for multiphase exchange; results depend on grid and closure [CLM-TF00011] |
| `MTH-002` | CFD-DEM | Coupled fluid field + individual particle trajectories | Computationally expensive; contact parameters must be calibrated |
| `MTH-003` | DEM | Contact force networks, mixing, segregation, packing | Contact-law parameters are uncertain; validation is case-specific [CLM-TF00009] |
| `MTH-004` | LBM | Pore-scale flow and interface dynamics | Limited high-Reynolds-number stability; complex boundary conditions |
| `MTH-005` | DNS/LES | Resolved turbulence–particle interaction | Cost scales steeply with Reynolds number; cannot reach industrial scales |
| `MTH-027` (shared) | chromatography / tracer methods | Residence and mixing characterisation (see `FLD-RE-01`) | Indirect inference of velocity fields |
| — | photoelastic experimental analysis | Validation of DEM force networks | Limited to model materials and transparent analogues [SRC-TF0006] |

Methods are distinct from topics: CFD and DEM are *ways of studying* preferential concentration or fluidization; they are not themselves objects of study here.

## E. Technologies and engineering systems

Relevant cross-cutting technology IDs: `TEC-001` (fluidized/spouted bed), `TEC-003` (membrane module, as a porous boundary), `TEC-006` (heat exchanger, as a flow configuration), `TEC-011` (microfluidic chip).

**Schematic synthesis of cited sources — gas-fluidized bed:**

```text
gas inlet → plenum/distributor → bed of solids → freeboard → cyclone/dust filter → gas outlet
                 ↑                    ↑
            pressure drop      solids circulation / entrainment
```

- The distributor sets the inlet velocity relative to the minimum fluidization velocity; below it the bed is fixed, above it the bed expands and may bubble. Group A powders expand before bubbling, group B bubble at the minimum fluidization velocity, group C resist fluidization and group D spout [CLM-TF00062] [SRC-TF0004].
- The freeboard and cyclone determine entrainment and solids return; cyclone *separation performance* belongs to `FLD-SE-07`, while the gas–solid flow pattern belongs here.
- Packed beds and porous contactors share the same upscaled pressure-drop description [CLM-TF00010].

## F. Industrial applications

**Established commercial:** fluidized-bed reactors and spouted beds (`TEC-001`) in petrochemical and mineral processing [SRC-TF0004]; pneumatic conveying and hopper storage of powders [SRC-TF0024]; packed-bed contactors in refining and gas treatment (`PRC-002`, `PRC-004`).

**Pilot/demonstration:** dense-phase conveying and standpipe systems; staged gas–solid contactors [SRC-TF0024].

**Laboratory:** photoelastic validation of contact force networks [CLM-TF00009]; droplet- and particle-laden turbulence experiments [SRC-TF0003].

**Industrial context and barriers:** the Geldart classification is widely used industrially but the source explicitly warns against transferring conclusions between groups [CLM-TF00070]; this is an engineering limitation, not a research question. No quantitative capacity or cost figures were retrieved, so none are stated (`no citable data in the consulted sources` for capacity/cost). Application tags: `APP-003` (light olefins, via fluidized-bed reactors), `APP-001` (green hydrogen, via gas–solid and gas–liquid contactors).

## G. Current research and open problems

1. **Open:** a general closure for two-way coupling across particle Stokes numbers (`QST-TF-02`, open). The review documents that current experimental and computational techniques each have strengths and limitations [CLM-TF00011].
2. **Open:** whether particle-scale contact parameters can predict regime transitions across Geldart groups (`QST-TF-03`, open).
3. **Partly addressed:** preferential concentration mechanisms, but their quantitative effect on collision and mixing rates remains unsettled (`QST-TF-01`, partly addressed) [CLM-TF00006].
4. **Known limitation (not open):** Stokes drag is valid only for creeping flow; empirical regime maps are group-specific [CLM-TF00070].
5. **Scale-up constraint:** DNS/LES cannot reach industrial Reynolds numbers, so closure models are unavoidable in practice.

## H. Recent developments and future directions

- 2010: a consolidated review of turbulent dispersed multiphase flow established the three-mechanism framing used above [SRC-TF0003].
- 2023: a fiftieth-anniversary review confirmed that the Geldart classification is still the most used tool for particle fluidization while highlighting precautions in its application [CLM-TF00064] [SRC-TF0005].
- **Future directions (labelled as reasoned extrapolation, not established fact):** integration of particle-resolved simulation with continuum CFD across scales; data-driven closure development (method-home `FLD-EM-01`); and extension of regime maps to non-spherical and cohesive powders. These are plausible directions inferred from the cited reviews, not claims that specific projects exist.

## I. Learning and literature pathway

**Foundational textbooks:** [SRC-TF0001] Bird, Stewart & Lightfoot, *Transport Phenomena*, Rev. 2nd ed. (Wiley, 2006) — the organising text for all three transport fields. [SRC-TF0002] Batchelor, *An Introduction to Fluid Dynamics* (CUP, 1967; reissue 2000) — rigorous single-phase foundations. [SRC-TF0024] Rhodes, *Introduction to Particle Technology*, 2nd ed. (Wiley, 2008) — equipment and powder-handling context.

**Review papers:** [SRC-TF0003] Balachandar & Eaton, *Turbulent Dispersed Multiphase Flow*, Annu. Rev. Fluid Mech. 42:111–133 (2010). [SRC-TF0005] Cocco & Chew, *50 years of Geldart classification*, Powder Technol. 428:118861 (2023).

**Original research:** [SRC-TF0004] Geldart, *Types of gas fluidization*, Powder Technol. 7(5):285–292 (1973). [SRC-TF0006] Cundall & Strack, *A discrete numerical model for granular assemblies*, Géotechnique 29(1):47–65 (1979).

**Progression:** start with continuity and Navier–Stokes in [SRC-TF0001]/[SRC-TF0002], then regime classification in [SRC-TF0004], then the coupled turbulence picture in [SRC-TF0003], and finally particle-resolved methods in [SRC-TF0006]. Advanced readers should follow the open questions in `QST-TF-01`–`QST-TF-05`.

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-TF-02` | related_to | Shared transport-equation structure and phase-change coupling |
| `FLD-TF-05` | related_to | Non-Newtonian constitutive behaviour; polymeric liquids chapter in [SRC-TF0001] |
| `FLD-TF-06` | related_to | Fluidization and powder handling overlap; primary home for process equipment |
| `FLD-PI-01` | related_to | Porous-media flow; reservoir context is the other field's primary home (Rule 5) |
| `FLD-SE-07` | related_to | Cyclones and filtration devices as separation equipment |
| `FLD-EM-01` | uses_method | CFD/DEM/LBM method development is cross-listed there |
| `TEC-001` | employs_technology | Fluidized/spouted bed |
| `APP-003`, `APP-001` | serves_application | Light olefins, green hydrogen |

**Claim IDs used in this document:** CLM-TF00001, CLM-TF00002, CLM-TF00003, CLM-TF00004, CLM-TF00005, CLM-TF00006, CLM-TF00007, CLM-TF00008, CLM-TF00009, CLM-TF00010, CLM-TF00011, CLM-TF00012, CLM-TF00062, CLM-TF00064, CLM-TF00070.

**Uncertainty statement:** claims whose mechanism was inferred rather than quoted are labelled `INTERPRETATION` in the registry (CLM-TF00006, CLM-TF00011). No capacity, cost or quantitative performance data were retrieved for industrial systems; this is recorded as `no citable data in the consulted sources` rather than estimated.
