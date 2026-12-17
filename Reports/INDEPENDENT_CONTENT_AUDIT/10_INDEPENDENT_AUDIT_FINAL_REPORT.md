# 10 — Independent Comprehensive Content Audit: Final Report

**Stage:** STAGE 5 — Independent, evidence-driven, comprehensive content audit
**Baseline:** `PHASE3-FREEZE-2026-12-12` — all 90 manifest files SHA-256 verified, 90/90 matched before work began and unchanged at completion
**Project root:** `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape`
**Parent project:** `D:\ChE_MSc_Selection` — read-only throughout
**Website:** out of scope; `Site\` not modified
**Date:** 2026-12-12

---

## 1. Executive assessment

**Overall verdict: `PASS_WITH_QUALIFICATIONS` — scientifically substantive, structurally sound, but with real defects in evidence anchoring, bibliographic metadata, maturity classification and published counts.**

An independent chemical-engineering research group would find that this knowledge base is **not fabricated**. The governing equations, definitions, units and assumptions are correct in essentially all 67 field documents; the dataset graph has no dangling references; the project's practice of preserving genuine contradictions and `NO_CITABLE_DATA_FOUND` gaps is a notable strength and was confirmed rather than assumed.

What such a group would criticise is different and important:

1. **Evidence anchoring is weaker than the confidence labels imply.** 255 of 1000 claims are `PARTIALLY_SUPPORTED`, chiefly precise numbers resting on Crossref/publisher-abstract metadata with no page, table or section locator. The mAb-purification cluster (`CLM-BI00164`–`172`) is the clearest case.
2. **The publication layer cannot support its own attribution claims.** All 219 publication records lack real author names; 123 have a `DOI_NOT_AVAILABLE` placeholder. Yet 168 PRIMARY faculty–field links are asserted, 74 of them resting on a single such publication. One confirmed attribution failure (`PUB-0113`/`SUT-019`) was found by external check.
3. **One scientific equation is wrong** (`FLD-EN-06` filtration, extra `/A`), plus two straightforward textual/rendering defects (`FLD-MA-02`, `FLD-PS-03`).
4. **One trend signal is unsupported as cited** (`TRD-0009`: both sources off-topic), and four more are weakly supported. Maturity labels frequently infer commercial or established-practice status from review or vendor language.
5. **Published counts are unreliable in places:** the freeze manifest reports 1,093 claim–source links where 1,301 exist; 30 field-document frontmatter count values are not reproducible from the registry.
6. **One numeric cross-field conflict is unregistered:** modern seawater RO energy (1.8 vs 2.5–4.0 vs 3.5–4.5 kWh m⁻³) across `FLD-SE-05` and `FLD-EN-07`.

The correct conclusion is **not** "the knowledge base is wrong". It is: **the scientific core is sound; the evidentiary and metadata superstructure needs controlled correction before the content is treated as verified.** No correction has been applied to the frozen baseline. All 33 proposed corrections (10 Category A, 20 Category B, 3 Category C) are in `08_CORRECTION_PACKAGE.jsonl` with `status: PROPOSED_NOT_INTEGRATED`.

---

## 2. Methodology and epistemic boundaries

- **Independence:** prior completion reports, validation results and source registries were treated as objects of audit, never as proof. Counts were recomputed from files; checksums were recomputed; external sources were consulted where a specific statement required it.
- **Coverage vs depth:** every record in every stated category was examined (coverage 100%); this is explicitly **not** the same as full-text verification of every source (depth reported below).
- **Evidence tiers used:** full-text confirmation; publisher page/metadata + abstract; CrossRef metadata; registry metadata only; official/institutional source; vendor/`INDUSTRY_CLAIMED`; explicit evidence gap.
- **Distinctions preserved:** verified facts, derived values, literature-supported interpretations, inferences, assumptions, unverified claims and explicit gaps are kept separate throughout the deliverables.
- **No invented certainty:** where a source could not be opened, the status is inaccessible/unverifiable — not disproven. Where evidence was absent, the gap is retained.
- **No fabricated statistics:** no publication-growth rates, market shares, popularity rankings or professor rankings were produced.
- **External research:** CrossRef API via Python `urllib` with a polite User-Agent, plus publisher pages and institutional sources via web fetch/search. Exact URLs and access dates are recorded in the evidence files.

---

## 3. Quantitative results

### 3.1 Coverage and verification depth

| Category | Reviewed / total | Coverage | Verification depth |
|---|---:|---:|---|
| Field documents | 67 / 67 | 100% | Scientific-core review of every field (equations, assumptions, units, quantitative statements, scope, status); full-text spot checks on 9 flagged items |
| Claims | 1000 / 1000 | 100% | Registry evidence-quality review of every claim; full-text/publisher verification of ~8 high-priority claims; 1,301 claim–source links resolved |
| Sources | 516 / 516 | 100% | CrossRef metadata verification; see `04_SOURCE_BIBLIOGRAPHIC_AUDIT.csv` for per-source results and depth |
| Faculty records | 101 / 101 | 100% | Structural + metadata; 10 targeted external DOI checks |
| Publications | 219 / 219 | 100% | DOI/title/year/attribution structural check; limited external verification |
| Faculty–field mappings | 488 / 488 | 100% | Tier ↔ evidence-strength ↔ source coherence |
| Trend signals | 22 / 22 | 100% | Source-resolution and maturity review; 9 external verification checks |
| Relations | 585 / 585 | 100% | Referential integrity and predicate consistency |
| Issues | 30 / 30 | 100% | Reconciliation with fields, claims and sources |
| Cross-dataset relationships | 4,632 checked | 100% | Referential integrity across fields, subfields, claims, sources, trends, faculty, publications, issues |

**A script that checks formatting, IDs, DOI syntax or URL availability does not count as a scientific content audit.** This audit used such checks only as a foundation; each field's scientific content was read and evaluated, and each claim's evidence quality was individually classified.

### 3.2 Findings by count

| Measure | Count |
|---|---:|
| Confirmed errors (Category A) | 10 correction records |
| Important qualifications needed (Category B) | 20 correction records |
| Unresolved / insufficient evidence (Category C) | 3 grouped correction records |
| Total proposed corrections | 33 |
| Sources with a real DOI | 379 of 516 (137 placeholders) |
| Sources resolved in CrossRef | 374 |
| Sources returning CrossRef 404 but resolving via doi.org | 5 (not disproven) |
| Title mismatches (27; 26 cosmetic qualifiers, 1 substantive) | 27 |
| Year mismatches | 7 |
| No author-surname overlap with CrossRef | 40 |
| Real duplicate DOIs | 0 |
| Near-duplicate title pairs | 4 pairs (8 sources) |
| Weak verification-status sources | 37 |
| Claims `VERIFIED_WITH_QUALIFICATIONS` | 729 |
| Claims `PARTIALLY_SUPPORTED` | 255 |
| Claims `UNVERIFIABLE` | 9 |
| Claims `UNSUPPORTED` | 7 |
| Claims `CONTRADICTED` | 0 |
| Claims `OUTDATED` | 0 (one time-qualified count required restored wording) |
| Claims with no source | 16 |
| Claims with HIGH confidence but low-quality support (registry flag) | 191 |
| Claims with weak/no-full-text support (registry flag, broader rule) | 262 |
| Claims with numeric statement and vague locator | 196 |
| Confirmed scientific equation errors | 1 |
| Confirmed textual / rendering defects | 2 |
| Confirmed cross-field numeric conflicts | 1 (unregistered) |
| Unregistered contradictions preserved correctly in register | 0 (all major ones registered) |
| Field frontmatter count mismatches | 30 |
| Dangling references in relations / claims / sources / trends / mappings | 0 |
| Faculty–field mappings flagged weak-signal | 75 |
| Faculty with no publications | 4 |
| Faculty with no profile URL | 55 |
| Publications with placeholder DOI | 123 |
| Publications with missing year | 13 |
| Publications without real author names | 219 |
| Confirmed publication attribution failure | 1 |
| Trend signals unsupported / weakly supported | 1 / 4 |
| Trend signals supported with qualifications | 12 |
| Trend signals fully supported | 5 |
| Inaccessible sources (CrossRef 404) | 5 — all resolve via doi.org; marked `UNVERIFIABLE`, not disproven |
| Unresolved issues recorded | see `09_UNRESOLVED_ISSUES_REGISTER.md` (8 sections) |

### 3.3 Trend classification

`SUPPORTED` 5 · `SUPPORTED_WITH_QUALIFICATIONS` 12 · `WEAKLY_SUPPORTED` 4 · `UNSUPPORTED` 1 · `CONTRADICTED` 0 · `UNVERIFIABLE` 0.

### 3.4 Scientific classification of 67 fields

`PASS` 46 · `PASS_WITH_QUALIFICATIONS` 13 · `NEEDS_CORRECTION` 8 (5 qualification-level, 2 textual/rendering, 1 equation) · `INCOMPLETE` 0 · `BLOCKED` 0.
*Exact per-field statuses and reasons are in `02_SCIENTIFIC_CONTENT_AUDIT.md`.*

---

## 4. What is verified

- All 90 baseline checksums; project inventory and all five coverage statistics.
- Scientific foundations of all 67 fields: governing equations, variable definitions, units, assumptions and boundary conditions are correct in the great majority of cases. Specific checks passed include Navier–Stokes, Darcy and multiphase flow, Peng–Robinson EOS form, Ergun equation, BET isotherm and linearisation, Flory–Huggins and Flory–Rehner, power number and Froude scaling, Kalman filtering, LOPA, Gaussian plume, Higuchi, van't Hoff, KKT conditions and Bellman optimality.
- The 2019 RSC biocatalysis review full text confirms the 2.5 kg lipase / 1 t oil / 60 min / 50 °C statement (`CLM-RE00034`).
- The 2022 *Metabolic Engineering* 1,3-propanediol paper exists with matching title, authors, year and DOI (`CLM-BI00173`, abstract-level values).
- Referential integrity of 4,632 cross-dataset relationships with zero dangling endpoints.
- Contradiction preservation: Haber–Bosch conditions, asphaltene structure, Ro vs biomarkers, impeller scale-up exponents, solution–diffusion debate and waste-treatment denominators are all genuinely preserved rather than silently resolved.
- Distinction between research, pilot, established practice and commercial deployment is generally well handled; `FLD-SE-09` is an exemplar.

## 5. What is wrong

1. `FLD-EN-06` filtration equation (dimensional error).
2. `FLD-MA-02` corrupted sentence; `FLD-PS-03` broken TeX delimiters.
3. `SRC-RE0023` missing DOI/authors although available on the publisher page.
4. Freeze manifest and site meta claim 1,093 claim–source links; actual 1,301.
5. 30 field-document frontmatter count values not reproducible from the registry.
6. `FLD-BI-05` dropped the "at the time of publication" qualifier from a 2021 therapeutic count.
7. `FLD-SE-05` vs `FLD-EN-07` RO energy figures presented without reconciled boundaries.
8. `TRD-0009` cites two off-topic sources; `TRD-0016`, `TRD-0007`, `TRD-0015` have off-topic/uncited material.
9. `PUB-0113` attribution to `SUT-019` contradicted by CrossRef author list.
10. `SRC-EN0052` access year used as publication year.
11. Bibliographic metadata defects: `SRC-TF0002` 1967 vs 2000 (edition/reissue), `SRC-PS0011` 2001 vs 2010 plus zero author overlap, `SRC-SE0010` 1997 vs 1992, `SRC-PS0025` 1999 vs 1995, and `SRC-EN0057` English vs Spanish title (similarity 0.542).
12. 137 source records and 123 publication records use `DOI_NOT_AVAILABLE` as if it were a value; 37 sources carry weak verification statuses used as support for precise claims.

## 6. What remains uncertain

- Whether the 255 partially supported claims are *true* — the audit established weak anchoring, not falsity. Full-text retrieval is required.
- Whether the 74 weak PRIMARY mappings are correct — structural coherence was confirmed; evidential sufficiency was not.
- Identity attribution for 77 common-name faculty/publication cases and for all 219 publications lacking author lists.
- `FLD-PI-07`'s apparent-permeability expression validity regime.
- Inaccessible bibliographic records (exact list in deliverable 04): these are **not** treated as false.
- All records in `09_UNRESOLVED_ISSUES_REGISTER.md`.

---

## 7. Limitations

1. **Not a full-text audit of every source.** 516 sources were metadata-verified; full text was opened only where a specific claim needed it (notably `SRC-RE0023`, `SRC-RE0008`, `SRC-BI0061`, `SRC-EN0058`, `SRC-RE0042` context). Claims marked `PARTIALLY_SUPPORTED` may be correct; they are not verified.
2. **Paywalled sources** could not always be opened; metadata-only status is reported as such.
3. **Faculty verification** was structural and metadata-level; only 10 external checks were performed. Author names absent from 219 publication records make deeper attribution impossible from the data itself.
4. **No new taxonomy, trend generation, faculty assignment or website integration** was performed, by design.
5. **The parent project and frozen baseline were not modified.** All corrections are proposals.
6. This audit evaluates internal and published scientific/bibliographic support; it does not experimentally reproduce laboratory results.

---

## 8. Recommendations for the next stage

1. Integrate only Category A corrections after independent review; they are mechanically verifiable and low-risk.
2. For Category B, require source-level confirmation before changing claim confidence; use the row-level actions in `03_CLAIM_LEVEL_AUDIT.csv`.
3. Restore author lists and real DOIs for the 219 publications before treating any faculty–field mapping as verified.
4. Replace `TRD-0009` citations and re-audit the four weakly supported trend signals.
5. Register the RO energy conflict as a new contradiction issue with explicit system boundaries.
6. Define and recompute the 30 frontmatter count mismatches and the freeze-manifest link count; do not silently overwrite frozen files — apply through a versioned integration.
7. Do **not** treat `status: COMPLETE` or `claim_type: VERIFIED_FACT` as audit outcomes; expose the distinction in the published site.
8. Website review and integration belong to the next stage, not this one.

---

## 9. Safeguard confirmation

| Safeguard | Confirmed |
|---|---|
| Phase 3 frozen baseline preserved | Yes — 90/90 checksums match; no writes to frozen files |
| Parent project read-only | Yes |
| Taxonomy structure and field IDs unchanged | Yes |
| No invented references, DOIs, numbers, affiliations or claims | Yes |
| Absence of evidence not treated as evidence of absence | Yes |
| Uncertain information not replaced by plausible estimates | Yes |
| Existing sources not accepted merely because registered | Yes |
| Inaccessible sources not rejected as disproven | Yes |
| Verified / derived / interpreted / inferred / assumed / unverified / gap distinctions preserved | Yes |
| Every proposed correction traceable with evidence | Yes — `08_CORRECTION_PACKAGE.jsonl` |
| `UNVERIFIED` used where evidence insufficient | Yes |
| Website, components, styles, routes, build config unchanged | Yes |

**STOP condition:** inventory reconciled; all in-scope records examined to reported depth; findings traceable to individual records; confirmed errors separated from uncertainty; correction package prepared; baseline intact; parent unchanged. **No corrections integrated.**
