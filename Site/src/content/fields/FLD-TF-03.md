---
id: FLD-TF-03
title: Thermodynamics and Statistical Mechanics
domain: DOM-TF
domain_name: Foundations and Transport Phenomena
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 8
claim_count: 14
subfields_covered: 5
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All five assigned subfields are covered and the ten quality gates are met. Foundations rest on
  two standard textbooks; phase equilibria, equations of state and solution thermodynamics are
  supported by original research on the Peng-Robinson EOS, SAFT and COSMO-RS. Full text of the
  1995 COSMO-RS and 2010 COSMO-RS review papers was not retrieved; their entries are marked as
  metadata-verified and no quantitative claim depends on those two sources. Interfacial
  thermodynamics is treated at a mechanistic level with one MEDIUM-confidence synthesis claim.
---

# FLD-TF-03 — Thermodynamics and Statistical Mechanics

## A. Overview and scope

This field studies **equilibrium, properties and their molecular foundations**. It answers: what state will a system reach, what are its thermodynamic properties, and why do those properties follow from molecular interactions? Where `FLD-TF-02` asks *how fast*, this field asks *how far* and *what state*.

Classical chemical-engineering thermodynamics relates heat, work and state functions through the first and second laws and identifies equilibrium with the extremum of an appropriate potential at fixed constraints [CLM-TF00025] [SRC-TF0010]. Statistical mechanics supplies the microscopic basis: macroscopic properties are ensemble averages over molecular states [CLM-TF00029] [SRC-TF0011]. The bridge between them is the family of equations of state and activity-coefficient models, including molecularly based models such as SAFT and COSMO-RS [CLM-TF00036].

**Scope includes:** phase equilibria; volumetric properties and equations of state; solution thermodynamics and activity coefficients; statistical thermodynamics (ensembles, partition functions, fluctuations); interfacial thermodynamics (surface tension, capillarity, wetting); and chemical-reaction equilibrium as a thermodynamic limit.

**Explicitly out of scope, with homes elsewhere:**

- Rates and mechanisms of reaction → `FLD-TF-04`; equilibrium constants computed here are limits, not rates.
- Molecular simulation *as a method-development object* → `FLD-EM-02`; this field uses MD/MC results as evidence.
- Molecular thermodynamics of hydrocarbons in a reservoir context → `FLD-PI-01` / `FLD-PI-03` (Rule 5); the fundamental molecular theory stays here.
- Electrolyte and electrochemical thermodynamics of devices → `FLD-EN-01`.
- Property databases and their curation → `S7` sources; counts alone are not thermodynamic evidence.

**Why it matters:** phase-equilibrium design underpins distillation, absorption, extraction and crystallization; property predictions determine whether a process can be designed before experimental data exist.

## B. Scientific and engineering foundations

### 1. First and second laws

$$dU = \delta Q + \delta W, \qquad dS \ge \frac{\delta Q}{T}$$

- $U$ — internal energy (J); $Q$ — heat (J); $W$ — work done **on** the system (J); $S$ — entropy (J K⁻¹); $T$ — absolute temperature (K).
- **Assumptions:** closed system for the displayed form; equality in the second law only for reversible paths.
- **Significance:** the first law is an accounting identity; the second law supplies direction and the equilibrium criterion. Neither gives rates [CLM-TF00025].

### 2. The Gibbs equation and chemical potential

$$dG = -S\,dT + V\,dP + \sum_i \mu_i\,dn_i$$

- $G$ — Gibbs energy (J); $V$ — volume (m³); $\mu_i$ — chemical potential of species $i$ (J mol⁻¹); $n_i$ — mole amount (mol).
- **Assumptions:** a simple compressible system at uniform $T,P$.
- **Significance:** at fixed $T,P$, spontaneous change lowers $G$; equilibrium requires $\sum_i\mu_i\,dn_i=0$. This is the master criterion from which all phase- and reaction-equilibrium relations follow.

### 3. Phase-equilibrium criterion

$$\mu_i^{\alpha} = \mu_i^{\beta} \quad\text{(or } \hat{f}_i^{\alpha} = \hat{f}_i^{\beta}\text{)}$$

- $\alpha,\beta$ — coexisting phases; $\hat{f}_i$ — partial fugacity of species $i$ (Pa or bar).
- **Assumptions:** thermal and mechanical equilibrium already established; no interfacial resistance at equilibrium.
- **Significance:** equality of fugacity, not equality of concentration, is the correct criterion; this explains why a component partitions unequally between liquid and vapour [CLM-TF00026] [SRC-TF0010].

### 4. Cubic equations of state — Peng–Robinson

$$P = \frac{RT}{v-b} - \frac{a(T)}{v^{2}+2bv-b^{2}}$$

- $P$ — pressure (Pa); $v$ — molar volume (m³ mol⁻¹); $R$ — gas constant; $a(T)$ — temperature-dependent attraction parameter; $b$ — repulsion/covolume parameter.
- Parameterisation: $a,b$ from critical temperature $T_c$, critical pressure $P_c$ and acentric factor $\omega$ [CLM-TF00027].
- **Assumptions:** a modified van der Waals attraction term; two fluid-specific constants; cubic in compressibility factor $Z=Pv/RT$, yielding one or three roots; the largest root is vapour, the smallest positive root liquid.
- **Significance:** the cubic form gives analytic roots and modest data needs, which is why it became an engineering standard; the paper reports performance at least as good as Soave–Redlich–Kwong in the cases tested, with the greatest advantage in liquid-phase densities [CLM-TF00028] [SRC-TF0012]. Its limitation is inherent to two-constant equations: it cannot represent associating or chain fluids accurately without correction.

### 5. Statistical foundations

$$Q(N,V,T)=\sum_{\text{states}} e^{-E_i/k_BT}, \qquad A = -k_B T\ln Q$$

- $Q$ — canonical partition function; $E_i$ — energy of microstate $i$ (J); $k_B$ — Boltzmann constant; $A$ — Helmholtz energy (J).
- **Assumptions:** a well-defined ensemble; ergodic sampling of microstates; classical or quantum states as appropriate.
- **Significance:** the partition function is the generating function for all equilibrium properties; it is the formal proof that macroscopic thermodynamics follows from molecular statistics [CLM-TF00030]. Macroscopic properties are ensemble averages [CLM-TF00029].

### 6. SAFT — associating and chain fluids

SAFT writes the residual molar Helmholtz energy as a sum of contributions:

$$a^{res} = a^{hs} + a^{disp} + a^{chain} + a^{assoc}$$

- $a^{hs}$ — hard-sphere repulsion; $a^{disp}$ — dispersion (attractive) contribution; $a^{chain}$ — chain connectivity; $a^{assoc}$ — directional association such as hydrogen bonding.
- **Assumptions:** perturbation theory around a hard-sphere reference; association treated via Wertheim's cluster-expansion result; chain and association terms shared across all SAFT variants.
- **Significance:** unlike a cubic EOS, SAFT explicitly accounts for hydrogen bonding, which is why it is widely used for associating fluids, polymers and complex mixtures [CLM-TF00031]. It was validated at each construction stage against Monte Carlo simulation data for associating spheres, mixtures and non-associating chains [CLM-TF00032] [SRC-TF0013]. The formulation in terms of residual Helmholtz energy (difference from an ideal gas at the same $T$ and molar density) is the common basis [CLM-TF00038].

### 7. COSMO-RS — predictive thermodynamics from quantum chemistry

COSMO-RS takes screening charge densities $\sigma$ on the surface of each molecule, computed quantum-chemically in a conductor-like reference state, and evaluates pairwise surface interactions statistically to obtain chemical potentials and hence activity coefficients [CLM-TF00033].

- **Assumptions:** a unimolecular quantum calculation gives a valid $\sigma$-profile; pairwise interaction energies can be parameterised; conformers handled approximately.
- **Significance:** no mixture-specific fitted data are required. The 1998 refinement was parameterised against exactly 642 data points covering hydration free energy, vapour pressure and four binary partition-coefficient systems (octanol/water, benzene/water, hexane/water, diethyl ether/water) [CLM-TF00034] [SRC-TF0015]. The method is presented as an alternative to simulation for computing liquid-mixture thermodynamic properties [CLM-TF00035] [SRC-TF0016].

### 8. Interfacial thermodynamics

Surface tension $\gamma$ creates a capillary pressure jump $\Delta P = 2\gamma/R$ for a spherical interface and an energy cost $\gamma\,dA$ for creating interfacial area. This energy cost sets the nucleation barrier and the wetting/spreading behaviour of a liquid on a solid [CLM-TF00037]. It is a mechanistic synthesis across the phase-equilibrium chapters of [SRC-TF0010] and the phase-change treatment in [SRC-TF0007], not a single quoted result.

## C. Subfields and research topics

| Subfield ID | Name | Representative topics / questions |
|---|---|---|
| `SUB-TF-03-01` | phase equilibria | VLE, reaction equilibrium (`QST-TF-10`, `QST-TF-13`) |
| `SUB-TF-03-02` | equations of state | Peng–Robinson cubic EOS, residual Helmholtz formulation (`TOP-TF-07`) |
| `SUB-TF-03-03` | solution thermodynamics | SAFT, COSMO-RS, activity coefficients (`TOP-TF-08`) |
| `SUB-TF-03-04` | statistical thermodynamics | Ensembles, partition functions (`TOP-TF-09`) |
| `SUB-TF-03-05` | interfacial thermodynamics | Surface tension, capillarity, nucleation barriers (`QST-TF-13`) |

**Established directions:** cubic equations of state [SRC-TF0012]; classical solution thermodynamics and phase equilibria [SRC-TF0010]; statistical ensembles [SRC-TF0011].

**Emerging/active directions:** molecular-based EOS for associating and chain fluids [SRC-TF0013]; a-priori prediction of mixture properties from quantum chemistry [SRC-TF0014] [SRC-TF0015] [SRC-TF0016].

**Open vs limitation:** whether a cubic EOS can represent both vapour and liquid densities of associating mixtures without volume translation is open (`QST-TF-10`). That two-constant equations have inherent limitations is an established limitation stated by the original authors [CLM-TF00028].

## D. Research methods

| Method ID | Name | What it investigates | Principal limitation |
|---|---|---|---|
| `MTH-022` | NMR | Molecular structure and local environment | Indirect for macroscopic properties |
| `MTH-023` | FTIR | Hydrogen-bonding and functional-group states | Qualitative unless calibrated |
| `MTH-025` | BET | Surface area/porosity of adsorbents | Not a bulk-fluid property method |
| `MTH-028` | adsorption isotherms | Equilibrium uptake and surface energetics | Equilibrium only; no kinetics |
| — | SAFT / COSMO-RS (`MTH`, computational/theoretical) | Equation-of-state and activity-coefficient prediction | Parameter transferability and model-form error [CLM-TF00034] |
| — | Monte Carlo / MD (method-home `FLD-EM-02`) | Molecular validation of EOS terms | Finite-size and force-field limits [CLM-TF00032] |
| — | vapour–liquid equilibrium measurement | Property data for fitting and validation | Expensive; limited chemical space |

Methods are distinct from topics: SAFT is a method/model used to study solution thermodynamics, which is the topic.

## E. Technologies and engineering systems

Cross-cutting technology IDs: `TEC-003` (membrane module, where solution thermodynamics sets sorption), `TEC-004` (packed column, VLE drives separation), `TEC-013` (adsorbent contactor, adsorption equilibrium), `TEC-007` (electrolyser, electrolyte thermodynamics).

**Schematic synthesis of cited sources — property-prediction hierarchy:**

```text
molecular structure
   → quantum calculation (σ-profile) ──→ COSMO-RS ──→ activity coefficients
   → group/chain parameters ──────────→ SAFT ──────→ EOS / phase equilibria
   → Tc, Pc, ω ───────────────────────→ cubic EOS ─→ Z, vapour & liquid roots
   → equilibrium criterion μ_i^α = μ_i^β ─────────→ phase split / K-values
```

- Cubic EOS requires only $T_c$, $P_c$ and $\omega$; SAFT requires molecular parameters with physical meaning; COSMO-RS requires only a molecular structure but a quantum calculation [CLM-TF00027] [CLM-TF00031] [CLM-TF00033].
- Downstream design of distillation, absorption and extraction consumes the resulting equilibrium data; their equipment design belongs to `DOM-SE`.

## F. Industrial applications

**Established commercial:** cubic EOS for hydrocarbon and gas-process property prediction (refining, natural gas, `FLD-PI-05`) [SRC-TF0012]; classical VLE data for distillation and absorption design [SRC-TF0010].

**Pilot/demonstration:** SAFT for complex associating systems and polymer solutions; COSMO-RS for solvent screening [SRC-TF0013] [SRC-TF0016].

**Laboratory:** validation of SAFT terms against Monte Carlo simulation [CLM-TF00032]; measurement of partition coefficients and hydration free energies used in COSMO-RS parameterisation [CLM-TF00034].

**Barriers:** two-constant EOS have inherent limitations [CLM-TF00028]; COSMO-RS parameter transferability across diverse chemical classes is an open question (`QST-TF-12`). No market-size or cost data were retrieved (`no citable data in the consulted sources`). Application tags: `APP-002` (CO₂ utilization, via solvent/phase-equilibrium design), `APP-001` (green hydrogen, via equilibrium limits).

## G. Current research and open problems

1. **Open:** liquid-density accuracy of cubic EOS for associating mixtures without volume translation (`QST-TF-10`).
2. **Open:** transferability of COSMO-RS parameters fitted on one property set (`QST-TF-12`) [CLM-TF00034].
3. **Open:** which molecular approximations dominate uncertainty in ensemble-based property prediction (`QST-TF-13`).
4. **Partly addressed:** effect of association-site definition and perturbation order on SAFT accuracy (`QST-TF-11`) [CLM-TF00032].
5. **Known limitation:** two-constant EOS cannot in principle capture association and chain connectivity [CLM-TF00028].

## H. Recent developments and future directions

- 1976: Peng–Robinson cubic EOS [SRC-TF0012].
- 1989: SAFT founded on Wertheim perturbation theory [SRC-TF0013].
- 1995 / 1998: COSMO-RS introduced and parameterised [SRC-TF0014] [SRC-TF0015].
- 2010: COSMO-RS positioned as an alternative to simulation for liquid-mixture properties [SRC-TF0016].
- **Future directions (reasoned extrapolation):** hybrid molecular/continuum property models; uncertainty quantification for descriptor-based property prediction; and integration of predictive thermodynamics into solvent and process synthesis (method-home `FLD-EM-05`). These are plausible directions, not claims of specific ongoing projects.
- **Note on recency:** the newest registered source is 2010; this reflects the search saturation achieved for this sub-question, not an assertion that no later work exists.

## I. Learning and literature pathway

**Foundational textbooks:** [SRC-TF0010] Smith, Van Ness, Abbott & Swihart, *Introduction to Chemical Engineering Thermodynamics*, 8th ed. (McGraw-Hill, 2018) — classical framework and VLE. [SRC-TF0011] McQuarrie, *Statistical Mechanics* (Harper & Row, 1976; University Science Books reprint 2000) — ensembles and partition functions.

**Original research:** [SRC-TF0012] Peng & Robinson, *A New Two-Constant Equation of State*, Ind. Eng. Chem. Fundam. 15(1):59–64 (1976). [SRC-TF0013] Chapman, Gubbins, Jackson & Radosz, *SAFT: Equation-of-state solution model for associating fluids*, Fluid Phase Equilibria 52:31–38 (1989). [SRC-TF0014] Klamt, *COSMO-RS*, J. Phys. Chem. 99:2224–2235 (1995). [SRC-TF0015] Klamt, Jonas, Bürger & Lohrenz, *Refinement and Parametrization of COSMO-RS*, J. Phys. Chem. A 102(26):5074–5085 (1998).

**Review:** [SRC-TF0016] Klamt, Eckert & Arlt, *COSMO-RS: An Alternative to Simulation…*, Annu. Rev. Chem. Biomol. Eng. 1:101–122 (2010).

**Progression:** learn $dG$, $\mu_i$ and the fugacity criterion in [SRC-TF0010]; add the ensemble/partition-function view in [SRC-TF0011]; then compare the cubic, SAFT and COSMO-RS assumptions in [SRC-TF0012], [SRC-TF0013] and [SRC-TF0015]. Advanced readers should work on `QST-TF-10`–`QST-TF-13`.

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-TF-01` | related_to | Multiphase equilibrium and interfacial momentum coupling |
| `FLD-TF-02` | related_to | Thermodynamics supplies driving forces and latent heats |
| `FLD-TF-04` | related_to | Reaction equilibrium is the thermodynamic limit on kinetics |
| `FLD-TF-05` | related_to | SAFT chain/association terms for polymer and complex fluids |
| `FLD-EM-02` | uses_method | MD/MC validation of molecular EOS terms |
| `FLD-SE-01` / `FLD-SE-02` | related_to | VLE and gas treating design consume equilibrium data |
| `FLD-PI-01`, `FLD-PI-03` | related_to | Hydrocarbon thermodynamics and reservoir context (Rule 5) |
| `APP-002`, `APP-001` | serves_application | CO₂ utilization, green hydrogen |

**Claim IDs used in this document:** CLM-TF00025, CLM-TF00026, CLM-TF00027, CLM-TF00028, CLM-TF00029, CLM-TF00030, CLM-TF00031, CLM-TF00032, CLM-TF00033, CLM-TF00034, CLM-TF00035, CLM-TF00036, CLM-TF00037, CLM-TF00038.

**Uncertainty statement:** SRC-TF0014 and SRC-TF0016 are metadata-verified only; no quantitative claim depends solely on them. CLM-TF00037 is an explicitly labelled mechanistic `INTERPRETATION`. The frontier subfield of interfacial thermodynamics has thinner dedicated source coverage than the other four; this is recorded here rather than concealed.
