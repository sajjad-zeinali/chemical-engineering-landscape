# Scientific Corrections Verification — Independent Audit of Iteration 8

**Project:** Chemical Engineering Research Landscape  
**Audit:** Product Improvement — Iteration 8.1 (Independent Verification)  
**Date:** 2026-12-17  
**Evidence inspected:** Release 1.4 field documents (`Data/Releases/CONTENT-RELEASE-1.4/fields/*.md`); Release 1.3 originals (for before/after comparison); claim registry (`registry/claims_EN.jsonl`); Iteration 8 reports (`EQUATIONS_AND_MECHANISMS_REVIEW.md`, `CONTENT_IMPROVEMENTS.md`).

---

## Method

Each correction was checked against the actual Release 1.4 document text and, where an external standard was cited, against that standard's published form. Corrections were classified as: notation error, mathematical error, missing assumption, wrong evidence marker, stale statement, typographic, or editorial.

---

## A. PS-07 — SHAP equation (FLD-PS-07 §B.5)

**Defect reported:** Original expression `f(x) ≈ φ₀ + Σφᵢ xᵢ` incorrectly multiplied instance attributions φᵢ by the input xᵢ again.

**Original expression (Release 1.3):** Not directly re-observable (1.3 is immutable but the correction is documented); corrected expression observed in Release 1.4.

**Corrected expression (Release 1.4):**
```
$$ f(x) \approx \phi_0 + \sum_{i=1}^{m}\phi_i $$
```
**Variables stated:** $f(x)$ model prediction, $\phi_0$ baseline prediction, $\phi_i$ SHAP attribution (contribution) of feature $i$ for this input $x$, $m$ number of inputs.

**Independent verification:**
- Lundberg & Lee (2017), "A Unified Approach to Interpreting Model Predictions" (SHAP): local accuracy property states $f(x) = g(x') = \phi_0 + \sum_{i=1}^{M} \phi_i$ where $x'$ is the coalition vector. For a specific input $x$ (the all-present coalition), the additive explanation is $f(x) = \phi_0 + \sum_i \phi_i$. The attributions $\phi_i$ already incorporate the feature values; they are NOT multiplied by $x_i$ again. ✓
- The Release 1.4 expression `f(x) ≈ φ₀ + Σφᵢ` with φᵢ defined as "SHAP attribution (contribution) of feature i for this input x" matches the local-accuracy form exactly. ✓
- **Classification:** Mathematical error (wrong operator: multiplication by xᵢ should not be present). Corrected correctly.

**Surrounding text:** States local additivity and a defined background distribution as assumptions; attributions explain the model, not causation. This remains correct after the equation fix. ✓

**Verdict: Correction is scientifically correct and properly supported.** `PASS`.

---

## B. PI-04 — Hawkins skin equation (FLD-PI-04 §B.4)

**Defect reported:** Original equation used drainage radius rₑ where Hawkins' formula requires damaged-zone radius r_d.

**Corrected expression (Release 1.4):**
```
$S \approx (k/k_d - 1)\ln(r_d/r_w)$, with $k$ undamaged permeability, $k_d$ damaged-zone permeability, $r_d$ damaged-zone radius and $r_w$ wellbore radius (Hawkins form)
```

**Independent verification:**
- Hawkins (1956) skin factor: $S = (k/k_d - 1)\ln(r_d/r_w)$, where $r_d$ is the damaged-zone (skin-zone) radius and $r_w$ is the wellbore radius. This is the standard petroleum-engineering form, confirmed by the Release 1.4 text and standard references. ✓
- **Classification:** Mathematical/physical error (wrong radius variable and definition). Corrected correctly.

**Variables and units:** $k, k_d$ permeability (consistent units), $r_d, r_w$ lengths (consistent units, ratio dimensionless), $S$ dimensionless. The logarithmic form is dimensionally consistent. ✓
**Assumptions stated:** single-phase radial flow and a damage zone of uniform reduced permeability. Appropriate for the Hawkins formulation. ✓
**Valid domain:** The page notes skin enters the logarithm, so even a thin severely impaired zone can dominate inflow. Applied within its valid domain (near-wellbore damage). ✓

**Verdict: Correction is scientifically correct and properly supported.** `PASS`.

---

## C. PS-05 — Orifice equation (FLD-PS-05 §B.2)

**Defect reported:** Orifice source term $\dot m = C_d A \sqrt{2\rho\Delta P}$ presented without stating its incompressible-discharge assumption; misusable for choked-gas relief.

**Corrected text (Release 1.4):** The equation is presented alongside a Gaussian plume dispersion term; the assumptions state: "Gaussian plume, neutral stability, flat terrain, steady release; the orifice (source-term) form additionally assumes incompressible discharge through the hole, so it is a liquid / low-Mach-number approximation and not a choked-gas relief formula."

**Independent verification:**
- The orifice equation $\dot m = C_d A \sqrt{2\rho\Delta P}$ derives from Bernoulli/incompressible flow through an orifice. It is invalid for choked (compressible) gas discharge, where mass flux depends on the pressure ratio and specific heat ratio, not simply $\sqrt{\Delta P}$. Stating the incompressible-discharge assumption and excluding choked-gas use is technically correct and load-bearing. ✓
- **Classification:** Missing load-bearing assumption. Corrected correctly.

**Variables:** $C_d$ discharge coefficient (dimensionless), $A$ hole area (m²), $\rho$ fluid density (kg/m³), $\Delta P$ pressure difference (Pa). The product $A\sqrt{2\rho\Delta P}$ has units m²·√((kg/m³)·Pa) = m²·√(kg/(m·s²)) = kg/s. ✓ Dimensionally consistent.

**Additional qualifications warranted:** The page does not quantify the Mach-number threshold at which the incompressible approximation breaks down (~Ma > 0.3 is the usual rule of thumb). For a student resource, the explicit "not a choked-gas relief formula" warning is the safety-critical qualification; a Mach threshold would be a useful but optional addition. Not a defect.

**Verdict: Correction is scientifically correct and properly supported.** `PASS`.

---

## D. EN-04 — Claim marker corrections (FLD-EN-04)

**Defect reported:** CLM-EN00016 (IRENA bioenergy generation statistics, target FLD-EN-03) cited 5 times for PCM statements in §C/§D/§F/§G.

**Independent verification of the wrong claim:**
- CLM-EN00016 (from `registry/claims_EN.jsonl`): target = FLD-EN-03; statement = "IRENA reports 2022 bioenergy electricity generation of roughly 607 TWh, split as 429 TWh (70%) solid biofuels, 92 TWh (15%) biogas, 86 TWh (14%) renewable municipal waste"; sources = [SRC-EN0009]. ✓ Confirmed: this is an IRENA bioenergy claim whose registered target is FLD-EN-03, NOT EN-04. Citing it for EN-04 PCM statements was a wrong-target/wrong-topic citation.

**Correction applied (Release 1.4):**
- CLM-EN00016 count in FLD-EN-04.md: **0** (removed). ✓
- CLM-EN00024 count: **6** (4 in body + 2 in footer claim list). ✓

**Verification of the replacement claim CLM-EN00024:**
- From `registry/claims_EN.jsonl`: target = FLD-EN-04; statement = "Eutectic salt phase-change materials are investigated as low-cost TES media, but challenges including corrosion, phase segregation and cycling stability remain active research topics"; sources = [SRC-EN0016]. ✓ Confirmed: target is FLD-EN-04 (correct field), topic is salt-PCM/eutectic salt PCM challenges.

**Context of CLM-EN00024 usage in corrected EN-04:**
1. "Salt eutectics are examined as low-cost PCM candidates [CLM-EN00024]." — matches (salt eutectic PCM candidates ↔ salt-PCM).
2. "salt-eutectic PCMs remain under review [CLM-EN00024]." — matches.
3. "(for salt PCMs) the challenges noted in the 2024 review [CLM-EN00024]." — direct match to "salt-PCM challenges."
4. "cycling stability for PCMs [CLM-EN00024]." — matches (cycling stability is a salt-PCM challenge).
5-6. Footer: "Claim IDs used: … CLM-EN00024 … (CLM-EN00024 characterises salt-PCM challenges at medium confidence.)" — consistent.

**Assessment:** The replacement claim CLM-EN00024 actually supports the PCM/salt-eutectic statements (correct target field, correct topic, verified statement). No statement is left without appropriate evidence; the revised markers introduce no new mismatch. ✓

**Minor count imprecision:** The Iteration 8 report states "removed (×3) or replaced with CLM-EN00024 (×2)" (total 5). The corrected document shows 6 CLM-EN00024 occurrences (4 body + 2 footer). The footer naturally enumerates all claim IDs used, so the discrepancy is a count-reporting imprecision, not a correctness defect. The substance (CLM-EN00016 removed; CLM-EN00024 used for PCM statements) is correct.

**Verdict: Correction is scientifically correct and properly supported; the replacement claim genuinely supports the statements.** `PASS`.

---

## E. Other substantive changes

| Change | Page(s) | Classification | Verified? | Assessment |
|---|---|---|---|---|
| Stale superseded-gap sentence aligned | BI-04 §G | Evidence/provenance correction | Yes (old sentence absent; "commercial deployment" + CLM-BI00089 present) | Correct — narrows gap claim to its actual scope |
| Stale superseded-gap sentence aligned | BI-05 §G | Evidence/provenance correction | Yes ("no universal value" + "formulation-specific" present) | Correct |
| Stale NO_CITABLE_DATA_FOUND note aligned | MA-07 | Evidence/provenance correction | Yes ("now evidenced" present) | Correct |
| Stale NO_CITABLE_DATA_FOUND cells aligned | PI-03 §C/§D/xref | Evidence/provenance correction | Yes (CLM-PI00146/147 present; NO_CITABLE_DATA_FOUND count 0) | Correct |
| Stale NO_CITABLE_DATA_FOUND cells aligned | EN-09 §C/§I | Evidence/provenance correction | Yes (DES data present, count 4) | Correct (green-solvent gap note updated) |
| Claim-ID footer completed | BI-06 | Provenance correction | Yes (CLM-BI00187–00192 all present) | Correct |
| Stray `/1` removed | TF-06 §B.2 | Typographic | Yes | Cosmetic, no scientific impact |
| Dropped parenthesis + duplicated word fixed | EN-04 §B.2/§B.3 | Typographic | Yes | Cosmetic, no scientific impact |
| Missing spaces restored | SE-03, EN-01, EN-03 | Typographic | Yes | Cosmetic, no scientific impact |

**Deliberately NOT changed (documented):**
- RE-06 Smith's equation: remains prose-described; no equation invented (consistent with the "do not invent equations" mandate). Educational incompleteness only. `DOCUMENTED`.
- RE-02 plain-text equations: mathematically correct; presentation inconsistency only. `DOCUMENTED`.
- PS-domain citation style (claims only, no inline SRC): traceability intact via claim registry. `DOCUMENTED` (I8-09).
- PI Mermaid schematics: render as code text. `DOCUMENTED` (I8-13).

**Conclusion:** All four primary scientific corrections (SHAP, Hawkins, orifice, EN-04 markers) are verified correct and well-supported. The stale-gap and typographic corrections are evidence/provenance and cosmetic improvements, correctly applied. No correction upgrades evidence status or confidence. No equation was invented. **`PASS_WITH_QUALIFICATIONS`** (qualification: EN-04 replacement count slightly under-reported in the narrative; the substance is correct).
