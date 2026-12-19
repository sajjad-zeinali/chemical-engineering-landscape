---
id: FLD-MA-04
title: Porous and Framework Materials
domain: DOM-MA
domain_name: Materials, Polymers and Product Engineering
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 9
claim_count: 16
subfields_covered: 4
coverage_notes: "MOFs, zeolites, BET characterization and hierarchical pores are strongly evidenced by primary papers, reviews and a government SOP. Activated carbons are represented comparatively (as a benchmark for surface area) rather than through a dedicated synthesis source; no unstated capacity or performance figures are asserted."
---

# FLD-MA-04 — Porous and Framework Materials

## A. Overview and scope

Porous and Framework Materials studies solids with *designed, accessible void space*: metal–organic frameworks (MOFs/ZIFs), zeolites, activated carbons and materials with hierarchical pore networks. The object of study is the **pore architecture** — pore size, volume, connectivity, surface chemistry and active-site density — and its causal link to adsorption, diffusion and catalysis [CLM-MA00039]. The field is distinct from FLD-SE-04 (adsorption processes), which owns the cyclic process and contactor; here the material is the object, and separation/catalysis are the applications it serves (taxonomy Rule 1).

**Role within Chemical Engineering.** Porous solids underpin gas separations (FLD-SE-04), heterogeneous catalysis (FLD-RE-02/07), gas storage and carbon capture (FLD-EN-05). This field supplies the design rules linking molecular-scale structure to equipment-scale performance [CLM-MA00051].

**Explicitly out of scope:** adsorption cycle design and breakthrough modeling (FLD-SE-04); membrane modules (FLD-SE-05); catalyst reactor engineering (FLD-RE-02); carbon/2D layered materials without designed porosity (FLD-MA-05).

## B. Scientific and engineering foundations

### B.1 Porosity as a design variable

Specific surface area $S$, pore volume $V_p$, pore-size distribution and pore connectivity are the measurable descriptors of a porous solid [CLM-MA00039]. They are not intrinsic constants: they depend on probe molecule and analysis conditions, so reported values must carry method context (CLM-MA00042 context). The governing causal relationship is:

$$ \text{framework topology + active sites} \;\rightarrow\; \text{accessible surface and diffusion paths} \;\rightarrow\; \text{capacity, selectivity, rate} $$

This cross-scale chain is the field's organizing principle [CLM-MA00051].

### B.2 BET theory and surface-area determination

BET theory extends Langmuir's monolayer model to multilayer physisorption: the first adsorbed layer has a distinct binding energy, while the second and higher layers behave like the liquefied bulk gas [CLM-MA00040]. The BET equation is [CLM-MA00041]:

$$ \frac{n}{n_m} = \frac{C\,(P/P_0)}{(1-P/P_0)\left[1+(C-1)(P/P_0)\right]} $$

where $n$ is moles adsorbed at relative pressure $P/P_0$, $n_m$ the monolayer capacity, and $C$ a constant related to the heat of adsorption ($C \approx \exp[(E_1-E_L)/RT]$). Linearization gives:

$$ \frac{X}{n(1-X)} = \frac{C-1}{n_m C}X + \frac{1}{n_m C}, \qquad X=P/P_0 $$

with $n_m$ and $C$ from slope and intercept [CLM-MA00041]. **Assumptions:** well-defined adsorption sites, one molecule per site, only vertical interactions between layers, top layer in equilibrium with gas, homogeneous heat of adsorption per layer, and infinite adsorption at saturation [CLM-MA00040]. **Engineering significance:** $n_m$ combined with adsorbate cross-sectional area gives specific surface area in m$^2$/g [CLM-MA00042]. **Validity limit:** the classical linear window is $0.05 \lesssim P/P_0 \lesssim 0.3$–0.35, which is inadequate for many microporous solids; self-consistency criteria are now preferred [CLM-MA00041].

### B.3 Reticular synthesis and MOFs

MOFs are crystalline frameworks built by linking metal clusters (secondary building units, SBUs) with polytopic organic linkers — "reticular synthesis" [CLM-MA00045]. MOF-5, Zn$_4$O(BDC)$_3$, uses octahedral Zn$_4$O(COO)$_6$ SBUs joined by 1,4-benzenedicarboxylate linkers into a cubic *pcu* net; it stays crystalline when fully desolvated and is thermally stable to about 300 °C [CLM-MA00043]. It was reported with 61% porosity and BET area 2320 m²/g (2900 m²/g Langmuir), above common zeolites and activated carbons [CLM-MA00044]. **Assumptions** behind such values: reversible, complete activation without framework collapse; the measured area depends on adsorbate and analysis model [CLM-MA00042]. HKUST-1, [Cu$_3$(TMA)$_2$(H$_2$O)$_3$]$_n$, is a chemically functionalizable nanoporous analogue from the same period [CLM-MA00046]. More than 20,000 MOFs had been reported by 2013 — a publication-count indicator, not evidence of importance or maturity [CLM-MA00045]. Hydrogen-storage studies demonstrated gas-storage use of designed porosity [CLM-MA00047].

### B.4 Zeolites and shape selectivity

Zeolites are crystalline microporous solids and are among the most important industrial catalysts and adsorbents, valued for **shape selectivity** — the pore network admits only certain reactants or transition states [CLM-MA00048]. The governing difficulty is **diffusion limitation**: micropores constrain bulky molecules, lowering effectiveness and accelerating deactivation [CLM-MA00049]. The effectiveness factor of a catalyst particle depends on the ratio of reaction rate to intracrystalline diffusion rate, so pore architecture and active-site distribution must be co-designed.

### B.5 Hierarchical porosity

Hierarchical zeolites add meso-/macropores to intrinsic microporosity by templating (soft/hard) or post-synthetic demetallization (desilication, dealumination) [CLM-MA00049]. The causal effect: added pores shorten diffusion path length and raise effective diffusivity → higher accessibility and faster transport. But a documented **contradiction/trade-off** must be preserved: the mesopore surface lacks micropore shape selectivity, and excessive mesoporosity can lower the density of accessible acid sites, reducing activity or selectivity [CLM-MA00050]. Sources disagree on the net effect for specific reactions; both outcomes are retained rather than averaged.

## C. Subfields and research topics

| Subfield ID | Name | Status |
|---|---|---|
| SUB-MA-04-01 | MOFs/ZIFs | Strongly evidenced (CLM-MA00043–00047) |
| SUB-MA-04-02 | Zeolites | Strongly evidenced (CLM-MA00048, 00049) |
| SUB-MA-04-03 | Activated carbons | Comparative evidence via CLM-MA00042, 00044; no dedicated synthesis source |
| SUB-MA-04-04 | Hierarchical pores | Strongly evidenced (CLM-MA00049, 00050) |

**Research topics (proposed TOP IDs):** TOP-MA-16 MOF design and gas storage (QST-MA-31/32); TOP-MA-17 Zeolite catalysis (QST-MA-33/34); TOP-MA-18 Surface-area/pore characterization (QST-MA-35/36); TOP-MA-19 Hierarchical pore architectures (QST-MA-37/38); TOP-MA-20 Framework stability and deployment (QST-MA-39/40). Established: BET theory (1938), MOF-5 (1999), hierarchical zeolite synthesis [CLM-MA00041] (00043 00049). Emerging: self-consistent BET analysis, connected secondary porosity, stability engineering [CLM-MA00041] (00050). Open question: how to add mesopores without losing shape selectivity (QST-MA-37); known limitation: BET linear-range ambiguity (CLM-MA00041) and stability/cost barriers [CLM-MA00015] (evidence).

## D. Research methods

- **Gas physisorption and BET analysis (MTH-025):** surface area and micropore analysis [CLM-MA00041] (00042); limitation — model/adsorbate dependence and linear-range choice.
- **X-ray diffraction (MTH-021):** framework structure and crystallinity [CLM-MA00043]; limitation — loses sensitivity for amorphous or heavily defective phases.
- **Microscopy (SEM/TEM, MTH-020):** visualizing hierarchical pore networks [CLM-MA00018] (evidence); limitation — local rather than bulk representativeness.
- **Adsorption isotherms (MTH-028) and breakthrough tests (MTH-029):** capacity and dynamic performance; limitation — equilibrium data do not fix kinetics.
- **Electron microscopy/spectroscopy (MTH-019):** active-site environment; limitation — beam damage in frameworks.
- **Diffusion measurements (candidate MTH addition):** effective diffusivity in hierarchical pores; limitation — multi-scale transport coupling [CLM-MA00049].

## E. Technologies and engineering systems

Materials and systems: MOF and zeolite synthesis (solvothermal, templated, post-synthetic), activated-carbon production, pelletization/shaping, adsorbent contactors (TEC-013) and fixed beds for catalysis/adsorption. The USACE SOP provides a standardized operating procedure for BET surface-area measurement [CLM-MA00042], an example of institutional technology for characterization.

```
metal salt + linker --solvothermal--> MOF crystals --activation--> porous solid
zeolite --desilication/dealumination or templating--> hierarchical zeolite
porous solid --shaping--> contactor (TEC-013) --adsorption/catalysis--> product stream
                     ^ characterized by BET (MTH-025), XRD (MTH-021), SEM/TEM (MTH-020)
```
*Schematic synthesis of SRC-MA0014, SRC-MA0019, SRC-MA0013; not a plant flowsheet.*

## F. Industrial applications

**Established commercial:** zeolites as industrial catalysts and adsorbents [CLM-MA00048]; activated carbon as a benchmark adsorbent [CLM-MA00044]. APP-002 (CO₂ utilization) and FLD-EN-05 are downstream contexts, not primary homes.

**Pilot/demonstration:** hierarchical zeolites in industrially relevant reactions (methanol-to-olefins/gasoline, alkylation, glycerol dehydration) are reviewed as promising with improved lifetime [CLM-MA00020] (evidence); MOF gas-storage systems demonstrated in research [CLM-MA00047].

**Laboratory:** new MOF topologies [CLM-MA00045], HKUST-1 functionalization [CLM-MA00046], BET-method development [CLM-MA00041].

no citable data in the consulted sources for commercial MOF capacity or market deployment tonnages. Barrier **documented in consulted sources**: concerns about MOF cost and stability (Nature Nanotechnology milestone text, search result not registered as source — not cited as claim); rigorous barriers stated in registered sources are diffusion limitation [CLM-MA00049] and selectivity loss from excess mesoporosity [CLM-MA00050].

## G. Current research and open problems

Open questions: BET linear-range selection (QST-MA-35), reproducibility across adsorbates (QST-MA-36), connected secondary porosity (QST-MA-38), mesopore/selectivity balance (QST-MA-37), framework degradation (QST-MA-39), cost/shaping barriers (QST-MA-40). Known limitations: shape selectivity constrained by micropore size [CLM-MA00048], diffusion limitation [CLM-MA00049], and the contradictory selectivity outcome of hierarchical treatments [CLM-MA00050]. No maturity levels assigned by intuition.

## H. Recent developments and future directions

MOF-5 (1999) proved robust permanent porosity with record surface area for its time [CLM-MA00043] (00044); reticular synthesis scaled the field to >20,000 reported frameworks [CLM-MA00045]. Hierarchical zeolite research over the last ~15 years added meso/macropore systems while retaining micropore catalysis [CLM-MA00049], with critical reviews documenting both benefits and selectivity penalties [CLM-MA00050]. A 2025 Chemical Society Reviews entry on chemical engineering of zeolites emphasizes transport limitations and shaping (search result, not registered — not cited as claim). Future directions (**interpretation**): quantitative pore-architecture design, stable and cheap frameworks, and integration of characterization with process models. Speculation labelled as such.

## I. Learning and literature pathway

**Foundational papers:** BET (1938) [SRC-MA0012]; MOF-5 (1999) [SRC-MA0014]; HKUST-1 (1999) [SRC-MA0017, partial bibliographic]; hydrogen storage in MOFs (2003) [SRC-MA0016]. **Authoritative SOP:** USACE ERDC BET procedure (2016) [SRC-MA0013]. **Reviews:** Furukawa et al. (2013) [SRC-MA0015]; Mitchell et al. (2015) [SRC-MA0018]; Wei et al. (2015) [SRC-MA0019]; Hartmann (2021) [SRC-MA0020]. **Introductory path:** porosity descriptors (CLM-MA00039) → BET (CLM-MA00040/41) → MOF design (CLM-MA00043) → zeolites (CLM-MA00048). **Advanced path:** hierarchical trade-off (CLM-MA00049/50), cross-scale reasoning (CLM-MA00051).

## Cross-references and evidence

| Related ID | Relation type | Rationale |
|---|---|---|
| FLD-SE-04 | related_to | Adsorption processes own the cyclic contactor design |
| FLD-RE-02 | related_to | Heterogeneous catalytic reactors consume these solids |
| FLD-EN-05 | related_to | CO₂ capture/utilization is a downstream use |
| FLD-MA-05 | related_to | 2D materials are distinct from designed 3D porosity |
| MTH-025, MTH-021, MTH-020, MTH-028 | uses_method | BET, XRD, SEM/TEM, isotherms |
| TEC-013 | employs_technology | Adsorbent contactor |

**Claim IDs used:** CLM-MA00039, CLM-MA00040, CLM-MA00041, CLM-MA00042, CLM-MA00043, CLM-MA00044, CLM-MA00045, CLM-MA00046, CLM-MA00047, CLM-MA00048, CLM-MA00049, CLM-MA00050, CLM-MA00051.
