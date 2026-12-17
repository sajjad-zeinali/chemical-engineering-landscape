# Phase 3 Completion Report — Integrated Research Synthesis, Contradiction Resolution & Data Freeze

**Date:** 2026-12-12 · **Scope:** Phase 3 only. Phase 4 / website development not started.  
**Freeze ID:** `PHASE3-FREEZE-2026-12-12`

## 1. Work completed

Phase 3 integrated the Phase 1 knowledge base (67 fields, 516 sources, 1,000 claims), Phase 1.1 gap closure and Phase 2 outputs (101 faculty profiles, 488 faculty-field links, 219 publications, 22 global trend signals) into a coherent, validated, frozen release. No Phase 1 taxonomy ID, field document, source or claim was rewritten without justification, and no mapping record was altered to improve statistics.

## 2. Discrepancy resolved: field coverage

The Phase 2 report stated both "63/67 fields represented" and "7 fields unrepresented" with 24/25/11 cross-institution overlap. Investigation showed **two different tier bases**, not a data error:

- "63 represented" counted any faculty-field link, including OCCASIONAL.
- "7 unrepresented" and "24/25/11" counted only PRIMARY+SECONDARY links.

Reconciled definitions and values (`Scripts/reconcile_phase3_coverage.py`, `Data/faculty/mapping_summary.json`, `cross_institution_comparison.json`):

| Definition | Value |
|---|---:|
| Total taxonomy fields | 67 |
| ≥1 valid mapping (any tier) | 63 |
| ≥1 PRIMARY mapping | 49 |
| SECONDARY but no PRIMARY | 11 (2 secondary-only, 9 secondary+occasional) |
| OCCASIONAL-only | 3 |
| No valid mapping | 4 |
| PRIMARY+SECONDARY basis | 60 represented / 7 unrepresented |

Any-tier overlap is 33 fields at all three universities, 21 at two, 9 at one; PRIMARY+SECONDARY overlap is 24/25/11. The Phase 2 completion report, evidence report and coverage document were corrected with explicit definitions. The same definitional check was applied to all reports; no other arithmetic discrepancy was found.

## 3. Unresolved issues retained

The consolidated register at `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.md` contains **30 stable issue records**:

- `UNRESOLVED` (6): waste-to-energy denominators, Haber–Bosch conditions, asphaltene structure, maturity proxies, mixing scale-up exponents, solution–diffusion model.
- `OPEN_QUESTION` (2): genuine scientific questions, not missing evidence.
- `ACCEPTED_EXCEPTION` (11): 16 source-less evidence-gap claims, 4 PARTIAL fields, OCCASIONAL/INFERRED mappings, no-publication-record faculty, `DOI_NOT_AVAILABLE`, vendor claims, qualitative-only trends, stale paths, missing ISO/green-solvent data, RE-05 and SE-07/BI-07 gaps.
- `RESOLVED` (7) and `RESOLVED_WITH_PROVENANCE` (3): duplicate sources, claim-marker formatting, malformed PI topic registry, method-vocabulary registration, wrong URL, coverage definition, blacklist false positive, preprint-to-journal provenance.
- `OPEN_FOR_FUTURE_RESOLUTION` (1): stale parent profile paths.

No contradiction was resolved by averaging incompatible values or by selecting the newest source automatically. Both positions are retained where evidence cannot decide.

## 4. Synthesis findings

`Reports/INTEGRATED_RESEARCH_LANDSCAPE.md` connects the three layers:

- Strong knowledge-base coverage across all 67 fields; 63 meet all ten Phase 1 gates. Foundational core (transport, thermodynamics, reaction engineering, separations, process systems, heavy industry) remains fully represented alongside emerging fields.
- Faculty representation is descriptively strongest in `DOM-EN` (35 primary links), `DOM-SE` (28) and `DOM-EM` (29), and comparatively sparse in `DOM-TF` (7) and `DOM-RE` (9) despite their strong global knowledge coverage — a parent-dataset coverage limitation, not a statement of local or global importance.
- 33 fields are shared across all three universities on the any-tier basis; 4 fields have no mapping and 3 have OCCASIONAL-only mappings. These are coverage facts, not opportunities or evidence of scientific unimportance.
- Cross-cutting themes: transport–reaction coupling, computation/data methods, energy and carbon, materials by design, biological systems and health.
- Global signals and local mappings overlap in membranes, hydrogen/electrochemical energy, porous frameworks, AI-driven ChE, molecular simulation and microfluidics. Divergence in autonomous labs, digital twins, circular plastics/e-waste and continuous crystallization is labelled an **interpretation** pending better local publication coverage.
- Four separate dimensions are maintained: knowledge coverage, faculty mapping coverage, trend evidence strength and technology maturity. No composite score combines them.

## 5. Validation results

| Validation | Result |
|---|---|
| `Scripts/validate_phase1.py` | 0 errors, 0 warnings; 67 documents, 516 sources, 1,000 claims |
| `Scripts/validate_phase2.py` | 0 errors, 0 warnings; 101 faculty, 488 links; parent checksums unchanged |
| `Scripts/validate_phase3.py` | 0 errors, 0 warnings; 7 accepted exceptions |

Integrated checks passed: taxonomy/domain references, claim-to-source links, relation endpoints, subfield/topic/question references, all field-document claim/source markers, all faculty-field and publication references, method/technology/application IDs, trend field/domain/source references, duplicate canonical IDs and DOIs, coverage arithmetic across reports and datasets, contradiction-register ID uniqueness, and freeze-manifest checksum reproducibility. Parent workbook SHA-256 values are unchanged from `Data/derived/run_manifest.json`.

**A zero-error structural validator is not presented as proof of scientific completeness.** The PARTIAL fields, accepted exceptions and open contradictions remain authoritative limitations.

## 6. Frozen datasets and deliverables

Freeze manifest: `Data/PHASE3_DATA_FREEZE_MANIFEST.json` — 90 authoritative files with SHA-256 checksums, record counts, versions, validation script checksums, freeze timestamp and known exceptions. 19 reproducibility scripts are checksummed. Excluded from freeze: `Site/`, superseded drafts, staging artifacts and all parent files.

Deliverables created/updated:

- `Reports/INTEGRATED_RESEARCH_LANDSCAPE.md`
- `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.md` and `.json`
- `Reports/INTEGRATED_COVERAGE_ANALYSIS.md`
- `Data/DATA_DICTIONARY.md`
- `Data/EVIDENCE_AUTHORITY_POLICY.md`
- `Data/PHASE3_DATA_FREEZE_MANIFEST.json`
- `Reports/PHASE3_VALIDATION_REPORT.md`
- `Reports/PHASE3_COMPLETION_REPORT.md`
- Reconciled `Data/faculty/mapping_summary.json` and `cross_institution_comparison.json`
- Corrected Phase 2 coverage statements in `Reports/PHASE2_COMPLETION_REPORT.md`, `Reports/PHASE2_EVIDENCE_AND_UNCERTAINTY.md` and `Faculty_Research_Mapping/INSTITUTION_AND_FIELD_COVERAGE.md`
- Scripts: `reconcile_phase3_coverage.py`, `build_phase3_registers.py`, `validate_phase3.py`, `build_phase3_freeze_manifest.py`

## 7. Parent project and scope boundary

The parent professor project at `D:\ChE_MSc_Selection` was not modified; its checksums were verified at both Phase 2 and Phase 3 validation. Taxonomy v1.0 and the Q2 boundary are unchanged. No Phase 4 work, website, professor ranking, university ranking, field ranking, personalized recommendation, contact action or portfolio content was created. The knowledge base is not claimed to represent every global Chemical Engineering publication or research group.

## 8. Readiness for Phase 4 and required website disclosures

**The integrated data is ready for Phase 4** as a static, local-data-driven website foundation: identifiers and references resolve, counts reconcile, the authority policy and data dictionary are established, and the release is checksum-frozen.

The website **must display** these limitations to users:

1. Four fields are `PARTIAL`; their specific evidence gaps must be visible, not hidden behind a green status.
2. Trend signals are **qualitative syntheses**; no global growth rates, popularity rankings, market sizes or publication shares are stored or displayed.
3. Faculty-field links show tier, confidence and evidence strength; OCCASIONAL and INFERRED links must not be presented as established specialization.
4. `DOI_NOT_AVAILABLE`, `NO_CITABLE_DATA_FOUND` and `INDUSTRY_CLAIMED` sentinels must render as such, never as blanks or verified facts.
5. Coverage counts must keep their definitions and denominators; absence of mapped professors is not scientific unimportance.
6. Preserved contradictions should be shown with both positions and their sources, not collapsed into a single number.
7. Stale parent profile paths and the 16 source-less evidence-gap records should remain documented rather than silently removed.

**Recommendation:** proceed to Phase 4 using only the frozen manifest files, with a build-time validation step that re-checks the manifest checksums and the above disclosure rules. Do not begin Phase 4 until the owner has reviewed this report and the contradiction register.
