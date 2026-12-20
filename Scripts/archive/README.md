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

Iteration 125 addition: the three executed one-shot transfer scripts were
also archived here (audit: `Reports/ITERATION_124_TRANSFER_SCRIPT_AUDIT/`).
Unlike the Iteration 62 files they are NOT part of the freeze
`script_checksums` and need no amendment; `verify_freeze_checksums.py` is
unaffected by the move.

- `transfer_release_1_11.py` (from `Scripts/`) — controlled transfer of
  CONTENT-RELEASE-1.11 from the internal repository (commit `d942c48`).
  Archived, not deleted, because it is the recorded precedent the 1.12
  transfer cites and encodes the 1.11 allowlist/exclusions.
- `transfer_release_1_12.py` (from `Scripts/`) — controlled transfer of
  CONTENT-RELEASE-1.12, the current production release (commit `3eeaf50`).
  This is the most recent historical template for a future release — NOT a
  supported current workflow, and NOT reusable unchanged: its pinned
  manifest/edu-layer hashes, release IDs, paths and allowlists are
  1.12-specific. For a future governed release, move/copy it back into
  active tooling only after reviewing and adapting all of those.
- `transfer_educational_layer_1_2.py` (from `Scripts/`) — fail-closed
  transfer of EDUCATIONAL-LAYER-1.2, including the I37 guide-body
  sanitisation rules (commit `d942c48`). Archived, not deleted, because it
  is the sole executable specification of those sanitisation rules; the
  transfer manifest logs outcomes, not rules.
