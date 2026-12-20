# 04 — Validation results

Focused validation only (amendment-scoped), per brief. Pipeline:
apply script → independent manifest recomputation → builder (checksum
gate) → site build → regressions → site validator → browser.

## Schema, endpoints, uniqueness

- Relations register: 884 rows; **0 duplicate (from, relation, to)
  triples**; new rows' key sets identical to peers; endpoints
  FLD-PS-01/FLD-PS-02 are existing canonical field IDs; relation type
  `related_to` ∈ existing vocabulary; evidence objects match peer shape
  (`field_document/section/release/claims_on_row`), claims cited exist
  (CLM-PS00005, CLM-PS00013 verified in registry).
- Canonical IDs: none added, renumbered, merged or deleted anywhere in
  the release (git diff audit below).

## Manifest / hash consistency

- Independent recomputation: **125/125** `RELEASE_MANIFEST.json` entries
  match file bytes + SHA-256; manifest SHA-256 =
  `1dfd9065c0daa5799c3c64ac202d0f01b8e7206d2800b787b2b732096774911f` =
  `MANIFEST_SELF_SHA256.txt` content; builder gate passed with the new
  hash (`release files verified: 125`) and `meta.json` carries it.
- Git diff on the release is confined to 4 files / +12 −5 lines:
  relations.jsonl (+2 appended rows only), STATUS_SEMANTICS.md (Stage 16
  append only), RELEASE_MANIFEST.json (2 entries), self-SHA pointer.
  No unrelated canonical record changed.

## Builder determinism

Re-running `build_website_data.py` after the amendment reproduced the
same derived state (discovery edges 14,946 = 14,944 + 2; skipped edges 0;
no `Site/src/content/**` churn). Site build: 3,016 pages complete.

## Existing validations (focused set)

- `Scripts/regression_iteration_96.py`: **ALL CHECKS PASSED** (typed
  counts unaffected — related_to is not a registered-method/tech type).
- `Scripts/regression_iteration_15.py`: **ALL CURRENT-RELEASE REGRESSION
  CHECKS PASSED** (exit 0).
- `Scripts/validate_website.py`: **exit 0 — errors 0, warnings 0, pages
  3,017, links 164,663** (+2 vs I96's 164,661: the two new related
  links). Same pre-existing Windows stderr thread noise as I96; verdict
  line clean.

## Rendering (Chromium, rebuilt dist under production base path)

| Surface | Result | Screenshot |
|---|---|---|
| FLD-PS-01 related rail | "Related records (9 unique)" now incl. Process Modelling and Simulation | `02-explore-PS01-related-desktop.png` (trail); rail DOM-verified |
| FLD-PS-02 related rail | "Related records (10 unique)" incl. Process Synthesis and Design | `01-field-PS02-related-desktop.png` |
| Explore from FLD-PS-01 | New "Related fields 1" group (after Technologies, before Faculty) → PS-02 with neutral note | `02-explore-PS01-related-desktop.png` |
| Compare PS-01 vs PS-02 | Related-fields row mutual (each lists the other) | DOM-verified |
| Boundary integrity | Both scope statements unchanged and rendered verbatim; no text suggests equivalence/interchangeability | DOM-verified (§A/scope read) |

## Verdict

Amendment validated end-to-end: schema-valid, evidence-complete,
manifest-consistent, deterministic regeneration, correct rendering on
all four surfaces, zero unrelated canonical changes.
