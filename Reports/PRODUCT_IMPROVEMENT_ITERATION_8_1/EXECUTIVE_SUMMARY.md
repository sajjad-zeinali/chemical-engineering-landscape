# Executive Summary — Independent Audit of Iteration 8 and Release 1.4

**Project:** Chemical Engineering Research Landscape  
**Project root:** `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape`  
**Audit:** Product Improvement — Iteration 8.1 (Independent Verification)  
**Date:** 2026-12-17  
**Auditor role:** Independent auditor (read-only; no files modified, created, or deleted outside `Reports/PRODUCT_IMPROVEMENT_ITERATION_8_1/`)

---

## Purpose

This audit independently verifies whether the claims made in Product Improvement Iteration 8 are supported by the project files, scientific evidence, generated website, and reproducible validation results. The governing question is whether `CONTENT-RELEASE-1.4` is safe to accept as the authoritative baseline for future project work.

## Headline result

Iteration 8's core claims are **substantially supported**, but the correction-history documentation contains a **factual mischaracterization** that must be understood before Release 1.4 is adopted.

| Audit dimension | Verdict |
|---|---|
| Release 1.4 integrity (manifest, checksums, immutability of 1.2/1.3) | `PASS` |
| Correction-history accuracy (CORR-0021 / CORR-0022) | `PASS_WITH_QUALIFICATIONS` |
| Scientific correctness of Iteration 8 corrections | `PASS_WITH_QUALIFICATIONS` |
| Scientific review coverage (67/67) | `PASS_WITH_QUALIFICATIONS` |
| Evidence and provenance reliability | `PASS_WITH_QUALIFICATIONS` |
| Verification-depth transparency | `PASS_WITH_QUALIFICATIONS` |
| Website release integration | `PASS_WITH_QUALIFICATIONS` |
| Technical regression safety | `PASS` |
| Accuracy of Iteration 8 reports | `PASS_WITH_QUALIFICATIONS` |
| **Overall acceptance of Iteration 8** | **`PASS_WITH_QUALIFICATIONS`** |

## Principal verified facts

- **Release 1.4 manifest integrity:** 133 files listed; 133 present on disk; 0 missing; 0 SHA-256 mismatches; `MANIFEST_SELF_SHA256.txt` equals the SHA-256 of `RELEASE_MANIFEST.json` itself. Verified by independent recomputation.
- **Releases 1.2 and 1.3 immutable:** each has 133 files, 0 missing, 0 checksum mismatches; byte-untouched throughout Iteration 8.
- **1.4 vs 1.3 diff:** exactly 23 files changed, matching CORR-0022's declared scope (14 field documents + 4 per-domain taxonomy split files + 5 release-metadata files); 110 files byte-identical; no unrelated scientific records (claims, sources, canonical topics/questions, faculty, publications, trends, relations) modified.
- **21 dangling references:** exactly 21 removed from the per-domain split files (topics_BI 5, topics_MA 12, topics_PI 2, topics_RE 2); all targeted six alias IDs; zero valid source references removed; canonical `topics.json`/`questions.json` already clean and byte-identical between 1.3 and 1.4; website derived data retains no stale references to the six IDs.
- **Scientific corrections verified correct:** PS-07 SHAP (f(x) ≈ φ₀ + Σφᵢ, per Lundberg & Lee 2017); PI-04 Hawkins (damaged-zone radius r_d); PS-05 orifice (incompressible-discharge assumption stated); EN-04 claim markers (CLM-EN00016 removed, CLM-EN00024 salt-PCM claim substituted, statement verified against registry).
- **Verification depth:** 921/1,000 claims are `REGISTRY_METADATA_ONLY` (independently recomputed from `AUDIT_OVERLAY.json`); total claims = 1,000; depth is displayed on field and claim pages with an explicit metadata-only gloss.
- **Website consumes Release 1.4:** `Scripts/build_website_data.py` reads only `Data/Releases/CONTENT-RELEASE-1.4/` (hardcoded path + ID), with a SHA-256 integrity gate that aborts on mismatch; generated HTML shows release 1.4 footers, per-claim depth, and corrected content.
- **Technical regression:** 2,960 HTML pages; 0 `katex-error` site-wide; 0 raw `$$` math delimiters; EN-07 (14 KaTeX spans) and EN-08 (7 spans) render cleanly.

## Principal finding requiring attention

**CORR-0021 / CORR-0022 and both Iteration 7 and Iteration 8 reports characterize the six source IDs (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020) as "non-existent sources" with "no record in sources.json." This is factually incorrect.** All six exist in `registry/sources.json` as **aliases** of real source records, each with a `REAL_DOI` (e.g., SRC-BI0010 → SRC-RE0019 "Industrial applications of immobilized enzymes — A review", DOI 10.1016/j.mcat.2019.110607). None is a primary `id`. Because the builder resolves `source_ids` against primary IDs only, topic references using these alias IDs were unresolvable in the discovery graph — so removing them was a defensible graph-integrity action — but the documentation's claim that the sources "never existed in the registry" is wrong. A preferable correction would map alias IDs to their primary IDs to preserve traceability to real sources. Severity: medium (documentation accuracy; no data corruption).

## Bottom line

Release 1.4 is **safe to accept as the authoritative baseline**, subject to the documented qualifications above. The scientific corrections are correct, the release integrity is sound, the website consistently consumes 1.4, and the 67/67 review coverage is documented. The mischaracterization of the six alias IDs does not corrupt data but should be corrected in any future correction-history entry so that future maintainers do not treat these sources as needing retrieval from scratch.

## Detailed deliverables

This audit directory contains 12 reports:
1. `EXECUTIVE_SUMMARY.md` (this document)
2. `RELEASE_1_4_INTEGRITY_AUDIT.md`
3. `CORRECTION_HISTORY_VERIFICATION.md`
4. `SCIENTIFIC_CORRECTIONS_VERIFICATION.md`
5. `FIELD_REVIEW_COVERAGE_MATRIX.md`
6. `CLAIM_VERIFICATION_DEPTH_AUDIT.md`
7. `WEBSITE_RELEASE_INTEGRATION_AUDIT.md`
8. `TECHNICAL_REGRESSION_AUDIT.md`
9. `ITERATION_8_REPORT_ACCURACY.md`
10. `ISSUE_REGISTER.md`
11. `REMAINING_LIMITATIONS.md`
12. `FINAL_VERDICT.md`

## Audit constraints (read-only)

No project file was edited, created, deleted, renamed, or overwritten except the new audit reports under `Reports/PRODUCT_IMPROVEMENT_ITERATION_8_1/`. No dependencies were installed, no build was triggered, no deployment or publishing occurred, and no `.env`/credential files were opened.
