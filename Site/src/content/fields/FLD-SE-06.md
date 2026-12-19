---
id: FLD-SE-06
title: Crystallization and Solid–Liquid Separation
domain: DOM-SE
domain_name: Separation Processes and Unit Operations
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 12
subfields_covered: 5
coverage_notes: "All five SUB-SE-06-* subfields are treated. A 2021 reactive-crystallisation review, a 2023 continuous-crystallisation review and a 2021 wash-solvent study now support precipitation, CSD control and washing/mother-liquor design rules that were previously marked NO_CITABLE_DATA_FOUND. Remaining gaps: no published full-scale plant CSD-control dataset, no universally transferable washing set-point (the quantified precipitation figures are paracetamol/solvent-specific), and no independent validation of microfluidic/CFD–CSD scale-up at production scale. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-SE-06 — Crystallization and Solid–Liquid Separation

## A. Overview and scope

Crystallization separates a solute from solution by creating a solid phase of controlled purity, size distribution, polymorph and habit; solid–liquid separation then recovers the crystals from the mother liquor. The driving force is supersaturation, and the resulting crystal size distribution (CSD) is set by nucleation, growth, breakage and aggregation — not by equilibrium alone [CLM-SE00049][CLM-SE00052][CLM-SE00054].

**Role in Chemical Engineering.** Solubility and activity models come from `FLD-TF-03`; heat and mass transfer and micromixing from `FLD-TF-02`; population-balance and dynamic models from `FLD-PS-02`. Downstream filtration, washing and drying belong to `FLD-SE-07`, and the CSD produced here directly controls that equipment's performance [CLM-SE00054]. Pharmaceutical manufacturing is the application context for polymorph and CSD specifications (`APP-006`).

**Objectives.** (i) Hit purity and polymorphic form; (ii) produce a CSD that filters, washes and dries acceptably; (iii) suppress uncontrolled primary nucleation through seeding and supersaturation management; (iv) integrate crystallization with upstream mixing and downstream solids handling rather than optimizing a single vessel [CLM-SE00050][CLM-SE00055].

**Boundaries and out of scope.** Mechanical dewatering and thermal drying are `FLD-SE-07`; reactive precipitation as a reaction-engineering problem is `FLD-RE-*`; chromatography-based bioseparations are `FLD-BI-*`. Melt and freeze crystallization are not developed separately in the consulted sources and are noted as a scope gap.

## B. Scientific and engineering foundations

### 1. Supersaturation as the driving force

Supersaturation is expressed as a concentration difference $\Delta c = c - c^*$, a ratio $S = c/c^*$, and a relative supersaturation $\sigma = S - 1$, where $c$ is the actual solute concentration and $c^*$ the equilibrium saturation concentration at the stated temperature [CLM-SE00049]. **Assumptions:** temperature and concentration basis must be fixed; otherwise $S$ and $\sigma$ are ambiguous. **Significance:** all nucleation and growth rates are functions of these quantities, so a change in cooling or anti-solvent addition rate propagates directly into the CSD.

### 2. Metastable zone and seeding

A solution must enter the metastable supersaturated region before nucleation occurs; within that zone existing crystals grow without significant new nucleation, which is why seeding can control CSD [CLM-SE00050]. **Mechanism:** a seed population provides surface for growth, consuming supersaturation before homogeneous nucleation can be triggered. Seed size, loading and addition time determine whether seeds dissolve, grow or are overwhelmed by spontaneous nucleation; optimal temperature profiles combine slow initial cooling to inhibit nucleation with faster late cooling to promote growth [CLM-SE00056]. In continuous MSMPR trains, stage number and residence time become the equivalents of the batch temperature profile: they set how supersaturation is distributed across stages, while temperature, anti-solvent addition, additives, mixing and wet milling give additional CSD handles [CLM-SE00091]. In-line PAT closes the loop by detecting deviations before they become off-specification product [CLM-SE00091].

### 3. Empirical nucleation kinetics and their limit

Mullin writes the apparent nucleation rate as

$$J = k_n\,(\Delta c_\text{max})^{n},$$

where $J$ is nucleation rate (number per volume per time), $k_n$ a kinetic prefactor, $\Delta c_\text{max}$ the maximum supersaturation experienced and $n$ an apparent order with no fundamental mechanistic meaning [CLM-SE00051]. **Assumptions:** fitted over a finite supersaturation range. **Engineering significance:** because $n$ is apparent, extrapolation outside the measured window is unreliable — a validity limit, not a fitting artefact.

### 4. Population balance for the CSD

Population-balance formulations describe CSD evolution by growth, convection, turbulence, nucleation, breakage and aggregation terms, coupled to mass, energy and momentum balances for the crystallizer [CLM-SE00052]. A schematic one-dimensional form is

$$\frac{\partial n(L,t)}{\partial t} + \frac{\partial [G(L)\,n]}{\partial L} = B - D + \text{convection/turbulence},$$

where $n(L,t)$ is the crystal number density per size interval, $L$ a characteristic crystal size, $G$ the size-dependent growth rate, $B$ the birth rate (nucleation/aggregation) and $D$ the death rate (breakage/dissolution). **Assumptions:** a chosen internal coordinate and closure for breakage/aggregation. **Significance:** it connects local supersaturation to the product-size distribution and is the rigorous alternative to eyeballing a batch curve.

### 5. CSD controls downstream performance

CSD strongly affects filtration and drying performance and product quality, including pharmaceutical bioavailability, so crystallization and solid–liquid separation cannot be designed independently [CLM-SE00054]. Fines that survive into the filter increase cake resistance; broad distributions give poor washing and uneven drying. This is a cross-unit causal relationship, not a secondary quality detail.

### 6. Beyond size: form and habit control

Modern crystallization texts explicitly treat polymorph and chiral-crystal control, micro- and macromixing, and computer-aided molecular design for habit-modifier selection, reflecting expansion beyond size-only objectives [CLM-SE00057]. Different solid forms can have different solubility and bioavailability, so form selection is a thermodynamic and kinetic problem, not a cosmetic one.

### 7. Reactive precipitation and the mixing–supersaturation coupling

When supersaturation is generated by a fast chemical reaction rather than by cooling, nucleation and growth occur on the same timescale as mixing. A 2021 review distinguishes near-instantaneous ionic reactions (including neutralisations) from covalent reactions whose key step has a measurable rate, and treats chiral resolution as a specific application of the coupling [CLM-SE00092]. **Mechanism:** micromixing controls how quickly a local feed plume is diluted; fast reactions therefore create local supersaturation peaks that set nuclei number and final size, so the apparent nucleation order measured in a well-mixed lab vessel is not transferable by contact-time scaling alone [CLM-SE00092][CLM-SE00051]. This converts precipitation from a "thin" subfield into a defined design problem: generation rate of supersaturation, local mixing time and crystal surface area must be co-designed.

### 8. Washing and mother-liquor removal as design rules

Washing displaces impurity-bearing mother liquor from the filter cake by displacement, resuspension or consecutive dilution; an effective wash solvent dissolves impurities, has low product solubility, is miscible with the mother liquor, has viscosity comparable to the crystallisation solvent, and is thermally stable and sufficiently volatile for drying [CLM-SE00093]. **Causal trade-off:** low product solubility protects yield but can make the wash an anti-solvent; in the tested paracetamol systems up to 90% of dissolved API and over 10% of dissolved impurities precipitated, producing agglomerates and defeating the purity objective [CLM-SE00093]. Staged wash solutions that reduce the solubility step change mitigate this failure mode; these numbers are system-specific and are design guidance, not plant specifications. Mother-liquor recycle or purge remains a yield–purity decision without a universal rule in the consulted sources.

## C. Subfields and research topics

| Subfield ID | Name | Characteristic objects | Status |
|---|---|---|---|
| `SUB-SE-06-01` | nucleation/growth | metastable zone, rate laws, seeding | Established, active |
| `SUB-SE-06-02` | CSD control | population balance, FBRM feedback, direct nucleation control | Active |
| `SUB-SE-06-03` | precipitation | rapid supersaturation, mixing-limited nucleation | Supported by a 2021 review [CLM-SE00092] |
| `SUB-SE-06-04` | washing | crystal-surface impurity removal, displacement | Supported by a 2021 wash-solvent study [CLM-SE00093] |
| `SUB-SE-06-05` | mother liquor | recycle/purge, yield–purity balance; wash-solvent compatibility | Partly supported [CLM-SE00093] |

**Research topics (objects of study).**

- `TOP-SE-16` Supersaturation, nucleation and growth kinetics [CLM-SE00049][CLM-SE00051].
- `TOP-SE-17` CSD control and process analytical technology — in-situ sensors, seeding and direct nucleation control [CLM-SE00053][CLM-SE00052].
- `TOP-SE-18` Crystallizer scale-up and downstream integration — micromixing, CFD–CSD, kinetic identification, polymorph specification [CLM-SE00055].
- `TOP-SE-28` Reactive precipitation and solid–liquid isolation design rules — reaction/mixing coupling, wash-solvent selection and mother-liquor removal [CLM-SE00092][CLM-SE00093].

**Representative research questions.** `QST-SE-26` (identify true kinetics at industrial supersaturation — open); `QST-SE-27` (is apparent nucleation order transferable — open); `QST-SE-28` (most reliable in-situ measurement for closed-loop CSD — partly addressed); `QST-SE-29` (fines removal by operating protocol alone — partly addressed); `QST-SE-30` (include upstream mixing and downstream constraints in design — open); `QST-SE-46` (co-design supersaturation generation and micromixing in fast precipitation — partly addressed); `QST-SE-47` (wash strategy that removes impurities without dissolution or re-precipitation at production scale — partly addressed).

**Established vs emerging.** Equilibrium/supersaturation concepts and population balances are established foundations [CLM-SE00049][CLM-SE00052]; feedback CSD control is an active research direction demonstrated at laboratory scale [CLM-SE00053], with continuous MSMPR stage count and PAT as newer design/control handles [CLM-SE00091]. Reactive precipitation now has a dedicated review rather than scope-level mention [CLM-SE00092]. The non-transferability of fitted nucleation order is a *known limitation* [CLM-SE00051]; how to obtain true kinetics is an *open question* (`QST-SE-26`). Qualitative wash-solvent design rules are supported [CLM-SE00093], but universal quantitative set-points for washing and mother-liquor removal are still no citable data in the consulted sources.

## D. Research methods

- **In-situ FBRM / direct nucleation control** — focused-beam reflectance feedback adjusts process variables to produce larger glycine crystals with narrower CSD and performs in-situ fines removal without an external loop; limitation: laboratory demonstration only [CLM-SE00053].
- **Anti-solvent wash screening (glass-vial and centrifuge-vial methods)** — maps solubility boundaries of mother liquor/wash-solvent mixtures and quantifies product and impurity precipitation; limitation: results depend on the specific solvent pair and do not by themselves give plant washing time [CLM-SE00093].
- **Continuous MSMPR stage/residence-time design with PAT** — distributes supersaturation across stages and monitors CSD and form in line; limitation: kinetic parameters remain system-specific [CLM-SE00091].
- **Population-balance modelling** — predicts CSD from kinetic closures; limitation: closures for nucleation and aggregation are uncertain [CLM-SE00052].
- **CFD–CSD simulations** — guide scale-up by resolving local supersaturation and mixing; limitation: not fully predictive because true nucleation and growth kinetics are hard to obtain [CLM-SE00055].
- **Microfluidic kinetic identification** — proposed for high-throughput measurement at high supersaturation; limitation: represents small volumes and may miss industrial micromixing [CLM-SE00055].
- **MTH-021 XRD / MTH-027 chromatography** — solid-form identification and solution-concentration assay; characterization, not control by themselves.
- **MTH-006 RSM/DoE** — screens temperature profile, seed loading and addition time; limited to the sampled domain [CLM-SE00056].
- **MTH-001 CFD** — resolves local mixing and supersaturation fields [CLM-SE00055].

## E. Technologies and engineering systems

Cooling, evaporative and anti-solvent crystallizers; MSMPR and draft-tube-baffled continuous vessels; seedaddition systems; in-situ FBRM probes; fines-removal loops; downstream filter, washer and dryer [CLM-SE00053][CLM-SE00054][CLM-SE00052]. Reference process `PRC-009` crystallization.

Schematic synthesis of cited sources (not a plant drawing):

```
Solution -> [dissolve / clarify] -> [crystallizer: supersaturation + seeds + mixing]
         -> slurry -> [solid-liquid separation] -> [washing] -> [drying] -> crystals
Mother liquor -> displaced by wash; recycle or purge (yield/purity trade-off; wash-solvent compatibility rule cited)
```

The washing and mother-liquor blocks are located in the flowsheet by the cited wash-solvent criteria — impurity solubility, low product solubility, miscibility, matched viscosity, thermal stability and volatility [CLM-SE00093] — but a universal quantitative wash ratio or recycle/purge specification is still `no citable data in the consulted sources` in the sources consulted for this collection.

## F. Industrial applications

**Established commercial.** Crystallization is a standard unit operation (`PRC-009`), and the pharmaceutical context for CSD and polymorph control is documented in the cited texts and control study [CLM-SE00054][CLM-SE00057]. Application tag `APP-006` pharmaceutical manufacturing.

**Pilot/demonstration.** no citable data in the consulted sources for a named pilot or commercial installation of direct nucleation control in the consulted sources; the retrieved demonstration is explicitly laboratory scale [CLM-SE00053].

**Laboratory.** Direct nucleation control on glycine [CLM-SE00053]; microfluidic kinetic identification and CFD–CSD scale-up studies [CLM-SE00055]; anti-solvent wash screening on paracetamol cakes [CLM-SE00093]. Continuous MSMPR and PAT strategies are reviewed as routes toward integrated drug-substance manufacture, but the retrieved demonstrations remain laboratory or review-level rather than named commercial installations [CLM-SE00091].

**Barriers documented.** True nucleation/growth kinetics are difficult to obtain, so CFD–CSD is not yet fully predictive [CLM-SE00055]; the apparent nucleation order has no fundamental meaning and limits extrapolation [CLM-SE00051]; downstream filtration and drying constrain the achievable CSD [CLM-SE00054]; an anti-solvent wash can precipitate product and impurities and re-agglomerate the cake [CLM-SE00093]. No plant-scale economic or yield figures were retrieved and none are asserted.

## G. Current research and open problems

**Open questions:** `QST-SE-26`–`QST-SE-30` and `QST-SE-46`–`QST-SE-47`. The most fundamental is how to identify true kinetics at industrial supersaturation [CLM-SE00055]; whether fines removal can be achieved by protocol alone at production scale is partly addressed [CLM-SE00053]; whether a wash can remove mother liquor without anti-solvent precipitation at production scale is only partly addressed by a single model compound [CLM-SE00093].

**Established limitations (not open questions):** apparent nucleation order without mechanistic meaning [CLM-SE00051]; non-predictive scale-up until kinetics are measured [CLM-SE00055]; CSD–downstream coupling [CLM-SE00054]; the incompatibility between low product solubility in the wash and avoidance of anti-solvent precipitation [CLM-SE00093]. Absence of universal quantitative washing or mother-liquor set-points is an evidence gap, not a claim that those operations are unimportant.

## H. Recent developments and future directions

**Foundations stratum.** Mullin's *Crystallization*, 4th ed. [SRC-SE0009] supplies supersaturation definitions, nucleation rate form, metastable-zone reasoning and industrial techniques [CLM-SE00049][CLM-SE00050][CLM-SE00051].

**Recent-research stratum (≈2016–2026).** The MIT/Braatz institutional manuscript [SRC-SE0033] formulates population balances with growth, convection, turbulence, nucleation, breakage and aggregation, and proposes microfluidic identification plus CFD–CSD scale-up [CLM-SE00052][CLM-SE00055]. A 2021 review gives reactive crystallisation a dedicated mechanistic treatment [SRC-SE0043][CLM-SE00092], a 2023 review covers continuous MSMPR design and PAT-based control [SRC-SE0042][CLM-SE00091], and a 2021 study supplies quantitative wash-solvent design rules [SRC-SE0044][CLM-SE00093]. The 2009 direct-nucleation-control study [SRC-SE0026] predates this window but remains the key retrieved experimental demonstration of feedback CSD control [CLM-SE00053].

**Latest stratum.** no citable data in the consulted sources for 2024–2026 original research specific to `FLD-SE-06` in the consulted register; the most recent field-specific sources are the 2023 continuous-crystallisation review and the 2021 wash-solvent study. Proposed directions — high-throughput kinetics, CFD–CSD and integrated upstream/downstream design — are stated as research directions [CLM-SE00055], not achieved industrial results.

## I. Learning and literature pathway

**Foundations (any date).** Mullin, *Crystallization*, 4th ed., Butterworth-Heinemann, 2001, doi:10.1016/B978-0-7506-4833-2.X5000-1 — solubility, nucleation, growth, industrial techniques and crystallizer design [SRC-SE0009]. Seader, Henley & Roper, *Separation Process Principles*, 3rd ed., Wiley, 2011 — crystallization in context [SRC-SE0001].

**Advanced.** Braatz Group (MIT), "Design of Crystallization Processes from Laboratory Research and Development to the Manufacturing Scale" (2019) — population balance (Eq. 1), CFD–CSD scale-up and microfluidic kinetic identification [SRC-SE0033].

**Original research (experimental control).** Abu Bakar, Nagy, Saleemi & Rielly, "The Impact of Direct Nucleation Control on Crystal Size Distribution in Pharmaceutical Crystallization Processes", *Crystal Growth & Design* 9(3), 1378–1384 (2009), doi:10.1021/cg800595v [SRC-SE0026].

**Recent reviews and original research.** Eren, Civati, Ma, Gamekkanda & Myerson, "Continuous crystallization and its potential use in drug substance Manufacture: A review", *Journal of Crystal Growth* (2023), doi:10.1016/j.jcrysgro.2022.126958 — MSMPR stage design, PAT and plug-flow crystallisation [SRC-SE0042]. McDonald et al., "Reactive crystallization: a review", *Reaction Chemistry & Engineering* 6(3), 364–400 (2021), doi:10.1039/D0RE00272K — precipitation, ionic/covalent systems, chiral resolution and control [SRC-SE0043]. Shahid, Sanxaridou, Ottoboni, Lue & Price, "Exploring the Role of Anti-solvent Effects during Washing on Active Pharmaceutical Ingredient Purity", *Org. Process Res. Dev.* 25(4), 969–981 (2021), doi:10.1021/acs.oprd.1c00005 — wash-solvent selection and mother-liquor removal [SRC-SE0044].

**Gap.** no citable data in the consulted sources for a recent review or dataset giving universally transferable numeric wash ratios, recycle/purge specifications or plant-scale CSD-control results within the consulted SE register; the learning pathway therefore uses the recency above only for qualitative design rules.

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-TF-03` | related_to | solubility, supersaturation and solid-form thermodynamics [CLM-SE00049] |
| `FLD-TF-02` | related_to | micromixing and heat/mass transfer set local supersaturation [CLM-SE00055] |
| `FLD-SE-07` | related_to | CSD controls filtration, washing and drying [CLM-SE00054] |
| `FLD-PS-02` | uses_method | population-balance and dynamic crystallizer models [CLM-SE00052] |
| `PRC-009` | implemented_as | crystallization process [CLM-SE00054] |
| `APP-006` | serves_application | pharmaceutical manufacturing application tag [CLM-SE00057] |
| `MTH-001` | uses_method | CFD–CSD scale-up [CLM-SE00055] |

**Claim IDs used:** CLM-SE00049, CLM-SE00050, CLM-SE00051, CLM-SE00052, CLM-SE00053, CLM-SE00054, CLM-SE00055, CLM-SE00056, CLM-SE00057, CLM-SE00091, CLM-SE00092, CLM-SE00093.

**Uncertainty statement.** Evidence remains uneven: the foundational text and 2009 control study are supplemented by an institutional manuscript and three recent (2021–2023) sources, two of which are reviews. Kinetic fits are apparent rather than mechanistic [CLM-SE00051], scale-up is explicitly not fully predictive [CLM-SE00055], and washing percentages come from one model compound and specific solvent pairs [CLM-SE00093]. No plant-scale CSD-control dataset, no universal quantitative washing or mother-liquor set-point and no 2024–2026 field-specific literature were found; these are recorded as `no citable data in the consulted sources` and are not inferred from analogy.
