# 08 — Validation and source-verification record

## Corpus-wide checks executed (reproducible from repo files)

| Check | Result |
|---|---|
| Frontmatter claim/source counts vs distinct IDs in doc (67 fields) | 66/67 exact; FLD-EN-04 claim_count 7 vs 6 |
| Dangling CLM references in field docs | 0 |
| Orphan claims (in claims.json, never cited) | 12 (10× BI, 1× EN, 1× PS) |
| Topics distinct / duplicated across Data files | 248 distinct; 248 duplicate occurrences, 0 content diffs |
| Topics without questions; questions→unknown topic | 0; 0 |
| Question IDs distinct | 406/406 |
| Methods vocab: definition ≥10w / educational / scope-phrase | 39/56 · 34/56 · 16 enumerated (EDU-C1) |
| Technologies educational | 14/14 |
| Processes / applications with definition or sources | 0/10 · 0/9 |
| Edu layer promoted/fragment field completeness | fragments: core_definition & operating_principle empty 16/16 |
| Faculty publication counts vs publications.json | 0 mismatches (101) |
| Faculty primary links: rationale DIRECT_PRIMARY labelled | 168/168 "publication-title match" all DIRECT_PRIMARY; High 139 |
| Faculty empty primary_fields | 20 IDs listed in register (FAC-C1) |
| Claims tally | 1,001 total; source-less 15 (all gap records) |
| Registry sources | 516; DOI/URL present all; year missing 7 |
| field_status.json vs md frontmatter | 0 mismatches; 63 COMPLETE / 4 PARTIAL |
| Trends quantitative_claim | false ×22 (correct restraint) |

## Spot verifications (scientific plausibility + internal consistency)

- **EN-02 hydrogen:** DOE onboard targets 5.5/6.5 wt%, −40/85 °C delivery (CLM-EN00062) and MgH₂ 7.6 wt% theoretical (CLM-EN00064) consistent with cited DOE/IRENA registry records; scenario framing ("most optimistic", "illustrative") preserved in claim text. **Pass.**
- **RE-03 photocatalysis:** Fujishima–Honda ~415 nm ≈ 3.0 eV TiO₂ edge (CLM-RE00016) correct for rutile; plasma electron-temperature range and Au/CeO₂ RWGS-above-equilibrium statement (CLM-RE00027) explicitly condition-dependent in text. **Pass (sampled).**
- **BI-06 bioprinting:** pore/viability figures scoped to tested porosities/shapes and stated as study results, not universal optima (CLM-BI00187–189). **Pass.**
- **PI-08 bulk chemicals:** Haber–Bosch spread and 1995 snapshot retained as contradiction/dated record (ISS-0002 unresolved, correctly open); cement denominator juxtaposition **fails clarity** → DEN-C1. **Values pass; presentation flagged.**
- **SE-05 membranes:** solution–diffusion presented as debated model (CLM-SE00045 UNCERTAIN/MEDIUM; ISS-0006 UNRESOLVED), RO energy/capacity attributed to reviews (CLM-SE00040). **Pass (sampled).**
- **Guides:** WE-1 arithmetic independently recomputed — Q=480 kW both sides, ΔT_lm=34.8 K, A=27.6 m² all correct; co-current cross and log-vs-arithmetic contrasts correct. C-1 fidelity ladder + LBM category warning scientifically sound. **Pass.**
- **Vocab educational payloads** (CFD/CFD-DEM/DEM/XRD/rheometry/pinch): operating principles, limitations, prerequisites all substantive and correct at textbook level. **Pass.**

## Not verified (boundaries restated)

No source full texts were retrieved (unauthorized/out of scope); registry metadata (DOI/URL/tier/verification string) taken as recorded. Remaining field-doc prose (63/67 not read in full) was checked structurally, not scientifically sentence-by-sentence. Question OPEN/PARTLY statuses not re-adjudicated. Live-site rendering not exercised. Prior-iteration outputs reused only after re-checking current counts above.
