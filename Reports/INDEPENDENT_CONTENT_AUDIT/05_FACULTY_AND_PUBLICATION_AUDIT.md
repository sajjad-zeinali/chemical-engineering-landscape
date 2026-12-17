# 05 — Faculty, Publication and Faculty–Field Mapping Audit

**Scope:** 101 canonical faculty records, 219 publications, 234 publication links, 488 faculty–field mappings.
**Safeguard:** parent project `D:\ChE_MSc_Selection` kept strictly read-only; all findings are additive.
**Method:** independent recomputation of counts and coverage; structural coherence checks between `faculty.json`, `faculty_field_links.json`, `publications.json`, `publication_links.json`, `sources.json` and `source_crosswalk.json`; 10 targeted CrossRef checks with exact URLs and access date (2026-12-12).
**Verification depth:** structural + bibliographic-metadata level. Full text of publications was not re-read per mapping; author-level attribution is unverifiable for most records because author names are absent from the data. This limitation is a central finding, not a footnote.

---

## 1. Counts and coverage — all confirmed

| Quantity | Recomputed | Stated | Verdict |
|---|---:|---:|---|
| Faculty | 101 | 101 | `PASS` |
| Faculty–field links | 488 | 488 | `PASS` |
| Publications | 219 | 219 | `PASS` |
| Publication links | 234 | 234 | `PASS` |
| Tier distribution | PRIMARY 168 / SECONDARY 196 / OCCASIONAL 124 | same | `PASS` |
| Evidence-strength distribution | DIRECT_PRIMARY 168 / CORROBORATED_SECONDARY 119 / SINGLE_SECONDARY 77 / INFERRED 84 / INSUFFICIENT 40 | same | `PASS` |

Coverage statistics independently derived from the 488 links:

| Definition | Recomputed | Verdict |
|---|---:|---|
| Fields with any-tier mapping | 63 | `PASS` |
| Fields with PRIMARY or SECONDARY | 60 | `PASS` |
| Fields with PRIMARY | 49 | `PASS` |
| Fields with no mapping | 4 | `PASS` |
| Fields without PRIMARY/SECONDARY | 7 | `PASS` |

Unmapped (4): `FLD-EM-05`, `FLD-PI-06`, `FLD-RE-07`, `FLD-SE-07`.
Without PRIMARY/SECONDARY (7): `FLD-BI-02`, `FLD-BI-03`, `FLD-BI-07`, `FLD-EM-05`, `FLD-PI-06`, `FLD-RE-07`, `FLD-SE-07`.
The four unmapped fields are not automatically under-covered: `FLD-RE-07` (catalyst deactivation), `FLD-PI-06` (residue upgrading), `FLD-SE-07` (mechanical separations) and `FLD-EM-05` (materials informatics) are audited as scientifically legitimate fields. **No default field assignment was made and none is recommended without evidence.**

---

## 2. Faculty records (101 examined)

| Check | Result | Status |
|---|---|---|
| Duplicate canonical names | 0 | `PASS` |
| Internal inconsistency between `faculty.json` primary/secondary arrays and `faculty_field_links.json` | 0 | `PASS` |
| Faculty with no publication records | 4 | `PASS_WITH_QUALIFICATIONS` |
| Faculty with no `profile_url` | 55 | `INCOMPLETE` (metadata gap) |

**The four faculty without publication records:** `UT-035`, `SUT-001`, `SUT-007`, `SUT-012`. The brief's count is confirmed. These records were **not** assigned fields by default; any field mapping for them would be an unsupported inference.

The 55 records without a profile URL are concentrated among `SUT-001`–`SUT-031` and many `AUT` records. This does not prove the faculty do not exist, but it means profile-level verification of department, rank and declared research areas was impossible for those records. Status `INCOMPLETE`, not `BLOCKED` — identity is still recorded canonically.

---

## 3. Publications (219 examined)

| Check | Result | Status |
|---|---|---|
| Duplicate DOI groups (real DOIs) | 0 | `PASS` |
| Duplicate titles | 0 | `PASS` |
| Implausible publication years | 0 | `PASS` |
| Missing year | 13 | `INCOMPLETE` |
| `DOI_NOT_AVAILABLE` placeholder | 123 | `INCOMPLETE` |
| Real author names present | **0 of 219** | `INCOMPLETE` (critical) |

- Missing-year IDs: `PUB-0089`, `PUB-0090`, `PUB-0092`, `PUB-0093`, `PUB-0094`, `PUB-0095`, `PUB-0105`, `PUB-0119`, `PUB-0127`, `PUB-0154`, `PUB-0178`, `PUB-0201`, `PUB-0209`.
- The apparent "duplicate DOI" group is the literal placeholder string `DOI_NOT_AVAILABLE` shared by 123 records. This is **missing data**, not a duplicate identifier. Reclassified accordingly.
- **All 219 publications have either empty author fields or a placeholder such as "…as stated in source".** Consequently, publication-to-faculty attribution cannot be verified from the data alone for any record. This is the single most consequential weakness in the faculty dataset: the mapping layer asserts authorship that the publication records themselves do not preserve.
- 77 records involve common Iranian given names/surnames where homonym ambiguity is plausible (e.g. "Mohammad", "Ali", "Hassan", "Reza"). These are flagged `UNVERIFIED`; ambiguity is not treated as disproof.
- One year discrepancy: `PUB-0198` (`AUT-022`, Mohammad Rahmani) is recorded as 2025 while CrossRef reports 2026; author surname matches. Minor, category B.

**One confirmed attribution failure:** `PUB-0113`, linked to `SUT-019` (Hassan Mahani) for `FLD-PI-01` at PRIMARY tier. CrossRef (accessed 2026-12-12, `https://api.crossref.org/works/<DOI>`) returns authors *Lazo Vasquez, Tirapu Azpiroz, Neumann Barros Ferreira, Giro, Fernandes Blanco Rodriguez, Esteves Ferreira, Steiner* — neither "Hassan" nor "Mahani" appears. The attribution is `UNVERIFIED` and likely erroneous. Because author names are absent from the dataset, this was detectable only through the targeted web check; further cases may exist. Proposed action: suspend the PRIMARY link pending source-level confirmation, **without deleting the record**.

---

## 4. Faculty–field mappings (488 examined tier by tier)

### 4.1 Internal tier/evidence coherence — `PASS`

- 0 tier↔evidence-strength inconsistencies: every PRIMARY link carries `DIRECT_PRIMARY`, every OCCASIONAL link carries `INFERRED` or `INSUFFICIENT`, and SECONDARY links carry `CORROBORATED_SECONDARY` or `SINGLE_SECONDARY`.
- 0 unresolved `source_ids` in the 488 links; all 276 distinct profile-source IDs resolve through `source_crosswalk.json`.
- All 168 PRIMARY links cite at least one publication belonging to the same faculty member.
- Relation-level check (separate deliverable 07): 0 dangling relations across the full graph.

### 4.2 Weak-signal mappings — `INCOMPLETE`, 75 flagged

Two distinct problems were found beneath the clean structural coherence:

1. **74 PRIMARY mappings rest on a single evidence publication whose DOI is the `DOI_NOT_AVAILABLE` placeholder.** The tier is internally consistent, but the evidence cannot be independently located or checked. A professor must not receive PRIMARY classification merely because one weakly identified publication mentions a topic; here the signal is a title match attached to a publication with no resolvable identifier. Proposed action for all 74: retain the link but downgrade confidence or require a second, DOI-resolvable publication before PRIMARY is treated as verified. Representative cases:

   | Link index | Faculty | Field | Evidence publication |
   |---:|---|---|---|
   | 10 | `UT-002` | `FLD-EM-06` | `PUB-0005` |
   | 162–165 | single publication | multiple PRIMARY fields | `PUB-0060` |
   | — | `UT-014` | 3 PRIMARY fields | `PUB-0028` |

2. **62 publications are reused across multiple PRIMARY fields** (e.g. `PUB-0060` supports four PRIMARY links; `PUB-0028` supports three for `UT-014`). Reuse is not automatically wrong — one paper can genuinely be central to two areas — but with no author list and no DOI, the same weakly identified item is doing disproportionate classification work. This is tier over-crediting risk, not a confirmed error.

### 4.3 Tier-application assessment against the brief's rule

The brief requires that PRIMARY not be assigned merely from a single paper, a broad keyword, a weak coauthored paper, or an adjacent field. Applied to the registry:

- **Declared/core research area + multiple corroborating sources:** defensible PRIMARY. `PASS`.
- **Single publication-title hit + corroborating declared area:** acceptable only where the publication is DOI-resolvable; otherwise `PARTIALLY_SUPPORTED`.
- **Single publication with placeholder DOI, no coauthor corroboration, no declared-area corroboration:** should not be PRIMARY. 74 links fall in this category → `NEEDS_CORRECTION` (downgrade or corroborate).
- **INFERRED / INSUFFICIENT evidence:** correctly confined to OCCASIONAL tier. `PASS`.

No professor ranking, contact recommendation or MSc recommendation was produced.

---

## 5. Verification results by external check (10 checks)

All 10 targeted CrossRef lookups were performed on 2026-12-12 against `https://api.crossref.org/works/<DOI>`. Nine confirmed title/year and at least one faculty surname token; one (`PUB-0113`) failed authorship verification. Two records used DOIs with 2026 issue dates — plausible given the current date, not treated as errors. No DOI was assumed valid merely because it was registered.

---

## 6. Disposition

| Finding | Category | Action proposed |
|---|---|---|
| `SUT-019` / `PUB-0113` PRIMARY attribution failure | A | Suspend tier pending verification; preserve record and flag `UNVERIFIED` |
| 74 PRIMARY links on placeholder-DOI single publication | B | Downgrade confidence or corroborate; do not silently delete |
| 62 multi-PRIMARY reuse of weakly identified publications | B | Review tier crediting; require second evidence for additional fields |
| 123 publications with placeholder DOI | B/C | Mark missing DOI explicitly; no duplicate-DOI interpretation |
| 13 publications with missing year | C | Document as evidence gap |
| 219 publications without author names | A (data-integrity) | Restore author lists from source records; this is a prerequisite for authoritative attribution |
| 55 faculty without profile URL | C | Evidence-gap register; no default field assignment |
| 4 faculty without publications | C | Retain with no default mapping |
| `PUB-0198` year 2025 vs 2026 | B | Correct year or record as edition/version difference |
| 0 duplicate names / 0 internal inconsistencies / 0 dangling sources / all 5 coverage numbers | — | `PASS` — no action |

**Overall:** `PASS_WITH_QUALIFICATIONS` for identity/coverage structure; `INCOMPLETE` for authorship-level verification. The structural cleanliness of the mapping layer should not be mistaken for verified research attribution.
