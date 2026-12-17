# 05 — Bibliographic and Evidence Issues (Stage C)

**Corpus:** 516 sources in `CONTENT-RELEASE-1.1/registry/sources.json`.
**Method:** registry-level classification of all 516 plus 125 live Crossref API queries and 19 doi.org resolution checks, cached in `_external_cache.json`. Publisher/institutional records were preferred where available; Crossref was not treated as sole authority.

---

## 1. Exact coverage

| Verification layer | Count | Depth |
|---|---:|---|
| Registry-level extraction (DOI presence, verification status, title/year/authors presence, claim/field usage, source-type inference) | 516 / 516 | full |
| Live Crossref API query | 125 | targeted subset (prior discrepancies, weak status, no-DOI, high-usage, numeric-anchor sources) |
| doi.org resolution | 19 | 5 special DOI-404 cases + 14 sampled |
| Publisher/institutional full-text reopening | not systematic | explicitly not done |
| `NOT_EXTERNALLY_REVERIFY` after registry classification | 255 | no live query — uncertainty retained |

**Do not read 516 as "516 individually re-fetched."** 125 were externally queried; the remaining 391 were classified from registry evidence only.

## 2. Results

| `new_status` | Count | Meaning |
|---|---:|---|
| `VERIFIED_EXTERNAL` | 67 | Crossref 200, title similarity ≥0.50, year/author consistent |
| `VERIFIED_WITH_DISCREPANCY` | 35 | Crossref 200 and similar title but year/author mismatch — treat as manifestation/metadata difference, **do not overwrite** |
| `DISCREPANCY_LOW_TITLE_SIMILARITY` | 18 | Crossref title similarity <0.50 — requires publisher check before display |
| `UNVERIFIABLE_CROSSREF_NOT_INDEXED` | 5 | Crossref 404 but DOI resolves via doi.org — not disproven |
| `NO_DOI_PLACEHOLDER` | 136 | `doi = DOI_NOT_AVAILABLE` at record level |
| `NOT_EXTERNALLY_REVERIFY` | 255 | registry-only classification |

### 2.1 The five special DOI cases (independently rechecked)

`SRC-MA0064`, `SRC-PI0025`, `SRC-PI0072`, `SRC-SE0020`, `SRC-SE0040` all return **Crossref 404**. doi.org resolution returned: 14 × HTTP 200, 4 × HTTP 403, 1 × HTTP 202 across the 19 checks. HTTP 403/202 are access responses, **not** evidence the sources are invalid. These five remain `UNVERIFIABLE_CROSSREF_NOT_INDEXED`; Stage 5.1's "CrossRef-unverified, not dead" treatment is confirmed.

### 2.2 Restored records

- `SRC-RE0023`: DOI `10.1039/C9RE00301K`, four authors and publisher were restored in the release; live Crossref confirms. `CORR-0004` independently confirmed.
- `SRC-EN0052`: access year `2026` replaced with `year: null` plus `access_date: 2026-12-12`. `CORR-0006`-family treatment confirmed; no DOI was invented.

### 2.3 Prior discrepancy records

Stage 5 flagged 27 title mismatches (26 cosmetic qualifiers, 1 substantive), 7 year mismatches, 40 author-surname non-overlaps, 37 weak verification statuses and 4 near-duplicate title pairs. Stage 5.1 documented the year/title anomalies (`SRC-TF0002`, `SRC-PS0011`, `SRC-PS0025`, `SRC-SE0010`, `SRC-EN0057`) as manifestation or language differences rather than overwriting them. This audit confirms those records were annotated in the release with `BIBLIO-ADJUDICATED (CORR-…)` notes and **original values retained**.

## 3. Issues discovered / retained

1. **Placeholder representation is still literal in the data (A5-002 / FC-056).** `sources.json` contains 136 `DOI_NOT_AVAILABLE` strings (137 in the original corpus; `SRC-RE0023` gained a real DOI), and `publications.json` contains 123. Stage 5.1 §5 says placeholders are "represented as missing values", but that is true only in the release notes, not in the records. This is an editorial/structural discrepancy with website consequences: a placeholder must never be displayed as if it were a DOI.
2. **18 sources have low Crossref title similarity (<0.50)** and 35 have year/author mismatches. These are registered as discrepancies, not silently normalized.
3. **Weak-status sources anchoring precise claims** remain the central evidence weakness: bibliographic verification confirms that a document exists and is on-topic, but does not supply page/table anchors for exact numbers (see Stage B).
4. **Access failures** (Crossref 404, doi.org 403/202, rate limits) are recorded as access outcomes; none was treated as disproof.

## 4. Source-type coverage

Inferred categories include primary/publisher journal articles, reviews, institutional/government reports, standards/guidelines, books/chapters, and industrial/vendor documentation. Vendor-derived records are labelled `INDUSTRY_CLAIMED` upstream and must retain that label on display. No source category was upgraded merely because its title sounds authoritative.

## 5. Limitations

- No systematic publisher full-text reopening; 391 sources had no live query in this stage.
- Title similarity is a lexical heuristic; a low score is a prompt for human review, not proof of a wrong record.
- Author-surname matching is not identity proof, especially for common names.
- All bibliographic disagreements are recorded with confidence; no record was auto-replaced.

**Deliverables:** `04_SOURCE_REVERIFICATION.csv` (516 rows), `_c_summary.json`, `_c_findings.jsonl`, `_external_cache.json`, `_fetch_external.py`.
