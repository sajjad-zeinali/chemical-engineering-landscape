---
id: FLD-TF-06
title: Particle and Powder Technology
domain: DOM-TF
domain_name: Foundations and Transport Phenomena
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 4
claim_count: 12
subfields_covered: 6
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All six assigned subfields are covered and the ten quality gates are met. Foundations are anchored
  in a standard particle-technology textbook and two seminal original papers, with a 2023
  fifty-year review providing current perspective. Dust hazards are documented at chapter-title
  level rather than with quantitative ignition data; specific explosion-severity numbers were not
  retrieved and are recorded as NO_CITABLE_DATA_FOUND. No exhaustiveness of search is claimed.
---

# FLD-TF-06 — Particle and Powder Technology

## A. Overview and scope

This field studies the **behaviour and processing of particulate solids**. Its object is the particle and the assembly of particles: how particles form, grow, break, agglomerate, move in fluids, pack, flow from equipment and behave as dust hazards. It is the solids counterpart of `FLD-TF-01` (fluids) and connects to `FLD-TF-05` where suspensions and pastes are the object.

A standard text defines particle technology as the science and technology of handling and processing particles and powders, with production of particulate materials of controlled properties being of interest to chemical, food, pharmaceutical, mineral and metals industries [SRC-TF0024]. The field's distinctive concepts — particle size distribution, shape, density, minimum fluidization velocity and powder grouping — have no analogue in single-phase transport.

**Scope includes:** particle formation and size enlargement; size reduction and classification; agglomeration and granulation; fluidization; powder storage, flow and pneumatic transport; gas–solid separation (cyclones); mixing and segregation of powders; health effects of fine powders; fire and explosion hazards.

**Explicitly out of scope, with homes elsewhere:**

- Design of filtration, centrifugation and drying equipment → `FLD-SE-07`.
- Crystallization and crystal-size-distribution control → `FLD-SE-06`.
- Nanoparticle synthesis and toxicity as a materials object → `FLD-MA-03`.
- Catalytic pellet reaction–diffusion → `FLD-TF-04` / `FLD-RE-02`.
- Reservoir fines migration and formation damage → `FLD-PI-04`.

**Why it matters:** many industrial products are particulate, and many processes fail because powders do not flow, segregate, entrain or ignite as expected. The 1973 Geldart classification remains the most used tool for particle fluidization fifty years later [CLM-TF00064] [SRC-TF0005].

## B. Scientific and engineering foundations

### 1. Single-particle motion in a fluid

A particle suspended in a fluid experiences drag, buoyancy and gravity. Terminal settling is reached when the net body force balances drag:

$$(\rho_s-\rho_f)V_p g = F_D(u_t)$$

- $\rho_s,\rho_f$ — solid and fluid density (kg m⁻³); $V_p$ — particle volume (m³); $g$ — gravity (m s⁻²); $F_D$ — drag force (N); $u_t$ — terminal velocity (m s⁻¹).
- **Assumptions:** an isolated sphere; Stokes drag valid only at low particle Reynolds number; no wall or neighbouring-particle effects.
- **Significance:** terminal velocity governs settling, elutriation and entrainment; the drag law must be chosen for the correct $Re_p$ regime [CLM-TF00072] [SRC-TF0024].

### 2. Packed-bed pressure drop

Flow through a bed of particles is described macroscopically by a pressure-drop relation that balances fluid drag against the bed weight:

$$\frac{\Delta P}{L_m} \approx (1-\varepsilon)(\rho_s-\rho_f)g\quad\text{(at fluidization onset)}$$

- $\Delta P$ — bed pressure drop (Pa); $L_m$ — bed height (m); $\varepsilon$ — voidage (dimensionless).
- **Assumptions:** uniformly fluidized bed; negligible wall friction; particles fully supported by the fluid.
- **Significance:** this balance is the origin of the minimum-fluidization condition: when drag equals the effective weight, particles lose contact and the bed expands [CLM-TF00063] [SRC-TF0024].

### 3. Minimum fluidization and regime classification

The minimum fluidization velocity $u_{mf}$ and the voidage at minimum fluidization $\varepsilon_{mf}$ are the two key design quantities [CLM-TF00063]. The Geldart classification organises powders by the density difference $(\rho_s-\rho_f)$ and the mean particle size [CLM-TF00071]:

- **Group A:** dense-phase expansion after $u_{mf}$ before bubbling begins.
- **Group B:** bubbling starts at $u_{mf}$.
- **Group C:** difficult to fluidize at all (cohesive fines).
- **Group D:** large and/or dense particles that spout readily.

- **Assumptions:** classification based on ambient gas fluidization; a numerical criterion separates A from B.
- **Significance:** the grouping is predictive within a group but the original paper explicitly warns that observations on one powder should not be used to predict behaviour in another group [CLM-TF00070] [SRC-TF0004]. This is a documented limitation, not an open question.

### 4. Discrete-element mechanics

The distinct/discrete element method models an assembly of discs or spheres with an explicit numerical scheme: interactions are followed contact by contact and motion is integrated particle by particle [CLM-TF00065]. The method was validated by comparing force-vector plots with photoelastic measurements on an assembly of discs [CLM-TF00009].

- **Assumptions:** soft-contact force laws with specified stiffness, damping and friction; a time step small relative to contact duration.
- **Significance:** DEM makes force chains, mixing and segregation accessible rather than only bulk averages; it is a way of studying granular behaviour, not an object of study on its own.

### 5. Size reduction and enlargement

Particle formation and size enlargement (granulation) and size reduction are distinct unit operations [CLM-TF00069]. The causal logic is: breakage reduces particles to a target size distribution; agglomeration builds larger, more handleable granules; classification separates by size so that each stream meets its specification [SRC-TF0024]. No specific comminution-energy law is quoted here because a verified source locator for one was not obtained (`no citable data in the consulted sources`).

### 6. Powder flow and dust hazards

Hopper discharge, pneumatic transport and standpipes govern powder handling [CLM-TF00067]. Fine powders present health and safety risks: the second edition of the standard text includes dedicated chapters on health effects of fine powders and on fire and explosion hazards of fine powders [CLM-TF00068]. The mechanism is that a fine, dispersed dust cloud presents a large specific surface and can propagate a flame if ignited; specific ignition energies and explosion severities were not retrieved and are not stated.

## C. Subfields and research topics

| Subfield ID | Name | Representative topics / questions |
|---|---|---|
| `SUB-TF-06-01` | particle formation | Granulation and size enlargement (`CLM-TF00069`) |
| `SUB-TF-06-02` | size reduction/classification | Comminution and size separation (`CLM-TF00072`) |
| `SUB-TF-06-03` | agglomeration | Granule growth and strength (`TOP-TF-16` boundary) |
| `SUB-TF-06-04` | fluidization | `TOP-TF-16`, `QST-TF-22`, `QST-TF-23` |
| `SUB-TF-06-05` | powder handling | Hoppers, pneumatic transport, cyclones, mixing/segregation (`CLM-TF00067`) |
| `SUB-TF-06-06` | dust hazards | Health effects, fire and explosion (`CLM-TF00068`) |

**Established directions:** Geldart grouping and minimum fluidization [SRC-TF0004]; powder unit operations and equipment [SRC-TF0024]; DEM foundations [SRC-TF0006].

**Emerging/active directions:** re-examination of the Geldart classification after fifty years [SRC-TF0005]; particle-resolved simulation of force networks [CLM-TF00065].

**Open vs limitation:** extending the classification near group boundaries is open (`QST-TF-22`, partly addressed); the group-to-group non-transferability of empirical conclusions is an established limitation [CLM-TF00070].

## D. Research methods

| Method ID | Name | What it investigates | Principal limitation |
|---|---|---|---|
| `MTH-003` | DEM | Contact force networks, mixing, segregation | Contact parameters uncertain; validation case-specific [CLM-TF00009] |
| `MTH-002` | CFD-DEM | Coupled gas–solid flow at particle scale | High cost at industrial particle counts |
| `MTH-001` | CFD | Continuum fluidization behaviour | Requires drag closures; loses particle-scale detail |
| — | sieve/laser diffraction size analysis | Particle size distribution | Agglomeration and shape bias |
| — | photoelastic analysis | Validation of DEM contact forces | Model materials only [SRC-TF0006] |
| — | incipient fluidization tests | $u_{mf}$ and $\varepsilon_{mf}$ measurement | Facility and powder-history dependent |

Methods are not topics: DEM studies fluidization; fluidization is the object of study.

## E. Technologies and engineering systems

Cross-cutting technology IDs: `TEC-001` (fluidized/spouted bed), `TEC-013` (adsorbent contactor, a particulate contactor), `TEC-005` (agitated extractor, particulate contact context).

**Schematic synthesis of cited sources — powder processing chain:**

```text
particle formation → size reduction → classification → agglomeration/granulation
      → storage (hopper) → pneumatic transport → gas-solid separator (cyclone)
      → fluidized-bed processing → product powder
                     ↓
        fine fraction → dust collection / health & explosion controls
```

- Each arrow is a unit operation with its own chapter in [SRC-TF0024]. The gas–solid separator is a cyclone; its separation efficiency is `FLD-SE-07`, while the flow structures belong here.
- At the fluidized-bed step, the powder's Geldart group determines whether it expands, bubbles or spouts [CLM-TF00062].

## F. Industrial applications

**Established commercial:** fluidized beds in chemical and mineral processing [SRC-TF0004]; granulation in pharmaceutical and detergent manufacture; pneumatic conveying and hopper storage [SRC-TF0024]; cyclone separation [CLM-TF00067].

**Pilot/demonstration:** spouted-bed processing of group D solids [CLM-TF00062]; standpipe and dense-phase conveying systems [SRC-TF0024].

**Laboratory:** photoelastic validation of DEM force-vector plots [CLM-TF00066] [CLM-TF00009]; minimum-fluidization measurement and Geldart grouping [SRC-TF0004].

**Barriers:** group-specific empirical behaviour limits transfer between powders [CLM-TF00070]; dust health and explosion hazards require controls [CLM-TF00068]. No quantitative dust-explosion indices or throughput capacities were retrieved (`no citable data in the consulted sources`). Application tags: `APP-006` (pharmaceutical manufacturing, via granulation and powder handling), `APP-009` (soil remediation is out of scope here; solids handling is cross-cutting).

## G. Current research and open problems

1. **Partly addressed:** extension/qualification of the Geldart classification near group boundaries (`QST-TF-22`, partly addressed) [SRC-TF0005].
2. **Partly addressed:** prediction of $u_{mf}$ and dense-phase expansion from particle properties alone (`QST-TF-23`, partly addressed) [CLM-TF00063].
3. **Open:** sensitivity of DEM force-network and mixing predictions to contact-law parameters (`QST-TF-24`, open) [CLM-TF00009].
4. **Partly addressed:** powder properties controlling dust ignition and explosion severity (`QST-TF-25`, partly addressed) [CLM-TF00068].
5. **Known limitation:** conclusions from one Geldart group should not be transferred to another [CLM-TF00070].

## H. Recent developments and future directions

- 1973: the Geldart classification [SRC-TF0004].
- 1979: the discrete element method [SRC-TF0006].
- 2023: a fifty-year review confirmed the classification remains the most used tool for particle fluidization and highlighted precautions in its use [CLM-TF00064] [SRC-TF0005].
- **Future directions (reasoned extrapolation):** coupled CFD–DEM at industrial particle counts; data-driven correction of drag laws; and more predictive dust-hazard screening from particle properties. These are plausible directions inferred from the open questions, not claims of specific projects.

## I. Learning and literature pathway

**Foundational textbook:** [SRC-TF0024] Rhodes (ed.), *Introduction to Particle Technology*, 2nd ed. (Wiley, 2008) — size analysis, single/multiple particles, packed beds, fluidization, pneumatic transport, cyclones, hoppers, size reduction, size enlargement, health effects and explosion hazards.

**Original research:** [SRC-TF0004] Geldart, *Types of gas fluidization*, Powder Technol. 7(5):285–292 (1973). [SRC-TF0006] Cundall & Strack, *A discrete numerical model for granular assemblies*, Géotechnique 29(1):47–65 (1979).

**Review:** [SRC-TF0005] Cocco & Chew, *50 years of Geldart classification*, Powder Technol. 428:118861 (2023).

**Progression:** learn particle size analysis and single-particle motion in [SRC-TF0024], then packed beds and fluidization with the Geldart groups [SRC-TF0004], then DEM [SRC-TF0006], and finally the modern reassessment [SRC-TF0005]. Advanced readers should work through `QST-TF-22`–`QST-TF-25`.

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-TF-01` | related_to | Gas–solid flow and interphase momentum exchange |
| `FLD-TF-05` | related_to | Suspensions and pastes as structured fluids |
| `FLD-SE-06` | related_to | Crystallization and solid–liquid separation |
| `FLD-SE-07` | related_to | Filtration, cyclones and drying equipment |
| `FLD-MA-03` | related_to | Nanoparticle materials and handling |
| `FLD-PI-04` | related_to | Fines migration in wells (petroleum context) |
| `TEC-001`, `TEC-013` | employs_technology | Fluidized/spouted bed, adsorbent contactor |
| `APP-006` | serves_application | Pharmaceutical manufacturing |

**Claim IDs used in this document:** CLM-TF00062, CLM-TF00063, CLM-TF00064, CLM-TF00065, CLM-TF00067, CLM-TF00068, CLM-TF00069, CLM-TF00070, CLM-TF00071, CLM-TF00072, CLM-TF00009.

**Uncertainty statement:** dust-hazard coverage is at chapter-title level only; no quantitative ignition or explosion data were verified, and none are asserted. The packed-bed/fluidization pressure-drop relation is given as a functional balance rather than a specific verified correlation. Both limitations are recorded here rather than concealed.
