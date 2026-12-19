---
id: FLD-PI-06
title: Heavy Oil and Residue Upgrading
domain: DOM-PI
domain_name: Petroleum, Minerals and Heavy Process Industries
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 4
claim_count: 17
subfields_covered: 4
coverage_notes: "All four assigned SUB-PI-06 subfields covered. Commercial residue-process names are reported as reviewed/licensed technology names, not performance rankings; the Honeywell UOP description is INDUSTRY_CLAIMED and independently corroborated as commercially available by peer-reviewed reviews. Batch-autoclave and slurry-phase numbers are system-specific experimental results."
---

# FLD-PI-06 — Heavy Oil and Residue Upgrading

## A. Overview and scope

This field studies how low-value, high-molecular-weight feedstocks — petroleum residue, heavy vacuum residue and heavy crude — are converted into lighter, more valuable products. Its object of study is the *conversion chemistry and reactor/process configuration*: thermal bond scission, hydrogen addition, asphaltene conversion, coke formation and metal poisoning, together with the separation steps that precondition the feed [CLM-PI00085][CLM-PI00087][CLM-PI00089].

The objectives are to: (i) choose between carbon rejection and hydrogen addition for a given feed; (ii) suppress coke and catalyst deactivation while achieving conversion; (iii) design solvent-deasphalting and combined schemes that widen the processable feed range; and (iv) assess in-reservoir upgrading routes where surface processing is uneconomic [CLM-PI00090][CLM-PI00092][CLM-PI00094]. The field matters because the supply of light crude is finite while residue and heavy oil volumes are large, and because conversion decisions determine both product value and hydrogen consumption [CLM-PI00085][CLM-PI00093].

**Boundaries and neighbours.** The fundamental reaction engineering of cracking and hydroprocessing is `FLD-RE-02`/`FLD-RE-07`; catalyst materials are `FLD-MA-04` where porous supports are the object. General refinery sequence and FCC are `FLD-PI-05`, from which the carbon-rejection/hydrogen-addition distinction is inherited [CLM-PI00074]. Molecular composition and asphaltene architecture are `FLD-PI-03`; downhole/thermal recovery versions of in-situ upgrading are `FLD-PI-02` [CLM-PI00036].

**Explicitly out of scope:** exploration and reservoir characterisation (`FLD-PI-01`, `FLD-PI-03`), crude distillation design (`FLD-PI-05`), and techno-economic rankings (none are produced here).

## B. Scientific and engineering foundations

### B.1 The organising principle: carbon rejection versus hydrogen addition

Residue and heavy-oil upgrading routes are conventionally divided into carbon-rejection and hydrogen-addition processes, with combined schemes also used [CLM-PI00085]. Carbon rejection removes a hydrogen-poor coke or pitch stream; hydrogen addition supplies $H_2$ to saturate fragments and remove sulfur, nitrogen and metals. **Causal chain:** feed H/C ratio and contaminant level → hydrogen requirement → reactor type and catalyst life → product slate. This is the same hydrogen-balance distinction introduced in `FLD-PI-05` [CLM-PI00074].

Carbon-rejection routes include visbreaking, thermal cracking, delayed coking, fluid/flexicoking, solvent deasphalting and catalytic cracking [CLM-PI00086]. Hydrogen-addition routes include hydrodemetallization, hydrodesulfurization, hydrodenitrogenation, hydrogenation and hydrocracking in fixed-bed, moving-bed, ebullated-bed and slurry-phase reactors [CLM-PI00087].

### B.2 Visbreaking: mild thermal cracking and viscosity reduction

Visbreaking is a mild thermal cracking process that reduces residue viscosity and is used to minimise cutter stock and produce residue fuel oil [CLM-PI00088]. The underlying kinetics are first-order cracking with an Arrhenius rate constant,

$$
k(T) = A\exp\!\left(-\frac{E_a}{RT}\right), \qquad \text{conversion} = 1-\exp(-k\tau)
$$

with $k$ [s⁻¹], $A$ [s⁻¹], $E_a$ [J mol⁻¹], $R$ [J mol⁻¹ K⁻¹], $T$ [K] and residence time $\tau$ [s]. **Assumptions:** plug flow or a well-mixed isothermal zone, one effective cracking reaction, no phase split. **Significance:** severity must be limited — enough scission to cut viscosity, but not enough to initiate the coke induction chemistry that undermines product stability. This equation is a standard modelling form, not a value extracted from the cited reviews.

### B.3 Solvent deasphalting: solubility as a separation lever

Solvent deasphalting (SDA) uses light paraffinic solvents to precipitate asphaltenes/resins, producing a low-contaminant deasphalted oil (DAO) plus an asphaltene-rich pitch stream [CLM-PI00089]. **Mechanism:** asphaltenes are the least soluble fraction in light paraffins; selectivity arises from solubility differences rather than boiling point, so SDA can reject micro-carbon residue and metals without thermally converting them. It broadens the range of processable feedstocks by avoiding high carbon-residue and high-metal constraints and can be combined flexibly with hydroconversion, cracking or gasification [CLM-PI00090]. A US DOE report documents the coupling of catalytic hydrotreating of heavy oils with solvent deasphalting in the "ABC" process context [SRC-PI0049]. Subject to the stated feed constraints, SDA is a *front-end conditioning* step, not a conversion step in itself.

### B.4 Hydrocracking, catalyst deactivation and coke induction

In a batch-autoclave study of heavy vacuum residue (302.3 ppm Ni+V, 4.36 wt% S, 13 wt% asphaltenes), hydrovisbreaking followed by hydrocracking at 350–425 °C and 12 MPa H₂ gave about 80% conversion, 5% coke, 98% HDS and 73% asphaltene reduction with a W–Ni–P/SiO₂–Al₂O₃ catalyst [CLM-PI00091]. Combining hydrovisbreaking with hydrocracking inhibited rapid catalyst deactivation relative to hydrocracking alone [CLM-PI00092]. **Causal chain:** a milder first stage converts the most refractory asphaltenes into a feed the hydrocracking stage can handle → slower coke/metals deposition → longer catalyst life. These are system-specific experimental values, not general design guarantees.

Two-stage slurry-phase hydrocracking of vacuum residue at 350–430 °C produced almost no coke at low temperature, with coke below 0.8 wt% and a prolonged coke induction period, but required large hydrogen consumption for high asphaltene conversion [CLM-PI00093]. **Trade-off:** low temperature suppresses the condensation reactions that form coke, but asphaltene conversion then relies more on hydrogenation, raising $H_2$ demand. Coke suppression and hydrogen economy are therefore coupled, not independent objectives.

### B.5 In-situ upgrading: chemistry moved into the reservoir

In-situ heavy-oil upgrading methods are grouped into solvent-based, in-situ combustion (ISC) and catalytic categories [CLM-PI00094]. ISC involves three main steps — oxidation, combustion and gas flooding — with complex reaction mechanisms and a relatively low field success rate [CLM-PI00095]. High solvent cost relative to low heavy-oil prices has limited field application of solvent-based in-situ upgrading despite laboratory and field progress [CLM-PI00096]. **Mechanism distinction:** in-situ methods reduce viscosity downhole to enable production, whereas surface upgrading changes the molecular weight of an already-produced feed; the two share reaction chemistry but not process equipment.

## C. Subfields and research topics

| Subfield ID | Name | Treatment and evidence |
|---|---|---|
| SUB-PI-06-01 | Hydrocracking | Hydrogen-addition routes, slurry phase, catalyst deactivation [CLM-PI00087][CLM-PI00091][CLM-PI00093] |
| SUB-PI-06-02 | Visbreaking | Mild thermal cracking, viscosity reduction, combined schemes [CLM-PI00086][CLM-PI00088][CLM-PI00092] |
| SUB-PI-06-03 | Solvent deasphalting | DAO/pitch split, feed broadening, integration [CLM-PI00089][CLM-PI00090] |
| SUB-PI-06-04 | Residue catalysis | Hydrodemetallization/HDS/HDN, reactor configurations [CLM-PI00087][CLM-PI00097] |

**Research topics.** `TOP-PI-22` Carbon rejection versus hydrogen addition for residues [CLM-PI00085][CLM-PI00086]; `TOP-PI-23` Solvent deasphalting and combined schemes [CLM-PI00089][CLM-PI00090]; `TOP-PI-24` Residue hydrocracking, catalyst deactivation and slurry-phase systems [CLM-PI00091][CLM-PI00093]; `TOP-PI-25` In-situ heavy-oil upgrading [CLM-PI00094][CLM-PI00096].

**Open questions.** `QST-PI-024` At what feed metal, CCR and asphaltene levels does hydrogen addition cease to be economic relative to carbon rejection? [CLM-PI00085]; `QST-PI-025` What deasphalting severity maximises DAO yield without overloading downstream hydroprocessing with micro-carbon residue? [CLM-PI00090]; `QST-PI-026` Can low-temperature slurry-phase operation achieve high asphaltene conversion with acceptable H₂ consumption and negligible coke? [CLM-PI00093][CLM-PI00091]; `QST-PI-027` Can catalytic in-situ upgrading lower viscosity selectively without excessive coke or metal deposition downhole? [CLM-PI00094][CLM-PI00095].

**Established vs emerging.** Established commercial: visbreaking, SDA and hydroprocessing routes including H-Oil, LC-Fining, ARDS, Hyvahl, OCR and HYCON [CLM-PI00086][CLM-PI00097][CLM-PI00098]. Research/pilot: two-stage slurry-phase operation, hydrovisbreaking+hydrocracking combinations and catalytic in-situ upgrading [CLM-PI00092][CLM-PI00093][CLM-PI00094]. An *open question* (economic crossover between routes) differs from a *known limitation* (high H₂ consumption for deep asphaltene conversion) [CLM-PI00085][CLM-PI00093].

## D. Research methods

| Method (vocabulary ID) | What it investigates | Principal limitation |
|---|---|---|
| Batch-autoclave / reactor experimentation (`MTH-030`) | Conversion, coke yield, HDS and asphaltene reduction [CLM-PI00091] | System-specific feed and catalyst; not directly scalable |
| Slurry-phase continuous tests (`MTH-030`, `TEC-001`-adjacent) | Coke induction period, temperature effects [CLM-PI00093] | Hydrogen consumption and catalyst separation not resolved at bench scale |
| Solvent-extraction/deasphalting tests (`MTH-027`-adjacent) | DAO yield, pitch quality, contaminant rejection [CLM-PI00089] | Solvent recovery and pitch disposal dominate economics |
| Catalyst characterisation (`MTH-019`, `MTH-020`, `MTH-021`, `MTH-025`) | Metal deposition, pore structure, deactivation [CLM-PI00087][CLM-PI00091] | Spent-catalyst analysis may not identify the initial deactivation event |
| Asphaltene/molecular characterisation (`MTH-027`, `MTH-023`) | Feed asphaltene content and structure [CLM-PI00051] | Structural models remain contested (see `FLD-PI-03`) |
| Process synthesis / simulation (positional) | Combined SDA–hydroconversion schemes [CLM-PI00090] | Needs reliable kinetic and hydrogen-balance data |

## E. Technologies and engineering systems

Engineered systems are visbreaking furnaces/soaking drums, delayed cokers, SDA extractor towers with solvent recovery, fixed/moving/ebullated/slurry-bed hydroprocessors, and in-situ combustion air compressors or solvent-injection facilities. Cross-cutting IDs: `TEC-001` (fluidized/spouted bed) as an analogue for ebullated/slurry contacting, `TEC-004` packed column for extraction contact, and `TEC-006` heat exchanger for feed preheat and effluent cooling.

**Schematic synthesis of cited sources** (based on [CLM-PI00085][CLM-PI00088][CLM-PI00089][CLM-PI00092][CLM-PI00094]):

```mermaid
flowchart LR
  A[Residue / heavy vacuum residue] --> B{Feed contaminants high?}
  B -- yes --> C[Solvent deasphalting: DAO + pitch]
  B -- no --> D[Hydroprocessing directly]
  C --> E[DAO to hydroconversion]
  C --> F[Pitch to carbon rejection / gasification]
  A --> G[Visbreaking: mild thermal viscosity reduction]
  G --> E
  E --> H[Hydrovisbreaking then hydrocracking]
  H --> I[Lighter products, lower coke]
  A --> J[In-situ: solvent / ISC / catalytic]
  J --> K[Reduced downhole viscosity]
```

## F. Industrial applications

- **Established commercial:** named residue-hydroprocessing routes H-Oil, LC-Fining, ARDS, Hyvahl, OCR and HYCON [CLM-PI00097]; commercial SDA and visbreaking processes offered by licensors such as Honeywell UOP [CLM-PI00098]. The vendor process description is `INDUSTRY_CLAIMED`; commercial availability is independently corroborated by peer-reviewed reviews [CLM-PI00085][CLM-PI00097].
- **Pilot/demonstration:** hydrovisbreaking followed by hydrocracking and two-stage slurry-phase hydrocracking are experimental/combined schemes reported in the literature [CLM-PI00091][CLM-PI00093]; in-situ combustion and catalytic upgrading have field cases but a relatively low success rate [CLM-PI00095].
- **Laboratory:** autoclave screening, coke induction measurements, solvent-deasphalting yield tests and catalyst characterisation [CLM-PI00091][CLM-PI00089][CLM-PI00093].
- **Industrial processes (`PRC`):** `PRC-002` (hydrocracking) is the assigned ID; visbreaking, SDA and coking are handled as residue-upgrading operations rather than invented PRC IDs. No application tag is assigned — end products are fuels and feedstocks, not a named APP entity.

## G. Current research and open problems

**Open questions:** feed-quality crossover between hydrogen addition and carbon rejection [CLM-PI00085]; deasphalting severity and DAO quality [CLM-PI00090]; low-temperature/high-conversion slurry operation [CLM-PI00093]; selective catalytic in-situ upgrading [CLM-PI00094].

**Established limitations:** high hydrogen consumption at deep asphaltene conversion [CLM-PI00093]; solvent cost relative to heavy-oil price limiting in-situ solvent use [CLM-PI00096]; relatively low field success rate of ISC [CLM-PI00095]; metal/coke deactivation of residue catalysts [CLM-PI00087]. Named technologies are not ranked by performance [CLM-PI00097].

**Contradiction/qualification preserved.** The vendor description of commercial SDA/visbreaking is labelled `INDUSTRY_CLAIMED` [CLM-PI00098], while peer-reviewed reviews independently document the existence of these commercial route classes [CLM-PI00085][CLM-PI00097]. Both are retained with their evidence status.

## H. Recent developments and future directions

**Foundations:** the 2007 review establishing the carbon-rejection/hydrogen-addition organising principle [CLM-PI00085]; the 1993 DOE report on asphaltene cracking, hydroprocessing and solvent deasphalting [SRC-PI0049].

**Last 5–10 years:** a 2019 review systematises upgrading processes [CLM-PI00085]; 2021 in-situ upgrading review groups solvent/ISC/catalytic routes and documents economic barriers [CLM-PI00094][CLM-PI00096]; a 2024 review catalogues non-catalytic technologies and named hydroprocessing routes [CLM-PI00097]; a 2024 slurry-phase study explores low-temperature coke suppression [CLM-PI00093].

**Latest:** the most recent field-specific items with retrieved abstracts are the 2024 comparative hydrovisbreaking/hydrocracking study [CLM-PI00091][CLM-PI00092] and the 2024 two-stage slurry-phase study [CLM-PI00093]. No 2025–2026 residue-upgrading source in the consulted DOM-PI set provides a load-bearing operating result; `no citable data in the consulted sources` applies to such data.

**Plausible future directions (explicitly speculative):** (a) combined SDA–hydroconversion schemes tuned to metal/CCR feed boundaries [CLM-PI00090][CLM-PI00085]; (b) slurry-phase catalysts that lower the hydrogen penalty of asphaltene conversion [CLM-PI00093][CLM-PI00087]; (c) selective downhole catalytic upgrading with measured coke/metal deposition [CLM-PI00094][CLM-PI00095]. No maturity or importance ranking is asserted.

## I. Learning and literature pathway

**Foundational reviews:** Rana et al. (2007) on process technologies for heavy oils and residua, including the route taxonomy and technology list [CLM-PI00085][CLM-PI00087]; the DOE/OSTI report on asphaltene cracking in hydrotreating and solvent deasphalting [SRC-PI0049].

**Reviews (landscape maps):** EJERS (2019) overview of residue upgrading processes [CLM-PI00085]; Arabian Journal of Chemistry (2024) on emerging technologies and named hydroprocessing routes [CLM-PI00097]; Li et al. (2021) on in-situ upgrading [CLM-PI00094][CLM-PI00096].

**Original research:** Menoufy et al. (2014) hydrovisbreaking+hydrocracking comparison [CLM-PI00091][CLM-PI00092]; the 2024 two-stage slurry-phase study [CLM-PI00093]; Honeywell UOP vendor process descriptions [CLM-PI00098].

**Reading order:** carbon-rejection vs hydrogen-addition [CLM-PI00085] → SDA and combined schemes [CLM-PI00089][CLM-PI00090] → hydrocracking/coke induction [CLM-PI00091][CLM-PI00093] → in-situ routes and their constraints [CLM-PI00094][CLM-PI00096].

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| `FLD-RE-02`, `FLD-RE-07` | `related_to` | Hydroprocessing catalyst and deactivation fundamentals [CLM-PI00087] |
| `FLD-PI-03` Petroleum Characterisation | `related_to` | Asphaltene composition governs SDA and coking behaviour [CLM-PI00089][CLM-PI00051] |
| `FLD-PI-05` Refining and Petrochemicals | `related_to` | Hydrogen balance inherited from conversion-route comparison [CLM-PI00074] |
| `FLD-PI-02` Enhanced Oil Recovery | `related_to` | In-situ upgrading overlaps thermal/chemical recovery [CLM-PI00036] |
| `PRC-002` hydrocracking | `implemented_as` | Assigned process ID [CLM-PI00087] |
| `TEC-001`, `TEC-004`, `TEC-006` | `employs_technology` | Ebullated/slurry contacting, extraction contact, heat recovery |
| `SUB-PI-06-01` … `SUB-PI-06-04` | `subset_of` | Each listed subfield is a subset_of this field. All four assigned subfields treated |

**Claim IDs used:** CLM-PI00085, CLM-PI00086, CLM-PI00087, CLM-PI00088, CLM-PI00089, CLM-PI00090, CLM-PI00091, CLM-PI00092, CLM-PI00093, CLM-PI00094, CLM-PI00095, CLM-PI00096, CLM-PI00097, CLM-PI00098 (14 field claims; plus cross-field CLM-PI00036, CLM-PI00051, CLM-PI00074 where indicated). All resolve in `the collection's source recordsl` to sources SRC-PI0042 – SRC-PI0049 and cross-field sources SRC-PI0025 and SRC-PI0044.

**Explicit uncertainty statement:** The ~80% conversion / 5% coke / 98% HDS / 73% asphaltene-reduction set and the <0.8 wt% coke result are system-specific experimental values [CLM-PI00091][CLM-PI00093], not general design guarantees. Technology names are reported without performance ranking [CLM-PI00097]; the UOP description is INDUSTRY_CLAIMED with peer-reviewed corroboration of commercial availability [CLM-PI00098]. The Arrhenius form is a standard modelling expression, not an extracted numerical result. The 2026 CRC chapter was not read.
