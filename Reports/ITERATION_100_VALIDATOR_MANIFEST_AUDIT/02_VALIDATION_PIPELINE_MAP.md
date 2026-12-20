# 02 — Validation pipeline map

Four distinct manifest systems exist. They are easily conflated; the map
below separates them. All paths are public-repository unless stated.

## The four manifests

| Manifest | Location | Produced by | Consumed by | Covers |
|---|---|---|---|---|
| **A. Phase-3 freeze manifest** | `Data/PHASE3_DATA_FREEZE_MANIFEST.json` (90 files + 19 `validation.script_checksums`) | Phase-3 freeze tooling (archived) | `verify_freeze_checksums.py`; `validate_website.py` §1 (subset) | Frozen provenance baseline (`PHASE3-FREEZE-2026-12-12`): canonical `Data/**` + frozen reports + build scripts |
| **B. Content-release manifest** (per release) | `Data/Releases/<rel>/RELEASE_MANIFEST.json` + `MANIFEST_SELF_SHA256.txt` | Internal release production; public copy minted by transfer scripts | Builder (`builder_io.ReleaseIO.verify_release`); transfer `--verify-only` | Immutable release payload (133 internal / 125 public files for 1.11–1.12) |
| **C. Transfer manifest** | `Data/Transfer/CONTENT-RELEASE-1.12_MANIFEST.json` (+1.11) | `transfer_release_1_12.py` | Humans/auditors; transfer postflight | Source→destination mapping, pinned internal manifest SHA, exclusions, validation summary |
| **D. Website-data manifest** | `Site/src/data/website-data-manifest.json` (142 files) | `build_website_data.py` tail (hashes every derived file it/globs) | `validate_website.py` §2 | Derived website inputs under `Site/src/data`, `Site/src/content`, `Site/public` |

Amendment overlay for A: `Scripts/freeze_amendments.json` (append-only;
categories canonical-data [never amendable] / frozen-report / build-tooling,
each with legal actions — enforced only by `verify_freeze_checksums.py`).

## Pipeline (public repository)

1. **Release production (internal).** Corrections adjudicated in the internal
   workspace (`Reports/CORRECTION_INTEGRATION*/_build_release.py`,
   `_validate_release.py` — untracked working scripts), release directory +
   manifest B minted there. Internal `Scripts/` validators are 1.7-era and play
   no role in current production beyond the workspace's own ad-hoc validators.
2. **Transfer (public-side script, internal read-only).**
   `transfer_release_1_12.py`: verifies pinned internal manifest SHA
   (`EXPECTED_MANIFEST_SHA`), every source hash + byte size, exact source
   file-set, self-checksum, README path hygiene; copies the allowlist
   (8 documented exclusions: correction history + 7 derived provenance files);
   mints public manifest B′ (125 files) and transfer manifest C; postflight
   re-hashes destination and re-checks exact file-sets. Fail-closed,
   idempotent, refuses to overwrite an existing destination.
3. **Builder input gate.** `build_website_data.py` loads the release through
   `builder_io.ReleaseIO`: `verify_release()` hashes **every** file in B′
   (125) plus the manifest self-hash, aborting on any mismatch before a single
   record is read. Derived-view passes then apply documented transformations
   (superseded-publication exclusion, provenance sanitisation, display
   terms) to in-memory copies only.
4. **Website-data manifest generation (D).** At build end the builder hashes
   every derived output (142 files: `Site/src/data/*.json`, derived field
   markdown, search/discovery/compare/tier3 indexes, evidence-data, downloads)
   and records `release_manifest_sha256` (from B′) in D.
5. **Website validation.** `validate_website.py` (writes
   `Reports/WEBSITE_VALIDATION_REPORT.md`; read-only otherwise):
   - §1 re-hashes A's 90 files (subset logic: frozen-report hash-refresh
     amendments only; script_checksums **not** checked here);
   - §2 re-hashes all 142 files in D;
   - §3 route completeness: expected page counts loaded from **frozen
     `Data/` lineage** for fields/faculty/trends/topics, but from the
     **current release** for publications (I71 patch) and methods (I88 patch);
   - §4 internal-link integrity over all dist HTML (set-lookup existence, I84);
   - §5/5b/5c search manifest + shard counts, size budgets, SEO surface;
   - §6 external-URL scan of client JS; §7 disclosure terms on first 8 pages;
   - §8 Iteration-15 spot checks (guide claim arithmetic, EM-01/TF-01/trends/
     PUB-0003/MTH-010/TEC-001/evidence render assertions);
   - subprocess guards: `validate_term_glosses.py`, then
     `validate_tier3_glosses.py` (which itself re-runs the term-gloss validator).
6. **Discovery validation.** `validate_discovery_relationships.py`: endpoint
   existence, label census, route existence for 2,997 nodes, claim→source
   edges vs register, exclusion of UNVERIFIED_ATTRIBUTION links, canonical
   subfield/claim node counts **derived from the release named in the graph**
   (I62 fix for a previously hardcoded pair).
7. **Regression suites** (run manually after build; not chained by any runner):
   - `regression_current.py` (I63): release-agnostic invariants; counts
     recomputed from data, no hardcoded totals — the design the other suites
     have been converging toward.
   - `regression_iteration_15.py`: current-release guard **hardcodes
     CONTENT-RELEASE-1.12 as an intentional tripwire**, plus recomputed
     guide/claim/tier/DOI invariants (overlaps validate_website §8).
   - `regression_iteration_96.py` / `_99.py`: iteration-scoped checks
     (typed registered counts, discovery notes/order, flow figures, then
     symmetrisation/superseded/truncation/focus/deep-link markers).
8. **Freeze verification (standalone).** `verify_freeze_checksums.py` —
   the full governance implementation for A (90 + 19 script entries,
   category/action/amendment-hash legality). Not invoked by
   `validate_website.py` (which reimplements a subset at §1).

## Internal-only vs transferable handling

- **Internal-only (never transferred):** correction history, 7 derived
  provenance files (profile/evidence/identity/run-manifest), the whole
  correction-integration workspace, personal research folders, disk-safety
  tooling, and releases 1.8–1.10 (never adopted by the website).
- **Transferable:** the allowlisted release payload, byte-identical in 1.12
  (1.11 exception: Finding F01). Website *code* is public-authored and never
  flows internal-ward.
- **Stale-assumption watchpoints:** §3's frozen-lineage loads (F02);
  `regression_iteration_15`'s hardwired release (intentional tripwire, but it
  will fail — by design — until edited at the next release boundary);
  internal `PROJECT_STATUS.md` version claims (F08).

## Duplication / efficiency inventory (evidence for §03)

- **sha256 helper reimplemented ≥10×** with identical 1 MiB-chunk code:
  `builder_io.ReleaseIO.sha256` (static), `validate_website.sha`,
  `verify_freeze_checksums.sha`, `regression_current.sha`,
  `regression_iteration_15.sha256`, `transfer_release_1_11.sha256`,
  `transfer_release_1_12.sha256`, both educational-layer transfers, plus
  inline hashlib in `validate_phase2/3.py`, `validate_term_glosses.py`.
- **Hashing passes in one full cycle:** builder verifies 125 release files;
  builder then hashes 142 derived files for D; validator re-hashes 90 freeze
  files (§1) + 142 derived files (§2); transfer verify-only re-hashes
  133 + 125. The freeze set and release set overlap heavily (frozen `Data/`
  lineage vs release copies are different paths, so no dedupe is trivially
  safe — but §1+§2 within one validator run hash ~232 files, and the builder
  run moments earlier hashed 267).
- **Repeated reads:** `validate_website` reads every dist HTML page for §4,
  re-reads the first 8 pages for §7, re-reads sampled pages repeatedly in §8
  (`_dist_text`/`_dist_raw` per assertion), and concatenates all client JS
  for §6. Regression suites each re-load the same JSONs independently.
- **Logic duplication:** freeze-amendment handling (§1 subset vs full
  verifier); guide claim-arithmetic asserted in `validate_website` §8,
  `regression_iteration_15`, and iteration suites; typed-count reconciliation
  in `regression_iteration_96` and builder-internal assertions.
- **Coupling:** `validate_website` → subprocess ×2 gloss validators (tier-3
  re-runs term-gloss ⇒ that validator executes **twice per validation run**);
  builder mid-file imports of `builder_compare`/`builder_tier3` at its tail;
  validators reading builder *outputs* (D, meta.json) rather than the release
  directly, which is correct for integrity but chains failure modes.
