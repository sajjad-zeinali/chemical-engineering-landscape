# 03 — Duplication and maintainability

I101 already removed the worst validation duplication (single freeze
authority, single canonical gloss run, shared `_hashing`, release-derived
counts). What remains divides cleanly into **genuine duplication worth a
gated fix**, **intentional defence-in-depth that must not be merged**,
and **fragile hard-codings** that are cheap to fix safely.

## Genuine duplication (fixable, gated)

### C-04 (P2) — Local SHA-256 copies in active-adjacent scripts

I101-F04 deliberately scoped migration to the pipeline
(`builder_io`, `validate_website`, `verify_freeze_checksums`, transfer
1.11/1.12). Remaining file-hash copies outside that scope, measured by
grep: `transfer_educational_layer_1_2.py` (tracked, active),
`transfer_educational_layer_1_1.py` (untracked, historical),
`regression_current.py`, `regression_iteration_15.py`,
`validate_phase2.py`, `validate_phase3.py` (×2 — one is string hashing),
plus 3 under `Scripts/archive/`. (`validate_term_glosses.py`’s two
`hashlib.sha256` uses hash strings, not files — not helper candidates.)

- **Migrate:** `transfer_educational_layer_1_2.py` only, in the next
  phase (same alias pattern as I101; prove with its validator +
  byte-identical educational package hash).
- **Optional:** `regression_current`/`regression_iteration_15` (test
  code; benefit ≈10 lines each, churn risk low but non-zero — suite must
  still pass 27/27 and 25/25).
- **Must NOT migrate:** `validate_phase2/3.py` (freeze
  `script_checksums`; `validate_phase3` is a hash-refreshed amendment)
  and everything under `archive/` (freeze-pinned bytes). Migrating
  those would require governance amendments — out of cleanup scope.

Files: `Scripts/transfer_educational_layer_1_2.py` (evidence: grep +
I101 report’s not-migrated list). Benefit: one hash implementation in
the active pipeline. Risk: low. Effort: <1 h. Automatable: no — needs
the educational validator run. Approval: phase scope.

### C-03 (P2) — Release identity hard-coded in the builder, derived elsewhere

`build_website_data.py` lines 24–25 hard-code
`RELEASE = …/CONTENT-RELEASE-1.12` and `RELEASE_ID`, while
`release_counts.current_release_id()` (I101) derives the release from
`Site/src/data/meta.json` for the validators, and `meta.json` itself is
builder-written from the release it read. A future 1.13 bump therefore
requires editing the builder *and* keeping three derivations in sync —
exactly the frozen-lineage drift I101-F02 removed from the validator.

Fix shape (next phase, gated): derive `RELEASE_ID` from meta at builder
start (meta is written from the verified release manifest, so the gate
order must be: manifest pin → ID → verify), or single-source the pair
in one constant block with an assertion against `meta.json`. Required
tests: byte-identical regeneration of all 76 generated files (I101’s
proven method) + full battery. Risk: medium (builder is the release
gate). Effort: 1–3 h. Automatable: no. Approval: phase scope.

### C-11 (P3) — Repeated small plumbing in validators

`load(path)`/`loadj`, JSON-lines readers and `ROOT = dirname(dirname(
abspath(__file__)))` recur in ~15 scripts with minor variations, as do
`open(..., encoding="utf-8")` boilerplate lines. A shared
`Scripts/_io_utils.py` (next to `_hashing.py`/`release_counts.py`)
would remove ≈150–250 lines. **Recommendation: P3, low priority.**
The scripts are small, independently runnable, and churn risk (encoding
quirks, BOM handling — note `transfer_release_1_11` deliberately uses
`utf-8-sig`) outweighs the saving. Extract only if the same helper is
needed by new code; do not refactor-for-cleanliness across 15 files.

## Intentional duplication — do not merge

### C-05 (P2, document-don’t-delete) — `validate_website` §8 vs `regression_iteration_15.py`

§8 (“Iteration 15 spot checks run: EM-01, TF-01, trends, PUB-0003,
MTH-010, TEC-001, evidence”) re-asserts a subset of the standalone
25-check suite inside the website gate. They look duplicated because
they are — deliberately: §8 runs in CI on every build, the standalone
suite is the deep manual check, and I84/I102 both relied on the pairing.
Merging them would couple the CI gate to dist-fixture assumptions of
the standalone suite. **Recommendation:** keep both; add a one-line
cross-reference comment in each naming the other (P3 documentation
touch, bundled with any C-04 test-code migration). Risk if merged:
silent loss of a gate — explicitly avoid.

### Defence-in-depth that resembles duplication

- **Three release verifications** (builder pre-generation gate,
  transfer `--verify-only`, website §2b) hash the same manifests at
  different lifecycle points. I101 added §2b precisely because the
  other two cannot see post-build edits. Keep all three.
- **Freeze verifier vs website §2:** different objects (frozen inputs
  vs derived outputs) — not duplication after I101.
- **Navigation validator vs website §4 links** (D-02 in `02_…md`):
  functional overlap, different eras/surfaces; keep both until an
  equivalence proof exists.
- **Phase validators (1/2/3) vs current validators:** frozen lineage
  gates for the Phase-3 baseline, pinned by freeze checksums. Historical
  by governance, not redundant by accident.
- **Search/evidence/download JSON triplets** in `Site/public`: same
  records in three shapes for three static consumers. This is payload
  duplication (addressed as weight in C-06), not code duplication;
  eliminating a shape would break a page.

## Excessive abstraction / indirection — assessment

- The builder’s `builder_io / builder_text / builder_derived /
  builder_compare / builder_tier3` split (I62, completed I81–I84) is
  load-bearing modularisation, already proven byte-identical. The
  remaining monolith is `build_website_data.py` itself (1,426 lines):
  search-index construction (~lines 500–800), discovery construction
  (~820–1050) and field-guide assembly (~1100–1200) are the natural
  next extraction candidates — **P3, optional**, gated by the
  byte-identical regeneration proof. Do not extract speculatively;
  each extraction must land as its own verifiable iteration.
- `_hashing.py` (19 lines) and `release_counts.py` (116 lines) are the
  right grain: single-purpose, fixture-tested. No circular imports
  exist among pipeline scripts (`builder_* → _hashing` only;
  `validate_website → release_counts/_hashing`; regressions import
  builders’ text helper in one case). The fragile edge is the
  `sys.path[0]` import convention (I102 Q3): every script assumes
  invocation as `python Scripts/<name>.py`. That is documented,
  universal in this repo’s history, and works in CI — hardening it
  (path guard) is a P3 bundled with any import-touching change, not a
  standalone refactor.
- `validate_website.py` hard-codes the project base path (line 112)
  and sitemap origin prefix, duplicating `astro.config.mjs`
  `site`/`base` — **P3**: derive from one config read or assert
  equality. Risk if ignored: a future repo rename silently breaks link
  checking. Risk if fixed carelessly: low, covered by the validator’s
  own green run.

## Near-duplicate components/pages

No near-duplicate component pair was found: the 13 components each own
a distinct rendering role (badges vs legend vs cards vs panels), and
the two largest pages (compare, search) share only generic fetch/render
plumbing while serving different user journeys (side-by-side record
comparison vs faceted type search). Extracting their inline scripts
into `src/scripts/` modules is C-07 in `04_…md` — a testability and
maintenance win, not a deduplication of logic.
