# 08 — DOI Status Normalization (Stage F)

**Correction:** `PC-0007` (`CATEGORY_B_IMPORTANT`)
**Scope:** all 516 source records + 219 canonical publications + 219 derived publications.

---

## 1. Existing vocabulary reused

The release already used `REAL_DOI` and `PLACEHOLDER_DOI_CONFIRMED` in publication records, and `DOI_NOT_AVAILABLE` as a literal string. No competing terminology was invented for the canonical values. The structured states are:

| Status | Meaning |
|---|---|
| `REAL_DOI` | A DOI string is present in the record |
| `DOI_NOT_VERIFIED` | DOI present but not indexed in Crossref (HTTP 404) while doi.org resolves — not disproven |
| `DOI_NOT_AVAILABLE` | No DOI exists for this record; legacy literal placeholder preserved for provenance |

## 2. Representation policy (backward compatible)

For every source:

- `doi` — **retained verbatim**, including the legacy literal `DOI_NOT_AVAILABLE` (provenance preserved);
- `doi_value` — `null` when no DOI, otherwise the DOI string (scripts should use this field as the identifier);
- `doi_status` — one of the three structured states above;
- `doi_legacy_value` — the original placeholder string where applicable.

For publications (canonical and derived):

- `doi` — retained verbatim;
- `doi_value` — `null` or DOI string;
- `doi_status` — original canonical value unchanged (`REAL_DOI` / `PLACEHOLDER_DOI_CONFIRMED`);
- `doi_status_normalized` — `REAL_DOI` or `DOI_NOT_AVAILABLE`;
- `doi_legacy_value` — preserved placeholder string where applicable.

Per-domain source copies were synchronized from the master source records.

## 3. Recalculated counts

| Layer | Structured status | Count |
|---|---|---:|
| Sources (516) | `REAL_DOI` | 375 |
| Sources | `DOI_NOT_AVAILABLE` | 136 |
| Sources | `DOI_NOT_VERIFIED` (5 CrossRef-404 cases) | 5 |
| Publications (219, canonical and derived) | `REAL_DOI` | 96 |
| Publications | `DOI_NOT_AVAILABLE` | 123 |

No DOI was fabricated, no placeholder was converted into a DOI, and no source URL or publisher identifier was changed.

## 4. Validation

`_test_doi.py <release_dir>` checks all 516 sources for an allowed `doi_status`, null `doi_value` for unavailable DOIs, non-null `doi_value` for real DOIs, correct classification of legacy placeholders, and harmonized publication statuses in both layers.

- `CONTENT-RELEASE-1.1` → **FAIL** (negative control, no structured statuses).
- Working copy / release 1.2 → **PASS**.

## 5. Limitations

- `DOI_NOT_VERIFIED` does not assert a DOI is invalid; it records that Crossref does not index it while doi.org resolves.
- `PLACEHOLDER_DOI_CONFIRMED` is retained in publication records for historical compatibility; consumers must use `doi_status_normalized`/`doi_value`, not the legacy `doi` string, to decide whether a DOI exists.

**Evidence:** `_f1_doi.py`, `_f_changes.jsonl` (141 changes: 136 placeholders + 5 unverified DOIs), `derived/doi_status_summary.json`, `_test_doi.py`.
