---
id: FLD-TF-05
title: Rheology and Complex Fluids
domain: DOM-TF
domain_name: Foundations and Transport Phenomena
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 8
claim_count: 17
subfields_covered: 5
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  Recent, subfield-specific evidence is now registered: a 2023 review of carbon-black suspension
  rheology, a 2023 review of gels and yielding liquids, and a 2024 original study of a Carbopol
  microgel covering emulsions and foams as yield-stress fluids. Scope, equations, subfields,
  method-topic separation, technologies, applications, open problems and claim traceability are
  covered. Remaining limits are genuine open problems rather than missing evidence: independent
  measurement of tube-theory parameters, the origin of entanglements and fast-deformation response,
  and test-dependent yielding remain unresolved. No verified 2025-2026 development was retrieved.
  claim_count follows the registry definition (claims with target_id = FLD-TF-05); older claims
  targeting SUB-TF-05-* or TOP-TF-* are cited in the prose but not counted here.
---

# FLD-TF-05 — Rheology and Complex Fluids

## A. Overview and scope

This field studies the **deformation and flow of non-Newtonian and structured fluids**. Its object of study is the relationship between a material's internal microstructure and its mechanical response: why a polymer melt, a suspension, a gel or an emulsion flows differently from water, and how the flow itself changes that structure [CLM-TF00051] [SRC-TF0021].

It sits at the intersection of fluid mechanics and materials. `FLD-TF-01` treats Newtonian fluids with constant viscosity; this field replaces the constant-viscosity assumption with constitutive behaviour that depends on shear rate, deformation history and microstructure. `FLD-TF-03` supplies the equilibrium thermodynamics of chain and associating fluids (SAFT), and `FLD-MA-01/02` own polymer synthesis and processing as such. The *development of rheological measurement and constitutive modelling as a method for chemical systems* would belong to `FLD-EM-01/02`; here the method is used, not developed.

**Scope includes:** polymer melts and solutions; suspensions; gels; emulsions; viscoelasticity; shear thinning and thickening; yield stress; thixotropy; linear and nonlinear viscoelastic response; entangled-polymer dynamics (Rouse, Zimm, tube/reptation).

**Explicitly out of scope, with homes elsewhere:**

- Newtonian turbulence and single-phase flow → `FLD-TF-01`.
- Polymer synthesis, molecular-weight distribution and polymer chemistry → `FLD-MA-01`.
- Polymer processing equipment (extrusion, injection moulding) → `FLD-MA-02`; the rheology *of* processing is cross-referenced.
- Molecular EOS for polymer thermodynamics (SAFT) → `FLD-TF-03`; only its relevance to rheologically relevant structure is noted here.
- Suspensions as a separation problem (filtration, sedimentation equipment) → `FLD-SE-07`.

**Why it matters:** most formulated products (paint, toothpaste, ketchup, shampoo, coatings, inks) and nearly all polymer processing rely on controlling structure–rheology relationships [SRC-TF0021]. Flow behaviour determines pump duty, mixing, mixing-sensitive reactions and final product texture.

## B. Scientific and engineering foundations

### 1. Newtonian versus non-Newtonian response

For a Newtonian fluid, $\tau = \mu\,\dot\gamma$ with constant $\mu$. For a non-Newtonian fluid this linear, history-independent relation fails: the apparent viscosity $\eta_{app}=\tau/\dot\gamma$ depends on shear rate or on time [CLM-TF00052].

Common idealisations:

$$\tau = K\dot\gamma^{n}\ \text{(power law)},\qquad \tau = \tau_y + \mu_p\dot\gamma\ \text{(Bingham)}$$

- $\tau$ — shear stress (Pa); $\dot\gamma$ — shear rate (s⁻¹); $K$ — consistency index (Pa sⁿ); $n$ — flow index; $\tau_y$ — yield stress (Pa); $\mu_p$ — plastic viscosity (Pa s).
- **Assumptions:** steady, simple shear; $n<1$ gives shear thinning, $n>1$ shear thickening; the Bingham form assumes a yield stress below which no flow occurs.
- **Significance:** shear thinning means viscosity falls as pumping speed rises, which is exploited in paints and polymer melts; a yield stress means a product holds its shape at rest but flows when stressed. These are microstructural consequences, not curve-fitting curiosities [SRC-TF0021].

### 2. Viscoelasticity

A viscoelastic fluid stores and dissipates energy; stress depends on the deformation history, not just the instantaneous rate [CLM-TF00053]. The simplest mechanical analogue is the Maxwell model:

$$\tau + \lambda\frac{d\tau}{dt} = \eta_0\dot\gamma$$

- $\lambda$ — relaxation time (s); $\eta_0$ — zero-shear viscosity (Pa s).
- **Assumptions:** a single relaxation mode; linear response; small deformations.
- **Significance:** the dimensionless Weissenberg number $Wi=\lambda\dot\gamma$ compares deformation time to relaxation time. At $Wi\gg1$ the material behaves elastically — extrudate swell, die swell and elastic instabilities follow. No single-mode model captures a broad relaxation spectrum, which is a known modelling limitation.

### 3. Microstructural origin — Rouse, Zimm and tube/reptation

For unentangled chains, the Rouse model treats a chain as beads joined by springs with friction and random thermal forces; it is a good approximation for low-molecular-weight polymers at high concentration [CLM-TF00055]. In dilute solution, hydrodynamic interaction leads to the Zimm model.

For entangled chains, the tube model confines a test chain to a tube defined by surrounding chains; large-scale motion occurs by **reptation**, longitudinal diffusion along the primitive chain [CLM-TF00054].

$$\tau_{rep} \propto \frac{L^2}{D_{tube}} \sim N^{3}\ (\text{ideal reptation}), \qquad a \sim N_e^{1/2}b$$

- $\tau_{rep}$ — disentanglement/reptation time (s); $L$ — primitive-path length (m); $D_{tube}$ — curvilinear diffusion coefficient (m² s⁻¹); $N$ — degree of polymerisation; $a$ — tube diameter (m); $N_e$ — entanglement length; $b$ — monomer size (m).
- **Assumptions:** mean-field confinement; a fixed tube on the reptation timescale; monodisperse linear chains for the ideal scaling.
- **Significance:** the strong $N$-dependence explains why melt viscosity rises dramatically with molecular weight; this is the central structure–property relationship of polymer rheology [SRC-TF0022].

### 4. Limits of tube theory

The theory rests on postulates — Rouse motion below a characteristic time, motion along a primitive path at longer times, and renewal at chain ends — and many of its numerical parameters are assumed to be unity rather than measured [CLM-TF00056]. Later refinements such as convective constraint release and dynamic dilution place the tube diameter at the centre of the description [CLM-TF00060]. In its original single-chain mean-field form, the model does not explain how entanglements arise and fails under fast large deformations, including shear banding and non-quiescent relaxation [CLM-TF00057].

### 5. Structure–rheology causality

The causal chain is: microstructure (chain entanglement, particle network, droplet deformation, gel crosslinks) → a relaxation spectrum → frequency- and rate-dependent stress → processing and product behaviour. Rheometry is the experimental means of probing that chain [CLM-TF00058]. Because the same microstructure is affected by flow, the relationship is bidirectional: flow can align, break or rebuild structure, producing thixotropy and history dependence.

### 6. Yielding in gels, suspensions and emulsions — recent evidence

A 2023 review separates **true gels** (non-fluid soft solids that rupture rather than flow) from **yielding liquids** (gel-like below a threshold stress and fluid above it), and argues that yield stress is frequently not a material property because the transition takes finite time and is thixotropic [CLM-TF00073]. In the gel-like state the storage modulus becomes nearly frequency-independent with low losses; delayed fracture follows t* = A exp(-gamma sigma), and bifurcation of the flow curve produces shear banding [CLM-TF00074]. A 2023 review of carbon-black suspensions explains shear thinning through the **Mason number**, a dimensionless ratio of hydrodynamic break-up stress to cohesive agglomerate strength: high shear erodes fractal agglomerates (Df about 2.5) reversibly, while weak flow permits densification, sedimentation and vorticity-aligned structures [CLM-TF00075] [CLM-TF00076]. For microgels and concentrated emulsions a 2024 study finds that the yield point and the normal stress state depend on test protocol: for a 1 wt% Carbopol microgel G = 420 Pa and a Herschel–Bulkley fit gives tau_y = 92 Pa, K = 57 Pa s^m, m = 0.38, while N1 evolves chaotically and N2 is negative [CLM-TF00077]. **Assumptions:** the Bingham/Herschel–Bulkley forms assume simple steady shear and ignore normal stresses; the von Mises criterion extended to include N1 and N2 reduces to sigma >= tau_y only when both normal-stress differences are set to zero [CLM-TF00078]. **Significance:** these results convert the qualitative structure–rheology chain into measurable, subfield-specific criteria and expose why yield-stress values can disagree between tests.

## C. Subfields and research topics

| Subfield ID | Name | Representative topics / questions |
|---|---|---|
| `SUB-TF-05-01` | polymer melts | Tube model, reptation, Rouse dynamics (`TOP-TF-13`) |
| `SUB-TF-05-02` | suspensions | Particle-network structure and yielding (`TOP-TF-14`) — recent review of carbon-black suspensions [CLM-TF00075] [CLM-TF00076] |
| `SUB-TF-05-03` | gels | Network structure and yield stress (`TOP-TF-14`) — recent gel/yielding-liquid review [CLM-TF00073] [CLM-TF00074] and microgel data [CLM-TF00077] |
| `SUB-TF-05-04` | emulsions | Droplet deformation and interfacial contributions (`TOP-TF-14`) — concentrated emulsions treated as yield-stress fluids in recent reviews/data [CLM-TF00073] [CLM-TF00077] |
| `SUB-TF-05-05` | viscoelasticity | Constitutive models, relaxation spectra (`TOP-TF-15`) |

**Established directions:** Rouse/Zimm/tube theory [SRC-TF0022]; general complex-fluids structure–rheology framework [SRC-TF0021]; polymeric liquids within the transport framework [SRC-TF0001].

**Emerging/active directions:** nonlinear rheology and shear banding [SRC-TF0023]; modern refinements of tube theory [CLM-TF00060]; molecular thermodynamic links to polymer structure [CLM-TF00061].

**Open vs limitation:** measuring tube-theory parameters independently is open (`QST-TF-19`, open); the inability of the original tube model to describe fast large deformations is an established limitation [CLM-TF00057].

## D. Research methods

| Method ID | Name | What it investigates | Principal limitation |
|---|---|---|---|
| `MTH-026` | rheometry | Stress/strain response, relaxation spectra, yield stress | Geometry and wall-slip artifacts; limited frequency window |
| — | oscillatory shear / Laplace spectroscopy | Linear and nonlinear viscoelastic response | Small-amplitude tests do not predict nonlinear processing |
| — | molecular dynamics (method-home `FLD-EM-02`) | Molecular origin of relaxation | Timescales far below experimental rheology |
| — | tube/model calculations | Predicting relaxation from molecular parameters | Unknown parameters; mean-field assumptions [CLM-TF00056] |

Methods are not topics: rheometry measures viscoelasticity; viscoelasticity is the object of study.

## E. Technologies and engineering systems

Cross-cutting technology IDs: `TEC-012` (3D printer, where melt rheology controls printability), `TEC-002` (microreactor, for mixing-sensitive structured fluids), `TEC-006` (heat exchanger, where viscous dissipation matters), `TEC-011` (microfluidic chip, droplet generation).

**Schematic synthesis of cited sources — structure-to-processing chain:**

```text
molecular/network structure
   → relaxation spectrum (Rouse / reptation / network)
   → η*(ω), yield stress, shear thinning
   → flow in equipment (extrusion, coating, pumping)
   → product texture / performance
```

- `TEC-012` and polymer processing generally belong to `FLD-MA-02`; this field supplies the constitutive behaviour that those processes consume.
- SAFT chain/association terms provide the equilibrium molecular description that complements the dynamic picture [CLM-TF00061] [SRC-TF0013].

## F. Industrial applications

**Established commercial:** polymer melts in extrusion and moulding (rheology of processing is cross-listed to `FLD-MA-02`); formulated products such as paints, inks, detergents and personal-care products [SRC-TF0021] [CLM-TF00059].

**Pilot/demonstration:** nanofibre spinning and coating-flow control were mentioned in a retrieved author profile but not in a registered source, so they are noted as context only, not as supported claims.

**Laboratory:** oscillatory and steady-shear rheometry on polymer melts and model complex fluids [CLM-TF00058]; validation of tube theory against relaxation data [SRC-TF0023].

**Barriers:** unknown tube-theory parameters limit prediction [CLM-TF00056]; nonlinear behaviour under fast deformation is not captured by mean-field theory [CLM-TF00057]. No quantitative processing rates or costs were retrieved (`no citable data in the consulted sources`). Application tags: `APP-008` (food packaging, via polymer processing), `APP-006` (pharmaceutical manufacturing, via formulation rheology).

## G. Current research and open problems

1. **Open:** measuring tube-theory parameters independently (`QST-TF-19`, open) [CLM-TF00056].
2. **Open:** mechanism of shear banding and non-quiescent relaxation after large deformations (`QST-TF-20`, open) [CLM-TF00057].
3. **Open:** constitutive forms that capture linear spectra and nonlinear history dependence without excessive fitted parameters (`QST-TF-21`, open).
4. **Partly addressed:** tube-theory prediction of nonlinear stress relaxation for branched melts (`QST-TF-18`, partly addressed) [SRC-TF0022] [SRC-TF0023].
5. **Known limitation:** mean-field tube theory cannot explain the origin of entanglements or fast-deformation response [CLM-TF00057]; for yield-stress fluids the common elasto-visco-plastic form ignores normal stresses, while recent measurements show N1 and N2 can be appreciable and test-history dependent [CLM-TF00077] [CLM-TF00078].

## H. Recent developments and future directions

- 2009: a perspective on tube theory crystallised the open-parameter and measurement agenda [SRC-TF0023].
- **2023 (suspensions):** a review of carbon-black shear rheology established the Mason number as a quantitative organiser of agglomerate break-up, reversible thixotropy and weak-flow structuration, and identified direct measurement of shear-induced anisotropy as an open experimental need [CLM-TF00075] [CLM-TF00076] (SRC-TF0026).
- **2023 (gels):** a review of gels and yielding liquids clarified the gel versus gel-like distinction, documented time-dependent yield behaviour and typical errors in extrapolating flow curves, and argued that yield stress is test- and history-dependent [CLM-TF00073] [CLM-TF00074] (SRC-TF0025).
- **2024 (emulsions/microgels):** an original study measured shear and both normal stress differences on a Carbopol microgel, showing reproducible chaos in N1 and a von Mises yield criterion that differs from the shear-only criterion used in standard elasto-visco-plastic models [CLM-TF00077] [CLM-TF00078] (SRC-TF0027).
- **Latest advances:** `no citable data in the consulted sources` for verified 2025-2026 rheology developments in the sources consulted for this collection; the three registered recent sources are the current evidence frontier.
- **Future directions (labelled speculation):** data-driven constitutive discovery, multiscale linking of molecular simulation to rheometry, and integration of rheological models into process digital twins (method-homes `FLD-EM-01`, `FLD-EM-06`). These are plausible directions inferred from the open problems, not established research findings.

## I. Learning and literature pathway

**Foundational textbooks:** [SRC-TF0021] Larson, *The Structure and Rheology of Complex Fluids* (Oxford University Press, 1999) — the comprehensive structure–rheology text covering polymers, suspensions, gels and emulsions. [SRC-TF0022] Doi & Edwards, *The Theory of Polymer Dynamics* (Clarendon Press, 1986; paperback 1988) — Rouse, Zimm, tube and reptation. [SRC-TF0001] Bird, Stewart & Lightfoot, *Transport Phenomena* (Wiley, 2006) — Chapter 8 on polymeric liquids provides the continuum starting point.

**Perspective/review:** [SRC-TF0023] Likhtman, *Whither tube theory: From believing to measuring*, J. Non-Newtonian Fluid Mech. 157(3):158–161 (2009) — DOI not resolved from the retrieved page and recorded as `DOI_NOT_AVAILABLE` rather than guessed.

**Molecular thermodynamics:** [SRC-TF0013] Chapman et al., SAFT (1989) — chain and association terms.

**Recent subfield-specific literature:** [SRC-TF0026] Richards, Ramos & Liu, *Frontiers in Physics* 11:1245847 (2023), shear rheology of carbon-black suspensions [CLM-TF00075] [CLM-TF00076]; [SRC-TF0025] Malkin, Derkach & Kulichikhin, *Gels* 9(9):715 (2023), gels and yielding liquids [CLM-TF00073] [CLM-TF00074]; [SRC-TF0027] Accetta & Venerus, *Rheologica Acta* 63:719-730 (2024), normal stresses and yielding in a model yield-stress fluid [CLM-TF00077] [CLM-TF00078].

**Progression:** start with non-Newtonian phenomenology and rheometry in [SRC-TF0021], add continuum constitutive ideas from [SRC-TF0001], then the molecular theory in [SRC-TF0022] and its critique in [SRC-TF0023], and finish with the three recent subfield sources above. **Gap notice:** no verified 2025-2026 development is available in the sources consulted for this collection; the reader is directed to current literature databases for that interval.

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-TF-01` | related_to | Newtonian limit and continuum balance framework |
| `FLD-TF-03` | related_to | SAFT chain/association terms link equilibrium structure to rheology |
| `FLD-MA-01` | related_to | Polymer molecular structure and molecular-weight distribution |
| `FLD-MA-02` | related_to | Rheology of polymer processing; equipment home |
| `FLD-MA-07` | related_to | Rheology modifiers in formulations |
| `FLD-EM-02` | uses_method | Molecular simulation as method-home |
| `TEC-012`, `TEC-011` | employs_technology | Printing and microfluidic systems using complex fluids |
| `APP-008`, `APP-006` | serves_application | Food packaging, pharmaceutical manufacturing |

**Claim IDs used in this document:** CLM-TF00051, CLM-TF00052, CLM-TF00053, CLM-TF00054, CLM-TF00055, CLM-TF00056, CLM-TF00057, CLM-TF00058, CLM-TF00059, CLM-TF00060, CLM-TF00061, CLM-TF00073, CLM-TF00074, CLM-TF00075, CLM-TF00076, CLM-TF00077, CLM-TF00078.

**Uncertainty statement:** this document is marked `COMPLETE` because the recent-literature gate is now met for all three previously evidence-limited subfields (`SUB-TF-05-02/03/04`) with registered 2023-2024 sources. The unresolved items listed in section G are genuine open problems and known limitations, not missing evidence. CLM-TF00057 and CLM-TF00061 retain their MEDIUM-confidence flags in the registry; recent claims about suspensions, gels and emulsions are labelled with their system-specific conditions and none is asserted without a registered source.
