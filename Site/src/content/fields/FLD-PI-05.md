---
id: FLD-PI-05
title: Refining, Petrochemicals and Gas Processing
domain: DOM-PI
domain_name: Petroleum, Minerals and Heavy Process Industries
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 3
claim_count: 17
subfields_covered: 3
coverage_notes: "All three assigned SUB-PI-05 subfields covered. Distillation, FCC and gas sweetening have direct textbook/review evidence; catalytic reforming as a named sub-process has NO_CITABLE_DATA_FOUND for a dedicated source in this batch and is not given invented operating data. Temperature figures are textbook/review values for the cited units, not universal design rules."
---

# FLD-PI-05 — Refining, Petrochemicals and Gas Processing

## A. Overview and scope

This field covers the downstream conversion and conditioning of hydrocarbons: separating crude oil into fractions, converting heavy fractions into lighter, higher-value products, removing acid gases, and routing refinery streams into petrochemical production. Its object of study is the *process sequence and the reaction/separation mechanisms inside it*, not the underground occurrence of the feed (`FLD-PI-01`) or the molecular genetics of the organic matter (`FLD-PI-03`) [CLM-PI00069][CLM-PI00070][CLM-PI00076].

Objectives are to: (i) choose a separation/conversion sequence for a given crude slate; (ii) understand catalyst activity, selectivity and deactivation; (iii) meet product specifications for pipeline gas and LNG; (iv) minimise solvent regeneration energy and corrosion; and (v) exploit the refinery–petrochemical interface for light-olefin production [CLM-PI00079][CLM-PI00072][CLM-PI00081][CLM-PI00084]. The field matters industrially because it supplies essentially all transport fuels and a large share of the olefin feedstocks of the polymer industry [CLM-PI00071].

**Boundaries and neighbours.** Separation fundamentals (distillation, absorption, stripping) are `FLD-SE-01` and `FLD-SE-02`; this field applies them to hydrocarbon systems. Catalyst synthesis and deactivation mechanisms are `FLD-RE-02` and `FLD-RE-07`. Conversion of *residue and heavy oil specifically* as low-value feed is the primary object of `FLD-PI-06`, cross-referenced here [CLM-PI00074]. Shale-derived gas treatment and underground storage belong to `FLD-PI-07`.

**Explicitly out of scope:** crude-oil generation and source-rock evaluation (`FLD-PI-03`), upstream production and EOR (`FLD-PI-01`, `FLD-PI-02`), and general process-control or optimisation method development (`FLD-PS-03`, `FLD-PS-04`).

## B. Scientific and engineering foundations

### B.1 Distillation and the volatility basis of crude fractionation

Atmospheric and vacuum distillation separate crude into LPG, gasoline, naphtha, kerosene and diesel; fractions boiling above about 344 °C require thermal or catalytic conversion [CLM-PI00069]. The separation rests on relative volatility

$$
\alpha_{ij} = \frac{y_i/x_i}{y_j/x_j} \approx \frac{K_i}{K_j}
$$

where $y_i$ and $x_i$ are vapour and liquid mole fractions of components $i$ and $j$, and $K_i$ is the vapour–liquid equilibrium ratio. **Assumptions:** near-ideal local VLE, constant relative volatility over the column section. **Significance:** $\alpha$ near unity means many stages and high reflux; vacuum distillation lowers boiling temperatures so that heavy molecules vaporise before thermally cracking. The ~344 °C cut point is a source-stated boundary, not a universal design rule [CLM-PI00069].

### B.2 Fluid catalytic cracking: riser, regenerator and zeolite chemistry

FCC converts heavy gas oil, vacuum gas oil and residue into naphtha, olefin gases and other products and is described as the most important refinery conversion process [CLM-PI00070]. It uses a zeolite catalyst in a riser-reactor/regenerator configuration and produces the majority of the world's gasoline plus an important fraction of propylene for polymers [CLM-PI00071]. Cracking rates rise steeply with temperature and an Arrhenius form $k=A\exp(-E_a/RT)$ is the standard kinetic description; with $k$ [s⁻¹], $A$ [s⁻¹], $E_a$ [J mol⁻¹], $R$ [J mol⁻¹ K⁻¹] and $T$ [K]. **Assumption:** a single effective cracking rate constant — real FCC feedstock cracking is a distribution of reactions. **Significance:** the heat balance is coupled — exothermic coke combustion in the regenerator supplies the endothermic cracking heat in the riser, which is why the two vessels are configured together [CLM-PI00071]. Textbook operating temperature for the cited FCC unit is approximately 500–600 °C with zeolite, silica or alumina catalyst [CLM-PI00075].

Commercial history is retained on its own merits: catalytic cracking was commercialised in 1936 by Eugene Houdry as a fixed-bed process, and FCC in 1942, later displacing fixed and moving beds [CLM-PI00073].

### B.3 Catalyst deactivation as a causal chain

Vanadium, iron and nickel poisons plus steam deactivation alter the three-dimensional structure and accessibility of FCC catalyst materials; this motivates hierarchical-pore and rare-earth/phosphorus modification research [CLM-PI00072]. The causal chain is: *feed metals deposition → pore blockage/destruction and loss of acid-site accessibility → reduced cracking selectivity and metals-catalysed dehydrogenation → more coke and dry gas*. Catalyst maintenance is therefore a feed-quality and process-selection problem, not only a materials problem [CLM-PI00072].

### B.4 Hydrogen balance: cracking versus hydrocracking

Hydrocracking is a hydrogen-addition route producing saturated, low-sulfur middle distillates, whereas catalytic cracking and coking are carbon-rejection routes [CLM-PI00074]. The distinction is a hydrogen balance: carbon rejection removes a hydrogen-poor coke/pitch stream and leaves a hydrogen-deficient product slate; hydrogen addition supplies $H_2$ to saturate aromatic rings and remove heteroatoms. **Engineering significance:** the choice sets hydrogen consumption, Middle-distillate yield and residue disposal, and is revisited in `FLD-PI-06` [CLM-PI00085].

### B.5 Amine gas sweetening: equilibrium, regeneration and specifications

Gas sweetening contacts sour gas countercurrently with an alkanolamine solution in an absorber, regenerates the rich solvent in a stripper and recycles lean solvent [CLM-PI00076]. A representative acid-gas loading reaction for a primary amine is

$$
\mathrm{RNH_2 + H_2S \rightleftharpoons RNH_3^{+} + HS^{-}}
$$

**Assumptions:** equilibrium-controlled absorption, aqueous solution, negligible heat-integrated side reactions in this illustrative form. **Significance:** the reversible ionic reaction means the rich solvent can be stripped by heating; primary (MEA) and secondary (DEA) amines are more reactive, whereas tertiary (MDEA) and sterically hindered (AMP) amines are less reactive but more H₂S-selective through bicarbonate chemistry and steric hindrance [CLM-PI00080]. Aqueous MEA at 30 wt% is the most common large-scale agent; MDEA, AMP and piperazine are also widely used [CLM-PI00077].

Regeneration duty is estimated at not less than 3.3 GJ per tonne of captured CO₂ under optimal conditions — the dominant cost driver, caused by reaction endothermicity and the heat capacity of water [CLM-PI00078]. Product specifications drive the design: pipeline-quality gas typically requires CO₂ reduced to 2–4 mol% and H₂S to 6–7 mg/m³, while LNG requires CO₂ below 50 ppm [CLM-PI00079]. A textbook unit shows absorption near 40 °C and steam regeneration at roughly 90–120 °C; this figure is figure-based and rated MEDIUM [CLM-PI00082]. After amine washing, a de-ethaniser separates methane/ethane from propane/butanes before mercaptan removal [CLM-PI00083].

## C. Subfields and research topics

| Subfield ID | Name | Treatment and evidence |
|---|---|---|
| SUB-PI-05-01 | Distillation/cracking/reforming | Fractionation, FCC, hydrocracking; catalytic reforming not separately evidenced [CLM-PI00069][CLM-PI00070][CLM-PI00074] |
| SUB-PI-05-02 | Gas sweetening | Amine absorber–stripper, solvent classes, duty and specifications [CLM-PI00076][CLM-PI00077][CLM-PI00079] |
| SUB-PI-05-03 | Petrochemical intermediates | FCC light olefins, propylene/butylene, refinery–petrochemical bridge [CLM-PI00071][CLM-PI00084] |

**Research topics.** `TOP-PI-18` Fluid catalytic cracking and zeolite catalysts [CLM-PI00070][CLM-PI00072]; `TOP-PI-19` Distillation, hydrocracking and conversion balance [CLM-PI00069][CLM-PI00074]; `TOP-PI-20` Gas sweetening and acid-gas removal [CLM-PI00076][CLM-PI00080]; `TOP-PI-21` Petrochemical intermediates from refining [CLM-PI00084][CLM-PI00071].

**Open questions.** `QST-PI-020` How can zeolite stability/accessibility be preserved while raising propylene yield on heavier, metal-containing feed? [CLM-PI00072]; `QST-PI-021` What conversion sequence minimises hydrogen use while meeting middle-distillate sulfur specs for a given crude slate? [CLM-PI00074][CLM-PI00085]; `QST-PI-022` Which solvent formulations lower regeneration duty below conventional MEA without losing H₂S selectivity? [CLM-PI00078][CLM-PI00080]; `QST-PI-023` How does higher FCC severity for olefins affect gasoline yield, catalyst life and refinery economics? [CLM-PI00071][CLM-PI00084].

**Established vs emerging.** Established: crude distillation, FCC, amine sweetening, hydrocracking and de-ethaniser operations [CLM-PI00069][CLM-PI00070][CLM-PI00076][CLM-PI00083]. Emerging: hierarchical-pore/reaction-tailored zeolite catalysts, phase-change and hybrid solvents, and deliberate refinery–petrochemical integration [CLM-PI00072][CLM-PI00081][CLM-PI00084]. An *open question* (severity/selectivity trade-off) is distinct from a *known limitation* (regeneration duty ≥3.3 GJ/t CO₂ with conventional amines) [CLM-PI00078].

## D. Research methods

| Method (vocabulary ID) | What it investigates | Principal limitation |
|---|---|---|
| Process simulation / flowsheeting (`MTH-001`-adjacent) | Conversion sequence, heat and hydrogen balance | Needs reliable VLE and kinetic parameters [CLM-PI00069] |
| Catalyst characterisation — XRD, SEM/TEM, BET (`MTH-021`, `MTH-020`, `MTH-025`) | Zeolite structure, accessibility, metal deposition | Ex-situ measurements may not reflect working regenerator/riser state [CLM-PI00072] |
| Reactor experimentation (`MTH-030`) | FCC conversion, selectivity, deactivation rate | Feed-specific; pilot units differ from commercial risers [CLM-PI00070] |
| Acid-gas absorption/stripping tests (`MTH-029`-adjacent) | Solvent loading, selectivity, regeneration duty | Bench data may not transfer to column hydraulics [CLM-PI00076][CLM-PI00078] |
| Chromatography (`MTH-027`) | Product slate, sulfur specification, mercaptans | Requires representative sampling and calibration [CLM-PI00079] |
| Thermodynamic/VLE analysis (positional) | Relative volatility, column feasibility | Approximate $\alpha$ breaks down for azeotropic or highly non-ideal systems |

## E. Technologies and engineering systems

Principal systems are atmospheric and vacuum distillation columns, riser–regenerator FCC units, hydrocrackers, amine absorbers and strippers with heat exchangers, de-ethanisers, mercaptan-removal units and Claus-type sulfur recovery (the latter is referenced here only as a conventional downstream sequence element; no dedicated source in the sources consulted for this collection documents it, so no claim is made). Cross-cutting IDs: `TEC-004` packed column for absorber/stripper contact, `TEC-006` heat exchanger for regeneration/solvent heat recovery, and `TEC-014` digital-twin platforms for refinery optimisation.

**Schematic synthesis of cited sources** (based on [CLM-PI00069][CLM-PI00071][CLM-PI00076][CLM-PI00083][CLM-PI00084]):

```mermaid
flowchart LR
  A[Crude oil] --> B[Atmospheric / vacuum distillation]
  B --> C[LPG, gasoline, naphtha, kerosene, diesel]
  B --> D[Heavy gas oil / VGO / residue]
  D --> E[FCC riser + regenerator]
  E --> F[Naphtha + propylene/butylene -> petrochemicals]
  D --> G[Hydrocracking: hydrogen addition]
  G --> H[Low-sulfur middle distillates]
  I[Sour gas] --> J[Amine absorber]
  J --> K[Rich solvent -> stripper -> lean recycle]
  J --> L[De-ethaniser -> mercaptan removal]
```

## F. Industrial applications

- **Established commercial:** crude distillation, FCC, amine gas sweetening, hydrocracking and de-ethaniser sequences are long-running commercial operations [CLM-PI00069][CLM-PI00070][CLM-PI00076][CLM-PI00083]. FCC commercial history dates to 1936/1942 [CLM-PI00073].
- **Pilot/demonstration:** hierarchical-pore/phosphorus/rare-earth-modified zeolite catalysts and phase-change or hybrid amine solvents are researched alternatives with laboratory and some field evaluation, not default replacements [CLM-PI00072][CLM-PI00081].
- **Laboratory:** catalyst deactivation testing, solvent screening and VLE measurement [CLM-PI00072][CLM-PI00077][CLM-PI00080].
- **Industrial processes (`PRC`):** `PRC-003` (distillation) and `PRC-002` (hydrocracking) are the assigned IDs; FCC and amine treating are handled as refinery operations rather than invented PRC IDs. Relevant application tag: `APP-003` light olefins via FCC propylene/butylene [CLM-PI00084]; `APP-002` CO₂ utilisation is a downstream CCUS question (`FLD-EN-05`), not a gas-plant product [CLM-PI00078].

## G. Current research and open problems

**Open questions:** zeolite accessibility/stability under heavier feeds and higher olefin severity [CLM-PI00072][CLM-PI00084]; conversion-sequence optimisation across crude slates [CLM-PI00074]; lower-duty amine or hybrid solvents preserving H₂S selectivity [CLM-PI00078][CLM-PI00080]; flexibility of the refinery–petrochemical interface [CLM-PI00071].

**Established limitations:** metal poisoning and steam deactivation degrade FCC catalysts [CLM-PI00072]; amine processes suffer solvent degradation, volatility losses, corrosion and high energy demand [CLM-PI00081]; ≥3.3 GJ/t CO₂ regeneration duty is a documented cost driver [CLM-PI00078]; the 500–600 °C and 40/90–120 °C figures are unit-specific [CLM-PI00075][CLM-PI00082]. No dedicated catalytic-reforming source was retrieved — `no citable data in the consulted sources` for any reforming-specific quantitative claim.

## H. Recent developments and future directions

**Foundations:** the petroleum/petrochemical textbook for distillation, amine absorption, de-ethaniser and FCC sequences [CLM-PI00069][CLM-PI00076][CLM-PI00083]; the 1936/1942 commercialisation history [CLM-PI00073].

**Last 5–10 years:** a 2015 review documents metal poisoning, steam deactivation and hierarchical-pore/rare-earth/phosphorus modification as the main FCC catalyst research axis [CLM-PI00072]; 2021 and 2024 reviews document new solvents and H₂S-removal advances for gas treating [CLM-PI00077][CLM-PI00080]; process descriptions continue to frame FCC as the gasoline/propylene bridge [CLM-PI00071].

**Latest:** a 2026 CRC chapter on catalytic cracking processes is listed in the source register with a verified publisher page but its body was not read; it is not used for any load-bearing claim here. `no citable data in the consulted sources` therefore applies to any 2026-specific operating result.

**Plausible future directions (explicitly speculative):** (a) zeolite architectures that tolerate metals while raising propylene selectivity [CLM-PI00072][CLM-PI00084]; (b) phase-change/hybrid solvents that reduce the ≥3.3 GJ/t penalty [CLM-PI00078][CLM-PI00081]; (c) refinery–petrochemical co-optimisation under changing product demand [CLM-PI00071]. No maturity ranking is asserted.

## I. Learning and literature pathway

**Foundational textbooks:** Chaudhuri, *Fundamentals of Petroleum and Petrochemical Engineering* (2011) for amine absorption, de-ethaniser and FCC sections with figures [CLM-PI00069][CLM-PI00076][CLM-PI00083]; Speight's FCC and Fluid-Bed Catalytic Cracking chapters for process context [CLM-PI00070][CLM-PI00073].

**High-quality reviews:** Vogt & Weckhuysen (2015) on FCC as zeolite catalysis, including deactivation and unit configuration [CLM-PI00070][CLM-PI00071][CLM-PI00072]; Pellegrini et al. (2021) on new CO₂/H₂S solvents and regeneration duty [CLM-PI00077][CLM-PI00078][CLM-PI00079]; the 2024 RSC Sustainability H₂S review [CLM-PI00080][CLM-PI00081].

**Original/technical:** Letzsch's FCC history entry [CLM-PI00073]; the hydrogen-addition versus carbon-rejection comparison in Rana et al. [CLM-PI00074].

**Reading order:** distillation and cut points [CLM-PI00069] → FCC unit and catalyst [CLM-PI00070][CLM-PI00072] → hydrogen balance [CLM-PI00074] → amine absorber/stripper [CLM-PI00076][CLM-PI00080] → duty and specifications [CLM-PI00078][CLM-PI00079] → olefins interface [CLM-PI00084].

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-SE-01` Distillation | `uses_method` | Crude fractionation is an application of VLE separation [CLM-PI00069] |
| `FLD-SE-02` Absorption and Gas Treating | `related_to` | Amine sweetening is the hydrocarbon-specific application [CLM-PI00076] |
| `FLD-RE-02`, `FLD-RE-07` | `related_to` | FCC catalyst and deactivation mechanisms [CLM-PI00072] |
| `FLD-PI-06` Heavy Oil and Residue Upgrading | `related_to` | Hydrogen-addition/carbon-rejection boundary [CLM-PI00074][CLM-PI00085] |
| `FLD-PI-07` Hydrates, Unconventional Resources and Underground Storage | `related_to` | Gas conditioning upstream of storage/transport [CLM-PI00079] |
| `PRC-002`, `PRC-003` | `implemented_as` | Assigned hydrocracking and distillation process IDs [CLM-PI00074][CLM-PI00069] |
| `APP-003` light olefins | `serves_application` | FCC propylene/butylene supply [CLM-PI00084] |
| `TEC-004`, `TEC-006`, `TEC-014` | `employs_technology` | Absorber/stripper contact, regeneration heat recovery, optimisation [CLM-PI00076][CLM-PI00078] |
| `SUB-PI-05-01` … `SUB-PI-05-03` | `subset_of` | Each listed subfield is a subset_of this field. All three assigned subfields treated |

**Claim IDs used:** CLM-PI00069, CLM-PI00070, CLM-PI00071, CLM-PI00072, CLM-PI00073, CLM-PI00074, CLM-PI00075, CLM-PI00076, CLM-PI00077, CLM-PI00078, CLM-PI00079, CLM-PI00080, CLM-PI00081, CLM-PI00082, CLM-PI00083, CLM-PI00084 (16 field claims; plus cross-field CLM-PI00085 where indicated). All resolve in `the collection's source recordsl` to sources SRC-PI0035 – SRC-PI0040 and SRC-PI0042.

**Explicit uncertainty statement:** No dedicated catalytic-reforming source was retrieved, so `no citable data in the consulted sources` applies to reforming-specific operating data. The ~344 °C cut point, 500–600 °C FCC range and 40/90–120 °C sweetening temperatures are source-stated for the cited units, not universal design rules; the 3.3 GJ/t CO₂ figure is a source-estimated lower bound under optimal conditions. The 2026 CRC chapter was not read and supports no claim here.
