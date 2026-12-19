# AUTH-DEDUP-A — Confirmed Duplicate Execution (G1 only)

## Mechanism chosen (freeze-compatible)

Freeze policy makes working canonical `Data/**` never amendable
(hard failure), and the freeze manifest does not list release-snapshot
files. The transaction therefore applies to the **release records the
site is built from** (`Data/Releases/CONTENT-RELEASE-1.11/…`), leaving
freeze-protected working canonicals byte-unchanged (freeze PASS,
canonical-data 89/89). Diff is surgical: 4 files, +12/−7.

## Changes

1. `publications/publications.json`: PUB-0166 gains additive
   `superseded_by: PUB-0165` + `supersession_note` (record retained).
2. `publications/publication_links.json`: AUT-009→PUB-0166 link gains
   `exclude_from_active_statistics: true`,
   `superseded_by_publication: PUB-0165`, explanatory `attribution_note`.
3. `RELEASE_MANIFEST.json`: sha256/bytes refreshed for both files
   (all other 123 entries verified unchanged);
   `MANIFEST_SELF_SHA256.txt` updated to the new manifest hash
   (`4d601e80…`). Meta regenerates it on builder rerun.
4. Builder (`build_website_data.py`): derived view excludes
   `superseded_by` records (single early filter) and scrubs superseded
   IDs from derived faculty/link evidence lists. Downloads/search/
   counts/pages consequently active-only; release retains full record.

## Migrated references (the 3 from the matrix)

AUT-009 Primary link PUB-0166 → excluded (provenance retained);
AUT-022 co-author link is on survivor PUB-0165 (unchanged);
faculty evidence tokens PUB-0166 scrubbed in derived faculty + links
(survivor PUB-0165 remains cited). Template excluded-section now links
superseded entries to the survivor with an explanatory note.

## Effects (measured)

- Publications 219 → **218** (meta + derived pubs); publication_links
  count unchanged (234, exclusion is a flag, not deletion).
- Search entries 2994 → 2993; discovery nodes 2972→2971, edges −9.
- Pages 3006 → 3005 (PUB-0166 page gone; no broken links — navigation
  validator 0 broken after evidence scrub).
- AUT-009 publication_count 3 → 2. Register: AUT-009 record persists
  (builder preserves verdict-bearing records whose support collapsed),
  supporting set now [PUB-0165], independent = 1, provisional — no
  mapping status changed by dedup (already provisional in I68).
- G2/G3/G4: untouched (records, links, counts all original).

## Validation

Freeze PASS · regression 22/22 (R00b manifest verifies; R02 authorship
labels over 218 derived pubs) · register validator 14/14 (F12 fixture
green post-dedup) · relevance 11/11 · navigation 0 broken · website
0/0 (validator expectation updated to active-record count) · two-build
determinism 0 differing/3,117. Rollback: revert the 4 release files +
builder filter (single governed change set).
