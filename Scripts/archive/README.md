# Archived Phase-3 build scripts (Iteration 62)

These 15 one-off scripts were moved here from `Scripts/` under the Iteration 62
freeze-governance amendments (`Scripts/freeze_amendments.json`, category
`build-tooling`, action `archived`). They produced the PHASE3 freeze baseline
(2026-12-12) whose outputs now live frozen under `Data/`; the live publish
path is `Scripts/build_website_data.py`, and live validators/regression
scripts remain in `Scripts/`.

Archival evidence (Iteration 62): zero references in CI (`.github/`),
`Site/package.json`, maintainer docs, other live scripts, or `Site/src`;
`Scripts/verify_freeze_checksums.py` now reports each file as AMENDED
(archived) with its pre-move hash verified at the archived location.

Nothing is deleted. Move a file back to `Scripts/` (and it will verify again
against its frozen hash, except the two noted drift cases recorded in the
amendments) if a future governed content-release process needs it.

Iteration 63 addition: `regression_1_2.py` was also archived here. It is NOT
part of the freeze script_checksums and needs no amendment. It was the
CONTENT-RELEASE-1.2 regression suite, hardwired to that release (133-file
count, 1,301 claim-source links, retired label strings); against the current
release it failed 8/22 checks for stale-expectation reasons. Its still-valid
invariants were retargeted into `Scripts/regression_current.py` (derived
expectations, 22/22 PASS at adoption) — see the Iteration 63 decision record
in the internal reports. The file is preserved here for history; do not run
it against current releases.
`Scripts/transfer_educational_layer_1_1.py` is untracked local work and was
deliberately not moved.
