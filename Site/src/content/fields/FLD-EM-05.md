---
id: FLD-EM-05
title: Materials Informatics and Data-Driven Discovery
domain: DOM-EM
domain_name: Emerging and Interdisciplinary Frontiers
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 5
claim_count: 11
subfields_covered: 4
coverage_notes: "All four assigned subfields covered from five verified sources including two 2019 reviews, a 2025 Nature Materials paper, a government strategy and a Science review. Quantitative figures are reproduced with their original qualifiers and source years. No product-level commercial evidence was retrieved; market data are NO_CITABLE_DATA_FOUND."
---

# FLD-EM-05 — Materials Informatics and Data-Driven Discovery

## A. Overview and scope

Materials Informatics studies **how data-driven methods change the discovery of materials and processes**: which representations make structure–property relationships learnable, how search is allocated, and how computational and experimental data are integrated into a reproducible discovery pipeline. Its object is the discovery process and its information structure, not a particular material. A machine-learning potential developed as a method belongs to `FLD-EM-01`; a new descriptor that makes a class of materials predictable belongs here; an adsorption isotherm measured for a specific MOF belongs to `FLD-MA-04`/`FLD-SE-04`.

The field is distinct from `FLD-EM-01` even though they share algorithms: here the question is "which material should be tried next and why", whereas there it is "how should a learning model be constructed". Generative inverse design is co-listed: the learning mechanism is treated in `FLD-EM-01` [CLM-EM00006], the search strategy here [CLM-EM00039].

**Out of scope:** materials synthesis and processing itself (`FLD-MA-*`), high-throughput experimentation hardware as such (`FLD-EM-06`), and routine property prediction that does not address the discovery process. As with all `DOM-EM` fields, this status is not a statement of superiority over established fields [CLM-EM00054].

## B. Scientific and engineering foundations

### B.1 Representation and mapping

A materials model learns a map from a representation \(\phi(m)\) of material \(m\) to a property \(y\):

$$
\hat{y} = f_\theta(\phi(m)), \qquad \phi : \mathcal{M} \rightarrow \mathbb{R}^{d}.
$$

*Variables:* \(\mathcal{M}\) is materials space; \(\phi\) maps a material to a \(d\)-dimensional descriptor vector; \(f_\theta\) is the learned predictor; \(y\) is the target property.
*Assumptions:* the descriptor is invariant to irrelevant transformations (e.g. atomic indexing, rotation) and retains the physics controlling \(y\); training data cover the domain of application.
*Significance:* descriptor choice sets the ceiling on what can be learned — a descriptor that omits the controlling physics cannot support extrapolation, a point made in the data-driven-materials review and the active-learning review [CLM-EM00038][CLM-EM00041]. Whether a reported gain comes from representation or algorithm is an open question (`QST-EM-26`).

### B.2 Active learning and acquisition

Given a surrogate with posterior mean \(\mu(x)\) and variance \(\sigma^2(x)\) over candidate space, an expected-improvement acquisition is

$$
EI(x) = \mathbb{E}\left[\max\left(0,\, f(x)-f_{\mathrm{best}}\right)\right],
$$

where \(f_{\mathrm{best}}\) is the best value observed so far. Active learning in materials science uses such uncertainty estimates for adaptive sampling toward targeted properties, replacing exhaustive trial-and-error [CLM-EM00036].
*Variables:* \(x\) is a candidate material or process condition; \(\mu,\sigma\) come from the probabilistic model; \(f_\mathrm{best}\) is the current best observation.
*Assumptions:* the uncertainty estimate is calibrated; evaluating a candidate is expensive relative to model update; candidates are comparable on one objective.
*Significance:* the method converts a fixed screening budget into an information-allocation problem. The balance between exploring uncertain chemistry and exploiting known high-performing regions is open (`QST-EM-29`), and the number of evaluations needed to beat random screening is also open (`QST-EM-30`).

### B.3 High-throughput screening and database infrastructure

Systematic computation lets a fixed budget evaluate many candidates; a property prediction \(\hat{y}_j\) for candidate \(j=1\ldots N\) is ranked and a shortlist is selected for synthesis. The Materials Project was formally launched in 2011 and has minted more than 145,000 digital object identifiers through a partnership with the US Department of Energy [CLM-EM00035].
*Assumptions:* calculated properties are comparable across candidates computed with consistent protocols; persistent identifiers allow a screened candidate to be reproduced.
*Significance:* infrastructure, not just modelling, controls reproducibility; cross-database consistency is an open question (`QST-EM-27`). The 50% time-reduction goal of the US Materials Genome Initiative is a **policy target**, not a demonstrated outcome [CLM-EM00037]. The interpretation that open databases, uncertainty-guided selection and automated synthesis form an enabling chain is labelled as such and explicitly not treated as proof of reduced development time [CLM-EM00043].

### B.4 Generative inverse design

Instead of ranking existing candidates, a generative model proposes structures conditional on target properties [CLM-EM00006][CLM-EM00039].
*Assumptions:* a valid representation exists and generated candidates can be checked for synthesizability.
*Significance:* expands the searched space but shifts the bottleneck to validity and synthesis feasibility (`QST-EM-05`).

## C. Subfields and research topics

| Subfield (from `fields.json`) | Name | Topic |
|---|---|---|
| `SUB-EM-05-01` | high-throughput screening | `TOP-EM-14` |
| `SUB-EM-05-02` | descriptor design | `TOP-EM-13` |
| `SUB-EM-05-03` | active learning | `TOP-EM-15` |
| `SUB-EM-05-04` | autonomous search | `TOP-EM-15` |

**`TOP-EM-13` — Descriptors and representations.** Object: what makes a representation learnable and transferable. Questions `QST-EM-25` (cross-chemistry transfer) and `QST-EM-26` (descriptor versus algorithm contribution) [CLM-EM00041].

**`TOP-EM-14` — High-throughput computation and open databases.** Object: infrastructure for screening and reproducibility. Questions `QST-EM-27` (cross-database consistency) and `QST-EM-28` (metadata and persistent identifiers) [CLM-EM00040].

**`TOP-EM-15` — Uncertainty-guided search and generative inverse design.** Object: allocating a search budget. Questions `QST-EM-29`, `QST-EM-30` [CLM-EM00036][CLM-EM00039]. Links to `FLD-EM-06` for the closed-loop implementation [CLM-EM00042].

## D. Research methods

| Method | `MTH` / kind | Investigates | Limitation |
|---|---|---|---|
| Active learning | `MTH-018` (data-driven) | Informative candidate selection [CLM-EM00036] | Needs calibrated uncertainty |
| Surrogate models | `MTH-017` (data-driven) | Property prediction over candidate space | Domain-of-applicability limits |
| SHAP | `MTH-016` (data-driven) | Feature attribution in property models | Correlation, not causation |
| CNN/Transformer | `MTH-011` (data-driven) | Structure representation learning | Data-hungry |
| GAN | `MTH-013` (data-driven) | Generative candidate proposals [CLM-EM00006] | Mode collapse, validity |
| PCA / PLS | `MTH-008/009` (analytical) | Descriptor reduction | Linear structure assumed |
| RSM/DoE | `MTH-006` (analytical) | Experimental screening design | Low-order models |
| Reactor experimentation | `MTH-030` (experimental) | Validation of predicted candidates | Cost bounds loop length |

No new `MTH` IDs are proposed.

## E. Technologies and engineering systems

`TEC-012` (3D printer) and `TEC-014` (digital-twin platform) are cross-cutting; the field's enabling artefacts are computational databases and screening pipelines. The Materials Project is documented as an open-data platform [CLM-EM00035]. A schematic synthesis:

```text
database of computed properties -> descriptor construction -> surrogate model
     -> uncertainty-guided ranking -> experimental/computational validation
     -> new data returned to database
```

Sources for the boxes: [CLM-EM00035][CLM-EM00036][CLM-EM00040]; the cycle is an interpretive synthesis, not a figure from one source. Autonomous implementation of this loop is `FLD-EM-06` [CLM-EM00042].

## F. Industrial applications

- **Government/institutional programme:** the Materials Genome Initiative is a documented multi-agency policy effort with a stated 50% time-reduction target [CLM-EM00037]. This is a policy fact, not an achieved result.
- **Commercial/documented use:** `no citable data in the consulted sources` for specific commercial products or market figures in the consulted sources.
- **Pilot/demonstration:** `no citable data in the consulted sources` for a specific pilot line. The Materials Project is an open research infrastructure rather than a commercial deployment [CLM-EM00035].
- **Laboratory/research use:** active learning, high-throughput screening and generative design are documented research methods [CLM-EM00036][CLM-EM00040][CLM-EM00039].
- **Barriers documented:** data availability, representation and reproducibility are identified as challenges in the 2019 review [CLM-EM00038]. Cost and regulatory barriers are `no citable data in the consulted sources`.

## G. Current research and open problems

Open questions: `QST-EM-25`–`QST-EM-30`. Known limitations: descriptor dependence [CLM-EM00041], need for calibrated uncertainty [CLM-EM00036], and cross-protocol database consistency [CLM-EM00040]. Not an open question but a caution: the MGI 50% goal is a target, and no source here verifies it has been met [CLM-EM00037].

## H. Recent developments and future directions

Recent stratum (last 5–10 years) is well represented: the 2019 data-driven-materials review [SRC-EM0021], the 2019 active-learning review [SRC-EM0019], the 2025 Materials Project paper [SRC-EM0020] and the 2021 government strategic plan [SRC-EM0022]. The 2018 generative-design review anchors the earlier part of the decade [SRC-EM0005].

Plausible future directions, **explicitly interpretation**: standardised uncertainty reporting for screening claims; closed-loop coupling of generative models to autonomous synthesis; and cross-database protocol harmonisation [CLM-EM00042][CLM-EM00043]. No commercial timing is predicted.

## I. Learning and literature pathway

- **Introductory / landscape:** Himanen, Geurts, Foster & Rinke (2019), *Data-Driven Materials Science: Status, Challenges, and Perspectives* [SRC-EM0021].
- **Method:** Lookman, Balachandran, Xue et al. (2019), *Active learning in materials science...* [SRC-EM0019].
- **Infrastructure (recent):** Horton, Huck, Yang et al. (2025), *Accelerated data-driven materials science with the Materials Project* [SRC-EM0020].
- **Generative design:** Sanchez-Lengeling & Aspuru-Guzik (2018), *Inverse molecular design using machine learning* [SRC-EM0005].
- **Policy context:** NSTC (2021), *Materials Genome Initiative Strategic Plan* [SRC-EM0022].

## Cross-references and evidence

| Related field | Relation type | Reason |
|---|---|---|
| `FLD-EM-01` | `related_to` | Shared learning algorithms; different object of study |
| `FLD-EM-06` | `uses_method` / `related_to` | Autonomous search implements the loop [CLM-EM00042] |
| `FLD-EM-02` | `related_to` | Molecular descriptors feed structure–property models |
| `FLD-MA-04` | `related_to` | Framework materials are a common discovery target |
| `FLD-PS-04` | `related_to` | Optimisation methods share objective/allocation logic |
| `FLD-EN-09` | `related_to` | Sustainable materials design is an application context |

**Claim IDs used:** CLM-EM00035, CLM-EM00036, CLM-EM00037, CLM-EM00038, CLM-EM00039, CLM-EM00040, CLM-EM00041, CLM-EM00042, CLM-EM00043, CLM-EM00054.
