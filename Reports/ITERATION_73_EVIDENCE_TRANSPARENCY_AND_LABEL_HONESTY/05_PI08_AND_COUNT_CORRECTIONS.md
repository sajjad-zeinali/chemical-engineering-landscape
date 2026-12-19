# 05 — PI-08 and count/denominator correction record

## Authoritative count rule (verified, then stated everywhere)
`claim_count` = distinct CLM IDs cited in the whole field document; `source_count` = distinct SRC IDs cited in the whole document (frontmatter coverage notes included in the text searched — this is what made 66/67 reconcile pre-edit, incl. FLD-EN-09 whose notes cite 2 claims not repeated in the body; the builder's References panel intentionally extracts body markers only, a different, labelled set).

## Corrections applied (release docs, manifest re-hashed)
| File | Change |
|---|---|
| `FLD-PI-08.md` | §A pulp sentence → covered/closed-gap (CLM-PI00150/51); §B.4 denominator gloss; coverage-note rule sentence → standard rule |
| `FLD-PI-03.md` | Coverage-note rule sentence → standard rule |
| `FLD-TF-05.md` | Removed contradictory trailing registry-rule sentence; kept its correct opening definition + clarifier that subfield claims are counted |
| `FLD-EM-02.md` | Coverage-note rule sentence → standard rule |
| `FLD-MA-07.md` | Footer note → distinct-in-doc (19); Claim IDs list completed to full distinct set |
| `FLD-EN-04.md` | Frontmatter `claim_count 7→6` (only genuine numeric error) |
| `STATUS_SEMANTICS.md` | Stage 10 section: DIRECT_PRIMARY derivation, display-confidence rule, empty-primary semantics, count rule |

## Verification
- Post-edit recount (whole-document distinct vs frontmatter, all 67 release docs): **0 mismatches**.
- Dist inspection: PI-08 "gap … is closed" ✓, "different denominators" ✓, stale phrase absent ✓; EN-04 Site copy `claim_count: 6` ✓; MA-07 footer ✓.
- No count was changed to force agreement: 66 values already matched the verified rule; only EN-04's value was wrong against its own document.
