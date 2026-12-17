# 06 — Dependency and Downstream Impact Report

## 1. Architecture decision

The corrected data is a **standalone versioned release** at `Data/Releases/CONTENT-RELEASE-1.1/`. It was copied byte-for-byte from the frozen sources (125 files) and only the files listed below were modified. No frozen file, website file, parent-project file or build pipeline was changed. The existing website data-generation inputs (`Site/src/data/`) still point at the original frozen files; integrating the release into the site is a **documented requirement for the next stage**, not an action in this stage.

## 2. Modified files

| File | Reason | Accepted correction IDs |
|---|---|---|
| `fields/FLD-EN-06.md` | filtration equation + variable units | CORR-0001 |
| `fields/FLD-MA-02.md` | corrupted sentence | CORR-0002 |
| `fields/FLD-PS-03.md` | TeX delimiter | CORR-0003 |
| `fields/FLD-RE-03.md` | plasma result qualification | CORR-0006 |
| `fields/FLD-SE-05.md` | RO energy boundary qualification | CORR-0007 |
| `fields/FLD-BI-05.md` | restored time qualifier | CORR-0008 |
| `fields/FLD-EN-02.md` | scenario label | CORR-0009 |
| `fields/FLD-RE-02.md` | market-study label | CORR-0011 |
| `fields/*.md` (57 changed) | frontmatter counts recomputed; definition declared | CORR-0021 |
| `registry/sources.json` + 9 per-domain copies | metadata repairs and notes | CORR-0004, 0010, 0025–0033 |
| `trends/trend_signals.json` | source replacements, retitle, maturity, qualification notes | CORR-0013–0016, 0022 |
| `publications/publications.json` | authorship status, verified author lists, source URLs | CORR-0020 |
| `publications/publication_links.json` | PUB-0113 link marked `UNVERIFIED_ATTRIBUTION` | CORR-0019 |
| `faculty/faculty_field_links.json` | 7 tier downgrades, confidence/notes | CORR-0018, 0019 |
| `faculty/faculty.json` | tier arrays synced; publication counts recomputed | CORR-0018, 0019 |
| `faculty/field_coverage.json`, `institution_coverage.json`, `mapping_summary.json` | recalculated | derived |
| new `AUDIT_OVERLAY.json`, `CORRECTION_HISTORY.jsonl`, `RELEASE_MANIFEST.json`, `STATUS_SEMANTICS.md`, `README.md` | provenance and transparency | — |

## 3. Recalculated statistics

### Faculty–field mappings

| Measure | Baseline | Release | Change |
|---|---:|---:|---:|
| PRIMARY links | 168 | **161** | −7 |
| SECONDARY links | 196 | **203** | +7 |
| OCCASIONAL links | 124 | **124** | 0 |
| Total links | 488 | **488** | 0 |

The seven downgrades: link indices 110 (UT-019/FLD-EM-01), 182 (UT-034/FLD-MA-02), 286 (SUT-019/FLD-PI-01 — PUB-0113), 349 (AUT-004/FLD-EM-02), 364 (AUT-006/FLD-PI-01), 457 (AUT-022/FLD-PS-04), 470 (AUT-025/FLD-EM-02).

### Field coverage (all three definitions)

| Definition | Baseline | Release | Note |
|---|---:|---:|---|
| Fields with any-tier mapping | 63 | **63** | unchanged |
| Fields with PRIMARY or SECONDARY | 60 | **60** | unchanged |
| Fields with PRIMARY | 49 | **48** | `FLD-MA-02` lost its only PRIMARY link |
| Fields with no mapping | 4 | **4** | unchanged |
| Fields without PRIMARY/SECONDARY | 7 | **7** | unchanged |

### Institution coverage

| Institution | PRIMARY (old → new) | SECONDARY (old → new) |
|---|---:|---:|
| UT | 70 → 68 | 100 → 102 |
| SUT | 39 → 38 | 39 → 40 |
| AUT | 59 → 55 | 57 → 61 |

Faculty counts (42/31/28) and publication counts by institution are unchanged.

### Registry totals

| Entity | Baseline | Release |
|---|---:|---:|
| Claims | 1,000 | 1,000 (records byte-identical) |
| Claim–source links | 1,093 (manifest) / 1,301 (actual) | **1,301** authoritative |
| Sources | 516 | 516 |
| Relations | 585 | 585 |
| Publications | 219 | 219 |
| Publication links | 234 | 234 (1 association type changed) |
| Faculty | 101 | 101 |
| Trend signals | 22 | 22 |
| Fields / subfields | 67 / 301 | 67 / 301 |
| Contradiction issues | 30 | 30 |

### Publication authorship

| Status | Count |
|---|---:|
| `AUTHORSHIP_VERIFIED` | 144 |
| `AUTHORSHIP_PARTIALLY_VERIFIED` | 40 |
| `PLACEHOLDER_DOI_CONFIRMED` | 20 |
| `AUTHORSHIP_AMBIGUOUS` | 7 |
| `AUTHORSHIP_UNVERIFIABLE` | 5 |
| `PUBLICATION_IDENTITY_UNVERIFIED` | 3 |
| DOI: real / placeholder | 96 / 123 |

184 publication records now contain an author list copied verbatim from CrossRef bibliographic metadata. 35 remain without authors and carry an explicit status. No author name was inferred from a faculty profile.

### Trend evidence coverage

Four signals changed source sets; one changed title and maturity; three received qualification notes. All 22 signals retain valid source IDs and field IDs. No growth rates or market statistics were computed.

## 4. Downstream effects checked

- **Source → claim:** corrected `SRC-RE0023` still supports `CLM-RE00034`; no claim source ID was removed. `SRC-EN0052` year change does not affect the hydrogen safety figures.
- **Claim → field:** no claim was moved between fields; `AUDIT_OVERLAY` records the 255 `PARTIALLY_SUPPORTED` statuses without changing claim records.
- **Field doc → relations/trends:** field IDs and relation endpoints unchanged; trend field IDs unchanged.
- **Publication → faculty → field:** the PUB-0113 attribution change required syncing `faculty.json`, `faculty_field_links.json`, `publication_links.json` and all three coverage files; all were recomputed from the active links.
- **Frontmatter counts:** recomputed from cited CLM/SRC IDs; declared definition added to all 67 documents.
- **Checksums:** new release manifest contains SHA-256 for all 127 release files; original freeze manifest untouched.

## 5. Unchanged by design

- Website source, routes, components, styles, build config and `Site/src/data/*`.
- Parent project `D:\ChE_MSc_Selection` files outside this project.
- Original taxonomy IDs, field IDs, source IDs, claim IDs, faculty IDs and publication IDs.
- Original frozen data files and their 90 checksums.
- Unaffected records, copied verbatim.

## 6. Integration requirement for the next stage

`Site/src/data/` was generated from the original frozen inputs. To publish the corrected content, the next stage must regenerate website data from `Data/Releases/CONTENT-RELEASE-1.1/` (or apply the same 86 correction-history entries to the site data) and then audit the result. This stage deliberately did not modify the website data-generation pipeline.
