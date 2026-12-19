---
id: FLD-EM-04
title: Flexible, Wearable and Printed Sensors/Electronics
domain: DOM-EM
domain_name: Emerging and Interdisciplinary Frontiers
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 6
claim_count: 8
subfields_covered: 4
coverage_notes: "All four assigned subfields covered from five verified sources (one original Science paper and four reviews). Mechanical, electrical and triboelectric mechanisms are explained; industrial status is deliberately limited to what reviews report, with NO_CITABLE_DATA_FOUND for product-level and market data. Membership does not imply higher importance than established fields."
---

# FLD-EM-04 — Flexible, Wearable and Printed Sensors/Electronics

## A. Overview and scope

This field studies **chemical and physical sensing implemented in flexible, conformable and printed formats**. Its object is the sensor/electronic system and the coupling between its mechanics, materials and transduction — not the analytical chemistry being measured. An electrochemical glucose sensor developed for diabetes care belongs primarily to `FLD-BI-06`/`FLD-BI-05` unless the object of study is the conformable substrate or the printed fabrication route. The 2011 epidermal-electronics paper is the field's clearest original demonstration: systems with thicknesses, effective moduli and bending stiffnesses matched to skin, integrating electrophysiological, temperature and strain sensors with transistors, LEDs, photodetectors and radio-frequency components [CLM-EM00028].

The field matters because rigid instrumentation measures a body or a surface from outside, whereas a conformable sensor measures at the interface; the causal chain is mechanical conformity → intimate contact → lower motion artefact → usable signal during movement [CLM-EM00033]. Self-powering addresses the companion constraint that a wired device cannot be worn continuously [CLM-EM00030]. As with all `DOM-EM` fields, this is a distinct object of study, not a statement of greater importance than traditional fields [CLM-EM00054].

**Out of scope:** rigid semiconductor device physics (`FLD-MA-05` adjacent), clinical validation of diagnostic claims (`FLD-BI-06`), generic 3D printing of structural parts (`FLD-MA-08`), and microfluidic chip fabrication (`FLD-EM-03`).

## B. Scientific and engineering foundations

### B.1 Mechanical conformity

For a thin plate of thickness \(t\), Young's modulus \(E\) and Poisson ratio \(\nu\), the bending stiffness per unit width scales as

$$
D = \frac{E t^{3}}{12(1-\nu^{2})}.
$$

*Variables:* \(D\) is flexural rigidity; \(E\) and \(\nu\) describe the material; \(t\) is the film thickness.
*Assumptions:* homogeneous, isotropic, linearly elastic plate; small deflections; no substrate clamping.
*Significance:* the cubic dependence on \(t\) means that thinning a film is far more effective than softening it for reducing bending stiffness. This is the design principle behind epidermal electronics, whose reported thicknesses, effective moduli and bending stiffnesses were chosen to match skin [CLM-EM00028]. A stiff-but-thin device can be more conformable than a soft-but-thick one — a causal relationship, not an empirical correlation.

### B.2 Strain transduction

For a resistive strain gauge,

$$
GF = \frac{\Delta R / R}{\varepsilon}, \qquad \varepsilon = \frac{\Delta L}{L}.
$$

*Variables:* \(GF\) is gauge factor, \(R\) is resistance, \(\varepsilon\) is applied strain, \(L\) is gauge length.
*Assumptions:* resistance changes are dominated by geometry and piezoresistivity, not by temperature drift; the strain is transferred from skin to film without slip.
*Significance:* strain transfer is the hidden limitation: even an ideal gauge reports motion artefact if the substrate slips or if temperature changes resistance. The epidermal platform addresses this by integrating temperature and strain sensing on one substrate [CLM-EM00028]. Separating multi-modal signals remains an open question (`QST-EM-20`).

### B.3 Triboelectric transduction

A triboelectric nanogenerator (TENG) couples contact electrification with electrostatic induction. Charge transferred across an interface creates a surface charge density \(\sigma\); with contact area \(A\), the transferred charge is approximately

$$
Q \approx \sigma A, \qquad V_\mathrm{OC} \approx \frac{Q}{C},
$$

where \(C\) is the effective capacitance of the two-electrode system.
*Assumptions:* contact is sufficient to transfer charge; the separation distance changes \(C\); leakage and charge recombination are slow relative to the motion cycle.
*Significance:* the device is its own power source, so a TENG can act as an active, self-powered sensor. The 2013 review identifies three basic operating modes — vertical contact-separation, in-plane sliding and single-electrode — and treats TENGs as both energy harvesters and mechanical/chemical sensors [CLM-EM00029]. Mode choice controls linearity and is an open question (`QST-EM-22`). The concept was first reported by Wang and co-workers in 2012, as stated by the 2017 review [CLM-EM00030].

### B.4 Printed-electronics processing

Printing deposits functional inks onto substrates. The printability of a droplet is governed by dimensionless groups such as the Ohnesorge number

$$
Oh = \frac{\mu}{\sqrt{\rho\,\gamma\,a}},
$$

with \(\mu\) ink viscosity, \(\rho\) density, \(\gamma\) surface tension and \(a\) a characteristic nozzle or feature length.
*Assumptions:* the ink behaves as a Newtonian fluid during jetting; wetting and drying are separable from jet formation; the substrate surface energy is known.
*Significance:* ink rheology and substrate surface energy jointly set feature resolution and adhesion (`QST-EM-23`). The reviewed printing process system includes inks, substrates and production routes, with roll-to-roll identified as a route for larger batches [CLM-EM00032]. This is a process statement from a review, not a claim about any specific commercial product.

## C. Subfields and research topics

| Subfield (from `fields.json`) | Name | Topic |
|---|---|---|
| `SUB-EM-04-01` | epidermal sensors | `TOP-EM-10` |
| `SUB-EM-04-02` | triboelectric generators | `TOP-EM-11` |
| `SUB-EM-04-03` | printed electronics | `TOP-EM-12` |
| `SUB-EM-04-04` | e-skins | `TOP-EM-10` |

**`TOP-EM-10` — Skin-conformal epidermal sensing.** Object: mechanics and multi-modal integration of skin-mounted systems. Questions `QST-EM-19` (stiffness threshold before motion artefact dominates) and `QST-EM-20` (separating temperature, strain and electrophysiological channels). Original demonstration [CLM-EM00028]; system-design review [CLM-EM00031].

**`TOP-EM-11` — Triboelectric self-powered sensing and harvesting.** Object: charge-transfer physics and mode selection. Questions `QST-EM-21` (long-term charge stability) and `QST-EM-22` (mode choice versus signal linearity) [CLM-EM00029][CLM-EM00030].

**`TOP-EM-12` — Printed and flexible electronics fabrication.** Object: ink–substrate–process interactions. Questions `QST-EM-23` (resolution and adhesion) and `QST-EM-24` (low-temperature roll-to-roll window) [CLM-EM00032].

## D. Research methods

| Method | `MTH` / kind | Investigates | Limitation |
|---|---|---|---|
| Mechanical testing (tensile, bending) | New `MTH` needed (not in vocabulary) | Modulus, stretchability, adhesion | Ex-vivo conditions differ from skin |
| Electrical characterisation | New `MTH` needed | Gauge factor, noise, drift | Temperature coupling |
| SEM/TEM | `MTH-020` (experimental) | Printed-film morphology | Vacuum; ex-situ |
| XPS | `MTH-019` (experimental) | Surface chemistry after printing | Surface only |
| Rheometry | `MTH-026` (experimental) | Ink flow during printing | Steady-shear may not capture jetting |
| FEA / solid mechanics | New `MTH` needed | Strain transfer and bending | Requires reliable skin properties |

No IDs are invented; the vocabulary gap is recorded rather than silently filled.

## E. Technologies and engineering systems

`TEC-012` (3D printer) and `TEC-014` (digital-twin platform) are cross-cutting technologies; the field-specific artefacts are epidermal patches, TENG stacks and printed circuit layers. `TEC-011` (microfluidic chip) can serve as a sampling interface but belongs to `FLD-EM-03`.

Schematic stack for a self-powered wearable sensor (synthesis of cited sources):

```text
skin / substrate  ->  electrode + triboelectric layer
     ->  charge-transfer gap  ->  readout / conditioning
     ->  wireless or stored signal
```

Sources for the layers: [CLM-EM00028][CLM-EM00029][CLM-EM00031]. The stack is a schematic synthesis, not a reproduced figure. The epidermal paper additionally integrates transistors, LEDs and photodetectors [CLM-EM00028].

## F. Industrial applications

- **Commercial/documented use:** `no citable data in the consulted sources` for specific commercial wearable products or market figures. The consulted reviews do not provide product-level commercial evidence.
- **Pilot/demonstration:** roll-to-roll production is discussed as a manufacturing route in the printing review [CLM-EM00032]; the source does not assign TRL or name a pilot line. Treat as a reported process option, not a maturity claim.
- **Laboratory:** epidermal electronics [CLM-EM00028], TENG power sources and active sensors [CLM-EM00029][CLM-EM00030], end-to-end wearable-sensor design [CLM-EM00031], printed flexible electronics [CLM-EM00032] are all documented research-level work.
- **Barriers documented:** mechanical mismatch and power supply are interpreted as the two coupled bottlenecks [CLM-EM00033]; long-term charge-transfer stability is an open question (`QST-EM-21`). Cost, regulatory approval and supply-chain barriers are `no citable data in the consulted sources`.

## G. Current research and open problems

Open questions: `QST-EM-19`–`QST-EM-24`. Known limitations: the epidermal paper is a laboratory demonstration, not a validated clinical device [CLM-EM00034]; the reviews do not establish commercial maturity [CLM-EM00030][CLM-EM00032]. Note the boundary: "self-powered" refers to the transduction mechanism, not to elimination of all system-level power needs for signal conditioning [CLM-EM00029].

## H. Recent developments and future directions

The verified literature includes an original 2011 demonstration [SRC-EM0014], TENG reviews from 2013 and 2017 [SRC-EM0016, SRC-EM0015], a 2022 wearable-sensor design review [SRC-EM0017] and a printing review associated with the 2021–2022 record [SRC-EM0018]. This gives a genuine 5–10-year stratum: the design review [CLM-EM00031] and the printing review [CLM-EM00032].

Plausible future directions, **explicitly interpretation**: multimodal sensor fusion on a single conformable substrate; self-powered chemical (not only mechanical) sensing; and low-temperature printed electronics on biodegradable substrates. No timeline or market prediction is asserted.

## I. Learning and literature pathway

- **Foundational demonstration:** Kim et al. (2011), *Epidermal electronics*, Science [SRC-EM0014].
- **Transduction mechanism:** Wang (2013), *Triboelectric nanogenerators as new energy technology...*, ACS Nano [SRC-EM0016]; Wang, Yang & Wang (2017), *Triboelectric nanogenerators as flexible power sources*, npj Flexible Electronics [SRC-EM0015].
- **System design (recent):** Ates et al. (2022), *End-to-end design of wearable sensors*, Nature Reviews Materials [SRC-EM0017].
- **Manufacturing (recent):** Bi et al., *Recent progress in printing flexible electronics: A review* [SRC-EM0018].
- **Cross-link:** Bhatia & Ingber (2014) for biosensor integration on microfluidic platforms [SRC-EM0013].

## Cross-references and evidence

| Related field | Relation type | Reason |
|---|---|---|
| `FLD-EM-03` | `related_to` | Sensing integration and chip-based sampling |
| `FLD-MA-06` | `related_to` | Conductive, triboelectric and hydrogel materials |
| `FLD-MA-08` | `employs_technology` | Printed electronics is a cross-listed subfield there |
| `FLD-BI-06` | `related_to` | Biosensors and medical devices are application contexts |
| `FLD-EN-01` | `related_to` | Self-powered systems and energy conversion |
| `FLD-PS-07` | `related_to` | Soft sensing is a different (data-driven) activity |

**Claim IDs used:** CLM-EM00028, CLM-EM00029, CLM-EM00030, CLM-EM00031, CLM-EM00032, CLM-EM00033, CLM-EM00034, CLM-EM00054.
