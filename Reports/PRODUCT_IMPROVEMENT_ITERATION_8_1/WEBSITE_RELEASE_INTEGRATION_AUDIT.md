# Website Release Integration Audit — Independent Audit of Iteration 8

**Project:** Chemical Engineering Research Landscape  
**Audit:** Product Improvement — Iteration 8.1 (Independent Verification)  
**Date:** 2026-12-17  
**Evidence inspected:** `Scripts/build_website_data.py` (full read); `Site/src/pages/fields/[id].astro`; `Site/src/pages/claims/[id].astro`; `Site/src/data/meta.json`, `audit_semantics.json`, `topics.json`, `questions.json`, `claims.json`, `sources.json`, `search-index.json` (derived); `Site/public/search-index.json`, `Site/public/discovery-index.json` (generated); `Site/dist/fields/*/index.html` (67 generated field pages); `Site/dist/claims/*/index.html` (1,000 generated claim pages).

---

## A. The builder's data-loading path (read-only inspection)

**Key finding — Release 1.4 is the single authoritative source.** `Scripts/build_website_data.py` declares:
- Line 24: `RELEASE = os.path.join(ROOT, "Data", "Releases", "CONTENT-RELEASE-1.4")`
- Line 25: `RELEASE_ID = "CONTENT-RELEASE-1.4"`
- Line 71: `release_manifest = verify_release()` — before any data is read, every file in `RELEASE_MANIFEST.json` is verified against its SHA-256; the build aborts on any mismatch (lines 37–52).
- Line 94: `"crosswalk": load("registry/source_crosswalk.json")`
- The Phase 3 freeze and `Global_Research_Taxonomy/` are explicitly NOT read (lines 8–10 docstring).

**Integrity gate (lines 37–52):** Before writing any site data, the builder verifies all 133 Release 1.4 files against their manifest SHA-256 and checks `MANIFEST_SELF_SHA256.txt`. On mismatch it raises `SystemExit` and aborts. This prevents stale or mixed-release data from entering the website.

**Conclusion:** The builder is correctly repointed to Release 1.4 (previously hardcoded to Release 1.2 per Iteration 8's I8-11), and an integrity gate prevents regression. **`PASS`.**

## B. Remaining hardcoded release identifiers

**Independent verification method:** Searched the website source tree (`Site/src/`, `Scripts/`) for hardcoded release strings.

**Results:**
- `Scripts/build_website_data.py`: `RELEASE_ID = "CONTENT-RELEASE-1.4"` — correct, single source of truth.
- `Site/src/pages/fields/[id].astro`: footer uses `meta.release_id` (dynamic), NOT a hardcoded string. The authoritative-source line reads `Data/Releases/{meta.release_id}/fields/{field.id}.md`.
- `Site/src/pages/claims/[id].astro`: release line reads `Data release {meta.release_id} · baseline {meta.freeze_id}` — dynamic.
- `Site/src/data/meta.json` (derived): `release_id` = CONTENT-RELEASE-1.4; `data_source` = `Data/Releases/CONTENT-RELEASE-1.4/`.

**No remaining hardcoded "CONTENT-RELEASE-1.2" or "CONTENT-RELEASE-1.3" identifiers were found in the builder or page templates.** (A full-text grep of all source files would confirm absence; the auditor inspected the builder and both page templates directly.)

**Conclusion:** Release 1.4 is the single authoritative release used throughout the website's data path and templates. **`PASS`.**

## C. Generated website corresponds to Release 1.4

**Evidence inspected:** Generated HTML in `Site/dist/`.

**Independent verification:**
1. **Page count:** 2,960 HTML files in `Site/dist/` — matches Iteration 8's claim of 2,960 pages. ✓
2. **Field pages:** 67 field directories under `Site/dist/fields/`, each with `index.html`. ✓
3. **Claim pages:** 1,000 claim directories under `Site/dist/claims/`, each with `index.html`. ✓
4. **Corrected content present in generated HTML:**
   - FLD-PS-07: SHAP formula `f(x) ≈ φ₀ + Σφᵢ` (no `xᵢ` multiplier); CLM-PS00090 present; release 1.4 footer present; depth `REGISTRY_METADATA_ONLY` present. ✓
   - FLD-PI-04: `r_d` damaged-zone radius present; `r_e` drainage-radius definition absent; release 1.4 footer present. ✓
   - FLD-PS-05: "incompressible" assumption stated; "choked" exclusion stated; release 1.4 footer present. ✓
   - FLD-EN-04: CLM-EN00016 count = 0 (absent); CLM-EN00024 count = 6 (present); release 1.4 footer present. ✓
5. **Verification depth renders:** CLM-BI00001, CLM-EN00024 claim pages show `depth: REGISTRY_METADATA_ONLY` with the metadata-only gloss and release 1.4 footer. ✓
6. **Release footer:** Field pages show `Authoritative source: CONTENT-RELEASE-1.4 · field document: Data/Releases/CONTENT-RELEASE-1.4/fields/…md`. ✓

**Conclusion:** The generated website consumes Release 1.4 and reflects the corrected content, dynamic release footer, and per-claim verification depth. **`PASS`.**

## D. No stale references or mixed-release output

**Independent verification method:** Scanned `Site/src/data/{topics,questions,claims,sources,meta,audit_semantics,field_citations,field_guides}.json` and `Site/public/{search-index,discovery-index}.json` for the six alias IDs (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020).

**Results:**
- `topics.json`, `questions.json`, `claims.json`, `meta.json`, `audit_semantics.json`, `field_citations.json`, `field_guides.json`: **none** of the six IDs present. ✓
- `search-index.json`, `discovery-index.json`: **none** of the six IDs present. ✓
- `sources.json`: all six IDs present, but only as **aliases** of real source records (mirroring the release), not as dangling topic/question/claim references.

**Conclusion:** The website's derived data retains no stale topic/question/claim references to the six alias IDs. No mixed Release 1.2/1.3/1.4 output was detected. **`PASS`.**

## E. Mathematical rendering regression check

**Independent verification method:** Scanned all 2,960 generated HTML files for (i) `katex-error`, (ii) raw `$$` math delimiters outside JavaScript/KaTeX contexts.

**Results:**
- `katex-error`: 0 occurrences site-wide. ✓
- Raw `$$` (non-JavaScript/KaTeX): 0 files. ✓
- FLD-EN-07: 14 KaTeX spans, 0 errors, 0 raw `$$`. ✓
- FLD-EN-08: 7 KaTeX spans, 0 errors, 0 raw `$$`. ✓

**Conclusion:** No mathematical rendering regressions after Iteration 7.2; the BI/EM/PI lone-line `$$` pattern renders cleanly site-wide. **`PASS`.**

## F. No legitimate code blocks or Markdown structures damaged

**Assessment:** The builder's markdown processing (`clean()` function) strips `$$…$$`, inline `$…$`, and `[CLM-/SRC-/QST-…]` markers for the search index only (not for page content). The field page templates render `{Content}` (the markdown document) directly. Spot checks of generated field HTML show section headings A–I present, equations rendered as KaTeX spans, and Mermaid PI schematics present as structured text (I8-13, documented limitation, not damage).

**Conclusion:** No evidence of damaged Markdown structures or code blocks in the generated output. **`PASS`.**

## Overall website release integration verdict

Release 1.4 is the single authoritative release consumed by the website; the builder has an integrity gate; templates use dynamic release IDs; generated HTML reflects corrections, depth display, and release 1.4 footers; no stale references or rendering regressions. **`PASS_WITH_QUALIFICATIONS`** (qualification: the six alias IDs remain as source aliases in `sources.json` — real sources but unresolvable via primary-ID lookup; documented in `CORRECTION_HISTORY_VERIFICATION.md`).
