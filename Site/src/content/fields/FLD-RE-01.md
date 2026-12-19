---
id: FLD-RE-01
title: Reactor Design and Analysis
domain: DOM-RE
domain_name: Reaction Engineering and Catalysis
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 9
claim_count: 13
subfields_covered: 5
coverage_notes: "Ideal-reactor mole balances are now verified at equation level and an RTD diagnostic case study with measured moments is documented. Three recent (2021-2023) reviews support the recent-research stratum. Remaining limits: the mole-balance equations are verified in teaching material plus the registered textbook's chapter structure rather than in a newly retrieved primary text; the RTD case is laboratory-scale, so no quantitative plant-data case study was retrieved; no verified 2024-2026 reactor-diagnostic development is available in this batch."
---

# FLD-RE-01 — Reactor Design and Analysis

## A. Overview and scope

Reactor design and analysis is the discipline that connects reaction kinetics, transport and flow patterns to the performance of a vessel in which chemical change occurs. Its object of study is the reactor as a system: how configuration, mixing, residence time, heat removal and scale determine conversion, selectivity and safety. It is the integrating field of `DOM-RE`; kinetics itself is treated in `FLD-TF-04`, multiphase hydrodynamics in `FLD-TF-01`, transport rates in `FLD-TF-02`, and plant-wide flowsheets and control in `FLD-PS-01`/`FLD-PS-03` [CLM-RE00003].

The field's central objects are the ideal reactors (batch, continuously stirred tank, plug flow and packed bed), their non-ideal departures, and the networks formed by connecting them. Its main objective is prediction and diagnosis: given a kinetic model and a flow model, predict outlet composition; given outlet tracer data, infer mixing defects. Danckwerts' foundational work established that material flowing at a constant rate through a vessel spends different lengths of time inside, and that this spread can materially affect plant performance [CLM-RE00001].

**Out of scope:** the detailed microkinetics of surface reactions (`FLD-TF-04`, `FLD-RE-02`), the design of separation equipment (`DOM-SE`), and process-wide optimisation and control (`FLD-PS-04`, `FLD-PS-03`). Membranes used as reactors are treated through their primary home with a cross-link to `FLD-SE-05`.

## B. Scientific and engineering foundations

**Conservation plus kinetics.** A reactor model is a species balance over a control volume in which generation by reaction is coupled to convection, diffusion and (where relevant) heat release. The limiting idealisations are the perfectly mixed tank, where the outlet Composition equals the interior composition, and plug flow, where fluid elements advance without axial mixing and each behaves as a small batch reactor of advancing age. These limiting concepts organise the chapter structure of standard reaction-engineering texts [CLM-RE00003].

**Residence time as a distribution, not a single number.** For a steady continuous vessel with mean residence time tau = V/vdot (V reactor volume, vdot volumetric flow), individual fluid elements do not all leave at tau. The outlet tracer response (C-curve) is normalised to give the residence-time distribution E(t), with integral of E(t)dt = 1; the mean of E is tau. Danckwerts showed how this distribution is measured and used to calculate the performance of blenders, reactors and dryers [CLM-RE00001]. Fogler's treatment distinguishes three separate ideas that are often conflated: the RTD itself, the *quality of mixing*, and the *flow model* chosen to represent the system [CLM-RE00004].

**Mechanism → consequence.** A broad RTD arises from dead zones (long tail) or bypassing (early breakthrough). Because conversion is generally a nonlinear function of time spent reacting, the same mean tau with a different E(t) gives a different conversion. This is why an RTD-based diagnosis cannot be replaced by a single nominal residence time.

**Bounds and models from E(t).** For a given RTD, the *segregation model* treats each fluid element as an isolated batch reactor, while the *maximum-mixedness model* treats elements as completely mixed with surroundings of the same age; these give limiting conversions. Zero-adjustable-parameter models, the tanks-in-series model (one parameter n), and the dispersion model (one parameter, the Peclet number Pe) interpolate between them [CLM-RE00003] [CLM-RE00005]. Assumptions: steady flow, conservative tracer, linear detection, and a kinetic model valid over the temperatures encountered. Significance: even without a full CFD model, RTD gives defensible bounds on performance.

**Ideal-reactor mole balances (now verified).** The general species balance over a control volume is dN_A/dt = F_A0 - F_A + integral of r_A dV. Specialising it gives, for the ideal limits: batch dX/dt = -r_A V/N_A0; CSTR V = F_A0 X/(-r_A); and plug flow / packed bed dX/dV = -r_A/F_A0 or dX/dW = -r_A'/F_A0 [CLM-RE00065]. Here N_A is the amount of A (mol), F_A0 and F_A are inlet and outlet molar flows (mol/s), V is reactor volume (m^3), W is catalyst mass (kg), X is conversion and r_A is the volumetric (or catalyst-mass-based r_A') rate of reaction of A. **Assumptions:** steady state for the continuous forms; the batch form assumes constant volume; the algebraic CSTR form assumes uniform composition equal to the outlet and constant density where written in this form. **Significance:** these balances are the skeleton onto which rate law and stoichiometry are attached; they convert a kinetic model into a vessel size or a reaction time. For a first-order liquid reaction the closed forms are CSTR X = Da/(1+Da), PFR X = 1-exp(-Da), and n equal CSTRs in series X = 1-1/(1+Da)^n, with Da = k*tau; the CSTR series approaches plug flow as n grows at fixed total space time [CLM-RE00066]. These equations were verified in registered teaching material [CLM-RE00065] and are consistent with the chapter structure of the registered textbook; they are not quoted from a newly retrieved primary research article.

**RTD functions beyond the C- and E-curves.** Recent treatment defines four outlet/inlet functions and their moments: the C-curve C(t), the exit-age distribution E(t) with integral E(t)dt = 1, the cumulative F(t) = integral E(t)dt, the internal age distribution I(t) = [1-F(t)]/t_s, and the intensity function lambda(t) = E(t)/[1-F(t)], where t_s = V/v_dot is the space time [CLM-RE00067]. The first moment gives the mean residence time and the second gives the variance, which quantifies the spread around the mean. **Assumptions:** steady flow, conservative tracer and a well-defined inlet/outlet boundary; the source notes that the first moment alone can be misleading when the tracer differs in density from the fluid, adsorbs on surfaces, or when part of the vessel is unfilled [CLM-RE00068]. **Significance:** the full set of functions distinguishes early breakthrough (short circuit) from a long tail (dead zone) without committing to a particular flow model.

## C. Subfields and research topics

| Subfield (from `fields.json`) | Scope | Status in literature |
|---|---|---|
| `SUB-RE-01-01` ideal reactors | Limiting models for design and comparison | Established; textbook core [CLM-RE00003] |
| `SUB-RE-01-02` RTD | Measurement and interpretation of E(t) | Established and actively applied [CLM-RE00001] [CLM-RE00006] |
| `SUB-RE-01-03` mixed/plug flow | Mixing limits and contacting patterns | Established [CLM-RE00003] |
| `SUB-RE-01-04` reactor networks | Interconnection of reactor zones | Established; design method [CLM-RE00003] |
| `SUB-RE-01-05` residence and scale effects | Scale-dependent mixing and residence phenomena | PARTIALLY DOCUMENTED; see coverage note |

Proposed topics and questions are registered in `this collection`:

- `TOP-RE-01` Nonideal flow and RTD-based reactor diagnostics — `QST-RE-01`, `QST-RE-02`.
- `TOP-RE-02` Reactor configuration selection and reactor networks — `QST-RE-03`.

An **open research question** here is whether RTD alone can uniquely distinguish dead zones from bypassing (`QST-RE-02`); an **established engineering limitation** is that a measured E(t) plus a chosen mixing model, not E(t) alone, is required to predict conversion [CLM-RE00004].

## D. Research methods

- **Tracer experimentation** (`MTH-030` reactor experimentation; `MTH-027` chromatography where tracers are analysed chromatographically): inject a conservative tracer and record the outlet C-curve; limitations are tracer adsorption, finite injection width and detection lag [CLM-RE00002].
- **RTD analysis / E-curve transformation** (`MTH-008` PCA and general signal processing where applied): converts raw tracer data into E(t); limitation is ill-conditioning when deconvolving noisy tails [CLM-RE00002].
- **Compartmental and tanks-in-series modelling** (`MTH-030`, linked to `FLD-PS-02` compartmental models): one-parameter fits to E(t); limitation is non-uniqueness of the underlying physical arrangement [CLM-RE00003].
- **Dispersion modelling** using the Peclet number (`MTH-001` CFD for higher-fidelity alternatives): represents axial mixing as an effective diffusion; limitation is breakdown in strongly segregated or recirculating flows [CLM-RE00005].
- **Model-based reactor selection and safety analysis** (`MTH-033` HAZOP where applied at plant level; `MTH-034` pinch analysis for heat integration): standard texts embed thermal-runaway safety cases in reactor-design chapters [CLM-RE00007].

## E. Technologies and engineering systems

Core technologies are the stirred tank, tubular/plug-flow reactor and packed-bed reactor, plus their nonideal variants (dead zones, bypass, recirculation). The `TEC-001` fluidized/spouted bed and `TEC-002` microreactor appear when contacting or heat-removal requirements dominate; their engineering is treated in `FLD-RE-02` and `FLD-RE-05` respectively [CLM-RE00003].

Schematic flow of an RTD diagnostic (synthesis of the cited chapter structure, not a copied figure):

```
pulse/step tracer -> inlet -> [reactor under test] -> outlet detector
      -> C(t) -> normalise -> E(t) -> compare with ideal E(t)
      -> choose mixing model -> bound or predict conversion
```

Each arrow corresponds to the operations described in the retrieved chapter [CLM-RE00002].

## F. Industrial applications

**Established commercial:** RTD is routinely used as a diagnostic and troubleshooting tool in operating chemical plants; Danckwerts explicitly framed the method for blenders, reactors and dryers [CLM-RE00001] [CLM-RE00002]. A documented high-value application is raw-material traceability in continuous pharmaceutical manufacture [CLM-RE00006], now consolidated in recent reviews of solid-dose manufacturing and of revived RTD/age-distribution theory [CLM-RE00070].

**Pilot/demonstration:** a laboratory-scale RTD diagnostic case on a four-lamp annular photochemical reactor measured a space time of 270.3 s; for the inclined reactor with axial inlet the mean residence time was 274.06 s while about 17.8% of the material left within 30.8 s, and all six tested inlet/orientation configurations showed both short-circuiting and dead zones [CLM-RE00068]. This is a documented reactor-diagnosis case, not a production-plant dataset; no quantitative plant-data case was retrieved — `no citable data in the consulted sources` for plant-scale performance.

**Laboratory:** tracer tests are standard laboratory characterization of reactor hydrodynamics [CLM-RE00002].

**Safety:** thermal-runaway case material is embedded in reactor design education, illustrating why reactor analysis cannot be separated from heat effects [CLM-RE00007].

## G. Current research and open problems

Active questions: (i) tightening conversion bounds from a given RTD when kinetics are strongly nonlinear (`QST-RE-01`); (ii) unique diagnosis of mixing defects from tracer data alone (`QST-RE-02`); (iii) reactor-network selection when selectivity, heat removal and safety conflict (`QST-RE-03`).

**Established limitations** (not open questions): a measured RTD does not by itself determine conversion [CLM-RE00004]; one-parameter models trade physical fidelity for tractability [CLM-RE00005]. **Economic/environmental/safety constraints:** documented here only at the level of the safety-case material [CLM-RE00007]; no cost or emissions figures were retrieved for this field.

## H. Recent developments and future directions

Recent work applies RTD concepts to continuous pharmaceutical manufacturing and traceability [CLM-RE00006], extending a method whose foundations date to 1953. A 2021 critical review synthesises RTD determination and use in pharmaceutical solid-dose manufacture, and a 2021 Chemical Engineering Science paper revisits RTD theory, tracer technology and age/mixing distribution functions [CLM-RE00069]. A 2023 open-access study combines literature survey, RTD function definitions, central moments and a worked photochemical-reactor diagnosis [CLM-RE00067] [CLM-RE00068]. The three time strata are: **foundations** (Danckwerts 1953; ideal-reactor theory), **recent research** (RTD in continuous pharma 2016; reviews and case study 2021-2023), **latest advances** — `no citable data in the consulted sources` for verified 2024-2026 reactor-diagnostic developments in the sources consulted for this collection.

Plausible future directions, explicitly **speculation**: coupling RTD measurements with spatially resolved imaging to make mixing-defect diagnosis unique; embedding RTD constraints in online model-predictive reactor control (`FLD-PS-03`). Neither is presented as established.

## I. Learning and literature pathway

**Foundational textbook:** Fogler, *Elements of Chemical Reaction Engineering* — chapters 13, 16-18 cover heat effects, RTD and nonideal reactors [CLM-RE00003] (SRC-RE0001; free companion chapters SRC-RE0002/SRC-RE0003).
**Foundational research:** Danckwerts (1953), the origin of quantitative RTD analysis [CLM-RE00001] (SRC-RE0004).
**Applied research:** Engisch & Muzzio (2016) on RTD for pharmaceutical traceability [CLM-RE00006] (SRC-RE0040).
**Recent reviews and case study:** Bhalode et al., *International Journal of Pharmaceutics* 610:121248 (2021), a critical review of RTD in pharmaceutical solid-dose manufacturing [CLM-RE00069] (SRC-RE0052); Rodrigues, *Chemical Engineering Science* 230:116188 (2021), *Residence time distribution (RTD) revisited* [CLM-RE00069] (SRC-RE0053); Nechita et al., *Processes* 11(12):3420 (2023), RTD functions, modelling and a photochemical-reactor case [CLM-RE00067] [CLM-RE00068] (SRC-RE0051).
**Ideal-reactor equations:** HSM University CHE-345 Lesson 4 (teaching material), mole-balance table and closed first-order forms [CLM-RE00065] [CLM-RE00066] (SRC-RE0054).
**Introductory path:** read the RTD chapter, reproduce the C-to-E transformation, then derive the CSTR and PFR forms from the general mole balance [CLM-RE00065] [CLM-RE00067]. **Advanced path:** work through maximum-mixedness and dispersion models and compare their conversion predictions for the same E(t) [CLM-RE00003].

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-TF-04` Reaction Kinetics and Catalysis Fundamentals | related_to | supplies rate laws consumed by reactor balances [CLM-RE00003] |
| `FLD-TF-01` Fluid Mechanics and Multiphase Flow | related_to | mixing and RTD originate in flow patterns [CLM-RE00004] |
| `FLD-RE-02` Heterogeneous Catalysis and Catalytic Reactors | related_to | packed-bed reactor analysis shares transport coupling [CLM-RE00003] |
| `FLD-RE-05` Microreactors and Process Intensification | related_to | alternative contacting with different residence-time distributions [CLM-RE00005] |
| `FLD-PS-02` Process Modelling and Simulation | uses_method | compartmental models [CLM-RE00003] |
| `FLD-PS-03` Process Control and Dynamics | related_to | dynamic reactor operation [CLM-RE00007] |
| `TEC-001`, `TEC-002` | employs_technology | fluidized beds, microreactors [CLM-RE00003] |
| `MTH-030`, `MTH-001` | uses_method | tracer experimentation, CFD [CLM-RE00002] [CLM-RE00005] |
| `APP-006` Pharmaceutical manufacturing | serves_application | continuous-manufacturing traceability [CLM-RE00006] |

**Claim IDs used:** CLM-RE00001, CLM-RE00002, CLM-RE00003, CLM-RE00004, CLM-RE00005, CLM-RE00006, CLM-RE00007, CLM-RE00065, CLM-RE00066, CLM-RE00067, CLM-RE00068, CLM-RE00069, CLM-RE00070.
