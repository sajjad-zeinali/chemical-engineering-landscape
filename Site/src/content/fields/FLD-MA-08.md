---
id: FLD-MA-08
title: Additive and Advanced Manufacturing
domain: DOM-MA
domain_name: Materials, Polymers and Product Engineering
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 7
claim_count: 14
subfields_covered: 4
coverage_notes: "All four indicative subfields are evidenced by a standard textbook, a foundational 4D-printing article and high-quality reviews of bioprinting and printed electronics. A consulted quantitative SLS parameter study was not registered, so NO_CITABLE_DATA_FOUND is recorded for specific numeric process windows. Maturity statements are interpreted from source language; no formal TRL values are assigned."
---

# FLD-MA-08 — Additive and Advanced Manufacturing

## A. Overview and scope

Additive and Advanced Manufacturing builds three-dimensional parts by joining material **layer by layer** from digital 3D CAD data, in contrast to subtractive manufacturing [CLM-MA00089]. The field's object is the *process–structure–property* chain specific to layer-wise fabrication: how energy input, deposition and post-processing set porosity, residual stress, surface texture and ultimately mechanical or biological performance [CLM-MA00092]. Four indicative subfields are recognised: FFF/SLS, 4D printing, printed electronics and bioprinting.

**Role within Chemical Engineering.** This field owns layer-wise fabrication and its qualification; it consumes polymer feedstocks (FLD-MA-01/02), responsive inks and gels (FLD-MA-06), conductive fillers (FLD-MA-05) and cells/bioinks (FLD-BI), and supplies parts to product engineering. In-situ process monitoring is shared with FLD-PS-07.

**Explicitly out of scope:** bulk polymerisation and conventional melt shaping (FLD-MA-01/02); the biological science of tissue formation itself (FLD-BI); machine control theory (FLD-PS-03); method development whose object is the method (FLD-EM).

**Why it matters:** AM changes the design constraint set from subtractive tooling limits to layer-wise programmability of geometry, material composition and — in 4D printing — post-print behaviour [CLM-MA00101].

## B. Scientific and engineering foundations

### B.1 Layer-wise joining and process families

Established AM families are vat photopolymerisation, material extrusion (FFF), powder-bed fusion (SLS/SLM), binder jetting, material jetting and directed energy deposition, each with distinct material and energy-source requirements [CLM-MA00090]. Selective laser sintering was the first commercialised powder-bed-fusion process, developed at the University of Texas at Austin; a laser fuses powder particles layer by layer [CLM-MA00091]. The causal chain is: an energy source locally binds material → successive layers fuse → a 3D solid emerges; incomplete fusion leaves porosity that degrades properties.

### B.2 Energy density and the melt-pool balance in powder-bed fusion

A widely used volumetric energy-density parameter is

$$ E_v = \frac{P}{v\,h\,t} $$

**Variables:** $E_v$ volumetric energy density (J mm⁻³), $P$ laser power (W = J s⁻¹), $v$ scan speed (mm s⁻¹), $h$ hatch spacing (mm), $t$ layer thickness (mm). **Assumptions:** constant power absorption, uniform track geometry and no powder packing variation; real absorptivity depends on material, powder size and wavelength. **Significance:** too little $E_v$ gives lack-of-fusion pores, too much gives keyholing, spatter and high residual stress — so $E_v$ is the primary lever linking machine settings to part density [CLM-MA00092]. Process parameters (energy density, layer thickness, build orientation, post-processing) govern density, residual stress, surface texture and mechanical properties, making qualification material- and machine-specific [CLM-MA00092]. A consulted quantitative SLS parameter study was **not registered**, so `no citable data in the consulted sources` is recorded for specific numeric windows; none are asserted here.

### B.3 Thermal gradients and residual stress

Rapid local heating and cooling generate constrained thermal strain:

$$ \sigma_{\text{res}} \sim E\,\alpha\,\Delta T $$

**Variables:** $\sigma_{\text{res}}$ residual stress (Pa), $E$ Young's modulus (Pa), $\alpha$ thermal expansion coefficient (K⁻¹), $\Delta T$ temperature drop from processing to ambient (K). **Assumptions:** fully constrained contraction, linear elasticity, uniform properties; stress relaxation and phase transformation are neglected. **Significance:** large $\Delta T$ produces warping, delamination from the build plate and cracking — a primary reason post-processing (stress relief, hot isostatic pressing) is part of the process chain [CLM-MA00092].

### B.4 4D printing: programmed differential strain

4D printing combines multi-material AM with embedded time-dependent shape change: a printed object transforms after printing under water, heat or light [CLM-MA00093]. Programmed shape change arises by spatially varying rigid and active materials so that differential expansion or swelling folds the structure [CLM-MA00094]. For a bilayer strip with a mismatch strain $\Delta\varepsilon$ and total thickness $h$, the induced curvature scales as

$$ \kappa \approx \frac{\Delta\varepsilon}{h} $$

**Variables:** $\kappa$ curvature (m⁻¹), $\Delta\varepsilon$ differential (active-minus-rigid) strain (dimensionless), $h$ total strip thickness (m). **Assumptions:** small strain, perfect interlayer bonding, equal layer thickness; finite-deformation bimetal theory modifies the prefactor. **Significance:** the fold radius is set by the strain mismatch and thickness; demonstrated objects included polymer strands folding into text and cubes in water [CLM-MA00094]. Independent programming of trigger time and final shape is open (QST-MA-71/72).

### B.5 Printed-electronics transport and stability

Printed electronics deposits functional inks (conductors, organic semiconductors, dielectrics) by inkjet, screen, aerosol-jet and electrohydrodynamic printing to make transistors, sensors, displays and photovoltaics [CLM-MA00095]. In the linear regime of a thin-film transistor,

$$ I_D = \frac{W}{L}\mu C_{\text{ox}}(V_{GS}-V_{th})V_{DS} \;\Rightarrow\; \mu = \frac{L}{W C_{\text{ox}} V_{DS}}\frac{\partial I_D}{\partial V_{GS}} $$

**Variables:** $I_D$ drain current (A), $W/L$ channel width-to-length ratio, $\mu$ field-effect mobility (cm² V⁻¹ s⁻¹), $C_{\text{ox}}$ gate-dielectric capacitance per area (F cm⁻²), $V_{GS},V_{th},V_{DS}$ gate, threshold and drain voltages (V). **Assumptions:** linear (non-saturation) operation, gradual-channel approximation, negligible contact resistance. **Significance:** mobility is the figure of merit for semiconductor quality and is the metric used to track progress — since 1985 organic-semiconductor mobility in printed TFTs rose from about 10⁻⁵ to about 10 cm² V⁻¹ s⁻¹, while gate-bias and humidity instability persist [CLM-MA00096]. Print-related variability still prevents predictive compact device models (QST-MA-74).

### B.6 Bioprinting: nozzle stress versus cell viability

Three-dimensional bioprinting deposits biocompatible materials, cells and support components layer by layer to produce living tissue constructs [CLM-MA00097]. Modalities are inkjet, microextrusion and laser-assisted printing; success depends on bioink properties, cell viability and the cellular microenvironment [CLM-MA00098]. For extrusion through a nozzle, wall shear stress scales as

$$ \tau_w \approx \frac{4Q\mu}{\pi R^3} $$

**Variables:** $\tau_w$ wall shear stress (Pa), $Q$ volumetric flow rate (m³ s⁻¹), $\mu$ bioink viscosity (Pa·s), $R$ nozzle radius (m). **Assumptions:** laminar Newtonian flow in a circular nozzle; bioinks are often shear-thinning, so this is a scaling estimate. **Significance:** higher flow and viscosity or smaller nozzles raise $\tau_w$, reducing cell viability — the mechanistic basis of the bioink/printability trade-off (QST-MA-75) [CLM-MA00098]. Technical challenges include sensitivity to printing stresses, vascularisation, host integration and long-term viability [CLM-MA00100].

## C. Subfields and research topics

| Subfield ID | Name | Status |
|---|---|---|
| SUB-MA-08-01 | FFF/SLS | Strongly evidenced (CLM-MA00089, 00090, 00091, 00092) |
| SUB-MA-08-02 | 4D printing | Strongly evidenced (CLM-MA00093, 00094) |
| SUB-MA-08-03 | Printed electronics | Strongly evidenced (CLM-MA00095, 00096) |
| SUB-MA-08-04 | Bioprinting | Strongly evidenced (CLM-MA00097, 00098, 00099, 00100) |

**Research topics (registered TOP IDs):** TOP-MA-35 FFF and SLS process control (QST-MA-69/70); TOP-MA-36 4D printing and programmable matter (QST-MA-71/72); TOP-MA-37 Printed and flexible electronics (QST-MA-73/74); TOP-MA-38 Bioprinting of tissues and organs (QST-MA-75/76); TOP-MA-39 AM qualification, certification and maturity (QST-MA-77/78). These are *objects of study*; the laser, nozzle and printer are **technologies** (section E), and rheometry/microscopy are **methods** (section D).

**Established vs emerging:** powder-bed fusion and material extrusion are commercially established for prototyping and end-use parts, whereas 4D printing, printed electronics and bioprinting remain largely laboratory or pilot/demonstration stage [CLM-MA00102]. No formal TRL values were assigned.

**Open question vs known limitation:** open — reliable in-situ signals predicting catastrophic build failure (QST-MA-70) and vascularised thick tissue (QST-MA-76); known limitation — gate-bias/humidity instability in organic semiconductors [CLM-MA00096] and cell sensitivity to printing stress [CLM-MA00100].

## D. Research methods

- **Process parameter studies (candidate MTH addition):** sweep $P,v,h,t$ [CLM-MA00092]; limitation — no registered numeric SLS window (`no citable data in the consulted sources`).
- **Density/microstructure characterization (SEM/TEM MTH-020):** porosity and lack-of-fusion defects [CLM-MA00092]; limitation — local sampling and sectioning artifacts.
- **Mechanical testing (candidate MTH addition):** tensile/fatigue qualification [CLM-MA00092]; limitation — machine/material specificity.
- **Rheometry (MTH-026):** bioink and functional-ink printability [CLM-MA00098][CLM-MA00095]; limitation — printability is not captured by a single viscosity.
- **Electrical characterization (candidate MTH addition):** mobility extraction and stability testing [CLM-MA00096]; limitation — contact resistance and humidity confounds.
- **Cell-viability assays (candidate MTH addition):** post-print survival [CLM-MA00098]; limitation — batch variability.
- **In-situ monitoring (shared with FLD-PS-07):** QST-MA-70 open; no verified signal validated here.

## E. Technologies and engineering systems

Important technologies: vat photopolymerisation, FFF extruders, SLS/SLM powder beds with lasers, binder jetting, material jetting, directed energy deposition [CLM-MA00090], TEC-012 (3D printer). Bioprinting modalities: inkjet, microextrusion, laser-assisted [CLM-MA00098]. Printed-electronics methods: inkjet, screen, aerosol-jet, electrohydrodynamic [CLM-MA00095].

```text
CAD model -> slicing -> [energy/deposition parameters] -> layer-wise build
   -> porosity / residual stress / surface texture         CLM-MA00092
   -> post-processing -> qualified part
4D: multi-material print -> trigger (water/heat/light) -> shape change   CLM-MA00093/00094
bio: bioink + cells -> nozzle -> construct -> culture                  CLM-MA00097/00098
ink: functional ink -> substrate -> transistor/sensor/display           CLM-MA00095
```
*Schematic synthesis of SRC-MA0039, SRC-MA0040, SRC-MA0041, SRC-MA0043, SRC-MA0044; not a plant flowsheet.*

## F. Industrial applications

**Established commercial:** powder-bed-fusion and material-extrusion AM for prototyping and end-use parts [CLM-MA00102]; SLS as the first commercialised PBF process [CLM-MA00091].

**Pilot/demonstration:** printed electronics and bioprinting are described as laboratory/pilot stage; tissue models are used in drug discovery and toxicology [CLM-MA00099][CLM-MA00102]. No named production line was retrieved.

**Laboratory:** 4D shape-changing demonstrators [CLM-MA00094], flexible TFTs [CLM-MA00096], printed skin/bone/vascular-graft constructs [CLM-MA00099].

**Barriers documented:** material- and machine-specific qualification [CLM-MA00092]; organic-semiconductor instability [CLM-MA00096]; cell stress, vascularisation and long-term viability [CLM-MA00100]; certification evidence for safety-critical parts (QST-MA-77/78). no citable data in the consulted sources for production volumes, market values or formal TRL assignments.

## G. Current research and open problems

- Energy density/layer thickness/orientation → porosity and tensile performance in SLS (QST-MA-69, partly addressed) [CLM-MA00092].
- Reliable process-monitoring signals for build failure (QST-MA-70) [CLM-MA00092].
- Independent trigger-time/final-shape programming and repeatable large-deformation 4D actuation (QST-MA-71/72) [CLM-MA00093][CLM-MA00094].
- High-performance printable inks and predictive compact device models (QST-MA-73/74) [CLM-MA00095][CLM-MA00096].
- Bioinks preserving viability with fidelity; printable vascular networks (QST-MA-75/76) [CLM-MA00098][CLM-MA00100].
- Repeatability evidence for safety-critical certification (QST-MA-77/78) [CLM-MA00102].
- **Known limitations, not open debates:** gate-bias/humidity instability [CLM-MA00096]; cell sensitivity to print stress [CLM-MA00100]; material/machine-specific qualification [CLM-MA00092].

## H. Recent developments and future directions

**Foundations (any date):** SLS commercialisation and the AM process taxonomy [CLM-MA00090][CLM-MA00091]; the layer-by-layer definition [CLM-MA00089].

**Last 5–10 years:** the 2021 textbook consolidated process chains and qualification [SRC-MA0039]; the 2014 4D concept matured into programmable-matter research [CLM-MA00093][CLM-MA00094]; the 2021 printed-electronics roadmap quantified mobility progress and persistent instability [CLM-MA00096]; 2014–2016 bioprinting reviews catalogued modalities, tissues and challenges [CLM-MA00097][CLM-MA00098][CLM-MA00099].

**Latest advances (current direction):** no verified online-first source was retrieved for this batch; no citable data in the consulted sources for the most recent stratum. **Speculation (explicitly labelled):** certified end-use AM parts and vascularised printed organs are plausible future directions; they are goals, not demonstrated capabilities [CLM-MA00102][CLM-MA00100].

## I. Learning and literature pathway

**Foundational textbook:** Gibson, Rosen, Stucker & Khorasani (2021), *Additive Manufacturing Technologies*, 3rd ed. [SRC-MA0039].
**Foundational/concept article:** Tibbits (2014), *4D Printing: Multi-Material Shape Change* [SRC-MA0040].
**High-quality reviews:** Murphy & Atala (2014) bioprinting [SRC-MA0041]; Li et al. (2016) bioprinting advances [SRC-MA0042]; Bonnassieux et al. (2021) printed-electronics roadmap [SRC-MA0043]; Wiklund et al. (2021) printing technologies [SRC-MA0044]; Kwon et al. (2020) digital printing of electronic materials [SRC-MA0052].
**Introductory path:** AM definition (CLM-MA00089) → process families (CLM-MA00090) → energy density (CLM-MA00092) → maturity split (CLM-MA00102).
**Advanced path:** 4D kinematics (CLM-MA00093/94) → TFT mobility/stability (CLM-MA00095/96) → bioink/nozzle stress (CLM-MA00097/98) → qualification (CLM-MA00102). All records are in `the collection's source records`.

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| FLD-MA-01 | related_to | Polymer feedstocks and their properties determine printability |
| FLD-MA-02 | uses_method | Melt processing/rheology underpins extrusion and feedstock flow |
| FLD-MA-06 | related_to | Responsive materials are the active layers in 4D printing |
| FLD-BI-05 | related_to | Bioprinted constructs target regenerative medicine/tissue models |
| FLD-PS-07 | related_to | In-situ monitoring and fault diagnosis support build qualification |
| TEC-012 | employs_technology | 3D printer is the central enabling technology |
| MTH-026, MTH-020 | uses_method | Rheometry and microscopy assess inks/bioinks and defects |

**Claim IDs used:** CLM-MA00089, CLM-MA00090, CLM-MA00091, CLM-MA00092, CLM-MA00093, CLM-MA00094, CLM-MA00095, CLM-MA00096, CLM-MA00097, CLM-MA00098, CLM-MA00099, CLM-MA00100, CLM-MA00101, CLM-MA00102.

*Note: claim_count in front matter counts the 14 claims whose `target_id` is FLD-MA-08 or one of its subfields. Equations are presented with variables, assumptions and engineering significance; the qualitative linkages are claimed from the cited sources, while specific numeric SLS process windows, production volumes and formal TRL assignments are recorded as `no citable data in the consulted sources` and are not asserted.*
