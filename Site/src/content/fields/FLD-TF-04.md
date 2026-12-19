---
id: FLD-TF-04
title: Reaction Kinetics and Catalysis Fundamentals
domain: DOM-TF
domain_name: Foundations and Transport Phenomena
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 4
claim_count: 12
subfields_covered: 4
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All four assigned subfields are covered and the ten quality gates are met. Foundations in rate
  laws, mole balances and transport-reaction coupling are anchored in a standard textbook;
  surface chemistry and descriptor-based catalysis are anchored in three peer-reviewed reviews and
  one original research paper. Homogeneous catalysis-specific primary literature was not separately
  retrieved, so that subfield relies on the general kinetics textbook. No exhaustiveness of search
  is claimed.
---

# FLD-TF-04 — Reaction Kinetics and Catalysis Fundamentals

## A. Overview and scope

This field studies **rate laws, reaction mechanisms and the principles of catalysis** at the level of the elementary step and the catalyst surface. It asks: by what molecular sequence does a reaction proceed, what controls its rate and selectivity, and how does transport inside a catalyst particle distort the intrinsic kinetics?

The boundary with `FLD-RE` is deliberate. This field establishes the *fundamentals* — rate law, mechanism, surface chemistry, transport–reaction coupling. The *reactor* in which those kinetics are exploited (reactor type, residence-time distribution, scale-up, heat management) belongs to `FLD-RE-01`; catalyst materials synthesis and deactivation belong to `FLD-RE-07`; catalytic reactor configurations belong to `FLD-RE-02`. This field owns the kinetic law and the surface mechanism, not the vessel [SRC-TF0017].

**Scope includes:** homogeneous and heterogeneous kinetics; Arrhenius and power-law rate expressions; reaction mechanisms and rate-determining steps; surface adsorption, coverage and surface reaction; Brønsted–Evans–Polanyi relations, scaling relations, d-band descriptors and volcano curves; active-site structure and structure sensitivity; diffusion–reaction coupling and effectiveness factors.

**Explicitly out of scope, with homes elsewhere:**

- Reactor sizing, RTD and non-ideal flow → `FLD-RE-01`.
- Catalyst preparation, characterization, poisoning, coking and regeneration → `FLD-RE-07`.
- Photocatalytic, electrocatalytic and plasma activation → `FLD-RE-03`.
- Enzyme kinetics and biocatalytic reactors → `FLD-RE-04` / `FLD-BI-02`.
- Thermodynamic equilibrium limits → `FLD-TF-03`.

**Why it matters:** kinetics converts a thermodynamic possibility into a practical rate; catalysis makes otherwise infeasible reactions fast and selective. Descriptor-based screening now allows catalysts to be narrowed from a huge compositional space before experiment [SRC-TF0018].

## B. Scientific and engineering foundations

### 1. Rate law and Arrhenius dependence

$$-r_A = k\,C_A^{\alpha}\,C_B^{\beta}, \qquad k = A\exp\!\left(-\frac{E_a}{RT}\right)$$

- $r_A$ — rate of disappearance of A (mol m⁻³ s⁻¹); $C_i$ — concentration (mol m⁻³); $\alpha,\beta$ — reaction orders; $k$ — rate constant; $A$ — pre-exponential factor (same units as $k$); $E_a$ — activation energy (J mol⁻¹); $R$ — gas constant; $T$ — temperature (K).
- **Assumptions:** a power-law form valid over the fitted range; orders need not equal stoichiometric coefficients; Arrhenius behaviour over the temperature interval considered.
- **Significance:** the exponential makes rate extremely sensitive to temperature, which is the root of thermal runaway risk and of the value of good temperature control [CLM-TF00039] [SRC-TF0017]. Rate laws are fitted from data, not derived from stoichiometry except for elementary steps.

### 2. Mole balance — the link to reactor design

$$\frac{dN_A}{dt} = F_{A0} - F_A + r_A V$$

- $N_A$ — moles of A in the control volume (mol); $F_{A0},F_A$ — inlet/outlet molar flow (mol s⁻¹); $V$ — reactor volume (m³).
- **Assumptions:** a well-defined control volume; $r_A$ uniform or appropriately averaged.
- **Significance:** combining this balance with a rate law and stoichiometry gives conversion versus reactor volume or residence time [CLM-TF00040]. This is the shared foundation with `FLD-RE-01`, but the object of study here is the rate law itself.

### 3. Heterogeneous mechanism and surface coverage

A catalytic cycle consists of adsorption of reactants, surface reaction between adsorbed species and desorption of products [CLM-TF00041]. With Langmuir adsorption:

$$\theta_i = \frac{K_i C_i}{1+\sum_j K_j C_j}, \qquad -r_A = k\,\theta_A\theta_B$$

- $\theta_i$ — fractional coverage of site $i$; $K_i$ — adsorption equilibrium constant (m³ mol⁻¹); $k$ — surface-rate constant.
- **Assumptions:** a uniform surface of equivalent sites; monolayer adsorption; no lateral interactions; one rate-determining step.
- **Significance:** coverage explains why rate can *decrease* at high reactant concentration (site blocking) and why competitive adsorption causes inhibition. It is the causal bridge from molecular adsorption to the observable rate.

### 4. Transport–reaction coupling

An observed pellet rate is the intrinsic rate multiplied by an effectiveness factor:

$$\eta = \frac{r_{obs}}{r_{intrinsic}}, \qquad \phi = L_p\sqrt{\frac{k}{D_e}}$$

- $\eta$ — effectiveness factor (dimensionless); $\phi$ — Thiele modulus; $L_p$ — characteristic pellet length (m); $D_e$ — effective diffusivity (m² s⁻¹).
- **Assumptions:** isothermal pellet; first-order kinetics for the simplest Thiele relation; pores much smaller than the pellet.
- **Significance:** internal diffusion lowers the concentration of reactant inside the pellet, so the observed rate and selectivity differ from intrinsic kinetics [CLM-TF00042]. Large $\phi$ means only the outer shell is used; this is a known engineering limitation, not an open question. The generalized modulus for arbitrary kinetics is the Weisz–Prater criterion, which uses only observables.

### 5. DFT, d-band and descriptor relations

Density functional theory has become a central tool for computing electronic structure and adsorption energies on catalyst surfaces [CLM-TF00043]. On transition metals, both adsorption energies and transition-state energies correlate with the **d-band centre** $\varepsilon_d$ [CLM-TF00044]. Because these quantities share the same underlying electronic structure, two families of correlations emerge [CLM-TF00045]:

- **Scaling relations:** adsorption energies of chemically related intermediates are linearly related (e.g. CH$_x$ and C).
- **Brønsted–Evans–Polanyi (BEP) relations:** the activation barrier varies linearly with the reaction energy of the elementary step,
  $$E_a = \alpha\,\Delta E_{rxn} + \beta$$

- $E_a$ — activation barrier (eV); $\Delta E_{rxn}$ — reaction energy (eV); $\alpha,\beta$ — fitted slope and intercept.
- **Assumptions:** a fixed surface facet and a related family of reactions; a transition state whose character does not change across the series.
- **Significance:** BEP relations let barriers be estimated from adsorption energies, which are much cheaper to compute; this is the foundation of descriptor-based catalyst screening [SRC-TF0018] [SRC-TF0019].

### 6. Sabatier principle and volcano curves

Combining scaling and BEP relations with the Sabatier principle — a catalyst must bind intermediates neither too weakly nor too strongly — yields a **volcano curve** of activity versus a single descriptor [CLM-TF00046]. In the methanation example retrieved, CO bond breaking is rate-determining on relatively unreactive metals such as Ni and proceeds through a C–OH intermediate, which explains the rising limb; overly strong binding on the other side causes product poisoning or a different rate-determining step [SRC-TF0018].

### 7. Active-site structure and structure sensitivity

Catalytic activity depends on which surface sites are present. On metal particles, step and kink sites can supply the geometry required to break strong bonds; each site geometry defines its own set of scaling and BEP relations [CLM-TF00048]. Determining which sites exist under reaction conditions and which of their relations give the highest rate is described as the essence of choosing a catalytic material [CLM-TF00049] [SRC-TF0020]. This partitions electronic effects from geometrical effects and underpins the concept of *degree of structure sensitivity*.

## C. Subfields and research topics

| Subfield ID | Name | Representative topics / questions |
|---|---|---|
| `SUB-TF-04-01` | homogeneous kinetics | Power laws, mechanism discrimination, rate-data analysis (`QST-TF-17` shared) |
| `SUB-TF-04-02` | heterogeneous kinetics | Adsorption, coverage, catalytic cycles (`TOP-TF-10`) |
| `SUB-TF-04-03` | surface chemistry | d-band, scaling, BEP, active sites (`TOP-TF-11`) |
| `SUB-TF-04-04` | transport–reaction coupling | Effectiveness factor and diffusional selectivity (`TOP-TF-12`) |

**Established directions:** rate-law fitting and reactor mole balances [SRC-TF0017]; Langmuir–Hinshelwood kinetics; effectiveness factors [CLM-TF00042].

**Emerging/active directions:** DFT-based descriptor screening, scaling/BEP relations and volcano maps [SRC-TF0018] [SRC-TF0019]; active-site structure sensitivity [SRC-TF0020].

**Open vs limitation:** whether BEP relations stay linear when transition-state character changes is open (`QST-TF-14`); that internal diffusion reduces observed rate is an established limitation [CLM-TF00042].

## D. Research methods

| Method ID | Name | What it investigates | Principal limitation |
|---|---|---|---|
| `MTH-030` | reactor experimentation | Rate data, apparent orders, activation energies | Transport artifacts can masquerade as kinetics |
| `MTH-019` | XPS | Surface oxidation states and composition (method-home also `FLD-RE-07`) | UHV conditions may differ from reaction conditions |
| `MTH-020` | SEM/TEM | Particle and site morphology | Ex situ; limited chemical specificity |
| `MTH-021` | XRD | Crystal structure and phase | Average structure; misses minority active sites |
| `MTH-022` | NMR | Molecular environment in homogeneous systems | Low sensitivity for dilute intermediates |
| `MTH-024` | TGA-FTIR | Thermal events and evolved gases | Bulk, not site-resolved |
| — | DFT (method-home `FLD-EM-02`) | Adsorption energies, barriers, d-band descriptors | Functional/error and scaling-relation uncertainty [CLM-TF00050] |
| — | microkinetic modelling | Network-level rate from elementary steps | Sensitive to descriptor errors and missing steps |

Methods are not topics: DFT is a method used to study surface chemistry, which is the topic.

## E. Technologies and engineering systems

Cross-cutting technology IDs: `TEC-002` (microreactor, for kinetic measurement), `TEC-013` (adsorbent contactor, adsorption Analogue), `TEC-001` (fluidized bed, catalytic application), `TEC-004` (packed column, catalytic/reactive context).

**Schematic synthesis of cited sources — catalytic cycle and screening chain:**

```text
reactant → adsorption on site → surface reaction → desorption → product
                ↑                    ↑
         coverage θ_i          barrier E_a from BEP
                                      ↑
                          adsorption energy from DFT / d-band
                                      ↑
                          descriptor → volcano maximum → candidate material
```

- The left chain is the physical mechanism; the right chain is the computational screening route. They meet at the descriptor, which is why an error in adsorption energy propagates into a predicted rate [CLM-TF00050].
- Pellet-scale diffusion modifies the observed rate; reactor-scale selection belongs to `FLD-RE-01`.

## F. Industrial applications

**Established commercial:** catalytic ammonia synthesis and methanation (descriptor/volcano framework demonstrated on these reactions) [SRC-TF0018]; catalytic oxidation processes covered by BEP correlations [SRC-TF0019]; refining catalysis (`FLD-PI-05` consumes these fundamentals).

**Pilot/demonstration:** descriptor-based screening of transition-metal candidates before synthesis [SRC-TF0020].

**Laboratory:** rate-law determination and mechanism discrimination [SRC-TF0017]; DFT calculation of adsorption energies and barriers [SRC-TF0018]; structure-sensitivity measurements on single crystals [SRC-TF0020].

**Barriers:** uncertainty in DFT-derived descriptors propagates through scaling relations into rate and selectivity predictions [CLM-TF00050]; internal diffusion limits observed pellet performance [CLM-TF00042]. No production-capacity or cost figures were retrieved (`no citable data in the consulted sources`). Application tags: `APP-001` (green hydrogen, via methanation/electrolysis-related catalysis), `APP-003` (light olefins).

## G. Current research and open problems

1. **Open:** whether BEP relations remain linear across changing transition-state character (`QST-TF-14`, partly addressed) [SRC-TF0018].
2. **Open:** propagation of DFT descriptor uncertainty into microkinetic predictions (`QST-TF-15`, open) [CLM-TF00050].
3. **Open:** identifying which active sites exist under working conditions and how their distribution changes descriptor relations (`QST-TF-16`, open) [CLM-TF00049].
4. **Partly addressed:** diffusional effects on selectivity in competing reactions (`QST-TF-17`, partly addressed) [CLM-TF00042].
5. **Known limitation:** internal diffusion lowers effectiveness; two-constant descriptors cannot capture every site geometry.

## H. Recent developments and future directions

- 2004: BEP relation and volcano curve formalised for heterogeneous catalysis [SRC-TF0019].
- 2008: active-site nature and degree of structure sensitivity reviewed [SRC-TF0020].
- 2011: DFT in surface chemistry and catalysis consolidated, including d-band, scaling, BEP and the methanation volcano case [SRC-TF0018].
- **Later context (lead only):** a 2015 *Catalysis Reviews* article on BEP correlations in oxidation catalysis and a 2025 RSC review on computational electrocatalyst design were encountered during searching; their metadata was not fully registered, so no claim depends on them.
- **Future directions (reasoned extrapolation):** uncertainty-aware microkinetic screening; operando determination of active-site distributions; and integration of descriptor screening with autonomous experimentation (method-home `FLD-EM-06`). Plausible, not established.

## I. Learning and literature pathway

**Foundational textbook:** [SRC-TF0017] Fogler, *Elements of Chemical Reaction Engineering*, 6th ed. (Pearson, 2020; copyright 2021) — chapters on rate laws, data analysis, mechanisms, catalysis and diffusion with reaction.

**Review/original research:** [SRC-TF0018] Nørskov, Abild-Pedersen, Studt & Bligaard, *Density functional theory in surface chemistry and catalysis*, PNAS 108(3):937–943 (2011). [SRC-TF0020] Nørskov et al., *The nature of the active site in heterogeneous metal catalysis*, Chem. Soc. Rev. 37(10):2163–2171 (2008). [SRC-TF0019] Bligaard et al., *The Brønsted–Evans–Polanyi relation and the volcano curve in heterogeneous catalysis*, J. Catal. 224(1):206–217 (2004).

**Progression:** learn mole balances and rate laws in [SRC-TF0017]; add surface mechanisms and effectiveness factors from the same text; then the descriptor framework in [SRC-TF0018], the BEP/volcano origin in [SRC-TF0019] and site sensitivity in [SRC-TF0020]. Advanced readers should work through `QST-TF-14`–`QST-TF-17`.

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-TF-03` | related_to | Reaction equilibrium is the thermodynamic limit on kinetics |
| `FLD-TF-01` | related_to | Transport sets concentration and temperature at the reacting surface |
| `FLD-TF-02` | related_to | Heat effects and transfer limit observed rate |
| `FLD-RE-01` | related_to | Reactor design consumes these rate laws |
| `FLD-RE-07` | related_to | Catalyst synthesis/deactivation is the materials-side counterpart |
| `FLD-EM-02` | uses_method | DFT as method-home for electronic-structure calculations |
| `TEC-002`, `TEC-001` | employs_technology | Microreactor and fluidized bed as kinetic/test systems |
| `APP-001`, `APP-003` | serves_application | Green hydrogen, light olefins |

**Claim IDs used in this document:** CLM-TF00039, CLM-TF00040, CLM-TF00041, CLM-TF00042, CLM-TF00043, CLM-TF00044, CLM-TF00045, CLM-TF00046, CLM-TF00047, CLM-TF00048, CLM-TF00049, CLM-TF00050.

**Uncertainty statement:** CLM-TF00050 is an `INTERPRETATION` with MEDIUM confidence because the specific uncertainty-propagation study encountered during search was not registered. The homogeneous-kinetics subfield has thinner dedicated source support than the heterogeneous side; this is recorded rather than concealed.
