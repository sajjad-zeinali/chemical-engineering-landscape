# Validation Results — Iteration 8.2

**Project:** Chemical Engineering Research Landscape  
**Iteration:** 8.2  
**Date:** 2026-12-17

---

## 11. Validation results

Validation was targeted at the actual changes (Release 1.5 data + Builder repoint + website regeneration), not a full-project re-scan.

### A. Release 1.5 manifest integrity (independently recomputed)

| Check | Result |
|---|---|
| Manifest entries | 133 |
| `file_count` field | 133 |
| Files present on disk | 133 |
| Missing files | 0 |
| SHA-256 mismatches | 0 |
| `MANIFEST_SELF_SHA256.txt` == SHA-256 of `RELEASE_MANIFEST.json` | Yes (`e3a76ae6…deb4a`) |
| 1.4→1.5 changed files | 11 (all intended: 5 metadata + 6 taxonomy) |
| Files added/removed | 0 / 0 |

### B. Releases 1.2, 1.3, 1.4 preserved (independently re-verified)

| Release | Entries | Missing | Mismatches | Self-consistent |
|---|---|---|---|---|
| CONTENT-RELEASE-1.2 | 133 | 0 | 0 | Yes |
| CONTENT-RELEASE-1.3 | 133 | 0 | 0 | Yes |
| CONTENT-RELEASE-1.4 | 133 | 0 | 0 | Yes |

### C. All six aliases and their targets

Verified (parsing `sources.json`): each alias → exactly one distinct primary, each primary has `REAL_DOI`, no collisions/chains/duplicates/missing targets (full details in `ALIAS_ARCHITECTURE_AND_MAPPING.md`).

### D. Alias uniqueness, collision, cycle, missing-target detection

- Alias IDs that are also primary IDs: **none**
- Alias chains: **none**
- Duplicate aliases (claimed by multiple primaries): **none**
- Missing alias targets: **none** (all 6 primaries exist)

### E. All 21 reconstructed relationships — final classification

All 21 = **A — Safe normalization** (alias → canonical primary ID added to `source_ids`). No duplication (no primary ID already present in any record). All topically defensible (source title matches topic/question). Verified present in both canonical and split taxonomy files in Release 1.5, and in derived site data (`Site/src/data/topics.json`, `questions.json`).

### F. No unintended restoration of invalid relationships

Every restored relationship was individually examined (record name/statement vs. source title) and classified. None restored that lacked topical defensibility.

### G. No unresolved references introduced

- Builder discovery graph: **0 skipped edges** (all `source_ids` in taxonomy resolve to primary IDs in `sources.json`)
- All 6 primary targets now have topic/question discovery edges (e.g., SRC-RE0019 → 5 edges, SRC-RE0024 → 10 edges, SRC-BI0056 → 4 edges)
- Zero active alias references remain anywhere in Release 1.5 outside source definitions and documentation

### H. Canonical/split taxonomy consistency

Canonical `topics.json`/`questions.json` and splits `topics_BI/MA/PI/RE.json` all updated consistently with the same 21 primary-ID restorations.

### I. Correct source resolution in the Builder

`Scripts/build_website_data.py` now reads only `CONTENT-RELEASE-1.5/` (RELEASE + RELEASE_ID + all 8 hardcoded strings updated). Integrity gate passed (133 files verified before writing).

### J. Release manifest & checksum integrity

Release 1.5 manifest self-consistent (manifest SHA-256 == `MANIFEST_SELF_SHA256.txt`). All 4 releases (1.2–1.5) individually verified.

### K. Website regeneration & regression checks

- `build_website_data.py` ran against 1.5: 23 site data files, 2,959 search entries, 2,959 discovery nodes, 14,179 edges, 0 skipped edges.
- `npm.cmd run build` (Astro): **2,960 pages, 0 errors, 30.82s**.
- Site-wide math scan: **0 `katex-error`, 0 raw `$$`** (unchanged from Iteration 8; no regression).
- `meta.release_id = CONTENT-RELEASE-1.5`; `meta.data_source = Data/Releases/CONTENT-RELEASE-1.5/`; `audit_semantics.release = CONTENT-RELEASE-1.5`.
- Built topic pages (TOP-BI-06, TOP-BI-27, TOP-MA-01, TOP-MA-29, TOP-PI-31, TOP-RE-08) verified to contain the restored primary source references.
- Total HTML pages: **2,960** (matches Iteration 8).

### Overall validation result

**`PASS`** — all targeted checks pass. Release 1.5 is internally consistent, the 21 provenance relationships are restored and resolvable, the website consistently uses Release 1.5, and no regressions were introduced.
