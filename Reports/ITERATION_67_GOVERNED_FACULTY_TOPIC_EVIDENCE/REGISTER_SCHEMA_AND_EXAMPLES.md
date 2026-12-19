# Register Schema and Examples

File: `faculty_topic_candidate_register.json` (internal-only, in this
report directory). Status: `CANDIDATE_REVIEW_NOT_ACTIVATED`,
`active_mappings: 0`. Builder: `Scripts/build_faculty_topic_register.py`
(reproducible — rerun SHA-256 identical, `02229a7d…52b8`). Validator:
`Scripts/validate_faculty_topic_register.py` (F01–F11).

## Schema summary

Top level: `register_id`, `status`, `active_mappings`, `source_release`,
`governance_spec`, `note`, `counts{}`, `mappings[]`,
`not_registered_preserved[]` (154 entries with exclusion reasons).

Per mapping: `mapping_id`, `faculty_id`, `topic_id`, `field_id`,
`topic_name`, `candidate_class` (ELIGIBLE_AI_AUDITED | SINGLE_HIT |
REVIEW_QUEUE | EXCLUDED), `review_status`, `active:false`,
`single_hit`, `supporting_publications[]`, `evidence{}`,
`rationale`, `provenance{}`, `question_ids[]`.

## Example — eligible record (values abridged from register)

```json
{
  "mapping_id": "FTM-0004",
  "faculty_id": "AUT-009",
  "topic_id": "TOP-EN-03",
  "field_id": "FLD-EN-02",
  "candidate_class": "ELIGIBLE_AI_AUDITED",
  "review_status": "AI_AUDITED_PENDING_HUMAN_REVIEW",
  "active": false,
  "single_hit": false,
  "supporting_publications": [
    {"publication_id": "PUB-0165", "association_type": "Primary",
     "authorship_status": "AUTHORSHIP_VERIFIED",
     "title": "Novel blue hydrogen production process…",
     "label_overlap": ["hydrogen"], "title_overlap": ["hydrogen", "production"]}
  ],
  "rationale": "Both titles directly address blue hydrogen production; label also states blue hydrogen."
}
```

## Example — single-hit record

`UT-022 → TOP-PI-16` (FTM-0023): class SINGLE_HIT, `single_hit: true`,
supporting = [PUB-0042] whose title is an exact topic match
("fines migration and formation damage…"); the second candidate
publication (soil remediation) was removed at audit with rationale.

## Example — excluded record

`AUT-006 → TOP-RE-05`: class EXCLUDED, `supporting_publications: []`,
`review_status: EXCLUDED`, rationale documenting that all five candidate
titles concern other subjects. Retained in-register (not deleted) so the
negative decision is auditable.

## Negative/ambiguous test coverage (validator)

Positive: F05/F06 recompute eligibility shape for all 27 records.
Negative: F10 scans all public HTML for FTM IDs / topic-group headings
(must be absent — presentation deferred). Ambiguous: REVIEW_QUEUE records
asserted to carry queue status only. Single-hit: F06 asserts flag ⇔
exactly one supporting publication. Activation guard: F03 fails if any
`active != false`.
