# Faculty Profile Presentation Decision (Workstream 5): IMPLEMENTED (active mappings only)

## Decision

Implement a compact “Recorded topics” section on faculty profiles,
showing **activated mappings only** from the governed register export.
Provisional records (incl. AUT-009) and review/rejected records remain
absent from public profiles — they live in the internal register.
This satisfies “distinguish active from provisional” by presentation
separation rather than by labelling internal statuses publicly (no
audit codes, registry paths, or internal statuses are exposed).

## Implementation

`Site/src/pages/faculty/[id].astro`:
- Imports builder-exported `faculty_topics.json` (active set only).
- Renders, after “Publications linked to this researcher”:
  heading “Recorded topics”; one-line ceiling statement (topic-level
  recorded evidence; not current-activity, supervision, or
  specific-question claims); per topic: link to topic page, topic ID,
  linked supporting publications (titles → publication pages), and
  basis line with the deduplicated independent-support count.

Affected profiles: AUT-022, SUT-019, UT-005, UT-004, UT-038 (5 faculty;
UT-004/UT-005 share TOP-PI-29). AUT-009 (provisional) verified absent.

## Semantic distinction from question pages

Question-page section answers “who is recorded for this topic?”;
faculty-page section answers “for which topics is this researcher
recorded, on what publications?” Wording differs accordingly; neither
implies direct question work.

## Verification

Static: section present exactly on profiles with exported active
mappings (checked UT-004/AUT-022/UT-038 present, AUT-009 absent);
validator F10 + navigation integrity cover link targets. Browser:
see `06_VALIDATION_AND_REGRESSION.md`.
