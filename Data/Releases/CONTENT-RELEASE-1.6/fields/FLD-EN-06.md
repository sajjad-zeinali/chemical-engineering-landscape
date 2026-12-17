---
id: FLD-EN-06
title: Air Pollution Control
domain: DOM-EN
domain_name: Energy, Environment and Sustainability
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 6
claim_count: 14
subfields_covered: 5
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All five assigned subfields are covered and the ten quality gates are met. NOx/SCR, particulate
  control and pollutant categories rest on EPA guidance; VOC abatement now has mechanism-level
  treatment and removal/efficiency ranges from a 2025 review (CLM-EN00080-CLM-EN00084), and
  continuous emission monitoring is anchored in 40 CFR Part 75 (CLM-EN00085-CLM-EN00086). No
  single cost or energy penalty is asserted, and the regulatory monitoring framework is explicitly
  distinguished from VOC abatement performance. No exhaustive search is claimed.
---

# FLD-EN-06 — Air Pollution Control

## A. Overview and scope

This field studies the **removal or transformation of gaseous and particulate emissions before they reach the atmosphere**, and the measurement systems that verify control performance. Its object is the control process and its reaction/separation mechanisms, not the atmospheric chemistry of pollutant formation (which is environmental science) and not the separations unit as a general object (FLD-SE-01..09). Thus an amine scrubber designed for CO₂ belongs to FLD-SE-02, whereas the same hardware designed for SO₂ removal from flue gas belongs here.

Assigned subfields: scrubbing (`SUB-EN-06-01`), filtration (`SUB-EN-06-02`), NOx/SOx control (`SUB-EN-06-03`), VOC abatement (`SUB-EN-06-04`) and monitoring (`SUB-EN-06-05`). EPA regulatory analysis treats volatile organic compounds, particulate matter, NOx and acid gases (primarily SO₂ and HCl) as distinct control categories for stationary sources [CLM-EN00037]. VOC abatement is now evidenced at mechanism and performance level by a 2025 review [CLM-EN00080][CLM-EN00083], while continuous monitoring is defined by 40 CFR Part 75 [CLM-EN00085].

**Out of scope:** indoor air quality, occupational exposure limits, greenhouse-gas capture (FLD-EN-05), and catalyst materials development as the primary object (FLD-RE-07). **Why it matters:** EPA fact sheets give new fabric-filter design efficiencies of 99–99.9% [CLM-EN00035], showing that mature particulate control can achieve very high removal; the harder problems lie in simultaneous multi-pollutant control (`QST-EN-26`).

## B. Scientific and engineering foundations

### 1. Selective catalytic reduction (SCR)

With ammonia as reductant, the principal reactions are

$$\mathrm{4NO + 4NH_3 + O_2 \rightarrow 4N_2 + 6H_2O}$$

$$\mathrm{6NO_2 + 8NH_3 \rightarrow 7N_2 + 12H_2O}$$

**Assumptions:** adequate temperature window and stoichiometric reductant; side reactions (SO₂ oxidation, NH₃ slip) are suppressed. **Significance:** SCR injects a reductant that reacts with NOx over a catalyst to give N₂ and water; the catalyst is exactly why SCR achieves greater NOx reduction than SNCR [CLM-EN00034]. The causal chain — catalyst lowers activation barrier → reaction proceeds at lower temperature → higher conversion — is the mechanism, not merely a list of acronyms.

### 2. Particulate collection efficiency

$$\eta = \left(1-\frac{C_{\text{out}}}{C_{\text{in}}}\right)\times 100\%$$

`C_in`, `C_out` are inlet/outlet particle concentrations (mass per volume). **Assumptions:** steady state, representative sampling. **Significance:** EPA reports 99–99.9% design efficiency for new fabric filters and 95–99.9% actual efficiency for older units [CLM-EN00035]. Note the distinction between *design* and *operating* efficiency — a key evidence-discipline point.

### 3. Filter-cake resistance and pressure drop

$$\Delta P = \mu\,u\,(R_m + R_c),\qquad R_c \propto \alpha_c\,\frac{M_c}{A}$$

`μ` gas viscosity, `u` superficial velocity (= Q/A), `R_m` medium resistance (m⁻¹), `R_c` cake resistance (m⁻¹), `α_c` specific cake resistance (m kg⁻¹), `M_c` deposited cake mass (kg). **Assumptions:** incompressible cake, laminar flow through the medium. **Significance:** much of the collection is performed by the accumulated dust cake, so cleaning (reverse-air, shaker or pulse-jet) trades retained efficiency against pressure drop [CLM-EN00059]. This explains both the high efficiencies [CLM-EN00035] and why cleaning cycle matters.

### 4. Acid-gas and VOC control (scope)

Wet scrubbing absorbs acid gases (SO₂, HCl) into an alkaline slurry. VOC control divides into separation/recovery (absorption, adsorption, condensation, membrane separation) and decomposition/conversion (catalytic oxidation, regenerative thermal or catalytic oxidation, photocatalysis, biodegradation) [CLM-EN00083]. EPA fact sheets list VOCs only as a regulatory category [CLM-EN00037]; the quantitative VOC figures below come from a dedicated 2025 review, not from those fact sheets.

### 5. Regenerative thermal and catalytic oxidation

RTO preheats waste gas through ceramic heat-storage beds, oxidises VOCs to CO₂ and H₂O above 780 °C, and stores the released heat for the next cycle; RCO replaces the bed near the oxidiser with catalyst so flameless oxidation proceeds at 250–400 °C via Eley–Rideal, Mars–van Krevelen or Langmuir–Hinshelwood surface pathways [CLM-EN00083]. **Assumptions:** adequate residence time and catalyst activity; sulfur/halogen poisoning and supplementary fuel are suppressed assumptions, not guaranteed field conditions. **Significance:** catalyst poisoning is why RCO avoids high temperature but needs clean feed, whereas RTO avoids catalyst waste at the cost of fuel — a causal trade-off, not merely a list of options [CLM-EN00082]. A two-chamber RTO study reached >96% removal at 750–950 °C with 1.5 min valve switching and 0.39 m s⁻¹ [CLM-EN00084]. Reported route efficiencies are 80–90% (absorption), >90% (membrane separation), 95–98% (catalytic combustion) and 60–90% (biodegradation); RTO exceeds 99% destruction with ~95% heat recovery [CLM-EN00080][CLM-EN00081].

### 6. Continuous emission monitoring

40 CFR Part 75 requires affected fossil-fueled units to operate CEMS for SO₂ mass emissions, NOx emission rate, CO₂ mass emissions, opacity and stack-gas volumetric flow, with certification and QA provisions [CLM-EN00085]. **Assumptions:** the rule applies to the named pollutants and units; it is not a general VOC monitoring mandate. **Significance:** compliance is verified by continuous, quality-assured measurement of regulated species, but the framework does not itself supply VOC abatement performance — that must be measured separately and compared with the abatement ranges above [CLM-EN00086].

## C. Subfields and research topics

| Subfield (ID) | Object | Evidence status |
|---|---|---|
| Scrubbing (`SUB-EN-06-01`) | Wet/dry acid-gas absorption | Category evidenced [CLM-EN00037]; performance NO_CITABLE_DATA_FOUND |
| Filtration (`SUB-EN-06-02`) | Fabric filters, ESPs, cyclones | Well evidenced [CLM-EN00035][CLM-EN00036][CLM-EN00059] |
| NOx/SOx control (`SUB-EN-06-03`) | SCR/SNCR, desulfurisation | SCR evidenced [CLM-EN00034] |
| VOC abatement (`SUB-EN-06-04`) | Oxidation/adsorption of organics | Mechanisms and performance ranges evidenced [CLM-EN00080][CLM-EN00083] |
| Monitoring (`SUB-EN-06-05`) | Emission measurement and compliance | Regulatory CEMS requirements evidenced [CLM-EN00085] |

**Topics:** `TOP-EN-12` (NOx control) — `QST-EN-23` (low-temperature SCR without ammonia slip — PARTLY_ADDRESSED) and `QST-EN-24` (poisoning-resistant catalysts — OPEN). `TOP-EN-13` (particulate, acid gas, VOC) — `QST-EN-25` (cake vs fabric control of fine particles — PARTLY_ADDRESSED) and `QST-EN-26` (simultaneous multi-pollutant removal — OPEN). `TOP-EN-22` (VOC abatement and continuous monitoring) adds `QST-EN-43` (poisoning-resistant low-temperature RCO catalyst — OPEN) and `QST-EN-44` (integrating monitoring data with oxidiser operation — OPEN). The 99–99.9% fabric-filter range [CLM-EN00035] and the >99% RTO destruction figure [CLM-EN00081] are *known engineering capabilities*, not open questions.

## D. Research methods

- **MTH-030 reactor experimentation** — bench/pilot SCR and scrubber tests [CLM-EN00034]. Limitation: synthetic gas mixtures omit real fly-ash poisoning.
- **MTH-029 breakthrough tests** — sorbent/VOC adsorber capacity. Limitation: humidity and competing species change breakthrough in flue gas.
- **MTH-021 XRD / MTH-019 XPS** — catalyst phase and surface poisoning after exposure. Limitation: post-mortem analysis cannot isolate individual deactivation causes.
- **MTH-027 chromatography** — speciated VOC and NOx/SOx measurement. Limitation: isokinetic sampling errors bias particulate results.
- **MTH-001 CFD** — flow distribution in ducts and scrubbers. Limitation: turbulence–chemistry interaction is simplified.
- **CEMS operation and quality assurance** — continuous measurement of regulated species under 40 CFR Part 75 [CLM-EN00085]. Limitation: the rule covers SO₂/NOx/CO₂/opacity/flow, not VOC speciation; abatement efficiency must be assessed separately [CLM-EN00086].

## E. Technologies and engineering systems

EPA's AP-42 guidance lists electrostatic precipitators, fabric filters, wet scrubbers and cyclone/multiclone collectors as the principal particulate devices [CLM-EN00036]. SCR/SNCR systems inject reductant upstream of a catalyst or high-temperature zone [CLM-EN00034]. VOC abatement trains use absorption/adsorption or, for high-flow industrial exhaust, RTO (>780 °C, ceramic beds) and RCO (250–400 °C, catalyst in the bed) [CLM-EN00081][CLM-EN00083]. *Schematic synthesis of EPA guidance and the 2025 VOC review:*

```text
Flue gas → [particulate device: ESP | fabric filter | cyclone] → [acid-gas scrubber]
         → [SCR with NH3 injection over catalyst] → stack monitoring
VOC stream → {absorption | adsorption | condensation | membrane} or {RTO | RCO} → stack monitoring
```

Ordering is illustrative; actual trains vary by source and pollutant. The diagram synthesises EPA fact sheets and is not a reproduced figure.

## F. Industrial applications

**Established commercial:** fabric filters, ESPs, wet scrubbers and SCR on utility boilers, incinerators and cement/kiln exhausts [CLM-EN00036][CLM-EN00034][CLM-EN00025]; RTO is described as a mainstream VOC control method [CLM-EN00083]. **Pilot/demonstration:** integrated multi-pollutant configurations are explored in EPA cost/guidance material but not assigned a maturity level here [CLM-EN00027]; two-chamber RTO operating data come from an experimental study [CLM-EN00084]. **Laboratory:** new SCR and VOC catalyst formulations, including perovskite and mixed-metal oxides [CLM-EN00083] (`QST-EN-24`, `QST-EN-43`). **Case study (documented):** EPA fabric-filter fact sheet gives the 99–99.9% design range [CLM-EN00035]; the 2025 review gives >99% RTO destruction with ~95% heat recovery [CLM-EN00081]. *Barriers:* catalyst poisoning by sulfur/halogens and supplementary-fuel demand are documented trade-offs [CLM-EN00082][CLM-EN00081]; no quantified cost or energy penalty was retrieved from EPA sources.

## G. Current research and open problems

Open questions: `QST-EN-23`–`QST-EN-26` and `QST-EN-43`–`QST-EN-44`. Established limitations: the design-vs-operating efficiency gap for fabric filters [CLM-EN00035], the catalyst requirement of SCR [CLM-EN00034], and the RTO/RCO trade-off between high-temperature fuel demand and catalyst poisoning [CLM-EN00082][CLM-EN00081]. Scale-up challenges include gas distribution and cleaning cycles in large baghouses [CLM-EN00059] and pressure/space penalties in three-chamber RTOs [CLM-EN00084]. Economic/regulatory constraints: EPA maintains separate cost reports for VOC, PM, NOx and acid-gas rules [CLM-EN00027]; specific cost values remain **NO_CITABLE_DATA_FOUND**, and the CEMS mandate is pollutant-specific [CLM-EN00086]. Safety constraints were not documented in the consulted sources — stated explicitly rather than assumed absent.

## H. Recent developments and future directions

EPA's 2019 emission-control chapter and fact sheets remain the authoritative engineering baseline [CLM-EN00034][CLM-EN00035], and EPA's 2024 cost/guidance page shows continuing regulatory attention to the four pollutant categories [CLM-EN00027]. A 2025 review documents the shift toward regenerative catalytic oxidation to cut VOC treatment temperature and fuel use [CLM-EN00081][CLM-EN00083], while 40 CFR Part 75 continues to define continuous monitoring for regulated species [CLM-EN00085]. **Interpretive future directions:** low-temperature poisoning-resistant catalysts (`QST-EN-24`, `QST-EN-43`) and simultaneous multi-pollutant control are plausible research directions tied to the open questions; they are not presented as demonstrated commercial trends.

## I. Learning and literature pathway

**Introductory/authoritative:** EPA *Emission Control Technologies* chapter (SRC-EN0024) for SCR/SNCR comparison. **Equipment detail:** EPA fabric-filter fact sheet (SRC-EN0025) and AP-42 Supplement E (SRC-EN0026) for device taxonomy. **Regulatory context:** EPA Cost Reports and Guidance page (SRC-EN0027) and 40 CFR Part 75 (SRC-EN0056) for continuous monitoring. **VOC abatement:** Yang et al., *Energies* 18(13):3430 (2025, SRC-EN0055) for RTO/RCO mechanisms and efficiencies. **Gap note:** no dedicated cost dataset was retrieved; adsorption fundamentals also live in FLD-SE-04 and soft-sensing methods in FLD-PS-07.

## Cross-references and evidence

| Related entity (ID) | Relation type | Reason |
|---|---|---|
| FLD-SE-02 / FLD-SE-04 / FLD-SE-05 | related_to | Home fields for absorption, adsorption and membrane units used in gas cleaning |
| FLD-RE-07 | related_to | Catalyst deactivation/poisoning as a materials object |
| FLD-PS-05 | related_to | Process safety and risk for emission-control systems |
| FLD-PS-07 | related_to | Monitoring, soft sensing and fault diagnosis |
| MTH-029, MTH-027, MTH-001 (vocab) | uses_method | Breakthrough tests, chromatography, CFD |
| TEC-004, TEC-013 (vocab) | employs_technology | Packed column, adsorbent contactor |
| APP-005 (vocab) | serves_application | Wastewater treatment is a different domain; air cleaning here has no dedicated APP ID in v1 |

**Claim IDs used:** CLM-EN00034, CLM-EN00035, CLM-EN00036, CLM-EN00037, CLM-EN00059, CLM-EN00080, CLM-EN00081, CLM-EN00082, CLM-EN00083, CLM-EN00084, CLM-EN00085, CLM-EN00086.
