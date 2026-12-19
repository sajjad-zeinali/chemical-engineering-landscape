---
id: FLD-RE-07
title: Catalyst Materials, Synthesis and Deactivation
domain: DOM-RE
domain_name: Reaction Engineering and Catalysis
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 11
claim_count: 14
subfields_covered: 6
coverage_notes: "Post-2020 regeneration and characterization evidence is now sourced: a 2020 coke-regeneration review, a 2022 deactivation/regeneration review with TGA/XPS/XRD/SEM data and synthesis detail, and a 2024 operando-regeneration primary paper. Remaining limits: the 2020 and 2024 records are metadata/abstract-level only, characterization values are review-cited rather than independently reproduced, and no quantitative deactivation kinetic constants were retrieved (NO_CITABLE_DATA_FOUND)."
---

# FLD-RE-07 — Catalyst Materials, Synthesis and Deactivation

## A. Overview and scope

This field studies how solid catalysts are designed and prepared, how their structure is characterised, and how they lose activity or selectivity over time. Its object of study is the *catalyst lifecycle*: synthesis → structure → performance → deactivation → regeneration or replacement. It supplies the materials basis for `FLD-RE-02` (catalytic reactors) and overlaps `FLD-MA-04` (porous/framework materials) and `FLD-MA-03` (nanomaterials); a zeolite studied as a catalyst support belongs here with a secondary tag to `FLD-MA-04`.

The field matters economically and scientifically: deactivation is inevitable, with reported timescales from seconds to years and costs in the billions of dollars per year for replacement and downtime [CLM-RE00059]. It matters mechanistically because each deactivation route acts through a distinct physical or chemical pathway, so prevention and regeneration must be mechanism-specific [CLM-RE00055].

**Out of scope:** reactor hydrodynamics and transport coupling (`FLD-RE-02`), catalyst-ready device engineering (`FLD-EN-01`), and general materials synthesis not tied to catalytic function (`DOM-MA`).

## B. Scientific and engineering foundations

**Canonical mechanism classification.** Bartholomew's review classifies intrinsic deactivation into six types: (i) poisoning, (ii) fouling, (iii) thermal degradation and sintering, (iv) vapor compound formation accompanied by transport, (v) vapor–solid and solid–solid reactions, and (vi) attrition/crushing [CLM-RE00055]. Argyle and Bartholomew group these by type — chemical, thermal, mechanical — while retaining the mechanism-level list [CLM-RE00056]. This two-level classification is the analytical framework of the field.

**Poisoning.** Poisoning is strong chemisorption of reactants, products or impurities on sites that would otherwise catalyse the reaction. Whether a species is a poison is *operational*: it depends on adsorption strength relative to competing species [CLM-RE00056]. **Mechanism → consequence:** a poison that binds more strongly than the reactant reduces the density of available sites; if adsorption is reversible, changing feed composition can restore activity, whereas irreversible chemisorption cannot [CLM-RE00056].

**Coking and fouling.** For coke-insensitive reactions on metals, the deactivation rate follows

  r_d = r_f - r_g,

where r_f is the rate of formation of coke precursors and r_g is their gasification rate [CLM-RE00057]. Assumptions: coke precursors formed on active sites can be removed by hydrogen or another gasifying agent. Significance: deactivation can be suppressed by changing gas composition or temperature to increase r_g, not only by changing the catalyst.

**Sintering.** Thermally induced deactivation reduces catalytic surface area through crystallite growth, described by atomic migration or crystallite migration models [CLM-RE00058]. **Mechanism → consequence:** larger crystallites expose less surface per unit mass; pore openings can shrink or close, making active species inaccessible. Support chemistry can stabilise or destabilise against this process [CLM-RE00058].

**Mechanical and other routes.** Attrition and crushing remove catalytic material by abrasion and reduce internal surface area by mechanically induced particle breakage [CLM-RE00061]. Vapor formation and vapor–solid/solid–solid reactions convert active phases into volatile or inactive compounds [CLM-RE00055].

**Synthesis and structure links (now sourced).** A 2022 review documents co-precipitation as the common preparation route for CuO/ZnO/Al2O3 methanol-synthesis catalysts, with typical compositions of about 50-70% CuO, 20-50% ZnO and 5-20% Al2O3; copper particle size and dispersion depend on the Cu/Zn ratio, calcination temperature and the precipitant used, while support oxides and promoters such as Zr, Mg and La modify dispersion and acidity [CLM-RE00083]. **Mechanism → consequence:** acid-site strength controls the dehydration pathway; strong acid sites accelerate coke formation, so synthesis choices that tune acidity also change the deactivation route. These are typical composition ranges for one catalyst family, not a universal recipe.

**Post-mortem characterization data.** The same review reports TGA mass loss below 200 C assigned to water desorption, 200-500 C to amorphous carbon and higher temperatures to fibrous/graphitic carbon, with coke combustion around 640-750 C; in-situ synchrotron XRD showed copper crystallites growing from about 8.5 nm at 250 C to 15 nm at 500 C, and SEM showed grains increasing from about 30 nm to 50 nm after reaction [CLM-RE00081]. **Assumptions:** values are quoted from several different primary studies with differing catalysts and conditions and are examples of characterization evidence, not universal thresholds.

> **no citable data in the consulted sources:** quantitative kinetic constants for individual deactivation mechanisms were still not reproduced in the consulted sources and are not asserted here.

## C. Subfields and research topics

| Subfield (from `fields.json`) | Scope | Evidence |
|---|---|---|
| `SUB-RE-07-01` Synthesis routes | Preparation methods and design workflows | [CLM-RE00062] (generic, no recipes) |
| `SUB-RE-07-02` characterization | In-situ/operando methods linking structure to performance | [CLM-RE00062] |
| `SUB-RE-07-03` poisoning | Strong chemisorption and competitive adsorption | [CLM-RE00056] |
| `SUB-RE-07-04` coking | Carbon deposition, gasification balance | [CLM-RE00057] |
| `SUB-RE-07-05` sintering | Crystallite growth, area loss | [CLM-RE00058] |
| `SUB-RE-07-06` regeneration | Rejuvenation versus replacement | [CLM-RE00060] [CLM-RE00063] |

Topics/questions: `TOP-RE-14` (`QST-RE-24`, `QST-RE-25`), `TOP-RE-15` (`QST-RE-26`), `TOP-RE-16` (`QST-RE-27`, `QST-RE-28`).

**Open questions:** the coke-sensitive/insensitive transition (`QST-RE-24`), dominant sintering mechanism under cycling (`QST-RE-25`), and whether operando characterization can separate reversible restructuring from permanent deactivation (`QST-RE-28`). **Established limitations:** all catalysts decay; lifetimes and regeneration options are mechanism-dependent [CLM-RE00059] [CLM-RE00063].

## D. Research methods

- **Deactivation testing and lifetime measurement** (`MTH-030` reactor experimentation): track activity/selectivity versus time on stream; limitation is that accelerating conditions may change the mechanism [CLM-RE00059].
- **Surface and bulk characterization** (`MTH-019` XPS, `MTH-020` SEM/TEM, `MTH-021` XRD, `MTH-025` BET, `MTH-023` FTIR as relevant; `MTH-024` TGA-FTIR for coke):** in-situ/operando methods are emphasised in catalyst design overviews [CLM-RE00062]; a 2022 review supplies concrete TGA, XPS, XRD, SEM and in-situ diffraction/FTIR examples linked to coke, leaching and sintering [CLM-RE00081], and a 2024 study uses operando regeneration to follow reversible coke removal [CLM-RE00082]. Quantitative deactivation kinetic constants remain — `no citable data in the consulted sources`.
- **Mechanism diagnosis** (adsorption isotherms `MTH-028`, breakthrough tests `MTH-029` where poison uptake is measured): distinguish poisoning from fouling by adsorption strength and deposit location [CLM-RE00056].
- **Regeneration trials** (`MTH-030`): compare restored performance with fresh catalyst [CLM-RE00060].
- **Computational/kinetic tools** (`MTH-001` CFD, `MTH-017` surrogates where used): listed among modern catalyst design tools [CLM-RE00062].

## E. Technologies and engineering systems

Technologies: supported catalysts, regenerators (for fluidized catalytic cracking and SCR systems), and catalyst handling systems for attrition-prone service [CLM-RE00059] [CLM-RE00060] [CLM-RE00061]. The `TEC-001` fluidized/spouted bed is relevant because attrition and regeneration are coupled in circulating systems [CLM-RE00061].

Lifecycle schematic (synthesised from cited reviews):

```
precipitate/impregnate -> dry/calcine -> activate -> operate
   -> [poison | coke | sinter | vapor formation | attrition]
   -> diagnose mechanism -> regenerate (if possible) or replace
```

Each deactivation route maps to a different feasible intervention [CLM-RE00055] [CLM-RE00063].

## F. Industrial applications

**Established commercial:** ammonia-synthesis iron catalysts lasting 5-10 years and cracking catalysts with mortality on the order of seconds illustrate the enormous lifetime range [CLM-RE00059]. Selective catalytic reduction (SCR) catalysts for NOx from utility boilers are a documented commercial case: high-dust catalyst life of 2-3 years can be extended by regeneration, and regeneration has returned performance to original or better after long exposure to fly ash, foulants and poisons [CLM-RE00060]. Fischer–Tropsch cobalt catalysts are a second case-study area for sintering, coking and regeneration [CLM-RE00055]. Refining and petrochemical sectors rely mainly on heterogeneous catalysts [CLM-RE00064].

**Pilot/demonstration:** targeted regeneration studies for specific poison/foulant combinations are reviewed [CLM-RE00063]; a 2020 review is devoted to coke-removal regeneration methods including oxidation, gasification and hydrogenation [CLM-RE00080], and a 2024 Chem Catalysis paper uses operando regeneration to follow the reversible coke removal in methanol-to-hydrocarbons catalysis [CLM-RE00082]. These are literature-level and experimental studies, not plant campaigns; plant-scale quantitative regeneration results were not retrieved — `no citable data in the consulted sources`.

**Laboratory:** mechanism classification and accelerated deactivation tests [CLM-RE00055] [CLM-RE00059].

**Barriers documented:** cost of replacement and downtime [CLM-RE00059]; irreversible poisoning and structural change [CLM-RE00056]; mechanical attrition [CLM-RE00061]. GDP-attribution estimates differ across authoritative sources and are preserved as a disagreement rather than merged [CLM-RE00064].

## G. Current research and open problems

Open questions `QST-RE-24` to `QST-RE-28`. Established limitations: the six mechanism classes are well known but their relative importance is system-specific [CLM-RE00055]; regeneration is not universally feasible [CLM-RE00063]. Economic constraints are documented at an order-of-magnitude level [CLM-RE00059]; environmental and regulatory constraints are `no citable data in the consulted sources` in the consulted sources.

## H. Recent developments and future directions

**Foundations:** Bartholomew (2001) mechanism review [CLM-RE00055] [CLM-RE00056] [CLM-RE00057] [CLM-RE00058].
**Recent research (5-10 years):** Argyle and Bartholomew (2015) comprehensive deactivation/regeneration review with SCR and Fischer–Tropsch case studies [CLM-RE00059] [CLM-RE00060] [CLM-RE00063]; ACS overview (2013) of modern catalyst design integrating in-situ characterization and computation [CLM-RE00062]; Innovate UK/KTN (2021) market and strategic-areas report [CLM-RE00064]; institutional catalysis programmes (2025) emphasising alternative feedstocks and single-atom catalysis [CLM-RE00064].
**Post-2020 additions:** Zhou et al., *Chinese Journal of Catalysis* 41(7):1048-1061 (2020), a review of catalyst regeneration after coke deactivation [CLM-RE00080]; Sobczak et al., *Energies* 15(15):5420 (2022), synthesis, characterization and regeneration of DME catalysts [CLM-RE00083] [CLM-RE00081]; van Vreeswijk et al., *Chem Catalysis* 4(11):101134 (2024), operando regeneration in the methanol-to-hydrocarbons process [CLM-RE00082].
**Latest advances:** the 2024 operando-regeneration study is the most recent verified primary-research record in the sources consulted for this collection [CLM-RE00082]; `no citable data in the consulted sources` for verified 2025-2026 regeneration-mechanism results.

Speculative directions, labelled: mechanism-specific regeneration protocols guided by operando characterization; catalyst designs tolerant to variable feedstock (biomass, plastic waste) [CLM-RE00064]. Not presented as established.

## I. Learning and literature pathway

**Foundational review:** Bartholomew, *Mechanisms of catalyst deactivation*, Applied Catalysis A (2001) [CLM-RE00055] [CLM-RE00056] [CLM-RE00057] [CLM-RE00058] (SRC-RE0005).
**Comprehensive modern review:** Argyle & Bartholomew, *Heterogeneous Catalyst Deactivation and Regeneration: A Review*, Catalysts (2015) [CLM-RE00059] [CLM-RE00060] [CLM-RE00061] [CLM-RE00063] (SRC-RE0006).
**Design context:** ACS Symposium Series overview (2013) [CLM-RE00062] (SRC-RE0039).
**Post-2020 regeneration and characterization:** Zhou et al., *Chinese Journal of Catalysis* 41(7):1048-1061 (2020) [CLM-RE00080] (SRC-RE0060); Sobczak et al., *Energies* 15(15):5420 (2022) [CLM-RE00081] [CLM-RE00083] (SRC-RE0058); van Vreeswijk et al., *Chem Catalysis* 4(11):101134 (2024) [CLM-RE00082] (SRC-RE0059).
**Authoritative/economic context:** University pages [CLM-RE00064] (SRC-RE0034, SRC-RE0035), Innovate UK/KTN report [CLM-RE00064] (SRC-RE0036), American Chemistry Council factsheet [CLM-RE00064] (SRC-RE0037), EFCATS roadmap [CLM-RE00064] (SRC-RE0038).
**Textbook for fundamentals:** Bartholomew & Farrauto, *Fundamentals of Industrial Catalytic Processes*, cited within the consulted reviews (bibliographic metadata present in retrieved reference lists; full text not retrieved — not registered as a source here).
**Introductory → advanced:** learn the six mechanism classes [CLM-RE00055], then derive r_d = r_f - r_g for a coke-insensitive system [CLM-RE00057], then evaluate regeneration options against mechanism [CLM-RE00063].

## Cross-references and evidence

| Related field / entity | Relation type | Basis |
|---|---|---|
| `FLD-RE-02` Heterogeneous Catalysis and Catalytic Reactors | related_to | supplies catalyst behaviour in reactors [CLM-RE00055] |
| `FLD-MA-04` Porous and Framework Materials | related_to | supports and framework materials [CLM-RE00062] |
| `FLD-MA-03` Nanomaterials | related_to | supported metal crystallites and sintering [CLM-RE00058] |
| `FLD-PI-05` Refining, Petrochemicals | related_to | refining catalysts [CLM-RE00064] |
| `FLD-EN-06` Air Pollution Control | related_to | SCR NOx catalysts [CLM-RE00060] |
| `TEC-001` fluidized/spouted bed | employs_technology | attrition and regeneration in circulating systems [CLM-RE00061] |
| `MTH-019`, `MTH-020`, `MTH-021`, `MTH-025` | uses_method | in-situ and ex-situ characterization [CLM-RE00062] |
| `APP-001`, `APP-003` | serves_application | hydrogen and olefin catalytic routes [CLM-RE00064] |

**Claim IDs used:** CLM-RE00055, CLM-RE00056, CLM-RE00057, CLM-RE00058, CLM-RE00059, CLM-RE00060, CLM-RE00061, CLM-RE00062, CLM-RE00063, CLM-RE00064, CLM-RE00080, CLM-RE00081, CLM-RE00082, CLM-RE00083.
