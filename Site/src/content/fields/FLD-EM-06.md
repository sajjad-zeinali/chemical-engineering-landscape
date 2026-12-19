---
id: FLD-EM-06
title: Autonomous Laboratories and Digital Twins
domain: DOM-EM
domain_name: Emerging and Interdisciplinary Frontiers
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 11
subfields_covered: 4
coverage_notes: "All four assigned subfields covered from seven verified sources, including a 2024 Chemical Reviews survey, a 2025 original autonomous-laboratory report and a 2024 chemical digital-twin review. No TRL or deployment-count data were found in the consulted sources; maturity is deliberately unassigned. Membership does not imply greater importance than established process-control fields."
---

# FLD-EM-06 — Autonomous Laboratories and Digital Twins

## A. Overview and scope

This field studies **self-steering experimentation and dynamic virtual counterparts of physical systems**. Its object is the closed loop: how an experiment is selected, executed, measured and fed back into a model that selects the next action; and how a plant model remains synchronised with a changing physical asset. Self-driving laboratories combine automated workflows with autonomous experimental planning and are reviewed as an attempt to accelerate application of the scientific method [CLM-EM00044]. A digital twin is a dynamic virtual representation of an entity, machine, system or plant, distinguished from a static model by its continuing data connection to the physical counterpart [CLM-EM00047].

The distinction from adjacent fields is by object. A conventional automated analyser that repeats a fixed protocol is laboratory automation, not autonomy; the decision step and the model update are what make the loop autonomous [CLM-EM00049]. A steady-state flowsheet model used once for design is simulation (`FLD-PS-02`), not a twin; the twin's defining feature is ongoing updating [CLM-EM00051]. Model Predictive Control as a control algorithm belongs to `FLD-PS-03`; this field studies the model-updating and decision architectures that can feed such controllers.

As with all `DOM-EM` fields, belonging here is not a ranking: process control, process modelling and safety are established fields of equal standing [CLM-EM00054].

**Out of scope:** robotics hardware development as such; plant control-loop tuning (`FLD-PS-03`); offline process simulation (`FLD-PS-02`); and standalone learning-method development (`FLD-EM-01`).

## B. Scientific and engineering foundations

### B.1 The autonomous loop

Let \(s_t\) be the system state (materials, conditions, instrument status), \(a_t\) the chosen experiment, \(y_t\) the measurement and \(\theta_t\) the model parameters. One cycle is

$$
a_t = \arg\max_{a \in \mathcal{A}} \; \alpha\big(a;\,\theta_t\big), \qquad
y_t = \mathcal{E}(a_t) + \epsilon_t, \qquad
\theta_{t+1} = \mathcal{U}\big(\theta_t, a_t, y_t\big).
$$

*Variables:* \(\mathcal{A}\) is the feasible action set; \(\alpha\) is an acquisition function; \(\mathcal{E}\) is the physical experiment; \(\epsilon_t\) is measurement noise; \(\mathcal{U}\) is the update rule.
*Assumptions:* actions are executable and safe; noise is representable; the model can be updated from each observation.
*Significance:* the causal chain is decision → experiment → information → better decision. Automation without \(\mathcal{U}\) repeats; autonomy without a constraint on \(\mathcal{A}\) can propose infeasible or unsafe experiments (`QST-EM-34`). The 2024 review treats autonomous experimental planning as the defining advance over workflow automation [CLM-EM00044], and a 2025 peer-reviewed report demonstrates an AI-driven autonomous laboratory for chemical discovery [CLM-EM00046].

### B.2 Bayesian optimisation as the decision engine

With a probabilistic surrogate giving posterior mean \(\mu(a)\) and variance \(\sigma^2(a)\),

$$
\alpha(a)=\mu(a)+\kappa\,\sigma(a) \quad\text{(UCB)}, \qquad \text{or}\qquad
\alpha(a)=\mathbb{E}[\max(0,\, f(a)-f_\mathrm{best})] \quad\text{(EI)}.
$$

*Variables:* \(\kappa\) controls exploration; \(f_\mathrm{best}\) is the best observed outcome; \(\mu,\sigma\) come from a Gaussian-process or equivalent surrogate.
*Assumptions:* the surrogate's uncertainty is calibrated; objectives are scalarisable; evaluations are expensive enough that sample efficiency matters.
*Significance:* Bayesian optimisation is a documented strategy for chemical experimental planning [CLM-EM00045]. Batch strategies and interacting experiments remain open (`QST-EM-33`), as do hard safety constraints (`QST-EM-34`). The uncertainty-sampling machinery is shared with materials active learning [CLM-EM00052].

### B.3 Digital-twin state updating

A twin combines a physical asset \(P\), a virtual model \(V\) and a data link. A standard recursive-update form is

$$
\hat{x}_{k|k} = \hat{x}_{k|k-1} + K_k\left(y_k - h(\hat{x}_{k|k-1})\right),
$$

*Variables:* \(\hat{x}\) is the estimated state; \(y_k\) is the sensor measurement; \(h\) maps state to measurement; \(K_k\) is the gain determining how much the measurement corrects the prediction; \(k\) indexes time.
*Assumptions:* a dynamic model and measurement model exist; measurement noise statistics are known or estimable; the data link is timely.
*Significance:* the correction term is the mechanism of synchronisation — without it the virtual model drifts away from the plant, which is why a static simulation is not a twin [CLM-EM00051]. The chemical-industry review identifies sensors and control systems as the data sources and process optimisation, operational efficiency and safety management as application areas [CLM-EM00048]. Which updating scheme is robust under feed change and fouling is an open question (`QST-EM-35`).

### B.4 Physics-consistent learned components

Learned surrogates inside a decision loop must respect physical constraints, otherwise the optimiser can exploit model error. PINNs penalise PDE residuals during training [CLM-EM00050], and hybrid models retain a parametric, knowledge-derived part alongside a learned correction [CLM-EM00050].
*Assumptions:* the governing structure relevant to the decision is known; the residual is learnable from available data.
*Significance:* these methods are the bridge between `FLD-EM-01`/`FLD-EM-02` and autonomous decision-making: they give the loop a model that is fast to evaluate and constrained by physics. Online updating remains necessary because plant and instrument behaviour drift [CLM-EM00051].

## C. Subfields and research topics

| Subfield (from `fields.json`) | Name | Topic |
|---|---|---|
| `SUB-EM-06-01` | robotic labs | `TOP-EM-16` |
| `SUB-EM-06-02` | Bayesian optimisation | `TOP-EM-17` |
| `SUB-EM-06-03` | online model updating | `TOP-EM-18` |
| `SUB-EM-06-04` | cyber-physical systems | `TOP-EM-16`, `TOP-EM-18` |

**`TOP-EM-16` — Closed-loop self-driving laboratory architectures.** Object: how hardware, measurement and decision software are composed into an autonomous loop. Questions `QST-EM-31` (replanning after unexpected results) and `QST-EM-32` (distinguishing instrument faults from genuine negative results) [CLM-EM00044][CLM-EM00046].

**`TOP-EM-17` — Bayesian optimisation and experimental planning.** Object: acquisition design under uncertainty and constraints. Questions `QST-EM-33` (batch/parallel interactions) and `QST-EM-34` (encoding safety limits) [CLM-EM00045][CLM-EM00052].

**`TOP-EM-18` — Digital twins and online model updating.** Object: synchronisation of a virtual model with a changing asset. Questions `QST-EM-35` (updating under drift) and `QST-EM-36` (communicating model uncertainty to operators) [CLM-EM00047][CLM-EM00051].

## D. Research methods

| Method | `MTH` / kind | Investigates | Limitation |
|---|---|---|---|
| Bayesian optimisation | New `MTH` needed (not separately listed in `vocabularies.json`) | Next-experiment selection [CLM-EM00045] | Calibrated uncertainty required |
| Active learning | `MTH-018` (data-driven) | Informative data acquisition [CLM-EM00052] | Oracle cost assumptions |
| Surrogate models | `MTH-017` (data-driven) | Fast model inside the loop [CLM-EM00050] | Drift between updates |
| PINN | `MTH-010` (data-driven) | Physics-constrained surrogates [CLM-EM00050] | Training cost and stiffness |
| Process modelling/simulation | `FLD-PS-02` methods | Virtual counterpart dynamics | Static models are not twins |
| State estimation | `FLD-PS-03` methods | Online model correction [CLM-EM00051] | Needs noise statistics |
| Reactor experimentation | `MTH-030` (experimental) | Physical loop execution | Sample throughput bounds learning |

No IDs are invented; the Bayesian-optimisation vocabulary gap is recorded.

## E. Technologies and engineering systems

`TEC-014` (digital-twin platform) is the central technology; `TEC-012` (3D printer) can fabricate custom lab hardware, and `TEC-011` (microfluidic chip) is a common high-throughput physical platform. A schematic of the closed loop (synthesis, not a copied figure):

```text
surrogate + acquisition -> experiment scheduler -> physical reactor / robot
     -> characterization -> data store -> model update -> (repeat)
```

Sources for the components: [CLM-EM00044][CLM-EM00045][CLM-EM00049]. For the plant case the physical block is replaced by an operating unit with sensors and control systems [CLM-EM00048].

## F. Industrial applications

- **Commercial/documented use:** `no citable data in the consulted sources`. No product-level or market evidence was retrieved for autonomous laboratories or chemical digital twins.
- **Pilot/demonstration:** a 2025 peer-reviewed report demonstrates an AI-driven autonomous laboratory [CLM-EM00046]; the 2024 Chemical Reviews survey documents the research state of self-driving laboratories [CLM-EM00044]. Neither assigns a TRL.
- **Laboratory:** closed-loop experimentation is the principal documented context [CLM-EM00044][CLM-EM00049].
- **Plant/operational context:** the digital-twin review names process optimisation, operational efficiency and safety management as application areas [CLM-EM00048].
- **Maturity:** `no citable data in the consulted sources` for quantitative TRL or deployment counts — this is an explicit evidence gap, not an implicit low or high rating [CLM-EM00053].
- **Barriers:** human trust and anomaly handling are posed as open questions (`QST-EM-32`, `QST-EM-36`); cost and regulatory barriers are `no citable data in the consulted sources`.

## G. Current research and open problems

Open questions: `QST-EM-31`–`QST-EM-36`. Known limitations: autonomy requires a decision-and-update step [CLM-EM00049]; learned components need physics constraints to be trustworthy in a loop [CLM-EM00050]; and static models drift relative to plants [CLM-EM00051]. Sources disagree about nothing load-bearing here, but they are silent on maturity — the resulting uncertainty is recorded in [CLM-EM00053] rather than filled with intuition.

## H. Recent developments and future directions

Recent stratum is strong: the 2024 Chemical Reviews survey [SRC-EM0023], the 2025 autonomous-laboratory report [SRC-EM0024], the 2024 digital-twin review [SRC-EM0025], and the 2019 active-learning review underpinning sample-efficient decisions [SRC-EM0019]. Earlier enabling work includes PINNs and hybrid modelling [SRC-EM0002, SRC-EM0003, SRC-EM0004].

Plausible future directions, **labelled interpretation**: larger language models as experiment planners; modular hardware that supports reconfiguration; and tighter integration of uncertainty-aware twins with control. The consulted reviews discuss modularity and AI-driven planning as research directions; none provides a commercialisation forecast [CLM-EM00044]. No speculation is presented as established.

## I. Learning and literature pathway

- **Landscape (recent):** Tom, Schmid, Baird et al. (2024), *Self-Driving Laboratories for Chemistry and Materials Science*, Chemical Reviews [SRC-EM0023].
- **Original demonstration (recent):** Chen et al. (2025), *Artificial intelligence-driven autonomous laboratory for accelerating chemical discovery*, Chem. Synth. [SRC-EM0024].
- **Plant context (recent):** Mane, Dhote, Sinha & Thirumalaiswamy (2024), *Digital twin in the chemical industry: A review* [SRC-EM0025].
- **Decision engine:** Lookman et al. (2019), *Active learning in materials science...* [SRC-EM0019].
- **Enabling models:** Raissi et al. (2019) [SRC-EM0002]; Cuomo et al. (2022) [SRC-EM0003]; Schweidtmann, Zhang & von Stosch (2024) [SRC-EM0004].

## Cross-references and evidence

| Related field | Relation type | Reason |
|---|---|---|
| `FLD-EM-01` | `uses_method` | Learned surrogates are decision-loop components [CLM-EM00050] |
| `FLD-EM-05` | `related_to` | Active learning underpins autonomous search [CLM-EM00052] |
| `FLD-PS-02` | `related_to` | Digital twins extend process modelling; boundary is online updating |
| `FLD-PS-03` | `related_to` | State estimation and control are neighbouring activities, not reclassified |
| `FLD-PS-07` | `related_to` | Data-driven monitoring supplies twin inputs |
| `FLD-RE-05` | `related_to` | Small-scale reactors are common physical loop platforms |

**Claim IDs used:** CLM-EM00044, CLM-EM00045, CLM-EM00046, CLM-EM00047, CLM-EM00048, CLM-EM00049, CLM-EM00050, CLM-EM00051, CLM-EM00052, CLM-EM00053, CLM-EM00054.
