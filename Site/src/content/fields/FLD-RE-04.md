---
id: FLD-RE-04
title: Biocatalysis and Enzymatic Reaction Engineering
domain: DOM-RE
domain_name: Reaction Engineering and Catalysis
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 9
claim_count: 9
subfields_covered: 4
coverage_notes: "Foundational kinetics (Michaelis-Menten, progress-curve analysis), immobilization trade-offs, cofactor economics and commercial examples are well evidenced. Continuous-flow pilot data are review-level; detailed reactor design equations for enzymatic reactors were not verified and are marked NO_CITABLE_DATA_FOUND."
---

# FLD-RE-04 — Biocatalysis and Enzymatic Reaction Engineering

## A. Overview and scope

This field studies enzymes and other biocatalysts used as catalysts in reactors: their kinetic behaviour, their immobilization as reusable heterogeneous catalysts, the reactor configurations that exploit them, and the cofactor systems that make redox transformations economically feasible. It sits at the boundary with `DOM-BI`: strain/process development and enzyme production belong to `FLD-BI-02`, bioreactor design and sterile operation to `FLD-BI-01`, while the *reaction-engineering* treatment of the enzyme catalyst belongs here (overlap Rule 6).

The field matters because enzyme specificity can replace multi-step synthetic routes: immobilized enzymes are a routine manufacturing technology in the pharmaceutical, chemical and food industries [CLM-RE00032]. Its scientific distinctiveness is that the catalyst is a protein whose activity depends on conformation, pH, temperature and solvent environment — so reactor design and biocatalyst stabilization cannot be separated [CLM-RE00038].

**Out of scope:** whole-cell fermentation and bioreactor scale-up (`FLD-BI-01`, `FLD-BI-02`), downstream purification (`FLD-BI-03`), and drug delivery (`FLD-BI-05`).

## B. Scientific and engineering foundations

**Enzyme kinetics.** Michaelis and Menten showed that the initial rate is proportional to the enzyme–substrate complex concentration, giving

  v = Vmax [S] / (Km + [S]),

where v is initial rate, [S] substrate concentration, Vmax the limiting rate at saturating substrate, and Km the substrate concentration at half Vmax [CLM-RE00030]. Assumptions: enzyme–substrate complex forms by mass action, only a small fraction of substrate is bound so free substrate approximates total, and initial-rate conditions. Significance: at [S] << Km the reaction is first order in substrate; at [S] >> Km it is zero order and the enzyme is saturated — a direct causal link between substrate loading and reactor productivity.

A historical nuance matters: reanalysis of the original data showed Michaelis and Menten fitted full progress curves, including product inhibition, and that the single global constant they obtained was Vmax/Km (the specificity constant times enzyme concentration), not Km [CLM-RE00031]. This is a correction to the standard textbook story, retained rather than smoothed over.

**Immobilization as heterogeneous catalysis.** Attaching an enzyme to an insoluble support makes it a recyclable solid catalyst. The causal trade-off is documented: easier separation, lower downstream cost, reuse and improved stability are gained; lower intrinsic activity/rate, carrier cost and fouling are lost [CLM-RE00032]. Immobilization engineering is therefore an optimisation of *recovered* activity over cycles, not of initial activity [CLM-RE00038].

**Cofactor economics.** Oxidoreductases require nicotinamide cofactors that are consumed and must be regenerated. Their low molecular weight (NAD+ ≈ 663 g/mol) makes membrane retention difficult, and purchase cost makes single-use operation uneconomic; consequently applications have concentrated on high-value pharmaceuticals [CLM-RE00035]. Regeneration strategies — coupling a second enzyme, sacrificial substrates, membrane retention or cofactor immobilization — change the reactor from a single-enzyme system into a cascade with spatial and temporal organisation requirements [CLM-RE00036] [CLM-RE00037].

> **no citable data in the consulted sources:** explicit design equations for immobilized-enzyme packed-bed reactors (e.g., substrate consumption with axial position and effectiveness factors for enzyme layers) were not reproduced in the retrieved sources and are not asserted here.

## C. Subfields and research topics

| Subfield (from `fields.json`) | Scope | Evidence |
|---|---|---|
| `SUB-RE-04-01` immobilized enzymes | Support attachment, CLEAs, recovery and reuse | [CLM-RE00032] [CLM-RE00038] |
| `SUB-RE-04-02` enzyme kinetics | Initial-rate, progress-curve and inhibition analysis | [CLM-RE00030] [CLM-RE00031] |
| `SUB-RE-04-03` biocatalytic reactors | Column/flow configurations and cascade integration | [CLM-RE00033] [CLM-RE00037] |
| `SUB-RE-04-04` cofactor systems | Regeneration, immobilization and retention | [CLM-RE00035] [CLM-RE00036] |

Topics/questions in `this collection`: `TOP-RE-08` (`QST-RE-14`, `QST-RE-15`), `TOP-RE-09` (`QST-RE-16`).

**Open question:** how to design immobilization so that *recovered* activity improves (`QST-RE-14`). **Established limitation:** poor experimental design in immobilization studies yields suboptimal biocatalysts [CLM-RE00038] — this is a known methodological limitation, not an open scientific question.

## D. Research methods

- **Initial-velocity kinetic analysis** (`MTH-030` reactor experimentation; `MTH-007` ANOVA for design of experiments): estimate Vmax and Km; limitation is that initial rates discard product-inhibition information [CLM-RE00030] [CLM-RE00031].
- **Full progress-curve / global fitting** (`MTH-017` surrogate/statistical fitting where applied): fits integrated rate equations; limitation is parameter identifiability without broad substrate range [CLM-RE00031].
- **Immobilization screening** (`MTH-028` adsorption isotherms for adsorption-based immobilization; `MTH-026` rheometry for CLEA suspensions): compare activity, stability and leaching; limitation is that small libraries miss useful variants [CLM-RE00038].
- **Continuous-flow biocatalysis** (`TEC-002` microreactor; `TEC-003` membrane module for cofactor retention): measure total turnover number and space-time yield; limitation is enzyme deactivation over time [CLM-RE00036].
- **Chiral analysis** (`MTH-027` chromatography): enantiomeric excess [CLM-RE00033].

## E. Technologies and engineering systems

Technologies: immobilized-enzyme columns (packed beds of immobilized biocatalyst), cross-linked enzyme aggregates (combi-CLEAs for cascades), membrane retention modules (`TEC-003`), and continuous-flow microreactor platforms (`TEC-002`) [CLM-RE00032] [CLM-RE00037].

Cascade schematic (synthesis of cited sources):

```
substrate + enzyme A  --(cofactor consumed)--> intermediate
        + enzyme B --(cofactor regenerated)--> product
   cofactor retained by immobilization or membrane
```

Co-immobilisation of an oxidative and a reductive enzyme enables in-situ cofactor regeneration, as in a combi-CLEA of glycerol dehydrogenase and NADH oxidase [CLM-RE00032] [CLM-RE00037].

## F. Industrial applications

**Established commercial:** immobilized enzymes are routine in pharmaceutical, chemical and food manufacturing [CLM-RE00032]. Documented cases: BASF's use of immobilized *Candida antarctica* lipase B to make the chiral herbicide Dimethenamide-P with ee > 99% at < 60 °C [CLM-RE00033]; one-tonne-scale biodiesel conversion with 2.5 kg Lipozyme RM IM in 60 min at 50 °C [CLM-RE00034]. The 2018 review notes commercial scale-up in pharmaceutical, food and beverage industries and remaining barriers in biofuels and natural-gas conversion [CLM-RE00032].

**Pilot/demonstration:** continuous-flow cofactor-immobilized systems are demonstrated at laboratory-to-pilot scale [CLM-RE00036] [CLM-RE00037]; specific plant capacity data — `no citable data in the consulted sources`.

**Laboratory:** enzyme cascades, combi-CLEAs and membrane-retained cofactor systems [CLM-RE00032] [CLM-RE00037].

**Barriers documented:** cofactor cost and retention [CLM-RE00035] [CLM-RE00036]; enzyme leaching and deactivation [CLM-RE00036]; suboptimal immobilization protocol design [CLM-RE00038]; limited robustness for energy-sector processes [CLM-RE00032].

## G. Current research and open problems

Open questions: `QST-RE-14`, `QST-RE-15`, `QST-RE-16`. Established limitations: activity loss on immobilization [CLM-RE00032]; cofactor economics [CLM-RE00035]; enzyme deactivation in flow [CLM-RE00036]. Economic constraints are documented qualitatively; no full techno-economic assessment was retrieved — `no citable data in the consulted sources` for quantified TEA figures.

## H. Recent developments and future directions

**Foundations:** Michaelis–Menten 1913 [CLM-RE00030] and its 2011 reanalysis [CLM-RE00031].
**Recent research (5-10 years):** industrial immobilized-enzyme review (2018/2019) [CLM-RE00032] [CLM-RE00033]; circular-bioeconomy immobilization review (2021) [CLM-RE00032]; critical assessment of immobilization maturity (2022) [CLM-RE00038]; flow-cofactor reviews (2021, 2024) [CLM-RE00036] [CLM-RE00037].
**Latest advances:** hybrid enzyme–cofactor co-immobilization for universal flow platforms (2024) [CLM-RE00037].

Future directions, labelled as reasoned extrapolation: multi-enzyme cascade reactors with spatial control of enzyme placement; cheaper cofactor analogues or fully catalytic recycling loops; integration with continuous downstream processing. Not presented as established.

## I. Learning and literature pathway

**Foundational research:** Michaelis & Menten (1913) [CLM-RE00030] (SRC-RE0016); Johnson & Goody translation and reanalysis (2011) [CLM-RE00031] (SRC-RE0017).
**Reviews:** Chapman et al. (2018) industrial enzymes [CLM-RE00032] (SRC-RE0018); Basso & Serban (2019) immobilized enzymes [CLM-RE00033] (SRC-RE0019); Sheldon et al. (2021) immobilization frontiers [CLM-RE00032] (SRC-BI0056); critical maturity review (2022) [CLM-RE00038] (SRC-RE0048).
**Cofactor/flow:** Chemical Communications (2021) [CLM-RE00036] (SRC-RE0021); Journal of Flow Chemistry (2024) [CLM-RE00037] (SRC-RE0022); Reaction Chemistry & Engineering (2019) [CLM-RE00035] (SRC-RE0023).
**Introductory → advanced:** derive the Michaelis–Menten saturation behaviour [CLM-RE00030], then compare free versus immobilized performance [CLM-RE00032], then design a cofactor-recycling cascade and calculate a turnover-number target [CLM-RE00036].

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-BI-02` Fermentation and Enzyme Technology | related_to | enzyme production vs enzyme use [CLM-RE00032] |
| `FLD-BI-01` Biochemical Engineering and Bioreactors | related_to | reactor design boundary [CLM-RE00035] |
| `FLD-RE-02` Heterogeneous Catalysis | related_to | immobilization makes enzyme a heterogeneous catalyst [CLM-RE00032] |
| `FLD-RE-05` Microreactors and Process Intensification | employs_technology | flow biocatalysis [CLM-RE00036] |
| `TEC-002`, `TEC-003` | employs_technology | microreactor, membrane module [CLM-RE00036] [CLM-RE00037] |
| `MTH-030`, `MTH-027`, `MTH-028` | uses_method | kinetics, chiral chromatography, adsorption [CLM-RE00030] [CLM-RE00033] |
| `APP-006` Pharmaceutical manufacturing | serves_application | chiral active ingredients [CLM-RE00033] |

**Claim IDs used:** CLM-RE00030, CLM-RE00031, CLM-RE00032, CLM-RE00033, CLM-RE00034, CLM-RE00035, CLM-RE00036, CLM-RE00037, CLM-RE00038.
