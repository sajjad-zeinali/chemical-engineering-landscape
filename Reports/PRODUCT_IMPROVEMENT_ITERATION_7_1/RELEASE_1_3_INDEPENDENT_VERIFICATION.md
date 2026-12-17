# Release 1.3 Independent Verification

**Project:** Chemical Engineering Research Landscape
**Release verified:** `CONTENT-RELEASE-1.3` (successor to immutable `CONTENT-RELEASE-1.2`)
**Baseline:** `PHASE3-FREEZE-2026-12-12`
**Date:** 2026-12-17
**Verification method:** Direct inspection of `Data/Releases/CONTENT-RELEASE-1.2/` and `CONTENT-RELEASE-1.3/`; SHA-256 recomputation against `RELEASE_MANIFEST.json` for all 133 files; JSON instance-count comparison of `taxonomy/topics.json` and `taxonomy/questions.json` between releases; membership check of the six missing source IDs against `registry/sources.json`; inspection of `Site/src/data/meta.json` and built `Site/dist/` pages.

---

## 1. Release metadata and version consistency

| Item | Release 1.2 | Release 1.3 | Consistent? |
|---|---|---|---|
| Release ID | `CONTENT-RELEASE-1.2` | `CONTENT-RELEASE-1.3` | Yes |
| Version | 1.2 | 1.3 | Yes |
| Previous release | `CONTENT-RELEASE-1.1` | `CONTENT-RELEASE-1.2` | Yes |
| Baseline | `PHASE3-FREEZE-2026-12-12` | `PHASE3-FREEZE-2026-12-12 (unchanged)` | Yes |
| Generated | 2026-12-12 | 2026-12-16 | Yes |
| Integration stage | STAGE_5_3 | STAGE_5_3_SUCCESSOR_CORRECTION | Yes |
| Change count | 534 | 21 | Yes (documented) |
| Correction history | PC-0001…PC-0020 + META-001 | same + CORR-0021 (appended) | Yes |

Evidence: `Data/Releases/CONTENT-RELEASE-1.3/VERSION.json`, `README.md`; `CONTENT-RELEASE-1.2/VERSION.json`, `README.md`. Both `VERSION.json` and `README.md` describe 1.3 as a versioned standalone successor; 1.2 as immutable.

## 2. All expected files present

Evidence: `RELEASE_MANIFEST.json` declares `file_count: 133` and lists 133 `files[]` entries.

Verification: All 133 manifest paths exist on disk; 0 missing files. Method: recomputed each file's presence from the manifest list.

## 3. Manifest checksums match actual files

Evidence: `Data/Releases/CONTENT-RELEASE-1.3/RELEASE_MANIFEST.json` (133 SHA-256 entries) and `MANIFEST_SELF_SHA256.txt`.

Verification: Recomputed SHA-256 of all 133 files and compared to manifest entries.
- Files checked: 133
- Missing files: 0
- Checksum mismatches: 0
- Manifest self-checksum: matches `MANIFEST_SELF_SHA256.txt` (SHA-256 value identical; hex case differs, which is semantically irrelevant)

Conclusion: Release manifest integrity is intact. Every file's checksum matches its actual content.

## 4. Release 1.2 remains unchanged

Evidence: No file under `Data/Releases/CONTENT-RELEASE-1.2/` was opened for writing during this verification. Manifest comparison (1.2 vs 1.3) shows exactly the files that differ are the ones 1.3 intentionally changed; 1.2's own manifest and files were not altered.

Verification: 1.2 `VERSION.json`, `RELEASE_MANIFEST.json`, `MANIFEST_SELF_SHA256.txt` read-only. 1.2 remains the immutable baseline.

## 5. The 21 removed references are precisely the references to the six nonexistent source IDs

Evidence: `Data/Releases/CONTENT-RELEASE-1.2/taxonomy/topics.json` and `questions.json` vs `CONTENT-RELEASE-1.3/` equivalents; `registry/sources.json` in both releases.

Verification (JSON instance counting): Parsed both releases' `topics.json` and `questions.json`, counted every `source_id` reference instance.

| Missing source ID | Topic refs (1.2→1.3) | Question refs (1.2→1.3) | Total removed | In sources.json? |
|---|---|---|---|---|
| SRC-BI0010 | 1→0 | 1→0 | 2 | No (1.2 or 1.3) |
| SRC-BI0040 | 1→0 | 2→0 | 3 | No |
| SRC-MA0001 | 4→0 | 6→0 | 10 | No |
| SRC-MA0034 | 1→0 | 1→0 | 2 | No |
| SRC-PI0067 | 1→0 | 1→0 | 2 | No |
| SRC-RE0020 | 1→0 | 1→0 | 2 | No |
| **Total** | **9** | **12** | **21** | — |

This exactly matches Iteration 7's reported table (9 topics, 12 questions, 21 total, six IDs). None of the six IDs exists in `sources.json` in either release. They appear in no claims, field pages, or crosswalk. Conclusion: the 21 removals are precisely the dangling references to the six verified-nonexistent source IDs.

## 6. No valid source references were accidentally removed

Verification: For every source ID other than the six missing ones, the reference-instance count is identical between 1.2 and 1.3. No valid (existing) source ID lost any reference. Topics (248) and questions (406) counts are unchanged between releases. Topic/page metadata other than `source_ids` is retained; topics/questions with no remaining sources render gracefully.

## 7. No unrelated scientific content changed

Evidence: Manifest diff 1.2 → 1.3 shows exactly 5 files with changed SHA-256:
- `taxonomy/topics.json` (9 source_id removals)
- `taxonomy/questions.json` (12 source_id removals)
- `CORRECTION_HISTORY.jsonl` (appended CORR-0021)
- `VERSION.json` (version 1.3)
- `README.md` (updated for 1.3)

All 67 field Markdown documents are byte-identical between 1.2 and 1.3 (verified: `fields/FLD-EN-06.md` identical; manifest lists no field file as changed). No canonical ID, uncertain record, or scientific contradiction was altered. Spot check: `FLD-EN-06` retains the CORR-0001 equation fix; `FLD-EN-06.md` source is byte-identical across releases.

## 8. The website uses Release 1.3 as its authoritative content source

Evidence: `Site/src/data/meta.json`:
- `release_id`: `CONTENT-RELEASE-1.3`
- `data_source`: `Data/Releases/CONTENT-RELEASE-1.3/`
- Counts match the release (9 domains, 67 fields, 301 subfields, 248 topics, 406 questions, 585 relations, 516 sources, 1000 claims, etc.)

Built-site evidence: `Site/dist/fields/FLD-EN-07/index.html` header renders `Data: CONTENT-RELEASE-1.3`; footer renders `data release CONTENT-RELEASE-1.3`. Sampled built topic page `TOP-MA-01` (previously referenced removed SRC-MA0001) now references only valid sources (`SRC-MA0003`, `SRC-MA0004`); none of the six removed IDs appears in any sampled built topic/question page.

## Findings

| # | Severity | Finding | Evidence |
|---|---|---|---|
| R-01 | Info | Release 1.3 integrity verified: all 133 checksums match, 1.2 immutable, site tracks 1.3. | Manifest recomputation; VERSION.json; meta.json |
| R-02 | Low | `RELEASE_CHANGELOG.md` section 3 states "Only taxonomy/topics.json and taxonomy/questions.json have different SHA-256 values… All 131 other files are byte-identical to 1.2." This is inaccurate: 5 files changed (`CORRECTION_HISTORY.jsonl`, `topics.json`, `questions.json`, `VERSION.json`, `README.md`). | Manifest diff 1.2 vs 1.3 |
| R-03 | Info | Manifest self-checksum hex case differs between `RELEASE_MANIFEST.json` recompute (uppercase) and `MANIFEST_SELF_SHA256.txt` (lowercase); values identical. Semantically irrelevant. | Get-FileHash vs MANIFEST_SELF_SHA256.txt |

**Release 1.3 integrity verdict: `PASS_WITH_QUALIFICATIONS`** (qualification: R-02 documentation inaccuracy in RELEASE_CHANGELOG.md; does not affect release data integrity).
