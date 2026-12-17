# Integrated Coverage Analysis — Phase 3

**Date:** 2026-12-12 · **Sources of truth:** field front matter, `Data/faculty/mapping_summary.json`, `cross_institution_comparison.json`, `Data/registry/`, `Data/trends/`

Every number below has an explicit definition and denominator. Counts are descriptive of this three-university, curated evidence base and are **not** measures of global field importance, professor quality or university quality.

## 1. Taxonomy and knowledge-base coverage

| Metric | Definition | Count | Denominator |
|---|---|---:|---:|
| Domains | `domains.json` records | 9 | 9 approved |
| Fields | `fields.json` records | 67 | 67 approved |
| Indicative subfields | `fields.json[].indicative_subfields` | 301 | design baseline |
| Field documents | `Global_Research_Taxonomy/fields/FLD-*.md` | 67 | 67 |
| Fields COMPLETE | front matter `status: COMPLETE`, ten gates met | 63 | 67 |
| Fields PARTIAL | explicit evidence limitation retained | 4 | 67 |
| Unique sources | `sources.json` IDs (duplicates canonicalized) | 516 | — |
| Claims | `claims.jsonl` records | 1,000 | — |
| Claim-to-source links | sum of `source_ids[]` | 1,093 | — |
| Topics / questions | `topics.json` / `questions.json` | 248 / 406 | — |
| Typed relations | `relations.jsonl` edges | 585 | — |
| Vocabulary methods / technologies / processes / applications | v1.1 | 56 / 14 / 10 / 9 | — |

The four PARTIAL fields are `FLD-BI-07`, `FLD-EN-08`, `FLD-RE-05`, `FLD-SE-07`; their limitations are itemised in `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.md` (ISS-0012, ISS-0028–0030).

## 2. Faculty and publication coverage

| Metric | Count | Denominator / note |
|---|---:|---|
| Canonical faculty | 101 | UT 42 / SUT 31 / AUT 28 |
| Faculty MAPPED | 98 | Has ≥1 PRIMARY or SECONDARY link |
| Faculty LIMITED | 3 | OCCASIONAL/declared only |
| Faculty UNRESOLVED | 0 | No default assignment used |
| Faculty with `NO_PUBLICATION_RECORD` | 4 | UT-035, SUT-001, SUT-007, SUT-012 |
| Publication records | 219 | Parent dataset IDs preserved |
| Publications with DOI | 96 | 123 carry `DOI_NOT_AVAILABLE` |
| Publication links | 234 | 219 Primary + 15 Co-author |
| Faculty-field links | 488 | PRIMARY 168 / SECONDARY 196 / OCCASIONAL 124 / UNVERIFIED 0 |
| PRIMARY links with publication evidence | 168 / 168 | All primary links backed by `PUB:` + canonical source |

Confidence distribution: 139 High / 225 Medium / 124 Low. Evidence strength: 168 `DIRECT_PRIMARY`, 119 `CORROBORATED_SECONDARY`, 77 `SINGLE_SECONDARY`, 84 `INFERRED`, 40 `INSUFFICIENT`.

## 3. Reconciled field coverage (Phase 2 discrepancy resolved)

Definitions: a **valid mapping** is any faculty-field link of tier PRIMARY, SECONDARY or OCCASIONAL. **PRIMARY+SECONDARY** is a stricter view that excludes declared-only OCCASIONAL links.

| Metric | Count | Denominator |
|---|---:|---:|
| Total taxonomy fields | 67 | 67 |
| Fields with ≥1 valid mapping (any tier) | 63 | 67 |
| Fields with ≥1 PRIMARY mapping | 49 | 67 |
| Fields with SECONDARY but no PRIMARY | 11 | 67 |
| — of which SECONDARY-only (no OCCASIONAL) | 2 | 67 |
| — of which SECONDARY + OCCASIONAL, no PRIMARY | 9 | 67 |
| Fields OCCASIONAL-only | 3 | 67 |
| Fields with no valid mapping | 4 | 67 |

The Phase 2 report's "63 represented" used the any-tier basis; its "7 unrepresented" and "24/25/11" overlap numbers used PRIMARY+SECONDARY. Both were correct on their own definitions but were not labelled. No mapping record was altered; the reconciliation is stored in `mapping_summary.json` and `cross_institution_comparison.json`.

- **Any-valid-tier basis:** 63 represented; 33 fields at all three institutions, 21 at two, 9 at one; 4 unrepresented (`FLD-EM-05`, `FLD-PI-06`, `FLD-RE-07`, `FLD-SE-07`).
- **PRIMARY+SECONDARY basis:** 60 represented; 24 at all three, 25 at two, 11 at one; 7 unrepresented — the four above plus `FLD-BI-02`, `FLD-BI-03`, `FLD-BI-07` which have OCCASIONAL-only mappings.

## 4. Institution-level coverage (descriptive)

| Institution | Faculty | Publication records | PRIMARY links | SECONDARY links | Mean records/faculty |
|---|---:|---:|---:|---:|---:|
| UT | 42 | 79 | 70 | 100 | 1.88 |
| SUT | 31 | 55 | 39 | 39 | 1.77 |
| AUT | 28 | 85 | 59 | 57 | 3.04 |

Mean records per faculty is a measure of **record availability in the parent dataset**, not productivity or research quality.

## 5. Trend and issue coverage

| Metric | Count | Note |
|---|---:|---|
| Trend signals | 22 | All 9 domains; 5 dimensions |
| Signals by dimension | scientific activity / technological development / industrial relevance / unresolved challenge / enabling method | see `trend_register.json` |
| Signals with quantitative global claims | 0 | `quantitative_claim: false` on every signal |
| Contradiction/gap issues | 30 | UNRESOLVED 6, OPEN_QUESTION 2, ACCEPTED_EXCEPTION 11, RESOLVED 7, RESOLVED_WITH_PROVENANCE 3, OPEN_FOR_FUTURE_RESOLUTION 1 |

## 6. Interpretation prohibitions

- Number of mapped professors is not field importance.
- Absence of mapped professors is not scientific unimportance or, by itself, an opportunity.
- Publication record count is not quality or productivity.
- A zero-error structural validator is not proof of scientific completeness.
- Trend signals are qualitative; no global growth, share, ranking or market figure is inferred from the curated samples.

## 7. Reconciliation status

All reported counts reconcile with the underlying records. `Scripts/validate_phase3.py` reports 0 errors, 0 warnings and 7 accepted exceptions. The one material discrepancy found in Phase 2 was definitional and is documented here and in the corrected reports; the underlying mapping data were not changed.
