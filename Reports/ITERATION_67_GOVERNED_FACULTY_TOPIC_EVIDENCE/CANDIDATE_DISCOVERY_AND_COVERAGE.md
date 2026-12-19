# Candidate Discovery and Coverage

Machine-readable: `candidate_pairs_raw.json` (181 pairs, all signals).

## Discovery method (Stage 1)

For every active faculty–publication link (216 publications; 3
excluded-only publications contribute nothing), token-overlap (≥2 content
tokens, hyphen-split, len>3, stopword-filtered) between the publication's
label segment or title and each canonical topic **name** generated a
candidate pair, aggregated per (faculty, topic):

- **181 distinct (faculty, topic) pairs** — 73 faculty, 83 topics touched.
- Field-consistent (topic field ∈ faculty's mapped fields): **103**.
- Multi-publication: 65 · single-publication: 116.
- Both label+title signals on some publication: 25 pairs.
- Same-field topic ambiguity present: 32 pairs.
- Overlap with faculty field-mapping PUB evidence: 68 pairs.

## Conservative screen (Stage 2) → 27 audit candidates

Field-consistent ∧ ≥2 publications ∧ (both-signals ∨ field-mapping PUB
evidence) ∧ (not ambiguous ∨ both-signals). Screen pass rate: 27/181
(14.9%) of pairs; 27/103 (26.2%) of field-consistent pairs.

## Audit outcomes (Stage 3) — see EVIDENCE_AUDIT_RESULTS.md

ELIGIBLE_AI_AUDITED 4 · SINGLE_HIT 8 · REVIEW_QUEUE 12 · EXCLUDED 3.

## Coverage assessment (honest denominators)

| Measure | Value |
|---|---|
| Eligible mappings | 4 |
| Topics covered by eligible mappings | 4 / 248 (1.6%) |
| Faculty covered | 4 / 101 (4.0%) |
| Questions under eligible topics (potential future level-2 context) | 7 / 406 (1.7%): QST-EM-03, QST-EM-04, QST-EN-05, QST-EN-06, QST-MA-53, QST-MA-54, QST-PI-003 |
| Register records incl. single-hit/review/excluded | 27 (8 single-hit = 29.6%) |
| Preserved not-registered (with reasons) | 154 (78 field-inconsistent, 59 single-pub insufficient, 17 multi-pub insufficient) |
| Candidate→eligible ratio | 4/181 = 2.2% |

Interpretation: lexical discovery over profile-level labels is a weak
generator (98% attrition to eligible), and the surviving eligible set is
small. That is the correct conservative result, not a pipeline failure:
optimizing for mapping count would reintroduce exactly the manufactured
inference I66 rejected. The register's near-term value is (a) 4 defensible
mappings ready for human review, (b) a 12-item adjudication queue with
evidence attached, (c) a preserved 154-pair audit trail explaining why the
remaining lexical matches were not promoted.

## Attribution-exclusion proportion

3 of 219 publications (1.4%) have only excluded/unverified links and
contributed zero candidates after the active-link filter; 1 further
publication (PUB-0097, identity unverified) was removed from a supporting
set during audit. No excluded attribution grounds any record.
