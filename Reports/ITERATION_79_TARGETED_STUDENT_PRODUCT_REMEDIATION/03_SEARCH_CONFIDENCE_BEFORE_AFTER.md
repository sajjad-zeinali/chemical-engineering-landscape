# 03 — Search-confidence alignment: before / after (I78-F01)

## Change (builder derived layer only)

`Scripts/build_website_data.py`:

1. Faculty search row: confidences now built from
   `display_confidence or confidence` (embedded faculty arrays already
   carry the I73 derivation). Canonical `confidence` untouched in payloads.
2. Discovery notes (both field→faculty and faculty→field sites): note text
   now uses `display_confidence or confidence`.

No release record, classification, provenance, download, or explanation
text was modified. Downloads still export both columns; the 15 capped rows
still differ between them (verified by CSV recomputation post-fix).

## Reproduced cases — live browser verification (rebuilt site)

| Case | Before (I78) | After (I79) |
|---|---|---|
| Search `Habib Ale-Ebrahim`, no facet | Badge `Confidence: HIGH, MEDIUM`, matches HIGH | Badge `Confidence: MEDIUM` only |
| … + Confidence=HIGH | **Matched** (false High) | **No matches** ✅ |
| … + Confidence=MEDIUM | Matched | Matched (unchanged) ✅ |
| Faculty index AUT-014 (control) | High excluded / Medium included | Unchanged (regression + payload basis identical) |
| Search `Farhad Khorasheh` + MEDIUM | **No matches** (false negative) | **1 match**, badge `MEDIUM, HIGH, LOW` ✅ |
| Discovery edges on 15 capped links | 30/30 notes `confidence High` | **0 High / 30 Medium** ✅ (payload recomputation) |

## Unintended-effect checks

- All 12 capped faculty compared person-level (`evidence/search_confidence_before_after.csv`):
  exactly the expected set changes — AUT-013/AUT-014 lose HIGH; AUT-001,
  AUT-011, AUT-018, SUT-018 gain MEDIUM; others' sets identical.
- Facet value lists still offer HIGH/MEDIUM/LOW/N_A (claims keep N_A;
  uncapped faculty keep HIGH). Search manifest rebuilt with the same keys.
- Claim search rows untouched (claim confidence is a separate axis; builder
  line for claims unchanged).
- Builder rerun produces byte-identical search/discovery/vocab/links/
  downloads hashes (determinism check, §09), so no collateral payload drift.
- Regression R06b (confidence-label presence) still PASS in the full
  22-check run.
