# Untouched Confirmations and Remaining Decisions

## Explicitly not executed (verified)

- **G2/G3/G4 duplicates:** records PUB-0094/0099, PUB-0176/0177,
  PUB-0189/0190 unchanged in release and derived data; statuses remain
  LIKELY_DUPLICATE in audit outputs only.
- **Abstract intake:** not enabled; no external content fetched; zero
  admissible abstracts still the state of record.
- **Thresholds/mappings:** no evidence threshold changed; active set
  remains the 5 I68/I69 mappings (AUT-022, SUT-019, UT-005, UT-004,
  UT-038); no provisional/review record activated.
- **Public deployment:** no commit/push/tag/release in the public
  repository. All public-tree changes are uncommitted working-tree state.
- **Working canonical data:** `Data/publications/` and all other
  freeze-protected paths byte-unchanged (freeze canonical-data 89/89).
- **Unrelated changes:** I66–I70 working-tree diffs preserved;
  I71 touched only: Site package.json/lockfile (AUTH-DEPS-1 pins),
  internal-repo records commit (AUTH-RECORDS-1), release G1 records +
  manifest (AUTH-DEDUP-A), builder derived-filter + evidence scrub,
  faculty template superseded-link, search stemmer (AUTH-SEARCH-1),
  website-validator expectation, register builder preservation patch.

## Remaining owner decisions

1. **Astro check unblock:** authorize a version-pairing adjustment
   beyond the exact pins (language-server/astro2tsx line that exports
   `convertToTsx` compatibly with astro 5.18.2), or accept
   build+tsc coverage indefinitely. Current state: deps installed,
   checker crashes upstream with zero project diagnostics.
2. **Dedup B2/B3/B4** (each independently; B2 needs authorship ruling).
3. **Abstract intake authorization** (AUTH-ABS-1 scope from I70).
4. **Public-tree commit/push** of the accumulated I66–I71 working-tree
   state (separate publication decision, as in I65's allowlist process).

## Suggested Iteration 72 focus

Owner-decision execution for whichever items above are approved;
otherwise evidence work only where new admissible evidence exists —
with the standing rule that thresholds and question-level honesty
(I66) do not move.
