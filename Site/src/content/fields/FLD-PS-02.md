---
id: FLD-PS-02
title: Process Modelling and Simulation
domain: DOM-PS
domain_name: Process Systems, Design and Control
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 13
claim_count: 20
subfields_covered: 4
coverage_notes: "All four subfields are now evidenced: a 2019 critical review and a 2023 CFD-zoning paper close the compartmental-model gap [CLM-PS00097][CLM-PS00098], and a 2025 digital-twin review supplies recent currency [CLM-PS00099]. Architecture/capability statements still derive partly from vendor documentation and remain labelled INDUSTRY_CLAIMED; no independently benchmarked digital-twin pilot, no named COGNITWIN-type installation and no TRL assignment were retrieved. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-PS-02 — Process Modelling and Simulation

## A. Overview and scope

Process modelling and simulation studies the **construction and solution of mathematical representations of chemical processes**. Where `FLD-PS-01` decides the flowsheet, this field builds the equations that describe it and the numerical strategies that solve them. Its object of study is the model itself: its structure (differential, algebraic, compartmental), its solution architecture (sequential-modular or equation-oriented), its validity domain and its updating under plant data [CLM-PS00013], [CLM-PS00014].

The field spans three strata: steady-state simulation for design screening, dynamic simulation for operability and control studies (`FLD-PS-03`), and the emerging class of **digital twins** — adaptive simulation environments connected bidirectionally to a physical plant [CLM-PS00017]. It is the computational substrate used by optimization (`FLD-PS-04`), monitoring (`FLD-PS-07`) and safety analysis (`FLD-PS-05`).

**In scope:** model formulation, flowsheet decomposition and tearing, sequential-modular and equation-oriented solution, dynamic and compartmental/reduced-order models, parameter estimation and validation, hybrid first-principles/data-driven models, and digital twins.

**Out of scope:** the physical transport/kinetic correlations themselves (`DOM-TF`, `DOM-RE`); control algorithms (`FLD-PS-03`); optimization algorithms (`FLD-PS-04`); method-development research whose object is the ML algorithm rather than the process (`FLD-EM-01`), per taxonomy Rule 2.

**Why it matters:** models mediate nearly every downstream decision. Because physical knowledge is always incomplete, a simulation is an approximation whose error must be understood and bounded before it is trusted for design or operation [CLM-PS00020], [CLM-PS00021].

## B. Scientific and engineering foundations

### B.1 The general process model (DAE system)

A dynamic process model couples differential balances to algebraic constraints:

$$\dot x = f(x,u,d,p), \qquad 0 = g(x,y,u,d,p), \qquad z = h(x,y,u)$$

**Variables:** $x \in \mathbb{R}^{n_x}$ differential states (holdups, temperatures), $y \in \mathbb{R}^{n_y}$ algebraic variables (phase equilibria, flows), $u$ inputs, $d$ disturbances, $p$ parameters, $z$ measured outputs. **Assumptions:** lumped parameters unless a distributed model is explicitly used; index-1 DAE so that the algebraic variables can be solved once $x$ is known. **Significance:** this is the canonical form that both equation-oriented simulators and MPC controllers consume; it makes explicit why a model must be *validated* — all unmeasured state trajectories depend on $p$ [CLM-PS00030].

### B.2 Flowsheet decomposition and tearing

Large flowsheets are solved by partitioning units into blocks and tearing recycle streams. Let the flowsheet be a directed graph with units as nodes and streams as edges; a tear set $T$ is a subset of recycle streams such that removing $T$ makes the graph acyclic. The residual is:

$$R(x_T) = x_T - \Phi(x_T), \qquad x_T^{k+1} = \Phi(x_T^k)$$

where $\Phi$ is the composition of unit models around the loop and $x_T$ are tear-stream variables. **Assumptions:** a convergent fixed-point iteration (or an accelerator such as Wegstein/Broyden). **Significance:** Sargent and Westerberg's 1964 algorithm minimized the *number* of tear variables, but subsequent analysis showed that a larger tear set with better-conditioned variables can converge faster — the quality of the tear matters as much as its cardinality [CLM-PS00022]. This is a causal explanation of why modern flowsheeters allow user-selected tear streams rather than purely minimal sets.

### B.3 Sequential-modular versus equation-oriented

In **sequential-modular** simulation each unit model is solved independently in a prescribed order, with recycle iteration at the flowsheet level. In **equation-oriented** simulation all unit equations and connection equations are assembled into one large system solved simultaneously by Newton-type methods [CLM-PS00014]:

$$F(X) = 0,\quad X = [x^{(1)},\ldots,x^{(N)}, \text{stream vars}], \qquad J = \partial F/\partial X \ \text{(sparse)}$$

**Variables:** $X$ all model variables, $J$ the sparse Jacobian. **Assumptions:** consistent initialization and a nonsingular Jacobian. **Significance:** the sequential approach is robust because each unit is locally well-posed, but recycle convergence can be slow; the equation-oriented approach handles large coupled systems and optimization more efficiently but demands good initial guesses [CLM-PS00015]. Vendor documentation states modern platforms implement the equation-oriented approach with simultaneous steady-state and dynamic simulation, optimization and model validation [CLM-PS00016].

### B.4 Model validation and parameter estimation

Given measured outputs $z^{\text{meas}}_i$ and model predictions $z_i(p)$, parameters are estimated by minimizing a weighted residual:

$$\min_p \sum_i w_i \bigl(z^{\text{meas}}_i - z_i(p)\bigr)^2, \qquad w_i = 1/\sigma_i^2$$

**Variables:** $p$ parameter vector, $\sigma_i$ measurement standard deviation, $w_i$ weights. **Assumptions:** independent Gaussian measurement errors, a structurally identifiable parameter set. **Significance:** validation against laboratory, pilot or operating data is what converts a generic model into a plant-specific one; without it, optimization drives a model toward an optimum that the real plant will not attain [CLM-PS00021]. Note the causal caveat: a zero training residual does **not** imply a representative model when data lack variability — the point demonstrated explicitly in the RL-control literature [CLM-PS00048].

### B.5 Hybrid models and digital twins

A hybrid model adds a learned correction to a mechanistic core:

$$\dot x = f_{\text{phys}}(x,u,p) + \mathcal{N}_\theta(x,u)$$

where $\mathcal{N}_\theta$ is a data-driven term with parameters $\theta$. **Assumptions:** the learned correction is bounded and active only within the training domain. **Significance:** hybrid models are motivated by incomplete physics [CLM-PS00023]. A digital twin extends this to a life-cycle construct: the product, process and resource models are continuously aligned with the real plant [CLM-PS00017]. Crucially, correlation is not causation — an engineer must decide whether a learned pattern (e.g., a signal preceding pump failure) is usable for prediction [CLM-PS00019].

## C. Subfields and research topics

- **SUB-PS-02-01 Equation-oriented / sequential** — the two architectures above [CLM-PS00014], [CLM-PS00015].
- **SUB-PS-02-02 Compartmental models** — reduced-order representations that aggregate a distributed system into a small number of well-mixed zones. Dedicated evidence is now registered: a critical review of compartmental modelling in chemical engineering [CLM-PS00097] and a generalized CFD-based zoning framework [CLM-PS00098]. The specific validity limit — behaviour outside the flow pattern used to define the zones — is an open question (`QST-PS-31`).
- **SUB-PS-02-03 Digital twins** — life-cycle adaptive twin [CLM-PS00017], [CLM-PS00018], [CLM-PS00019].
- **SUB-PS-02-04 Model validation** — parameter estimation and credibility [CLM-PS00021], [CLM-PS00020].

Topics/questions: `TOP-PS-04` equation-oriented vs sequential → `QST-PS-05`; `TOP-PS-05` digital twins → `QST-PS-06`, `QST-PS-07`; `TOP-PS-06` validation and hybrid models → `QST-PS-08`; `TOP-PS-24` reduced-order and compartmental models → `QST-PS-31` [CLM-PS00097], [CLM-PS00098].

**Established vs emerging:** decomposition/tearing is established (1964) [CLM-PS00013]; compartmental reduction is an established modelling family with recent CFD-derived refinements [CLM-PS00097], [CLM-PS00098]; equation-oriented commercial tools are established but vendor-documented [CLM-PS00016]; digital twins are emerging — a systematic review found only 10 of 79 analysed papers addressed the process industry [CLM-PS00018], while a 2025 review confirms continued growth of the topic [CLM-PS00099]. Open question `QST-PS-06` (what update mechanism keeps a twin accurate) is distinct from the known limitation that statistical learning yields correlation not causation [CLM-PS00019].

## D. Research methods

| Method (vocab ID) | Investigates | Limitation |
|---|---|---|
| Flowsheet decomposition / tearing (`MTH-052` computational) | Recycle convergence and computational ordering [CLM-PS00004], [CLM-PS00022] | Minimal tear sets need not converge fastest |
| Equation-oriented solution (`MTH` computational; cross-link `FLD-PS-04`) | Simultaneous solution and optimization [CLM-PS00014], [CLM-PS00016] | Sensitive to initialization; INDUSTRY_CLAIMED capability statements |
| Dynamic simulation / DAE integration (`MTH` computational) | Transient behaviour for control and safety [CLM-PS00030] | Stiffness and model-error accumulation |
| Parameter estimation / model validation (`MTH` analytical) | Plant-specific calibration [CLM-PS00021] | Identifiability and data-coverage limits [CLM-PS00048] |
| Surrogate models (`MTH-017`) | Cheap approximations for repeated evaluation [CLM-PS00023] | Valid only in sampled domain |
| Digital-twin framework (`TEC-014` platform) | Continuous plant-model alignment [CLM-PS00017] | Organisational/data-quality barriers dominate implementation [CLM-PS00018] |

## E. Technologies and engineering systems

`TEC-014` digital-twin platform is the central engineered artefact. Vendor documentation describes a platform with standard model libraries (reactors, distillation, heat exchange, adsorption), custom-model development, global system analysis, an MINLP solver, a cyclic-steady-state solver for periodic processes and an extended-Kalman-filter state-estimation activity [CLM-PS00016]. A schematic of the twin loop (synthesized from cited sources):

```text
Physical plant --measurements--> Product/Process/Resource models   CLM-PS00017
        ^                              |
        |-- setpoints/actions----------|-- simulation + validation + optimization
        |                              |                          CLM-PS00016
        <---bidirectional alignment----+-- data-driven correction  CLM-PS00023
```

The conceptual distinction between *digital model*, *digital shadow* and *digital twin* rests on whether data flow is manual, one-way or bidirectional; the consulted review emphasizes automated continuous alignment as the decisive feature [CLM-PS00017].

## F. Industrial applications

**Established commercial:** equation-oriented simulation platforms are sold and used across chemical, oil-and-gas, pharmaceutical and refining sectors; the platform vendor lists these sectors explicitly [CLM-PS00016] — **INDUSTRY_CLAIMED**, not independently audited. Steady-state flowsheet simulators have been industrial tools since the 1960s–1970s lineage beginning with SPEED-UP [CLM-PS00005].

**Pilot/demonstration:** digital twins in the process industry are largely at pilot or partial-implementation stage; the systematic review found scant research and significant implementation barriers [CLM-PS00018], and a 2025 review treats data integration and real-time analytics as framework components without assigning a maturity level [CLM-PS00099]. COGNITWIN-type industrial pilots combining physics-based and data-based models are described in the literature but are not among the batch's fully verified sources — noted here as a gap rather than cited; `no citable data in the consulted sources` for a named, independently verified installation or TRL.

**Laboratory:** benchmark simulations (e.g., the Tennessee Eastman process, `FLD-PS-03`) are the standard testbed for dynamic model and state-estimation studies [CLM-PS00033].

**Barriers documented:** system integration, data security, data quality and organizational factors are causally linked in the digital-twin implementation review — environmental factors affect organizational factors, which affect integration/security/data quality, which in turn affect twin development and performance [CLM-PS00018]. No barrier is recorded as "none".

## G. Current research and open problems

- What model structures and update mechanisms keep a twin accurate as equipment ages and feeds change (`QST-PS-06`) [CLM-PS00017], [CLM-PS00018].
- Which barriers most limit implementation (`QST-PS-07`) — data quality and integration are documented candidates [CLM-PS00018].
- How to avoid misleading hybrid correlations when data do not span the operating region (`QST-PS-08`) [CLM-PS00024], [CLM-PS00048].
- Reliable initialization and solution of very large equation-oriented systems [CLM-PS00015].
- Known limitation (settled): mechanistic models are approximate because physical knowledge is incomplete [CLM-PS00020].

## H. Recent developments and future directions

Digital twins are the dominant recent development (2019–2025): a framework review proposes automated generation and updating of process twins for estimation and control, and concludes that manual model generation is feasible while guided/automated approaches still require substantial research [CLM-PS00019]. The life-cycle structuring of twins into product/process/resource models appeared in 2021 [CLM-PS00020]. Industrial data-science reviews (2022) place simulation and ML side by side and stress that process knowledge remains essential to avoid spurious correlations [CLM-PS00024]. Vendor platforms now advertise hybrid data-driven models inside first-principles flowsheets [CLM-PS00016]. A 2025 peer-reviewed review confirms digital-twin activity specifically in the chemical process industry and identifies data integration, hybrid modelling and real-time analytics as its framework components [CLM-PS00099]; in parallel, compartmental reduction has gained a generalized CFD-based zoning route [CLM-PS00098].

**Speculation (labelled):** fully automated, self-updating plant twins are a plausible direction but the retrieved review explicitly states the required research is not yet complete [CLM-PS00019]; this is not presented as established.

## I. Learning and literature pathway

**Foundational/historical:** Sargent and Westerberg (1964) SPEED-UP [CLM-PS00013] and Qian, Liu and Li (2019) retrospective explaining decomposition [CLM-PS00022]. **Reviews:** Grossmann and Harjunkoski (2019) on the place of simulation in PSE [CLM-PS00005]; Bamberg et al. (2021) on the digital twin [CLM-PS00017]; Pal et al. (2025) on digital twins in the chemical process industry [CLM-PS00099]. **Compartmental/reduced-order:** Jourdan et al. (2019) critical review [CLM-PS00097] and Liu & Wilhite (2023) CFD-based zoning framework [CLM-PS00098]. **Architecture/practice:** Perno, Hvam and Haug (2021) systematic review of implementation enablers and barriers [CLM-PS00018]; vendor documentation for equation-oriented platforms [CLM-PS00016] — read as vendor claims. **Advanced:** Rawlings and Mayne (2009) for the DAE/model context in which simulation feeds MPC and state estimation [CLM-PS00030]; Mowbray et al. (2022) for ML–process interaction [CLM-PS00024]. Metadata for all entries is in `the collection's source records`.

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-PS-01` Process Synthesis and Design | related_to; provides verified flowsheets | [CLM-PS00005], [CLM-PS00013] |
| `FLD-PS-03` Process Control and Dynamics | related_to; supplies dynamic models | [CLM-PS00030], [CLM-PS00033] |
| `FLD-PS-04` Optimization and Multi-Agent Systems | uses_method (equation-oriented optimization) | [CLM-PS00014], [CLM-PS00016] |
| `FLD-PS-07` Monitoring, Soft Sensing, Fault Diagnosis | related_to; inferential models share estimation basis | [CLM-PS00016], [CLM-PS00023] |
| `TEC-014` digital-twin platform; `MTH-017` surrogate models | employs_technology; uses_method | [CLM-PS00017], [CLM-PS00023] |
| `FLD-EM-01` AI-Driven Chemical Engineering | related_to (method developed elsewhere, used here) | [CLM-PS00024] |

**Claim IDs used:** CLM-PS00004, CLM-PS00005, CLM-PS00013, CLM-PS00014, CLM-PS00015, CLM-PS00016, CLM-PS00017, CLM-PS00018, CLM-PS00019, CLM-PS00020, CLM-PS00021, CLM-PS00022, CLM-PS00023, CLM-PS00024, CLM-PS00030, CLM-PS00033, CLM-PS00048, CLM-PS00097, CLM-PS00098, CLM-PS00099.

*Note: claim_count in front matter counts claims whose `target_id` is FLD-PS-02 (15); additional markers above are cross-field references.*
