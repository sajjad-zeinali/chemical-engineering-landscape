# Global Chemical Engineering Research Trends — Phase 2 Synthesis

**Date:** 2026-12-12 · **Dataset:** `Data/trends/trend_signals.json` (22 qualitative signals across 9 domains)

## 1. Method and epistemic boundary

This is a **qualitative synthesis** of the curated Phase 1 evidence base (516 sources, 1,000 claims), organised by the frozen 67-field taxonomy. It is **not** a bibliometric analysis. The source registry was built for conceptual coverage, not as a representative sample of global publications; the parent faculty dataset contains 219 records from three universities and is likewise non-representative.

Therefore this report makes **no** claims about global publication growth rates, field popularity rankings, publication shares, funding totals or market sizes. Words such as "active", "recent" and "emerging" describe the evidence encountered in the curated set and are qualified per signal. Each signal records its dimension (scientific activity, technological development, industrial relevance, unresolved challenge or enabling method), a maturity label, source IDs, and a specific limitation.

## 2. Cross-cutting directions

**Computational and data-enabled methods** (`FLD-EM-01`, `FLD-EM-05`, `FLD-EM-06`, `FLD-PS-01/02/07`). Reviews of AI-assisted conceptual design, digital twins, data-driven monitoring, multi-agent systems, autonomous laboratories and physics-informed learning show a coherent direction toward models that are trained with physical constraints and used inside optimisation and experimentation loops. The recurring unresolved issues are extrapolation beyond training distributions, trust/safety, and the lack of independently benchmarked industrial deployments. Vendor documentation is labelled `INDUSTRY_CLAIMED` and is not treated as independent proof [TRD-0008, TRD-0020, TRD-0021].

**Decarbonisation and resource recovery** (`FLD-EN-01/02/05/08/09`, `FLD-SE-02/04`). CO₂ capture, hydrogen, chemical recycling and circular-economy work are well documented at review and engineering-study level. Maturity is mixed: electrolysis and reforming are commercial, solid-sorbent cycles are demonstrated in engineering studies, and many material-level results are laboratory-scale. Waste-to-energy percentages disagree across sources with different denominators, so no single global rate is asserted [TRD-0005, TRD-0015, TRD-0016].

**Intensification and advanced reactor/contacting systems** (`FLD-RE-05`, `FLD-PS-06`, `FLD-TF-01/05`). Microreactors, reverse-flow reactors, oscillatory flow and structured contactors are active research topics with documented transport advantages; transferable correlations and named commercial capacities are not available in the curated evidence [TRD-0003, TRD-0001].

**Materials by design** (`FLD-MA-01/02/04/05/06/07`, `FLD-EM-05`). Fiber-reinforced composites, MOFs/frameworks, 2D materials, hydrogels and functional formulation inks/coatings combine established products with active synthesis and modelling research. Data-driven discovery infrastructure (Materials Project, machine-learned interatomic potentials) is an enabling method with a documented gap between small-scale models and realistic systems [TRD-0010, TRD-0011, TRD-0021].

**Biological and medical convergence** (`FLD-BI-03/05/06`, `FLD-EM-03`). Monoclonal-antibody purification, liposome standards, organ-on-chip systems and integrated microphysiological/digital-twin platforms are active. Several claims rest on preprints, standards-scope documents or reviews; numerical yields, circulation half-lives and regulatory qualification remain unresolved [TRD-0012, TRD-0013, TRD-0022].

**Heavy industries and critical resources** (`FLD-PI-05/06/07/08`). Residue upgrading, hydrate systems, flotation and REE leaching/separation show continuing research alongside established commercial practice. Vendor process descriptions are labelled and cross-checked where possible; nuclear fuel-cycle chemistry remains a Q2 cross-referenced topic, not an independent domain [TRD-0018, TRD-0019].

## 3. Established versus genuinely emerging

| Established / mature in the evidence | Emerging / developing |
|---|---|
| Distillation-adjacent gas treating, reforming, cement, amine scrubbing, process safety practice, food-safety HACCP, monitoring regulation | Autonomous laboratories, physics-informed learning, digital twins, organ-on-chip qualification, MOF swing cycles, machine-learned interatomic potentials, continuous crystallization |
| Membrane separation and RO (commercial, with active fouling research) | Solid-sorbent CO₂ capture at engineering-study scale |
| Fluidization and multiphase-flow fundamentals | Data-driven materials discovery infrastructure |

A direction is called emerging only when recent sources and explicit open problems support that reading. Media attention, funding announcements or industrial interest alone are never treated as proof of scientific maturity.

## 4. Unresolved technical challenges carried into Phase 3

1. Closure models for interphase momentum/heat/mass transfer across scales (`FLD-TF-01`, `FLD-TF-02`).
2. Extrapolation reliability, trust and validation of physics-informed/hybrid models (`FLD-EM-01`, `FLD-PS-02/07`).
3. Plant-scale datasets for MOF adsorption, crystallization CSD, mechanical separations and mixing scale-up (`FLD-SE-04/06/07/08`).
4. Quantitative transport correlations for microreactors and intensification equipment (`FLD-RE-05`).
5. Numerical purification yields, log-reduction values and liposome characterisation metrics (`FLD-BI-03/05`).
6. Reconciliation of contradictory waste-to-energy and Haber–Bosch condition figures (`FLD-EN-08`, `FLD-PI-08`).

## 5. Limitations

- Source selection was conceptual and open-access-oriented (Q1 default); subscription databases were not assumed.
- Time coverage is strongest for 2019–2026 reviews and original papers; older foundational work is retained on its own merits.
- Geographical coverage of the global evidence is not representative of all regions; the faculty evidence covers only UT, SUT and AUT.
- No trend signal has been converted into a composite score or ranking.
