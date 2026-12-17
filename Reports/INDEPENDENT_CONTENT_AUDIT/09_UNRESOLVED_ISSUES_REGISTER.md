# 09 — Unresolved, Inaccessible, Ambiguous and Insufficiently Supported Records

This register preserves uncertainty. An issue listed here is **not** resolved by this audit and must not be filled with a plausible estimate. Categories: `UNRESOLVED` (evidence genuinely absent or conflicting), `INACCESSIBLE` (source could not be opened; not disproven), `AMBIGUOUS` (identity or attribution uncertain), `QUALIFICATION_NEEDED` (evidence exists but the statement is too strong).

## 1. Claims with no source (16)

Nine are explicit `NO_CITABLE_DATA_FOUND` gap records and are correctly preserved: `CLM-BI00022`, `CLM-BI00044`, `CLM-BI00062`, `CLM-BI00089`, `CLM-BI00112`, `CLM-BI00130`, `CLM-BI00147`, `CLM-BI00148`, `CLM-PI00052`.
Seven are assumptions or interpretations with no evidential anchoring: `CLM-BI00097` (Higuchi form — equation is standard and separately sourced in the same field, but this row is unanchored), `CLM-EM00007` (taxonomy boundary rule), `CLM-EM00054` (normative importance statement), `CLM-MA00060`, `CLM-MA00083`, `CLM-MA00084`, `CLM-MA00085` (subfield existence records with no dedicated source).

**Status:** `UNRESOLVED` / `UNSUPPORTED` as labelled. Action: retain; do not assign sources by guesswork.

## 2. Claims downgraded to PARTIALLY_SUPPORTED (255)

Dominant pattern: precise quantitative values backed only by `VERIFIED_CROSSREF_METADATA` or other metadata-level statuses with locators such as "Publisher abstract" and no page/table/section anchor. The clearest cluster is the mAb-purification set `CLM-BI00164`–`CLM-BI00172`, plus `CLM-BI00153`, `CLM-BI00193`, `CLM-BI00174`, `CLM-BI00166`, `CLM-BI00004`, `CLM-PS00001`, `CLM-MA00066`, `CLM-EM00012`.

`CLM-BI00193` is additionally **internally inconsistent**: its locator claims "full text" while the source verification status is metadata-only.
**Status:** `QUALIFICATION_NEEDED`. Action: downgrade confidence; seek full-text anchors; do not delete claims.

## 3. Scientific / numeric uncertainty

| Issue | Entity | Type | Note |
|---|---|---|---|
| Apparent-permeability form `k_app = k∞(1+b/p)` has no stated derivation or validity regime | `FLD-PI-07` | `UNRESOLVED` | Not replaced with a plausible alternative |
| Modern seawater RO specific energy: 1.8 vs 2.5–4.0 vs 3.5–4.5 kWh m⁻³ | `FLD-SE-05`, `FLD-EN-07` | `QUALIFICATION_NEEDED` | Different/unstated system boundaries; not registered as a contradiction |
| Plasma-catalysis conversions "above thermal equilibrium" | `FLD-RE-03`, `CLM-RE00027` | `QUALIFICATION_NEEDED` | Review-cited, system-specific, contested; counter-source registered but not carried into the number |
| "13 approved liposome/lipid therapeutics" | `FLD-BI-05`, `CLM-BI00183` | `QUALIFICATION_NEEDED` | Claim says "at the time of publication" (2021); field prose drops it |
| Green-hydrogen commodity scenario | `FLD-EN-02` | `QUALIFICATION_NEEDED` | Agency scenario, not observed outcome |
| Catalyst market USD 34.1 bn / USD 433 m | `FLD-RE-02` | `QUALIFICATION_NEEDED` | Commissioned market study, not independent measurement |
| PNIPAM LCST ~32 °C | `FLD-MA-06`, `CLM-MA00066` | `QUALIFICATION_NEEDED` | Value correct in domain terms; one partial-bibliographic source |
| ASU capacity/power figures | `FLD-SE-09` | `QUALIFICATION_NEEDED` | Already labelled `INDUSTRY_CLAIMED`; no independent audit |
| Haber–Bosch conditions | `FLD-PI-08`, `ISS-0002` | `UNRESOLVED` (preserved) | Two source ranges retained deliberately |
| Asphaltene island/archipelago; Ro vs biomarkers | `FLD-PI-03`, `ISS-0003/0004` | `UNRESOLVED` (genuine open questions) | No consensus asserted |
| Impeller scale-up exponent disagreement | `FLD-SE-08`, `ISS-0005` | `UNRESOLVED` (preserved) | No full-scale validation |
| Solution–diffusion model debate | `FLD-SE-05`, `ISS-0006` | `UNRESOLVED` (preserved) | Regime-dependent validity |

## 4. Bibliographic uncertainty

- `SRC-RE0023`: DOI and authors missing in registry although available on publisher page → `QUALIFICATION_NEEDED` / category A correction prepared.
- `SRC-EN0052`: publication year replaced by access year on a live page → `AMBIGUOUS`; correction prepared.
- `ISS-0014`: `SRC-RE0020` is a retired alias; reference is intentional provenance, **not** an error.
- 123 publications with `DOI_NOT_AVAILABLE` placeholder and 13 with missing year → `UNRESOLVED`.
- **Five sources are not indexed in CrossRef** (HTTP 404): `SRC-MA0064`, `SRC-PI0025`, `SRC-PI0072`, `SRC-SE0020`, `SRC-SE0040`. Supplementary `doi.org` HEAD checks show all five resolve to live publisher/journal pages. Their metadata is therefore CrossRef-unverified, **not disproven**. Exact URLs are in `_evidence/source_biblio_check.json`.
- 27 title mismatches (26 benign edition/chapter/translation qualifiers; `SRC-EN0057` substantive English/Spanish), 7 year mismatches (`SRC-TF0002` Δ33, `SRC-PS0011` Δ9, `SRC-SE0010` Δ5, `SRC-PS0025` Δ4 among them), 40 author-surname no-overlaps, 4 near-duplicate title pairs and 137 DOI placeholders are enumerated per source in `04_SOURCE_BIBLIOGRAPHIC_AUDIT.csv`.
- Duplicate/near-duplicate source records identified by the bibliographic audit are listed there; the contradiction register documents five cross-domain duplicates that were canonicalized with retired aliases retained. Zero real duplicate DOIs were found.
- 37 weak verification-status sources (`SEARCH_SNIPPET`, `VENDOR_CLAIM`, `LEAD_ONLY`, `NO_DOI`, `DOI_INFERRED`, `PARTIAL_*`) are not treated as proof of their assigned claims.

## 5. Faculty and publication uncertainty

| Issue | Scope | Type |
|---|---|---|
| 219 publications have no real author names | all | `UNRESOLVED` — author-level attribution unverifiable |
| `PUB-0113` linked to `SUT-019` but author list excludes both name tokens | 1 | `AMBIGUOUS` — likely erroneous, not proven |
| 74 PRIMARY mappings resting on a single placeholder-DOI publication | 74 links | `QUALIFICATION_NEEDED` |
| 62 publications reused across multiple PRIMARY fields | 62 | `QUALIFICATION_NEEDED` |
| 77 common-name identity flags | 77 | `AMBIGUOUS` — `UNVERIFIED`, not disproof |
| `PUB-0198` year 2025 vs CrossRef 2026 | 1 | `AMBIGUOUS` — minor |
| 55 faculty without profile URL | 55 | `UNRESOLVED` — no profile-level verification |
| 4 faculty without publications (`UT-035`, `SUT-001`, `SUT-007`, `SUT-012`) | 4 | `UNRESOLVED` — no default field assignment |
| 13 missing-year publication IDs | 13 | `UNRESOLVED` |

## 6. Trend uncertainty

- `TRD-0009`: `UNSUPPORTED` as cited (off-topic sources) → correction prepared; no conclusion drawn about the underlying practice itself beyond "not supported by the cited evidence".
- `TRD-0007`, `TRD-0015`, `TRD-0016`: `WEAKLY_SUPPORTED` due to off-topic or uncited material.
- `TRD-0001`, `TRD-0019`, `TRD-0022`: "recent" includes pre-2020 landmark sources.
- `TRD-0003`, `TRD-0005`, `TRD-0010`, `TRD-0011`, `TRD-0018`, `TRD-0020`: commercial/pilot maturity inferred from review or vendor language.
- No trend was contradicted by its sources; absence of counterevidence is not treated as proof.

## 7. Structural / metadata uncertainty

- 30 field-document frontmatter `claim_count`/`source_count` values not reproducible from the registry under a single definition → `UNRESOLVED`.
- Freeze manifest `claim_source_links: 1093` vs actual 1301 → confirmed error, correction prepared (not applied to frozen file).
- 585 relations have empty `evidence` arrays → treated as undocumented assertions.
- 15 contradiction-register `affected_entity` values are aggregate descriptions rather than IDs → intentional, but not machine-resolvable.
- Website field documents differ from canonical taxonomy field documents for several fields → recorded in inventory; website not audited or modified.

## 8. Explicit non-findings

The following were checked and found **not** to be issues; they are listed to prevent future re-litigation:
- No duplicate canonical faculty names or duplicate publication titles.
- No implausible publication years.
- No dangling claim targets, claim sources, source fields, trend sources, trend fields, faculty-field links or publication links.
- No invalid relation endpoint.
- No fabricated field or DOI value detected in the field-document equations (the single equation defect is a dimensional error, not an invented law).
- All five coverage statistics independently confirmed.
