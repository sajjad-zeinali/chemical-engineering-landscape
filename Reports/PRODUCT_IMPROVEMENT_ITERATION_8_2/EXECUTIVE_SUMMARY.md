# Executive Summary — Iteration 8.2 Source Alias Resolution & Provenance Recovery

**Project:** Chemical Engineering Research Landscape  
**Iteration:** 8.2 (focused source-alias and provenance recovery)  
**Date:** 2026-12-17  
**Preceding release:** `CONTENT-RELEASE-1.4` (authoritative baseline at iteration start)  
**Successor release:** `CONTENT-RELEASE-1.5` (created by this iteration)

---

## Headline result

The source-alias provenance issue identified by the independent Iteration 8.1 audit is **resolved**. Release 1.5 restores 21 topic→source and question→source relationships that had been removed by CORR-0021/CORR-0022, normalizing each of six alias source IDs to its canonical primary source ID. All 21 restored relationships are topically defensible, resolver-able by the existing Builder, and verified end-to-end through the generated website.

**Verdict: `PASS`** — core issue resolved with sufficient evidence.

---

## What was found

The Iteration 8.1 audit characterized six source IDs as "non-existent" with "no record in sources.json":

- SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020

This characterization was **inaccurate**. All six exist in `registry/sources.json` as **aliases** of six real primary records, each with a `REAL_DOI`:

| Alias | Primary source | Title | DOI |
|---|---|---|---|
| SRC-BI0010 | SRC-RE0019 | Industrial applications of immobilized enzymes - A review | 10.1016/j.mcat.2019.110607 |
| SRC-BI0040 | SRC-EM0013 | Microfluidic organs-on-chips | 10.1038/nbt.2989 |
| SRC-MA0001 | SRC-RE0024 | Principles of Polymerization, 4th Edition | 10.1002/047147875X |
| SRC-MA0034 | SRC-EM0016 | Triboelectric nanogenerators… | 10.1021/nn404614z |
| SRC-PI0067 | SRC-SE0022 | Solvent extraction: the coordination chemistry behind extractive metallurgy | 10.1039/C3CS60275C |
| SRC-RE0020 | SRC-BI0056 | New frontiers in enzyme immobilisation… | 10.1039/d1cs00015b |

The aliases were unresolvable only because the Builder matches `source_ids` against **primary IDs only** (`source_by_id = {s["id"]: s}`). An alias existing in the registry is not the same as being resolvable by the Builder.

## What was done

- **Release 1.5 created** as a copy of Release 1.4, with 10 files changed:
  - 6 taxonomy files (canonical `topics.json`, `questions.json`; splits `topics_BI/MA/PI/RE.json`) — 21 relationships restored via canonical primary IDs
  - 4 metadata files (`VERSION.json`, `README.md`, `COMPATIBILITY.md`, `CORRECTION_HISTORY.jsonl` + `AUDIT_OVERLAY.json` release field)
- **`CORR-0023`** appended to `CORRECTION_HISTORY.jsonl` documenting the alias normalization, the prior mischaracterization, and the restoration decision.
- **`Scripts/build_website_data.py`** repointed from Release 1.4 to 1.5; remaining hardcoded "CONTENT-RELEASE-1.4" strings (docstrings, error messages, `data_source` field) updated to 1.5.
- **Website rebuilt:** `build_website_data.py` regenerated site data; `npm.cmd run build` produced 2,960 HTML pages, 0 errors.
- **Release 1.5 manifest and checksums regenerated** (133 files, self-consistent).
- **Releases 1.2, 1.3, 1.4 preserved unchanged** (all manifests re-verified, 0 mismatches).

## What was NOT done

- No alias-resolution layer was added to the Builder (not necessary: normalizing to canonical primary IDs works with the existing primary-ID-only lookup, per the project's preference for canonical IDs).
- No relationships were restored automatically without individual examination — all 21 were examined and classified as defensible.
- No field documents, faculty records, claims, evidence statuses, or confidence levels were changed.
- No deployment, publishing, or external contact.

## Bottom line

Release 1.5 is safe to accept as the authoritative baseline. The provenance gap is closed for all 21 relationships, the six alias IDs are correctly understood as aliases of real DOI-verified sources (not nonexistent), and the documentation error in CORR-0021/CORR-0022 is transparently corrected via CORR-0023.
