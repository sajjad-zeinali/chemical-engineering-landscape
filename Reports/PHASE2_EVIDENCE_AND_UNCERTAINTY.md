# Phase 2 — Evidence and Uncertainty Report

**Date:** 2026-12-12 · **Scope:** faculty mapping and global trend analysis

## 1. Evidence classes used

Faculty-field links carry `evidence_strength`, `confidence`, `evidence[]` and `source_ids[]`. Trend signals carry a dimension label, a maturity label, `source_ids[]` and an explicit limitation statement. No single composite score is produced.

| Evidence strength | Links | Interpretation |
|---|---:|---|
| `DIRECT_PRIMARY` | 168 | Publication-title match with canonical source reference |
| `CORROBORATED_SECONDARY` | 119 | Declared area plus claim-level/source corroboration |
| `SINGLE_SECONDARY` | 77 | One credible publication or confirmed source |
| `INFERRED` | 84 | Declared area or co-author signal without direct publication evidence |
| `INSUFFICIENT` | 40 | Declared-only, limited or uncertain |

Confidence: 139 High / 225 Medium / 124 Low. Low confidence means the *mapping* evidence is weak; it is not a judgement on a professor's research quality.

## 2. Faculty evidence gaps

- **4 professors have `NO_PUBLICATION_RECORD`:** UT-035, SUT-001, SUT-007, SUT-012. They were classified from declared areas only, with `OCCASIONAL` or `SECONDARY` tiers, never by department.
- **123 of 219 publications have `DOI_NOT_AVAILABLE`.** Official profile URLs are retained as the evidence link; Crossref enrichment was not attempted without a verified title/journal/year match, and no DOI was invented.
- **Co-author links (15): used only for collaboration context**, never as proof of primary research ownership.
- **Profile metadata deduplication:** UT-014, SUT-003 and AUT-024 each had a pilot and a production row; the production row is canonical and the pilot path retained as a superseded alias.
- **Stale file paths:** all parent profile paths pointed to an old `<project-root>/Desktop\...` location. They are preserved verbatim as `profile_paths_source`; no file was copied from an unverified path, and IDs were preserved for future re-resolution.
- **Homonym/affiliation:** no unresolved identity flag remained in the metadata `Scholar Identity Status`. Parent identity checks were accepted rather than re-decided by guessing.

## 3. Trend evidence limits

- The 22 trend signals are **qualitative syntheses** anchored to registered Phase 1 sources. They explicitly set `quantitative_claim: false`.
- No global publication growth, field share, popularity ranking, market size or funding total is reported. The curated 516-source registry and the 219-publication faculty set are non-representative samples; calculations from them would be misleading.
- Maturity labels describe what the cited sources document (commercial, pilot/demonstration, laboratory, emerging). They are not TRL assignments invented by the analyst.
- Vendor and industry claims are labelled `INDUSTRY_CLAIMED`; preprints are qualified; contradictory figures (waste-to-energy rates, Haber–Bosch conditions, asphaltene structural models, mixing scale-up exponents, solution–diffusion model) are preserved with both sources.
- Trend source coverage is strongest for 2019–2026 open-access reviews and original papers, with older foundational work retained on merit. Geographical coverage is not globally representative.

## 4. Fields with weak or no mapping in this evidence set

With explicit definitions (reconciled in Phase 3): **no link of any tier** — `FLD-EM-05`, `FLD-PI-06`, `FLD-RE-07`, `FLD-SE-07`. **OCCASIONAL-only** (declared/weak evidence) — `FLD-BI-02`, `FLD-BI-03`, `FLD-BI-07`. The earlier grouping of seven as "no mapped professor" used a PRIMARY+SECONDARY-only basis; it is corrected here without changing any mapping record. These are statements about the three-university parent evidence set, not about global or local scientific importance. Several are well represented in the Phase 1 global knowledge base.

## 5. Interpretation prohibitions observed

- Number of mapped professors was not used as a measure of field importance.
- Absence of mapped professors was not read as evidence of scientific unimportance.
- Publication counts were not used as quality, productivity or supervision measures.
- No professor, university or field ranking was produced.
- No personal MSc recommendation, shortlist or contact suggestion was created.
- `OCCASIONAL` and `INFERRED` links remain explicitly labelled; nothing was promoted to improve completion statistics.

## 6. Reproducibility

`Data/derived/run_manifest.json` records input paths, SHA-256 checksums, extraction date and count reconciliation. `Scripts/build_phase2_derived.py`, `build_phase2_mapping.py`, `build_phase2_trends.py` and `validate_phase2.py` are idempotent and write only inside this project. The parent project checksums are re-verified at validation time.
