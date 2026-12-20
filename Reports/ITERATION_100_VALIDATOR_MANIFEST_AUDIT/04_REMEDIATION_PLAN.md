# 04 — Remediation plan (for Iteration 101; not implemented here)

## Final decisions

1. **Authoritative repository for cleanup: the public repository**
   (`chemical-engineering-landscape`). The internal repository remains
   authoritative for *scientific release production only*. Validator/manifest
   code, builder, website and regressions are cleaned up in public; internal
   release production continues there independently and connects via the
   pinned-hash transfer scripts (which already live in public).
2. **Iteration 99 synchronization: none needed into internal.** I99 changed
   public presentation/builder code only; internal website code is a frozen
   1.7 ancestor. Controlled synchronization at the *data* layer already works
   (transfer gate). The only internal-side action worth doing is marking its
   stale website-code copies superseded (F08, documentation-only).
3. **Defects worth fixing, in order:** F02 (mixed-authority counts in
   `validate_website` §3) → F03 (single freeze-governance implementation) →
   F06 (re-verify release manifest inside routine validation) → F04 (one
   sha256 helper) → F07 (gloss validator single-run) → F01 (document the 1.11
   post-transfer amendments; add cross-repo check to the release checklist) →
   F05 validator-internal read caching → F08/F09 documentation markers.
   F05's builder↔validator re-hash is **intentional defence-in-depth — do not
   remove it.**

## Minimal Iteration 101 scope (public repository only)

**In scope (code):**

1. `validate_website.py` §3: derive *all* expected route counts from the
   current release (`meta.json: release_id`), extending the existing I71/I88
   pattern to fields/faculty/trends/topics; delete frozen-`Data/` loads.
2. `validate_website.py` §1: delegate freeze governance to the single
   implementation in `verify_freeze_checksums.py` (import its per-entry
   verdict or subprocess it like the gloss guards), covering script
   checksums + amendment legality; delete the subset reimplementation.
3. `validate_website.py`: add release-manifest re-verification (self-hash vs
   manifest D's recorded `release_manifest_sha256`, plus B′ entry hashes).
4. One shared sha256 helper; migrate `validate_website`,
   `verify_freeze_checksums`, both release-transfer scripts, and
   `builder_io` to it (behaviour-identical swap).
5. `validate_website` gloss guards: run each inventory once (tier-3 internal
   term-gloss pass counts as the term-gloss check), preserving exit-code
   propagation and surfacing the validator's own summary line on failure.
6. Validator-internal page-text cache for §4/§7/§8 reuse (same run, no
   semantic change).

**In scope (documentation, append-only):**

7. Post-transfer amendment addendum for CONTENT-RELEASE-1.11 (new note file
   under `Data/Transfer/` listing the 29 amended public files with provenance;
   transfer manifest itself is hash-pinned history and must not be rewritten).
8. Public README release-range correction (F09).
9. Internal-repo superseded-code marker + `PROJECT_STATUS.md` refresh —
   *documentation-only edits in the internal repo*, explicitly excluding any
   code synchronization. (If the owner prefers zero internal edits, items 9
   can be deferred without affecting 1–8.)

**Explicitly out of scope:** any change to manifest formats or hashes of
existing manifests; merging the four manifest systems; touching release
payloads; builder output changes of any kind; internal release-production
scripts; new dependencies; renaming archived scripts.

## Tests required to prove no guarantee was weakened

1. **Verdict-preservation battery (must be green before and after, unchanged):**
   `build_website_data.py` (byte-identical derived outputs — `git status`
   shows zero diff in `Site/src/data`, `Site/public` after regeneration),
   `npm run build`, `validate_website.py` (same checks list plus the new
   release-manifest and script-checksum coverage; 0 errors/0 warnings),
   `validate_discovery_relationships.py`, `regression_current.py`,
   `regression_iteration_15.py`, `regression_iteration_96.py`,
   `regression_iteration_99.py`, `verify_freeze_checksums.py`, and both
   transfer scripts' `--verify-only` (1.11 expected to *report* the known
   F01 divergence rather than pass silently — document its output).
2. **Negative/equivocation tests (new, in a scratch copy — never against the
   real tree):**
   - Tamper one byte in a copy of a release file → builder gate *and* new
     `validate_website` release-manifest check both fail.
   - Tamper a frozen build-tooling script → full verifier fails; website
     validator (post-delegation) also fails (pre-101 it passed — the Δ is the
     point, and must be demonstrated).
   - Invalid freeze amendment fixture (wrong category/action) → single
     implementation rejects it in both entry points.
   - Count-drift fixture: synthetic release with a field count differing from
     frozen lineage → §3 expectation follows the release (pre-101 code would
     false-fail; post-101 passes the count check while other checks still
     guard content).
3. **Hash-helper equivalence:** shared helper reproduces every entry in
   manifests A, B′(1.12), D and both transfer manifests (scripted assertion
   over all four manifest files, both repos' 1.12 copies).
4. **Gloss single-run:** validation output shows each inventory executed once
   with identical verdicts; a deliberately broken gloss fixture still fails
   the website gate with the validator's message.
5. **Performance sanity:** time `validate_website.py` before/after; the
   page-cache change must not increase runtime, and total hashing unchanged
   or reduced — report numbers in the 101 validation report.

## Risks and sequencing notes

- F02/F03/F06 all touch `validate_website.py`, currently a single-pass
  script with sequential numbering (§§1–8). Land them as separate commits
  within 101 so any verdict change is attributable to exactly one change.
- The shared-helper migration (F04) touches transfer scripts whose pinned
  hashes (internal manifest SHA constants) must not change meaning — the
  equivalence test in (3) is the gate.
- F01's addendum must be append-only: editing
  `CONTENT-RELEASE-1.11_MANIFEST.json` (transfer) would break its own
  recorded provenance; a sibling note file avoids that.
- Nothing in 101 should alter derived website outputs. If regeneration after
  101 produces *any* diff in `Site/src/data`/`Site/public`, treat it as a
  failed guarantee-preservation test and stop.
