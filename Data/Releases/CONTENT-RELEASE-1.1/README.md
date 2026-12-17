# CONTENT-RELEASE-1.1 — Corrected Chemical Engineering Research Landscape Dataset

**Baseline:** `PHASE3-FREEZE-2026-12-12` (unchanged, 90/90 SHA-256 checksums verified)
**Source audit:** `INDEPENDENT_CONTENT_AUDIT_STAGE5_2026-12-12`
**Adjudication:** 33 proposals reviewed — 15 ACCEPTED, 16 ACCEPTED_WITH_MODIFICATION, 1 PARTIALLY_ACCEPTED, 1 REJECTED
**Generated:** 2026-12-12

## What this release is

A standalone, versioned copy of the frozen content dataset with only independently adjudicated corrections applied. It is **not** a modification of the baseline and **not** a website build input.

## Structure

- `taxonomy/`, `config/`, `registry/`, `faculty/`, `publications/`, `trends/`, `derived/`, `fields/`, `issues/` — corrected content, preserving original IDs
- `AUDIT_OVERLAY.json` — claim audit statuses, publication authorship statuses, mapping decisions, trend classifications, authoritative counts
- `CORRECTION_HISTORY.jsonl` — 86 entries; every modification with original value, new value, evidence and confidence
- `STATUS_SEMANTICS.md` — what each status label does and does not mean
- `RELEASE_MANIFEST.json` — SHA-256 for all files, accepted/rejected/deferred correction IDs, validation status

## Key corrections

- `FLD-EN-06` filtration equation (`ΔP = μu(Rm+Rc)`), `FLD-MA-02` corrupted sentence, `FLD-PS-03` TeX delimiter
- `SRC-RE0023` DOI/authors restored; `SRC-EN0052` access-year surrogate removed
- Four trend signals' source citations/title/maturity corrected (`TRD-0007`, `0009`, `0015`, `0016`)
- 184 publication author lists restored from CrossRef; authorship status on all 219
- 7 PRIMARY mappings downgraded; PUB-0113/SUT-019 link marked `UNVERIFIED_ATTRIBUTION`
- Frontmatter counts recomputed with a declared definition; authoritative claim–source link count = 1,301

## Reproducibility

`baseline frozen files + corrections listed in CORRECTION_HISTORY.jsonl → this release`. No original record was deleted; uncertain records are flagged, not guessed.

## Out of scope

Website source, routes, components, styles, build configuration and `Site/src/data/` are untouched. The parent project `D:\ChE_MSc_Selection` is untouched.
