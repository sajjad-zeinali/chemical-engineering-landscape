---
id: FLD-BI-01
title: Biochemical Engineering and Bioreactors
domain: DOM-BI
domain_name: Biotechnology, Pharmaceutical and Biomedical Engineering
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 6
claim_count: 28
subfields_covered: 4
coverage_notes: >-
  Count definition (CONTENT-RELEASE-1.1): claim_count = distinct CLM IDs cited in this document; source_count = distinct SRC IDs cited in this document.
  All four assigned subfields and sections A-I are covered and all ten quality gates are
  met: scope and boundaries, equations with assumptions, subfields/topics/questions,
  method-topic separation, technologies and industrial applications, open problems,
  literature, traceable claims, explicit uncertainty and valid IDs/relations. Verified
  industrial kLa/OUR ranges [CLM-BI00149][CLM-BI00152], kL fields [CLM-BI00150], scale-up
  mixing times [CLM-BI00153] and cell-line-specific shear thresholds [CLM-BI00156] now
  replace the former NO_CITABLE_DATA_FOUND record; kLa measurement limits are sourced
  [CLM-BI00154]. OTR remains method-dependent by a factor of 2-4 without plant data
  [CLM-BI00151]. No plant capacity, monetary cost or universal shear threshold is asserted.
  Method IDs MTH-035/MTH-036 are canonical vocabulary entries; no search was exhaustive.
---

# FLD-BI-01 — Biochemical Engineering and Bioreactors

## A. Overview and scope

Biochemical engineering is the application of chemical-engineering principles — conservation of mass and energy, transport, reaction kinetics and thermodynamics — to systems in which the reacting entities are living cells or cell-derived components. The field's central object is the **bioreactor**: a vessel in which a biological catalyst converts substrate into product under controlled environmental conditions. Its scope is the design, analysis, operation and scale-up of that vessel and the processes occurring within it [CLM-BI00008].

The field sits at the intersection of reaction engineering (`FLD-RE-01`, `FLD-RE-04`), transport phenomena (`FLD-TF-02`), mixing (`FLD-SE-08`) and process control (`FLD-PS-03`), but it is not reducible to any of them: a bioreactor is simultaneously a reactor, a gas–liquid contactor, a heat exchanger, a sterile system and a living population whose physiological state changes with time.

Main objectives are: (i) supply substrates and oxygen at rates matching biological demand; (ii) remove heat and products; (iii) maintain a defined, uncontaminated culture [CLM-BI00009]; (iv) reproduce laboratory performance at production volume [CLM-BI00012]; and (v) couple biological kinetics to physical transport so that scale changes do not silently change phenotype [CLM-BI00020].

**Boundaries and out of scope.** Development of the strain itself belongs to `FLD-BI-02` and `FLD-BI-04`; enzyme-and-biocatalyst reactor fundamentals are shared with `FLD-RE-04` (primary home there when the enzyme is the object); recovery and purification belong to `FLD-BI-03`; wastewater treatment with a biological core is `FLD-EN-07`; dosage-form manufacture is `FLD-BI-05`; food-unit operations are `FLD-BI-07`. This document does not classify faculty, rank topics or assess personal relevance.

**Why it matters.** Oxygen transfer is often the rate-limiting step in aerobic processes because oxygen solubility in aqueous media is low [CLM-BI00002]. Consequently, the engineering of gas–liquid contact and power input frequently determines whether a biologically feasible process is commercially feasible.

## B. Scientific and engineering foundations

### B.1 Oxygen transfer: the governing balance

The standard description of oxygen transfer from gas bubbles to liquid is

$$
\mathrm{OTR} = k_L a\,(C^* - C_L)
$$

where **OTR** is the oxygen transfer rate (mol m⁻³ s⁻¹), **k_L a** is the volumetric liquid-side mass-transfer coefficient (s⁻¹), **C\*** is the dissolved-oxygen concentration in equilibrium with the gas phase (mol m⁻³) and **C_L** is the bulk dissolved-oxygen concentration (mol m⁻³) [CLM-BI00001].

*Assumptions.* The liquid phase is treated as well mixed with respect to bulk oxygen; resistance is concentrated in the liquid film; C\* is set by gas composition and pressure via Henry's law. In real large vessels, bulk mixing is imperfect and local C_L varies, so the equation is a design approximation rather than a local description.

*Significance.* The maximum attainable rate is bounded by k_L a·C\*, because C\* cannot be raised arbitrarily without pressurisation or pure oxygen [CLM-BI00015]. The practical lever is therefore k_L a — and k_L a itself depends on hydrodynamics rather than on biology alone [CLM-BI00003].

At steady dissolved oxygen, supply must match demand: OTR = OUR, with OUR = q_O2·X (specific uptake rate times biomass concentration) [CLM-BI00021]. If OUR exceeds k_L a·C\*, oxygen becomes limiting and metabolism shifts, which is why oxygen-transfer capacity is a design constraint rather than a comforting detail [CLM-BI00002]. Verified ranges now anchor these symbols: mammalian cultures near 10⁶ cells mL⁻¹ have OUR 0.05–1.5 mmol O₂ L⁻¹ h⁻¹ and need k_L a 0.25–7 h⁻¹ [CLM-BI00152], while CFD of 40–90 m³ vessels at 0.3–6 kW m⁻³ and 0.5–1 vvm predicts OTR 1–8 kg m⁻³ h⁻¹ [CLM-BI00149]. Local liquid-film coefficients are 2.8×10⁻⁴–6.3×10⁻⁴ m s⁻¹ in bubble columns versus 2.1×10⁻⁴–3.5×10⁻⁴ m s⁻¹ in stirred tanks, exceeding 7×10⁻⁴ m s⁻¹ near impellers [CLM-BI00150]. The same configuration gives predicted OTR differing by a factor of 2–4 depending on how k_L is obtained, so these numbers are method-dependent estimates, not plant measurements [CLM-BI00151].

### B.2 Biological kinetics coupled to the reactor

For a single limiting substrate,

$$
\mu = \mu_{\max}\frac{S}{K_S+S}
$$

with **μ** the specific growth rate (h⁻¹), **μ_max** the maximum specific growth rate (h⁻¹), **S** the limiting-substrate concentration and **K_S** the half-saturation constant [CLM-BI00006]. *Assumptions:* balanced growth, a single limiting substrate, no inhibition. *Significance:* the saturating form explains why fed-batch feeding can control growth rate — at S ≪ K_S, μ becomes nearly first-order in S, so adding substrate slowly directly throttles growth.

Product formation is described by the Luedeking–Piret relation

$$
\frac{dP}{dt} = \alpha\frac{dX}{dt} + \beta X
$$

where **P** is product concentration, **X** biomass concentration, **α** the growth-associated coefficient and **β** the non-growth-associated coefficient [CLM-BI00007]. *Assumptions:* the coefficients are constant over the interval studied (they were derived for lactic acid at controlled pH). *Significance:* α-dominant products require high growth, β-dominant products reward prolonged productive but non-growing biomass — a distinction that changes the optimal operating mode [CLM-BI00006].

### B.3 Transport, mixing, heat and sterility

The reactor must satisfy simultaneous balances: substrate and oxygen supply, heat removal, and sterility. Batch, fed-batch and continuous operation present different trade-offs — continuous culture gives a true steady state at a defined dilution rate but carries a persistent contamination risk, whereas fed-batch dominates industrial practice because feeding manages both substrate inhibition and oxygen demand [CLM-BI00013][CLM-BI00014].

Thermal sterilisation relies on first-order microbial death kinetics; the required hold time depends on temperature through an Arrhenius-type relationship, so sterility and medium degradation are opposing objectives [CLM-BI00010]. Sterilisation-in-place and cleaning-in-place are the operational realisation of this requirement [CLM-BI00017].

Hydrodynamic stress and foaming are coupled to the same variables that improve oxygen transfer: more agitation and sparging increase k_L a but also increase shear and foam [CLM-BI00011]. There is no single operating point that maximises all criteria. Scale-down stress-loop measurements give maximum tolerable hydrodynamic stress of 32.4 ± 4.4 Pa for CHO cells and 25.2 ± 2.4 Pa for mouse hybridoma Sp2/0, and the response differs between cell lines [CLM-BI00156]; these are cell-line- and flow-regime-specific thresholds, not a universal damage limit. Medium components such as proteins and antifoams can reduce mass transfer by roughly 3–5 fold [CLM-BI00155], so a correlation measured in clean water overstates broth performance.

## C. Subfields and research topics

| SUB ID | Subfield | Status | Core question |
|---|---|---|---|
| `SUB-BI-01-01` | reactor design | covered | How do kinetics and transport determine configuration? |
| `SUB-BI-01-02` | mass transfer in bioreactors | covered | How is k_L a created, measured and predicted? |
| `SUB-BI-01-03` | scale-up | covered | Which criterion should be held constant? |
| `SUB-BI-01-04` | sterile operation | covered | How is a defined culture maintained? |

Research topics (full records in `Data/taxonomy/topics_BI.json`): `TOP-BI-01` oxygen transfer and kLa, `TOP-BI-02` scale-up/scale-down, `TOP-BI-03` sterile operation, `TOP-BI-04` kinetics-coupled design.

Representative open questions: `QST-BI-01` prediction of kLa across vessel geometries [CLM-BI00003]; `QST-BI-02` whether local oxygen heterogeneity, not bulk kLa, controls physiology at production scale [CLM-BI00011]; `QST-BI-03` choice of scale-up criterion [CLM-BI00005]; `QST-BI-07` heat-removal limits on cell density [CLM-BI00016].

**Established vs emerging.** Established: stirred-tank design, Monod/Luedeking–Piret kinetics, thermal sterilisation. Emerging: scale-down models that impose controlled environmental fluctuations and multi-criterion scale-up rather than single-parameter matching [CLM-BI00012].

**Open question vs known limitation.** Known engineering limitation: not all scale-up criteria can be maintained simultaneously [CLM-BI00012]. Open question: which criterion best preserves product quality for a given organism [CLM-BI00005].

## D. Research methods

| Method ID | Method | Investigates | Limitation |
|---|---|---|---|
| `MTH-030` | reactor experimentation | kLa, OUR, growth and product profiles in bench/pilot vessels | Results are geometry-specific; transfer is non-trivial |
| `MTH-006` | RSM/DoE | statistical characterisation of kLa versus agitation and gas flow | Empirical; valid only inside the design space |
| `MTH-007` | ANOVA | significance of operating factors | Requires replicated data |
| `MTH-001` | CFD | local gas hold-up, mixing and shear fields | Closure models for bubble break-up/coalescence remain uncertain |
| `MTH-026` | rheometry | broth viscosity and its effect on kLa and mixing | Non-Newtonian, biomass-dependent behaviour |
| `MTH-035` | dynamic reoxygenation / sulfite kLa determination | measurement of kLa | Sulfite method can overestimate kLa relative to real broth |
| `MTH-036` | scale-down simulation of large-scale gradients | physiological response to heterogeneity | No validated universal protocol |

The sulfite-versus-dynamic distinction and the non-universality of kLa correlations are reflected in the reviewed literature [CLM-BI00003]. MTH-035 and MTH-036 are now canonical vocabulary IDs. A recent methods review states that theoretical kLa equations are satisfactory mainly for common impeller geometries and vessels up to about 3000 L, while unusual rotors or real fermentation broths require dynamic gassing-out or oxygen-balance measurement [CLM-BI00154]. Numerical kLa ranges are given in B.1 with their model dependence [CLM-BI00150][CLM-BI00151]; the former blanket NO_CITABLE_DATA_FOUND record [CLM-BI00022] applied only to the earlier batch and is superseded for the quantities listed there.

## E. Technologies and engineering systems

Existing vocabulary IDs used: `TEC-001` fluidized/spouted bed (where immobilised biocatalysts are used), `TEC-006` heat exchanger (fermentation heat removal), `TEC-011` microfluidic chip (small-scale cultivation studies). Domain-specific configurations described but not assigned new IDs: stirred-tank bioreactor, bubble column, airlift loop, rocking/wave bioreactor, perfusion and hollow-fibre systems.

Schematic synthesis of cited sources (not a copy of any single figure):

```text
Gas (air/O2) --> sparger --> bubbles --> kLa(C* - CL) --> dissolved O2
                                                    |
Substrate feed --> mixing/agitation --> cells (mu, qO2) --> biomass + product
                                                    |
                              heat removal (TEC-006) + sterile boundary (SIP/CIP)
                                                    |
                                      harvest -> FLD-BI-03
```

The causal chain is: power input and gas flow set bubble population and k_L a [CLM-BI00003]; k_L a and C\* set OTR [CLM-BI00001]; OTR relative to OUR sets dissolved oxygen [CLM-BI00021]; dissolved oxygen and substrate set μ and specific productivity [CLM-BI00006][CLM-BI00007]. A change at any upstream link propagates to product formation.

**Cross-field technology note.** A membrane bioreactor used for wastewater treatment belongs primarily to `FLD-EN-07`; the same hardware used for bioconversion is cross-listed here (Rule 6 of the taxonomy design).

## F. Industrial applications

Separation by maturity (evidence-limited):

- **Established commercial:** aerobic fermentation for organic acids and antibiotics, and stirred-tank cultivation for biopharmaceuticals, using the sterilization and fed-batch principles described above [CLM-BI00009][CLM-BI00014]. Specific plant capacities: NO_CITABLE_DATA_FOUND.
- **Pilot/demonstration:** scale-up programmes that combine constant vvm with similar specific power [CLM-BI00005]; these are documented in a peer-reviewed industrial study but are not asserted as universal practice. Large-scale mixing data show 80–180 s needed for >95% homogeneity at 5,000–20,000 L versus about 10 s at 3 L [CLM-BI00153], which is why single-parameter scale-up fails.
- **Laboratory:** scale-down simulators and kLa characterisation by DoE [CLM-BI00003].

Process IDs from vocabulary: `PRC-006` activated-sludge treatment is *not* the primary home here (see `FLD-EN-07`); no fermentation-specific PRC exists in v1 — a vocabulary gap recorded in coverage notes. Application IDs: `APP-006` pharmaceutical manufacturing (via biopharmaceutical upstream), `APP-005` wastewater treatment (cross-link only).

Case study (documented): Xu et al. report that at matched vvm oxygen kLa was not the scale-up bottleneck and that CO2 stripping was governed by gas throughput; they recommend combined vvm and specific-power criteria [CLM-BI00004][CLM-BI00005]. The study is from an industrial process-development group, so it is peer-reviewed (S1) rather than vendor-claimed.

**Barriers documented in sources:** low oxygen solubility [CLM-BI00002], non-universal kLa correlations [CLM-BI00003], and competing scale-up criteria [CLM-BI00012]. Economic barriers: not documented in consulted sources.

## G. Current research and open problems

Unanswered questions: prediction of kLa without repeated empirical measurement [CLM-BI00003]; the role of environmental heterogeneity at large scale [CLM-BI00011][QST-BI-02]; heat-removal limits on achievable culture density [CLM-BI00016].

Established limitations (not open questions): oxygen solubility ceiling [CLM-BI00015]; inability to hold kLa, P/V, mixing time and shear constant simultaneously [CLM-BI00012]; sterility requirement [CLM-BI00009]; 2–4-fold method dependence of predicted OTR without industrial-scale validation data [CLM-BI00151]; cell-line-specific shear tolerance [CLM-BI00156].

Economic, environmental and safety constraints: microbial containment and sterilisation are safety-relevant [CLM-BI00017]; quantitative energy and cost penalties are NO_CITABLE_DATA_FOUND.

## H. Recent developments and future directions

Over the last 5–10 years, the documented shift has been from single-criterion scale-up toward combined criteria: Xu et al. (2017) proposed minimum constant vvm plus similar specific power [CLM-BI00005], and earlier reviews had already shown that kLa correlations are system-specific [CLM-BI00003]. Recent evidence adds industrial-scale CFD of 40–90 m³ reactors [CLM-BI00149] with local kL fields [CLM-BI00150], a mammalian-cell scale-up review quantifying OUR and kLa demand [CLM-BI00152], a methods review of kLa determination [CLM-BI00154], and cell-line-specific hydrodynamic-stress thresholds [CLM-BI00156]. Together these replace the former position in which no quantitative kLa, OUR or shear threshold was available.

Future directions, explicitly **interpretation/speculation**: model-based scale-up that predicts local dissolved-oxygen exposure rather than bulk kLa; integration of scale-down experiments with physiological models; and intensified continuous upstream processing. These are plausible directions, not established practice.

## I. Learning and literature pathway

**Foundational (S3):** Doran, *Bioprocess Engineering Principles*, "Reactor Engineering" chapter (1995) [CLM-BI00006][CLM-BI00008] and "Bioprocess Development" chapter (2013) [CLM-BI00008]. Stanbury, Whitaker & Hall, *Principles of Fermentation Technology*, "Sterilization" (1995 [CLM-BI00009][CLM-BI00010] and 2017 [CLM-BI00017]).

**Foundational research (S1):** Luedeking & Piret (1959) — the original kinetic study behind the product-formation relation [CLM-BI00007]. Xu et al. (2017) — a modern, industrially grounded scale-up study [CLM-BI00004][CLM-BI00005].

**Review (S2):** Garcia-Ochoa & Gomez (2009) — the oxygen-transfer/scale-up overview used for the governing balance and its limitations [CLM-BI00001][CLM-BI00002][CLM-BI00003][CLM-BI00015][CLM-BI00021].

**Recent original research and reviews (S1/S2):** Nadal-Rey et al. (2021), industrial-scale CFD of hydrodynamics, mixing and oxygen transfer [CLM-BI00149][CLM-BI00150][CLM-BI00151][CLM-BI00155] (SRC-BI0051); Karimi Alavijeh, Baker & Lee (2022), digitally enabled mammalian-cell scale-up [CLM-BI00152][CLM-BI00153] (SRC-BI0052); Vanags & Suleiko (2022), comparison of kLa determination methods [CLM-BI00154] (SRC-BI0053); Neunstoecklin et al. (2014/2015), maximum hydrodynamic-stress operating range [CLM-BI00156] (SRC-BI0054).

**Introductory order:** A → B.1 → B.3 → E; then C. **Advanced order:** B.2 kinetics → B.1 transport coupling → G open questions → the scale-up paper.

All entries have verified bibliographic metadata in `Data/registry/sources_BI.json` (SRC-BI0001–SRC-BI0007, SRC-BI0051–SRC-BI0054).

## Cross-references and evidence

| Related ID | Relation type | Basis |
|---|---|---|
| `FLD-RE-01` | related_to | Reactor design and non-ideal flow fundamentals |
| `FLD-RE-04` | related_to | Biocatalysis/enzymatic reaction engineering shared boundary |
| `FLD-TF-02` | related_to | Interphase mass transfer and kLa foundations |
| `FLD-SE-08` | related_to | Mixing and agitation power input |
| `FLD-PS-03` | related_to | Dissolved-oxygen and feed control |
| `FLD-BI-02` | related_to | Kinetics and strain performance feed the reactor model |
| `FLD-BI-03` | implemented_as | Harvest stream is the feed to downstream processing |
| `FLD-EN-07` | related_to | Membrane bioreactor cross-link; treatment is the primary object there |
| `APP-006` | serves_application | Pharmaceutical manufacturing upstream |
| `TOP-BI-34` | related_to | New topic: industrial hydrodynamics and oxygen-transfer characterisation |

**Claim IDs used:** CLM-BI00001–CLM-BI00022 (all 22) and CLM-BI00149–CLM-BI00156 (all 8 new).
