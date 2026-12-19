# 07 — Validation results and remaining limitations

## Executed checks

| Check | Result |
|---|---|
| Release manifest gate (builder verifies 125 files vs SHA-256 before writing) | PASS after re-hash of 7 amended files |
| `Scripts/build_website_data.py` (×3 runs) | PASS; identical output hashes on rerun (faculty.json/links.json/CSV) — deterministic |
| `validate_website.py` on rebuilt dist | **0 errors, 0 warnings** (3,006 pages checked, 160,652 links) |
| Astro production build | PASS — 3,005 pages in 28.9s |
| `validate_phase1.py` / `validate_phase2.py` (frozen root lineage, untouched) | 0 errors / 0 warnings |
| `verify_freeze_checksums.py` | PASS (governance amendments recognised) |
| `validate_faculty_topic_register.py` | PASS (no provisional activation; no double-counting introduced) |
| `regression_current.py` | PASS (incl. R08 claim-source recomputation, R09 derived-docs equality) |
| Count recount, all 67 release field docs | 0 mismatches |
| Faculty integrity (release vs derived) | 488 links: tier/confidence/evidence_strength identical; only pre-existing sanitisation + I71 evidence filtering differ; `display_confidence` additive only |
| Dist HTML inspection | PS-01…07 panels with counts in §04; UT-031 new label, no old label; UT-001 panel; PI-08 texts; methodology texts |
| Rendered inspection (Playwright, local static serve of dist) | PS-01 desktop a11y tree shows panel (47); UT-001 390px mobile viewport renders panel + stats readably. Caveat: local root serve does not resolve subpath CSS assets (site deploys under `/chemical-engineering-landscape/`), so screenshots are unstyled — layout/text/DOM verified, visual styling not assessed |

## Pre-existing failure (not introduced, not fixed)

`validate_phase3.py`: 1 error — freeze checksum mismatch for `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json`. File is clean vs HEAD and was amended by a prior release commit (858d0a9) without a Phase-3 manifest update; untouched by I73 (preserve-unrelated-changes rule). Recommend a separate governed freeze-manifest amendment.

## Remaining limitations

1. **Canonical label semantics:** recorded `confidence`/`DIRECT_PRIMARY` codes unchanged by design. Student honesty achieved via derived display values + derivation-stating labels + semantics docs. A canonical recalibration (e.g. retitling codes) would alter downloads' recorded values and the tier↔strength invariant — owner decision, not I73.
2. **Search facets** index canonical confidence (see §06).
3. **Frozen copies** retain superseded notes (see §06).
4. Case-sensitivity fragility found & fixed during implementation (rationale match now case-insensitive; output hashes unchanged, verified).
5. No browser visual QA with production CSS/subpath hosting; HTML/a11y/mobile-viewport structure verified locally.
