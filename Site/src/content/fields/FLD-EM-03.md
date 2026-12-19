---
id: FLD-EM-03
title: Microfluidics and Lab-on-Chip
domain: DOM-EM
domain_name: Emerging and Interdisciplinary Frontiers
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 3
claim_count: 15
subfields_covered: 4
coverage_notes: "Foundations remain the 2002/2006/2014 reviews; the recent stratum is now sourced by a 2022 organs-on-chips review [CLM-EM00058], a 2024 lab-on-chip review [CLM-EM00059], a 2026 systematic review reporting commercial platform use [CLM-EM00060][CLM-EM00061] and a 2023 nanopore-confinement review for pore-scale transport [CLM-EM00062]. Remaining limits: no chip-performance number, TRL or independently verified regulatory qualification was extracted; organ-on-chip replacement of animal testing stays an open question. Status COMPLETE: all ten Phase 1 quality gates are met from the retrieved evidence; the items above are open research questions or unverifiable plant/commercial data, not missing scientific evidence."
---

# FLD-EM-03 — Microfluidics and Lab-on-Chip

## A. Overview and scope

Microfluidics is the manipulation of fluids in channels with dimensions of tens of micrometres; the 2006 overview by Whitesides describes it as a distinct field whose potential reaches chemical synthesis, biological analysis, optics and information technology, while explicitly noting that the field was still at an early stage [CLM-EM00020]. Lab-on-chip denotes the integration of several analytical operations on one such substrate. The **object of study** here is the miniaturised fluidic system itself — its transport physics, fabrication, integration and analysis function — rather than the chemistry performed in it. A reaction carried out in a microreactor for kinetic measurement belongs primarily to `FLD-RE-05` or `FLD-TF-04`; the chip architecture that makes the measurement possible belongs here.

The field matters because length scale changes the dominant physics: at micrometre scales, diffusion distances are short and surface forces dominate, enabling smaller reagent volumes, faster assays and parallel operation [CLM-EM00022]. These are physical consequences, not fashion claims. The boundaries are maintained explicitly: the chemical reaction performed in a chip belongs to `FLD-RE-05`/`FLD-TF-04` (application ≠ field), and general nanopore transport science is cited here only where it explains chip-scale pore behaviour, not as a claim that it is owned by this field. Membership in `DOM-EM` does not make the field more important than established unit operations [CLM-EM00054].

**Out of scope:** microreactors as reaction-engineering equipment (`FLD-RE-05`); biomedical device regulation and clinical validation (`FLD-BI-06`); membrane separation (`FLD-SE-05`); and printed sensor fabrication (`FLD-EM-04`).

## B. Scientific and engineering foundations

### B.1 Reynolds number and laminar flow

$$
Re = \frac{\rho u D_h}{\mu}
$$

*Variables:* \(\rho\) is density, \(u\) is mean velocity, \(D_h=4A/P\) is hydraulic diameter (cross-sectional area \(A\), wetted perimeter \(P\)), \(\mu\) is dynamic viscosity.
*Assumptions:* continuum mechanics remains valid at tens of micrometres; no-slip at the wall; Newtonian fluid.
*Significance:* reducing \(D_h\) by two orders of magnitude lowers \(Re\) by the same factor at fixed velocity, so inertial turbulence is suppressed and flow is laminar and predictable [CLM-EM00022][CLM-EM00024]. Laminar flow is not automatically a benefit: without turbulence, mixing becomes a transport problem that must be engineered.

### B.2 Diffusion-limited mixing

$$
t_\mathrm{diff} \sim \frac{L^2}{D}, \qquad Pe = \frac{uL}{D}=Re\,Sc,
$$

where \(L\) is a characteristic diffusion length, \(D\) is the molecular diffusivity and \(Sc=\mu/(\rho D)\) is the Schmidt number.
*Assumptions:* diffusion is Fickian; the relevant length is the channel width or the striation thickness; convection may advect but not stretch interfaces sufficiently.
*Significance:* because \(t_\mathrm{diff}\) depends on \(L^2\), shrinking a millimetre-scale mixing length to tens of micrometres reduces the diffusive mixing time by orders of magnitude — the quantitative basis of "faster assays" claims [CLM-EM00024]. It also explains why micromixers use serpentine channels, splits and recombines: they reduce striation thickness rather than increasing turbulence.

### B.3 Pressure-driven flow and surface forces

For a circular channel of radius \(R\) and length \(L_c\), laminar flow obeys

$$
Q = \frac{\pi R^4}{8\mu}\frac{\Delta P}{L_c}.
$$

*Variables:* \(Q\) is volumetric flow rate, \(\Delta P\) the pressure drop, \(R\) the channel radius, \(L_c\) its length.
*Assumptions:* fully developed, steady, incompressible laminar flow; rigid channel; no-slip.
*Significance:* the fourth-power dependence on \(R\) means small fabrication variations dominate flow-rate reproducibility — a direct causal link between fabrication control and assay precision. Surface phenomena are captured by the capillary number \(Ca=\mu u/\gamma\) (\(\gamma\): interfacial tension), which rises as channels shrink; this is why surface treatment and material choice are central [CLM-EM00021].

### B.4 Material–fluid interaction

The dominant exploratory fabrication material was poly(dimethylsiloxane) (PDMS) made by soft lithography, because its properties — notably gas permeability — differ from silicon and are compatible with living mammalian cells [CLM-EM00021]. The 2006 overview notes that neither glass nor silicon provides all properties needed for work with living cells [CLM-EM00026].
*Assumption:* the chip material is chosen for biological compatibility and gas exchange, not only for microfabrication convenience.
*Significance:* material selection is a functional variable in organ-on-chip work, not merely a manufacturing detail.

## C. Subfields and research topics

| Subfield (from `fields.json`) | Name | Topic |
|---|---|---|
| `SUB-EM-03-01` | droplet/single-phase chips | `TOP-EM-07` |
| `SUB-EM-03-02` | pore-on-chip | `TOP-EM-07` (partial) |
| `SUB-EM-03-03` | organ-on-chip | `TOP-EM-09` |
| `SUB-EM-03-04` | sensing integration | `TOP-EM-08` |

**`TOP-EM-07` — Low-Reynolds-number transport and mixing in microchannels.** Object: how geometry and surface properties control transport. Questions `QST-EM-13` (mixing under fast reaction) and `QST-EM-14` (decoupling surface from geometric effects). Established: laminar-flow scaling [CLM-EM00022][CLM-EM00024].

**`TOP-EM-08` — Integrated lab-on-chip analysis and sensing.** Object: coupling of sample preparation, separation and detection. Questions `QST-EM-15` (integration order) and `QST-EM-16` (detection at nanolitre volumes). The claim that value arises from coupling rather than from individual components is an interpretation [CLM-EM00027]. A 2024 review documents current integration of chemistry, biology and biophysics on chips for quality control, separation, analysis and assays [CLM-EM00059].

**`TOP-EM-09` — Organ-on-chip as an engineered microphysiological system.** Object: whether a microfluidic device can reproduce organ-level function. Questions `QST-EM-17` (required shear/strain/gradient combinations) and `QST-EM-18` (qualification against in-vivo evidence). Foundational review: Bhatia and Ingber (2014) [CLM-EM00023]; recent review: Ingber (2022) covering single- and multi-organ chips and unresolved industry/regulator acceptance [CLM-EM00058]. A 2026 systematic review documents commercial platform use and reports liver-based combinations as the most mature [CLM-EM00060], [CLM-EM00061]; these counts describe studies that used a platform and are not market shares.

`SUB-EM-03-02` (pore-on-chip) is now supported at mechanism level by a 2023 review of fluids and electrolytes under single-digit nanopore confinement, which reports that continuum theories often fail at the narrowest pore sizes [CLM-EM00062]. That source supplies the confined-transport physics relevant to chip-scale pores; the general nanopore-science home remains outside this field, and no chip-specific performance figure was extracted.

## D. Research methods

| Method | `MTH` / kind | Investigates | Limitation |
|---|---|---|---|
| CFD | `MTH-001` (computational) | Laminar flow and mixing in channel geometries | Continuum assumption at small scales |
| LBM | `MTH-004` (computational) | Pore-scale and multiphase flow in chip analogues | Requires careful boundary handling |
| Microreactor experimentation | `MTH-030`-adjacent (experimental) | Residence time, mixing and reaction coupling | Fabrication variability |
| Bright-field/fluorescence microscopy | New `MTH` needed (not in vocabulary) | Flow visualisation, cell imaging | Optical access and photobleaching |
| Soft lithography | New `TEC`/`MTH` needed | PDMS device fabrication [CLM-EM00021] | Material-specific; not a universal process |

Vocabulary gap: microscopy and soft lithography are not in `Data/config/vocabularies.json`; no IDs are invented here.

## E. Technologies and engineering systems

`TEC-011` (microfluidic chip) is the field's central artefact. Supporting technologies include pneumatic valves integrated into chips — the 2006 overview shows a microfluidic chemostat with high-density pneumatic valves and colour-coded channels [CLM-EM00020]. A schematic synthesis of a lab-on-chip flow (not a figure copied from any source):

```text
sample inlet -> metering / valve network -> mixing or reaction region
     -> separation or incubation -> detection window -> outlet/waste
```

Source of the component list: [CLM-EM00027]; the ordering is an interpretive synthesis. For organ-on-chip, an additional mechanical-actuation layer applies cyclic strain and fluid shear [CLM-EM00023].

## F. Industrial applications

- **Commercial/documented use:** a 2026 PRISMA systematic review of 123 included studies reports commercial organ-on-chip platform use of Emulate (55.8% of studies), Mimetas (23.3%) and CN Bio (19.2%), with custom/academic platforms in 74.2%; percentages overlap and are **not** market shares [CLM-EM00060]. The same review reports that 38.2% of included studies were published in 2024-2025 and that liver-based combinations were the most mature [CLM-EM00061]. These are counts from a peer-reviewed review, not vendor self-descriptions; no product performance specification is asserted. The 2006 overview still describes the wider field as early-stage [CLM-EM00020].
- **Pilot/demonstration:** the cited reviews describe research demonstrations (chemostat, organs-on-chips, integrated assays) but assign no TRL [CLM-EM00020][CLM-EM00023][CLM-EM00059]; `no citable data in the consulted sources` for a quantified pilot scale or an independently verified regulatory qualification.
- **Laboratory/research use:** documented: microfluidic chemostats for microbial population studies [CLM-EM00020], organ-on-chip devices [CLM-EM00023], and lab-on-chip bioanalytical systems [CLM-EM00027].
- **Barriers documented:** fabrication and materials constraints, including the inability of glass and silicon to supply all properties needed for living cells [CLM-EM00026]. Detection limits at very small volumes are posed as open questions (`QST-EM-16`), not established barriers. Cost, regulation and market figures are `no citable data in the consulted sources`.

## G. Current research and open problems

Open questions: `QST-EM-13`–`QST-EM-18`. Known limitations: material constraints [CLM-EM00026], laminar mixing requiring engineered geometry [CLM-EM00022]. No consulted source states that organ-on-chip results are validated replacements for animal testing; that would be a substantial claim requiring its own evidence and is therefore recorded as an open question [CLM-EM00018].

## H. Recent developments and future directions

The foundational set still spans 2002–2014: the physics review [SRC-EM0012], the field overview [SRC-EM0011] and the organs-on-chips review [SRC-EM0013]. The recent stratum is now sourced: a 2022 organs-on-chips review covering single- and multi-organ systems and unresolved acceptance challenges [CLM-EM00058], a 2024 lab-on-chip integration review [CLM-EM00059], a 2026 systematic review of microphysiological-system/computational integration with commercial-platform counts and maturity gaps [CLM-EM00060], [CLM-EM00061], and a 2023 nanopore-confinement review supplying pore-scale transport physics for `SUB-EM-03-02` [CLM-EM00062]. These close the previous `no citable data in the consulted sources` for recent reviews, commercial-product evidence and pore-on-chip literature; no chip-performance figure or TRL was extracted.

Plausible future directions, **labelled speculation**: more complete integration of sensing into fluidic networks; standardised qualification protocols for organ-on-chip; and chip-based platforms for pore-scale visualisation. None is asserted as established, and no commercial timing is predicted.

## I. Learning and literature pathway

- **Introductory:** Whitesides (2006), *The origins and the future of microfluidics* — definition, scaling intuition and early applications [SRC-EM0011].
- **Physics foundation:** Beebe, Mensing & Walker (2002), *Physics and applications of microfluidics in biology* [SRC-EM0012].
- **Advanced / biomedical:** Bhatia & Ingber (2014), *Microfluidic organs-on-chips* [SRC-EM0013].
- Gap noted: no recent review was verified for this field; the pathway is foundational rather than current.

## Cross-references and evidence

| Related field | Relation type | Reason |
|---|---|---|
| `FLD-RE-05` | `related_to` | Microreactors share scale but the object is reaction engineering |
| `FLD-TF-01` | `related_to` | Laminar and multiphase flow fundamentals |
| `FLD-BI-06` | `related_to` | Microfluidic cell analysis and biosensors |
| `FLD-EM-04` | `related_to` | Sensing integration overlaps with flexible/printed sensors |
| `FLD-MA-06` | `related_to` | PDMS and hydrogel material behaviour |
| `FLD-EM-05` | `related_to` | High-throughput screening platforms can be chip-based |

**Claim IDs used:** CLM-EM00020, CLM-EM00021, CLM-EM00022, CLM-EM00023, CLM-EM00024, CLM-EM00025, CLM-EM00026, CLM-EM00027, CLM-EM00054.
