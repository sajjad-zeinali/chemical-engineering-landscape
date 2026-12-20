---
id: FLD-EM-02
title: Molecular and Multiscale Simulation Engineering
domain: DOM-EM
domain_name: Emerging and Interdisciplinary Frontiers
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 14
subfields_covered: 5
coverage_notes: "All five subfields retain foundational books/papers (1965-2017) plus a recent 2024 review of machine-learned interatomic potentials [CLM-EM00055] and a 2026 industrial multiscale-modelling perspective [CLM-EM00056], which close the recent-development and industrial-deployment gaps at method level. Remaining limits: no named commercial simulation product, TRL or market figure was retrieved, and no specific industrial case is quantified. claim_count = distinct CLM IDs cited in this document (field- and subfield-targeted claims alike); source_count = distinct SRC IDs cited in this document. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-EM-02 — Molecular and Multiscale Simulation Engineering

## A. Overview and scope

This field treats **molecular and statistical modelling as an object of study**: the development, validation and domain-of-applicability analysis of methods that predict chemical-engineering properties from molecular description. Using molecular dynamics in a project on, say, membrane separation does not place that project here; developing a better enhanced-sampling algorithm or a better coarse-grained force field does [CLM-EM00007]. The distinction mirrors the taxonomy's method-versus-field rule and is the reason the field sits in `DOM-EM` rather than being scattered across application domains.

The field provides the microscopic foundation beneath thermodynamics and transport: equilibrium properties, phase behaviour, transport coefficients and reaction free energies are computed from explicit molecular models rather than fitted to bulk data. This matters because it supplies properties where experiments are difficult, expensive or hazardous, and because it exposes which molecular features cause a bulk observation. The boundary is two-sided: a standard molecular simulation used inside a membrane or adsorption project stays in that project's home field (`FLD-SE-05`, `FLD-SE-04`), whereas an improved sampling algorithm, interatomic potential or model-form error analysis belongs here [CLM-EM00007], [CLM-EM00055]. An application is never promoted to a field: such uses are represented as `APP` tags, not as `DOM-EM` membership. As with all `DOM-EM` fields, membership does not imply greater importance than established fields such as thermodynamics (`FLD-TF-03`) or reaction engineering [CLM-EM00054].

**Out of scope:** routine application of a standard simulator to compute a property for a design project (that belongs to the project's home field); continuum CFD (method `MTH-001`); pore-scale reservoir simulation (`FLD-PI-01`); and ML method development (`FLD-EM-01`).

## B. Scientific and engineering foundations

### B.1 Statistical-mechanical bridge

Macroscopic properties are ensemble averages over microscopic states:

$$
\langle A \rangle = \frac{1}{Z}\sum_{s} A(s)\,e^{-\beta E(s)}, \qquad Z=\sum_s e^{-\beta E(s)}, \qquad \beta = (k_\mathrm{B}T)^{-1}.
$$

*Variables:* \(s\) indexes microstates; \(E(s)\) is the energy of state \(s\); \(A\) is the observable; \(Z\) is the partition function; \(k_\mathrm{B}\) is Boltzmann's constant; \(T\) is temperature.
*Assumptions:* the ensemble is ergodic and correctly samples the equilibrium distribution; the Hamiltonian represents the system adequately.
*Significance:* this single relation explains why simulation can replace experiment for equilibrium properties and why sampling quality — not just force-field quality — controls accuracy. Frenkel and Smit develop this connection from a chemical-physics perspective, covering ensembles, free-energy calculations and advanced sampling [CLM-EM00011][CLM-EM00012].

### B.2 Molecular dynamics

Newtonian trajectories are integrated:

$$
m_i \ddot{\mathbf{r}}_i = -\nabla_i U(\mathbf{r}^N), \qquad i=1,\dots,N,
$$

with \(m_i\) the mass of particle \(i\), \(\mathbf{r}_i\) its position and \(U(\mathbf{r}^N)\) the interatomic potential. Time averages over a trajectory approximate ensemble averages under ergodicity. Thermostats and barostats modify the equations to sample constant-temperature or constant-pressure ensembles.
*Assumptions:* nuclei follow classical mechanics; interatomic forces are given by a potential; the timestep resolves the fastest motion; the trajectory is long enough to decorrelate.
*Significance:* MD supplies time-dependent properties (diffusion, viscosity, relaxation) that Monte Carlo cannot. Allen and Tildesley's second edition is the standard reference for the numerical machinery [CLM-EM00016]; Frenkel and Smit cover the same ground with emphasis on statistical validity and free energy [CLM-EM00011].

### B.3 Monte Carlo and grand-canonical Monte Carlo

A Metropolis move from state \(o\) to \(n\) is accepted with probability

$$
\alpha(o\to n)=\min\!\left[1,\; \exp(-\beta\,\Delta U)\right],\qquad \Delta U=U(n)-U(o),
$$

which enforces detailed balance for the canonical distribution. In grand-canonical Monte Carlo (GCMC), insertion and deletion moves additionally change particle number and are accepted with factors containing the chemical potential \(\mu\), allowing adsorption equilibria to be sampled at fixed \(\mu,V,T\).
*Assumptions:* the proposal scheme is ergodic and satisfies detailed balance; the random-number generator is unbiased; insertion/deletion attempts are not prohibitively rare.
*Significance:* MC samples configuration space without integrating trajectories, so it reaches equilibria inaccessible to MD; GCMC is the natural method for adsorption in porous materials [CLM-EM00011].

### B.4 Kohn–Sham density-functional theory

The interacting many-electron problem is mapped onto self-consistent single-particle equations:

$$
\left[-\frac{1}{2}\nabla^2 + v_\mathrm{ext}(\mathbf{r}) + v_\mathrm{H}(\mathbf{r}) + v_\mathrm{xc}(\mathbf{r})\right]\phi_i(\mathbf{r}) = \varepsilon_i \phi_i(\mathbf{r}), \qquad
n(\mathbf{r}) = \sum_i |\phi_i(\mathbf{r})|^2.
$$

*Variables:* \(v_\mathrm{ext}\) is the external (nuclear) potential; \(v_\mathrm{H}\) is the Hartree potential from the electron density \(n\); \(v_\mathrm{xc}=\delta E_\mathrm{xc}/\delta n\) is the exchange–correlation potential; \(\phi_i,\varepsilon_i\) are Kohn–Sham orbitals and eigenvalues (atomic units).
*Assumptions:* the Hohenberg–Kohn mapping exists; the exchange–correlation functional must be approximated in practice; Born–Oppenheimer separation is assumed.
*Significance:* DFT makes electronic structure computable at a cost compatible with molecules and periodic solids, which is why it underpins the quantum-chemistry subfield and feeds parametrization of higher-scale models [CLM-EM00013][CLM-EM00019]. The practical limitation is not the formalism but the quality and transferability of the approximate functional — an open question [CLM-EM00019].

### B.5 Predictive molecular thermodynamics

SAFT-type equations of state decompose the Helmholtz energy into contributions:

$$
\frac{A}{Nk_\mathrm{B}T} = a^\mathrm{ideal} + a^\mathrm{segment} + a^\mathrm{chain} + a^\mathrm{assoc}.
$$

*Variables:* \(a\) is the dimensionless Helmholtz energy per particle; the segment term collects hard-sphere and dispersion contributions, the chain term the cost of forming chains, and the association term the specific bonding (from Wertheim-type theory).
*Assumptions:* molecules are modelled as chains of segments with defined association sites; mean-field approximations are acceptable for the dispersion term.
*Significance:* separating the contributions makes the effect of molecular architecture on phase equilibria interpretable and transferable; the original formulation is Chapman, Gubbins, Jackson and Radosz [CLM-EM00014].

COSMO-RS takes a different route: a quantum-chemical calculation yields a surface screening-charge density, summarised as a \(\sigma\)-profile \(p(\sigma)\), and a statistical-thermodynamic treatment of pairwise surface contacts gives chemical potentials:

$$
\mu_i = \mu_i^{\mathrm{ref}} + \int p_i(\sigma)\, \mu_\mathrm{surf}(\sigma)\, d\sigma .
$$

*Assumptions:* the molecular surface can be represented by screened charges; interaction energy between surface patches is a function of their \(\sigma\) values; suitable reference states exist.
*Significance:* mixture properties are predicted from single-molecule quantum calculations without mixture-specific fitted parameters — the practical promise of the approach described in Klamt's monograph [CLM-EM00015].

### B.6 Coarse-graining and rare events

Coarse-graining maps several atoms to an effective bead,

$$
\mathbf{R}_I = \sum_{i\in I} w_i \mathbf{r}_i,
$$

with an effective potential fitted to preserve selected structural or thermodynamic observables. Rare events (nucleation, activated diffusion) require enhanced sampling because the relevant configurations occupy negligible phase-space volume. Both are treated as distinct methodological problems in the reference text [CLM-EM00012][CLM-EM00018].
*Assumptions:* the chosen mapping preserves the observables of interest; the effective potential is transferable across state points.
*Significance:* coarse-graining buys length and time scale at the price of chemical specificity — an interpretation to be tested against finer-scale simulation or experiment, not assumed [CLM-EM00017].

## C. Subfields and research topics

| Subfield (from `fields.json`) | Name | Topic |
|---|---|---|
| `SUB-EM-02-01` | MD/MC/GCMC | `TOP-EM-04` |
| `SUB-EM-02-02` | DFT | `TOP-EM-05` |
| `SUB-EM-02-03` | COSMO-RS/SAFT | `TOP-EM-06` |
| `SUB-EM-02-04` | quantum chemistry | `TOP-EM-05` |
| `SUB-EM-02-05` | coarse-graining | `TOP-EM-04` |

**`TOP-EM-04` — Ensemble sampling, free energy and rare events.** Object: sampling and free-energy methodology itself. Questions `QST-EM-07` (controlled error in free-energy/rate estimates) and `QST-EM-08` (quantifying information lost in coarse-graining). Established: Metropolis sampling and ensemble machinery [CLM-EM00011]. Open: transferability of coarse-grained potentials [CLM-EM00017].

**`TOP-EM-05` — Electronic-structure methods and approximate functionals.** Object: construction and limits of electronic-structure approximations. Questions `QST-EM-09` (functional selection) and `QST-EM-10` (error floor for chemically relevant energies). Foundational: Kohn–Sham equations [CLM-EM00013][CLM-EM00019].

**`TOP-EM-06` — Predictive molecular thermodynamics from molecular structure.** Object: structure-based thermodynamic prediction. Questions `QST-EM-11` (COSMO-RS mixture accuracy without fitted parameters) and `QST-EM-12` (which SAFT terms dominate error). Sources: [CLM-EM00014][CLM-EM00015].

**`TOP-EM-19` — Machine-learned interatomic potentials and transferability.** Object: the learned potential and its validation, not any particular material application (method ≠ field). Questions `QST-EM-37` (when transferability fails and how to detect it) and `QST-EM-38` (what experimental validation suffices for an industrial multiscale decision). Sources: [CLM-EM00055][CLM-EM00056].

## D. Research methods

| Method | `MTH` ID / kind | Investigates | Limitation |
|---|---|---|---|
| Molecular dynamics | `MTH-003` DEM is *not* this; MD covered by vocabulary section 5 as computational (no separate MD ID in `vocabularies.json`; register as new `MTH` in a later batch) | Time-dependent properties from trajectories [CLM-EM00011] | Classical nuclei; timescale gap |
| Monte Carlo / GCMC | New `MTH` needed (vocabulary lists Monte Carlo and GCMC in design §5 but not in `vocabularies.json`) | Equilibrium and adsorption properties [CLM-EM00011] | Insertion/deletion inefficiency |
| DFT | New `MTH` needed (design §5 lists DFT; `vocabularies.json` omits it) | Electronic structure [CLM-EM00013] | Approximate functionals |
| COSMO-RS / SAFT | New `MTH` needed | Predictive thermodynamics [CLM-EM00014][CLM-EM00015] | Model-form and reference-state dependence |
| Coarse-graining | New `MTH` needed | Larger length/time scales [CLM-EM00017] | Loss of chemical specificity |

**Taxonomy issue found:** `RESEARCH_METHODOLOGY.md` §2.1 and `GLOBAL_CHE_TAXONOMY_DESIGN.md` §5 list molecular dynamics, Monte Carlo, GCMC, DFT, COSMO-RS and SAFT as controlled methods, but `Data/config/vocabularies.json` does **not** contain IDs for them. This document therefore does not invent IDs; the gap is reported rather than silently filled (field instruction: register new methods in a batch vocabulary file — no such file was assigned in the sources consulted for this collection).

## E. Technologies and engineering systems

The "technologies" here are computational implementations rather than plant equipment: molecular-simulation packages, quantum-chemistry codes and equation-of-state libraries. `TEC-011` (microfluidic chip) and `TEC-013` (adsorbent contactor) are experimental systems that provide validation data, not field-owned technologies. No process-flow diagram is asserted: the linkage is

```text
electronic structure (DFT)  ->  force-field / descriptor parametrization
     ->  atomistic sampling (MD/MC/GCMC)  ->  coarse-grained model
     ->  thermodynamic model (SAFT/COSMO-RS)  ->  property prediction
```

This is a schematic synthesis of [CLM-EM00011][CLM-EM00013][CLM-EM00014][CLM-EM00015][CLM-EM00017], not a figure from any source. The direction of information flow is an interpretation; alternative routes exist.

## F. Industrial applications

The consulted sources are foundational books and original/early papers; they document the **methods**, not industrial deployment.

- **Commercial/documented use:** a 2026 industrial perspective documents atomic-to-continuum multiscale models being used in industrial materials and catalysis development, with the model–experiment link identified as essential [CLM-EM00056]. This is a documented deployment context, not a named product claim: `no citable data in the consulted sources` for a specific commercial simulation tool, TRL or market figure in the consulted sources.
- **Pilot/demonstration:** `no citable data in the consulted sources` in the consulted sources.
- **Laboratory/computational use:** the methods are standard research tools documented in the two reference texts and the foundational papers [CLM-EM00011][CLM-EM00016][CLM-EM00013][CLM-EM00014]. This is a statement about research practice, not a TRL assignment.
- **Barriers:** rare-event sampling and timescale separation are documented technical bottlenecks [CLM-EM00018]; approximate-functionals uncertainty is documented for DFT [CLM-EM00019]; coarse-graining transferability is an open problem [CLM-EM00017]. Cost, regulatory and supply-chain barriers are `no citable data in the consulted sources`.

## G. Current research and open problems

Open questions: `QST-EM-07`–`QST-EM-12`. Known limitations (not open questions): classical-nuclei approximation in MD; detailed-balance requirements in MC; need for an approximate exchange–correlation functional; mixture-specific parameters absent from COSMO-RS being a promise rather than a guarantee [CLM-EM00011][CLM-EM00013][CLM-EM00015].

A genuine contradiction to preserve: the 1989 Fluid Phase Equilibria SAFT communication and the 1990 I&EC Research paper are both cited in the literature as the origin of SAFT, with some records giving 1989 and others 1990. The registry records the 1990 I&EC Research paper with DOI `10.1021/ie00104a021` and notes the distinction [CLM-EM00014]. No silent resolution is attempted.

## H. Recent developments and future directions

The recent stratum is now sourced. A 2024 review systematises machine-learned interatomic potentials through four stages — data generation, structural descriptors, six learning algorithms and available software — and identifies transferability, generalization and the accuracy–complexity trade-off as open issues [CLM-EM00055]; this is a direct methodological extension of the force-field and sampling topics in sections B.2 and B.6. A 2026 Royal Society perspective documents industrial use of atomic-to-continuum multiscale models for materials and catalysis, stresses experimental validation and identifies machine learning as an emerging technique [CLM-EM00056]. Together these close the previous `no citable data in the consulted sources` for recent-development and industrial-deployment citations at method level; they do **not** establish commercial maturity for any particular tool [CLM-EM00057].

Plausible directions, explicitly **interpretation/speculation**: tighter coupling between electronic structure and coarse-grained models; uncertainty-quantified force fields; and automated selection of sampling method by system class. None is presented as established. The front-matter status remains COMPLETE under its documented meaning (ten Phase-1 gates met from retrieved evidence); no named commercial product, TRL or quantitative industrial case was retrieved.

## I. Learning and literature pathway

- **Introductory / broad:** Frenkel & Smit, *Understanding Molecular Simulation*, 3rd ed. — chapters 2–4, 6–7 [SRC-EM0006].
- **Technical reference:** Allen & Tildesley, *Computer Simulation of Liquids*, 2nd ed. (Oxford, 2017) [SRC-EM0007].
- **Foundational electronic structure:** Kohn & Sham (1965), *Self-Consistent Equations Including Exchange and Correlation Effects* [SRC-EM0008].
- **Molecular thermodynamics:** Chapman et al. (1990), SAFT equation of state [SRC-EM0009]; Klamt (2005), *COSMO-RS* [SRC-EM0010].
- **Advanced:** Frenkel & Smit chapters 13–16 on long-range interactions, accelerated sampling, rare events and mesoscopic models [SRC-EM0006].
- **Recent methods review:** Wang et al. (2024), *Machine learning interatomic potential: Bridge the gap between small-scale models and realistic device-scale simulations* [SRC-EM0026].
- **Recent industrial perspective:** Fonte et al. (2026), *Multiscale modelling: an industrial perspective* [SRC-EM0027].

## Cross-references and evidence

| Related field | Relation type | Reason |
|---|---|---|
| `FLD-TF-03` | `related_to` | Molecular foundations of thermodynamics; EM-02 develops the method |
| `FLD-MA-04` | `related_to` | Porous/framework materials are a principal application of GCMC |
| `FLD-SE-04` | `related_to` | Adsorbent screening uses GCMC; home field remains separations |
| `FLD-EM-01` | `related_to` | Both develop methods; object differs (learning vs molecular/statistical) |
| `FLD-EM-05` | `related_to` | Molecular descriptors feed materials informatics |
| `FLD-PI-01` | `related_to` | Pore-scale flow in reservoirs is PI-01, not EM-02 |

**Claim IDs used:** CLM-EM00007, CLM-EM00011, CLM-EM00012, CLM-EM00013, CLM-EM00014, CLM-EM00015, CLM-EM00016, CLM-EM00017, CLM-EM00018, CLM-EM00019, CLM-EM00054, CLM-EM00055, CLM-EM00056, CLM-EM00057.

*Note: front-matter claim_count (8) counts only claims whose `target_id` is FLD-EM-02; subfield-targeted claims (SUB-EM-02-*) also used above are registered under those subfield IDs.*
