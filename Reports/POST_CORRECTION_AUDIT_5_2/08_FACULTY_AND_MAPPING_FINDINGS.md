# 08 — Faculty, Publications and Mapping Findings (Stage D)

**Release:** `CONTENT-RELEASE-1.1`. All counts independently recomputed from release files (`_analyze.py`, `_analyze2.py`, `_a2_integrity.py`); prior reports were not trusted.

---

## 1. Recalculated baseline — all expected figures confirmed

| Measure | Recomputed | Expected | Match |
|---|---:|---:|---|
| Faculty | 101 (UT 42 / SUT 31 / AUT 28) | 101 | yes |
| Publications | 219 | 219 | yes |
| Publication links | 234 | 234 | yes |
| Faculty–field mappings | 488 | 488 | yes |
| PRIMARY / SECONDARY / OCCASIONAL | 161 / 203 / 124 | 161 / 203 / 124 | yes |
| Fields with any PRIMARY | 48 | 48 | yes |
| Fields with any tier | 63 | 63 | yes |
| Fields with PRIMARY or SECONDARY | 60 | 60 | yes |
| Fields with no mapping | 4 | 4 | yes |
| Fields without PRIMARY/SECONDARY | 7 | 7 | yes |
| Duplicate canonical IDs / duplicate links | 0 | 0 | yes |

Institution coverage in `faculty/institution_coverage.json` matches recomputation exactly.

## 2. Publication authorship reliability

Authorship-status distribution (219 records): `AUTHORSHIP_VERIFIED` 144, `AUTHORSHIP_PARTIALLY_VERIFIED` 40, `PLACEHOLDER_DOI_CONFIRMED` 20, `AUTHORSHIP_AMBIGUOUS` 7, `AUTHORSHIP_UNVERIFIABLE` 5, `PUBLICATION_IDENTITY_UNVERIFIED` 3.

- 184 records have a restored author list; **all 219 now carry an `authorship_status`, `doi_status`, source URL and verification date**. No author was inferred from a professor's name or profile page.
- 96 publications have a real DOI (94 CrossRef-resolved, 2 not indexed); 123 have a placeholder. 35 records still lack an author list; 211 have an authorship-source URL; 94 have a verified title.
- **Reliability judgment:** `AUTHORSHIP_VERIFIED` means name-token overlap with a CrossRef list, not full-text confirmation. It is appropriately labelled `VERIFIED_WITH_QUALIFICATIONS` in this audit. The 75 non-verified statuses (40+20+7+5+3) are correctly treated as `PARTIALLY_SUPPORTED` or `UNVERIFIABLE` in `06_FACULTY_PUBLICATION_AUDIT.csv`.
- `PUB-0113 / SUT-019`: the DOI `10.1007/s11242-025-02193-1` resolves with an exact title match, but the verified author list (Lazo Vasquez, Tirapu Azpiroz, Neumann Barros Ferreira, Giro, Fernandes Blanco Rodriguez, Esteves Ferreira, Steiner) contains neither "Hassan" nor "Mahani". The canonical link is `UNVERIFIED_ATTRIBUTION` and excluded from active tier statistics — **confirmed**. No replacement attribution was guessed.
- 20 placeholder records have no reliable author list; several have empty/truncated titles (`PUB-0090`, `PUB-0094`) and no authorship source URL. These are genuine unresolved identity cases, not proof of inactivity.

## 3. Mapping defensibility

- All 74 Stage 5.1 mapping decisions were re-examined: 68 retained PRIMARY with `confidence: Medium` and a weak-anchor note, 6 downgraded to SECONDARY. Every one of the 74 has a sole publication anchor with placeholder DOI, and all have declared/core-area corroboration (66 declared, 57 core-area). **The decisions are structurally coherent; evidential sufficiency remains qualified.**
- 79 of 161 PRIMARY links (≈49%) rest on placeholder-only publication evidence; 82 have real-DOI evidence. 32 faculty have exactly one evidence publication for all their PRIMARY links. These are `PARTIALLY_SUPPORTED`, not `VERIFIED`.
- 124 links have `INFERRED` or `INSUFFICIENT` evidence strength; all carry Low confidence. No inferred mapping is presented as verified fact.
- Four faculty have no publication records (`UT-035`, `SUT-001`, `SUT-007`, `SUT-012`); 55 have no profile URL. The release distinguishes `NO_PUBLICATION_RECORD` from absence of research activity — confirmed and must be preserved on display.
- `FLD-MA-02` lost its only PRIMARY link in Stage 5.1; the four unmapped and seven without PRIMARY/SECONDARY fields are unchanged.

## 4. New internal inconsistencies discovered

1. **Faculty array ↔ link-table desync (75 cases).** `faculty/faculty.json` per-faculty arrays and `faculty/faculty_field_links.json` disagree: 52 cases of `confidence: High` in array vs `Medium` in link, 68 cases where the `audit_note` is missing in the array, and 7 cases where array membership is `primary_fields` but the link tier is `SECONDARY`. No array entry lacks a link, but two representations of the same fact now carry different confidence. This is a structural/provenance defect and must be resolved by defining one canonical representation — **not** by silently overwriting either.
2. **Derived layer contradicts the release on PUB-0113.** `publications/publication_links.json` says `UNVERIFIED_ATTRIBUTION`; `derived/publication_links.json` still says `Primary`. The website build path consumes the derived layer, so the unverified attribution could be displayed as a normal primary link.
3. **Derived publications carry no `authorship_status` (0/219).** A website built from `derived/publications.json` cannot show the verification labels established in the release.
4. **`publications_without_author_list` = 35** and 20 placeholder-DOI records remain genuinely unverified; this is retained uncertainty, not a data error to hide.

## 5. Publication gate implications

Before any website display, the PUB-0113 derived-link contradiction (finding `FD-076`, see `_d_findings.jsonl`) and the array/link confidence desync must be resolved or explicitly surfaced. The 68 retained Medium-confidence PRIMARY links must not be rendered as verified specialisations. No faculty or publication record was modified by this audit.

**Deliverables:** `06_FACULTY_PUBLICATION_AUDIT.csv` (75 rows), `07_FIELD_MAPPING_AUDIT.csv` (75 rows), `_d_summary.json`, `_d_findings.jsonl`, `_d_analysis.json`.
