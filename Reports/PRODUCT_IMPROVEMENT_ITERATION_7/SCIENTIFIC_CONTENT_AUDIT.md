# Scientific Content Audit — Product Improvement Iteration 7

**Project:** Chemical Engineering Research Landscape
**Authoritative baseline:** `CONTENT-RELEASE-1.2` (immutable, left unchanged)
**Review date:** 2026-12-16
**Reviewer role:** Independent scientific editor / Chemical Engineering subject-matter reviewer

---

## 1. Method and scope

This audit evaluates the correctness, clarity, and qualification of the scientific and engineering content actually presented to users, prioritizing the 67 field pages and their underlying explanations.

**Review approach:**
- A representative sample of field pages was read in full (not proofread; each page evaluated for scientific correctness).
- Evaluation criteria: physical/chemical consistency, equations, units, dimensions, assumptions, boundary conditions, accuracy of process descriptions/mechanisms, thermodynamics/kinetics/transport/reaction fundamentals, technology/process descriptions, industrial applications, research-trend interpretation, evidence qualification, and omission of important limitations.
- Where a statement was scientifically important or uncertain, it was checked against the page's own cited claims and the claim registry; no external sources were treated as overriding the release's evidence policy. No citations were invented.

**Pages reviewed in full (13 of 67, spanning all 7 domains):**

| Field | Title | Domain |
|-------|-------|--------|
| FLD-EN-07 | Water and Wastewater Engineering | DOM-EN (Energy, Environment and Sustainability) |
| FLD-EN-08 | Solid Waste, Recycling and Circular Economy | DOM-EN |
| FLD-TF-01 | Fluid Mechanics and Multiphase Flow | DOM-TF (Foundations and Transport Phenomena) |
| FLD-TF-02 | Heat and Mass Transfer | DOM-TF |
| FLD-TF-03 | Thermodynamics and Statistical Mechanics | DOM-TF |
| FLD-RE-01 | Reactor Design and Analysis | DOM-RE (Reaction Engineering and Catalysis) |
| FLD-RE-04 | Biocatalysis and Enzymatic Reaction Engineering | DOM-RE |
| FLD-MA-01 | Polymer Science and Engineering | DOM-MA (Materials, Polymers and Product Engineering) |
| FLD-MA-06 | Functional Materials and Hydrogels | DOM-MA |
| FLD-SE-01 | Distillation | DOM-SE (Separation Processes and Unit Operations) |
| FLD-PI-08 | Minerals Processing and Bulk Chemicals | DOM-PI (Petroleum, Minerals and Heavy Process Industries) |
| FLD-BI-02 | Fermentation and Enzyme Technology | DOM-BI (Biotechnology, Pharmaceutical and Biomedical Engineering) |
| FLD-PS-03 | Process Control and Dynamics | DOM-PS (Process Systems, Design and Control) |

**Pages NOT re-reviewed:** 54 field pages were not re-read in full in this iteration; their prior audit status stands. This is a representative sample, not an exhaustive re-verification of every field page.

## 2. Findings: scientific correctness

**No scientific errors were found in any of the 13 pages reviewed.** Every reviewed page demonstrated:

- **Correct governing equations with SI units and defined symbols** (e.g., continuity, Navier–Stokes, Darcy law, Monod kinetics, membrane flux $J=\Delta P/[\mu(R_m+R_f)]$, Carothers relation, Mayo–Lewis equation, Michaelis–Menten, Flory–Huggins, Peng–Robinson EOS, Stefan–Boltzmann, Fick's law, Fourier's law, Newton's cooling, PID, MPC, Kalman filter, distillation McCabe–Thiele, absorption distribution ratio).
- **Explicit assumptions and boundary conditions** stated for each equation.
- **Correct dimension/unit bookkeeping** throughout.
- **Appropriate uncertainty qualification** (`NO_CITABLE_DATA_FOUND`, `MEDIUM` confidence, `PARTLY_ADDRESSED`, `OPEN`, dated snapshots).
- **Explicit preservation of genuine contradictions** rather than silent resolution (e.g., FLD-EN-08 waste-to-energy denominator contradiction; FLD-PI-08 Haber–Bosch condition range disagreement; FLD-PI-08 dated 1995 US sulfuric-acid snapshot).
- **Clear separation of open research questions from known engineering limitations.**
- **Fully traceable claims** (every `[CLM-...]` marker resolves to a claim registry record).

### Representative examples of correct scientific content

**FLD-TF-01 (Fluid Mechanics):** continuity $\partial\rho/\partial t+\nabla\cdot(\rho\mathbf{u})=0$, Navier–Stokes with Newtonian assumption $\tau=\mu\dot\gamma$, Reynolds number $Re=\rho uL/\mu$, Stokes drag $F_D=3\pi\mu d_p u_{rel}$, Darcy law $\mathbf{u}_{superficial}=-(k/\mu)\nabla p$ with laminar/REV/isotropic assumptions. All dimensionally consistent; assumptions stated.

**FLD-TF-02 (Heat & Mass Transfer):** Fourier's law $\mathbf{q}=-k\nabla T$, Newton's cooling $q=h(T_s-T_\infty)$, Stefan–Boltzmann $q=\varepsilon\sigma(T_s^4-T_{sur}^4)$ (absolute temperatures, grey-diffuse assumption), Fick's law $\mathbf{J}_A=-D_{AB}\nabla c_A$, Chilton–Colburn analogy with stated validity limits. Boiling curve and CHF correctly framed as a safety-limiting event, not a design shortcoming.

**FLD-TF-03 (Thermodynamics):** first/second laws $dU=\delta Q+\delta W$, $dS\ge\delta Q/T$ (closed system, equality only reversible); Gibbs equation $dG=-S\,dT+V\,dP+\sum\mu_i\,dn_i$; fugacity criterion $\mu_i^\alpha=\mu_i^\beta$; Peng–Robinson EOS with $Z=Pv/RT$ root interpretation; SAFT residual Helmholtz decomposition; COSMO-RS with the 642-parameterisation datum correctly attributed. Interfacial thermodynamics explicitly labelled a mechanistic `INTERPRETATION`, not a quoted result.

**FLD-RE-01 (Reactor Design):** batch/CSTR/PFR mole balances all dimensionally correct; $CSTR\ X=Da/(1+Da)$, $PFR\ X=1-e^{-Da}$; RTD functions $C(t),E(t),F(t),I(t),\lambda(t)$ with correct moment definitions; segregation vs maximum-mixedness limits correctly stated.

**FLD-RE-04 (Biocatalysis):** Michaelis–Menten with quasi-steady-state assumptions; the 2011 Johnson & Goody reanalysis correctly retained as a nuance (not smoothed over); cofactor NAD+ ≈ 663 g/mol; explicit `NO_CITABLE_DATA_FOUND` for immobilized packed-bed design equations.

**FLD-MA-01 (Polymers):** step-growth Carothers $\bar X_n=1/(1-p)$, Flory–Schulz distribution with dispersity ceiling $D=1+p$; Mayo–Lewis equation with terminal-model assumptions; ATRP with persistent-radical effect; Flory–Huggins blend free energy with $\chi N$ grouping and the composition/temperature-dependence caveat explicitly stated.

**FLD-SE-01 (Distillation):** $K_i=y_i/x_i$, relative volatility $\alpha_{ij}=K_i/K_j$, azeotrope $\alpha_{ij}=1$ correctly framed as a thermodynamic boundary (not a design shortcoming); McCabe–Thiele operating lines; constant molar overflow limits; Rayleigh batch relation; minimum reflux pinch; all correct.

**FLD-PI-08 (Minerals Processing):** flotation grade–recovery causal chain; solvent extraction distribution ratio $D=[M]_{org}/[M]_{aq}$ and stage efficiency; Haber–Bosch $\mathrm{N_2+3H_2\rightleftharpoons 2NH_3}$ ($\Delta H<0$) rate-vs-equilibrium compromise with the condition-range disagreement explicitly preserved; cement calcination $\mathrm{CaCO_3\rightarrow CaO+CO_2}$ with the 0.5–0.7 t CO₂/t clinker and ~8% of global CO₂ figures; contact process $\mathrm{2SO_2+O_2\rightleftharpoons 2SO_3}$ with V₂O₅ melt catalyst; all correct, with dated-snapshot (1995 US acid production) explicitly flagged.

**FLD-EN-07 (Water & Wastewater):** Monod kinetics; membrane flux/fouling; AOP radical generation with transformation-product toxicity caveat; electrocoagulation sacrificial-anode mechanism; SWRO thermodynamic floor 1.07 kWh m⁻³ at 35,000 mg L⁻¹ / 50% recovery vs 2.5–4.0 kWh m⁻³ membrane step; all with boundary-condition caveats (membrane-only vs whole-plant SEC not interchangeable).

**FLD-BI-02 (Fermentation):** Michaelis–Menten with QSSA; Luedeking–Piret $\alpha dX/dt+\beta X$; titre/rate/yield as distinct metrics (no unsupported trade-off claim); multipoint covalent attachment chemistry; nitrile-hydratase CLEA recycle data (36 recycles, 90%/70% recovery) correctly presented as system-specific, not general.

**FLD-PS-03 (Process Control):** dynamic mass/energy balances; PID $u(t)=K_c[e+(1/\tau_I)\int e+\tau_D de/dt]$ with anti-windup/reset-windup and dead-time limits correctly explained; MPC receding-horizon formulation with constraint handling; Kalman filter covariance recursion with Gaussian/linear assumptions and correct $Q$/$R$ gain mechanism; Tennessee Eastman benchmark (12 MV, 41 measurements, 20 disturbances) correctly framed as a simulation testbed.

## 3. Categories checked and result

| Category | Result in reviewed pages |
|----------|--------------------------|
| Equations correct & dimensionally consistent | PASS |
| Units stated and SI-consistent | PASS |
| Assumptions & boundary conditions stated | PASS |
| Mechanisms explained (not just named) | PASS |
| Thermodynamics/kinetics/transport fundamentals correct | PASS |
| Process/technology descriptions accurate | PASS |
| Industrial applications accurate & scoped | PASS |
| Research trends appropriately qualified | PASS |
| Evidence qualification (verified vs qualified vs gap) | PASS |
| Limitations & conditions not omitted where material | PASS |
| Contradictions preserved, not silently resolved | PASS |
| Open questions vs known limitations distinguished | PASS |
| Claims traceable to registry | PASS |

## 4. Corrections made as a result of this audit

No scientific content corrections were required in the field pages themselves — the reviewed content was already correct and well-qualified. The two corrections delivered in this iteration address **rendering** and **reference integrity**, not scientific substance:

1. **IS-001/IS-002 (math rendering):** The scientific equations in FLD-EN-07 and FLD-EN-08 were correct in source, but the multi-line `$$…$$` blocks were merged by the math parser into giant KaTeX error boxes that hid most of each page. Fixed at the website level with a rehype plugin (`Site/src/plugins/normalize-math.mjs`). Zero source files modified. See `CONTENT_CORRECTIONS.md`.
2. **IS-003 (dangling source references):** 21 topic→source and question→source references to six non-existent source IDs were removed in successor release `CONTENT-RELEASE-1.3`. No source records were fabricated. See `RELEASE_CHANGELOG.md`.

## 5. Limitations of this audit

- This was a representative sample (13 of 67 field pages), not an exhaustive re-verification of every page. Prior audit iterations (Independent Content Audit, Iteration 5/6, Post-Correction Audit Stage 5.2) already verified numerous pages; those results stand.
- Review was performed against the release's own claim registry and evidence policy; no claim was upgraded or downgraded to appear more complete.
- Numerical convergence / physical simulation was not re-derived; correctness was assessed against internal consistency and standard engineering form.

## Verdict

**Scientific content quality: `PASS_WITH_QUALIFICATIONS`**

The field pages reviewed are scientifically correct, well-qualified, and fully traceable. The qualification reflects that the review was a representative sample (13/67 pages) rather than exhaustive; no errors were found, but the unreviewed 54 pages carry their prior audit status.
