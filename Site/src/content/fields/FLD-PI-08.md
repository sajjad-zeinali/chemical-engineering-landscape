---
id: FLD-PI-08
title: Minerals Processing and Bulk Chemicals
domain: DOM-PI
domain_name: Petroleum, Minerals and Heavy Process Industries
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 2
claim_count: 31
subfields_covered: 6
coverage_notes: "All six assigned subfields now carry claim-level evidence; the former pulp-and-paper gap is closed by a detailed kraft-pulping modelling study and a 2024 biorefinery perspective [CLM-PI00150][CLM-PI00151]. Haber–Bosch condition disagreement and the dated 1995 US sulfuric-acid snapshot are preserved as explicit contradictions/dated records [CLM-PI00152][CLM-PI00153]. Nuclear fuel-cycle chemical processing remains a cross-referenced topic under owner decision Q2; no standalone nuclear field is created. claim_count = distinct CLM IDs cited in this document (field- and subfield-targeted claims alike); source_count = distinct SRC IDs cited in this document. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-PI-08 — Minerals Processing and Bulk Chemicals

## A. Overview and scope

This field covers the extractive and bulk-production industries in which Chemical Engineering controls separation, reaction and thermal conversion at very large throughput: mineral beneficiation by flotation, hydrometallurgical metal recovery, fertiliser and nitrogen chemicals, cement clinker production, and commodity acids and bases. Its object of study is the *unit operation and its physico-chemical mechanism at industrial scale*, not the geology of the ore body (`FLD-PI-03` concerns organic matter, not ores) [CLM-PI00119][CLM-PI00124][CLM-PI00131][CLM-PI00133][CLM-PI00139].

Objectives are to: (i) understand bubble–particle attachment and froth behaviour for grade–recovery optimisation; (ii) design leaching/SX flowsheets with high selectivity and reagent recycling; (iii) integrate ammonia synthesis with renewable hydrogen; (iv) reduce the unavoidable process CO₂ of cement and improve acid-plant conversion; and (v) treat radioactive streams arising from these industries safely [CLM-PI00120][CLM-PI00125][CLM-PI00137][CLM-PI00142][CLM-PI00145]. The field matters because cement and fertiliser production are among the largest industrial sources of CO₂ and because base/rare-earth metal supply depends on these separations [CLM-PI00136][CLM-PI00126].

**Boundaries and neighbours.** Separation fundamentals belong to `FLD-SE-01`…`FLD-SE-09`; solvent extraction as a separation *method* is `FLD-SE-03`, with the extractive-metallurgy object treated here [CLM-PI00124]. Reaction engineering and catalysis are `FLD-RE-02`/`FLD-RE-07`. Water and waste treatment of the effluents is `FLD-EN-07`/`FLD-EN-08`. Particulate and powder behaviour is `FLD-TF-06`.

**Q2 boundary — explicitly resolved.** Nuclear fuel-cycle *chemical processing* (uranium leaching/purification, actinide solvent extraction, centrifugal-contactor intensification, U/Th/Ra separation from REE streams) is included inside this existing field and cross-referenced to `FLD-SE-03` (liquid–liquid extraction) and `FLD-EN-07`/`FLD-EN-08` (radioactive waste treatment). `FLD-PI-09` remains reserved and inactive; no standalone nuclear field is created [CLM-PI00143][CLM-PI00144][CLM-PI00145].

**Explicitly out of scope (with homes elsewhere):** ore geology and reserve estimation. Pulp-and-paper process engineering is an assigned indicative subfield (`SUB-PI-08-06`) and is covered in §C: kraft pulping is documented by a phenomena-based modelling study and a 2024 biorefinery perspective [CLM-PI00150][CLM-PI00151] — the earlier evidence gap recorded for this subfield is closed, and no pulp-and-paper figure is asserted beyond those cited claims.

## B. Scientific and engineering foundations

### B.1 Froth flotation: attachment, froth and grade–recovery

Froth flotation separates minerals by attaching air bubbles selectively to hydrophobic particles and carrying them to the surface as a concentrate froth [CLM-PI00119]. The froth phase largely determines both concentrate grade and overall efficiency through bubble coalescence, drainage and entrainment [CLM-PI00120]. Frothers control bubble size and dispersion, inhibit coalescence and set froth structure and stability; their performance is characterised by molecular weight, HLB, dynamic frothability and interfacial tension [CLM-PI00122]. **Causal chain:** collector hydrophobicity → bubble attachment probability → froth stability → entrained gangue → grade–recovery trade-off. Flotation was commercially introduced in the early twentieth century and is described as the most important and widely used mineral separation method [CLM-PI00123].

Froth washing introduces clean wash water into or onto the froth to reduce entrained gangue and improve grade, with efficacy governed by wash-water rate, quality and distribution [CLM-PI00121]. This is a *known engineering lever*, while the co-optimisation of washing and frother selection remains an open question [CLM-PI00121].

### B.2 Solvent extraction and coordination-chemistry selectivity

Solvent extraction transfers metal species between an aqueous phase and a water-immiscible organic phase containing an extractant, enabling separation, purification and enrichment [CLM-PI00124]. A useful equilibrium description is the distribution ratio

$$
D = \frac{[\mathrm{M}]_{\text{org}}}{[\mathrm{M}]_{\text{aq}}}, \qquad
E\% = \frac{100\,D}{D + V_{\text{aq}}/V_{\text{org}}}
$$

where $[\mathrm{M}]_{\text{org}}$ and $[\mathrm{M}]_{\text{aq}}$ are total metal concentrations in organic and aqueous phases and $V_{\text{aq}}/V_{\text{org}}$ is the phase-volume ratio. **Assumptions:** equilibrium reached, constant phase ratio, single extracted species, no third-phase formation. **Significance:** high $D$ gives high single-stage extraction but can make stripping difficult; the volume ratio is the design lever that trades reagent inventory against aqueous throughput.

The high selectivity of commercial extractants is explained by coordination chemistry: inner-sphere donors form stable neutral complexes soluble in hydrocarbons, while metalate anions are transported through outer-sphere interactions in low-polarity solvents [CLM-PI00125]. Hydrometallurgical recovery generally proceeds by leaching metal from a solid into an aqueous phase followed by SX, ion exchange, precipitation, adsorption or electrochemical recovery [CLM-PI00127]. Commercial applications span copper, nickel, cobalt, zinc, tungsten, vanadium, gallium, uranium and rare-earth recovery [CLM-PI00126].

Solvometallurgy uses non-aqueous or low-water solvent systems to combine leaching and SX, improve selectivity and avoid silica-gel formation, but has a reported technology readiness level of only 3–4 [CLM-PI00128]. **This TRL is source-assigned, not an intuition.** Rare-earth leaching/separation with alternative lixiviants, SX and ionic liquids is an active research area [CLM-PI00129].

### B.3 Ammonia synthesis and the flexibility constraint

Conventional Haber–Bosch ammonia synthesis is described as operating at roughly 450 °C and 10 MPa with an iron-based catalyst; the reaction

$$
\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3}, \qquad \Delta H < 0
$$

is exothermic and reduces the mole count, so high pressure favours conversion while high temperature favours rate at the cost of equilibrium yield [CLM-PI00130]. **Assumptions:** equilibrium-limited conversion with a catalyst that does not alter the equilibrium position; industrial loops recycle unconverted gas. **Significance:** this is the classic rate-versus-equilibrium compromise. Green configurations replace steam methane reforming with electrolysis and renewable power, creating a need for an alternative heat source because the loop loses SMR waste heat [CLM-PI00131]. The synthesis loop is not highly flexible; complications arise when production drops below about half of nominal capacity [CLM-PI00132]. Other sources give 350–550 °C and 100–450 bar — a documented disagreement retained here rather than silently resolved [CLM-PI00130].

### B.4 Cement pyro-processing and unavoidable process CO₂

Cement manufacture comprises raw-material extraction/preprocessing, pyro-processing to clinker, blending/grinding and storage/packing [CLM-PI00133]. In pyro-processing, calcium carbonate decomposes at about 900 °C to CaO and CO₂ (calcination), and CaO reacts with silica, alumina and iron oxide at about 1400–1500 °C to form clinker minerals [CLM-PI00134]:

$$
\mathrm{CaCO_3 \rightarrow CaO + CO_2}, \qquad
\mathrm{CaO + SiO_2/Al_2O_3/Fe_2O_3 \rightarrow clinker\ minerals}
$$

**Assumptions:** temperature windows from the cited official guidebook; simplified stoichiometry ignores minor phases. **Significance:** the first reaction releases CO₂ chemically regardless of fuel, which is why grid decarbonisation alone cannot eliminate cement emissions [CLM-PI00137]. About 1.57 t raw material are needed per t clinker; theoretical thermal demand is about 1700 MJ/t clinker and actual demand roughly 3000–6500 MJ/t for different kiln systems [CLM-PI00135]. Global process emissions in 2018 were 1.50 ± 0.12 Gt CO₂ (~4% of fossil-fuel emissions) with cumulative 1928–2018 emissions of 38.3 ± 2.4 Gt [CLM-PI00136]; calcination emits 0.5–0.7 t CO₂ per t clinker and cement represents roughly 8% of global CO₂ emissions [CLM-PI00137]. The two percentages have different denominators and scopes as recorded in their sources (~4% of fossil-fuel emissions in 2018, process emissions only, vs roughly 8% of global CO₂ emissions, sector including kiln fuel) and must not be averaged or interchanged.

### B.5 Sulfuric acid by the contact process

The contact process comprises burning sulfur to SO₂, catalytic oxidation of SO₂ to SO₃ over vanadium pentoxide, and absorption of SO₃ in concentrated sulfuric acid [CLM-PI00139]:

$$
\mathrm{S + O_2 \rightarrow SO_2}, \qquad
\mathrm{2SO_2 + O_2 \rightleftharpoons 2SO_3}\;(\mathrm{V_2O_5}), \qquad
\mathrm{SO_3 + H_2O \rightarrow H_2SO_4}
$$

**Assumptions:** the oxidation is equilibrium-limited and exothermic; the catalyst forms a liquid melt under operating conditions. Commercial catalysts contain about 4–9 wt% V₂O₅ with alkali-metal sulfate promoters (usually K₂SO₄, more recently Cs₂SO₄) forming a liquid melt in operation [CLM-PI00140]. The absorption step is written schematically; industrially SO₃ is absorbed into concentrated acid rather than directly into water. Double-contact/double-absorption, additional beds and improved raw-gas cleaning are established BAT options for conversion and emissions [CLM-PI00142]. US facilities produced about 42 million Mg H₂SO₄ annually (1995 snapshot), with almost 70% used in phosphate-fertilizer production [CLM-PI00141].

### B.6 Radioactive streams from extractive processing

Uranium hydrometallurgy front-end processing uses acid or alkaline leaching followed by ion exchange or SX for hard-rock, sandstone and associated ores [CLM-PI00143]. Nuclear-fuel reprocessing flowsheets use monoamide and related extractants (e.g., GANEX cycles), with centrifugal contactors intensifying extraction [CLM-PI00144]. Separation of U, Th and Ra from REE streams is reviewed as essential for environmental safety and high-purity products [CLM-PI00145]. These are chemical-processing topics inside this field; waste treatment is referred to `FLD-EN-07/08` under Q2.

## C. Subfields and research topics

| Subfield ID | Name | Treatment and evidence |
|---|---|---|
| SUB-PI-08-01 | Beneficiation | Flotation attachment, froth, washing, reagents [CLM-PI00119][CLM-PI00120][CLM-PI00122] |
| SUB-PI-08-02 | Hydrometallurgy | Leaching/SX flowsheets, selectivity, solvometallurgy [CLM-PI00124][CLM-PI00127][CLM-PI00128] |
| SUB-PI-08-03 | Fertilizers | Haber–Bosch, green ammonia, sulfuric-acid link [CLM-PI00130][CLM-PI00131][CLM-PI00141] |
| SUB-PI-08-04 | Cement | Pyro-processing, clinker CO₂, alternatives [CLM-PI00133][CLM-PI00134][CLM-PI00138] |
| SUB-PI-08-05 | Acids/bases | Contact process, catalyst, BAT, use pattern [CLM-PI00139][CLM-PI00140][CLM-PI00142] |
| SUB-PI-08-06 | Pulp and paper | Kraft pulping (NaOH/Na₂S) delignification chemistry, phenomena-based model and black-liquor recovery; ~145–170 °C cooking reported in a 2024 perspective [CLM-PI00150][CLM-PI00151] |

**Research topics.** `TOP-PI-30` Froth flotation mechanisms and reagent chemistry [CLM-PI00119][CLM-PI00122]; `TOP-PI-31` Hydrometallurgical leaching and SX [CLM-PI00124][CLM-PI00128]; `TOP-PI-32` Ammonia, fertilizers and bulk nitrogen chemicals [CLM-PI00130][CLM-PI00131]; `TOP-PI-33` Cement clinker production and decarbonisation [CLM-PI00134][CLM-PI00138]; `TOP-PI-34` Sulfuric acid, industrial bases and inorganic bulk chemicals [CLM-PI00139][CLM-PI00142]; `TOP-PI-35` Nuclear fuel-cycle solvent extraction and radioactive-stream treatment [CLM-PI00143][CLM-PI00144][CLM-PI00145].

**Open questions.** `QST-PI-033` How can froth washing and frother selection be co-optimised for grade without losing coarse-particle recovery? [CLM-PI00121][CLM-PI00122]; `QST-PI-034` Which extractants improve selectivity between chemically similar rare earths with reagent recycling at low acid use? [CLM-PI00125][CLM-PI00129]; `QST-PI-035` Can solvometallurgy reach higher TRL while avoiding silica gel and high water demand? [CLM-PI00128]; `QST-PI-036` How can ammonia synthesis become flexible for renewable power while retaining conversion and catalyst life? [CLM-PI00131][CLM-PI00132]; `QST-PI-037` Which clinker-substitution/electrification combination removes the CO₂ that grid decarbonisation cannot? [CLM-PI00137][CLM-PI00138]; `QST-PI-038` How can SO₂ conversion/heat recovery improve in single-contact plants without full converter replacement? [CLM-PI00142][CLM-PI00140]; `QST-PI-039`/`QST-PI-040` Ligand selectivity and radioactive-waste treatment [CLM-PI00144][CLM-PI00145].

**Established vs emerging.** Established commercial: flotation, SX-based metal recovery, Haber–Bosch, cement clinker production, contact-process sulfuric acid and uranium hydrometallurgy [CLM-PI00123][CLM-PI00126][CLM-PI00130][CLM-PI00133][CLM-PI00139][CLM-PI00143]. Emerging: solvometallurgy (TRL 3–4), green flexible ammonia, alternative clinkers/kiln electrification and advanced actinide/lanthanide flowsheets [CLM-PI00128][CLM-PI00131][CLM-PI00138][CLM-PI00144]. An *open question* (ligand selectivity) differs from a *known limitation* (Haber–Bosch inflexibility below ~half load) [CLM-PI00132].

## D. Research methods

| Method (vocabulary ID) | What it investigates | Principal limitation |
|---|---|---|
| Flotation laboratory cells / froth imaging (`MTH-030`, `MTH-011`) | Recovery, grade, froth stability and entrainment | Lab cells do not reproduce plant-scale froth transport [CLM-PI00120][CLM-PI00121] |
| Surface/interface characterisation (`MTH-023`, `MTH-019`) | Collector/frother adsorption, HLB and interfacial tension | Simplified mineral surfaces versus complex ores [CLM-PI00122] |
| Solvent-extraction equilibrium and kinetic tests (`MTH-027`) | Distribution ratios, selectivity, third-phase formation | Requires representative leach chemistry [CLM-PI00125][CLM-PI00129] |
| Leaching / breakthrough / ion-exchange tests (`MTH-029`) | Metal recovery, reagent consumption [CLM-PI00127][CLM-PI00143] | System-specific; radioactive streams need contained facilities |
| Reactor and catalyst testing (`MTH-030`, `MTH-021`, `MTH-025`) | NH₃ conversion, SO₂ oxidation, V₂O₅ melt behaviour | Industrial conditions difficult to reproduce at bench scale [CLM-PI00130][CLM-PI00140] |
| Process/LCA and energy accounting (`MTH-031`, `MTH-034`) | Cement CO₂, clinker substitution, energy demand [CLM-PI00135][CLM-PI00136][CLM-PI00138] | Depends on system boundary and emission factor choice |

## E. Technologies and engineering systems

Systems include flotation cells and columns with wash-water addition, leach reactors and SX mixer-settlers or centrifugal contactors, Haber–Bosch loops with electrolysers, cement kilns with preheaters/calciner and alternative-fuel firing, and contact-process converters with double-contact/double-absorption. Cross-cutting IDs: `TEC-005` agitated extractor for SX contact, `TEC-004` packed column for gas/liquid absorption, `TEC-007` electrolyser for green H₂, and `TEC-001` fluidized/spouted bed where a calciner or roaster is fluidised (no consulted source specifies that configuration, so no claim is attached).

**Schematic synthesis of cited sources** (based on [CLM-PI00119][CLM-PI00127][CLM-PI00131][CLM-PI00134][CLM-PI00139]):

```mermaid
flowchart LR
  A[Ore] --> B[Flotation with collectors/frothers]
  B --> C[Concentrate + froth washing]
  A --> D[Leaching -> aqueous metal]
  D --> E[Solvent extraction -> purified metal]
  F[N2 + green H2] --> G[Haber-Bosch loop -> ammonia -> fertilizers]
  H[Limestone + clay] --> I[Calcination ~900 C -> clinker ~1400-1500 C]
  I --> J[Cement + CO2 that grid decarbonisation cannot remove]
  K[Sulfur / SO2] --> L[V2O5 converter -> SO3 -> H2SO4]
  L --> G
```

## F. Industrial applications

- **Established commercial:** flotation ("most important and widely used" mineral separation) [CLM-PI00123]; SX for Cu/Ni/Co/Zn/W/V/Ga/U/REE [CLM-PI00126]; Haber–Bosch ammonia [CLM-PI00130]; cement clinker production [CLM-PI00133]; contact-process sulfuric acid with ~70% going to phosphate fertilisers (1995 US snapshot) [CLM-PI00139][CLM-PI00141]; uranium hydrometallurgy [CLM-PI00143].
- **Pilot/demonstration:** solvometallurgy with a source-assigned TRL of 3–4 [CLM-PI00128]; green ammonia configurations integrating electrolysers [CLM-PI00131]; alternative clinker technologies and kiln electrification with varying, unassigned maturity [CLM-PI00138]; centrifugal contactors in nuclear flowsheets [CLM-PI00144].
- **Laboratory:** froth/frother screening, extractant selectivity, REE leaching, catalyst and clinker chemistry [CLM-PI00122][CLM-PI00129][CLM-PI00140].
- **Industrial processes/applications (`PRC`, `APP`):** no assigned PRC ID covers flotation, ammonia or cement; `PRC-001` steam reforming is the conventional H₂ source that green routes replace [CLM-PI00131], and `APP-001` green hydrogen is the related application tag [CLM-PI00131]. No new IDs are invented.

## G. Current research and open problems

**Open questions:** froth washing/frother co-optimisation [CLM-PI00121][CLM-PI00122]; rare-earth extractant selectivity and reagent recycling [CLM-PI00125][CLM-PI00129]; solvometallurgy TRL increase [CLM-PI00128]; ammonia flexibility [CLM-PI00132]; cement process-CO₂ elimination [CLM-PI00137][CLM-PI00138]; single-contact SO₂ conversion improvement [CLM-PI00142]; ligand design and radioactive-waste treatment [CLM-PI00144][CLM-PI00145].

**Established limitations:** Haber–Bosch inflexibility below ~half load and loss of SMR waste heat in green configurations [CLM-PI00131][CLM-PI00132]; cement's chemically unavoidable calcination CO₂ of 0.5–0.7 t/t clinker [CLM-PI00137]; solvometallurgy TRL 3–4 [CLM-PI00128]; solvent degradation/third-phase risks in nuclear SX [CLM-PI00144]. The 42 Mt H₂SO₄ and ~70% fertiliser-use figures are a dated 1995 US snapshot, not current global data [CLM-PI00141].

**Contradiction preserved.** Haber–Bosch conditions are reported as ~450 °C/10 MPa in one source [CLM-PI00130] and 350–550 °C/100–450 bar in others [CLM-PI00152]. Both are retained; no silent resolution is made. The 2024 USGS sulfur production figure is a dated snapshot and is not combined with the 1995 acid-use record as if it were the same quantity [CLM-PI00153][CLM-PI00141].

## H. Recent developments and future directions

**Foundations:** the froth-phase review establishing froth as the determinant of grade/recovery [CLM-PI00120]; the coordination-chemistry tutorial for extractant selectivity [CLM-PI00125]; the EPA/JRC official descriptions of the contact process and BAT [CLM-PI00139][CLM-PI00142].

**Last 5–10 years:** froth-washing and frother-function reviews [CLM-PI00121][CLM-PI00122]; solvometallurgy as an emerging branch with explicit TRL [CLM-PI00128]; green Haber–Bosch integration [CLM-PI00131]; alternative clinker and cement decarbonisation reviews [CLM-PI00138]; 2021–2025 reviews of European advanced nuclear recycling and REE/U/Th/Ra separations [CLM-PI00144][CLM-PI00145].

**Latest:** 2026 reviews of flotation mechanisms for mineral processing and of REE leaching/separation are recorded [CLM-PI00129]; a 2026 cement-technology book and a 2025 UK cement-decarbonisation review are in the register [CLM-PI00133][CLM-PI00137]. These are used for documented scope and reviewed pathways, not for maturity rankings.

**Plausible future directions (explicitly speculative):** (a) froth/reagent control co-optimisation at plant scale [CLM-PI00121][CLM-PI00122]; (b) ionic-liquid/ligand systems for REE and actinide selectivity [CLM-PI00129][CLM-PI00144]; (c) cement routes that address process CO₂ directly [CLM-PI00138][CLM-PI00137]; (d) flexible green-ammonia loops [CLM-PI00131][CLM-PI00132]. No maturity or importance ranking is asserted.

## I. Learning and literature pathway

**Foundational/official:** EEA/EMEP cement guidebook for process description, temperatures and energy [CLM-PI00133][CLM-PI00134][CLM-PI00135]; US EPA AP-42 sulfuric-acid chapter for the contact process and use pattern [CLM-PI00139][CLM-PI00141]; JRC LVIC BAT reference for catalysts and BAT options [CLM-PI00140][CLM-PI00142].

**High-quality reviews:** Ata (2012) on the froth phase [CLM-PI00119][CLM-PI00120]; the Chem Soc Rev tutorial on SX coordination chemistry [CLM-PI00124][CLM-PI00125]; Binnemans & Jones (2017) on solvometallurgy [CLM-PI00128]; Andrew (2019) on global cement CO₂ [CLM-PI00136]; the 2022 alternative-clinker review [CLM-PI00138].

**Original/application:** Hydrogen (2024) green-ammonia transition review [CLM-PI00130][CLM-PI00131][CLM-PI00132]; Baker et al. (2022) on centrifugal contactors [CLM-PI00144]; Giusti et al. (2024) on uranium SX [CLM-PI00143][CLM-PI00144].

**Reading order:** flotation/froth [CLM-PI00119][CLM-PI00122] → hydrometallurgy/SX [CLM-PI00124][CLM-PI00127] → ammonia/fertilizers and sulfuric acid [CLM-PI00130][CLM-PI00139] → cement and its CO₂ [CLM-PI00133][CLM-PI00137] → nuclear cross-reference [CLM-PI00143][CLM-PI00145].

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-SE-03` Liquid–Liquid Extraction | `related_to` | SX method home; extractive-metallurgy object treated here [CLM-PI00124] |
| `FLD-TF-06` Particle and Powder Technology | `related_to` | Bubble–particle attachment and froth [CLM-PI00119] |
| `FLD-RE-07` Catalyst Deactivation | `related_to` | V₂O₅ and iron catalyst behaviour [CLM-PI00130][CLM-PI00140] |
| `FLD-EN-07`, `FLD-EN-08` | `related_to` | Radioactive/rare-earth waste streams under Q2 cross-reference [CLM-PI00145] |
| `FLD-EN-09` Sustainability and LCA | `related_to` | Cement and ammonia decarbonisation assessment [CLM-PI00136][CLM-PI00138] |
| `PRC-001` steam reforming | `implemented_as` | Conventional H₂ route replaced by green configurations [CLM-PI00131] |
| `APP-001` green hydrogen | `serves_application` | Green ammonia feedstock [CLM-PI00131] |
| `TEC-004`, `TEC-005`, `TEC-007` | `employs_technology` | Contacting, extraction and electrolysis [CLM-PI00124][CLM-PI00131] |
| `MTH-021`, `MTH-025`, `MTH-027`, `MTH-029`, `MTH-030`, `MTH-031` | `uses_method` | See Section D |
| `SUB-PI-08-01` … `SUB-PI-08-06` | `subset_of` | Each listed subfield is a subset_of this field. All six assigned subfields treated; one as a recorded gap |

**Claim IDs used:** CLM-PI00119, CLM-PI00120, CLM-PI00121, CLM-PI00122, CLM-PI00123, CLM-PI00124, CLM-PI00125, CLM-PI00126, CLM-PI00127, CLM-PI00128, CLM-PI00129, CLM-PI00130, CLM-PI00131, CLM-PI00132, CLM-PI00133, CLM-PI00134, CLM-PI00135, CLM-PI00136, CLM-PI00137, CLM-PI00138, CLM-PI00139, CLM-PI00140, CLM-PI00141, CLM-PI00142, CLM-PI00143, CLM-PI00144, CLM-PI00145 (27 field claims); plus subfield-targeted CLM-PI00150, CLM-PI00151, CLM-PI00152, CLM-PI00153 where indicated. All resolve in `the collection's source recordsl`; newer claims cite SRC-PI0091 – SRC-PI0095.

**Explicit uncertainty statement:** This document is `COMPLETE` at the earlier depth standard: all six subfields carry claim-level evidence and the collection's documentation checks are met from the retrieved sources. The Haber–Bosch condition ranges disagree across sources [CLM-PI00130][CLM-PI00152]; the solvometallurgy TRL of 3–4 is source-assigned [CLM-PI00128]; cement energy/emission figures are process- and boundary-specific [CLM-PI00135][CLM-PI00136][CLM-PI00137]; the sulfuric-acid production figure is a dated 1995 US snapshot and the 2024 sulfur figure a separate dated record [CLM-PI00141][CLM-PI00153]. These are preserved contradictions and dated snapshots, not missing evidence. Under Q2, nuclear fuel-cycle chemical processing is a cross-referenced topic inside this field, not a standalone field. The equilibrium/kinetic equations are standard modelling forms, not extracted numerical results.
