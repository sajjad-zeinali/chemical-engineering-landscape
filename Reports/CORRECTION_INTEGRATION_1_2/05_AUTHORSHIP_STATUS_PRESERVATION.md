# 05 — Authorship Status Preservation (Stage D)

**Correction:** `PC-0010` (`CATEGORY_B_IMPORTANT`)
**Defect:** `derived/publications.json` contained 0/219 records with `authorship_status`, so any consumer of the derived layer could display provisional authorship as verified.

---

## 1. Canonical schema (unchanged)

`publications/publications.json` already carries the authoritative fields: `authorship_status`, `doi_status`, `authorship_verification_date`, `authorship_source_url`, `candidate_doi_from_title_search`, `authorship_note`, `verified_title`, `verified_year`, plus the original `authors` string. No new terminology was introduced.

## 2. Applied transformation

For all 219 derived publication records, the eight canonical fields were copied verbatim from the matching canonical record by publication ID; the original `authors` string was preserved exactly (no inference, no fabrication). A provenance field `authorship_provenance` records the copy. Records missing a canonical status would receive the explicit `AUTHORSHIP_STATUS_NOT_RECORDED` state — none occurred (219/219 had a canonical status). A new `derived/publication_authorship_summary.json` exposes the distribution.

**Result: 219 derived records updated; 0 author strings invented; 0 statuses guessed.**

## 3. Recalculated counts (not forced)

| `authorship_status` | Count |
|---|---:|
| `AUTHORSHIP_VERIFIED` | 144 |
| `AUTHORSHIP_PARTIALLY_VERIFIED` | 40 |
| `PLACEHOLDER_DOI_CONFIRMED` | 20 |
| `AUTHORSHIP_AMBIGUOUS` | 7 |
| `AUTHORSHIP_UNVERIFIABLE` | 5 |
| `PUBLICATION_IDENTITY_UNVERIFIED` | 3 |

These match the Stage 5.1 baseline exactly. 184 records have an author string; 35 do not. DOI status: 96 `REAL_DOI`, 123 `PLACEHOLDER_DOI_CONFIRMED`.

`AUTHORSHIP_VERIFIED` continues to mean CrossRef name-token overlap, **not** full-text proof; the status name is retained to preserve compatibility with historical releases, with the qualification documented here and in `STATUS_SEMANTICS.md`.

## 4. Validation

`_test_authorship.py <release_dir>` asserts: 219 canonical and 219 derived records; every derived record has an allowed explicit `authorship_status`; derived status equals canonical; author strings preserved exactly.

- `CONTENT-RELEASE-1.1` → **FAIL** (negative control).
- Working copy / release 1.2 → **PASS**.

## 5. Limitations

- Propagating a status does not upgrade its evidential weight; 75 publications remain non-verified by design.
- The separate `Site/src/data` build path reads canonical `Data/publications.json` (not this derived file), so a future website migration must use the release's canonical records with these statuses; this stage does not perform that migration.

**Evidence:** `_d1_authorship.py`, `_d_changes.jsonl`, `_d_summary.json`, `derived/publication_authorship_summary.json`, `_test_authorship.py`.
