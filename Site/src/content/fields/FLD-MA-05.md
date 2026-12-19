---
id: FLD-MA-05
title: Carbon and Two-Dimensional Materials
domain: DOM-MA
domain_name: Materials, Polymers and Product Engineering
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 9
claim_count: 18
subfields_covered: 4
coverage_notes: "Graphene/GO/rGO, MXenes and intercalation are strongly evidenced by foundational and review papers. The former layered-double-hydroxide gap is now addressed by three retrieved sources (anion-exchange mechanism, 2D-synthesis overview and nanosheet applications); CLM-MA00060 records the earlier evidence gap for layered double hydroxides. Remaining gaps: no verified LDH production tonnage, price or named commercial product, and no resolved rule for the conflicting layer-charge-versus-spacing trends. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-MA-05 — Carbon and Two-Dimensional Materials

## A. Overview and scope

Carbon and Two-Dimensional Materials studies graphitic and other atomically thin layered solids: graphene and its oxidized/reduced derivatives, MXenes (2D transition-metal carbides/nitrides), layered double hydroxides, and the intercalation chemistry that controls their layering. The object of study is the **two-dimensional layer and the interface between layers**, whose strong in-plane bonding and weak out-of-plane interactions produce properties radically different from the parent 3D solid [CLM-MA00052]. It is distinct from FLD-MA-03 (nanoparticles, nanofibres, general nanotechnology) and from FLD-MA-04 (designed 3D framework porosity).

**Role within Chemical Engineering.** These materials are functional additives and electrodes: graphene/GO in anticorrosion coatings (FLD-MA-07), MXenes and graphene in energy storage (FLD-EN-01), GO membranes (FLD-SE-05), and conductive fillers in printed electronics (FLD-MA-08). This field owns their synthesis–structure relationship; applications remain in the receiving fields (taxonomy Rule 1/4).

**Explicitly out of scope:** carbon black and activated carbon as bulk adsorbents (FLD-MA-04), carbon fibres as structural reinforcements (FLD-MA-02), and carbon nanotubes treated purely as nanoparticles (FLD-MA-03).

## B. Scientific and engineering foundations

### B.1 The 2D confinement principle

In a layered crystal, in-plane bonds are covalent/ionic and strong while interlayer forces are weak (van der Waals or weak electrostatic). Reducing thickness to one or few layers removes interlayer screening and confinement, producing a two-dimensional electron gas, high specific surface area and unusual mechanical flexibility [CLM-MA00052][CLM-MA00053]. **Assumptions:** layers are clean and reasonably flat; substrate and adsorbates perturb properties. **Significance:** a property such as ambipolar field effect can appear in a material (graphene) that is semimetallic in bulk form.

### B.2 Graphene: exfoliation and field effect

Mechanical exfoliation ("repeated peeling") of highly oriented pyrolytic graphite produced monocrystalline films a few atoms thick, stable under ambient conditions, metallic, and behaving as a 2D semimetal with a small valence/conduction-band overlap [CLM-MA00053]. Devices showed a strong ambipolar electric field effect with carrier densities up to $10^{13}$ cm$^{-2}$ and room-temperature mobilities near $10^4$ cm$^2$/(V s) [CLM-MA00054]:

$$ n = \frac{C_g (V_g - V_0)}{e} $$

where $n$ is induced carrier density, $C_g$ gate capacitance per area, $V_g$ gate voltage, $V_0$ the charge-neutrality voltage and $e$ elementary charge (relation implicit in the reported field-effect demonstration). **Assumptions:** capacitor-model gating and measurable Hall response; mobility is device- and substrate-dependent, not a universal material constant. Principal routes are mechanical cleavage, wet oxidation/reduction and CVD growth [CLM-MA00062].

### B.3 Graphene oxide and reduction chemistry

The Hummers method oxidizes graphite with KMnO$_4$/NaNO$_3$ in concentrated H$_2$SO$_4$ to graphite oxide [CLM-MA00055]. Exfoliated graphene oxide (GO) bears oxygen functional groups that make it water-dispersible and chemically functionalizable; reduction (rGO) partly restores conductivity [CLM-MA00055]. **Assumptions:** oxidation introduces a heterogeneous distribution of epoxide, hydroxyl and carboxyl groups; complete restoration of the pristine lattice is not achieved by chemical reduction. **Significance:** solution processability is the enabling property for coatings, composites and printed inks [CLM-MA00064].

### B.4 MXenes

MXenes are obtained by selective etching of the "A" element from MAX phases such as Ti$_3$AlC$_2$ or Ti$_2$AlC, yielding 2D carbides/carbonitrides such as Ti$_3$C$_2$ [CLM-MA00056]. They combine the metallic conductivity of transition-metal carbides with hydrophilic –OH/–O/–F terminations inherited from aqueous HF etching, and have been described as "conductive clays" [CLM-MA00057]. Compositions span many transition metals and C/N variants, including ordered double-transition-metal MXenes [CLM-MA00058]. **Assumptions:** etching leaves a mixed, non-uniform surface termination set; conductivity and hydrophilicity depend on that set. **Significance:** solution-processable metallic 2D sheets for electrodes, sensors and composites.

### B.5 Intercalation and the LDH gap

Intercalation of ions/molecules between layers and delamination into single-layer sheets are central processing operations that tune properties [CLM-MA00059].

**Layered double hydroxides (SUB-MA-05-03).** This subfield was previously an evidence gap; three retrieved sources now support it. LDHs are anionic clays with general composition
$$ [\mathrm{M^{II}_{1-x}M^{III}_{x}(OH)_2}]^{x+}\,[\mathrm{A^{n-}_{x/n}}]\cdot m\mathrm{H_2O} $$
in which isomorphic substitution of divalent by trivalent cations gives the brucite-like layer a positive charge that is balanced by exchangeable interlayer anions [CLM-MA00107]. **Variables and assumptions:** $x$ is the trivalent-cation fraction and sets the layer charge density; $A^{n-}$ is the interlayer anion; anion exchange requires the guest anion's intercalation driving force (electrostatic, hydrogen-bonding and coordination interactions) to exceed that of the resident anion, and the exchange is usually reversible [CLM-MA00107]. **Engineering significance:** LDH charge density, interlayer spacing and anion affinity are design variables for selective adsorption, separation and controlled release; the metal cation species, valence, size and M(II)/M(III) ratio are the levers [CLM-MA00108]. **Contradiction preserved:** increasing layer charge density is reported to *narrow* the spacing in some systems (stronger anion–layer attraction) but to *expand* it in others (stronger layer–layer repulsion), with the outcome depending on the resident anion and solution pH; the sources do not converge on a single rule [CLM-MA00108]. Two-dimensional LDH nanosheets are obtained by top-down exfoliation and bottom-up routes (coprecipitation, hydrothermal synthesis) and are reviewed for catalysts, polymer/LDH nanocomposites, anion exchange, supercapacitors and flame retardants [CLM-MA00109]. Overall design principle for the whole field: surface termination chemistry and interlayer spacing are the distinguishing variables of 2D materials relative to their 3D precursors [CLM-MA00061]; layer count, defects and functionalization limit real-world performance [CLM-MA00063].

## C. Subfields and research topics

| Subfield ID | Name | Status |
|---|---|---|
| SUB-MA-05-01 | Graphene/GO/rGO | Strongly evidenced (CLM-MA00052–00055, 00062, 00064) |
| SUB-MA-05-02 | MXenes | Strongly evidenced (CLM-MA00056–00058) |
| SUB-MA-05-03 | Layered double hydroxides | Now evidenced: structure, anion exchange, cation-composition effects and 2D synthesis (CLM-MA00107-00109; prior gap CLM-MA00060 retained) |
| SUB-MA-05-04 | Intercalation | Evidenced via MXene processing (CLM-MA00059, 00061) |

**Research topics (proposed TOP IDs):** TOP-MA-21 Graphene synthesis and electronic quality (QST-MA-41/42); TOP-MA-22 GO/rGO chemistry (QST-MA-43/44); TOP-MA-23 MXenes from MAX phases (QST-MA-45/46); TOP-MA-24 Layered double hydroxides (QST-MA-47/48 — now **partly addressed**: structure, exchange mechanism and synthesis have sources [CLM-MA00107-00109]); TOP-MA-25 Intercalation and layered-material processing (QST-MA-49/50). Established: mechanical exfoliation, Hummers oxidation, HF etching of MAX phases, LDH coprecipitation/exfoliation [CLM-MA00109]. Emerging: ordered double MXenes [CLM-MA00058], delamination control [CLM-MA00059], cation-composition tuning of LDH anion selectivity [CLM-MA00108]. Open question: can CVD graphene match exfoliated quality (QST-MA-42)? Known limitations: device-specific mobility values [CLM-MA00054] and the unresolved LDH charge-density/spacing trend [CLM-MA00108] — not a total absence of LDH evidence.

## D. Research methods

- **Mechanical exfoliation (candidate MTH addition):** produces highest-quality flakes [CLM-MA00053]; limitation — low yield and small lateral size.
- **Wet chemical oxidation/reduction (candidate MTH addition):** scalable GO/rGO route [CLM-MA00055]; limitation — defect retention and toxic byproducts.
- **Selective etching (candidate MTH addition):** MAX → MXene conversion [CLM-MA00056]; limitation — HF handling and termination heterogeneity [CLM-MA00057].
- **Raman spectroscopy (candidate MTH addition):** layer count and defect assessment; no dedicated source retrieved — no citable data in the consulted sources for specific Raman criteria.
- **Electron microscopy (SEM/TEM, MTH-020):** layer thickness and morphology [CLM-MA00023] (evidence).
- **X-ray diffraction (MTH-021):** interlayer spacing and phase identity; limitation — preferred orientation effects.
- **Electrical transport measurements (candidate MTH addition):** mobility and carrier density [CLM-MA00054]; limitation — substrate/contact dominated.
- **LDH coprecipitation / hydrothermal synthesis and exfoliation (candidate MTH addition):** produce positively charged brucite-like layers with intercalated anions and delaminated nanosheets [CLM-MA00107][CLM-MA00109]; limitation — product charge density and interlayer spacing depend sensitively on cation ratio and synthesis route [CLM-MA00108].
- **Anion-exchange and interlayer-spacing characterization (candidate MTH addition):** XRD $d_{003}$ spacing plus adsorption/selectivity tests quantify exchange behaviour [CLM-MA00108][CLM-MA00107]; limitation — reported spacing trends disagree across systems, so no universal calibration exists.

## E. Technologies and engineering systems

Technologies: exfoliation and transfer setups, CVD growth reactors, Hummers oxidation lines, MAX-phase etching and delamination, intercalation/restacking baths, LDH coprecipitation/hydrothermal reactors and anion-exchange stages [CLM-MA00107][CLM-MA00109], and coating/electrode formulation using 2D additives [CLM-MA00055] (00056 00059). Registered TEC-012 (3D printer) is relevant when 2D inks are printed (FLD-MA-08); TEC-014 (digital twin) is not native here.

```
graphite --oxidation (Hummers)--> graphite oxide --exfoliation--> GO --reduction--> rGO
MAX phase --selective HF etch--> multilayer MXene --intercalation/delamination--> single layers
M(II)/M(III) salts --coprecipitation/hydrothermal--> LDH --anion exchange/exfoliation--> nanosheets
2D sheets --formulation--> coating / electrode / printed ink
                    ^ characterized by TEM (MTH-020), XRD (MTH-021), transport
```
*Schematic synthesis of SRC-MA0021, SRC-MA0022, SRC-MA0023, SRC-MA0025; not a plant flowsheet.*

## F. Industrial applications

**Established commercial:** graphene/GO used as anticorrosion coating additives [CLM-MA00064]; graphite oxide chemistry is a long-established industrial process [CLM-MA00055]. APP-007 (energy storage) and APP-008 (food packaging) are downstream contexts.

**Pilot/demonstration:** MXene electrodes and conductive inks are described as promising for energy storage and electronics [CLM-MA00057][CLM-MA00025] (evidence).

**Laboratory:** exfoliated-graphene field-effect devices [CLM-MA00054], ordered double MXenes [CLM-MA00058], delamination studies [CLM-MA00059], LDH anion-exchange/cation-composition screening and nanosheet applications in catalysts, nanocomposites and flame retardants [CLM-MA00107][CLM-MA00108][CLM-MA00109].

no citable data in the consulted sources for LDH production tonnages, prices or named commercial products, and none for the wider 2D-material set in the sources consulted for this collection. Barrier **documented**: toxic byproducts and residual ions in oxidative routes [CLM-MA00055] (evidence via cited reviews); HF handling in MXene synthesis [CLM-MA00056] (context).

## G. Current research and open problems

Open questions: scalable high-quality CVD graphene (QST-MA-42), reduction chemistry that restores conductivity (QST-MA-44), ordered double-MXene synthesis control (QST-MA-46), intercalation/restacking predictability (QST-MA-50), and a predictive rule linking LDH cation composition, charge density and interlayer spacing to anion selectivity (QST-MA-47/48, now **partly addressed** [CLM-MA00107-00109]). Known limitations: mobility is device-specific [CLM-MA00054], terminations are heterogeneous [CLM-MA00057], and the LDH spacing-versus-charge trend is contradictory across systems [CLM-MA00108]. LDH evidence was earlier absent from the consulted sources; the sources listed in Section B now address LDH synthesis and anion-exchange behaviour.

## H. Recent developments and future directions

The 2004 graphene field-effect paper launched the field's modern era [CLM-MA00053] (00054). MXenes were discovered in 2011 and expanded rapidly into a large family with conductive-clay behavior [CLM-MA00056] (00057); ordered double MXenes followed in 2015 [CLM-MA00058]. Reviews document intercalation/delamination as maturing processing tools [CLM-MA00059]. **Last 5-10 years:** a 2021 review consolidated LDH nanosheet preparation and applications [CLM-MA00109], and a 2022 overview systematized top-down and bottom-up synthesis of 2D LDHs [CLM-MA00109] while a 2022 experimental review linked layer-cation composition to anion-exchange performance and preserved the spacing contradiction [CLM-MA00108]. Future directions (**interpretation**): termination-selective MXene design, defect-controlled graphene for devices, cation-composition-tailored LDH anion exchangers, and integration of 2D materials into printed electronics and coatings. These are proposals; no maturity level is assigned by intuition.

## I. Learning and literature pathway

**Foundational papers:** Novoselov et al. (2004) [SRC-MA0021]; Hummers & Offeman (1958) [SRC-MA0022]; Naguib et al. (2011) [SRC-MA0023]; Naguib et al. (2012) [SRC-MA0024]. **Reviews:** Naguib et al. (2014) [SRC-MA0025]; Anasori et al. (2015) [SRC-MA0026]; Zhang, Xu & Lu (2021) on LDH nanosheets [SRC-MA0059]; Chen et al. (2022) on 2D-LDH synthesis [SRC-MA0058]; Tang et al. (2022) on cation composition and anion exchange [SRC-MA0057]. **Introductory path:** 2D principle (CLM-MA00052) → graphene (CLM-MA00053/54) → GO (CLM-MA00055) → MXenes (CLM-MA00056/57) → LDH structure and exchange (CLM-MA00107). **Advanced path:** intercalation (CLM-MA00059), LDH composition/spacing contradiction (CLM-MA00108), design variables (CLM-MA00061/63). **Note for learners:** the LDH subfield is now teachable from this document, but the spacing-versus-charge rule is still contested.

## Cross-references and evidence

| Related ID | Relation type | Rationale |
|---|---|---|
| FLD-MA-03 | related_to | Nanoparticles and general nanotechnology are distinct |
| FLD-MA-04 | related_to | Designed 3D porosity vs 2D layering |
| FLD-MA-07 | related_to | Graphene/GO coating fillers |
| FLD-EN-01 | related_to | Electrode materials for energy conversion/storage |
| FLD-MA-08 | related_to | Printed electronics uses 2D conductive inks |
| MTH-020, MTH-021 | uses_method | SEM/TEM and XRD characterization |

**Claim IDs used:** CLM-MA00052, CLM-MA00053, CLM-MA00054, CLM-MA00055, CLM-MA00056, CLM-MA00057, CLM-MA00058, CLM-MA00059, CLM-MA00060, CLM-MA00061, CLM-MA00062, CLM-MA00063, CLM-MA00064, CLM-MA00107, CLM-MA00108, CLM-MA00109. (CLM-MA00060 records the earlier evidence gap for this subfield.)
