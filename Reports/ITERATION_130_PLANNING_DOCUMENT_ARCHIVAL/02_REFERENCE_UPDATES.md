# 02 — Reference Updates and Residual Sweep

## Updated (authorized)

- `DATA_AND_WEBSITE_ARCHITECTURE.md:109` — D1-template citation now resolves to
  `Reports/PLANNING_BASELINE_2026-12-12/PROJECT_MASTER_PLAN.md` (file verified present, hash-identical).
- `README.md:261` — exactly one archive pointer line added (count verified: 1 occurrence).

## Sweep results (tracked files outside `Reports/` and the archived copies themselves)

| Remaining old-path mention | Location | Disposition |
|---|---|---|
| `RISKS_AND_QUALITY_CONTROL.md` (bare filename, present-tense pointers) | `RESEARCH_METHODOLOGY.md:167` (authority-hierarchy context), `:186` ("Detailed standards… are in `RISKS_AND_QUALITY_CONTROL.md`") | **RESIDUAL STALE LIVE REFERENCE — flagged, not edited** (see below) |
| `FACULTY_DATA_INTEGRATION_PLAN.md` §6 rules citation | `Scripts/archive/build_phase2_derived.py`, `build_phase2_mapping.py` (docstrings) | Historical — archived scripts' contents frozen; correct as provenance |
| Bare filenames inside the four moved documents | within `Reports/PLANNING_BASELINE_2026-12-12/` cluster | Historical content preserved verbatim (incl. Master Plan's supporting-docs list); cluster co-location keeps them mutually findable |

## Residual issue (reported per stop condition, not improvised)

`RESEARCH_METHODOLOGY.md` (a live, README-linked document) contains two bare-filename pointers
to `RISKS_AND_QUALITY_CONTROL.md` that no longer resolve at the repository root. This iteration's
constraints authorized modifying **only** the Architecture line and one README line, so these were
left untouched rather than expanded scope. Impact is navigational only (the filename remains
unique in the repo and findable by search; no build/runtime dependency). Recommended follow-up:
one-line path updates at `RESEARCH_METHODOLOGY.md:167,186` to
`Reports/PLANNING_BASELINE_2026-12-12/RISKS_AND_QUALITY_CONTROL.md`, under separate approval.
Historical references in Reports/, CHANGELOG, transfer manifests, and archived scripts were
preserved verbatim throughout, as required.
