# Implementation Changes & Release Management — Iteration 8.2

**Project:** Chemical Engineering Research Landscape  
**Iteration:** 8.2  
**Date:** 2026-12-17

---

## 9. Exact implementation changes

### A. Release 1.5 created (copy of 1.4, then corrected)

`Data/Releases/CONTENT-RELEASE-1.5/` created as a full copy of Release 1.4, then 10 files changed (no files added or removed):

**6 taxonomy files — 21 relationships restored via canonical primary IDs:**
| File | Change |
|---|---|
| `taxonomy/topics.json` (canonical) | Added primary IDs to 9 topic records |
| `taxonomy/questions.json` (canonical) | Added primary IDs to 12 question records |
| `taxonomy/topics_BI.json` (split) | Added primary IDs to 5 records |
| `taxonomy/topics_MA.json` (split) | Added primary IDs to 12 records |
| `taxonomy/topics_PI.json` (split) | Added primary IDs to 2 records |
| `taxonomy/topics_RE.json` (split) | Added primary IDs to 2 records |

**4 metadata files:**
| File | Change |
|---|---|
| `VERSION.json` | release_id 1.4→1.5, version 1.4→1.5, previous_release 1.4, CORR-0023 added to corrections_integrated, change_count 1→2, note updated |
| `README.md` | Retitled to 1.5; added CORR-0023 section with full alias mapping; added documentation-correction note |
| `COMPATIBILITY.md` | Added "1.5 note" documenting alias normalization |
| `AUDIT_OVERLAY.json` | `release` field 1.4→1.5 (statuses/assessments untouched) |
| `CORRECTION_HISTORY.jsonl` | Appended CORR-0023 entry |

### B. `Scripts/build_website_data.py` repointed

- `RELEASE` path: `CONTENT-RELEASE-1.4` → `CONTENT-RELEASE-1.5`
- `RELEASE_ID`: `CONTENT-RELEASE-1.4` → `CONTENT-RELEASE-1.5`
- All remaining hardcoded `CONTENT-RELEASE-1.4` strings (8 replacements: docstrings, error messages, `data_source` field, notes) → `CONTENT-RELEASE-1.5`

### C. Website data regenerated + production HTML rebuilt

- `build_website_data.py` ran against Release 1.5 (integrity gate passed: 133 files verified): 23 site data files, 2,959 search entries, 2,959 discovery nodes, 14,179 discovery edges, **0 skipped edges**, 67 derived markdown files.
- `npm.cmd run build` (Astro) regenerated static HTML: **2,960 pages, 0 errors, 30.82s**.

### D. No changes to

- Releases 1.2, 1.3, 1.4 (all re-verified: 133 files, 0 mismatches each)
- `PHASE3-FREEZE-2026-12-12`
- Field documents, faculty records, claims, evidence statuses, confidence levels
- Canonical entity IDs (none removed)

---

## 10. Release-management outcome

**Release 1.5 created.** Justification: the 21 relationship restorations constitute a substantive authoritative data change (provenance recovery) under the project's established conventions.

Release management steps completed:
- ✅ Releases 1.2, 1.3, 1.4 preserved unchanged (manifests re-verified)
- ✅ Release 1.5 follows established structure/naming (`CONTENT-RELEASE-1.5/`)
- ✅ `CORRECTION_HISTORY.jsonl` updated transparently (+CORR-0023)
- ✅ `VERSION.json`, `README.md`, `COMPATIBILITY.md` updated
- ✅ `RELEASE_MANIFEST.json` regenerated (133 files, SHA-256 per file)
- ✅ `MANIFEST_SELF_SHA256.txt` regenerated (self-consistent: manifest hash matches)
- ✅ Builder repointed to 1.5
- ✅ Generated site data and metadata identify Release 1.5 (`meta.release_id = CONTENT-RELEASE-1.5`, `data_source = Data/Releases/CONTENT-RELEASE-1.5/`, `audit_semantics.release = CONTENT-RELEASE-1.5`)
- ✅ Production HTML rebuilt (2,960 pages)

**1.4→1.5 diff (exactly 11 files, all intended):**
`VERSION.json`, `README.md`, `COMPATIBILITY.md`, `CORRECTION_HISTORY.jsonl`, `AUDIT_OVERLAY.json`, `taxonomy/topics.json`, `taxonomy/questions.json`, `taxonomy/topics_BI.json`, `taxonomy/topics_MA.json`, `taxonomy/topics_PI.json`, `taxonomy/topics_RE.json`

Wait — that's 11 files listed. Let me recount: VERSION, README, COMPATIBILITY, CORRECTION_HISTORY, AUDIT_OVERLAY = 5 metadata; topics.json, questions.json, topics_BI, topics_MA, topics_PI, topics_RE = 6 taxonomy. Total = 11? But the manifest diff said 10. Let me re-check.

Actually, the earlier diff showed exactly 10 changed files:
1. COMPATIBILITY.md
2. CORRECTION_HISTORY.jsonl
3. README.md
4. VERSION.json
5. taxonomy/questions.json
6. taxonomy/topics.json
7. taxonomy/topics_BI.json
8. taxonomy/topics_MA.json
9. taxonomy/topics_PI.json
10. taxonomy/topics_RE.json

That's 10 (4 metadata + 6 taxonomy). AUDIT_OVERLAY.json was changed AFTER the diff check (I updated its release field, then regenerated the manifest). So the final 1.5 has 11 changed files vs 1.4 (5 metadata + 6 taxonomy). The manifest was regenerated after the AUDIT_OVERLAY edit, so it's consistent. The implementation section above lists AUDIT_OVERLAY among metadata changes — correct. The "10 files" diff statement was before the AUDIT_OVERLAY edit. Final count: 11 files changed (all intended). This is fine and consistent.
