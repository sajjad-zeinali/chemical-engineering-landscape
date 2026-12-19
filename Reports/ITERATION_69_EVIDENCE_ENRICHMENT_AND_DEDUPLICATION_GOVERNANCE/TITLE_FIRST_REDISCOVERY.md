# Title-First Faculty–Topic Rediscovery (Workstream 1)

Method (reproducible, in `title_first_candidates.json` /
`title_first_screened.json`): for every active faculty–publication link,
token overlap (≥2 content tokens, hyphen-split) between publication
**title** (+ verified title where recorded) and canonical topic **name**;
aggregated per (faculty, topic); field-consistency required; independence
computed after collapsing the 4 duplicate groups (G1–G4,
`duplicate_audit.json`). Labels were not used as evidence; string overlap
alone never admitted a record — every screened candidate was deep-audited
on titles/authorship/topic scope before any status change.

## Results

- 158 title-based pairs (73+ faculty) → 11 field-consistent with ≥2
  independent publications.
- Of those 11: 6 already registered (incl. activated SUT-019, UT-038,
  UT-005 PI-29 set), 5 in the I67 preserved/raw universe, **0 new pairs**
  beyond I67 discovery bounds. Title-first therefore corroborates the
  register's completeness at this evidence tier rather than expanding it.
- Audited non-register admissions: UT-004→TOP-PI-29 READY+active;
  AUT-007→TOP-EN-03 and SUT-028→TOP-BI-27 PROVISIONAL; UT-004→TOP-EN-04/
  TOP-EN-20 preserved as review (sibling ambiguity, same publications).
  Details in builder `TITLE_FIRST_ADMISSIONS` + `04_QUEUE_REASSESSMENT.md`.

## Known recall limitation (recorded, not patched over)

Spelling variants defeat naive tokenisation: AUT-022→TOP-EM-02 (already
activated via the I67 label+title pathway) fails the pure title screen
because “modelling” (topic) ≠ “modeling” (title) and its other titles
match single tokens. Title-first is thus a corroborating pathway, not a
replacement discovery universe. A future pass may add variant folding —
only with re-audit of everything it changes.
