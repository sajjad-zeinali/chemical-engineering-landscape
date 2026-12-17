# 06 — Global Research Trend Signal Audit (all 22 signals)

**Scope:** every record in `Data/trends/trend_signals.json` (22/22 examined).
**Method:** each signal's assessment, dimension, maturity label, field links and cited sources were resolved against `Data/registry/sources.json`; external verification of nine specific source/claim pairs via CrossRef and publisher pages (exact URLs and access date 2026-12-12 recorded in `_evidence/trend_check.json`).
**Constraints honoured:** no publication-growth rates, market shares, popularity rankings or inferred quantitative statistics were generated. All 22 signals remain `QUALITATIVE_SYNTHESIS` with `quantitative_claim: false` — this audit confirms no hidden quantitative claim.

## 1. Classification summary

| Classification | Count |
|---|---:|
| `SUPPORTED` | 5 |
| `SUPPORTED_WITH_QUALIFICATIONS` | 12 |
| `WEAKLY_SUPPORTED` | 4 |
| `UNSUPPORTED` | 1 |
| `CONTRADICTED` | 0 |
| `UNVERIFIABLE` | 0 |

**Overall: `PASS_WITH_QUALIFICATIONS`.** No signal is actively contradicted by its sources, and all 59 cited source IDs resolve. The defects are mis-citation, off-topic sources, stale sources presented as "recent", and maturity labels asserted without deployment evidence. These are real defects — one is a category-A mis-citation — but they do not amount to fabricated trends.

## 2. Signal-by-signal findings

| ID | Title (short) | Maturity | Class | Finding and proposed action |
|---|---|---|---|---|
| `TRD-0001` | Electrochemical and multiphase transport coupling | emerging | `WEAKLY_SUPPORTED` | Multiphase/boiling sources are on topic but dated 2010 and 2020; "recent" and "emerging" are overstated, and "electrochemical" in the title is unsupported by any cited source. **Action:** retitle to multiphase transport coupling; drop "recent" or add a genuinely recent source. |
| `TRD-0002` | Yield-stress and complex-fluid rheology | established research | `SUPPORTED` | Three recent, topically matched sources directly support renewed attention without growth or deployment claims. **Action:** retain. |
| `TRD-0003` | Process intensification and microreactor design | pilot/laboratory | `SUPPORTED_WITH_QUALIFICATIONS` | Four recent on-topic reviews support the assessment; pilot maturity is inferred from reviews, not demonstrated by cited pilot data. **Action:** retain with explicit "maturity inferred from review language". |
| `TRD-0004` | Non-conventional reaction activation | emerging | `SUPPORTED` | Two 2025 high-tier sources document the mechanistic debates directly. **Action:** retain. |
| `TRD-0005` | Low-energy CO₂ capture and swing cycles | pilot/demonstration | `SUPPORTED_WITH_QUALIFICATIONS` | Amine review and DOE engineering study support capture/pilot framing, but the cited MOF review concerns hydrocarbon separations, not CO₂ capture. **Action:** replace or qualify the MOF citation. |
| `TRD-0006` | Membrane fouling and solution-diffusion debate | established research | `SUPPORTED` | Two 2024 on-topic sources support an unresolved-debate signal without asserting consensus. **Action:** retain. |
| `TRD-0007` | Continuous crystallization for pharmaceuticals | laboratory/pilot | `WEAKLY_SUPPORTED` | Only the 2023 crystallization review is on topic; the cited FDA liposome/AF4 standard is unrelated. **Action:** remove mis-citation; add a continuous-crystallisation pilot source or downgrade to laboratory. |
| `TRD-0008` | Digital twins and AI-assisted process design | emerging | `SUPPORTED_WITH_QUALIFICATIONS` | Five recent on-topic sources; deployment statements already attributed to reviews and `INDUSTRY_CLAIMED` vendor documentation. **Action:** retain; keep vendor label. |
| `TRD-0009` | Inherently safer design and relief sizing | established practice | `UNSUPPORTED` | **Both cited sources are off-topic**: a 2016 debottlenecking paper and a 2019 compartmental-modelling review (CrossRef-confirmed). The CCPS relief guidance, its scope paper, the inherently-safer-design handbook and the STPA book that the assessment actually describes are all present in the registry but were not cited. **Action (category A):** cite `SRC-PS0055`, `SRC-PS0056`, `SRC-PS0026`, `SRC-PS0010`, `SRC-PS0013` (registry IDs) after verifying them; do not retain the current source pair as support. |
| `TRD-0010` | Fiber-reinforced and compatibilized polymer systems | commercial with active research | `SUPPORTED_WITH_QUALIFICATIONS` | Four recent on-topic reviews support active research; "commercial" is inferred from review scope, not deployment data. **Action:** qualify commercial component. |
| `TRD-0011` | Formulation and functional inks/coatings | laboratory/commercial mix | `SUPPORTED_WITH_QUALIFICATIONS` | Applied formulation studies support active science; "commercial" is contextual inference; cost/tonnage/TRL explicitly unavailable. **Action:** qualify. |
| `TRD-0012` | Biopharmaceutical downstream processing | laboratory/pilot | `SUPPORTED_WITH_QUALIFICATIONS` | On-topic recent sources; preprint and standards-scope qualifications preserved; no commercial throughput asserted. **Action:** retain. |
| `TRD-0013` | Organ-on-chip and non-animal safety testing | emerging | `SUPPORTED_WITH_QUALIFICATIONS` | FDA guidance/slides and a 2026 systematic review support a directional claim; replacement of animal testing explicitly left open. **Action:** retain. |
| `TRD-0014` | Risk-based food-safety systems | established practice | `SUPPORTED` | Official Codex and FAO instruments directly document risk-based control/HACCP. **Action:** retain. |
| `TRD-0015` | Hydrogen and electrochemical energy conversion | commercial/pilot mix | `WEAKLY_SUPPORTED` | Cited sources document hydrogen safety, lab-scale storage and a CCS outlook — not commercial/pilot deployment. "Electrochemical" in the title is unsupported. **Action:** retitle to hydrogen technologies; downgrade maturity to research/laboratory or add deployment sources. |
| `TRD-0016` | Circular economy for plastics and e-waste | emerging | `WEAKLY_SUPPORTED` | A cited 2020 IRENA green-hydrogen press release is off-topic (registered URL now 404); the "waste-to-energy percentages disagree" sub-claim has no source. **Action:** replace with the UNEP sources already in the registry; add a source for the disagreement or delete the sub-claim. |
| `TRD-0017` | Air-quality monitoring and thermal storage | established/emerging mix | `SUPPORTED_WITH_QUALIFICATIONS` | A mature US CEM regulation plus a 2026 CSP-thermal-storage review support the mixed reading; jurisdiction limit correctly noted. **Action:** retain. |
| `TRD-0018` | Residue upgrading and unconventional resources | commercial with research | `SUPPORTED_WITH_QUALIFICATIONS` | On-topic reviews, but "commercial" rests solely on a Honeywell UOP vendor page labelled `INDUSTRY_CLAIMED`. **Action:** retain the label; do not present commercial status as independently verified. |
| `TRD-0019` | Mineral processing and critical-metal separations | established research | `SUPPORTED_WITH_QUALIFICATIONS` | Two 2026 reviews plus a 2014 foundational review; "recent" slightly overstated, "established research" defensible. **Action:** separate foundational from recent stratum in wording. |
| `TRD-0020` | Physics-informed learning and autonomous experimentation | emerging | `SUPPORTED_WITH_QUALIFICATIONS` | Recent autonomous-lab/digital-twin sources plus the 2019 foundational PINN paper support the direction; "emerging" describes ongoing method development, not deployment. **Action:** retain. |
| `TRD-0021` | Data-driven materials discovery | emerging | `SUPPORTED` | Two recent high-quality sources document infrastructure and the model-to-reality gap; no count-based claim. **Action:** retain. |
| `TRD-0022` | Microfluidics and lab-on-chip integration | laboratory/pilot | `SUPPORTED_WITH_QUALIFICATIONS` | Platform use supported by reviews, but "recent" includes a 2014 landmark source and "pilot" has no pilot-stage evidence. **Action:** qualify both. |

## 3. Cross-cutting findings

1. **Mis-citation is real** in `TRD-0009` (category A), `TRD-0016`, `TRD-0007` and `TRD-0015`. In each case a source in the registry would support the assessment, but the cited one does not.
2. **Commercial/established maturity on review-or-vendor-only evidence:** `TRD-0010`, `TRD-0011`, `TRD-0015`, `TRD-0018`, `TRD-0009`. The correct distinctions are:
   - emerging/established **research**: `TRD-0002`, `TRD-0004`, `TRD-0006`, `TRD-0019`, `TRD-0020`, `TRD-0021`
   - laboratory/pilot: `TRD-0003`, `TRD-0007`, `TRD-0012`, `TRD-0022`
   - pilot/demonstration: `TRD-0005`
   - established **practice** (standards/regulation): `TRD-0014`, and partially `TRD-0017`, `TRD-0009` (but the latter is unsupported as cited)
   - commercial: only where explicitly attributed to vendor or review language (`TRD-0010`, `TRD-0011`, `TRD-0018`) — none has independently audited deployment data.
3. **Stale sources in "recent" claims:** `TRD-0001` (2010, 2020), `TRD-0019` (2014), `TRD-0020` (2019 foundational — acceptable if labelled foundational), `TRD-0022` (2014), `TRD-0009` (2016, 2019, all sources pre-2020).
4. **Global vs regional:** signals based on regulation (`TRD-0014`, `TRD-0017`) are explicitly jurisdiction-specific; trend signals claiming global scope are qualitative and do not assert rates — appropriate.
5. **No counterevidence contradictions** were found between cited sources. The absence of a contradiction is not evidence of correctness; it is reported as observed.

## 4. Disposition

| Finding | Category | Action |
|---|---|---|
| `TRD-0009` mis-cited sources | A | Replace cited source IDs; preserve original record in correction package |
| `TRD-0016` off-topic + uncited sub-claim | A | Replace citation; source or remove sub-claim |
| `TRD-0007`, `TRD-0015` off-topic citations | A/B | Replace or qualify |
| `TRD-0001`, `TRD-0022`, `TRD-0019` stale "recent" | B | Retitle or separate foundational/recent strata |
| `TRD-0003`, `TRD-0005`, `TRD-0010`, `TRD-0011`, `TRD-0018`, `TRD-0020` maturity inference | B | Add explicit "inferred from review language / vendor claim" notes |
| 5 `SUPPORTED` signals | — | Retain unchanged |
