# Alias Registry Architecture & Six-Alias Mapping — Iteration 8.2

**Project:** Chemical Engineering Research Landscape  
**Iteration:** 8.2  
**Date:** 2026-12-17

---

## 3. Alias registry architecture

### Source registry schema

`Data/Releases/CONTENT-RELEASE-1.4/registry/sources.json` is a JSON list of 516 source records. Each record has these fields:

`id, tier, title, authors_or_org, year, doi, url, access_date, publisher, locator, verification_status, fields, doi_status, doi_value, aliases`

The `aliases` field is a list of alternative/source identifiers associated with the record. A primary record is identified by its `id`; alias IDs appear only inside the `aliases` array of a primary record.

### Is aliasing an intentional data model or legacy?

Aliasing appears to be an **intentional but lightly-governed** part of the data model:
- The schema explicitly reserves an `aliases` field on every source record.
- All six aliases in scope are declared inside exactly one primary record's `aliases` array (no duplicates, no chains).
- `CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json` documents cross-domain duplicate sources (e.g., "Five cross-domain duplicate sources and one later duplicate DOI (SRC-BI0056/SRC-RE0020) were registered under two IDs"), confirming the project knowingly registers the same document under multiple IDs in some cases.

However, aliasing is **not operationalized** in the read path:
- `Scripts/build_website_data.py` builds `source_by_id = {s["id"]: s}` (line 501), keyed on primary IDs only.
- All graph edges and discovery-index lookups resolve `source_ids` against `source_by_id`.
- Consequently, an alias ID placed in a `source_ids` array would be **unresolvable** (skipped as a discovery edge), even though the underlying source is real and verified.

### Architectural risks examined

| Risk | Result |
|---|---|
| Duplicate aliases (one alias claimed by multiple primaries) | **None** — each of the 6 aliases is claimed by exactly one primary |
| Alias colliding with a primary ID | **None** — no alias ID is itself a primary `id` |
| Alias chains (alias → primary → alias) | **None** — all 6 primaries are not themselves aliases |
| Missing alias targets | **None** — all 6 alias targets (primaries) exist in `sources.json` |
| Multiple aliases → one primary | **Not present** in scope (each alias → distinct primary) |
| Primary IDs referenced via aliases | **Not present** — no primary ID is itself an alias |
| Validator detects unresolved aliases | **No** — the Builder silently skips unresolvable discovery edges (`add_discovery_edge` checks `dst not in discovery_nodes`) |
| Builder/validator/website use consistent source resolution | **Yes** — all use primary-ID-only `source_by_id`; no alias resolution anywhere |

### Minimum robust architectural correction

The smallest robust fix consistent with the project's data model is **normalization**: rewrite alias IDs in authoritative `source_ids` arrays to their canonical primary IDs. This:
- Works with the existing primary-ID-only `source_by_id` lookup (no code change needed for correctness)
- Preserves traceability (the real source is still cited)
- Introduces no new complexity (no alias-resolution layer)
- Matches the project's stated preference: "Prefer canonical primary IDs in authoritative relationships"

A defensive validation check (reject/flag unresolvable `source_ids`) was considered but deemed out of scope for this focused iteration; the current data contains zero active alias references after normalization.

---

## 4. Complete six-alias mapping

All six aliases verified against `registry/sources.json` (Release 1.4/1.5). Each maps to exactly one distinct primary record with a `REAL_DOI`.

| # | Alias | Primary ID | Primary title | Year | DOI | DOI status | Primary `fields` |
|---|---|---|---|---|---|---|---|
| 1 | SRC-BI0010 | SRC-RE0019 | Industrial applications of immobilized enzymes - A review | 2019 | 10.1016/j.mcat.2019.110607 | REAL_DOI | [FLD-RE-04] |
| 2 | SRC-BI0040 | SRC-EM0013 | Microfluidic organs-on-chips | 2014 | 10.1038/nbt.2989 | REAL_DOI | [FLD-EM-03, FLD-EM-04] |
| 3 | SRC-MA0001 | SRC-RE0024 | Principles of Polymerization, 4th Edition | 2004 | 10.1002/047147875X | REAL_DOI | [FLD-RE-06] |
| 4 | SRC-MA0034 | SRC-EM0016 | Triboelectric nanogenerators as new energy technology… | 2013 | 10.1021/nn404614z | REAL_DOI | [FLD-EM-04] |
| 5 | SRC-PI0067 | SRC-SE0022 | Solvent extraction: the coordination chemistry behind extractive metallurgy | 2014 | 10.1039/C3CS60275C | REAL_DOI | [FLD-SE-03] |
| 6 | SRC-RE0020 | SRC-BI0056 | New frontiers in enzyme immobilisation: robust biocatalysts… | 2021 | 10.1039/d1cs00015b | REAL_DOI | [FLD-BI-02, FLD-RE-04] |

**Verification notes:**
- No collisions, chains, duplicates, or missing targets (independently verified by parsing `sources.json`).
- SRC-RE0020 is explicitly documented in `CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json` as a duplicate registration of SRC-BI0056 ("Same document registered in two domains").
- All six aliases appear **only** as alias definitions (in `sources.json` and the per-domain `sources_*.json` files) plus in documentation/correction records — **zero** active `source_ids` references to any alias exist anywhere in Release 1.4.
