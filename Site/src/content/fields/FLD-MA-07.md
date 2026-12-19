---
id: FLD-MA-07
title: Coatings, Adhesives and Formulation
domain: DOM-MA
domain_name: Materials, Polymers and Product Engineering
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 5
claim_count: 19
subfields_covered: 5
coverage_notes: "The anticorrosion/antifouling-coatings subfield is strongly evidenced by three 2020 graphene/GO reviews. Adhesives, inks, detergents and rheology modifiers now have dedicated retrieved sources (structural-adhesive review, pigment-ink study, detergent-builder review, associative-thickener review and a coating-rheology test-protocol review); these subfields were earlier evidence gaps (CLM-MA00082-00085). Remaining gaps: no independent quantitative protocol for electrochemical corrosion tests, no cost/market/tonnage data, no formal TRL, and no product names; functional printing-electronics inks remain cross-referenced to FLD-MA-08. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-MA-07 — Coatings, Adhesives and Formulation

## A. Overview and scope

Coatings, Adhesives and Formulation engineering creates **surface/interface products whose function arises from barrier protection, adhesion to a substrate and controlled rheology of a multicomponent mixture** [CLM-MA00078]. The object of study is the *formulation → microstructure → interface performance* chain: how filler dispersion, compatibility and additive interactions produce a film that blocks ions, sticks to a substrate or flows on demand [CLM-MA00087]. Five indicative subfields are listed: anticorrosion/antifouling coatings, adhesives, inks, detergents and rheology modifiers.

**Role within Chemical Engineering.** This field owns product formulation and interfacial performance; it draws on polymer science (FLD-MA-01) and processing rheology (FLD-MA-02), consumes graphene/GO fillers from FLD-MA-05, supplies functional inks to printed electronics (FLD-MA-08), and intersects corrosion/materials durability relevant to process safety (FLD-PS-05).

**Explicitly out of scope:** synthesis of the graphene or polymer filler itself (FLD-MA-05/01); the printing equipment and device physics (FLD-MA-08); reactor/column design for bulk chemical production (FLD-PI/SE); occupational toxicology of solvents (FLD-BI/EN cross-links).

**Why it matters:** a coating converts a cheap structural substrate into a durable, functional product. Its engineering leverage is large because failure is local — a pore or a disbonded spot initiates corrosion that propagates under the film [CLM-MA00080].

## B. Scientific and engineering foundations

### B.1 Barrier protection and the tortuous-path model

Passive protection works by increasing the transport path length for water, oxygen and ions to the substrate [CLM-MA00088]. For a film filled with impermeable platelets, the effective permeability is reduced relative to the neat polymer:

$$ P_{\text{eff}} \approx \frac{P_0\,\phi_p}{\tau}, \qquad \tau \approx 1 + \frac{L}{2t}\,\phi_f $$

**Variables:** $P_{\text{eff}}$ effective permeability of the filled film, $P_0$ permeability of the neat binder, $\phi_p$ volume fraction of the permeable (polymer) phase, $\tau$ tortuosity (dimensionless), $L$ platelet lateral size (m), $t$ platelet thickness (m), $\phi_f$ filler volume fraction. **Assumptions:** impermeable, well-dispersed, roughly aligned platelets and steady Fickian diffusion; real coatings deviate through agglomeration, random orientation and interfacial voids. **Significance:** the aspect ratio $L/t$ and dispersion state are the design levers — high-aspect-ratio graphene/GO makes a labyrinth that delays electrolyte arrival [CLM-MA00079]. Chemical functionalization improves GO dispersion and corrosion-inhibition performance [CLM-MA00079]. The qualitative tortuous-path mechanism is supported by CLM-MA00079; the specific algebraic form is standard barrier-filler theory, not a separately retrieved extract.

### B.2 Active protection and galvanic coupling

Active protection uses corrosion inhibitors; GO-based systems are described as acting through both passive barrier and active inhibition [CLM-MA00088]. In zinc-rich primers the causal mechanism is sacrificial anodic protection: when Zn and Fe are electrically connected in an electrolyte, the mixed potential $E_c$ satisfies

$$ i_{\mathrm{Zn}}(E_c) + i_{\mathrm{Fe}}(E_c) = 0, \qquad E_{\mathrm{Zn}} < E_c < E_{\mathrm{Fe}} $$

**Variables:** $i_{\mathrm{Zn}},i_{\mathrm{Fe}}$ anodic/cathodic current densities (A m⁻²) of zinc and iron at the coupled potential, $E_c$ mixed (galvanic) potential (V), $E_{\mathrm{Zn}},E_{\mathrm{Fe}}$ their uncoupled corrosion potentials (V). **Assumptions:** both metals polarisable in the same electrolyte, electrical continuity through the film, and no passivating film breakage. **Significance:** because $E_{\mathrm{Zn}}<E_{\mathrm{Fe}}$, zinc corrodes preferentially and polarises steel into its immune region. Graphene between zinc particles prolongs electrical contact and enhances sacrificial protection [CLM-MA00081]. The same conductivity is ambivalent: where the galvanic couple is unfavourable, conductive graphene can accelerate substrate corrosion [CLM-MA00081]. This contradiction is retained, not averaged; which regime dominates is an **open question** (QST-MA-61).

### B.3 Defect-mediated failure — the negative result

A coating is only as good as its weakest point. Defects and pores in standalone graphene films may accelerate substrate corrosion over the long term, and poor graphene dispersibility in polymer resins reduces protective performance [CLM-MA00080]. Causal chain: a pinhole exposes the metal → a small anode/large cathode area ratio concentrates current → localised attack undercuts the film. This is a **documented limitation**, not an unresolved debate; mitigation is dispersion control and functionalisation (QST-MA-62, partly addressed) [CLM-MA00037][CLM-MA00038] (evidence).

### B.4 Formulation rheology and yield stress

Formulations must remain stable in the can yet flow when applied. A yield-stress fluid is described by the Herschel–Bulkley model:

$$ \tau = \tau_y + K\dot\gamma^{\,n}\quad(\tau>\tau_y),\qquad \tau = 0\ \text{when}\ \tau<\tau_y $$

**Variables:** $\tau$ applied shear stress (Pa), $\tau_y$ yield stress (Pa), $K$ consistency index (Pa·sⁿ), $\dot\gamma$ shear rate (s⁻¹), $n$ flow index (dimensionless; $n<1$ shear-thinning). **Assumptions:** time-independent (no thixotropy) and a well-defined yield stress; real formulations show thixotropy and wall slip. **Significance:** a finite $\tau_y$ suspends pigment/filler against sedimentation, while shear thinning lowers viscosity under the brush or roller — the mechanism behind application behaviour and suspension stability [CLM-MA00082]. The earlier `no citable data in the consulted sources` for specific modifier chemistry (CLM-MA00082) is now superseded: a dedicated 2022 review treats hydrophobically modified ethoxylated urethanes (HEUR), hydrophobically modified alkali-swellable emulsions (HASE) and hydrophobically modified hydroxyethyl cellulose (HMHEC), whose transient hydrophobic networks set viscosity and yield stress in waterborne paints [CLM-MA00111]. Whether modifiers set yield stress without harming finish remains open (QST-MA-67, partly addressed), as does what accelerates filler sedimentation or syneresis (QST-MA-68, partly addressed); a coating-specific test protocol now exists [CLM-MA00112].

### B.5 Adhesion and wetting

Work of adhesion for a liquid/solid pair is given by the Dupré relation:

$$ W_{12} = \gamma_1 + \gamma_2 - \gamma_{12} $$

**Variables:** $W_{12}$ reversible work of adhesion (J m⁻²), $\gamma_1,\gamma_2$ surface free energies of the two phases (J m⁻²), $\gamma_{12}$ interfacial free energy (J m⁻²). **Assumptions:** reversible, equilibrium wetting; practical adhesion also includes mechanical interlocking, interdiffusion and residual stress, which this thermodynamic term does not capture. **Significance:** wetting and interface structure set the ceiling for durable joining. The earlier `no citable data in the consulted sources` for adhesive classes (CLM-MA00083) is now superseded: a 2021 review classifies structural adhesives by chemical nature — epoxy, polyurethane, acrylic, cyanoacrylate, anaerobic and high-temperature families — and documents hybrid joining (adhesive bonding combined with mechanical fastening or welding) for metal–metal, composite–composite and composite–metal joints in automotive and aerospace sectors [CLM-MA00110]. Joint performance depends on adherend properties, surface preparation, cure, moisture and temperature [CLM-MA00110]. The Dupré equation remains standard surface science, not a claim extracted from that review; predicting durable adhesion from surface energy and interphase structure is **partly addressed** but still open (QST-MA-63/64).

## C. Subfields and research topics

| Subfield ID | Name | Status |
|---|---|---|
| SUB-MA-07-01 | Anticorrosion/antifouling coatings | Strongly evidenced (CLM-MA00079, 00080, 00081, 00088) |
| SUB-MA-07-02 | Adhesives | Now evidenced: structural adhesive classes and hybrid joining (CLM-MA00110; prior gap CLM-MA00083 retained) |
| SUB-MA-07-03 | Inks | Now evidenced: pigment-ink dispersant/surfactant rheology (CLM-MA00114; prior gap CLM-MA00084 retained); functional-ink evidence in FLD-MA-08 |
| SUB-MA-07-04 | Detergents | Now evidenced: surfactant/builder and zeolite ion-exchange function (CLM-MA00113; prior gap CLM-MA00085 retained) |
| SUB-MA-07-05 | Rheology modifiers | Now evidenced: HEUR/HASE/HMHEC associative thickeners and controlled-stress test protocol (CLM-MA00111/00112; prior gap CLM-MA00082 retained) |

**Research topics (registered TOP IDs):** TOP-MA-31 Anticorrosion and barrier coatings (QST-MA-61/62); TOP-MA-32 Adhesives and interface engineering (QST-MA-63/64); TOP-MA-33 Inks and detergent formulation (QST-MA-65/66); TOP-MA-34 Rheology modifiers and formulation stability (QST-MA-67/68). A *research topic* here is the object (e.g. galvanic coupling in Zn-rich films); rheometry and SEM (section D) are **methods**, and a graphene-epoxy primer is a **formulation/technology** (section E).

**Established vs emerging:** barrier and sacrificial protection are established mechanisms [CLM-MA00088][CLM-MA00081]; graphene/GO anticorrosion coatings are an active research/demonstration topic [CLM-MA00086]; structural adhesive bonding and hybrid joining are established in transport sectors [CLM-MA00110]; surfactant/builder detergency and associative-thickener rheology are established formulation practice [CLM-MA00113][CLM-MA00111]. Emerging: pigment-ink dispersant/surfactant optimisation for stable nanosized dispersions [CLM-MA00114] and shear-stress-mapped coating rheology [CLM-MA00112]. The earlier claim that adhesive, ink and detergent science was unevidenced is superseded by the sources above.

**Open question vs known limitation:** open — when graphene acts as barrier versus galvanic accelerator (QST-MA-61); known limitation — defect/pore-mediated long-term failure and poor dispersion [CLM-MA00080].

## D. Research methods

- **Coating formulation and casting (candidate MTH addition):** disperses filler into binder [CLM-MA00087]; limitation — dispersion quality controls barrier performance and is hard to quantify in situ [CLM-MA00080].
- **Rheometry (MTH-026):** yield stress and viscosity of formulated products [CLM-MA00082]; dedicated modifier chemistry is HEUR/HASE/HMHEC [CLM-MA00111]; limitation — a single viscosity point is uninformative, so controlled-stress measurement over a wide stress range is required [CLM-MA00112].
- **Controlled-stress rheometry and shear-stress mapping (candidate MTH addition):** identify the stress regions controlling brushing, leveling, sagging and sedimentation; an oscillatory method directly measures yield stress, and correlations were built on thirteen commercial semigloss latex paints [CLM-MA00112]; limitation — shear stress, not shear rate, is the independent variable, so conventional QC viscometers can mislead [CLM-MA00112].
- **Adhesive joint testing (candidate MTH addition):** single-lap/hybrid joint mechanical testing and surface preparation assessment for polymer–metal and polymer–polymer joints [CLM-MA00110]; limitation — joint strength is sensitive to environment and geometry, so results are not transferable without qualification [CLM-MA00110].
- **Electrochemical tests (candidate MTH addition):** potentiodynamic polarisation/EIS probe protection; no citable data in the consulted sources for a dedicated retrieved protocol in the sources consulted for this collection (mechanisms are described at review level [CLM-MA00079]).
- **Microscopy (SEM/TEM MTH-020):** images filler dispersion and defect population [CLM-MA00080]; limitation — local sampling.
- **Surface analysis (XPS MTH-019, FTIR MTH-023):** functionalisation and surface chemistry [CLM-MA00079]; limitation — surface vs bulk representativeness.
- **Statistical DoE/ANOVA (MTH-006/007):** screens additive interactions [CLM-MA00087]; limitation — many interacting variables.
- **Ink formulation testing (candidate MTH addition):** particle-size distribution, surface tension, rheology and dispersion stability screen surfactant HLB and polymeric-dispersant coverage in pigment-based aqueous inks [CLM-MA00114]; limitation — stability and Newtonian behaviour are system-specific, not universal targets.
- **Detergent-builder evaluation (candidate MTH addition):** ion-exchange/chelating capacity and surfactant compatibility tests for Ca²⁺/Mg²⁺ hardness removal [CLM-MA00113]; limitation — performance depends on water hardness and formulation matrix.

## E. Technologies and engineering systems

Technologies are protective coating systems: barrier primers, zinc-rich sacrificial primers [CLM-MA00081], graphene/GO-filled epoxy and polymer coatings [CLM-MA00079], inhibitor-based active coatings [CLM-MA00088]; structural adhesive joints and hybrid bonded/bolted or welded joints [CLM-MA00110]; pigment-based aqueous inkjet inks with surfactant/dispersant packages [CLM-MA00114]; surfactant/builder detergent systems including non-phosphate zeolite builders [CLM-MA00113]; and associative-thickener-modified waterborne coatings [CLM-MA00111]. Process chain:

```text
binder/resin + filler (graphene/GO or Zn) + additives
   -> dispersion / functionalization                     CLM-MA00079, CLM-MA00087
   -> formulated coating (yield-stress controlled)       CLM-MA00082, CLM-MA00111
   -> application (spray/brush/dip) -> cured film         CLM-MA00112
   -> barrier | sacrificial | active protection          CLM-MA00088, CLM-MA00081
   -> failure if pores / dispersion poor                 CLM-MA00080

adherend + surface preparation + structural adhesive      CLM-MA00110
   -> single-lap or hybrid (bonded/bolted, weld-bonded) joint
pigment + surfactant + polymeric dispersant -> inkjet ink  CLM-MA00114
surfactant + builder (e.g. zeolite) -> detergent product  CLM-MA00113
```
*Schematic synthesis of SRC-MA0036, SRC-MA0037, SRC-MA0038; not a plant flowsheet.*

## F. Industrial applications

**Established commercial:** conventional protective coatings are commercially established; three 2020 reviews describe graphene-based systems against this established background [CLM-MA00086]. Structural adhesive bonding and hybrid joining are established across automotive, aerospace, naval, construction and utility sectors [CLM-MA00110]; surfactant/builder laundry detergents and associative-thickener waterborne paints are established formulation practice [CLM-MA00113][CLM-MA00111].

**Pilot/demonstration:** graphene/GO anticorrosion coatings are described as research and early-demonstration work rather than routine deployment [CLM-MA00086]. No named demonstration plant or field trial was retrieved. Some complex compatibilized/formulated systems are described at semi-industrial scale in cross-referenced fields; no formal maturity level is assigned here.

**Laboratory:** barrier/tortuous-path studies [CLM-MA00079], zinc-rich/graphene galvanic studies [CLM-MA00081], defect-mediated failure studies [CLM-MA00080], formulation-dispersion work [CLM-MA00087], pigment-ink dispersant/surfactant optimisation [CLM-MA00114], and controlled-stress coating-rheology correlation studies [CLM-MA00112].

**Barriers documented:** contradictory graphene effect (barrier vs accelerator) [CLM-MA00081], defect/pore-mediated failure [CLM-MA00080], dispersion and functionalization difficulty [CLM-MA00079], and formulation interactions [CLM-MA00087]. no citable data in the consulted sources for cost, market value, production volumes or a formal TRL; no maturity level is assigned by intuition.

## G. Current research and open problems

- When do graphene-based fillers act as a barrier versus a galvanic corrosion accelerator (QST-MA-61) [CLM-MA00081]?
- Which functionalisation routes give stable GO dispersion and durable adhesion in industrial resins (QST-MA-62, partly addressed) [CLM-MA00079]?
- Adhesion mechanisms for polymer–metal and polymer–polymer joints (QST-MA-63/64) — **partly addressed**: adhesive classes, surface preparation and environmental durability are reviewed [CLM-MA00110], but prediction from surface energy and interphase structure is unresolved.
- Ink deposition window and surfactant-architecture/cleaning-performance relations (QST-MA-65/66) — **partly addressed**: HLB/dispersant coverage controls ink stability and rheology [CLM-MA00114]; surfactant/builder function in detergents is documented [CLM-MA00113]; cross-technology deposition windows remain open.
- Yield stress without loss of finish; sedimentation/syneresis acceleration (QST-MA-67/68) — **partly addressed**: associative-thickener networks and shear-stress mapping give design levers and a test method [CLM-MA00111][CLM-MA00112], but no universal modifier recipe is established.
- **Known limitations, not open debates:** passive vs active protection taxonomy [CLM-MA00088]; defect-mediated long-term failure [CLM-MA00080]; contradictory graphene effects under specified conditions [CLM-MA00081].

## H. Recent developments and future directions

**Foundations (any date):** barrier and sacrificial protection mechanisms and the concept of active inhibition [CLM-MA00088][CLM-MA00081]; general formulated-product rheology [CLM-MA00082] (transferred principle).

**Last 5–10 years:** three 2020 reviews consolidated graphene/GO anticorrosion science — barrier, functionalisation and failure modes [CLM-MA00079], Zn-rich/graphene galvanic effects [CLM-MA00081], and formulation/dispersion practice [CLM-MA00087]. The field explicitly contrasts present state of the art with future scenarios [CLM-MA00086]. Dedicated reviews also appeared for structural adhesive/hybrid joining (2021) [CLM-MA00110], associative thickeners (2022) [CLM-MA00111], non-phosphate detergent builders (2020) [CLM-MA00113] and applied coating rheology (2019) [CLM-MA00112].

**Latest advances (current direction):** a 2025 original study optimised surfactant/polymeric-dispersant combinations for stable nanosized pigment-based aqueous inkjet inks [CLM-MA00114]. No product names, market figures or formal TRL are asserted for it. **Speculation (explicitly labelled):** resolving the barrier-versus-accelerator criterion (QST-MA-61) and qualifying graphene coatings for industrial service are plausible directions but are not established capabilities.

## I. Learning and literature pathway

**Foundational/transfer text:** Tadmor & Gogos, *Principles of Polymer Processing* (2006), for viscoelastic/rheological principles underlying formulation flow [SRC-MA0006 — registered under FLD-MA-02].
**High-quality reviews (2020):** Chauhan et al., graphene/GO for corrosion control [SRC-MA0036]; Ollik & Lieder, graphene-based anticorrosion coatings [SRC-MA0037]; Healy et al., formulation of graphene-based coatings [SRC-MA0038].
**Cross-field filler source:** Hummers & Offeman (1958), graphite oxide preparation [SRC-MA0022 — registered under FLD-MA-05].
**Introductory path:** functional framing (CLM-MA00078) → barrier/active mechanisms (CLM-MA00088) → tortuous path and dispersion (CLM-MA00079) → failure (CLM-MA00080).
**Advanced path:** galvanic contradiction (CLM-MA00081) → formulation interactions (CLM-MA00087) → maturity interpretation (CLM-MA00086). All records are in `the collection's source records`.

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| FLD-MA-05 | related_to | Graphene/GO fillers are synthesised in the 2D-materials field |
| FLD-MA-02 | uses_method | Rheology and processing principles transfer from polymer processing |
| FLD-MA-08 | related_to | Functional/printing inks are elaborated in printed electronics |
| FLD-PS-05 | related_to | Corrosion/materials durability creates hazard scenarios |
| MTH-026 | uses_method | Rheometry measures yield stress and viscosity |
| MTH-020, MTH-019 | uses_method | Microscopy and XPS assess dispersion and surface chemistry |

**Claim IDs used:** CLM-MA00037, CLM-MA00038, CLM-MA00064, CLM-MA00078, CLM-MA00079, CLM-MA00080, CLM-MA00081, CLM-MA00082, CLM-MA00083, CLM-MA00084, CLM-MA00085, CLM-MA00086, CLM-MA00087, CLM-MA00088, CLM-MA00110, CLM-MA00111, CLM-MA00112, CLM-MA00113, CLM-MA00114.

*Note: claim_count in front matter = distinct CLM IDs cited in this document (19; field- and subfield-targeted claims alike). CLM-MA00064 is a cross-field marker also cited from FLD-MA-05. The Dupré and tortuous-path/Herschel–Bulkley equations are standard models presented with variables, assumptions and significance; only the qualitative mechanisms are claimed from the cited reviews. Adhesives, inks and detergents are now evidenced in §B–§D and no commercial names, prices, market values, production volumes or formal maturity levels are asserted.*
