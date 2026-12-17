---
id: FLD-PS-04
title: Optimization and Multi-Agent Systems
domain: DOM-PS
domain_name: Process Systems, Design and Control
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 15
claim_count: 16
subfields_covered: 5
coverage_notes: "All five assigned subfields have direct verified evidence: MINLP/NLP via foundational surveys and a SIAM monograph, scheduling via an industrial review, supply/energy networks via PSE perspectives and distributed-network reviews, multi-agent coordination via an original framework paper and a 2025 review, and RL for control via three dedicated reviews. Quantitative claims are not reported because the consulted sources are methodological reviews; no numerical results were fabricated."
---

# FLD-PS-04 — Optimization and Multi-Agent Systems

## A. Overview and scope

This field studies **systematic decision-making for chemical processes and networks**: the formulation and solution of static and dynamic optimization problems, and the coordination of distributed decision-makers. Its object is the *decision problem*, not the unit operation: which structure to choose, when to produce each product, how to allocate utilities, and how autonomous agents should coordinate [CLM-PS00040], [CLM-PS00043].

The field provides algorithms to `FLD-PS-01` (superstructure synthesis), `FLD-PS-03` (the optimization inside MPC) and `FLD-EN`/`FLD-PI` applications (supply and energy networks). It receives models from `FLD-PS-02`. Its boundary with `FLD-EM-01` follows taxonomy Rule 2: using an optimizer is not AI research; developing new learning-based optimization *methods for chemical systems* belongs to `FLD-EM-01`, while applying RL to control decisions belongs here (`SUB-PS-04-05`) [CLM-PS00048].

**In scope:** nonlinear programming (NLP), mixed-integer nonlinear programming (MINLP), dynamic optimization, production scheduling, supply/energy network optimization, distributed and multi-agent coordination, and reinforcement learning for process control/optimization.

**Out of scope:** the design heuristics of `FLD-PS-01`; controller stability theory (`FLD-PS-03`); safety risk quantification (`FLD-PS-05`); general ML algorithm development (`FLD-EM-01`); economic evaluation methodology (`MTH-032` TEA).

**Why it matters:** optimization converts a model into a decision. Its difficulty is structural: combining discrete choices with nonlinear physics makes the feasible set nonconvex, so global solution at industrial scale remains an active research problem [CLM-PS00042].

## B. Scientific and engineering foundations

### B.1 Nonlinear programming and optimality

$$\min_{x} f(x) \quad \text{s.t.}\quad h(x)=0,\; g(x)\le 0$$

The Karush–Kuhn–Tucker conditions for a local optimum are:

$$\nabla f(x^*) + \sum_i \lambda_i \nabla h_i(x^*) + \sum_j \mu_j \nabla g_j(x^*) = 0,\quad \mu_j\ge 0,\quad \mu_j g_j(x^*)=0$$

**Variables:** $x$ continuous decisions, $\lambda$ equality multipliers, $\mu$ inequality multipliers. **Assumptions:** constraint qualifications (e.g., LICQ), smoothness. **Significance:** KKT conditions explain why large-scale process optimization relies on sparse Newton/SQP methods and why nonconvexity permits multiple local optima. Biegler's SIAM monograph develops these concepts specifically for chemical process applications, including differential-algebraic constraints [CLM-PS00041].

### B.2 MINLP and decomposition

$$\min_{x,y} f(x,y)\;\text{s.t.}\;h(x,y)=0,\;g(x,y)\le0,\;y\in\{0,1\}^m$$

**Mechanism:** outer approximation alternates between solving a continuous NLP with fixed integer variables and a master MILP built from linearizations; generalized Benders decomposition partitions variables and exchanges dual information. **Assumptions:** convexity in the continuous variables for convergence guarantees (often violated in practice). **Significance:** these are the algorithmic workhorses identified in Grossmann and Kravanja's surveys [CLM-PS00040], [CLM-PS00054]. The causal consequence of nonconvexity is that global optimality generally cannot be assured without additional branch-and-bound work, which is why industrial superstructures remain hard [CLM-PS00042].

### B.3 Scheduling and time representation

Scheduling decides assignment and sequencing over a horizon:

$$\min \sum_t \bigl(c^{\text{inv}}_t I_t + c^{\text{change}}_t z_t + c^{\text{late}}_t L_t\bigr)$$
$$\text{s.t. } I_t = I_{t-1} + P_t - D_t,\; \sum_{i} z_{i,t} \le 1,\; z\in\{0,1\}$$

**Variables:** $I_t$ inventory, $P_t$ production, $D_t$ demand, $z_{i,t}$ binary task assignment, $L_t$ lateness. **Assumptions:** discrete or continuous time grid, known demand and processing times. **Significance:** the choice of continuous versus discrete time representation trades model size against timing accuracy; Harjunkoski et al. conclude that current tools support plant-level scheduling but that interfaces, usability and integration block wider adoption [CLM-PS00043].

### B.4 Markov decision processes and reinforcement learning

An MDP is $(\mathcal{S},\mathcal{A},P,r,\gamma)$; the Bellman optimality equation is:

$$V^*(s)=\max_{a}\Bigl[r(s,a)+\gamma\sum_{s'}P(s'|s,a)V^*(s')\Bigr]$$

**Variables:** $s$ state, $a$ action, $P$ transition probability, $r$ reward, $\gamma$ discount factor, $V^*$ optimal value. **Assumptions:** Markov property; known or sampled transitions. **Significance:** RL replaces an explicit model-based solution with a learned policy $\pi_\theta(a|s)$. Nian, Liu and Huang explain that precomputing the policy offline removes online computation time, but that this shifts the burden to offline training with a representative simulator [CLM-PS00048]. Mowbray et al. draw the analogy to economic MPC plus real-time optimization: the policy implicitly encodes optimal set-points and inputs [CLM-PS00049].

### B.5 Distributed and multi-agent coordination

For a network of $N$ subsystems with local decisions $x_i$ and coupling constraints $\sum_i A_i x_i \le b$, distributed optimization seeks consensus:

$$x_i^{k+1} = \sum_{j\in\mathcal{N}_i} W_{ij} x_j^{k} - \alpha_k \nabla f_i(x_i^{k})$$

**Variables:** $W_{ij}$ consensus weights, $\mathcal{N}_i$ neighbours, $\alpha_k$ step size. **Assumptions:** connected communication graph, local objective knowledge. **Significance:** consensus dynamics explain why coordination is robust to individual agent failure but converges slowly on poorly connected graphs. Siirola, Hauan and Westerberg implemented an agent-based PSE framework for non-convex optimization [CLM-PS00045]; Tang and Daoutidis review distributed control and optimization of process networks [CLM-PS00046]. A 2025 review of LLM-based multi-agent systems catalogue architectures (chain, DAG, directed cyclic graph, centralized) and shows that directed cyclic graphs dominate because they allow iteration and adaptation to edge cases [CLM-PS00047].

## C. Subfields and research topics

- **SUB-PS-04-01 MINLP** — structural/continuous coupled optimization [CLM-PS00040], [CLM-PS00054].
- **SUB-PS-04-02 Scheduling** — production scheduling for process industries [CLM-PS00043].
- **SUB-PS-04-03 Supply/energy networks** — network-level optimization [CLM-PS00055], [CLM-PS00046].
- **SUB-PS-04-04 Multi-agent coordination** — agent-based frameworks [CLM-PS00045], [CLM-PS00047].
- **SUB-PS-04-05 RL for control** — policy learning for process decisions [CLM-PS00048], [CLM-PS00052], [CLM-PS00051].

Topics/questions: `TOP-PS-10` MINLP/NLP → `QST-PS-13`; `TOP-PS-11` scheduling → `QST-PS-14`; `TOP-PS-12` distributed/multi-agent → `QST-PS-15`, `QST-PS-16`; `TOP-PS-13` RL for control → `QST-PS-17`, `QST-PS-18`.

**Established vs emerging:** MINLP theory and scheduling are established [CLM-PS00040], [CLM-PS00043]; distributed control is an established research area [CLM-PS00046]; LLM-based multi-agent systems are explicitly a "young but fast-moving field" with early studies only [CLM-PS00047]; RL process control is described as embryonic for industrial deployment [CLM-PS00051]. Open questions (`QST-PS-13..18`) are unresolved; documented limitations (nonconvexity, data inefficiency, missing stability theory, simulator fidelity [CLM-PS00042], [CLM-PS00048]) are settled characterizations.

## D. Research methods

| Method (vocab ID) | Investigates | Limitation |
|---|---|---|
| NLP / SQP (`MTH` computational; see `SRC-PS0024`) | Continuous process optimization [CLM-PS00041] | Local optima in nonconvex problems |
| MINLP / outer approximation / GBD (`MTH` computational; register `MTH-054`) | Structural optimization [CLM-PS00040], [CLM-PS00054] | Convexity assumptions often violated |
| Mixed-integer dynamic optimization | Time-dependent decisions | Problem size; not separately sourced here |
| Scheduling models (continuous/discrete time) | Assignment and sequencing [CLM-PS00043] | Usability and interfacing gaps [CLM-PS00043] |
| Multi-agent / distributed algorithms | Network coordination [CLM-PS00045], [CLM-PS00046], [CLM-PS00047] | Communication and transparency constraints |
| Reinforcement learning (`MTH` data-driven; `FLD-EM-01` methods) | Control policies [CLM-PS00048], [CLM-PS00052] | Data inefficiency, no stability theory, state constraints, simulator need [CLM-PS00048] |
| Global system analysis / surrogate models (`MTH-017`) | Decision-space exploration [CLM-PS00016] | Vendor-documented; surrogate validity domain |

## E. Technologies and engineering systems

The "technologies" of this field are computational: MINLP solvers (vendor platforms list an MINLP solver and mixed-integer solver activity [CLM-PS00016]), agent frameworks (the 2025 review lists LangGraph, AutoGen and CrewAI among frameworks used in chemical-engineering MAS studies [CLM-PS00047]) and simulation environments used for RL training [CLM-PS00048]. A schematic decision hierarchy (synthesized from cited reviews):

```text
Supply/enterprise layer  -> scheduling & planning              CLM-PS00043
        |
Supervisory layer       -> real-time optimization / economic MPC  CLM-PS00049
        |
Regulatory layer        -> MPC / PID                          CLM-PS00027, CLM-PS00025
        |
Learning layer (emerging)-> RL policy trained offline in simulator CLM-PS00048
Agent layer (emerging)  -> LLM-based task decomposition       CLM-PS00047
```

## F. Industrial applications

**Established commercial:** production scheduling tools support plant-level decisions today [CLM-PS00043]; MINLP is routinely used in process design and optimization [CLM-PS00040], [CLM-PS00055]. Real-time optimization is an established layer above MPC [CLM-PS00049]. Named installations are not individually verified in the consulted sources.

**Pilot/demonstration:** RL process-control demonstrations are largely bench-scale or simulation-based [CLM-PS00051]. LLM-based multi-agent chemical-engineering workflows are early demonstrations [CLM-PS00047]. The 2019 PSE perspective discusses academic/industrial interaction but does not enumerate named plants [CLM-PS00055].

**Laboratory:** canonical studies include the non-convex optimization application of the agent-based framework [CLM-PS00045], the MADDPG benchmark on the Van de Vusse reactor [CLM-PS00042] and the industrial pumping-system example in Nian et al. [CLM-PS00048]. These are documented examples, not production deployments.

**Barriers documented:** usability/interfacing/integration for scheduling [CLM-PS00043]; nonconvexity and computational scale [CLM-PS00042]; RL safety, interpretability and DCS integration [CLM-PS00048], [CLM-PS00050], [CLM-PS00051]. No barrier is recorded as absent.

## G. Current research and open problems

- Scalable global solution of large nonconvex MINLPs with DAE constraints (`QST-PS-13`) [CLM-PS00041], [CLM-PS00045].
- Making scheduling models industrially interoperable (`QST-PS-14`) [CLM-PS00043].
- Coordination and conflict resolution in distributed process networks (`QST-PS-15`) [CLM-PS00046].
- Transparency and safety of LLM-based multi-agent workflows (`QST-PS-16`) [CLM-PS00047].
- Constraint guarantees and stability for RL control (`QST-PS-17`) [CLM-PS00048], [CLM-PS00050].
- Safe sim-to-real transfer without unsafe exploration (`QST-PS-18`) [CLM-PS00040], [CLM-PS00051], [CLM-PS00052].

## H. Recent developments and future directions

The last decade has seen three clear developments. First, new NLP paradigms for process optimization continue to be proposed [CLM-PS00044]. Second, RL has moved from tutorial curiosity to dedicated reviews across continuous and batch control [CLM-PS00048], [CLM-PS00052], [CLM-PS00040], with actor–critic comparative studies and guidelines for reward design [CLM-PS00051]. Third, multi-agent systems have expanded from classical agent frameworks [CLM-PS00045], [CLM-PS00046] to LLM-based orchestration of chemical-engineering workflows, with early applications to process improvement, P&ID generation and operational decision-making [CLM-PS00047].

**Speculation (labelled):** one-layer RL real-time optimization could eventually replace the RTO/MPC hierarchy for some units, but the retrieved review describes it as a benchmark hypothesis, not an industrial reality [CLM-PS00051]. Hybrid physics/data RL and safe-RL constraint handling are promising but unresolved [CLM-PS00050].

## I. Learning and literature pathway

**Foundations:** Biegler (2010), *Nonlinear Programming* [CLM-PS00041]; Grossmann and Kravanja (1995, 1997) MINLP surveys [CLM-PS00040], [CLM-PS00054]. **Optimization perspectives:** Biegler (2017) [CLM-PS00044]; Grossmann and Harjunkoski (2019) [CLM-PS00055]. **Scheduling:** Harjunkoski et al. (2014) [CLM-PS00043]. **Multi-agent:** Siirola, Hauan and Westerberg (2003) original framework [CLM-PS00045]; Tang and Daoutidis (2018) distributed review [CLM-PS00046]; Rupprecht et al. (2025) LLM-MAS review [CLM-PS00047]. **RL:** Nian, Liu and Huang (2020) [CLM-PS00048]; Yoo et al. (2021) [CLM-PS00052]; Faria et al. (2022) [CLM-PS00051]. **Data-science context:** Mowbray et al. (2022) [CLM-PS00024], [CLM-PS00049]. All metadata is in `Data/registry/sources_PS.json`.

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-PS-01` Process Synthesis and Design | uses_method (MINLP superstructure) | [CLM-PS00006], [CLM-PS00040] |
| `FLD-PS-03` Process Control and Dynamics | related_to (MPC optimization; RL control) | [CLM-PS00027], [CLM-PS00048] |
| `FLD-PS-02` Process Modelling and Simulation | uses_method (models for optimization) | [CLM-PS00041], [CLM-PS00016] |
| `FLD-EM-01` AI-Driven Chemical Engineering | related_to (RL/ML methods developed there) | [CLM-PS00048], [CLM-PS00047] |
| `FLD-EN-02`, `FLD-EN-03` | serves_application (energy-system optimization) | [CLM-PS00055] |
| `MTH-017` surrogate models; `TEC-014` digital-twin platform | uses_method; employs_technology | [CLM-PS00016] |

**Claim IDs used:** CLM-PS00006, CLM-PS00016, CLM-PS00024, CLM-PS00025, CLM-PS00027, CLM-PS00040, CLM-PS00041, CLM-PS00042, CLM-PS00043, CLM-PS00044, CLM-PS00045, CLM-PS00046, CLM-PS00047, CLM-PS00048, CLM-PS00049, CLM-PS00050, CLM-PS00051, CLM-PS00052, CLM-PS00054, CLM-PS00055.

*Note: claim_count in front matter counts claims whose `target_id` is FLD-PS-04 (16); additional markers above are cross-field references.*
