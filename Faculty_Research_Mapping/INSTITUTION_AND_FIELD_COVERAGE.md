# Institution and Field Coverage — Phase 2

**Date:** 2026-12-12 · **Source:** `Data/faculty/institution_coverage.json`, `field_coverage.json`, `cross_institution_comparison.json`

All counts below describe **the 101-professor parent evidence set and its 219 publication records**. They are descriptive coverage facts. They are not rankings of professors, universities or fields, and they are not measures of global scientific importance.

## 1. Institution-level coverage

| Institution | Faculty | Publication records in parent set | Primary field links | Secondary field links |
|---|---:|---:|---:|---:|
| UT | 42 | 79 | 70 | 100 |
| SUT | 31 | 55 | 39 | 39 |
| AUT | 28 | 85 | 59 | 57 |

Mean publication records per professor: UT 1.88, SUT 1.77, AUT 3.04. These figures describe **record availability in the parent dataset only**; they are not productivity, quality or supervision measures.

## 2. Most frequent primary fields (descriptive)

- **UT:** AI-Driven Chemical Engineering (6), Hydrogen Technologies (6), Membrane Separations (4), Reservoir Engineering and Porous Media Flow (3), Optimization and Multi-Agent Systems (3), Renewable Energy and Bioenergy (3).
- **SUT:** Functional Materials and Hydrogels (3), Porous and Framework Materials (3), Reservoir Engineering and Porous Media Flow (3), Enhanced Oil Recovery (2), Hydrogen Technologies (2), Heterogeneous Catalysis (2).
- **AUT:** Membrane Separations (8), Optimization and Multi-Agent Systems (5), Adsorption and Swing Processes (4), Water and Wastewater Engineering (4), Molecular and Multiscale Simulation Engineering (4), Hydrogen Technologies (4).

## 3. Cross-institution patterns

Definitions were reconciled in Phase 3 (`Scripts/reconcile_phase3_coverage.py`): *represented* means ≥1 faculty-field link of any tier; a stricter PRIMARY+SECONDARY view excludes declared-only OCCASIONAL links.

- **Any-valid-tier basis:** 63/67 fields represented — **33** at all three universities, **21** at two, **9** at one; **4** have no link of any tier: Materials Informatics (`FLD-EM-05`), Heavy Oil and Residue Upgrading (`FLD-PI-06`), Catalyst Materials/Deactivation (`FLD-RE-07`), Mechanical Separations/Filtration/Drying (`FLD-SE-07`).
- **PRIMARY+SECONDARY basis:** 60/67 represented — **24** at all three, **25** at two, **11** at one; 7 unrepresented: the four above plus Fermentation and Enzyme Technology (`FLD-BI-02`), Bioseparations (`FLD-BI-03`) and Food Engineering (`FLD-BI-07`), which have OCCASIONAL-only mappings.

These are **coverage facts about this dataset**, not evidence that the fields are scientifically unimportant or absent from the universities. Several are strongly represented in the global Phase 1 knowledge base.

## 4. Shared research topics

Because topic IDs were not attached to individual parent publications, cross-institution sharing is reported at **field level** as the authoritative common unit: a field present at all three universities is a shared research area, and fields in one or two institutions are described as such. Method and technology tags (`MTH-`, `TEC-`, `APP-`) are stored per professor and can be queried for finer cross-institution patterns without inventing topic assignments.

## 5. Query support

The published JSON answers the following directly:

- Which professors work on a taxonomy field → filter `faculty_field_links.json` by `field_id` and `tier`.
- Which fields are represented at UT/SUT/AUT → `institution_coverage.json[university].fields`.
- Which fields are shared across institutions → `cross_institution_comparison.json`.
- Which fields have little/no representation → `field_coverage.json` and `fields_no_mapped_faculty`.
- Which methods/technologies connect fields → `faculty.json[].methods` and `technologies`, then join on faculty-field links.

## 6. Interpretation rules

- Number of mapped professors ≠ field importance.
- Absence of mapped professors ≠ scientific unimportance.
- Publication record count ≠ research quality or productivity.
- Evidence strength and confidence are reported per link; they are never collapsed into a single composite score.
