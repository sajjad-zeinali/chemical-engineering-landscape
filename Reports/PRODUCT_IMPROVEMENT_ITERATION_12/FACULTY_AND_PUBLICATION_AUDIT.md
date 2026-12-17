# Faculty and Publication Audit — Iteration 12

## Structural verification (100%)

| Check | Result |
|---|---|
| Faculty records / duplicate IDs | 101 / 0 |
| Faculty–field links | 488; tiers PRIMARY 150 / SECONDARY 214 / OCCASIONAL 124 (recomputed); **0 dangling** faculty or field refs |
| Publication records | 219; 0 duplicate IDs; DOI field present on all (0 sentinels) |
| Publication links | 234; 0 dangling faculty refs |
| Fields with any mapping | 63/67 (4 gap fields listed in taxonomy audit) |

## Faculty records — what was checked, what was not

Schema (verified Iter. 11.1 + re-confirmed here): name, university,
department, rank, ORCID (5/101 populated), Scopus ID (0/101), profile URL
(46/101), Scholar URL (8/101), field lists by tier, methods/technologies,
identity/mapping/coverage statuses, `evidence_limitations_source` (101/101),
`unverified_claims` (present, empty for all). No contact fields exist.

**Not done this iteration:** re-verification of names/affiliations/research
areas against live university pages or ORCID (0/101 externally re-checked).
Affiliation currency (current vs. historical), multi-affiliation cases,
and research-area drift therefore rest on the dataset's own provenance
fields (`identity_status`, `parent_profile_reference`, per-link
`rationale`/`evidence`/`confidence`/`unresolved`) and prior audits
(Iterations 2/8 lineage). Per-link tiers are sourced by design
(`source_ids` on every link — resolution verified), and single-publication
inference risk is mitigated by the tier system + `evidence_limitations_source`
on every record. **No faculty record was changed.** Any future external
re-verification pass should sample PRIMARY-heavy profiles first.

## Publications

Bibliographic keys verified (`id, authors, doi, faculty_id, journal, title,
type, year, publication_status, source_ids_parent, notes_source,
research_topic_source`). Attribution chain faculty→publication→source
resolves structurally (above). External publisher-record checks: 0 this
iteration beyond the 3 Crossref source spot-checks in the claims audit
(those DOIs are source records, not faculty publications). Honest limit:
publication *attribution correctness* (right person, right paper) is
dataset-asserted with per-link evidence fields, not independently
re-performed here.

## Endorsement boundary

Records carry statuses/tiers describing evidence strength; nothing in the
schema asserts endorsement. The recommended one-line website disclaimer
(Iter. 11.2 D4) remains the correct mitigation and is unchanged by this audit.
