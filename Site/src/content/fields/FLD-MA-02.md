---
id: FLD-MA-02
title: Polymer Processing and Composites
domain: DOM-MA
domain_name: Materials, Polymers and Product Engineering
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 5
claim_count: 13
subfields_covered: 4
coverage_notes: "All four indicative subfields are evidenced: extrusion and molding from standard processing texts, processing rheology from the same texts, and fibre composites from three recent reviews. Industrial status is separated by commercial/pilot/lab. No production-capacity figures were retrieved; none are asserted."
---

# FLD-MA-02 — Polymer Processing and Composites

## A. Overview and scope

Polymer Processing and Composites studies how raw polymeric materials — alone or reinforced with fibres — are converted into shaped products with required form, microstructure and properties. The object of study is the *processing history → structure → property* chain in viscous, non-Newtonian, often reacting materials, not the synthesis of the polymer (FLD-MA-01) or the product-design chemistry of coatings (FLD-MA-07). Tadmor and Gogos established the organizing framework: rather than treating each machine separately, any polymer processing operation can be decomposed into a set of **elementary steps** (solids handling, melting, pressurization/pumping, mixing, devolatilization) followed by a **shaping step** [CLM-MA00014][CLM-MA00023].

**Role within Chemical Engineering.** The field is a direct application of transport phenomena and rheology (FLD-TF-05) to manufacturing. It supplies the bridges between molecular structure (FLD-MA-01) and industrial equipment (FLD-PS-01, FLD-PI-08 for bulk plastics). Fibre composites extend the field into lightweight structural materials.

**Explicitly out of scope:** polymer synthesis and MWD design (FLD-MA-01); polymerization reactor engineering (FLD-RE-06); layer-by-layer fabrication (FLD-MA-08); formulations such as inks and coatings (FLD-MA-07).

## B. Scientific and engineering foundations

### B.1 Elementary steps and the shaping operation

The process is decomposed as [CLM-MA00014]:

```
particulate polymer --> [solids conveying] --> [melting] --> [pressurization/pumping]
     --> [mixing / compounding / devolatilization] --> [die or mold shaping]
     --> [cooling / solidification] --> finished part
```

*Schematic synthesis of the elementary-step framework in SRC-MA0006; not a proprietary flowsheet.* The causal insight is that the *same* elementary steps recur across machines; what differs is the shaping geometry and the relative importance of each step [CLM-MA00023].

### B.2 Extrusion and screw machines

The single-screw extruder is the dominant continuous device: solid pellets are conveyed, melted by viscous dissipation and barrel heating, pressurized, and forced through a die [CLM-MA00015]. Twin-screw and twin-rotor machines are effective mixing devices used for compounding blends, fibre composites and reactive processes [CLM-MA00024]. Governing balances are continuity, momentum and energy for a shear-thinning melt; **assumptions** include a fully or partially filled screw channel, wall slip often neglected. In this field the power law $\tau = K\dot{\gamma}^{\,n}$ and viscoelastic constitutive equations replace the Newtonian relation; $n<1$ denotes shear thinning [CLM-MA00018]. **Engineering significance:** pressure-generation capability and melt homogeneity determine throughput and product quality; die geometry then sets the final cross-section.

### B.3 Molding and filling

Injection molding is a **semibatch** cycle: molten polymer is forced into a closed mold by a reciprocating screw, cooled until solid, and the part ejected [CLM-MA00016]. The cold mold wall cools the melt during filling; if solidification or viscosity rise closes the cavity before filling completes, a short shot results — especially for complex, thin-wall parts [CLM-MA00017]. The causal chain is explicit: **flow field → molecular orientation and morphology → final physical properties** [CLM-MA00016]. Compression molding, blow molding, fiber spinning, film blowing and calendering are the other established shaping operations [CLM-MA00025].

### B.4 Processing rheology and elastic effects

Polymer melts are non-Newtonian and viscoelastic, so Newtonian models are inadequate [CLM-MA00018]. At the die exit, stored elastic energy produces **extrudate (die) swell**, a direct manifestation of melt elasticity [CLM-MA00019]. **Assumptions** in engineering models: time-temperature superposition, a separable viscous/elastic response, and steady laminar flow; limits appear at high shear rates, in branched melts and near wall slip. The central quantity linking FLD-MA-01 to this field is the molecular-weight distribution and branching, which set zero-shear viscosity and elasticity.

### B.5 Fibre composites

For fibre-reinforced polymers (FRP), properties depend on fibre and matrix properties, fibre orientation, volume fraction, and fibre–matrix interfacial bonding [CLM-MA00020]. **Assumptions** behind simple rule-of-mixtures estimates: aligned continuous fibres, perfect bonding, and uniform stress transfer; real composites deviate through porosity, misalignment and debonding. The manufacturing route governs porosity, interfacial integrity and defect population, which in turn control static strength, fatigue durability and long-term stability [CLM-MA00021]. Thermoset matrices form permanent crosslinked networks that are insoluble and infusible, so high-performance FRP recycling and waste management remain documented challenges [CLM-MA00022].

## C. Subfields and research topics

| Subfield ID | Name | Status |
|---|---|---|
| SUB-MA-02-01 | Extrusion | Established; CLM-MA00015, 00024 |
| SUB-MA-02-02 | Injection/compression moulding | Established; CLM-MA00016, 00017, 00025 |
| SUB-MA-02-03 | Fibre composites | Established + active research; CLM-MA00020, 00021, 00022 |
| SUB-MA-02-04 | Rheology of processing | Established; CLM-MA00018, 00019 |

**Research topics (proposed TOP IDs):** TOP-MA-06 Extrusion and screw-machine design (QST-MA-11/12); TOP-MA-07 Injection and compression molding (QST-MA-13/14); TOP-MA-08 Rheology of processing (QST-MA-15/16); TOP-MA-09 Fibre-reinforced polymer composites (QST-MA-17/18); TOP-MA-10 Reactive processing and compounding (QST-MA-19/20). Established directions dominate extrusion and molding; emerging directions include in-situ monitoring, defect/deformation suppression and digital twins for FRP manufacturing [CLM-MA00021]. Open question: can elementary-step models predict reactive twin-screw outcomes across scales (QST-MA-12)? Known limitation: short-shot formation in complex molds (CLM-MA00017) and thermoset recyclability (CLM-MA00022) — the latter is a documented constraint, not an open question.

## D. Research methods

- **Process experimentation (MTH-030):** extruder/molder trials measuring pressure, temperature and throughput; limitation — scale-specific, expensive to repeat.
- **Rheometry (MTH-026):** shear and extensional viscosity, first normal-stress difference; limitation — measurement rates may not span processing rates.
- **CFD and CFD-DEM (MTH-001, MTH-002):** simulation of screw channels, die flow and mold filling; limitation — constitutive-model uncertainty dominates predictions [CLM-MA00018].
- **Design of experiments / RSM (MTH-006):** optimize process windows; limitation — empirical correlations do not transfer across materials.
- **Mechanical characterization (candidate MTH addition):** tensile, flexural, fatigue and interfacial tests for FRPs; limitation — specimen preparation and porosity strongly affect results [CLM-MA00021].
- **LCA (MTH-031):** assess composite recycling routes; limitation — end-of-life data are sparse [CLM-MA00022].

## E. Technologies and engineering systems

Key technologies: single- and twin-screw extruders, reciprocating-screw injection molding machines, compression and blow molding presses, dies, calenders, fiber spinning lines, and lay-up/autoclave or resin-transfer equipment for FRPs [CLM-MA00015][CLM-MA00016][CLM-MA00025]. Registered vocabulary mapping: TEC-012 (3D printer) is *not* the primary technology here — it belongs to FLD-MA-08; PRC-010 (injection moulding) is the principal registered industrial process [CLM-MA00016].

```
pellets --> extruder (melting/pumping) --> compounding/mixing
       --> shaping: extrusion die | injection mold | compression mold
       --> cooling --> finishing --> part
FRP route: fibre preform + resin --> impregnation --> cure/consolidation --> part
```
*Schematic synthesis of SRC-MA0006 and SRC-MA0007; process logic, not a dimensioned flowsheet.*

## F. Industrial applications

**Established commercial:** extrusion of film, sheet, pipe, profile and wire coating; injection molding of complex parts; blow molding of containers; FRP in construction, automotive, aerospace and marine structures [CLM-MA00015][CLM-MA00016][CLM-MA00020][CLM-MA00050]. APP-008 (food packaging) is a major downstream use.

**Pilot/demonstration:** reactive compounding and in-situ monitoring/defect-suppression strategies for FRP manufacturing [CLM-MA00021][CLM-MA00024].

**Laboratory:** constitutive-model validation, short-shot prediction studies, FRP interfacial characterization, and recycling route screening [CLM-MA00017][CLM-MA00022].

no citable data in the consulted sources for plant capacities, cycle times or market volumes; none estimated. Barrier **documented in consulted sources**: thermoset FRP recyclability [CLM-MA00022]; high manufacturing cost and limited design guidelines for fibrous composites are noted in SRC-MA0051 but not quantified here.

## G. Current research and open problems

Open questions: predictive multi-scale compounding models (QST-MA-12), mold-flow morphology control (QST-MA-13), short-shot prediction limits (QST-MA-14), constitutive-model selection (QST-MA-15), FRP defect suppression (QST-MA-18). Known engineering limitations: thermoset recyclability [CLM-MA00022], short-shot formation [CLM-MA00017], and elastic die swell [CLM-MA00019]. Scale-up constraints arise because elementary steps are machine-specific in practice even if conceptually universal [CLM-MA00014].

## H. Recent developments and future directions

The 2nd edition of Tadmor & Gogos added blend/alloy microstructuring, twin-screw melting and chaotic mixing, reactive processing, devolatilization, compounding, CFD and online monitoring [CLM-MA00024] — a documented shift toward simulation and process integration. Recent FRP reviews emphasize key manufacturing technologies, defect/deformation suppression, in-situ monitoring and numerical simulation, with structure–function integration and digital twins named as future trends [CLM-MA00021]. Plausible future directions (**interpretation**): coupling processing models to product-performance models, and low-waste recycling of thermoset composites. No maturity levels are assigned by intuition.

## I. Learning and literature pathway

**Foundational textbooks:** Tadmor & Gogos, *Principles of Polymer Processing*, 2nd ed. (2006) [SRC-MA0006]; Denn, *Polymer Melt Processing* (2008) [SRC-MA0007]. **Reviews:** Cao et al. (2025) on FRP manufacturing key technologies [SRC-MA0008]; De et al. (2024) on FRP raw materials to recycling [SRC-MA0050]; Mahboubizadeh et al. (2024) [SRC-MA0051]. **Introductory path:** elementary steps (CLM-MA00014) → extrusion (CLM-MA00015) → molding (CLM-MA00016) → composites (CLM-MA00020). **Advanced path:** rheology (CLM-MA00018/00019), FRP process–structure link (CLM-MA00021), recycling constraint (CLM-MA00022).

## Cross-references and evidence

| Related ID | Relation type | Rationale |
|---|---|---|
| FLD-MA-01 | related_to | Supplies molar mass/branching that govern rheology |
| FLD-TF-05 | related_to | Rheology and complex-fluid foundations |
| FLD-RE-06 | related_to | Reactive processing overlaps polymerization reactors |
| FLD-MA-08 | related_to | Additive manufacturing is a distinct shaping route |
| PRC-010 | implemented_as | Injection moulding is the registered process for SUB-MA-02-02 |
| MTH-026, MTH-001, MTH-006, MTH-031 | uses_method | Rheometry, CFD, DoE, LCA |
| TEC-012 | related_to | 3D printing is a contrasting, not primary, technology here |

**Claim IDs used:** CLM-MA00014, CLM-MA00015, CLM-MA00016, CLM-MA00017, CLM-MA00018, CLM-MA00019, CLM-MA00020, CLM-MA00021, CLM-MA00022, CLM-MA00023, CLM-MA00024, CLM-MA00025.
