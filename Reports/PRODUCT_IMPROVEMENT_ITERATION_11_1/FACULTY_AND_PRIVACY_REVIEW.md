# Faculty and Privacy Review — Iteration 11.1

**Scope:** `Data/faculty/faculty.json` (101 records), `faculty_field_links.json`
(488 links), `Data/publications/publications.json` (219 records),
`Data/registry/sources.json` (516 records, cross-check). Method: schema-key
inspection + pattern scans. **No personal values printed in this report;
no records removed or rewritten.**

## What records contain (professional information)

`faculty.json` keys: `id, name, university, department, rank, orcid,
scopus_id, profile_url, scholar_url, publication_count, primary/secondary/
occasional_fields, methods, technologies, applications, identity_status,
mapping_status, coverage_status, status, parent_profile_reference,
evidence_limitations_source, unverified_claims`.

Assessment: names, affiliations, ranks, and public scholarly identifiers
(ORCID/Scopus) + profile/Scholar URLs are **professional information
relevant to academic research** — appropriate for a research-landscape
public dataset, consistent with university-public pages.

## Personal/details scan (counts only)

| File | Email patterns | Phone patterns | `mailto:` |
|---|---|---|---|
| `Data/faculty/faculty.json` | 0 | 0 | 0 |
| `Data/faculty/faculty_field_links.json` | 0 | 0 | 0 |
| `Data/publications/publications.json` | 0 | 0 | 0 |
| `Data/registry/sources.json` | 0 | 0 | 0 |

No contact details, private notes fields, or non-professional information
were found by schema or pattern scan. `faculty_field_links` carries
per-link `rationale`, `evidence`, `confidence`, `source_ids` — claims are
sourced by design; `unverified_claims`/`unresolved` fields explicitly mark
weak links rather than hiding them (good practice).

## Endorsement / affiliation wording risk

- Risk: a reader could misread a field mapping as university endorsement of
  this independent project, or faculty endorsement of its conclusions.
- Current site text search (`endors*`, affiliation disclaimers in
  `Site/src/pages/`) found **no explicit disclaimer** on sampled pages.
- **Recommendation (owner-approved future tweak, not done here — would
  require a website change + rebuild):** add one line on faculty/about
  pages: *"Mappings describe publicly recorded research activity and
  evidence strength. They do not imply endorsement by the researcher or
  their institution, and affiliations are as listed on public profiles."*
  Root README already frames tiers as evidence strength, never importance.

## Residual owner glance (B-review, 15 min)

Free-text fields (`evidence_limitations_source`, `unverified_claims`,
link `rationale`, publication `notes_source`) — schemas show no personal
data types present, but prose was not line-audited. One skim before first
push closes this. No record IDs required flagging: **zero concerns found
by scan**; nothing to redact.

**Conclusion:** Faculty mapping is suitable for public release (category B
→ A after the one glance + optional disclaimer). No dataset change needed.
