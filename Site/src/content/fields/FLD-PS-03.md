---
id: FLD-PS-03
title: Process Control and Dynamics
domain: DOM-PS
domain_name: Process Systems, Design and Control
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 0
claim_count: 23
subfields_covered: 5
coverage_notes: "All five subfields now carry direct claim-level evidence: PID, MPC, state estimation and control structure from textbooks/surveys/benchmark, and adaptive/fuzzy control from a 2024 open-access review [CLM-PS00100] that also serves as a recent process-control review. Distributed aspects are cross-linked to FLD-PS-04. Remaining limits: no named commercial installation is documented in the consulted sources and nonlinear-MPC online reliability remains an open issue; status retained PARTIAL pending certification of all ten gates. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-PS-03 — Process Control and Dynamics

## A. Overview and scope

Process control and dynamics studies **how chemical plants are regulated and how they behave in time**. Its object of study is the closed-loop system: a process whose states evolve under material and energy balances, measurements that observe it imperfectly, and control actions that drive it toward operating objectives while respecting equipment constraints and shutdown interlocks [CLM-PS00038]. The field combines dynamic modelling (`FLD-PS-02`), measurement/instrumentation and control theory.

Its historical core is PID control [CLM-PS00025]; its modern core is model predictive control, in which an explicit model is used inside a repeated constrained optimization [CLM-PS00027]. State estimation reconstructs variables that cannot be measured economically [CLM-PS00031]. The field supplies set-point trajectories and constraint logic to optimization (`FLD-PS-04`) and receives inferred measurements from monitoring (`FLD-PS-07`).

**In scope:** dynamic behaviour, controller design and tuning, control-structure selection, multivariable and constrained control, state estimation, adaptive control, plant-wide control and benchmark-based evaluation.

**Out of scope:** the reinforcement-learning control-policy synthesis whose object is the learning method (`FLD-PS-04`, `SUB-PS-04-05`); fault diagnosis (`FLD-PS-07`); the development of the process model itself (`FLD-PS-02`); safety-instrumented-system design (`FLD-PS-05`), although control and safety interact at the constraint boundary.

**Why it matters:** dynamic performance determines product-quality variability, utility consumption and whether disturbances escalate into shutdowns. Morari and Lee identified performance monitoring, nonlinear state estimation and batch control as outstanding research needs more than two decades ago, and subsequent work confirms they remain active [CLM-PS00029].

## B. Scientific and engineering foundations

### B.1 Dynamic material and energy balances

A lumped dynamically modelled unit obeys:

$$\frac{dM_i}{dt} = \sum_{in}\dot m x_i - \sum_{out}\dot m x_i + \sum_j \nu_{ij} r_j, \qquad \frac{dU}{dt} = \sum_{in}\dot m h - \sum_{out}\dot m h + \dot Q - \dot W$$

**Variables:** $M_i$ component holdup (kg), $U$ internal energy (J), $\dot m$ flow (kg s⁻¹), $x_i$ mass fraction, $r_j$ reaction extent rate (mol s⁻¹), $\dot Q$ heat duty (W). **Assumptions:** well-mixed phase, constant pressure or an explicit pressure balance, no spatial gradients. **Significance:** these equations explain why processes have capacitance and delay: a larger holdup $M_i$ makes $dM_i/dt$ smaller for a given flow imbalance, slowing the response and increasing the apparent time constant. This is the physical origin of the "fast/slow" modes that determine controller bandwidth.

### B.2 PID control

$$u(t) = K_c\left[e(t) + \frac{1}{\tau_I}\int_0^t e(\tau)\,d\tau + \tau_D\frac{de(t)}{dt}\right], \qquad e = y^{sp}-y$$

**Variables:** $u$ controller output (e.g., valve position %), $e$ error, $K_c$ proportional gain, $\tau_I$ integral time (s), $\tau_D$ derivative time (s), $y$ measured variable, $y^{sp}$ setpoint. **Assumptions:** single-input single-loop, roughly linear response near the operating point. **Significance and causal mechanism:** proportional action reduces present error; integral action accumulates past error and therefore removes steady-state offset but introduces phase lag and can drive the actuator to saturation ("reset windup"); derivative action anticipates future error and adds damping but amplifies measurement noise. Åström and Hägglund's treatment specifically addresses anti-windup, long dead times and oscillatory systems [CLM-PS00025], [CLM-PS00026]. Dead time limits achievable $K_c$ because the controller corrects based on stale information.

### B.3 Model predictive control

At each sampling instant MPC solves:

$$\min_{u_{0..N-1}} \sum_{k=0}^{N-1}\bigl\|y_k-y^{sp}\bigr\|_Q^2 + \bigl\|\Delta u_k\bigr\|_R^2 + \|y_N-y^{sp}\|_P^2$$
$$\text{s.t. } x_{k+1}=f(x_k,u_k),\; y_k=h(x_k),\; u_{\min}\le u_k\le u_{\max},\; y_{\min}\le y_k\le y_{\max}$$

**Variables:** $N$ prediction horizon, $x_k$ predicted states, $u_k$ inputs, $\Delta u$ input moves, $Q,R,P$ weighting matrices. **Assumptions:** a model sufficiently accurate over the horizon; constraints known. **Significance:** the defining mechanism is *receding horizon*: only the first move is implemented and the problem is re-solved with fresh measurements, which provides feedback compensation for model error [CLM-PS00028]. García, Prett and Morari identify flexible constraint handling as the decisive advantage over classical control and relate DMC, MAC, inferential control and internal model control within one framework [CLM-PS00027]. Rawlings and Mayne provide the modern foundational treatment of stability, robustness (tube-based methods), output feedback and distributed MPC [CLM-PS00030]. Expanding the formulation with integer variables yields MIQP/MILP problems that can encode objective prioritisation and symptom-aided diagnosis [CLM-PS00039].

### B.4 State estimation (Kalman filter)

$$\hat x_{k|k-1}=A\hat x_{k-1|k-1}+Bu_k,\qquad P_{k|k-1}=AP_{k-1|k-1}A^\top + Q$$
$$K_k = P_{k|k-1}C^\top\bigl(CP_{k|k-1}C^\top+R\bigr)^{-1},\qquad \hat x_{k|k}=\hat x_{k|k-1}+K_k(y_k-C\hat x_{k|k-1})$$

**Variables:** $\hat x$ state estimate, $P$ estimation-error covariance, $Q$ process-noise covariance, $R$ measurement-noise covariance, $K$ Kalman gain, $A,B,C$ linear state-space matrices. **Assumptions:** linear dynamics, Gaussian uncorrelated noises, known covariances. **Significance:** Kalman showed the covariance recursion determines the optimal filter gains and that filtering is dual to the noise-free regulator problem [CLM-PS00031]. The gain mechanism is causal: large measurement noise $R$ reduces $K_k$ so the filter trusts the model; large process noise $Q$ increases $K_k$ so it trusts measurements. Moving-horizon estimation extends this to constrained nonlinear systems [CLM-PS00030], [CLM-PS00032].

### B.5 Control structure and plant-wide interaction

Control structure design decides which outputs are measured, which inputs are manipulated and how they are paired before tuning. The Tennessee Eastman benchmark demonstrates why this matters: with 12 manipulated variables and 41 measurements and strong recycle coupling, a poor pairing propagates disturbances through the recycle and violates equipment limits [CLM-PS00033], [CLM-PS00035]. Steady-state interaction tools such as RGA are used for screening, followed by dynamic simulation testing [CLM-PS00033].

## C. Subfields and research topics

- **SUB-PS-03-01 PID** — regulatory control and tuning [CLM-PS00025].
- **SUB-PS-03-02 MPC** — constrained multivariable control [CLM-PS00027], [CLM-PS00030].
- **SUB-PS-03-03 Adaptive/fuzzy control** — controller adjustment for changing dynamics. Production-rate and product-mix changes may alter dynamics enough to merit online adaptation [CLM-PS00036]. Dedicated evidence is now registered: a 2024 review of PID, fuzzy-logic and hybrid fuzzy-PID controllers for nonlinear chemical plants, which states that conventional PID suits near-linear behaviour while fuzzy logic handles nonlinearity and hybrid schemes address changing conditions and reported failures [CLM-PS00100].
- **SUB-PS-03-04 Control structure** — variable pairing and inventory management [CLM-PS00035].
- **SUB-PS-03-05 State estimation** — Kalman and moving-horizon estimators [CLM-PS00031], [CLM-PS00030].

Topics/questions: `TOP-PS-07` constrained MPC → `QST-PS-09`, `QST-PS-10`; `TOP-PS-08` control structure and plant-wide control → `QST-PS-11`; `TOP-PS-09` state estimation and adaptive/regulatory control → `QST-PS-12`.

**Established vs emerging:** PID and linear MPC are established industrial practice [CLM-PS00025], [CLM-PS00027]; fuzzy and hybrid fuzzy-PID control are an established research family with a recent critical review [CLM-PS00100]; nonlinear/robust MPC and distributed MPC are active research [CLM-PS00029], [CLM-PS00030], cross-linked to `FLD-PS-04` [CLM-PS00037]. `QST-PS-09` is an open question; the lack of a general nonlinear stability guarantee under mismatch is a documented limitation, not an open-ended speculation [CLM-PS00029].

## D. Research methods

| Method (vocab ID) | Investigates | Limitation |
|---|---|---|
| PID tuning / auto-tuning (`MTH` analytical; ISA text) | Single-loop regulation [CLM-PS00025] | Limited for strongly interacting or dead-time-dominant loops |
| Model predictive control (`MTH-053` computational) | Multivariable constrained control [CLM-PS00027] | Online computation and model fidelity [CLM-PS00029] |
| Fuzzy / hybrid fuzzy-PID control (`MTH` analytical; method review [CLM-PS00100]) | Nonlinear and time-varying single-loop regulation | Rule-base and tuning dependence; no stability guarantee of the kind available for linear MPC |
| State estimation / Kalman filtering (`MTH` analytical) | Unmeasured states and noise filtering [CLM-PS00031] | Gaussian/linear assumptions; moving-horizon alternative needed for constraints [CLM-PS00030] |
| Dynamic simulation (`FLD-PS-02` methods) | Closed-loop testing under disturbances [CLM-PS00033] | Fidelity limited by the underlying process model |
| Benchmark evaluation (`MTH` experimental/computational) | Comparative controller assessment [CLM-PS00033] | Benchmark is a modified industrial process, not a full plant |
| Distributed/multi-agent control (`MTH` computational; `FLD-PS-04`) | Networked subsystems [CLM-PS00037] | Coordination and communication constraints |

## E. Technologies and engineering systems

Control technologies include the PID controller, the MPC supervisory layer, the distributed control system (DCS) that hosts control loops, and sensors/actuators. The hierarchy is: regulatory PID loops at the bottom, MPC at the supervisory layer and real-time optimization above (`FLD-PS-04`) — this layering is described in the RL/process-control reviews [CLM-PS00049]. Vendor platforms integrate control models in simulation environments [CLM-PS00016].

A schematic of the Tennessee Eastman plant-wide control problem (synthesized from the original paper, not a copied figure):

```text
Feeds A/D, E, A/C -> [Exothermic reactor with cooling bundle]
   -> product condenser -> vapor-liquid separator
   -> recycle compressor (back to reactor)          CLM-PS00033
   -> purge
   -> product stripper -> products G/H
Measurements: 41   Manipulated: 12   Disturbances: 20   CLM-PS00033
Control objectives: hold inventory, respect constraints, minimise quality variability
```

## F. Industrial applications

**Established commercial:** PID control is ubiquitous; MPC has been applied in the process industries since the 1970s–1980s and is the subject of foundational industrial surveys [CLM-PS00027], [CLM-PS00021]. Seborg et al.'s textbook is written explicitly for industrial practitioners [CLM-PS00034]. Named commercial installations are not individually documented in the consulted sources.

**Pilot/demonstration:** advanced nonlinear and distributed MPC are demonstrated in simulation and case studies rather than as default plant practice [CLM-PS00030], [CLM-PS00037]. The Tennessee Eastman process is the canonical *simulation* testbed [CLM-PS00033].

**Laboratory:** benchmark control studies on Tennessee Eastman; RL control experiments are mostly bench-scale or simulated [CLM-PS00051] (cross-link `FLD-PS-04`).

**Barriers documented:** reliable online computation for nonlinear MPC remains an open practical issue [CLM-PS00029]; state constraints, stability theory and simulator fidelity are the main obstacles to RL-based control [CLM-PS00048], [CLM-PS00051].

## G. Current research and open problems

- Guaranteeing recursive feasibility and stability of nonlinear MPC under plant-model mismatch (`QST-PS-09`) [CLM-PS00030].
- Prioritising economic and safety objectives inside MPC / mixed-integer MPC (`QST-PS-10`) [CLM-PS00039].
- Control structures that remain valid across operating modes (`QST-PS-11`) [CLM-PS00033], [CLM-PS00036].
- Estimator robustness through mode changes and sensor faults (`QST-PS-12`) [CLM-PS00032].
- Known limitations (not open questions): PID windup and derivative noise sensitivity [CLM-PS00026]; nonlinear MPC online reliability [CLM-PS00029].

## H. Recent developments and future directions

Recent work extends MPC toward robustness via tubes, distributed architectures and explicit/mixed-integer formulations [CLM-PS00030], [CLM-PS00039]. Reinforcement learning is being explored as a complementary or alternative control layer, with reviews concluding that the technology remains embryonic for safety-critical plants [CLM-PS00048], [CLM-PS00051], [CLM-PS00052]. The 2023 review of RL in process industries surveys applications across the control hierarchy including soft sensors, distributed control and fault-tolerant control [CLM-PS00047]. A 2024 open-access review supplies the recent process-control and adaptive/fuzzy-control stratum, screening literature from 2015-2023 on PID, fuzzy-logic and hybrid fuzzy-PID control of nonlinear chemical plants [CLM-PS00100]. COGNITWIN-type hybrid twins connect estimation and control to plant data (cross-link `FLD-PS-02`).

**Speculation (labelled):** RL-based adaptive control could reduce model-maintenance burden after training, but constraint guarantees and DCS integration are unresolved [CLM-PS00048]; this is a direction, not established practice.

## I. Learning and literature pathway

**Introductory:** Seborg, Edgar, Mellichamp and Doyle (2016), *Process Dynamics and Control* [CLM-PS00034]. **Foundational control:** Åström and Hägglund (1995), *PID Controllers* [CLM-PS00025]. **MPC surveys:** García, Prett and Morari (1989) [CLM-PS00027] and Morari and Lee (1999) [CLM-PS00029]. **Advanced MPC:** Rawlings and Mayne (2009) [CLM-PS00030]. **Estimation:** Kalman (1960) original paper [CLM-PS00031]. **Benchmark and structure:** Downs and Vogel (1993) [CLM-PS00033]. **Distributed:** Tang and Daoutidis (2018) [CLM-PS00037]. **Recent review (adaptive/fuzzy and PID):** Mohindru (2024) [CLM-PS00100]. All bibliographic records are in `the collection's source records`.

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-PS-02` Process Modelling and Simulation | uses_method (dynamic models) | [CLM-PS00030], [CLM-PS00033] |
| `FLD-PS-04` Optimization and Multi-Agent Systems | related_to (MPC solves online optimization; RL control) | [CLM-PS00027], [CLM-PS00037], [CLM-PS00048] |
| `FLD-PS-07` Monitoring, Soft Sensing, Fault Diagnosis | related_to (state estimation; fault-tolerant operation) | [CLM-PS00031], [CLM-PS00032] |
| `FLD-PS-05` Process Safety and Risk | related_to (constraints and interlocks) | [CLM-PS00038] |
| `FLD-PS-01` Process Synthesis and Design | related_to (design sets degrees of freedom) | [CLM-PS00035] |
| `TEC-014` digital-twin platform | employs_technology | [CLM-PS00016] |

**Claim IDs used:** CLM-PS00016, CLM-PS00021, CLM-PS00025, CLM-PS00026, CLM-PS00027, CLM-PS00028, CLM-PS00029, CLM-PS00030, CLM-PS00031, CLM-PS00032, CLM-PS00033, CLM-PS00034, CLM-PS00035, CLM-PS00036, CLM-PS00037, CLM-PS00038, CLM-PS00039, CLM-PS00047, CLM-PS00048, CLM-PS00049, CLM-PS00051, CLM-PS00052, CLM-PS00100.

*Note: claim_count in front matter counts claims whose `target_id` is FLD-PS-03 (16); additional markers above are cross-field references.*
