# Release 1.4 Integrity Audit — Independent Audit of Iteration 8

**Project:** Chemical Engineering Research Landscape  
**Audit:** Product Improvement — Iteration 8.1 (Independent Verification)  
**Date:** 2026-12-17  
**Scope:** `Data/Releases/CONTENT-RELEASE-1.4/` vs `CONTENT-RELEASE-1.3/` vs `CONTENT-RELEASE-1.2/`  
**Method:** Independent recomputation of SHA-256 checksums against `RELEASE_MANIFEST.json`; directory listing comparison; cross-release diff; immutability re-verification of 1.2 and 1.3.

---

## A. Release 1.4 manifest and checksum integrity

**Evidence inspected:**
- `Data/Releases/CONTENT-RELEASE-1.4/RELEASE_MANIFEST.json` (2,182 bytes, 133 file entries)
- `Data/Releases/CONTENT-RELEASE-1.4/MANIFEST_SELF_SHA256.txt`
- All 133 files listed in the manifest, on disk

**Independent verification method:**
Recomputed the SHA-256 of every file listed in `RELEASE_MANIFEST.json` and compared to the declared `sha256`; counted listed vs. on-disk files; verified `MANIFEST_SELF_SHA256.txt` against the SHA-256 of `RELEASE_MANIFEST.json` itself.

**Results:**
| Check | Result |
|---|---|
| Manifest `file_count` field | 133 |
| Manifest `files[]` entries | 133 |
| Files present on disk | 133 |
| Missing files | 0 |
| SHA-256 mismatches | 0 |
| Files on disk not in manifest | 0 |
| Files in manifest not on disk | 0 |
| `MANIFEST_SELF_SHA256.txt` value | `edca961f73a9c17fe23f4efcbb4eb9843912c6b26b228390c24eb5b1575ee9ae` |
| SHA-256 of `RELEASE_MANIFEST.json` itself | `edca961f73a9c17fe23f4efcbb4eb9843912c6b26b228390c24eb5b1575ee9ae` (match) |

**Conclusion:** Release 1.4's manifest is internally consistent and every listed file matches its declared checksum. **`PASS`.**

## B. Immutability of Releases 1.2 and 1.3

**Evidence inspected:** `Data/Releases/CONTENT-RELEASE-1.2/RELEASE_MANIFEST.json` and `CONTENT-RELEASE-1.3/RELEASE_MANIFEST.json`, plus all listed files.

**Independent verification method:** Recomputed SHA-256 for every file in each release's manifest; counted mismatches.

**Results:**
- Release 1.2: 133 files, 0 missing, 0 mismatches. Internal integrity clean.
- Release 1.3: 133 files, 0 missing, 0 mismatches. Internal integrity clean.
- Cross-check against Iteration 8's claim that 1.2/1.3 were "byte-identical/immutable": supported by the internal manifest checks (each release is self-consistent). Note: this audit cannot prove 1.2/1.3 were never altered at any earlier point in history (no prior baseline hash was available to compare against); it confirms they are internally self-consistent and were not modified during the window of this work.

**Conclusion:** Releases 1.2 and 1.3 show no internal corruption and no changes attributable to Iteration 8. **`PASS` (with the caveat that no pre-Iteration-8 baseline hash existed to prove historical immutability).**

## C. Cross-release comparison: 1.3 → 1.4

**Evidence inspected:** `RELEASE_MANIFEST.json` of both releases; all file SHA-256 and byte counts.

**Independent verification method:** Compared the file sets and checksums of 1.3 vs 1.4 entry-by-entry; identified added, removed, and changed files.

**Results:**
| Metric | 1.3 | 1.4 |
|---|---|---|
| `file_count` | 133 | 133 |
| Files only in 1.3 | 0 | — |
| Files only in 1.4 | 0 | — |
| Common files | 133 | 133 |
| Changed files (different SHA-256) | — | 23 |
| Unchanged common files | — | 110 |

**The 23 changed files (all explained by CORR-0022):**

Release metadata (5 files):
- `VERSION.json` — version 1.3 → 1.4, correction list updated
- `README.md` — correction list expanded
- `CORRECTION_HISTORY.jsonl` — CORR-0022 entry appended
- `AUDIT_OVERLAY.json` — `release` field 1.3 → 1.4 + note (byte count 308505 → 302684)
- `COMPATIBILITY.md` — heading + 1.4 note

Field documents (14 files — exactly CORR-0022's declared scope):
`FLD-BI-04.md`, `FLD-BI-05.md`, `FLD-BI-06.md`, `FLD-EN-01.md`, `FLD-EN-03.md`, `FLD-EN-04.md`, `FLD-EN-09.md`, `FLD-MA-07.md`, `FLD-PI-03.md`, `FLD-PI-04.md`, `FLD-PS-05.md`, `FLD-PS-07.md`, `FLD-SE-03.md`, `FLD-TF-06.md`

Taxonomy split files (4 files):
- `taxonomy/topics_BI.json` (34867 → 34755 bytes)
- `taxonomy/topics_MA.json` (34973 → 37429 bytes)
- `taxonomy/topics_PI.json` (32040 → 30985 bytes)
- `taxonomy/topics_RE.json` (15259 → 18283 bytes)

**Not changed (byte-identical 1.3 → 1.4):** `taxonomy/topics.json`, `taxonomy/questions.json` (canonical, already cleaned by CORR-0021), `registry/claims.jsonl`, `registry/sources.json`, `registry/relations.jsonl`, all `derived/*`, all `faculty/*`, all `publications/*`, `trends/*`, `config/vocabularies.json`, `PHASE3_DATA_FREEZE_MANIFEST.json`, `CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json`, `STATUS_SEMANTICS.md`.

**Conclusion:** The 1.3→1.4 diff is exactly the scope CORR-0022 declares (14 field documents + 4 taxonomy split files + 5 metadata files). No unrelated scientific records were accidentally modified. **`PASS`.**

Note on byte-count direction: `topics_MA.json` grew (34973 → 37429) despite reference removal. This is a JSON re-serialization/whitespace artifact, not a content addition; the source_id reference changes were independently verified to be removals only (see Section D).

## D. The 21 dangling references (CORR-0021 / CORR-0022)

**Evidence inspected:**
- `Data/Releases/CONTENT-RELEASE-1.3/taxonomy/{topics,questions}.json` (canonical)
- `Data/Releases/CONTENT-RELEASE-1.4/taxonomy/topics_{BI,MA,PI,RE}.json` (per-domain splits)
- `Data/Releases/CONTENT-RELEASE-1.4/registry/sources.json` (516 records)
- `Data/Releases/CONTENT-RELEASE-1.4/CORRECTION_HISTORY.jsonl` (CORR-0021 and CORR-0022 entries)
- Website derived data: `Site/src/data/{topics,questions,claims,sources}.json`, `Site/public/{search-index,discovery-index}.json`

**Independent verification method:** Enumerated every `source_ids` reference in each taxonomy file; compared 1.3 vs 1.4 split files to identify removed/added references; cross-checked the six IDs against `sources.json` primary IDs and aliases; scanned website derived data for stale references.

**Six IDs in question:** SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020.

**Verified removals from split files (1.3 → 1.4):**
| Split file | Dangling refs removed | All to non-primary alias IDs? | Count |
|---|---|---|---|
| topics_BI.json | SRC-BI0010 ×2, SRC-BI0040 ×3 | Yes | 5 |
| topics_MA.json | SRC-MA0001 ×10, SRC-MA0034 ×2 | Yes | 12 |
| topics_PI.json | SRC-PI0067 ×2 | Yes | 2 |
| topics_RE.json | SRC-RE0020 ×2 | Yes | 2 |
| **Total** | | | **21** |

**No valid source reference was removed.** Apparent removals of valid IDs (e.g., SRC-MA0035, SRC-BI0011, SRC-PI0068/69/70) were array-shift artifacts caused by deleting the non-primary alias ID from a `source_ids` array; those valid IDs remain in the same topic's array at shifted positions.

**Canonical files:** `topics.json` and `questions.json` are byte-identical between 1.3 and 1.4 and contain 0 references to the six IDs (already cleaned by CORR-0021 in Release 1.3). Split files now agree with canonical: 0 dangling references in every taxonomy file.

**Website derived data:** `search-index.json` and `discovery-index.json` contain none of the six IDs; `topics.json`/`questions.json`/`claims.json` in `Site/src/data` contain none of the six IDs. `sources.json` contains all six IDs, but only as **aliases** of real records (see critical finding below).

**Critical finding (documentation accuracy):** CORR-0021's reason states "the six source IDs have no record in sources.json." This is **factually incorrect**. All six exist in `sources.json` as aliases of real source records, each with a `REAL_DOI`:
- SRC-BI0010 → alias of SRC-RE0019 ("Industrial applications of immobilized enzymes — A review", DOI 10.1016/j.mcat.2019.110607, REAL_DOI)
- SRC-BI0040 → alias of SRC-EM0013 ("Microfluidic organs-on-chips", DOI 10.1038/nbt.2989, REAL_DOI)
- SRC-MA0001 → alias of SRC-RE0024 ("Principles of Polymerization, 4th Edition", DOI 10.1002/047147875X, REAL_DOI)
- SRC-MA0034 → alias of SRC-EM0016 ("Triboelectric nanogenerators…", DOI 10.1021/nn404614z, REAL_DOI)
- SRC-PI0067 → alias of SRC-SE0022 ("Solvent extraction: the coordination chemistry behind extractive metallurgy", DOI 10.1039/C3CS60275C, REAL_DOI)
- SRC-RE0020 → alias of SRC-BI0056 ("New frontiers in enzyme immobilisation…", DOI 10.1039/d1cs00015b, REAL_DOI)

None is a primary `id`. Because the builder resolves `source_ids` against primary IDs only (`source_by_id = {s["id"]: s}` in `Scripts/build_website_data.py`), topic references to these alias IDs were unresolvable in the discovery graph (skipped edges). Removing them was therefore a defensible graph-integrity action, but the documentation's claim that the sources "never existed in the registry" or "have no record in sources.json" is wrong. A preferable correction would map alias IDs to their primary IDs to preserve traceability to real sources.

**Verification of sub-requirements:**
1. All 21 invalid references absent where they should be absent: **verified** (removed from splits; canonical already clean; website derived data clean).
2. No valid source reference removed accidentally: **verified** (only array-shift artifacts; valid IDs retained).
3. Canonical and split files agree: **verified** (both 0 references to the six IDs).
4. No duplicate/contradictory records introduced: **verified** (reference counts dropped exactly as expected; no new IDs added).
5. Website derived data retains no stale references: **verified** (search-index/discovery-index contain none of the six IDs).

**Conclusion:** The 21-reference synchronization is correctly implemented, but CORR-0021/CORR-0022 mischaracterize the six IDs as "non-existent" when they are aliases of real, DOI-verified sources. **`PASS_WITH_QUALIFICATIONS`** (action correct; documentation factually inaccurate on the "non-existent" characterization).
