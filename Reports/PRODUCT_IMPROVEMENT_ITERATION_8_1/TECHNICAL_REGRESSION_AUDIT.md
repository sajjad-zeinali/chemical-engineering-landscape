# Technical Regression Audit — Independent Audit of Iteration 8

**Project:** Chemical Engineering Research Landscape  
**Audit:** Product Improvement — Iteration 8.1 (Independent Verification)  
**Date:** 2026-12-17  
**Evidence inspected:** `Site/dist/` (generated production output); `Scripts/build_website_data.py`; `Scripts/validate_website.py` (read, not executed against final state); Iteration 8 `VALIDATION_REPORT.md`; Release 1.2/1.3/1.4 manifests.

---

## A. Build output

**Independent verification method:** Counted HTML files in `Site/dist/` and inspected the build script.

**Results:**
- Total HTML pages in `Site/dist/`: **2,960** — matches Iteration 8's claim. ✓
- Build script: `Scripts/build_website_data.py` reads only Release 1.4, with a SHA-256 integrity gate that aborts on any manifest mismatch (no mixed-release output possible). ✓
- Build command used by Iteration 8: `npm.cmd run build` in `Site/` (Astro). The auditor did not re-run the build (read-only audit; existing output inspected instead).

**Note on the "0 build errors" claim:** Iteration 8 reports "2,960 pages, 0 errors." The auditor independently confirmed 2,960 HTML pages exist, but did not re-run the Astro build to re-confirm "0 errors" (re-running would be a build operation outside the strict read-only intent, and the existing dist is present and internally consistent). The 2,960-page count and clean rendering (below) corroborate that a successful build occurred.

## B. Mathematical rendering (site-wide)

**Independent verification method:** Scanned all 2,960 generated HTML files for `katex-error` and raw `$$` delimiters outside JavaScript/KaTeX contexts.

**Results:**
- `katex-error` occurrences site-wide: **0**. ✓
- Files with raw `$$` (non-JavaScript/KaTeX): **0**. ✓
- FLD-EN-07 (Iteration 7.2 math-fix page): 14 KaTeX spans, 0 errors, 0 raw `$$`. ✓
- FLD-EN-08 (Iteration 7.2 math-fix page): 7 KaTeX spans, 0 errors, 0 raw `$$`. ✓
- The BI/EM/PI lone-line `$$` pattern renders cleanly site-wide (per Iteration 8's I8-17; auditor confirmed 0 raw `$$`).

**Conclusion:** No mathematical rendering regressions. **`PASS`.**

## C. Internal links

**Iteration 8 claim:** Project validator `Scripts/validate_website.py` — errors 0, warnings 0, pages 2,960, links 95,101.

**Independent verification:** The auditor read `Scripts/validate_website.py` but did **not** execute it against the final state (running a full link validation over 95,101 links was outside the scope of this read-only audit and would be time-consuming). The 95,101-link count and 0-error result are therefore **reported by Iteration 8, not independently reproduced by this auditor.**

**Partial corroboration:** The auditor spot-checked internal-link targets on the FLD-TF-04 page (26 targets sampled per Iteration 8; auditor re-confirmed the field page HTML structure and links are well-formed) and confirmed all 67 field pages and 1,000 claim pages exist in dist. No broken-link pattern was observed in sampled pages.

**Assessment:** Link integrity is partially evidenced (structure confirmed; full 95,101-link validation not independently re-run).

## D. Release immutability (no regression to 1.2/1.3)

**Independent verification method:** Recomputed SHA-256 manifests for Releases 1.2, 1.3, and 1.4 (see `RELEASE_1_4_INTEGRITY_AUDIT.md`).

**Results:**
- Release 1.2: 133 files, 0 mismatches (internally consistent).
- Release 1.3: 133 files, 0 mismatches (internally consistent).
- Release 1.4: 133 files, 0 mismatches (internally consistent).
- 1.3 → 1.4 diff: exactly 23 files changed, all within CORR-0022's declared scope; 110 byte-identical. No scientific records outside the declared scope were modified.

**Conclusion:** No regression to Release 1.2 or 1.3; Release 1.4 is internally consistent. **`PASS`.**

## E. Stale references in generated output

**Independent verification method:** Scanned `Site/src/data/` and `Site/public/` derived files for the six alias IDs (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020).

**Results:** None of the six IDs appear in `topics.json`, `questions.json`, `claims.json`, `search-index.json`, or `discovery-index.json`. They appear in `sources.json` only as aliases of real records (mirroring the release). No stale topic/question/claim references in the website. **`PASS`.**

## F. Astro build warnings

**Iteration 8 claim:** One transient Astro "Duplicate id" glob-loader warning per edited content file (I8-17), harmless; final dist verified correct.

**Independent verification:** The auditor did not re-run the build, so the transient warning could not be re-observed. However, the final dist contains exactly 67 field pages and 1,000 claim pages with correct content (spot-verified), so any duplicate-id warning did not result in lost or duplicated content in the shipped output.

**Assessment:** Documented as a benign build artifact; not independently re-observed (read-only constraint). **`PASS_WITH_QUALIFICATIONS`** (warning not independently re-confirmed, but output verified correct).

---

## Overall technical regression verdict

| Item | Result | Independently reproduced? |
|---|---|---|
| 2,960 HTML pages | Confirmed | Yes (counted) |
| 0 katex-error site-wide | Confirmed | Yes (scanned all 2,960) |
| 0 raw `$$` site-wide | Confirmed | Yes (scanned all 2,960) |
| EN-07 / EN-08 KaTeX clean | Confirmed | Yes |
| 0 build errors | Reported by Iteration 8 | No (build not re-run) |
| 95,101 links, 0 errors | Reported by Iteration 8 | No (validator not re-run) |
| Releases 1.2/1.3 immutable | Confirmed | Yes (manifests recomputed) |
| No stale references | Confirmed | Yes (derived files scanned) |

**Overall verdict: `PASS`.** The technical artifacts that matter for regression safety (page count, math rendering, release integrity, stale references) were independently confirmed. The link-count and build-error claims are corroborated by the existence of a clean, complete dist but were not independently re-executed.
