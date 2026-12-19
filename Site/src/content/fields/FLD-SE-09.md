---
id: FLD-SE-09
title: Cryogenics and Industrial Gas Separation
domain: DOM-SE
domain_name: Separation Processes and Unit Operations
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 14
claim_count: 15
subfields_covered: 5
coverage_notes: "All five SUB-SE-09-* subfields are treated. Air separation, liquefaction and LNG-cold integration retain S1/S2 support; a 2022 NGL review, two helium-recovery simulation studies, a 2022 hydrogen-liquefaction review and a vendor ASU technical review now fill the previously thin NGL and light-gas areas. Remaining gaps: all NGL/helium quantitative figures are process-simulation or TEA outputs rather than operating-plant data, the ASU capacity/power figures are INDUSTRY_CLAIMED, and hydrogen evidence concerns liquefaction/isomer conversion rather than a cryogenic H2/other-gas fractionation train. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-SE-09 — Cryogenics and Industrial Gas Separation

## A. Overview and scope

Cryogenic separation cools gas mixtures until components condense or freeze at different temperatures, then rectifies them at low temperature; nitrogen and oxygen are separated at roughly $-160$ to $-190\,^\circ$C. A conventional double-column air separation unit (ASU) links a high-pressure and a low-pressure column through a condenser–reboiler to recover both products at high purity [CLM-SE00075]. The field also covers liquefaction/refrigeration cycles, LNG and natural-gas-liquid processing, light-gas separation and emerging cryogenic energy storage [CLM-SE00081][CLM-SE00083].

**Role in Chemical Engineering.** Low-temperature vapour–liquid equilibrium and thermodynamic properties come from `FLD-TF-03`; heat exchange and refrigeration from `FLD-TF-02` and `FLD-PS-06`; distillation theory from `FLD-SE-01`; adsorptive purification and non-cryogenic alternatives from `FLD-SE-04`; process simulation and control from `FLD-PS-02` [CLM-SE00084].

**Objectives.** (i) Meet oxygen/nitrogen purity and recovery at minimum specific power; (ii) supply refrigeration by throttling or expander work with a feasible cold box; (iii) integrate with the host plant's heat sinks (e.g. LNG regasification) [CLM-SE00082]; (iv) retain startup flexibility for variable power loads [CLM-SE00075].

**Boundaries and out of scope.** Ambient-temperature absorption (`FLD-SE-02`), solid adsorption (`FLD-SE-04`) and membrane gas separation (`FLD-SE-05`) are alternative technologies, not subfields of cryogenics. Hydrocarbon refining is `FLD-PI-05/06`; geological gas storage is outside Chemical Engineering here. Refrigeration for comfort or HVAC is not treated.

## B. Scientific and engineering foundations

### 1. Double-column rectification

Cryogenic air separation exploits the different boiling points and relative volatilities of nitrogen and oxygen at low temperature; the double column uses a condenser–reboiler to link the high- and low-pressure columns, with vapour from the high-pressure column condensing against boiling low-pressure-column liquid [CLM-SE00075]. **Mechanism:** nitrogen's lower boiling point makes it the light key, so rectification enriches the top in nitrogen and the bottom in oxygen; the coupled exchanger supplies both the high-pressure condensation duty and the low-pressure boilup, reducing external refrigeration demand.

### 2. Refrigeration: throttling versus expansion

Refrigeration for liquefaction is produced by throttling (Joule–Thomson/Linde–Hampson) and by isentropic expansion in a turbo-expander (Claude-type cycles); brazed plate-fin main heat exchangers and molecular-sieve purification of CO$_2$/H$_2$O are required before the cold box [CLM-SE00081]. With the Joule–Thomson coefficient $\mu_{JT}=(\partial T/\partial P)_H$, a positive $\mu_{JT}$ means a pressure drop lowers temperature; the turbo-expander instead extracts work and gives a larger temperature drop for a given pressure ratio. **Assumptions:** gas above inversion temperature for throttling; near-isentropic expansion. **Significance:** the two mechanisms trade equipment complexity and work recovery against simplicity and reliability. Purification is mandatory because CO$_2$ and water would freeze and plug the cold box.

### 3. Purity–energy penalty

Oxygen recovery drops sharply above about 97 mol% product purity because argon and oxygen have similar boiling points, requiring additional reflux and separation duty; the single-column configuration is therefore most attractive for 90–95 mol% O$_2$ applications [CLM-SE00080]. This is a thermodynamic boundary, not an equipment shortcoming.

### 4. Single-column alternative and its economics

A Praxair-style single-column ASU using partial air condensation and pre-separation in a bottom reboiler plus N$_2$-enriched vapour condensation in an upper reboiler produces 95.1 mol% O$_2$ at 15 bar with 0.53 kWh/Nm$^3$, reported as 14.5% below Linde's single-column design and 1.9% above the double-column design [CLM-SE00078]. The same study estimates about 19% lower hourly capital cost by eliminating the high-pressure column, with total hourly cost about 2.2% lower at a 20% capital fraction [CLM-SE00079]. **Assumptions:** simulation with a stated cost model; these are not commercial operating data [CLM-SE00078][CLM-SE00079].

### 5. Plant-level energy and capital context

In a low-carbon power plant the ASU can represent 10%–15% of gross power output, and in a conventional oxyfuel plant about 14% of total plant capital cost [CLM-SE00076]. Historical improvement has brought cryogenic ASU power consumption to nearly 250 kWh per tonne O$_2$ for typical modern double-column units [CLM-SE00077]. Define specific energy $e = W/\dot m_{O_2}$, with $W$ the compressor/refrigeration power and $\dot m_{O_2}$ oxygen production rate; oxygen recovery $R = \dot m_{O_2,\text{product}}/\dot m_{O_2,\text{air feed}}$. These are benchmark quantities, not guarantees for a given site.

### 6. LNG cold integration

Integrating a cryogenic ASU with LNG regasification cold is reported in one thermodynamic/economic study to reduce ASU power requirement by 8.04% and initial capital cost by 17.05%, with required LNG flow about 24.43% of the generated oxygen flow [CLM-SE00082]. **Mechanism:** LNG evaporation provides a low-temperature heat sink, lowering the required refrigeration work and allowing smaller cold-box equipment; transferability depends on the regasification profile and electricity price (`QST-SE-44`).

### 7. Technology selection and emerging storage

Reviews compare cryogenic distillation with non-cryogenic alternatives (ion-transport membranes, chemical/adsorptive cycles), selecting on purity, product slate, scale and degree of integration with the host plant — without ranking one as universally superior [CLM-SE00084]. Liquid air energy storage is an emerging cryogenic application in which off-peak electricity liquefies air and expansion later generates power; reviews compare it with compressed-air storage and stress thermal-energy-storage integration [CLM-SE00083].

### 8. NGL fractionation and helium recovery

Natural-gas liquids are recovered predominantly by cryogenic distillation because it integrates with LNG and nitrogen-rejection refrigeration; a 2022 assessment finds conceptual processes more energy-intensive and complex than commercial ones, and leaner NGL feeds more energy-intensive per unit product than rich feeds [CLM-SE00099]. **Mechanism:** cooling and expanding the gas condenses the heavier hydrocarbons, which are then rectified in a demethanizer; the overhead lean gas proceeds to nitrogen rejection or sale gas, and cold integration with the LNG train reduces external refrigeration duty [CLM-SE00099]. Helium remains in the lean stream and is recovered downstream: natural gas can contain up to 8 mol% helium, and simulated cold-box, single-column and double-column cryogenic fractionation configurations at 1400 MMSCFD give different optima — cold box maximising profit and column configurations maximising energy/emission savings [CLM-SE00100]. An integrated NGL-recovery/nitrogen-rejection/helium-extraction scheme removes the external propane refrigeration of a conventional plant and exploits the lower temperature of a single-column nitrogen rejecter to pre-cool the helium-extraction feed [CLM-SE00101]. All three quantitative statements come from simulation/TEA studies, not operating plants.

### 9. Hydrogen liquefaction and light-gas limits

Cryogenic hydrogen handling differs from other liquefaction because ortho–para conversion is exothermic and must be catalysed to reach the low-boiling para-rich state; current industrial liquefiers are about 32 t/day with projected scale-up beyond 100 t/day [CLM-SE00103]. **Mechanism:** continuous catalytic conversion integrated in the heat exchanger removes sensible and conversion heat together, improving exergy efficiency, but catalyst-bed pressure drop and incomplete conversion-kinetics models limit design [CLM-SE00103]. This is documented hydrogen cryogenic evidence at the liquefaction/conversion level; no cryogenic H2/other-gas fractionation performance dataset was found in the consulted register.

## C. Subfields and research topics

| Subfield ID | Name | Characteristic objects | Status |
|---|---|---|---|
| `SUB-SE-09-01` | air separation | double/single columns, condenser–reboiler, argon | Established, active |
| `SUB-SE-09-02` | LNG/NGL | liquefaction, regasification cold, NGL recovery | Established; NGL supported by a 2022 review [CLM-SE00099] |
| `SUB-SE-09-03` | liquefaction | Joule–Thomson, Claude, cold box | Established |
| `SUB-SE-09-04` | refrigeration cycles | turbo-expander, plate-fin exchangers, purification | Established, active |
| `SUB-SE-09-05` | helium/hydrogen | light-gas low-temperature separation | Simulation/review evidence [CLM-SE00100][CLM-SE00101][CLM-SE00103] |

**Research topics (objects of study).**

- `TOP-SE-25` Cryogenic air separation cycle design: double vs single column, purity–recovery trade-off, startup flexibility [CLM-SE00075][CLM-SE00080].
- `TOP-SE-26` Liquefaction, refrigeration and LNG cold integration [CLM-SE00081][CLM-SE00082].
- `TOP-SE-27` Beyond ASU: helium, hydrogen and cryogenic energy storage [CLM-SE00083].
- `TOP-SE-30` NGL fractionation and light-gas (helium/hydrogen) cryogenic recovery [CLM-SE00099][CLM-SE00100][CLM-SE00103].

**Representative research questions.** `QST-SE-41` (when single-column beats double-column once capital and flexibility count — partly addressed); `QST-SE-42` (control of multi-reboiler single-column units — open); `QST-SE-43` (cycle/cold-box scheme minimizing total work — partly addressed); `QST-SE-44` (transferability of LNG-cold savings — open); `QST-SE-45` (hybrid cryo-adsorptive light-gas separation — open); `QST-SE-50` (which NGL/He configuration minimises energy while retaining recovery and offshore compactness — partly addressed); `QST-SE-51` (ortho–para conversion and pressure-drop limits on hydrogen scale-up — partly addressed).

**Established vs emerging.** Double-column ASU and liquefaction cycles are established [CLM-SE00075][CLM-SE00081]; single-column designs are simulation-stage [CLM-SE00078]; LAES is emerging [CLM-SE00083]. NGL cryogenic recovery is established with recent review-level synthesis [CLM-SE00099]; helium and hydrogen figures are simulation/review-level rather than operating data [CLM-SE00100][CLM-SE00101][CLM-SE00103]. The purity penalty above ~97 mol% is a *known limitation* [CLM-SE00080]; single-column controllability is an *open question*. no citable data in the consulted sources for operating-plant quantitative helium, hydrogen or NGL separation performance in the consulted register.

## D. Research methods

- **Thermodynamic/economic process modelling** — compares ASU configurations on power, capital and total hourly cost [CLM-SE00078][CLM-SE00079][CLM-SE00082]; limitation: results are site- and assumption-specific.
- **Process simulation and dynamic analysis (`FLD-PS-02`)** — rectification and startup/control studies [CLM-SE00075]; limitation: property models at cryogenic conditions dominate results.
- **MTH-034 pinch analysis / exergy analysis** — targets cold-box heat integration and minimum work [CLM-SE00081]; does not size columns.
- **MTH-032 TEA** — converts power and capital differences into cost comparisons [CLM-SE00079]; sensitive to capital-fraction assumptions.
- **MTH-033 HAZOP** — identifies overpressure, freeze-out and oxygen-enrichment hazards; qualitative, not a performance predictor.

## E. Technologies and engineering systems

Double- and single-column ASUs; condenser–reboilers; brazed plate-fin main heat exchangers (`TEC-006` heat exchanger); Joule–Thomson valves; turbo-expanders; molecular-sieve purification beds (`TEC-013`); cold boxes; LNG regasification interfaces; LAES trains [CLM-SE00075][CLM-SE00081][CLM-SE00083].

Schematic synthesis of cited sources (not a plant drawing):

```
Air -> [filter/compressor] -> [molecular-sieve purification] -> [main heat exchanger] -> [cold box: rectification] -> O2 | N2 | Ar
LNG regasification -> [cold recovery] -> [ASU condenser/reboiler] -> reduced ASU work
Natural gas -> [cool/expand] -> [demethanizer: NGL] -> [nitrogen rejection] -> [He cold box / column] -> He
LAES: off-peak power -> [liquefaction] -> [liquid-air store] -> [expander] -> power
H2: [compression/precooling] -> [continuous catalytic ortho->para converter in HX] -> [expand/throttle] -> LH2
```

The causal chain is that purification prevents freeze-out, which permits the cold box to operate; cold-box integration determines refrigeration work, which dominates operating cost [CLM-SE00081][CLM-SE00076]. The NGL/helium line uses the same cold-cascade principle: hydrocarbon condensation precedes nitrogen rejection, and helium recovery exploits the coldest available stream [CLM-SE00099][CLM-SE00101]. The hydrogen line adds an exothermic isomer-conversion step inside the main exchanger, which couples conversion kinetics directly to heat-exchanger pressure drop [CLM-SE00103].

## F. Industrial applications

**Established commercial.** The double-column ASU is the benchmark configuration for large oxygen and nitrogen production, with modern specific energy near 250 kWh per tonne O$_2$ [CLM-SE00075][CLM-SE00077]. Cryogenic distillation remains the reference against which non-cryogenic alternatives are compared [CLM-SE00084]. A vendor technical review reports individual ASU oxygen capacities up to 65,000 Nm3/h and 0.364 kWh/Nm3 (about 255 kWh/t O2) at oxygen purity ≥99.6% [CLM-SE00102]; these are **INDUSTRY_CLAIMED** figures, consistent in magnitude with the independent benchmark but not an independent audit. Industrial hydrogen liquefiers are reported at roughly 32 t/day [CLM-SE00103]. No independently audited named-plant dataset was retrieved, so no site-specific guarantee is asserted.

**Pilot/demonstration and simulation.** Single-column configurations: the reported 95.1 mol% O$_2$ at 0.53 kWh/Nm$^3$ and the cost estimates are **simulation studies with cost estimation**, not commercial operating results [CLM-SE00078][CLM-SE00079]. LNG-cold integration is a single thermodynamic/economic case study [CLM-SE00082]. Helium recovery from LNG sale gas (cold box versus single/double columns at 1400 MMSCFD) and integrated NGL/nitrogen-rejection/helium extraction are **Aspen HYSYS simulation and TEA studies**, not operating plants [CLM-SE00100][CLM-SE00101]. The NGL review likewise compares conceptual, patented and commercial configurations without asserting a universal operating point [CLM-SE00099].

**Laboratory/emerging.** Liquid air energy storage is reviewed as an emerging application, with thermal-energy-storage integration emphasized [CLM-SE00083]. no citable data in the consulted sources for a commercial-scale LAES separation train in the consulted sources.

**Barriers documented.** ASU parasitic power of 10%–15% of gross output in low-carbon plants [CLM-SE00076]; the purity/argon penalty above ~97 mol% [CLM-SE00080]; control of multi-reboiler single-column units (`QST-SE-42`). Where no barrier was documented in the consulted sources, none is claimed.

## G. Current research and open problems

**Open questions:** `QST-SE-41`–`QST-SE-45` and `QST-SE-50`–`QST-SE-51`. Single-column viability depends on an unresolved capital/flexibility trade-off [CLM-SE00079], LNG-cold savings transferability is open [CLM-SE00082], hybrid cryo-adsorptive light-gas separation is speculative (`QST-SE-45`), the transferability of simulated NGL/He optima to operating plants is open [CLM-SE00099][CLM-SE00100], and hydrogen scale-up is constrained by conversion kinetics and exchanger pressure drop [CLM-SE00103].

**Established limitations (not open questions):** the argon-related purity penalty [CLM-SE00080], the need for feed purification before the cold box [CLM-SE00081], the ASU's large power/capital share in oxyfuel contexts [CLM-SE00076], and the extra work imposed by exothermic ortho–para conversion in hydrogen liquefaction [CLM-SE00103]. These are documented constraints, not questions under debate.

## H. Recent developments and future directions

**Foundations stratum.** Barron, *Cryogenic Systems* [SRC-SE0011] gives Linde–Hampson and Claude liquefaction, rectification-system design and LNG technology; Smith & Klosek (2001) [SRC-SE0016] provide the cycle-comparison framework still used to position cryogenic against non-cryogenic routes [CLM-SE00075][CLM-SE00081][CLM-SE00084].

**Recent-research stratum (≈2016–2026).** Cheng et al. (2021) [SRC-SE0030] quantify single-column performance, energy and cost [CLM-SE00076][CLM-SE00077][CLM-SE00078][CLM-SE00079][CLM-SE00080]. Ziabasharhagh et al. (2017) [SRC-SE0036] quantify LNG-cold integration savings [CLM-SE00082]. Burian & Dančová (2023) [SRC-SE0035] review CAES versus LAES [CLM-SE00083]. Qyyum et al. (2022) [SRC-SE0050] synthesise NGL recovery processes [CLM-SE00099]; Al-Sobhi et al. (2022) [SRC-SE0051] and Hamedi (2021) [SRC-SE0052] supply helium/NGL simulation and integration evidence [CLM-SE00100][CLM-SE00101]; Al Ghafri et al. (2022) [SRC-SE0054] review hydrogen liquefaction [CLM-SE00103].

**Latest stratum.** The most recent retrieved field-specific sources are the 2023 LAES comparison [SRC-SE0035] and the 2022 industrial/vendor ASU review [SRC-SE0053]; no citable data in the consulted sources for 2024–2026 original research specific to `FLD-SE-09` in the consulted register. Future directions — better single-column control, site-general LNG integration, hybrid cryo/adsorptive light-gas splits and larger hydrogen liquefiers — are stated as research questions or proposals, not as achieved commercial outcomes.

## I. Learning and literature pathway

**Foundations (any date).** Barron, *Cryogenic Systems*, 2nd ed., Oxford University Press, 1985 [SRC-SE0011]. Smith & Klosek, "A review of air separation technologies and their integration with energy conversion processes", *Fuel Processing Technology* 70(2), 115–134 (2001), doi:10.1016/S0378-3820(01)00131-X [SRC-SE0016]. Kister, *Distillation Design*, McGraw-Hill, 1992 — rectification fundamentals [SRC-SE0002]. Ruthven, *Principles of Adsorption and Adsorption Processes*, Wiley, 1984 — the purification beds before the cold box [SRC-SE0004].

**Recent research.** Cheng, Verma, Yang & Axelbaum, "Single-column cryogenic air separation: enabling efficient oxygen production with rapid startup and low capital costs", *Applied Energy* (2021), OSTI manuscript copy [SRC-SE0030]. Ziabasharhagh et al., "Optimal design and integration of a cryogenic ASU with LNG as heat sink" (2017) [SRC-SE0036].

**NGL, helium and hydrogen.** Qyyum et al., "State-of-the-art assessment of natural gas liquids recovery processes", *Energy* 238, 121684 (2022), doi:10.1016/j.energy.2021.121684 [SRC-SE0050]. Al-Sobhi et al., "Sustainable design and analysis for helium extraction from sale gas in liquefied natural gas production" (2022), doi:10.1016/j.jngse.2022.104599 [SRC-SE0051]. Hamedi, "An innovative integrated process for helium and NGL recovery and nitrogen removal", *Cryogenics* (2021), doi:10.1016/j.cryogenics.2020.103224 [SRC-SE0052]. Al Ghafri et al., "Hydrogen liquefaction: a review of the fundamental physics, engineering practice and future opportunities", *Energy & Environmental Science* 15, 2690–2731 (2022), doi:10.1039/D2EE00099G [SRC-SE0054]. Tamura, "History of Air Separation Unit Technologies Developed by TNSC", Taiyo Nippon Sanso Technical Report No. 41 (2022) — vendor commercial ASU context, INDUSTRY_CLAIMED [SRC-SE0053].

**Emerging applications.** Burian & Dančová, "CAES and LAES Technologies — A Comparison Review", *Processes* 11(11), 3061 (2023), doi:10.3390/pr11113061 [SRC-SE0035]. Ruthven, Farooq & Knaebel, *Pressure Swing Adsorption*, Wiley, 1993 — non-cryogenic gas-separation alternative [SRC-SE0005]. Jiang et al., *Nanoscale Advances* 4(9), 2077–2089 (2022) — MOF-based alternative routes [SRC-SE0018].

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-TF-03` | related_to | low-temperature VLE and relative volatility drive rectification [CLM-SE00075] |
| `FLD-SE-01` | related_to | cryogenic distillation is distillation at low temperature [CLM-SE00075] |
| `FLD-SE-04` | related_to | adsorptive/purification and non-cryogenic alternative routes [CLM-SE00084] |
| `FLD-PS-06` | related_to | cold-box heat integration and LNG heat sink [CLM-SE00082] |
| `TEC-006` | employs_technology | plate-fin main heat exchanger [CLM-SE00081] |
| `MTH-032` | uses_method | techno-economic comparison of ASU configurations [CLM-SE00079] |
| `APP-007` | serves_application | liquid air energy storage application tag [CLM-SE00083] |

**Claim IDs used:** CLM-SE00075, CLM-SE00076, CLM-SE00077, CLM-SE00078, CLM-SE00079, CLM-SE00080, CLM-SE00081, CLM-SE00082, CLM-SE00083, CLM-SE00084, CLM-SE00099, CLM-SE00100, CLM-SE00101, CLM-SE00102, CLM-SE00103.

**Uncertainty statement.** Single-column performance and cost figures are simulation results with stated model assumptions [CLM-SE00078][CLM-SE00079], and LNG-integration savings come from one site-specific study [CLM-SE00082]. NGL and helium figures are simulation/TEA outputs with differing configurations and feed bases [CLM-SE00099][CLM-SE00100][CLM-SE00101]; hydrogen figures concern liquefaction and isomer conversion, not a cryogenic H2/other-gas fractionation train [CLM-SE00103]; ASU capacity and specific-power figures are INDUSTRY_CLAIMED [CLM-SE00102]. No independently audited commercial plant operating dataset and no 2024–2026 field-specific literature were found; these gaps are recorded as `no citable data in the consulted sources` rather than estimated.
