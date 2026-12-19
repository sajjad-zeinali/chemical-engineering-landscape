# Evidence Independence Analysis

Question asked of every multi-publication claim: are the supporting
records genuinely independent publications, or artefacts of duplication,
shared provenance, or reused profile text?

## Method

Per supporting set: compare authors, titles (full vs truncated forms),
journal, year, DOI identity basis, and canonical `notes_source`
provenance (Phase-1 table vs Phase-2 research-activity samples). Profile
label segments (`research_topic_source`) were excluded from independence
counting entirely — they are one faculty-profile text repeated per
publication, i.e. a single source by construction.

## Findings

### Duplicate-record collapse (1 case, load-bearing)

**AUT-009→TOP-EN-03:** PUB-0165 and PUB-0166 have identical author lists;
PUB-0166's title is the un-truncated form of PUB-0165's; same journal
(Scientific Reports) and year (2026); provenance notes show two sample
registrations (Phase-2 activity sample vs Phase-1 faculty table) of one
work. Only PUB-0165 carries a DOI and CrossRef verification. Effective
independent support: **1**, not 2. This single finding demotes an
I67-eligible mapping to provisional.

### Genuinely independent sets (4 activation/provisional cases)

- **AUT-022→TOP-EM-02 (3):** distinct first authors (Rostami / Shahhoseyni /
  Hanifi), journals (Sci Rep / Algal Research / Energy), subjects
  (droplets / photobioreactor / carbon capture). Shared element is the
  faculty member himself — which is the relationship being evidenced.
- **SUT-019→TOP-PI-02 (2):** distinct author teams beyond the faculty,
  distinct questions (low-salinity displacement vs UHS microporosity),
  distinct journals/years, both DOI-resolved.
- **UT-038→TOP-MA-27 (2):** same first author + senior author, but
  distinct papers/applications/journals (adsorptive hydrogel vs strain
  sensor). Independent publications from one research line — counted as
  independent, with the shared-line fact recorded.
- **UT-005→TOP-PI-29 (2):** distinct author teams (Hashemi/Sedaee/Rasaei
  vs Savarsofla/Sedaee), journals, years (2027/2026); one Crossref-
  resolved with surname-token check, one title-search identity.

### Single-publication sets (provisional by construction)

SUT-014→TOP-EN-20 (PUB-0101) and SUT-024→TOP-PS-12 (PUB-0091) each rest
on one publication; independence count 1 regardless of quality.

### Historical vs current

All supporting publications across ready/provisional records are dated
2025–2027 in canonical records — current-era samples, not historical-only
evidence. No mapping was downgraded on age; equally, no currency claim
beyond "recorded publications of 2025–2027" is made (samples are not
complete bibliographies).

## Rule restated for the register

`independent_supporting_publications` counts distinct works after
duplicate collapse, excluding reused profile labels. Activation requires
this count ≥2 (validator F06 enforces equality with the supporting set
size for ready records, so inflation by duplicates fails validation).
