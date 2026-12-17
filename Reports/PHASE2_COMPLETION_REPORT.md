# Phase 2 Completion Report — Faculty Research Mapping & Global Research Trends

**Date:** 2026-12-12 · **Scope:** Phase 2 only. Phase 3 and website development not started.  
**Taxonomy:** v1.0 frozen (9 domains / 67 fields / 301 subfields). Vocabulary v1.1.

## 1. Work completed

Phase 2 connected the completed Phase 1 taxonomy to the 101-professor parent dataset and produced a separate, qualitatively grounded analysis of global research directions. The two outputs are analytically distinct: faculty mapping answers *what these professors research according to the available evidence*; trend analysis answers *what international evidence indicates is developing*. Neither is a ranking or a recommendation.

## 2. Professors processed and reconciled

**101 canonical faculty records** were extracted read-only and reconciled: UT 42, SUT 31, AUT 28 (including watch-list record `W-AUT-016`). Supporting counts matched the authoritative plan exactly: 219 publications, 234 publication links (219 Primary + 15 Co-author), 1,060 claim-to-source rows resolving to 176 distinct sources, 104 metadata rows resolving to 101 faculty IDs (UT-014, SUT-003, AUT-024 production rows canonical), and 218 profile sources. No duplicate pilot/production record was counted as an additional professor.

Mapping outcomes: **98 professors MAPPED** (primary or secondary field links), **3 LIMITED** (declared/occasional only), **0 UNRESOLVED**. Four professors have `NO_PUBLICATION_RECORD` in the parent dataset and were not assigned a default field.

## 3. Mapping coverage

- **488 faculty-field links:** 168 PRIMARY, 196 SECONDARY, 124 OCCASIONAL, 0 UNVERIFIED.
- All 168 PRIMARY links have ≥1 publication-backed evidence record and a canonical source reference; no unsupported primary assignment exists.
- **63 of 67 fields** have at least one mapped professor; **49 fields** have at least one primary-level professor.
- Confidence: 139 High, 225 Medium, 124 Low. Evidence strength is stored per link; no composite score was created.
- Methods, technologies and applications are attached from vocabulary 1.1 using controlled aliases; using a method does not reclassify a professor into an emerging-method field.

## 4. Institution-level findings

| Institution | Faculty | Publication records | Primary links | Secondary links | Mean records/professor |
|---|---:|---:|---:|---:|---:|
| UT | 42 | 79 | 70 | 100 | 1.88 |
| SUT | 31 | 55 | 39 | 39 | 1.77 |
| AUT | 28 | 85 | 59 | 57 | 3.04 |

These are **coverage facts about the parent dataset**, not productivity, quality or supervision measures. Descriptive primary-field concentrations are: UT — AI-driven ChE, hydrogen, membrane separations; SUT — functional materials/hydrogels, porous frameworks, reservoir engineering; AUT — membrane separations, optimisation/multi-agent systems, adsorption and water treatment.

## 5. Field-level representation and cross-institution patterns

**Coverage definitions (reconciled in Phase 3; see `Scripts/reconcile_phase3_coverage.py`):** a field is *represented* when it has at least one faculty-field link of any tier; PRIMARY+SECONDARY-only is a stricter view that excludes declared-only OCCASIONAL links.

- **Any-valid-tier basis:** 63/67 fields represented; 33 at all three universities, 21 at two, 9 at one; **4 fields with no link of any tier** — `FLD-EM-05`, `FLD-PI-06`, `FLD-RE-07`, `FLD-SE-07`.
- **PRIMARY+SECONDARY basis:** 60/67 represented; 24 at all three, 25 at two, 11 at one; 7 unrepresented — the four above plus `FLD-BI-02`, `FLD-BI-03`, `FLD-BI-07`, which have OCCASIONAL-only mappings.
- The earlier report combined the "63 represented" figure with the stricter "7 unrepresented" figure without stating the different bases. Both were correct on their own definitions; no mapping record was changed to make them agree.
- Fields present at all three institutions are a legitimate "shared research area" signal; finer topic-level sharing is not asserted because topic IDs were not attached to parent publications.

Absence of mapped professors is not evidence that a field is scientifically unimportant, and the number of professors is not a measure of global field importance.

## 6. Global research trends and supporting evidence

`Data/trends/trend_signals.json` contains **22 qualitative signals** across all 9 domains and 5 dimensions (scientific activity, technological development, industrial relevance, unresolved challenge, enabling method). Each signal has a maturity label, registered source IDs and a limitation statement.

Principal directions:

- **Data-enabled chemical engineering** — AI-assisted process design, digital twins, data-driven monitoring, autonomous laboratories, physics-informed learning, materials informatics. Open problems: extrapolation, trust, independent benchmarking [TRD-0008, TRD-0020, TRD-0021].
- **Decarbonisation and resource recovery** — CO₂ capture, hydrogen, solid-sorbent cycles, chemical recycling, e-waste; maturity ranges from commercial to engineering-study and laboratory [TRD-0005, TRD-0015, TRD-0016].
- **Intensification and advanced contacting** — microreactors, reverse-flow reactors, suspension/complex-fluid rheology [TRD-0001, TRD-0002, TRD-0003].
- **Materials by design** — composites, MOFs/frameworks, 2D materials, hydrogels, functional inks/coatings [TRD-0010, TRD-0011, TRD-0021].
- **Biological/medical convergence** — mAb purification, liposome standards, organ-on-chip, microphysiological/digital-twin integration [TRD-0012, TRD-0013, TRD-0022].
- **Heavy industry and critical resources** — residue upgrading, hydrates, flotation, REE separation; nuclear fuel-cycle chemistry remains a Q2 cross-reference [TRD-0018, TRD-0019].

Established areas are separated from emerging ones, and media/industry interest is not treated as proof of scientific maturity. Full narrative: `Research_Trends/TREND_SYNTHESIS.md`.

## 7. Quantitative analyses and limitations

Only **descriptive counts** inside the parent evidence set are reported: entity counts, per institution faculty/publication/link counts, link-tier distribution, field representation counts, and signal counts by domain/dimension. No global growth rates, publication shares, popularity rankings, funding totals, market sizes or composite indices were computed.

Reasons: the curated 516-source registry was built for conceptual coverage, not as a representative bibliometric sample; the 219-publication faculty dataset covers three universities and is not representative of global Chemical Engineering; 123 of 219 publications lack DOIs. Every count has a stated denominator and source.

## 8. Remaining evidence gaps

- 4 professors with no publication record; 3 LIMITED mappings; 124 OCCASIONAL and 84 `INFERRED` links.
- 123 publications with `DOI_NOT_AVAILABLE`; official URLs retained, no DOI invented.
- 4 fields with no mapping of any tier; 3 further fields with OCCASIONAL-only mappings (coverage facts, not importance).
- Trend claims are review/agency/vendor annotated; plant-scale datasets, independent TRLs and verified deployment counts are absent for several directions.
- Contradictions preserved: waste-to-energy denominators, Haber–Bosch conditions, asphaltene models, scale-up exponents, solution–diffusion debate.
- All parent profile file paths are stale (`<project-root>/Desktop\...`); preserved verbatim for later re-resolution, never blindly copied.

## 9. Validation results

`Scripts/validate_phase2.py`: **0 errors, 0 warnings**. Checks passed: 101 unique faculty IDs and university distribution; 219 publications; 234 links with correct association types; 1,060 evidence rows; 176 sources; 218 profile sources; all field and publication references resolve; no duplicate faculty-field pairs; no blacklisted personalization terms; parent workbook SHA-256 checksums unchanged. An initial blacklist flag was traced to inherited text "no supervision capacity claimed" and resolved by making the scanner negation-aware, not by deleting provenance. Second-pass review found and corrected one systematic short-alias matching defect before finalization.

## 10. Files created or modified

**Derived data (`Data/derived/`):** `faculty_identity.json`, `research_profiles.json`, `publications.json`, `publication_links.json`, `evidence_links.json`, `evidence_sources_parent.json`, `profile_metadata.json`, `profile_source_register.json`, `run_manifest.json`.

**Published data (`Data/`):** `faculty/faculty.json`, `faculty/faculty_field_links.json`, `faculty/institution_coverage.json`, `faculty/field_coverage.json`, `faculty/cross_institution_comparison.json`, `faculty/mapping_summary.json`; `publications/publications.json`, `publications/publication_links.json`; `registry/source_crosswalk.json`; `trends/trend_signals.json`, `trends/trend_register.json`.

**Mapping (`Faculty_Research_Mapping/`):** `FACULTY_MAPPING_RATIONALE.md`, `INSTITUTION_AND_FIELD_COVERAGE.md`.

**Trends (`Research_Trends/`):** `TREND_SYNTHESIS.md`.

**Reports (`Reports/`):** `FACULTY_QC_REPORT.md`, `PHASE2_EVIDENCE_AND_UNCERTAINTY.md`, `PHASE2_VALIDATION_REPORT.md`, `PHASE2_RESEARCH_LOG.md`, `PHASE2_COMPLETION_REPORT.md`.

**Scripts (`Scripts/`):** `build_phase2_derived.py`, `build_phase2_mapping.py`, `build_phase2_trends.py`, `validate_phase2.py`.

No Phase 1 taxonomy file, source registry, claim registry or field document was modified.

## 11. Parent project

The parent professor project at `<parent-project>` was **not modified**. All parent workbooks were opened read-only; input checksums in `Data/derived/run_manifest.json` were re-verified at validation time and matched. No professor profile, score, relevance label or shortlist was edited or copied into the new project.

## 12. Recommendation for Phase 3

Phase 2 is complete within its stated scope. Phase 3 may begin with: (a) integrated referential validation across Phase 1 and Phase 2 datasets; (b) resolution of the preserved contradictions and a documented gap register; (c) cross-linking fields ↔ topics ↔ methods ↔ technologies ↔ faculty ↔ publications; and (d) authority-hierarchy declaration and data freeze.

**Phase 3 has not been started.** No professor ranking, personalized recommendation, MSc selection, faculty contact, website or portfolio work was performed.
