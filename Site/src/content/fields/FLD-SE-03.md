---
id: FLD-SE-03
title: Liquid–Liquid Extraction
domain: DOM-SE
domain_name: Separation Processes and Unit Operations
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 9
subfields_covered: 4
coverage_notes: "All four SUB-SE-03-* subfields covered. Foundations, stagewise and rate-based design, solvent screening, hydraulics and reactive extraction are backed by one original research article and four reviews/textbooks. One unit inconsistency in a source is preserved as an UNCERTAIN claim rather than silently corrected. No vendor source was used."
---

# FLD-SE-03 — Liquid–Liquid Extraction

## A. Overview and scope

Liquid–liquid extraction (LLE) partitions a solute between two immiscible liquid phases: an aqueous feed (raffinate carrier) and an organic solvent phase (extract). It is selected when distillation is unattractive — close boiling points, azeotropes or thermally sensitive products — and is central to hydrometallurgy, pharmaceuticals, fine chemicals and biomass-derived platform chemicals [CLM-SE00018][CLM-SE00025].

**Role.** LLE draws on `FLD-TF-03` (liquid–liquid equilibrium, activity models), `FLD-TF-01` (drop and multiphase hydrodynamics) and `FLD-PS-02` (rate-based column models). Solvent recovery by distillation links it to `FLD-SE-01`; metal-selectivity chemistry links it to `FLD-PI-08`.

**Out of scope.** Solid–liquid leaching (`FLD-SE-06/07`), supercritical extraction and chromatography-based bioseparations (`FLD-BI-03`). Ion exchange on solid resins belongs to adsorption (`FLD-SE-04`).

## B. Scientific and engineering foundations

### 1. Distribution and selectivity

The distribution coefficient is $K_i = c_{i,d}/c_{i,c}$ (solute concentration in dispersed/extract phase over continuous/raffinate phase) and selectivity is $\beta = K_{solute}/K_{impurity}$. A large $K$ lowers solvent requirement; a large $\beta$ determines whether the impurity can be rejected at all [CLM-SE00018]. **Assumptions:** equilibrium reached, fixed temperature and pressure; kinetics and mutual solubility can invalidate simple $K$ estimates.

### 2. Stagewise contact and the solvent-to-feed ratio

For a single equilibrium stage, a solute mass balance gives $V_c c_{c,in} + V_d c_{d,in} = V_c c_{c,out} + V_d c_{d,out}$ with $c_{d,out} = K c_{c,out}$. Countercurrent cascades multiply this enrichment; the solvent-to-feed ratio $S/F = \dot V_d/\dot V_c$ trades solvent and recovery duty against extractor height [CLM-SE00019].

### 3. Why equilibrium-stage models are insufficient

HETS in extraction columns can vary by a factor of 6 with operating point and physicochemical properties, because drop size, hold-up, rising velocity and mass-transfer coefficient depend on the same properties [CLM-SE00020]. Population-balance models compute drop breakage and coalescence explicitly but are computationally expensive, limiting their use in large solvent screens [CLM-SE00024].

### 4. Mutual solubility as a causal chain

Mutual solubility changes phase compositions, hence density difference $\Delta\rho$, viscosity and interfacial tension. A smaller $\Delta\rho$ reduces disruptive turbulent energy and produces larger drops; larger drops reduce interfacial area but can increase hold-up. In one levulinic-acid case study, mixture properties reduced $\Delta\rho$ by 1%–32%, changed Sauter mean diameter by up to 22%, and changed column height from −2% to −30% relative to pure-component assumptions [CLM-SE00021].

### 5. Total-process economics

Minimum heat duty for LLE with high-boiling solvents is primarily feed-composition-dependent, while with low-boiling solvents the solvent-to-feed ratio dominates. LLE generally needs at least three columns (extractor, extract distillation, raffinate treatment) versus two for extractive distillation, so lower heat duty can coexist with higher capital cost [CLM-SE00025]. Raffinate recycle versus disposal/treatment can reverse solvent rankings [CLM-SE00022].

### 6. Reactive extraction and coordination chemistry

Metal extractants operate either in the metal's inner coordination sphere (donor atoms and arrangement set complex stability and selectivity) or by outer-sphere ion pairing/hydrogen bonding in low-polarity diluents [CLM-SE00023]. Reaction in the organic phase effectively increases the distribution coefficient and can make otherwise impossible separations feasible.

## C. Subfields and research topics

| Subfield ID | Name | Characteristic objects | Status |
|---|---|---|---|
| `SUB-SE-03-01` | solvent selection | distribution coefficient, selectivity, mutual solubility, recovery cost | Active |
| `SUB-SE-03-02` | agitated columns | pulsed sieve-plate, rotating disc, agitated extraction columns | Established |
| `SUB-SE-03-03` | stagewise design | equilibrium stages, HTU/NTU, HETS, rate-based models | Established |
| `SUB-SE-03-04` | reactive extraction | metal chelation, ion-pair extraction, acid–base complexation | Established, active |

**Research topics.**
- `TOP-SE-07` Solvent selection beyond distribution coefficient [CLM-SE00019][CLM-SE00025].
- `TOP-SE-08` Extraction-column hydrodynamics and multiscale modelling [CLM-SE00020][CLM-SE00024].
- `TOP-SE-09` Reactive and metallurgical solvent extraction [CLM-SE00023].

**Questions.** `QST-SE-11` (solvent ranking with raffinate recovery — PARTLY_ADDRESSED); `QST-SE-12` (can screening replace pilot testing — OPEN); `QST-SE-13` (transferable breakage/coalescence data — OPEN); `QST-SE-14` (in-situ plant-scale measurement — OPEN); `QST-SE-15` (predictive ligand design — PARTLY_ADDRESSED).

**Contradiction preserved.** The cost figure for the best solvent in [CLM-SE00022] is internally inconsistent in its source; the ranking is retained, the number is not.

## D. Research methods

- **Equilibrium-cell / shake-flask tests** — measure LLE tie lines and distribution coefficients; limitation: no hydrodynamics.
- **MTH-027 chromatography** — assay solute concentrations in both phases; limitation: sample preparation can disturb equilibrium.
- **MTH-001 CFD / multiscale CFD** — resolves drop populations and column flow; limitation: closure models for breakage/coalescence.
- **Population balance equations (PBE)** — explicit drop size distribution; limitation: computational cost [CLM-SE00024].
- **MTH-006 RSM/DoE** — screens solvent composition and S/F ratio; limited to the experimental domain.
- **MTH-032 TEA** — total-cost solvent ranking including solvent recovery and raffinate treatment [CLM-SE00022].
- **MTH-034 pinch analysis / shortcut distillation models** — estimate solvent-recovery duty before rigorous design [CLM-SE00025].

## E. Technologies and engineering systems

`TEC-005` agitated extractor; pulsed sieve-plate columns; rotating-disc and Oldshue–Rushton columns; mixer-settlers; centrifugal extractors; downstream distillation train for solvent and raffinate recovery [CLM-SE00026][CLM-SE00021].

```
Feed (aqueous) -> [ pulsed / agitated column ] -> Raffinate -> recycle or treatment
Solvent (organic) -> bottom/top -> Extract -> [ solvent recovery distillation ] -> product + recycled solvent
```

## F. Industrial applications

**Established commercial.** Rare-earth and base-metal separation by solvent extraction; pharmaceutical and fine-chemical recovery; petrochemical extractions [CLM-SE00023][CLM-SE00020].

**Pilot/demonstration.** Recovery of levulinic acid from lignocellulosic hydrolysate: model-based solvent screening with simultaneous column design, assuming 50 kt/a capacity and heterogeneous azeotrope handling [CLM-SE00021][CLM-SE00022]. This is a simulation case study, not a demonstrated commercial plant.

**Laboratory.** Drop-size and concentration-field measurement, NRTL parameter regression, and new solvent systems including ionic liquids and deep eutectic solvents (the latter mentioned in reviewed future-work context, not quantified here).

**Barriers documented.** Pilot testing remains necessary for reliable scale-up [CLM-SE00026]; solvent dissolved in raffinate creates cost and environmental obligations [CLM-SE00022]; multicomponent mass transfer and real feed impurities are not covered by current screening models [CLM-SE00021].

## G. Current research and open problems

Open questions `QST-SE-11`–`QST-SE-15`. Established limitations: factor-of-6 HETS variability [CLM-SE00020], higher column count than extractive distillation [CLM-SE00025], and dependence on pilot data [CLM-SE00026]. Reviews call for in-situ real-time analysis and models resolving microscopic interfacial behaviour and mass-transfer coupling [CLM-SE00026].

## H. Recent developments and future directions

Recent work couples solvent screening with column dimensioning and solvent recovery in one optimization, showing that fluid dynamics can change solvent ranking [CLM-SE00020][CLM-SE00022]. A 2021 review documents drop-based modelling and multiscale CFD plus process intensification, and identifies digitalization and sustainability as drivers [CLM-SE00026]. Future directions: holistic solvent/flowsheet co-design, microscopic interfacial models, and novel internals — stated as research directions, not achieved results.

## I. Learning and literature pathway

**Introductory.** Treybal, *Mass-Transfer Operations*, 3rd ed., McGraw-Hill, 1980 — liquid equilibria, stagewise and differential extractors [SRC-SE0003]. Seader, Henley & Roper, *Separation Process Principles*, 3rd ed. [SRC-SE0001].

**Advanced.** Coulson & Richardson Vol. 2, 5th ed. — liquid–liquid contact and column hydraulics [SRC-SE0012]. Wilson et al., "Solvent extraction: the coordination chemistry behind extractive metallurgy", *Chem. Soc. Rev.* 43, 123–134 (2014), doi:10.1039/C3CS60275C [SRC-SE0022].

**Original research.** Kampwerth, Roth, Polte & Jupke, *Ind. Eng. Chem. Res.* 61(9), 3374–3382 (2022), doi:10.1021/acs.iecr.1c03312 — rate-based extraction model coupled to solvent-recovery distillation, including raffinate options [SRC-SE0021].

**Recent review.** Zhang, Wang & Fei, *CIESC Journal* 72(12), 6016–6029 (2021), doi:10.11949/0438-1157.20210922 [SRC-SE0020]. Selection framework: Blahušiak et al., 2018 [SRC-SE0023].

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-TF-03` | related_to | liquid–liquid equilibrium and activity models [CLM-SE00021] |
| `FLD-TF-01` | related_to | drop and multiphase hydrodynamics [CLM-SE00024] |
| `FLD-SE-01` | related_to | solvent recovery and azeotropic raffinate treatment [CLM-SE00022][CLM-SE00025] |
| `FLD-PI-08` | serves_application | hydrometallurgical metal separation [CLM-SE00023] |
| `TEC-005` | employs_technology | agitated extractor [CLM-SE00026] |
| `MTH-001` | uses_method | multiscale CFD of column hydrodynamics [CLM-SE00024] |
| `MTH-032` | uses_method | total-cost solvent ranking [CLM-SE00022] |

**Claim IDs used:** CLM-SE00018 … CLM-SE00026.
