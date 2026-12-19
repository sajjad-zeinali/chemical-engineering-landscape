---
id: FLD-TF-02
title: Heat and Mass Transfer
domain: DOM-TF
domain_name: Foundations and Transport Phenomena
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 4
claim_count: 13
subfields_covered: 5
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All five assigned subfields are covered and the ten quality gates are met. Foundations are
  anchored in a comprehensive standard textbook and two peer-reviewed boiling reviews. Modern
  condensation-specific primary literature was not separately retrieved; condensation is covered
  through the textbook and the phase-change reviews, with thinner claim support than boiling.
  Quantitative correlations are described structurally rather than quoted numerically where a
  locator was not verified. No exhaustiveness of search is claimed.
---

# FLD-TF-02 — Heat and Mass Transfer

## A. Overview and scope

This field studies the **rates and mechanisms** of energy and species transport, and how heat and mass transfer couple when phase change or composition gradients are present. Thermodynamics (`FLD-TF-03`) determines the equilibrium state and the *driving force*; this field determines *how fast* the system approaches it. Fluid mechanics (`FLD-TF-01`) supplies the velocity field that convection rides on.

The field is organised around three heat-transfer modes — conduction, convection and radiation — plus diffusive mass transfer, interphase transfer and coupled heat–mass processes such as boiling, condensation and evaporation. A single textbook treats momentum, energy and mass transport with a common flux-gradient structure [CLM-TF00001] [SRC-TF0001], and a standard heat-and-mass-transfer text provides the engineering treatment [SRC-TF0007].

**Scope includes:** steady and transient conduction; forced and natural convection; thermal radiation; molecular diffusion; convective mass transfer; boiling and condensation; and coupled heat–mass transfer with phase change.

**Explicitly out of scope, with homes elsewhere:**

- Equilibrium properties, fugacity and phase-equilibrium computation → `FLD-TF-03`.
- Reactor heat effects and thermal runaway at the reactor scale → `FLD-RE-01`.
- Heat-exchanger network synthesis and pinch analysis → `FLD-PS-06`.
- Boiling and condensation *equipment* design (condensers, reboilers) → `FLD-SE-01` / `FLD-PS-01`; the transport mechanisms stay here.
- Nanofluid or surface-engineering materials development → `FLD-MA-03`; only their heat-transfer effect is covered here.

**Why it matters:** transport rates set equipment size, energy demand and safety margins. Nucleate boiling is exceptionally effective, which is why water-cooled reactors operate in that regime [CLM-TF00020], while the loss of that regime at critical heat flux is a safety-limiting event [CLM-TF00019].

## B. Scientific and engineering foundations

### 1. Conduction — Fourier's law

$$\mathbf{q} = -k\nabla T$$

- $\mathbf{q}$ — heat flux vector (W m⁻²); $k$ — thermal conductivity (W m⁻¹ K⁻¹); $T$ — temperature (K).
- **Assumptions:** local thermodynamic equilibrium; a linear response between flux and gradient; $k$ may depend on temperature but is a material property, not a process variable.
- **Significance:** the minus sign encodes the second law — heat flows down the temperature gradient. Combining this law with an energy balance gives the heat equation, which predicts penetration depth $\sim\sqrt{\alpha t}$ with thermal diffusivity $\alpha = k/(\rho c_p)$ [CLM-TF00013] [SRC-TF0007]. This is why transient heating of a solid is diffusive and slow at large scale.

### 2. Convection — Newton's law of cooling

$$q = h\,(T_s - T_\infty)$$

- $h$ — convective heat-transfer coefficient (W m⁻² K⁻¹); $T_s$ — surface temperature; $T_\infty$ — bulk fluid temperature.
- **Assumptions:** a defined surface and a reference bulk temperature; $h$ lumps the near-wall transport into a coefficient.
- **Significance:** $h$ is **not** a material property — it depends on fluid properties, geometry and velocity [CLM-TF00014]. This is the key conceptual point: increasing flow velocity raises $h$ by thinning the thermal boundary layer, which is the physical reason forced convection outperforms natural convection. Correlations express this through dimensionless groups, $Nu = f(Re, Pr)$, where $Nu = hL/k$ and $Pr = \nu/\alpha$ [SRC-TF0007].

### 3. Radiation — Stefan–Boltzmann law

$$q = \varepsilon\sigma\left(T_s^{4} - T_{sur}^{4}\right)$$

- $\varepsilon$ — surface emissivity (dimensionless, 0–1); $\sigma$ — Stefan–Boltzmann constant (W m⁻² K⁻⁴); $T_{sur}$ — surroundings temperature (K).
- **Assumptions:** grey diffuse surfaces, a small object in large surroundings (view factor ≈ 1); absolute temperatures required.
- **Significance:** the fourth-power dependence makes radiation dominant at high temperature and comparatively weak near ambient conditions [CLM-TF00015] [SRC-TF0007]. Unlike conduction and convection, radiation needs no medium.

### 4. Diffusion — Fick's law

$$\mathbf{J}_A = -D_{AB}\nabla c_A$$

- $\mathbf{J}_A$ — molar diffusive flux of species A relative to the molar average velocity (mol m⁻² s⁻¹); $D_{AB}$ — binary diffusivity (m² s⁻¹); $c_A$ — molar concentration (mol m⁻³).
- **Assumptions:** dilute or binary mixture; isothermal, isobaric for the simplest form; $D_{AB}$ a transport property.
- **Significance:** the structural analogy with Fourier's law is exact — both are flux proportional to a gradient — which is the basis of heat–mass transfer analogies [CLM-TF00016] [SRC-TF0007].

### 5. Coupling and phase change

In evaporation, condensation and boiling, latent heat is absorbed or released while species diffuse across an interface. The heat and mass transfer coefficients are linked by analogies (e.g. the Chilton–Colburn $j$-factor forms $j_H \approx j_D$), valid when the transport mechanisms and boundary conditions are analogous [CLM-TF00021]. Deviations arise when composition-dependent properties, interfacial resistance or strong mass transfer (Stefan flow) break the analogy.

The boiling curve is the central integrated example. As wall superheat rises: natural convection (no bubbles) → onset of nucleate boiling → nucleate boiling → **critical (maximum) heat flux** → transition boiling → film boiling [CLM-TF00017]. Nucleate boiling combines transient conduction into liquid during bubble growth and departure, natural convection, evaporation under bubbles and at vapour–liquid interfaces, and thermocapillary convection [CLM-TF00018]. Past the maximum, a vapour blanket forms and heat transfer collapses — the mechanism behind burnout and fuel damage [CLM-TF00019] [SRC-TF0008].

### 6. Why phase change is so effective

Phase change exploits large latent heats, yielding heat-transfer coefficients far above single-phase convection [CLM-TF00024]. The causal chain is: nucleation at surface cavities → bubble growth fed by evaporation at the microlayer and interface → bubble departure that brings cold liquid to the wall → renewed transient conduction. Surface wettability, roughness and cavity geometry therefore change the rate by changing nucleation site density and departure frequency [SRC-TF0008].

## C. Subfields and research topics

| Subfield ID | Name | Representative topics / questions |
|---|---|---|
| `SUB-TF-02-01` | conduction/convection/radiation | Boundary layers and $Nu(Re,Pr)$ correlations (`QST-TF-05` shared) |
| `SUB-TF-02-02` | boiling and condensation | `TOP-TF-04`, `TOP-TF-06`, `QST-TF-06`, `QST-TF-07`, `QST-TF-09` |
| `SUB-TF-02-03` | diffusion | `TOP-TF-05`, Fick's law and Stefan flow |
| `SUB-TF-02-04` | interphase transfer | `TOP-TF-05`, two-film and penetration concepts |
| `SUB-TF-02-05` | coupled heat–mass transfer | `TOP-TF-05`, `QST-TF-08` |

**Established directions:** conduction/convection/radiation correlations [SRC-TF0007]; pool-boiling regime map and critical heat flux [SRC-TF0008].

**Emerging/active directions:** CFD of boiling at component and single-bubble scales [CLM-TF00022]; surface-engineered phase change [SRC-TF0009]; molecular-dynamics study of nucleation (reviewed in 2024, source not registered — noted here as a lead, not a cited claim).

**Open vs limitation:** predicting CHF from first principles in complex geometry is open (`QST-TF-07`, open). That nucleate boiling breaks down beyond a maximum heat flux is an established limitation [CLM-TF00019], not an open question.

## D. Research methods

| Method ID | Name | What it investigates | Principal limitation |
|---|---|---|---|
| `MTH-001` | CFD | Convection fields, two-phase flow, boiling | Requires interfacial closures; component-scale prediction still needs work [CLM-TF00023] |
| `MTH-004` | LBM | Pore-scale and interfacial transport | Limited high-density-ratio stability |
| `MTH-024` | TGA-FTIR | Coupled mass-loss and gas composition (shared with `FLD-PI-03`) | Not a direct heat-transfer measurement |
| `MTH-030` | reactor experimentation | Boiling curves, CHF measurement | Facility-specific; scaling to plant is non-trivial |
| — | hot-wire / interferometry / IR thermography | Local temperature and flux fields | Optical access and surface perturbation |
| — | molecular dynamics | Bubble nucleation at molecular scale | Time/length scales far below equipment; experiment–MD comparison remains difficult (lead from an unregistered 2024 review) |

Methods are not topics: CFD is a way to study boiling; boiling is the object of study.

## E. Technologies and engineering systems

Cross-cutting technology IDs: `TEC-006` (heat exchanger), `TEC-007` (electrolyser, as a coupled heat–mass system), `TEC-011` (microfluidic chip, microchannel boiling), `TEC-003` (membrane module, mass-transfer analogue).

**Schematic synthesis of cited sources — pool boiling loop:**

```text
heated surface → nucleation sites → bubble growth (microlayer evaporation)
      → bubble departure → cold liquid rewets surface → transient conduction
      ↑                                   ↓
 wall heat flux              at high flux: vapour blanket → CHF → film boiling
```

- Nuclear thermal hydraulics uses subcooled high-pressure flow boiling; BWRs and PWRs deliberately operate in nucleate boiling and must stay far from CHF [CLM-TF00020] [SRC-TF0009].
- Heat exchangers (`TEC-006`) implement conduction + convection; their network-level integration belongs to `FLD-PS-06`.

## F. Industrial applications

**Established commercial:** steam generation and reboilers in power and refining (`PRC-003` distillation context), condensers, refrigeration and air-conditioning, and water-cooled nuclear reactors operating in nucleate boiling [CLM-TF00020] [SRC-TF0009] [SRC-TF0008].

**Pilot/demonstration:** microchannel and compact heat exchangers with enhanced surfaces; phase-change thermal management of high-power electronics [SRC-TF0009].

**Laboratory:** pool-boiling curves and CHF determination [SRC-TF0008]; single-bubble visualisation and CFD validation [CLM-TF00022].

**Barriers documented in the consulted sources:** boiling CFD is promising but not yet reliable for industrially relevant flows [CLM-TF00023]; porous/engineered coatings can wear off over time, exposing the base surface (lead from an unregistered 2023 review — not used as a supported claim). No capacity, cost or efficiency numbers were verified (`no citable data in the consulted sources`). Application tags: `APP-007` (energy storage, via thermal systems), `APP-001` (green hydrogen, via electrolyser thermal management).

## G. Current research and open problems

1. **Open:** first-principles CHF prediction for complex geometries (`QST-TF-07`, open) [CLM-TF00019].
2. **Open:** durability of surface enhancements at high heat flux (`QST-TF-09`, open) [SRC-TF0009].
3. **Open:** modification of heat–mass transfer analogies for multicomponent phase change (`QST-TF-08`, open) [CLM-TF00021].
4. **Partly addressed:** relative contributions of microlayer evaporation, transient conduction and thermocapillary flow (`QST-TF-06`, partly addressed) [CLM-TF00018].
5. **Known limitation:** nucleate boiling is bounded by a maximum heat flux beyond which a vapour blanket forms [CLM-TF00017].
6. **Model gap:** component-scale boiling prediction lags single-bubble understanding [CLM-TF00023].

## H. Recent developments and future directions

- 1998: a comprehensive review consolidated nucleate boiling, CHF, transition and film boiling [SRC-TF0008].
- 2020: an open-access review documented the state of CFD boiling modelling for nuclear thermal hydraulics and identified the component-scale gap [SRC-TF0009].
- **Later leads (not registered as verified sources):** 2023 and 2024 reviews on micro/nanoengineered surfaces and on molecular-dynamics simulation of bubble nucleation were encountered during searching but their full bibliographic metadata was not verified, so they are recorded as leads only and no claim depends on them.
- **Future directions (reasoned extrapolation):** validated multiscale boiling models linking bubble-scale physics to subchannel analysis; durable structured surfaces; and integration of heat-transfer correlations with process digital twins (method-home `FLD-EM-06`). These are plausible, not established.

## I. Learning and literature pathway

**Foundational textbook:** [SRC-TF0007] Bergman, Lavine, Incropera & DeWitt, *Fundamentals of Heat and Mass Transfer*, 7th ed. (Wiley, 2011) — conduction, convection, radiation, diffusion and phase change. [SRC-TF0001] Bird, Stewart & Lightfoot, *Transport Phenomena* (Wiley, 2006) — the common flux-gradient framework.

**Review papers:** [SRC-TF0008] Dhir, *Boiling Heat Transfer*, Annu. Rev. Fluid Mech. 30:365–401 (1998). [SRC-TF0009] Giustini, *Modelling of Boiling Flows for Nuclear Thermal Hydraulics Applications — A Brief Review*, Inventions 5(3):47 (2020).

**Progression:** master Fourier/Fick/Stefan–Boltzmann laws and the flux-gradient analogy in [SRC-TF0007], then the boiling curve in [SRC-TF0008], then the modelling gap in [SRC-TF0009]. Advanced readers should work through `QST-TF-06`–`QST-TF-09`.

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-TF-01` | related_to | Velocity field controls convection and interfacial transport |
| `FLD-TF-03` | related_to | Thermodynamics supplies driving forces and latent heats |
| `FLD-RE-01` | related_to | Reactor-scale heat effects and thermal safety |
| `FLD-PS-06` | related_to | Heat-exchanger networks and process integration |
| `FLD-MA-03` | related_to | Engineered surface materials (their development is that field's home) |
| `TEC-006` | employs_technology | Heat exchanger |
| `APP-007`, `APP-001` | serves_application | Energy storage, green hydrogen |

**Claim IDs used in this document:** CLM-TF00001, CLM-TF00013, CLM-TF00014, CLM-TF00015, CLM-TF00016, CLM-TF00017, CLM-TF00018, CLM-TF00019, CLM-TF00020, CLM-TF00021, CLM-TF00022, CLM-TF00023, CLM-TF00024.

**Uncertainty statement:** numerical correlation coefficients were not quoted because specific locators were not verified; the boiling-mechanism claim CLM-TF00018 is flagged MEDIUM because part of its mechanism list came from an unregistered reference entry. Leads whose metadata was not verified are explicitly labelled as leads and carry no claim.
