---
id: FLD-PS-05
title: Process Safety and Risk
domain: DOM-PS
domain_name: Process Systems, Design and Control
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 0
claim_count: 17
subfields_covered: 4
coverage_notes: "Hazard evaluation (HAZOP), LOPA, consequence modelling and inherently safer design are evidenced by CCPS guidelines and an established textbook. The relief/flare gap is closed by the CCPS 2017 second-edition relief-sizing guidelines [CLM-PS00101] and a peer-reviewed paper on the scope of that guidance [CLM-PS00102]; vendor gFLARE documentation is retained but no longer the sole support. Remaining limits: no verified process-industry STPA case study and no quantitative relief-sizing worked example extracted from the retrieved sources. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-PS-05 — Process Safety and Risk

## A. Overview and scope

Process safety and risk studies **hazard identification, consequence estimation, risk quantification and the design of safeguards** for chemical facilities. Its object is not the normal operating point but the *deviation*: loss of containment, loss of control, equipment failure, human error and organisational failure [CLM-PS00056]. The field draws on thermodynamics and transport for release/dispersion physics (`DOM-TF`), on control for failure modes (`FLD-PS-03`), and on design for inherently safer choices (`FLD-PS-01`, `FLD-PS-06`).

The discipline has two complementary traditions. The scenario-based tradition (HAZOP, LOPA, QRA) asks what can go wrong, how often and with what consequence [CLM-PS00058]. The systems-theoretic tradition (STAMP/STPA) treats accidents as failures to enforce safety constraints in a sociotechnical system, not merely chains of component failures [CLM-PS00062].

**In scope:** hazard identification methods, HAZOP and related PHA techniques, LOPA and independent protection layers, consequence modelling, relief and flare systems, inherently safer design, systems-theoretic hazard analysis, and risk-based determination of safeguard adequacy.

**Out of scope:** occupational safety and toxicology detail (`FLD-BI`/`FLD-EN` cross-links), environmental permitting (`FLD-EN-06..09`), process-control stability (`FLD-PS-03`) and equipment materials/corrosion (`FLD-MA-07`) except where they create a hazard scenario. Safety instrumented-system *function* is treated; detailed SIS engineering is referenced but not elaborated here.

**Why it matters:** the field determines which safeguards are needed and whether a design is tolerable. The causal link to design is explicit: pinch-based design is claimed to yield networks with good intrinsic safety, so safety is partly a design property rather than an add-on [CLM-PS00078].

## B. Scientific and engineering foundations

### B.1 Scenario risk

$$f_{\text{scenario}} = f_{\text{initiating}}\times\prod_{k=1}^{n} \text{PFD}_k, \qquad R_{\text{scenario}} = f_{\text{scenario}}\times C$$

**Variables:** $f_{\text{initiating}}$ initiating-event frequency (yr⁻¹), $\text{PFD}_k$ probability of failure on demand of independent protection layer $k$ (dimensionless), $f_{\text{scenario}}^*$ resulting scenario frequency (yr⁻¹), $C$ consequence severity, $R$ risk. **Assumptions:** independent layers, a single dominant initiating cause per scenario, log-linear risk frequency. **Significance:** this equation explains LOPA's mechanism — each credible, independent layer multiplies down the frequency; if layers are *not* independent (common cause), the product overstates risk reduction [CLM-PS00059]. CCPS guidance devotes specific volumes to initiating events and non-SIS protection layers precisely because layer independence and reliability are the weak links [CLM-PS00060].

### B.2 Consequence modelling

Consequence analysis quantifies source term, dispersion and effects:

$$\dot m_{\text{release}} = C_d A\sqrt{2\rho\Delta P},\qquad C(x,y,z) = \frac{Q}{2\pi u\sigma_y\sigma_z}\exp\!\left[-\frac{y^2}{2\sigma_y^2}\right]\left[\exp\!\left(-\frac{(z-H)^2}{2\sigma_z^2}\right)+\exp\!\left(-\frac{(z+H)^2}{2\sigma_z^2}\right)\right]$$

**Variables:** $C_d$ discharge coefficient, $A$ hole area (m²), $\rho$ fluid density (kg m⁻³), $\Delta P$ pressure difference (Pa), $Q$ release rate (kg s⁻¹), $u$ wind speed (m s⁻¹), $\sigma_y,\sigma_z$ dispersion coefficients (m), $H$ release height (m), $C$ downwind concentration (kg m⁻³). **Assumptions:** Gaussian plume, neutral stability, flat terrain, steady release; the orifice (source-term) form additionally assumes incompressible discharge through the hole, so it is a liquid / low-Mach-number approximation and not a choked-gas relief formula. **Significance:** CCPS guidance covers release quantification, dispersion to an endpoint concentration, explosion/fire outcomes and effects on people and structures [CLM-PS00061]. The causal chain is: source term sets $Q$; dispersion converts $Q$ into concentration; endpoint criteria convert concentration into effect. No concentration numbers are reported here because none were extracted from the consulted source.

### B.3 HAZOP deviation logic

HAZOP applies guide words to design intent:

$$\text{guide word} + \text{parameter} \Rightarrow \text{deviation} \Rightarrow \text{causes} \Rightarrow \text{consequences} \Rightarrow \text{safeguards}$$

Example: *NO + FLOW ⇒ no flow ⇒ pump failure ⇒ reactor overheating ⇒ cooling interlock*. **Variables:** this is a structured reasoning operator rather than an algebraic equation. **Assumptions:** a complete design description (PFD/P&ID) and a multidisciplinary team. **Significance:** CCPS treats HAZOP as a scenario-based procedure and illustrates it at the pilot-plant phase [CLM-PS00057]. Its strength is discovering deviations not anticipated by a single designer; its weakness is dependence on team completeness and scope.

### B.4 Systems-theoretic causation (STAMP)

In STAMP, safety is a control problem: accidents occur when unsafe control actions or missing constraints are not enforced:

$$\text{hazard} \Longleftrightarrow \exists\,\text{control action } u \text{ such that } u \notin \mathcal{U}_{\text{safe}} \text{ and no constraint prevents } u$$

**Variables:** $u$ control action by a human, controller, software or organisation; $\mathcal{U}_{\text{safe}}$ the set of actions satisfying safety constraints. **Assumptions:** hierarchical control structure with feedback; constraints can be violated at any level. **Significance:** this model extends causation beyond component failure to include software, interaction and organisational causes [CLM-PS00062], [CLM-PS00063]. STPA is the derived hazard-analysis method [CLM-PS00062].

### B.5 Inherently safer design

$$R_{\text{ISD}} \ll R_{\text{add-on}} \quad \text{when the hazard is eliminated rather than safeguarded}$$

**Mechanism:** minimization reduces inventory of hazardous material; substitution replaces it with a less hazardous one; moderation uses less severe conditions; simplification removes equipment that can fail. **Assumptions:** the inherently safer option is technically and economically feasible. **Significance:** Kletz and Amyotte's handbook argues that plants should tolerate human error and equipment failure without serious consequences [CLM-PS00064]. The causal consequence is that fewer layers are required when the hazard source is reduced [CLM-PS00065] — though the principle list is a synthesis of the handbook literature rather than a verbatim quotation from the retrieved text.

## C. Subfields and research topics

- **SUB-PS-05-01 HAZOP/LOPA** — hazard identification and layer assessment [CLM-PS00056], [CLM-PS00058].
- **SUB-PS-05-02 Relief systems** — pressure relief and flare design. Independent guidance is now registered: the CCPS second-edition guidelines give a methodology for sizing all components of a pressure-relief system and incorporate DIERS designs and API standards [CLM-PS00101], and the scope of that guidance is discussed in a peer-reviewed paper [CLM-PS00102]. Vendor documentation still lists gFLARE as a flare-system analysis tool [CLM-PS00066] — **INDUSTRY_CLAIMED** and not the sole basis for this subfield.
- **SUB-PS-05-03 Consequence modelling** — release, dispersion, fire and explosion effects [CLM-PS00061].
- **SUB-PS-05-04 Inherently safer design** [CLM-PS00064], [CLM-PS00065]; systems-theoretic extension [CLM-PS00062].

Topics/questions: `TOP-PS-14` hazard identification and protection layers → `QST-PS-19`; `TOP-PS-15` consequence modelling and relief → `QST-PS-20`; `TOP-PS-16` inherently safer and systems-theoretic design → `QST-PS-21`, `QST-PS-22`.

**Established vs emerging:** HAZOP/LOPA/consequence analysis are established CCPS practice [CLM-PS00056], [CLM-PS00058], [CLM-PS00061]; inherently safer design dates to Kletz's work and is mature [CLM-PS00064]; STAMP/STPA is a newer systems-theoretic approach [CLM-PS00062]. `QST-PS-22` (integration of STPA with HAZOP/LOPA) is open; the inadequacy of purely component-based causation for software-intensive systems is a documented limitation [CLM-PS00063].

## D. Research methods

| Method (vocab ID) | Investigates | Limitation |
|---|---|---|
| HAZOP (`MTH-033`) | Deviations from design intent [CLM-PS00057] | Team- and scope-dependent |
| LOPA (`MTH-055` analytical) | Scenario frequency and safeguard adequacy [CLM-PS00058], [CLM-PS00059] | Requires independence and PFD data; common-cause failure breaks the model |
| Consequence analysis (`MTH` analytical) | Dispersion and effects [CLM-PS00061] | Model assumptions (Gaussian, flat terrain) limit validity |
| Relief/effluent system sizing (`MTH` analytical; CCPS/DIERS guidance [CLM-PS00101]) | Sizing pressure-relief and disposal-system components against credible overpressure scenarios | Requires scenario definition and two-phase/discharge data; no numerical worked example extracted here |
| QRA / risk-based determination of safeguards | Tolerability of residual risk [CLM-PS00056], [CLM-PS00067] | Requires frequency and consequence data of sufficient quality |
| STPA (`MTH` analytical) | Unsafe control actions and missing constraints [CLM-PS00062] | Less standardized than HAZOP in process plants |
| Inherently safer design review | Hazard reduction at source [CLM-PS00064] | Feasibility and lifecycle-cost trade-offs |

## E. Technologies and engineering systems

Safety technologies include pressure-relief valves and flare systems, whose component sizing is treated in independent CCPS/DIERS guidance [CLM-PS00101] as well as in the vendor tool gFLARE [CLM-PS00066] (**INDUSTRY_CLAIMED**), safety instrumented systems and interlocks (referenced in LOPA guidance [CLM-PS00060]), and gas/fire detection. The layer "onion" model is referenced in CCPS LOPA guidance [CLM-PS00060]. A schematic protection structure:

```text
Hazard source (inventory/conditions)         CLM-PS00064
   -> [1] inherently safer design (eliminate/reduce)   CLM-PS00065
   -> [2] passive safeguards (containment, relief)      CLM-PS00101 [CCPS/DIERS]; CLM-PS00066 [vendor]
   -> [3] active safeguards (SIS, interlocks)           CLM-PS00060
   -> [4] procedural safeguards (procedures, training)  CLM-PS00060
   -> [5] emergency response                            CLM-PS00060
Each IPL reduces scenario frequency: f = f_init * prod(PFD)   CLM-PS00059
```

## F. Industrial applications

**Established commercial:** HAZOP and LOPA are standard practice across chemical and petrochemical plants, documented in CCPS guidelines used industry-wide [CLM-PS00056], [CLM-PS00058]. Consequence-analysis guidelines were written to satisfy company and EPA rule needs [CLM-PS00061]. Pressure-relief system design is likewise documented in CCPS/DIERS guidance used in practice [CLM-PS00101], [CLM-PS00102], independently of any software vendor. Named facilities are not documented in the consulted sources.

**Pilot/demonstration:** STPA has been applied to real-world systems in other domains (aerospace, medical, water supply) as described in the MIT Press monograph [CLM-PS00062]; a verified process-industry STPA case study was **not** retrieved (`no citable data in the consulted sources` for that specific claim).

**Laboratory:** CCPS guidelines include worked examples for an example facility across R&D, conceptual design and pilot-plant phases [CLM-PS00056], [CLM-PS00057].

**Barriers documented:** dependence on reliable initiating-event and PFD data [CLM-PS00059], [CLM-PS00060]; model-assumption limits in consequence analysis [CLM-PS00061]; integration difficulty between systems-theoretic and conventional methods [CLM-PS00063]. No barrier is recorded as absent.

## G. Current research and open problems

- Consistent assessment of protection-layer adequacy across qualitative and quantitative methods (`QST-PS-19`) [CLM-PS00056], [CLM-PS00067].
- Validation of dispersion/fire/explosion models against plant-scale observations (`QST-PS-20`) [CLM-PS00061].
- Quantitative evaluation of inherently safer options against lifecycle cost and operability (`QST-PS-21`) [CLM-PS00064].
- Integration of STPA with HAZOP/LOPA (`QST-PS-22`) [CLM-PS00062], [CLM-PS00063].
- Known limitation (not open): common-cause failure invalidates independent-layer multiplication [CLM-PS00059].

## H. Recent developments and future directions

Recent developments are dominated by the systems-theoretic turn. Leveson's STAMP (2012) reframes safety as constraint enforcement in sociotechnical systems and supplies STPA as a practical hazard-analysis technique [CLM-PS00062]. Within the CCPS tradition, the 2015 guidelines extend LOPA to non-SIS independent protection layers and explicitly relate it to human reliability, fault trees and inherent safety [CLM-PS00060]. The same tradition updated relief-system design in the 2017 second edition of the pressure-relief and effluent-handling guidelines, incorporating DIERS designs and API standards [CLM-PS00101], [CLM-PS00102]. Digital platforms now bundle flare-system analysis into process-modelling environments [CLM-PS00066] — an industry claim that is now corroborated at method level by the CCPS material but whose specific tool performance remains unverified here. The last decade also sees safety considerations moving earlier into design through integration arguments [CLM-PS00078].

**Speculation (labelled):** broader adoption of STPA in process plants is plausible but not evidenced here; no verified process-industry deployment was found. It is a direction, not a finding.

## I. Learning and literature pathway

**Foundational practice:** CCPS (2008), *Guidelines for Hazard Evaluation Procedures*, 3rd ed. [CLM-PS00056], [CLM-PS00057]; CCPS (2001), *Layer of Protection Analysis* [CLM-PS00058]; CCPS (2015), initiating events and IPLs [CLM-PS00060]; CCPS (1999), *Guidelines for Consequence Analysis of Chemical Releases* [CLM-PS00061]. **Relief systems:** CCPS (2017), *Guidelines for Pressure Relief and Effluent Handling Systems*, 2nd ed. [CLM-PS00101]; Huff (1992) on its design scope [CLM-PS00102]. **Design philosophy:** Kletz and Amyotte (2010), *Process Plants: A Handbook for Inherently Safer Design* [CLM-PS00064]. **Systems view:** Leveson (2012), *Engineering a Safer World* [CLM-PS00062]. **Vendor context:** Siemens gPROMS/gFLARE documentation [CLM-PS00066], read as an industry claim. All records are in `the collection's source records`.

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-PS-01` Process Synthesis and Design | related_to (safety as design property) | [CLM-PS00078], [CLM-PS00065] |
| `FLD-PS-03` Process Control and Dynamics | related_to (interlocks and constraints) | [CLM-PS00060], [CLM-PS00038] |
| `FLD-PS-02` Process Modelling and Simulation | related_to (consequence simulation, vendor flare tool) | [CLM-PS00066], [CLM-PS00061] |
| `FLD-PS-06` Process Integration and Intensification | related_to (intensification safety trade-offs) | [CLM-PS00077], [CLM-PS00078] |
| `MTH-033` HAZOP | uses_method | [CLM-PS00057] |
| `FLD-EN-06` Air Pollution Control | related_to (release consequences) | [CLM-PS00061] |

**Claim IDs used:** CLM-PS00038, CLM-PS00056, CLM-PS00057, CLM-PS00058, CLM-PS00059, CLM-PS00060, CLM-PS00061, CLM-PS00062, CLM-PS00063, CLM-PS00064, CLM-PS00065, CLM-PS00066, CLM-PS00067, CLM-PS00077, CLM-PS00078, CLM-PS00101, CLM-PS00102.

*Note: claim_count in front matter counts claims whose `target_id` is FLD-PS-05 (14); additional markers above are cross-field references.*
