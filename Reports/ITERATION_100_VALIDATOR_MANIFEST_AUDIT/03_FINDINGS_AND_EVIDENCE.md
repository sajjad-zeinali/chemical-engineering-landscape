# 03 — Findings and evidence

Severity: **P2** = integrity/authority ambiguity that can produce a wrong
validation verdict or silently drift; **P3** = duplication, efficiency, or
documentation defect with no current wrong verdict. Intentional differences
are listed separately at the end so they are not mistaken for defects.

## F01 — Public 1.11 release copy diverged post-transfer in 29 files; transfer manifest does not record it

- **Severity:** P2
- **Evidence:** Entry-set/hash comparison computed in this audit:
  CONTENT-RELEASE-1.11 internal manifest lists 133 files, public 125 (the 8
  documented exclusions), but **29 common files hash differently**.
  `Data/Transfer/CONTENT-RELEASE-1.11_MANIFEST.json` records 124 files as
  "byte-identical copy" and only `README.md` as sanitised — contradicted by
  the files. Spot checks show the public side carries later amendments:
  `fields/FLD-MA-05.md` lacks "(candidate MTH addition)" (I88 DIF-C2 fix),
  `registry/relations.jsonl` carries MTH-057 (SEC/GPC) relations,
  `publications/publications.json` carries PUB-0166 supersession fields.
  By contrast release 1.12 is byte-identical on all 125 common files.
- **Affected files:** `Data/Releases/CONTENT-RELEASE-1.11/**` (public copy),
  `Data/Transfer/CONTENT-RELEASE-1.11_MANIFEST.json`, internal
  `Data/Releases/CONTENT-RELEASE-1.11/**` (unchanged transfer source).
- **Impact:** The public copy of a supposedly immutable, checksum-pinned
  release was edited after transfer without a provenance record. Anyone
  re-verifying 1.11 against its transfer manifest gets unexplained failures;
  worse, it teaches contributors that release copies are editable. Current
  website impact is nil (1.12 is clean and authoritative), hence P2 not P1.
- **Recommendation:** Append-only addendum to the 1.11 transfer record (do
  not rewrite the manifest — its hash is pinned in history): list the 29
  post-transfer amendments with their iteration/commit provenance, or
  explicitly qualify 1.11 public as "transfer + documented post-transfer
  corrections". Add the cross-repo equivalence check (transfer
  `--verify-only` already implements source+destination verification) to the
  release checklist so future divergence is caught at transfer time, not by
  audit. Do **not** attempt to restore byte-identity of 1.11 — the website
  history (and I88's fixes) legitimately depends on the public copy as-is.

## F02 — `validate_website` §3 mixes authorities for expected page counts (frozen lineage vs current release)

- **Severity:** P2
- **Evidence:** `Scripts/validate_website.py` lines 59–85 load expected counts
  for fields/faculty/trends/topics from frozen Phase-3 copies
  (`Data/taxonomy/fields.json`, `Data/faculty/faculty.json`,
  `Data/trends/trend_signals.json`, `Data/taxonomy/topics.json`), then
  overrides publications (I71, lines 62–67) and methods (I88, lines 68–73)
  to read the current release named by `meta.json` — because the frozen
  copies had already diverged once each and produced wrong expectations.
  The same latent defect remains for the other four entity types: the next
  release that adds/removes a field, faculty record, trend or topic will
  make the validator fail on a correct build (or, worse, pass a build whose
  counts moved with the frozen lineage instead of the release).
  `validate_discovery_relationships.py` already solved this properly (I62:
  counts derived from the release named in `meta`/graph) — the pattern exists
  in-house.
- **Affected files:** `Scripts/validate_website.py` §3.
- **Recommendation:** Derive *all* §3 expectations from the current release
  (via `meta.json: release_id`, exactly as the I71/I88 patches do), deleting
  the frozen-lineage loads. Behaviour-preserving today (counts currently
  agree); removes a guaranteed future false alarm. This is the single
  highest-value validator fix for Iteration 101.

## F03 — Freeze governance implemented twice, with different strictness

- **Severity:** P3
- **Evidence:** `verify_freeze_checksums.py` (148 lines) implements full
  governance: 3 categories, legal-action checks, amendment current-hash
  verification, archived-script handling, and the 19
  `validation.script_checksums` entries. `validate_website.py` §1 (lines
  25–45) reimplements a subset: only `files[]`, only `frozen-report`
  `hash-refreshed` amendments honoured, script checksums unchecked, and its
  amendment lookup keeps only the *last* amendment per path via dict
  comprehension while the verifier checks category/action legality of the
  last entry against computed category. The two can disagree: e.g. an
  invalid amendment (wrong category/action) fails the verifier but is
  silently ignored-then-reported-as-missing by the website validator; a
  tampered *script* passes the website validator entirely.
- **Affected files:** `Scripts/validate_website.py` §1,
  `Scripts/verify_freeze_checksums.py`.
- **Recommendation:** Make `validate_website` delegate to the single
  governance implementation (import `verify_freeze_checksums` logic or
  subprocess it, mirroring the existing gloss-validator pattern at lines
  283–305) and report its verdict as one check. Guarantees strictly increase
  (script checksums and legality checks join the website gate).

## F04 — sha256 helper duplicated ≥10 times

- **Severity:** P3
- **Evidence:** Identical 1 MiB-chunked `sha256` implementations in
  `builder_io.ReleaseIO.sha256`, `validate_website.sha`,
  `verify_freeze_checksums.sha`, `regression_current.sha`,
  `regression_iteration_15.sha256`, `transfer_release_1_11.sha256`,
  `transfer_release_1_12.sha256`, `transfer_educational_layer_1_1.py`,
  `transfer_educational_layer_1_2.py`, plus inline hashlib in
  `validate_phase2.py`, `validate_phase3.py`, `validate_term_glosses.py`
  (census by grep in this audit). Each copy is currently correct; the risk is
  future drift (e.g. a chunking/encoding fix applied in one place only) and
  review noise.
- **Recommendation:** Introduce one shared helper (e.g. `Scripts/_hashing.py`
  or reuse `builder_io.ReleaseIO.sha256` via import — scripts already run
  with `Scripts/` on `sys.path[0]`) and migrate the pipeline-critical users
  first (builder, both validators, both release transfers). Equivalence is
  trivially provable: helper must reproduce every manifest hash in the repo.

## F05 — Repeated hashing/reading passes across the build→validate cycle

- **Severity:** P3
- **Evidence:** One release cycle hashes: 125 release files (builder gate) →
  142 derived files (manifest D generation) → 90 freeze files + 142 derived
  files again (`validate_website` §1/§2) → regressions re-load the same JSON
  payloads (15: 11 `json.load` sites; 99/96 load relations/discovery afresh).
  Within `validate_website`: all 3,023 dist HTML pages read fully for §4
  links, the first 8 re-read for §7, sampled pages re-read per §8 assertion
  (`_dist_text`/`_dist_raw`), all client JS concatenated for §6. No pass is
  *wrong*; the cost is wall-clock on every iteration and a wider surface for
  inconsistent snapshots (files changing mid-validation in watch-mode dev).
- **Recommendation:** Low-risk wins only: (a) within `validate_website`, cache
  page texts read for §4 and reuse for §7/§8 probes; (b) accept the
  builder↔validator re-hash as intentional defence-in-depth (generation vs
  verification are different trust moments) — do not " optimise" by trusting
  the builder's in-memory hashes. Quantify before/after wall-clock in 101;
  expected saving is validator-internal only.

## F06 — Routine pipeline never re-verifies the release manifest after build

- **Severity:** P3
- **Evidence:** `validate_website` verifies freeze (A) and derived data (D)
  but not the current release manifest B′: §2 hashes derived files against D,
  whose `release_manifest_sha256` field is *recorded* but never re-checked
  against the actual `RELEASE_MANIFEST.json` hash on disk, and B′'s 125 file
  hashes are only re-verified by the builder at generation time or by manual
  `transfer_release_1_12.py --verify-only`. A release file edited between
  build and validate (the F01 scenario) is invisible to the routine gate.
- **Recommendation:** Add one check to `validate_website`: recompute
  `sha256(RELEASE_MANIFEST.json)` and compare with D's
  `release_manifest_sha256` **and** spot-verify (or fully verify — 125 small
  files, cheap) B′ entries. Closes the F01 recurrence path inside the routine
  pipeline without needing the internal repo.

## F07 — Gloss validators execute twice per validation run via subprocess chaining

- **Severity:** P3
- **Evidence:** `validate_website.py` lines 283–305 subprocess-runs
  `validate_term_glosses.py` and `validate_tier3_glosses.py`; the tier-3
  script's own header (and validate_website's comment at line 294) states it
  re-runs the term-gloss validator internally. Net: term-gloss inventory is
  built and hashed twice per run; subprocess capture also truncates failure
  detail to the first output line (line 289).
- **Recommendation:** Run each <i>inventory</i> once: either tier-3 accepts a
  skip flag, or `validate_website` calls tier-3 only and treats its internal
  term-gloss pass as the single check. Preserve exit-code propagation.

## F08 — Internal repository carries stale validator copies with no superseded marker; its status doc is outdated

- **Severity:** P3
- **Evidence:** Internal `Scripts/validate_website.py` (6,441 B, 1.7-era),
  `verify_freeze_checksums.py` (1,591 B, pre-governance), monolith builder
  (36,066 B) remain runnable and indistinguishable at a glance from the live
  public tools; nothing in the internal tree states "website code authority
  moved to the public repo in 2026-12". `PROJECT_STATUS.md` still records
  internal 1.9 / public 1.7 and old HEADs. A maintainer (or agent) working in
  the wrong repo gets plausible-but-wrong validation verdicts.
- **Recommendation:** Add a short `SUPERSEDED` note at the top of the internal
  copies (or a repo-root `AUTHORITY.md` in internal pointing at the public
  repo for code) and refresh `PROJECT_STATUS.md` facts. Documentation-only;
  do not sync code internal-ward (see §01 authority decision).

## F09 — Public README release-range claim vs actual directories

- **Severity:** P3
- **Evidence:** Public `README.md` describes `Data/Releases/` as
  "(1.1–1.12)", but the public tree contains 1.1–1.7, 1.11, 1.12 only;
  1.8/1.9/1.10 exist solely in the internal repository (the website adopted
  1.11 directly after 1.7).
- **Recommendation:** Correct the README line to name the actual public set
  and note 1.8–1.10 are internal-only scientific iterations never adopted by
  the website. One-line doc fix in 101.

## Intentional differences (not defects)

- **1.12 transfer exclusions (8 files) and byte-identity:** documented in the
  transfer script + manifest C; verified identical hashes in this audit.
- **1.7 release byte-identity across repos:** verified 133 = 133, 0 diffs.
- **`regression_iteration_15` hardcodes CONTENT-RELEASE-1.12:** intentional
  tripwire (fails loudly at release boundaries until retargeted); the
  release-agnostic design lives in `regression_current.py`. Keep both roles,
  but name the tripwire explicitly in the suite's output (it already does via
  its guard check).
- **Freeze manifest never edited; amendments append-only:** governance by
  design (I62), correctly enforced in the verifier.
- **Builder-internal sanitisation of derived copies** (provenance hygiene):
  documented derived-vs-canonical deltas, not drift; canonical files are
  checksum-gated before transformation.
- **Internal disk-safety tooling and personal folders:** operational/personal
  material outside the website pipeline by design.
- **Public `Scripts/archive/` vs internal flat layout:** the I82 archival move
  is public-side only, intentional.
