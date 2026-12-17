# Correction Register — Iteration 12

## Class A — Confirmed scientific/data errors (corrected via Release 1.6)

**CORR-0024 — CLM-BI00097 sourced (claim traceability).**
- *Was:* `ASSUMPTION`/`LOW`, `source_ids=[]`, notes "NO_CITABLE_DATA_FOUND …
  equation given as widely taught background". FLD-BI-05 cites this claim
  inline for the Higuchi equation, then narrates it superseded via
  `CLM-BI00179` — which already named `SRC-BI0063` (Higuchi 1963).
- *Evidence:* `SRC-BI0063` record in-dataset (`VERIFIED_CROSSREF_METADATA`);
  Crossref API for DOI 10.1002/jps.2600521210 matched title/author/journal/
  pages/year exactly (Iteration 12, this audit).
- *Fix (1.6):* `VERIFIED_FACT`/`HIGH`, `source_ids=[SRC-BI0063]` in
  `registry/claims.jsonl` + `registry/claims_BI.jsonl`; notes preserve the
  original state and resolution. Confidence: **HIGH**. Affected pages:
  FLD-BI-05 (claim marker now resolves to a sourced claim), evidence/
  search derived views (regenerated). Downstream validated ✓.

**CORR-0025 — mapping_summary provenance stamp.**
- *Was:* `release=CONTENT-RELEASE-1.2`, `generated=2026-12-12` inside
  Release 1.5 (`faculty/mapping_summary.json`), propagating to website
  `summary.json`.
- *Fix (1.6):* stamp → `CONTENT-RELEASE-1.6` / `2026-12-17`. Counts unchanged
  (independently recomputed correct). Confidence: **HIGH**.

## Class B — Confirmed technical/presentation errors (corrected)

- Builder authority strings 1.5→1.6 (10 lines; backup
  `build_website_data_ORIGINAL_BACKUP.py` in this directory) + derived
  regeneration (8 files changed; hashes preserved PRE/POST).
- Root README: authority →1.6 (3 edits), links 1,301→1,302 (1 edit).
- Site README: authority →1.6 (3+1 edits), links →1,302 (1 edit). Backups in this directory.
- *Deliberately not changed:* `StatusBadge.astro` historical comment (non-presented).

## Class C — Likely issues, insufficient evidence / cosmetic (left unchanged, documented)

- 71 distinct `verification_status` strings → recommend controlled vocabulary in a future release.
- 15 sourceless gap-marker claims with `HIGH` confidence (search-completeness semantics) — labels/notes make meaning clear; no change.
- FLD-RE-* zero-equation fields — plausible for qualitative domains; no error evidence.

## Class D — Outdated information

None established: no reliable current external source contradicted dataset
content in sampled checks. (Faculty affiliation currency was *not*
externally re-checked — see limitations; absence of findings ≠ proven current.)

## Class E — Disputed interpretations

None identified in examined material.

## Release consequence

CORR-0024/0025 affect canonical records ⇒ successor release **CONTENT-RELEASE-1.6**
created per governance (see `RELEASE_1_6_DOCUMENTATION.md`). Releases 1.1–1.5
and Phase 3 freeze untouched (re-verified 133/133 + 109/109 after all work).
Original values preserved in 1.6 `CORRECTION_HISTORY.jsonl` + `VERSION.json` + this register.
