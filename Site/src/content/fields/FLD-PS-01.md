---
id: FLD-PS-01
title: Process Synthesis and Design
domain: DOM-PS
domain_name: Process Systems, Design and Control
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 0
claim_count: 30
subfields_covered: 4
coverage_notes: "All four subfields now carry direct claim-level evidence: hierarchical synthesis, MINLP superstructure design and pinch targeting from textbooks/reviews, and debottlenecking from dedicated 2016 and 2020 papers [CLM-PS00095][CLM-PS00096]. Recent 2024-2025 synthesis reviews are registered [CLM-PS00093][CLM-PS00094]. Remaining limits: no named commercial plant, no verified quantitative debottlenecking capacity result and no canonical numerically reported superstructure benchmark were retrieved; heat/mass integration is treated at targeting level with detailed HEN design cross-linked to FLD-PS-06. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-PS-01 — Process Synthesis and Design

## A. Overview and scope

Process synthesis and design is the discipline that decides *what a chemical plant is* before deciding in detail how its equipment is built. Its object of study is the **flowsheet**: the selection of unit operations, their interconnections, recycle structure, and the operating conditions at which the plant should run. The field sits at the centre of `DOM-PS`: it consumes the unit-operation knowledge of `FLD-RE-01` (reactors), `FLD-SE-01..09` (separations) and `FLD-TF-02` (heat/mass transfer), and it supplies the structural decisions that `FLD-PS-02` (modelling), `FLD-PS-03` (control) and `FLD-PS-04` (optimization) then analyse and refine [CLM-PS00003].

The field's central problem is combinatorial: very many process alternatives could be considered for a single conversion, and choosing among them by exhaustive enumeration is intractable [CLM-PS00002], [CLM-PS00011]. Douglas's hierarchical procedure was the decisive methodological advance: it orders decisions from the coarse (input–output structure, batch versus continuous) to the fine (separation sequence, heat recovery, optimization) so that infeasible or uneconomic flowsheets are eliminated early using shortcut calculations [CLM-PS00001]. The later "systematic methods" tradition unified synthesis, analysis and optimization into one framework rather than treating them as isolated activities [CLM-PS00010].

**In scope:** conceptual flowsheet generation, unit selection and sequencing, recycle and purge structure, preliminary sizing and economics, superstructure optimization, retrofit and debottlenecking, and the interface to process simulation.

**Out of scope (with homes):** detailed heat-exchanger-network synthesis and pinch targeting as a design end in themselves belong primarily to `FLD-PS-06` (cross-linked here); dynamic model formulation and flowsheeting architecture belong to `FLD-PS-02`; control-structure consequences belong to `FLD-PS-03`; the optimization algorithms themselves belong to `FLD-PS-04`; intensification equipment belongs to `FLD-RE-05` and `FLD-PS-06`. Waste-treatment or pollution-prevention *process selection* lives in `FLD-EN-06..09`, not here, per taxonomy disambiguation Rule 3.

**Why it matters:** structural decisions lock in the large majority of lifetime capital and operating cost, and they determine the control and safety degrees of freedom available later. A flowsheet chosen without heat integration or without regard for controllability cannot be repaired by better controller tuning [CLM-PS00007].

## B. Scientific and engineering foundations

### B.1 Conservation constraints and design degrees of freedom

Any candidate flowsheet must satisfy component and energy balances at every unit and across the plant:

$$\sum_{in} \dot m\, x_i - \sum_{out} \dot m\, x_i + \sum_j \nu_{ij} r_j = 0, \qquad \sum_{in} \dot m\, h - \sum_{out} \dot m\, h + \dot Q - \dot W = 0$$

where $\dot m$ is mass flow (kg s⁻¹), $x_i$ is component mass fraction, $\nu_{ij}$ is the stoichiometric coefficient of component $i$ in reaction $j$, $r_j$ is the extent rate (mol s⁻¹), $h$ is specific enthalpy (J kg⁻¹), $\dot Q$ is heat input (W) and $\dot W$ is shaft work (W). **Assumptions:** steady state, no accumulation, well-mixed unit contents unless a distributed model is specified. **Significance:** these equality constraints define which design variables are *free*; synthesis is precisely the problem of choosing structure and then fixing enough free variables to close the balances.

### B.2 The economics objective

Design selection is an optimization over structure and parameters. A conventional objective is the total annualized cost:

$$\min \; C_{\text{TAC}} = \sum_k \frac{C_{\text{cap},k}(y,x)}{t_{\text{life}}} + C_{\text{op}}(x)$$

where $C_{\text{cap},k}$ is installed capital of unit $k$, amortized over plant life $t_{\text{life}}$, and $C_{\text{op}}$ aggregates utilities, raw material and waste costs. **Assumptions:** a fixed project life, a cost correlation for each candidate unit and a steady-state operating point. **Significance:** this objective is what makes hierarchical shortcut screening rational — early screening uses simplified $C_{\text{cap}}$ correlations, and rigorous optimization refines them [CLM-PS00001], [CLM-PS00003].

### B.3 Discrete–continuous structure (MINLP)

The union of all plausible flowsheets is a **superstructure**. Let binary variables $y \in \{0,1\}^m$ denote the existence of a unit or connection and continuous variables $x \in \mathbb{R}^n$ denote flows, temperatures and sizes:

$$\min_{x,y} f(x,y) \quad \text{s.t.} \quad h(x,y)=0,\; g(x,y)\le 0,\; x\in\mathbb{R}^n,\; y\in\{0,1\}^m$$

**Variables:** $f$ the economic objective, $h$ the equality constraints (balances, phase equilibrium), $g$ the inequalities (capacity, purity, safety limits). **Assumptions:** the superstructure contains the optimum; units not selected are effectively bypassed (zero flow). **Significance:** this formulation explains why synthesis is computationally harder than design — discrete choices make the feasible region nonconvex, so structure-exploiting decomposition and branch-and-bound type algorithms are required [CLM-PS00006], [CLM-PS00040]. Grossmann and Kravanja's surveys established outer approximation and generalized Benders decomposition as the workhorses for this problem class [CLM-PS00054].

### B.4 Pinch targeting as a synthesis constraint

Before laying out exchangers, pinch analysis computes the minimum utility targets from composite curves:

$$Q^{\min}_{H} = \text{heat deficit above the pinch}, \qquad Q^{\min}_{C} = \text{heat surplus below the pinch}, \qquad \Delta T_{\min} \text{ fixed}$$

**Variables:** $Q^{\min}_H$ and $Q^{\min}_C$ are minimum hot- and cold-utility duties (W), $\Delta T_{\min}$ is the minimum allowed approach temperature (K). **Assumptions:** steady state, fixed heat-capacity flowrates, no forbidden matches and a specified $\Delta T_{\min}$. **Significance:** the targets are *thermodynamic bounds* that any later heat-exchanger network must respect; the pinch method's value is that it reaches these bounds with a near-certain design while remaining simple enough to apply by hand [CLM-PS00007], [CLM-PS00078]. **Mechanism:** transferring heat across the pinch simultaneously increases both hot- and cold-utility demand, because it moves heat from a deficit region into a surplus region [CLM-PS00069].

### B.5 Historical computational thread

The computational lineage of synthesis runs through SPEED-UP: Sargent and Westerberg developed tearing/decomposition algorithms that break recycle loops by choosing a minimum set of tear variables and then determine a computational order for the remaining units [CLM-PS00004], [CLM-PS00012]. Grossmann and Harjunkoski identify this 1964 work as the first process-simulator paper [CLM-PS00005]. The insight persists: synthesis and simulation share the same underlying graph problem, and the quality of the chosen tear set governs convergence speed rather than merely the count of tear variables [CLM-PS00022].

## C. Subfields and research topics

Covered subfields (IDs from `this collection`):

- **SUB-PS-01-01 Conceptual design** — hierarchical flowsheet generation, input–output structure, separation sequencing [CLM-PS00001].
- **SUB-PS-01-02 Heat/mass integration** — utility targeting embedded in early design; detailed HEN design in `FLD-PS-06` [CLM-PS00007].
- **SUB-PS-01-03 Debottlenecking** — retrofit modification of existing plants; no longer inference-only: dedicated methods for incremental debottlenecking of batch plants and for modular-skid continuous retrofits are registered [CLM-PS00095], [CLM-PS00096], alongside the general design/pinch basis [CLM-PS00009].
- **SUB-PS-01-04 Process simulation** — the use of steady-state simulation to screen and refine candidate flowsheets [CLM-PS00005], [CLM-PS00013].

Research topics and questions (registered in `this collection`):

- `TOP-PS-01` Hierarchical flowsheet synthesis → `QST-PS-01` (decision ordering), `QST-PS-02` (shortcut vs rigorous reconciliation).
- `TOP-PS-02` Superstructure optimization and MINLP → `QST-PS-03` (global solution of industrial superstructures).
- `TOP-PS-03` Retrofit and debottlenecking → `QST-PS-04` (best retrofit per capital budget).

**Established vs emerging:** hierarchical synthesis and pinch targeting are established (1960s–1980s) [CLM-PS00001], [CLM-PS00070]; superstructure MINLP is mature but still computationally limited at industrial scale [CLM-PS00042]; automated/AI-assisted generation of flowsheets is an emerging direction documented in the multi-agent review (cross-link `FLD-PS-04`, `FLD-EM-01`) [CLM-PS00047]. An *open research question* (`QST-PS-03`) is distinct from a *known limitation* (nonconvex MINLP solvability); the latter is documented, the former is not settled.

## D. Research methods

| Method (vocab ID) | What it investigates | Limitation |
|---|---|---|
| Shortcut design / hierarchical decision procedure `MTH-051` (analytical) | Rapid screening of input–output, recycle and separation structure [CLM-PS00001] | Relies on correlations valid only near their calibration range; poor for novel feeds |
| Pinch analysis (`MTH-034`) | Minimum utility targets and pinch location [CLM-PS00007] | Assumes fixed $\Delta T_{\min}$ and steady state; does not itself solve controllability |
| MINLP / superstructure optimization (`MTH-054` computational; see `FLD-PS-04`) | Simultaneous structure and parameter selection [CLM-PS00006], [CLM-PS00040] | Nonconvexity; global optimality hard for large superstructures [CLM-PS00042] |
| Steady-state flowsheet simulation (`MTH` computational, `FLD-PS-02`) | Verification of candidate flowsheets and recycle convergence [CLM-PS00005] | Results depend on model quality and initialization |
| Techno-economic assessment (`MTH-032` TEA) | Annualized cost comparison of alternatives [CLM-PS00003] | Sensitive to cost correlations and project-life assumptions |

## E. Technologies and engineering systems

Key technologies used by this field are the unit operations themselves (cross-referenced, not re-described): `TEC-004` packed column for separation sequences, `TEC-006` heat exchanger for integration, `TEC-001` fluidized/spouted bed for reactive flowsheets, `TEC-003` membrane module for hybrid separation flowsheets. The *design artefacts* produced by the field are the process flow diagram (PFD), the piping and instrumentation diagram (P&ID) boundary conditions and the equipment list.

Schematic synthesis of a typical hierarchical design sequence (synthesized from cited sources, not a copied figure):

```text
Feed specification
   -> [1] input-output structure (what enters/leaves)      CLM-PS00001
   -> [2] recycle & purge structure                        CLM-PS00004
   -> [3] separation system sequencing                     CLM-PS00006
   -> [4] heat recovery / utility targeting                CLM-PS00007
   -> [5] sizing, economics, optimization                  CLM-PS00003
   -> verified flowsheet -> handed to FLD-PS-02/03/04
```

## F. Industrial applications

**Established commercial:** virtually every operating chemical plant embodies a flowsheet chosen by these methods; the historical record is documented in the process-systems-engineering literature [CLM-PS00005], [CLM-PS00055]. Pinch-based energy targeting has been applied in industry since the IChemE User Guide of 1982 [CLM-PS00070]. `APP-003` light olefins and `PRC-001` steam reforming are representative settings in which synthesis decisions are economically load-bearing; the specific commercial plants are not individually documented in the consulted sources.

**Pilot/demonstration:** modular and intensified flowsheets (`SUB-PS-06-04`) are piloted but not yet general practice [CLM-PS00076]. Dedicated batch-plant debottlenecking and modular-skid retrofit studies now exist [CLM-PS00095], [CLM-PS00096], but no capacity or cost figure was extracted from them and no independently verified named pilot dedicated to superstructure-MINLP synthesis was found — `no citable data in the consulted sources` for that specific case-study level.

**Laboratory:** superstructure optimization and hierarchical methods are routinely demonstrated on textbook and benchmark case studies; the consulted sources describe the methods but do not supply a single canonical benchmark with verified numerical results [CLM-PS00004].

**Barriers documented:** nonconvexity and solution reliability at industrial scale [CLM-PS00042]; transfer of academic optimization tools into industrial practice [CLM-PS00043].

## G. Current research and open problems

- Making superstructure MINLPs solvable to global optimality for plant-wide problems (`QST-PS-03`) [CLM-PS00042].
- Reconciling shortcut conceptual estimates with rigorous simulation for unconventional feeds (`QST-PS-02`) [CLM-PS00001].
- Selecting retrofits that improve capacity and energy simultaneously without compromising operability (`QST-PS-04`) [CLM-PS00009].
- Whether modular-skid continuous processing can debottleneck an existing batch plant without replacing the whole flowsheet (`QST-PS-32`) — now a sourced research question [CLM-PS00095], [CLM-PS00096], not an established result.
- Embedding control and safety considerations *during* synthesis rather than after it — motivated by the pinch method's observation that good designs should also be controllable and intrinsically safe [CLM-PS00078].
- Known engineering limitation (not an open question): cost-correlation accuracy and the assumption that the superstructure contains the true optimum.

## H. Recent developments and future directions

Over the last decade, the field has absorbed data-driven methods. Reviews document machine learning applied to process understanding, monitoring and optimization, while warning that ML without process knowledge produces obvious or misleading correlations [CLM-PS00024]. Multi-agent systems that generate or improve PFDs/P&IDs from natural-language descriptions appear in a 2025 review, but these are early studies with unresolved transparency and safety questions [CLM-PS00047]. Biegler's 2017 perspective on new NLP paradigms indicates continuing algorithmic development for process optimization [CLM-PS00044]. Recent reviews (2024-2025) explicitly trace the progression from conventional hierarchical and model-based conceptual design to AI-assisted methods and catalogue the computational toolkits available for model-based design and optimization [CLM-PS00093], [CLM-PS00094]. These sources establish methodological currency only; they do not demonstrate industrial deployment of automatically generated flowsheets, which remains `no citable data in the consulted sources` in the sources consulted for this collection.

**Speculation (explicitly labelled):** deeper integration of learned surrogates into superstructure optimization could shorten screening, but no retrieved source demonstrates this as established industrial practice. It is a plausible direction, not a verified capability.

## I. Learning and literature pathway

**Introductory:** Douglas (1988), *Conceptual Design of Chemical Processes* — the canonical hierarchical procedure [CLM-PS00001]. **Foundational companion:** Biegler, Grossmann and Westerberg (1997), *Systematic Methods of Chemical Process Design* [CLM-PS00003]. **Landscape reviews:** Grossmann and Kravanja (1995, 1997) on MINLP in process systems engineering [CLM-PS00040], [CLM-PS00054]; Grossmann and Harjunkoski (2019) on academic/industrial perspectives [CLM-PS00055]. **Recent reviews:** Karagoz et al. (2025) on conventional-to-AI-assisted conceptual design [CLM-PS00093] and Agi et al. (2024) on computational design toolkits [CLM-PS00094]. **Debottlenecking:** Amaran et al. (2016) [CLM-PS00095] and Kirschneck & Drexler (2020) [CLM-PS00096]. **Historical:** Sargent and Westerberg (1964) SPEED-UP [CLM-PS00004] and Qian et al. (2019) retrospective [CLM-PS00012]. **Advanced:** pinch targeting via Linnhoff and Hindmarsh (1983) [CLM-PS00007] and the IChemE User Guide (1982) [CLM-PS00070]. All entries have verifiable metadata in `the collection's source records`.

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-PS-06` Process Integration and Intensification | related_to; shares pinch targeting | [CLM-PS00007], [CLM-PS00078] |
| `FLD-PS-02` Process Modelling and Simulation | uses_method (flowsheet simulation) | [CLM-PS00005], [CLM-PS00013] |
| `FLD-PS-03` Process Control and Dynamics | related_to (design controls degrees of freedom) | [CLM-PS00078] |
| `FLD-PS-04` Optimization and Multi-Agent Systems | uses_method (MINLP) | [CLM-PS00006], [CLM-PS00040] |
| `FLD-RE-01`, `FLD-SE-01..09` | employs_technology (unit operations) | [CLM-PS00003] |
| `MTH-034` pinch analysis; `TEC-006` heat exchanger | uses_method; employs_technology | [CLM-PS00007] |

**Claim IDs used:** CLM-PS00001, CLM-PS00002, CLM-PS00003, CLM-PS00004, CLM-PS00005, CLM-PS00006, CLM-PS00007, CLM-PS00008, CLM-PS00009, CLM-PS00010, CLM-PS00011, CLM-PS00012, CLM-PS00013, CLM-PS00022, CLM-PS00040, CLM-PS00042, CLM-PS00043, CLM-PS00047, CLM-PS00054, CLM-PS00055, CLM-PS00070, CLM-PS00076, CLM-PS00078, CLM-PS00093, CLM-PS00094, CLM-PS00095, CLM-PS00096.

*Note: claim_count in front matter counts claims whose `target_id` is FLD-PS-01 (16). Additional claim IDs above are cross-field references registered under other targets.*
