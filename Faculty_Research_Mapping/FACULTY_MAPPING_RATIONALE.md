# Faculty Research Mapping — Rationale and Method

**Phase:** 2 · **Date:** 2026-12-12 · **Taxonomy:** v1.0 (9 domains / 67 fields)

This document explains how the 101 canonical faculty records were connected to the Phase 1 taxonomy. It is a method record, not a ranking and not a recommendation.

## 1. Source boundary

All inputs were read-only from `<parent-project>`. The extraction script `Scripts/build_phase2_derived.py` opened the parent workbooks read-only and wrote only into `Data/derived/`. A SHA-256 manifest of the three input workbooks is stored in `Data/derived/run_manifest.json`; `Scripts/validate_phase2.py` re-checks those hashes and fails if any parent file changed.

Authoritative inputs:

| Parent source | Used for |
|---|---|
| `Faculty_Master_Database.xlsx` → `Faculty Overview` | 101 canonical faculty IDs, university, rank, department, profile links |
| same → `Research Profiles` | Eight evidence dimensions and `Source IDs` per professor |
| same → `Publications` | 219 publication records (title, year, journal, DOI or sentinel, research topic) |
| same → `Publication Links` | 234 faculty–publication pairs: 219 `Primary`, 15 `Co-author faculty (same publication)` |
| same → `Evidence & Sources` | 1,060 claim-to-source rows, resolving to 176 distinct parent source IDs |
| `Professor_Profile_Metadata.xlsx` → `Pilot Profiles` | 104 rows deduplicated to 101 Faculty IDs; production row preferred over pilot for UT-014, SUT-003, AUT-024 |
| `Professor_Profile_Source_Register.xlsx` | 218 `PP-SRC-` profile sources |
| `phase3/02_Research_Area_Taxonomy.md` | Seed vocabulary only; all personalized columns excluded |

All count reconciliation checks passed: 101 / 219 / 234 / 1,060 / 176 / 104→101 / 218.

## 2. Blacklist enforced automatically

The following were never imported: `Preliminary Relevance`, `Priority Tier`, `Overall Score`, `Overall Band`, `P1`–`P8`, `U1`–`U8`, `Initial Shortlist`, framework weights, question bank, parent gap register, supervisor-capacity or admission-probability claims. `Scripts/validate_phase2.py` scans the published JSON for these terms and ignores only explicit negations inherited from parent limitation notes (for example "no supervision capacity claimed").

## 3. Identifier preservation

- Faculty IDs (`UT-###`, `SUT-###`, `AUT-###`, `W-AUT-016`) are unchanged.
- Publication IDs (`PUB-####`) are unchanged.
- Parent evidence source IDs are retained as aliases. Canonical `PSRC-####` IDs live in `Data/registry/source_crosswalk.json` and are deliberately distinct from Phase 1 `SRC-####` IDs, so the two registries cannot collide.
- Taxonomy field IDs are the frozen v1.0 IDs; no field was added, renamed or redefined.

## 4. Assignment logic

Text evidence per professor was assembled from: (a) titles of primary publications; (b) metadata `Core Areas`; (c) `Main Research Areas` and `Research Keywords`; (d) claim text from `Evidence & Sources`; (e) application and method tags. Matching used specific field-bearing phrases with word boundaries, built for all 67 fields (`Scripts/build_phase2_mapping.py`). Department names, course lists and co-authorship never created a primary assignment.

| Tier | Requirement used | Meaning |
|---|---|---|
| `PRIMARY` | ≥2 independent primary-publication title matches for the field, or ≥1 primary-publication match corroborated by a declared/core research area | Supported by publication-backed evidence and coherent declared activity |
| `SECONDARY` | Declared/core area plus publication or claim-level corroboration, but not central to the evidence set | A meaningful distinct research line |
| `OCCASIONAL` | Declared-only, limited evidence, single older signal, or co-author publication only | Incidental or weakly documented activity |
| `UNVERIFIED` | Identity/affiliation conflict, or no citable evidence | Held; no field assigned by default |

Each link stores `tier`, `confidence` (`High`/`Medium`/`Low`), `evidence_strength` (`DIRECT_PRIMARY`, `SINGLE_SECONDARY`, `CORROBORATED_SECONDARY`, `INSUFFICIENT`, `INFERRED`), `evidence[]` (publication IDs), `source_ids[]`, a rationale and any unresolved items. A professor may hold multiple primary fields; multidisciplinary profiles are not compressed into one label.

Confidence describes the *quality of the mapping evidence*, not the quality of the researcher. Four professors have `NO_PUBLICATION_RECORD` in the parent dataset; they were classified only from declared areas with `OCCASIONAL`/`SECONDARY` tiers, never by department.

## 5. Methods, technologies and applications

`MTH-`, `TEC-` and `APP-` IDs were attached from the Phase 1 vocabulary 1.1 only when a canonical term or alias appeared in a professor's method/application tags or declared areas. These are separate dimensions: a professor who *uses* CFD or machine learning is not thereby mapped into `FLD-EM-01`/`FLD-EM-02`. Method development as the object of study is required for those fields.

## 6. Interpretation limits

- The parent publication set contains 219 records, of which 97 faculty have at least one; it is **not** a representative sample of any professor's full output or of global research.
- 123 of 219 publications have `DOI_NOT_AVAILABLE`; official profile URLs are retained as evidence links. No DOI was invented.
- Publication links marked `Co-author faculty (same publication)` were used only to support collaboration statements, never primary ownership.
- Where the parent flagged homonym, dual-affiliation or missing-DOI uncertainty, the original limitation text is preserved in `evidence_limitations_source` and the assignment is downgraded or held.
- Coverage counts in `institution_coverage.json` and `field_coverage.json` describe *this evidence set*. A low count is not evidence that a field is scientifically unimportant, and a high count is not a quality or importance ranking.

## 7. Outputs

`Data/faculty/faculty.json`, `faculty_field_links.json`, `institution_coverage.json`, `field_coverage.json`, `cross_institution_comparison.json`, `mapping_summary.json`; `Data/publications/publications.json`, `publication_links.json`; `Data/registry/source_crosswalk.json`.

## 8. Change control

All scripts are idempotent and write only inside the new project. The parent professor project was not modified, renamed, moved or deleted.
