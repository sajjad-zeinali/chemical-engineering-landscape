---
id: FLD-EN-05
title: Carbon Capture, Utilization and Storage
domain: DOM-EN
domain_name: Energy, Environment and Sustainability
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 5
claim_count: 10
subfields_covered: 3
coverage_notes: All three assigned subfields are evidenced from IPCC and IEA authoritative reports plus a peer-reviewed utilisation study. A genuine source disagreement on IEA capture-capacity figures is preserved in section G and in CLM-EN00031; no single value is silently selected.
---

# FLD-EN-05 — Carbon Capture, Utilization and Storage

## A. Overview and scope

This field studies the **complete CO₂ management chain**: separation of CO₂ from a source gas, its transport, its long-term storage, and its conversion into useful products. Its object is the chain and the interfaces between its stages, which is why it is not the home of the individual separation unit. Per taxonomy Rule 3, an absorption project belongs to FLD-SE-02, an adsorption project to FLD-SE-04 and a membrane project to FLD-SE-05; they are tagged with the application APP-002 and cross-linked here. Catalytic conversion chemistry belongs primarily to FLD-RE-02/07, and subsurface storage physics to FLD-PI-07.

Assigned subfields: absorption/adsorption capture (`SUB-EN-05-01`), conversion to fuels/chemicals (`SUB-EN-05-02`) and geological storage (`SUB-EN-05-03`). The authoritative definition is that CCS comprises separation of CO₂ from industrial and energy-related sources, transport to a storage location and long-term isolation from the atmosphere [CLM-EN00026].

**Out of scope:** the solvent-contacting equipment design (FLD-SE-02), the methanol synthesis reactor (FLD-RE-01), reservoir simulation (FLD-PI-01) and LCA of CCS chains (FLD-EN-09).

**Why it matters:** IEA reports large capture plants in gas processing, ethanol, methanol and hydrogen production at TRL 9–11 [CLM-EN00033], while announced 2030 capture capacity grew sharply in 2023 [CLM-EN00032]. The chain, not the individual unit, determines whether emissions are actually avoided.

## B. Scientific and engineering foundations

### 1. Reversible chemical absorption

Aqueous amines capture CO₂ through reversible acid–base chemistry, e.g.:

$$\mathrm{2\,RNH_2 + CO_2 \rightleftharpoons RNHCOO^- + RNH_3^+}$$

and, in the bicarbonate route,

$$\mathrm{RNH_2 + CO_2 + H_2O \rightleftharpoons RNH_3^+ + HCO_3^-}$$

`RNH₂` denotes an alkanolamine; the right-hand species are carbamate/bicarbonate and protonated amine. **Assumptions:** equilibrium describes the loaded solvent; real columns are rate- and mass-transfer-limited. **Significance:** because the reaction is reversible, the same solvent can be regenerated in a stripping column — the causal basis of the commercial absorption/stripping cycle described by the IPCC [CLM-EN00027]. Regeneration energy is the dominant operating penalty, and the open question `QST-EN-17` asks how to reduce it without losing capacity.

### 2. Solvent loading

$$\alpha = \frac{n_{\mathrm{CO_2}}}{n_{\text{amine}}}\quad(\text{mol CO}_2/\text{mol amine})$$

**Assumptions:** well-mixed lean/rich loadings at absorber/stripper outlets. **Significance:** the rich–lean loading difference multiplied by circulation rate fixes CO₂ captured per unit solvent; solvent degradation reduces effective `\alpha` over time (`QST-EN-18`, OPEN).

### 3. Supercriticality and storage depth

At depths of about 800 m or greater, injected CO₂ becomes a dense supercritical state because temperature and pressure increase with depth [CLM-EN00028]. **Assumptions:** normal geothermal and hydrostatic gradients. **Significance:** density maximises stored mass per pore volume, while buoyancy drives upward migration — hence caprock integrity is the central containment question.

### 4. Trapping mechanisms

Structural/stratigraphic trapping beneath an impermeable caprock acts first; residual (capillary) trapping immobilises CO₂ in pore space; solubility trapping dissolves CO₂ into brine; mineral trapping converts it to carbonate minerals [CLM-EN00029]. **Assumptions:** these mechanisms operate on different timescales, from years (structural) to centuries/millennia (mineral). **Significance:** long-term containment shifts from physical to chemical trapping; the rates are the subject of `QST-EN-22` (OPEN).

### 5. CO₂ utilisation thermodynamics

$$\mathrm{CO_2 + 3H_2 \rightleftharpoons CH_3OH + H_2O},\qquad \Delta H^\circ<0,\ \Delta n_{\text{gas}}<0$$

with the competing reverse water-gas shift `CO₂ + H₂ ⇌ CO + H₂O`. **Assumptions:** equilibrium reasoning; Cu/ZnO/Al₂O₃ is the industrial catalyst family adapted from syngas methanol synthesis [CLM-EN00030]. **Significance:** exothermicity favours low temperature and the negative mole change favours high pressure; selectivity to methanol rather than CO is the central catalyst problem, and net emissions reduction depends on the hydrogen source (`QST-EN-20`, OPEN).

## C. Subfields and research topics

| Subfield (ID) | Object | Maturity |
|---|---|---|
| Absorption/adsorption capture (`SUB-EN-05-01`) | Separation stage of the chain | Commercial in specific gas-processing contexts [CLM-EN00033] |
| Conversion to fuels/chemicals (`SUB-EN-05-02`) | CO₂ as carbon feedstock | Pilot/commercial niches; methanol route promising [CLM-EN00030] |
| Geological storage (`SUB-EN-05-03`) | Long-term containment | Commercial at scale in some basins [CLM-EN00028] |

**Topics:** `TOP-EN-09` (post-combustion amine capture) — `QST-EN-17` (lower regeneration energy — PARTLY_ADDRESSED) and `QST-EN-18` (impurity effects on solvent lifetime — OPEN). `TOP-EN-10` (utilisation) — `QST-EN-19` (durable high-pressure Cu-ZnO — PARTLY_ADDRESSED) and `QST-EN-20` (net emissions conditions — OPEN). `TOP-EN-11` (geological storage) — `QST-EN-21` (monitoring leakage — PARTLY_ADDRESSED) and `QST-EN-22` (mineral-trapping rates — OPEN). Known limitations (regeneration energy, need for >800 m depth [CLM-EN00028]) are kept separate from these questions.

## D. Research methods

- **MTH-029 breakthrough tests / MTH-028 adsorption isotherms** — measure capacity and selectivity of solid sorbents (home field FLD-SE-04). Limitation: humid flue gas changes competitive adsorption.
- **MTH-027 chromatography / MTH-023 FTIR** — quantify solvent degradation products and gas composition. Limitation: heat-stable salt accumulation is hard to close by mass balance.
- **MTH-030 reactor experimentation** — bench absorption/stripper loops and high-pressure methanol synthesis [CLM-EN00030]. Limitation: scale-up changes gas–liquid contacting.
- **MTH-001 CFD** — plume migration and near-wellbore flow (home field FLD-PI-01). Limitation: upscaling from core to field is uncertain.
- **MTH-031 LCA / MTH-032 TEA** — chain-level emissions and cost (shared with FLD-EN-09). Limitation: allocation between captured and utilisation products changes conclusions.
- **MTH-033 HAZOP** — CO₂ pipeline and injector hazard analysis (FLD-PS-05).

## E. Technologies and engineering systems

Technologies: amine absorber/stripper with reboiler (`PRC-004` is PSA but the absorber is a packed column `TEC-004`), solid-sorbent contactor (`TEC-013`), membrane contactor (`TEC-003`), CO₂ pipeline and injection well, methanol synthesis loop. *Schematic synthesis of the IPCC chain definition [CLM-EN00026]:*

```text
Source gas → [capture unit: absorption | adsorption | membrane] → CO2 stream
          → [compression/transport] → {geological injection into >~800 m formation  |  conversion reactor}
```

## F. Industrial applications

**Established commercial:** CO₂ capture in natural-gas processing, ethanol, methanol and hydrogen production, assessed at TRL 9–11 with nine large plants in the United States [CLM-EN00033]. Geological storage operates at scale where suitable formations exist [CLM-EN00028]. **Pilot/demonstration:** post-combustion capture on power plants and CO₂-to-fuels synthesis [CLM-EN00020]. **Laboratory:** novel sorbents and direct air capture (the IEA has a dedicated 2022 DAC report, but no performance numbers are asserted here). **Case study (documented):** IEA's CCUS Projects Explorer documents capture, transport, storage and utilisation projects worldwide [CLM-EN00019]. *Barriers documented:* regeneration energy [CLM-EN00027], depth requirement [CLM-EN00028], and the gap between announced and installed capacity [CLM-EN00031][CLM-EN00032].

## G. Current research and open problems

Open questions: `QST-EN-17`–`QST-EN-22`. **Contradiction preserved:** IEA sources give different capture-capacity figures — "more than 40 MtCO₂/yr" [CLM-EN00031] (SRC-EN0022), "almost 45 MtCO₂/yr" and "more than 50 MtCO₂/yr" on other IEA pages/snapshots. These likely reflect different reporting years and scope (installed vs operating vs announced); the source metadata and dates are retained and no single number is silently chosen. Announced 2030 capacity (>430 MtCO₂/yr) is explicitly a *planned* figure, not installed capacity [CLM-EN00032]. Scale-up, economic and regulatory constraints are discussed by IEA [CLM-EN00019][CLM-EN00020]; monitoring methods remain partly unresolved (`QST-EN-21`).

## H. Recent developments and future directions

The foundational IPCC SRCCS (2005) still defines the chain and mechanisms [CLM-EN00026][CLM-EN00027][CLM-EN00029]. Recent (5–10 year) developments are documented by IEA: rapid growth in announced capacity in 2023 [CLM-EN00032], formal TRL assignment for industrial capture [CLM-EN00033], and continuing expansion of the project database [CLM-EN00019]. Utilisation research now spans methanol [CLM-EN00030] and synthetic fuels [CLM-EN00020]. **Interpretive future direction:** CCS attached to bioenergy or cement could address residual emissions, but this is a plausible direction rather than an established commercial result from the consulted sources.

## I. Learning and literature pathway

**Foundational:** IPCC Special Report on CCS (SRC-EN0018) — read the Summary for Policymakers, Chapter 3 (capture) and Chapter 5 (storage). **Authoritative/current:** IEA About CCUS (SRC-EN0022), IEA CCUS in Clean Energy Transitions (SRC-EN0020) and the IEA CCUS hub/Projects Explorer (SRC-EN0019). **Utilisation research:** Yusuf et al. (2023) CO₂-to-methanol (SRC-EN0021). **Advanced:** IPCC Chapter 5 for supercriticality and trapping [CLM-EN00028][CLM-EN00029]. Separation-unit depth is to be sought in FLD-SE-02/04/05.

## Cross-references and evidence

| Related entity (ID) | Relation type | Reason |
|---|---|---|
| FLD-SE-02 / FLD-SE-04 / FLD-SE-05 | related_to | Home fields for absorption, adsorption and membrane separation units (Rule 3) |
| FLD-PI-07 | related_to | Underground CO₂ storage as a subsurface/reservoir object |
| FLD-RE-02 / FLD-RE-07 | related_to | Catalyst and reactor for CO₂ conversion |
| FLD-EN-09 | related_to | LCA/TEA of capture and utilisation chains |
| MTH-027, MTH-029, MTH-031, MTH-032 (vocab) | uses_method | Chromatography, breakthrough, LCA, TEA |
| TEC-004, TEC-013, TEC-003 (vocab) | employs_technology | Packed column, adsorbent contactor, membrane module |
| APP-002 (vocab) | serves_application | CO₂ utilization |

**Claim IDs used:** CLM-EN00026, CLM-EN00027, CLM-EN00028, CLM-EN00029, CLM-EN00030, CLM-EN00031, CLM-EN00032, CLM-EN00033.
