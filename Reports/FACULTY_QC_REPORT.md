# Faculty Mapping — Quality Control Report

**Phase:** 2 · **Date:** 2026-12-12 · **Procedure:** `Scripts/validate_phase2.py`

## 1. Count reconciliation (all passed)

| Entity | Expected | Found | Result |
|---|---:|---:|---|
| Canonical faculty IDs | 101 | 101 (UT 42 / SUT 31 / AUT 28) | PASS |
| Publication records | 219 | 219 | PASS |
| Publication links | 234 | 234 (219 Primary, 15 Co-author) | PASS |
| Evidence rows | 1,060 | 1,060 | PASS |
| Distinct parent evidence sources | 176 | 176 | PASS |
| Metadata rows → faculty | 104 → 101 | 104 → 101 | PASS; UT-014, SUT-003, AUT-024 production rows canonical |
| Profile-source register | 218 | 218 | PASS |

## 2. Automated checks

`Scripts/validate_phase2.py` reports **0 errors, 0 warnings**:

- No duplicate canonical Faculty IDs; university distribution matches the authoritative roster.
- All 488 faculty-field links resolve to registered faculty and to frozen v1.0 field IDs; no duplicate (faculty, field) pairs.
- All 168 `PRIMARY` links carry at least one `PUB:` publication reference and at least one canonical source reference; no unsupported primary assignment exists.
- Publication references in links resolve to the 219 publication records.
- The personalization blacklist is clean. One initial flag was a false positive from inherited parent text reading "no supervision capacity claimed"; the scanner was made negation-aware rather than deleting the provenance note.
- SHA-256 checksums of the three parent workbooks are unchanged from the extraction manifest: **the parent professor project was not modified**.

## 3. Tier and confidence distribution

| Tier | Links | With publication evidence | With source reference |
|---|---:|---:|---:|
| PRIMARY | 168 | 168 | 168 |
| SECONDARY | 196 | 77 | 196 |
| OCCASIONAL | 124 | 0 | 124 |
| UNVERIFIED | 0 | 0 | 0 |

Confidence: 139 High, 225 Medium, 124 Low. Evidence strength: 168 `DIRECT_PRIMARY`, 119 `CORROBORATED_SECONDARY`, 77 `SINGLE_SECONDARY`, 84 `INFERRED`, 40 `INSUFFICIENT`. Low confidence and `INSUFFICIENT` are honest evidence statements; they are not judgements about a professor's research quality.

## 4. Targeted second pass

A focused review was made of representative high- and low-coverage profiles, including UT-001, UT-007, UT-013, UT-014, UT-020, AUT-002, AUT-011, SUT-003, SUT-007 and SUT-029. Findings:

- Publication-title matches were generally consistent with metadata `Core Areas` (for example UT-001 fluidized beds/multiphase flow; AUT-002 supersonic separation and CO₂ adsorption; UT-013 Janus graphene/MXene membranes).
- Before word-boundary matching was introduced, short aliases such as `her` matched inside "thermodynamic" and produced spurious `FLD-EN-01` assignments. Matching now uses word boundaries with an optional plural; the affected profiles were regenerated and re-reviewed.
- UT-001 (a prominent fluidization researcher) holds `FLD-TF-01` only at `SECONDARY` level because the parent dataset contains just two representative publications and neither title names fluidization directly. This is a coverage limitation of the parent evidence set, not a statement about the professor's work; it is recorded rather than inflated to PRIMARY.
- No homonym or dual-affiliation flag remained unresolved in the metadata `Scholar Identity Status`; the parent project's earlier identity checks were accepted rather than repeated by guessing.
- Four professors have `NO_PUBLICATION_RECORD`; they were not assigned a default field and remain `LIMITED` or declared-only.

## 5. Known limitations retained

- 123 of 219 publications have `DOI_NOT_AVAILABLE`; official profile URLs remain the evidence link and no DOI was invented.
- Some field assignments rest on declared areas plus claim-level evidence (`CORROBORATED_SECONDARY`) rather than a publication title in this dataset; they are explicitly marked as such.
- `OCCASIONAL` links (124) are declared-only, inferred or single-signal; they must not be read as established specialization.
- Coverage counts are descriptive of the parent evidence set. They are not professor rankings, university rankings, field importance measures, or proxy for research quality.

## 6. Verdict

Phase 2 faculty mapping passes all defined structural, referential, blacklist and parent-integrity checks. The qualitative second pass found and corrected one systematic matching defect; remaining limitations are documented evidence limits, not hidden failures.
