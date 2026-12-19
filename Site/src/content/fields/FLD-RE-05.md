---
id: FLD-RE-05
title: Microreactors and Process Intensification
domain: DOM-RE
domain_name: Reaction Engineering and Catalysis
taxonomy_version: "1.0"
status: PARTIAL
last_reviewed: 2026-12-12
source_count: 5
claim_count: 11
subfields_covered: 5
coverage_notes: "Two recent open-access reviews now provide quantitative transport metrics (surface-to-volume ratio up to 100000 m2/m3, Reynolds-number range, thin-film and Dean-vortex mechanisms), a review-cited continuous pilot capacity with purity, and scale-up strategies. PARTIAL remains honest: explicit microscale Nusselt/Sherwood correlation coefficients and two-phase flow-regime maps were still not retrieved (NO_CITABLE_DATA_FOUND); oscillatory-flow and modular-plant subfields remain conceptual; no named commercial plant capacity was verified."
---

# FLD-RE-05 — Microreactors and Process Intensification

## A. Overview and scope

This field studies reaction systems whose characteristic dimensions are small enough that transport distances shrink and surface-to-volume ratios become large. Its object of study is the *intensified reactor*: how geometry at the sub-millimetre to centimetre scale changes heat transfer, mass transfer, mixing, residence time and safety relative to conventional equipment [CLM-RE00039]. It overlaps `FLD-PS-06` (process integration and intensification at flowsheet level) and `FLD-EM-03` (microfluidic chips as analysis devices); a lab-on-chip used for analysis belongs to `FLD-EM-03`, while the same chip used as a production reactor belongs here.

The field matters because many hazardous, fast or highly exothermic reactions are limited by heat removal or mixing rather than by intrinsic chemistry; shortening transport paths changes what is feasible [CLM-RE00039] [CLM-RE00041]. Active development began in the 1990s, initially for chemical analysis, before migrating into synthesis and process applications [CLM-RE00044].

**Out of scope:** monolithic catalysts as materials (`FLD-RE-07`), conventional stirred-tank design (`FLD-RE-01`), separation intensification (`FLD-SE-05`, `FLD-PS-06`), and microfluidic sensing (`FLD-EM-03`).

## B. Scientific and engineering foundations

**Geometric cause → transport consequence.** For a channel with characteristic dimension d_h, the specific surface area scales approximately as 1/d_h; diffusion time scales as d_h^2/D and thermal equilibration time scales similarly. Hence smaller channels give faster mixing and heat transfer, and smaller reacting inventories [CLM-RE00039]. A typical microreactor dimension is 10^-2 to 10^1 mm [CLM-RE00040].

**Residence time and contact time become design variables.** In Fischer–Tropsch synthesis, the reactor must remove strongly exothermic heat while controlling contact time to limit chain growth and unwanted products. Reviews distinguish packed-bed from wash-coated microreactors and treat heat transfer, mass transfer, pressure drop, residence time and contact time as coupled design aspects [CLM-RE00041]. **Mechanism → consequence:** wash-coating puts catalyst on the wall, shortening diffusion distance but reducing catalyst inventory; packing increases inventory but adds pressure drop — so the two configurations trade transport against capacity.

**External-field coupling.** Microreactors can be combined with ultrasonication, electric fields or plasma to further enhance mixing and transport [CLM-RE00043]. This is a cross-link to `FLD-RE-03` activation mechanisms.

**Quantitative transport metrics (now sourced).** A 2021 review reports surface-to-volume ratios as high as 100000 m^2/m^3 in microstructured devices and Reynolds numbers typically in the range 100-500 for microreactor nanomaterial synthesis; shortened diffusion and conduction paths can reduce reaction times from hours to seconds [CLM-RE00075]. In ordinary laminar microchannels mixing relies on molecular diffusion, so geometry is used to create secondary flow: helical and meandering channels generate Dean vortices through centripetal force, which enhances both mass- and heat-transfer coefficients relative to straight channels [CLM-RE00079]. A spinning-disc contactor produces a thin film of 1-200 micrometres at 300-3000 rpm, giving rapid micromixing and system-specific particle-size reductions [CLM-RE00078].

> **no citable data in the consulted sources:** explicit microscale Nusselt/Sherwood correlation coefficients, quantitative two-phase flow-regime maps and standalone pressure-drop design equations were still not reproduced in the retrieved sources; they are not asserted here. The transport advantage is therefore supported at the level of geometry, dimensionless operating ranges and review-cached outcomes, not by a transferable correlation.

## C. Subfields and research topics

| Subfield (from `fields.json`) | Scope | Evidence status |
|---|---|---|
| `SUB-RE-05-01` microreactors | Capillary, chip and channel reactors | Well evidenced [CLM-RE00039] [CLM-RE00040] |
| `SUB-RE-05-02` monoliths | Structured channels with wall-coated catalyst | Mentioned in catalytic context [CLM-RE00041]; no dedicated data retrieved |
| `SUB-RE-05-03` spinning disc | High-gravity thin-film contactors | Review-level evidence: 1-200 micrometre film at 300-3000 rpm and a curcumin size comparison [CLM-RE00078] |
| `SUB-RE-05-04` oscillatory flow | Oscillatory baffled reactors | `no citable data in the consulted sources` in consulted sources |
| `SUB-RE-05-05` modular plants | Numbered-up distributed production | Conceptual only; bottlenecks documented [CLM-RE00042] |

Topics/questions: `TOP-RE-10` (`QST-RE-17`), `TOP-RE-11` (`QST-RE-18`, `QST-RE-19`).

**Open questions:** flow distribution across parallel channels (`QST-RE-18`) and long-term fouling/aggregation (`QST-RE-19`). **Established limitations:** manufacturing cost, stability and scale-up effects [CLM-RE00042].

## D. Research methods

- **Thermal and hydraulic characterization** (`MTH-030` reactor experimentation; `MTH-001` CFD): measure heat-transfer coefficients and pressure drop; limitation is that correlations from large channels do not transfer directly [CLM-RE00039] [CLM-RE00041].
- ** Residence-time and mixing characterization** (`MTH-030` tracer methods, linked to `FLD-RE-01`): short residence times require fast, low-dead-volume detection [CLM-RE00039].
- **Flow-regime visualization** (`MTH-001` CFD / imaging): segmented (gas–liquid, liquid–liquid) flows give recirculation that enhances mixing; specific quantitative maps — `no citable data in the consulted sources`.
- **Stability/aging tests** (`MTH-020` SEM/TEM for deposits, `MTH-030` long-duration operation): document aggregation and fouling [CLM-RE00042].

## E. Technologies and engineering systems

Technologies: capillary and chip microreactors, packed-bed and wash-coated microchannels, micromonoliths (`TEC-002` microreactor; `TEC-001` fluidized bed only where catalyst is fluidised, not typically in microchannels) [CLM-RE00041]. External-field coupling (ultrasound/electric/plasma) extends the technology set [CLM-RE00043].

Schematic (synthesised from cited reviews):

```
feed A + feed B -> micromixer -> microchannel reactor (heat sink adjacent)
   -> quench/separate -> product
   parallel repetition of identical units = numbering-up
```

Scale-up by repeating units rather than enlarging a single channel preserves the transport advantages but creates flow-distribution and manifold challenges [CLM-RE00042].

## F. Industrial applications

**Established commercial:** the consulted sources document application across chemical, pharmaceutical and food industries in general terms, including reactions, crystallization, extraction and emulsification [CLM-RE00039] [CLM-RE00043]. Named commercial plants with verified capacities were not retrieved — `no citable data in the consulted sources`. A review-cited continuous microreactor synthesis reports 9.3 kg/day of [BMIM]Br ionic liquid at above 99% purity [CLM-RE00076]; this is a published continuous-production example, not confirmed commercial capacity.

**Pilot/demonstration:** Fischer–Tropsch microreactor studies comparing packed-bed and wash-coated designs are the most concretely documented pilot-scale application in the consulted sources [CLM-RE00041]. Nanomaterial synthesis in microreactors is reviewed at laboratory-to-pilot scale [CLM-RE00043].

**Laboratory:** lab-on-chip origins, capillary reactors and segmented-flow synthesis [CLM-RE00044] [CLM-RE00039].

**Barriers documented:** high manufacturing cost of complex structures; insufficient long-term stability including particle aggregation in nanomaterial synthesis and high-viscosity feeds; scale-up limitations from scaling effects [CLM-RE00042].

## G. Current research and open problems

Open questions `QST-RE-17` to `QST-RE-19` concern geometry selection, numbering-up uniformity and degradation mechanisms. Established limitations are the documented cost/stability/scale-up barriers [CLM-RE00042]. Safety is improved by small inventory [CLM-RE00039], but no quantified hazard or regulatory data were retrieved — `no citable data in the consulted sources`.

## H. Recent developments and future directions

**Foundations:** microscale analysis systems from the 1990s and 2000s [CLM-RE00044].
**Recent research (5-10 years):** microreactor reviews covering reactions, crystallization, extraction and emulsification and external-field coupling [CLM-RE00043]; a 2021 open-access review of microreactors for nanomaterial synthesis supplies transport metrics, segmented-flow and spinning-disc mechanisms [CLM-RE00075] [CLM-RE00078] [CLM-RE00079]; a 2024 conference review covers numbering-up strategies, heat-transfer design principles and a continuous ionic-liquid production example [CLM-RE00076] [CLM-RE00077]; dedicated Fischer–Tropsch microreactor design review (2026) [CLM-RE00041].
**Latest advances:** the 2026 review's treatment of wash-coated versus packed-bed microreactors for syngas conversion [CLM-RE00041], and the 2024 review's discussion of sensors, automation and cost analysis as adoption barriers [CLM-RE00077].

Future directions, labelled as speculation: additive manufacturing of complex internal structures; autonomous self-optimising microreactor platforms (`FLD-EM-06`); integration of inline analysis for real-time quality control. Not presented as established.

## I. Learning and literature pathway

**Historical review:** *Advanced chemical processing using microspace* (2007) for the 1990s origins [CLM-RE00044] (SRC-RE0033).
**Recent reviews:** Wei et al., *Advanced Materials Technologies* (2026), for Fischer–Tropsch microreactor design [CLM-RE00041] (SRC-RE0031); *Chemical Engineering Science* review of microreactors in process intensification [CLM-RE00039] [CLM-RE00042] [CLM-RE00043] (SRC-RE0032); Hakke et al., *Nanomaterials* 11(1):98 (2021), transport metrics and spinning-disc/segmented-flow mechanisms [CLM-RE00075] [CLM-RE00078] [CLM-RE00079] (SRC-RE0057); Bugay et al., *Engineering Proceedings* 67(1):21 (2024), scale-up strategies and a continuous ionic-liquid case [CLM-RE00076] [CLM-RE00077] (SRC-RE0056).
**Introductory → advanced:** start from the 1/d_h geometric argument [CLM-RE00039], add the measured surface-to-volume and Reynolds-number ranges [CLM-RE00075], then compare packed-bed and wash-coated designs [CLM-RE00041], and finally analyse numbering-up, stability and cost constraints [CLM-RE00042] [CLM-RE00077].

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-RE-01` Reactor Design and Analysis | related_to | residence-time and contacting concepts [CLM-RE00039] |
| `FLD-RE-02` Heterogeneous Catalysis | related_to | wash-coated catalyst and diffusion path [CLM-RE00041] |
| `FLD-RE-03` Photocatalysis, Electrocatalysis and Plasma Catalysis | related_to | external-field coupling [CLM-RE00043] |
| `FLD-PS-06` Process Integration and Intensification | related_to | flowsheet-level intensification [CLM-RE00042] |
| `FLD-EM-03` Microfluidics and Lab-on-Chip | related_to | historical analysis devices [CLM-RE00044] |
| `TEC-002` microreactor | employs_technology | core technology [CLM-RE00039] |
| `MTH-001`, `MTH-030` | uses_method | CFD and reactor experimentation [CLM-RE00041] |
| `APP-003` light olefins | serves_application | syngas conversion context [CLM-RE00041] |

**Claim IDs used:** CLM-RE00039, CLM-RE00040, CLM-RE00041, CLM-RE00042, CLM-RE00043, CLM-RE00044, CLM-RE00075, CLM-RE00076, CLM-RE00077, CLM-RE00078, CLM-RE00079.
