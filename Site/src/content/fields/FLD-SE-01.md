---
id: FLD-SE-01
title: Distillation
domain: DOM-SE
domain_name: Separation Processes and Unit Operations
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 6
claim_count: 10
subfields_covered: 5
coverage_notes: "All five assigned SUB-SE-01-* subfields are treated. Foundations, mechanisms, design methods, intensified technologies, industrial applications and open problems are sourced. Industrial-historical dates rest on one restricted S8 lead and are labelled as context; no S5/S6 plant data were retrieved."
---

# FLD-SE-01 — Distillation

## A. Overview and scope

Distillation separates liquid mixtures by transferring components between a rising vapour phase and a descending liquid phase in a column, exploiting differences in volatility. It is the reference separation operation against which other fluid-separation technologies are compared, and it remains the workhorse of petroleum refining, petrochemicals, natural-gas processing, solvents and alcohol production [CLM-SE00001][CLM-SE00006].

**Role in Chemical Engineering.** Distillation sits in `DOM-SE` but depends directly on `FLD-TF-03` (phase equilibria), `FLD-TF-02` (heat and mass transfer) and `FLD-PS-02` (steady-state and dynamic column models). Design, control and heat integration are shared with `FLD-PS-01`, `FLD-PS-03` and `FLD-PS-06`.

**Objectives.** (i) Achieve a specified product purity and recovery at minimum total annual cost; (ii) choose column sequence, internals and operating pressure; (iii) manage non-ideality (azeotropy, thermal sensitivity, wide boiling ranges); (iv) reduce energy demand through integration and intensification [CLM-SE00004][CLM-SE00008].

**Boundaries and out of scope.** Absorption (`FLD-SE-02`) transfers solutes into an external solvent; liquid–liquid extraction (`FLD-SE-03`) uses a second liquid rather than vapour; cryogenic air separation (`FLD-SE-09`) is distillation at low temperature with its own refrigeration cycle; reactive distillation is treated here as an intensified distillation configuration, while catalyst development belongs to `FLD-RE-02/07`. Separation by membranes (`FLD-SE-05`) is not distillation even when the driving force is a vapour-pressure difference.

## B. Scientific and engineering foundations

### 1. Vapour–liquid equilibrium and the separation criterion

For component *i*, the equilibrium ratio is $K_i = y_i/x_i$ (mole fraction in vapour over mole fraction in liquid), and the relative volatility is $\alpha_{ij} = K_i/K_j$. When $\alpha_{ij} > 1$, component *i* is enriched in the vapour. Repeated partial vaporization–condensation (stages) multiplies this small single-stage enrichment into a high-purity product [CLM-SE00001].

**Assumptions/limits.** Ideal-gas/ideal-liquid models give simple $K_i$; non-ideal systems need activity-coefficient or equation-of-state models. At an azeotrope $y_i = x_i$, so $\alpha_{ij} = 1$ and further stages cannot change composition: this is a thermodynamic boundary, not a design shortcoming [CLM-SE00001].

### 2. Stage balances and the McCabe–Thiele construction

For a binary system, the rectifying operating line is $y_{n+1} = (L/V)x_n + (D/V)x_D$ and the stripping line is $y_{m+1} = (\bar L/\bar V)x_m - (\bar B/\bar V)x_B$, where $L,V$ are liquid and vapour molar flows, $D$ distillate, $B$ bottoms and $x$ component mole fractions. Staircase construction between the operating lines and the equilibrium curve counts theoretical stages [CLM-SE00002].

**Constant molar overflow (CMO)** assumes equal molar vapour and liquid flow down and up the column, so enthalpy balances need not be solved stage by stage. CMO fails when heats of mixing, latent-heat differences or a strongly asymmetric feed split matter — typically with few stages or high relative volatility [CLM-SE00002].

**Significance.** The graphical method exposes the causal link between reflux, feed condition and stage count before rigorous simulation is attempted.

### 3. Minimum reflux, pinching and the reflux–stage trade-off

As reflux ratio $R = L/D$ decreases, the rectifying line pivots toward the equilibrium curve; at a pinch it touches the curve and the required stage count diverges. Minimum reflux $R_{min}$ and minimum stages $N_{min}$ (total reflux) bound the feasible design region. Total annual cost is minimized at a multiple of $R_{min}$ because higher reflux raises reboiler/condenser duty but reduces column height [CLM-SE00003].

### 4. Shortcut and rigorous calculation hierarchy

Fenske–Underwood–Gilliland-type methods estimate $N_{min}$, $R_{min}$ and actual stages for multicomponent feeds; rigorous stage-by-stage methods solve coupled material, equilibrium, summation and enthalpy (MESH) equations. Kister cautions that empirical data interpolation is often more reliable than untested correlations for tray efficiency and capacity phenomena [CLM-SE00005].

### 5. Internals and hydraulic limits

Tray and packed internals set capacity, pressure drop and mass-transfer efficiency. Vapour load sets column diameter through flooding; required separation sets height through stage count × HETP (packed) or stage count / tray efficiency [CLM-SE00009]. Above the flood point, entrainment and pressure drop rise sharply, so design operates at a fraction of flooding velocity.

### 6. Batch operation

For a simple batch still, the Rayleigh relation $\ln(W_0/W) = \int_{x_W}^{x_{W,0}} dx/(x_D - x_W)$ links remaining liquid $W$ and composition $x_W$ to instantaneous distillate composition $x_D$; constant-reflux and constant-distillate-composition policies therefore give different yield–purity paths [CLM-SE00007].

## C. Subfields and research topics

| Subfield ID | Name | Characteristic objects | Status |
|---|---|---|---|
| `SUB-SE-01-01` | binary/multicomponent | binary x–y analysis; multicomponent key components and MESH solution | Established |
| `SUB-SE-01-02` | azeotropic/extractive | entrainers, pressure-swing, heterogeneous azeotropes | Established, active |
| `SUB-SE-01-03` | batch | Rayleigh balance, cut strategies, variable reflux | Established |
| `SUB-SE-01-04` | column internals | trays, random/structured packing, distributors, demisters | Established |
| `SUB-SE-01-05` | energy integration | multiple effects, heat pumps, DWC, vapour recompression | Active |

**Research topics (object of study, not a method).**

- `TOP-SE-01` Equilibrium-stage design and the reflux–stage trade-off [CLM-SE00002][CLM-SE00003].
- `TOP-SE-02` Intensified and thermally coupled columns: dividing-wall, Kaibel and reactive dividing-wall columns [CLM-SE00004][CLM-SE00008].
- `TOP-SE-03` Batch and azeotropic/extractive distillation [CLM-SE00007][CLM-SE00001].

**Representative research questions.** `QST-SE-01` (reliable minimum-reflux for strongly non-ideal systems — open); `QST-SE-02` (pilot-to-plant efficiency transfer — partly addressed); `QST-SE-03` (control barriers to reactive DWC commercialization — open); `QST-SE-04` (systematic synthesis of multi-partition columns — partly addressed); `QST-SE-05` (entrainer strategy minimizing duty and solvent loss — partly addressed).

**Established vs emerging.** Stage design and internals are established; process intensification and operability of highly integrated columns are active. The distinction between an open question (QST-SE-03) and a known limitation (azeotropic boundary, CLM-SE00001) is explicit.

## D. Research methods

- **MTH-006 RSM/DoE** — screens operating variables and builds surrogate response surfaces for reflux, feed stage and product purity; limited to the sampled domain.
- **MTH-001 CFD** — resolves tray/packing hydrodynamics and maldistribution; expensive and sensitive to closure models.
- **MTH-034 pinch analysis** — targets heat integration around reboilers/condensers; does not itself size columns.
- **Steady-state/dynamic process simulation** (linked to `FLD-PS-02`) — MESH solution and control studies; results depend on property models and assumed efficiencies.
- **MTH-032 TEA** — compares intensified and conventional sequences on total annual cost; sensitive to energy-price assumptions.
- **Pilot-plant hydraulic testing** — still required for capacity and efficiency data where correlations are unvalidated [CLM-SE00005].

## E. Technologies and engineering systems

`TEC-004` packed column; tray columns; `TEC-003`-analogous structured high-area internals; reboiler and condenser (`TEC-006` heat exchanger); vacuum systems; dividing-wall and Kaibel shells [CLM-SE00008].

Text schematic — conventional versus intensified sequence (schematic synthesis of cited sources, not a plant drawing):

```
Conventional:  Feed -> Column 1 -> D1 (light) -> Column 2 -> D2 / B2
Intensified:   Feed -> [single shell | partition | side draws] -> D1 / D2 / B
                       ^ one reboiler, one condenser, suppressed remixing
```

The reactive dividing-wall column adds a reaction zone inside the partitioned shell, coupling conversion with immediate product removal [CLM-SE00004].

## F. Industrial applications

**Established commercial.** Crude-oil fractionation, naphtha and stabilizer columns, ethylene/propylene fractionation, solvent recovery, alcohol dehydration (with entrainer), natural-gas liquids [CLM-SE00002][CLM-SE00006]. Reference process `PRC-003` distillation.

**Pilot/demonstration.** Reactive dividing-wall columns: simulation literature reports large energy/capital savings and explicitly identifies gaps preventing commercialization [CLM-SE00004]; S8 feature records a 1930 patent and 1985 commercial DWC deployment as historical context only [CLM-SE00008].

**Laboratory.** Batch and laboratory scale column studies for azeotropic systems and novel internals. **Barriers documented:** control complexity, limited operating flexibility and lack of validated scale-up correlations [CLM-SE00004][CLM-SE00005]. Where no barrier was documented in the consulted sources, none is asserted.

## G. Current research and open problems

Open questions rather than established limitations are listed as `QST-SE-01`–`QST-SE-05`. Established limitations are the azeotropic composition boundary [CLM-SE00001], the divergence of stages at minimum reflux [CLM-SE00003], and poor external validity of efficiency correlations [CLM-SE00005]. Economic pressure comes from separations' large share of manufacturing cost [CLM-SE00006].

## H. Recent developments and future directions

Recent work concentrates on reactive and multi-partition dividing-wall columns, with reported simulation savings of 15%–75% energy and ≥20% capital relative to conventional flowsheets [CLM-SE00004]. Further directions: systematic configuration synthesis (`QST-SE-04`), dynamics and control of multi-reboiler/side-draw columns (`QST-SE-03`), and integration with heat pumps and vapour recompression (see `FLD-PS-06`). These are active research directions, not claims of universal industrial maturity.

## I. Learning and literature pathway

**Introductory.** Seader, Henley & Roper, *Separation Process Principles*, 3rd ed., Wiley, 2011 — equilibrium-stage and mass-transfer models, thermodynamics and diffusion [SRC-SE0001]. Treybal, *Mass-Transfer Operations*, 3rd ed., McGraw-Hill, 1980 — McCabe–Thiele and Ponchon–Savarit foundations [SRC-SE0003].

**Advanced.** Kister, *Distillation Design*, McGraw-Hill, 1992 — VLE, shortcut/rigorous design, tray efficiency, packed columns [SRC-SE0002]. Coulson & Richardson Vol. 2, 5th ed. — column internals and hydraulics [SRC-SE0012].

**Recent review.** Weinfeld, Owens & Eldridge, "Reactive dividing wall columns: A comprehensive review", *Chemical Engineering and Processing – Process Intensification*, 2018, doi:10.1016/j.cep.2017.10.019 [SRC-SE0014].

**Context.** Blahušiak et al., "Insights into the selection and design of fluid separation processes", *Sep. Purif. Technol.*, 2018, doi:10.1016/j.seppur.2017.10.026 — where distillation is intrinsically inefficient [SRC-SE0023].

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-TF-03` | related_to | VLE and K-values govern stage behaviour [CLM-SE00001] |
| `FLD-TF-02` | related_to | interphase heat/mass transfer sets stage efficiency [CLM-SE00009] |
| `FLD-PS-02` | uses_method | MESH and dynamic column simulation [CLM-SE00005] |
| `FLD-PS-06` | related_to | heat integration and intensification [CLM-SE00008] |
| `FLD-SE-09` | related_to | cryogenic distillation is a low-temperature specialization [CLM-SE00075] |
| `FLD-RE-02` | related_to | reactive distillation couples reaction and separation [CLM-SE00004] |
| `TEC-004` | employs_technology | packed/trayed column hardware [CLM-SE00009] |
| `PRC-003` | implemented_as | industrial distillation process [CLM-SE00006] |

**Claim IDs used:** CLM-SE00001 … CLM-SE00009; CLM-SE00075 (cross-field link).
