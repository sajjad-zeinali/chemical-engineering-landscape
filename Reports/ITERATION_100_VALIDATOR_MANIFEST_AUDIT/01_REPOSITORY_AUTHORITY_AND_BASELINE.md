# 01 — Repository authority and baseline

Inspected read-only on 2026-12-20. Hashes below are SHA-256 prefixes computed
in this audit over both working trees.

## Public repository — `chemical-engineering-landscape`

- HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e` ("publish scientifically
  verified content release 1.12"), branch `main`.
- Working tree: **12 tracked-modified files — exactly the Iteration 99 change
  set** (`Scripts/build_website_data.py`, `Scripts/builder_text.py`,
  2 templates, regenerated derived data) — plus 34 untracked paths (report
  folders I24, I80–I99, PI25–32, owner-decision prep,
  `Scripts/transfer_educational_layer_1_1.py`, `regression_iteration_99.py`).
  Nothing else modified; no stash risk to the I99 work.
- `Scripts/`: 46 files. The live builder is modular
  (`build_website_data.py` 78,620 B + `builder_io/text/derived/compare/
  tier3.py`), validators include `validate_website.py` (18,934 B),
  `validate_discovery_relationships.py`, `verify_freeze_checksums.py` (5,980 B,
  governance-amendment aware), `validate_term_glosses.py`,
  `validate_tier3_glosses.py`, `validate_navigation_integrity.py`,
  `regression_current.py`, `regression_iteration_15/96/99.py`, and the
  `transfer_release_1_11/1_12.py` + educational-layer transfer scripts.
  Phase-era scripts are archived under `Scripts/archive/` (I82).

## Internal repository — `Chemical_Engineering_Research_Landscape`

- HEAD `38a1653eba71ab7762bfaef94fc35fa20202d103` ("records: preserve Audit 60
  and Iterations 63–65 reports"), branch `main`, **no remote**.
- Working tree: **0 tracked modifications, 294 untracked paths** — principally
  the release-production workspace: untracked
  `Data/Releases/CONTENT-RELEASE-1.8/1.9/1.10/1.11/1.12/`,
  `Reports/CORRECTION_INTEGRATION*/` (adjudication CSVs, `_build_release.py`,
  `_validate_release.py`, dozens of `_a*/_b*/_j*` working scripts),
  `PROJECT_STATUS.md`. Its committed `Documentation` role statement
  (`PROJECT_STATUS.md`, itself untracked) designates it "authoritative
  scientific source… Research, evidence, taxonomy, corrections, and versioned
  scientific releases. No git remote; never pushed." That document is now
  stale in its facts (it still records internal release 1.9 / public 1.7 and
  an older public HEAD) but correct in its role split.
- `Scripts/`: 31 files, all 1.7-era ancestors. `build_website_data.py` is the
  36,066 B monolith (no `builder_*` modules); `validate_website.py` is 6,441 B
  (pre-governance, pre-I71/I88 patches); `verify_freeze_checksums.py` is
  1,591 B (no amendment categories). Of the 8 paths present in both repos'
  `Scripts/` top level, only 3 are byte-identical; the identical phase scripts
  in public now live under `Scripts/archive/` (I82 move).
- Internal-only tooling: `Scripts/disk-safety/` (bounded-run/storage-watchdog
  utilities + tests) — operational, unrelated to the website pipeline; and
  personal research folders (`Personal_Research_Exploration/`,
  `Research_Opportunities/`) absent publicly by design.

## Equivalence of the relevant implementations

| Component | Public (HEAD + I99 tree) | Internal | Equivalent? |
|---|---|---|---|
| Builder | 78,620 B modular (`builder_io/text/derived/compare/tier3`) | 36,066 B monolith | **No** — internal is the 1.7 ancestor; public evolved through I37–I99 |
| `validate_website.py` | 18,934 B (I62, I71, I84, I88, I54/55 subprocess guards) | 6,441 B (1.7-era) | No |
| `verify_freeze_checksums.py` | 5,980 B (governance categories + amendments) | 1,591 B (plain hash compare) | No |
| `validate_discovery_relationships.py` | 6,983 B (release-derived counts, I62) | 5,603 B | No |
| Regression suites 15/96/99, `regression_current` | Present | Absent | No (public-only) |
| Transfer scripts (release 1.11/1.12) | Present, pin internal manifest hashes | Absent (internal is the read-only source) | By design |
| Website templates (explore/institutions) | Current (I99 applied) | 1.7-era pages | No |

## Are the Iteration 99 changes present internally?

**No.** Marker checks in internal `build_website_data.py` /
`builder_text.py` (absent) / `explore/index.astro` found none of
`_related_fld_pairs`, superseded-link exclusion, word-boundary `short()`,
`scrollTrailIntoView`, `sub_full`. (The institutions page's older `.join(', ')`
at its line 60 predates I99 and is not the I99 fix.) Internal website code has
not been the development surface since the 1.7 switch commit (`25de515`).

## Content-release equivalence (the part that is supposed to match)

Manifest entry-set and hash comparison, computed in this audit:

- **1.7:** 133 = 133 files, **0 differing** — byte-identical both sides.
- **1.12:** internal 133 files → public 125 = internal minus exactly the 8
  documented transfer exclusions; **0 differing hashes** among common files.
  The public `Data/Transfer/CONTENT-RELEASE-1.12_MANIFEST.json` pins the
  internal manifest SHA `409fd521…` (= internal file's actual hash) and records
  every mapping as byte-identical copy or documented exclusion. **Intentional
  difference, correctly governed.**
- **1.11:** internal 133 → public 125 (same 8 exclusions) **but 29 common
  files differ** (incl. `fields/FLD-MA-*.md`, `registry/relations.jsonl`,
  `publications/publications.json`, `AUDIT_OVERLAY.json`). Spot inspection
  shows the public side is *newer*: it lacks "(candidate MTH addition)"
  wording (I88 DIF-C2 remediation), carries the MTH-057 SEC/GPC relations and
  PUB-0166 supersession fields. The 1.11 transfer manifest records 124 files
  as "byte-identical copy" with only README sanitised — **the divergence is
  real and undocumented** (Finding F01). Note the older public releases also
  lack 1.8/1.9/1.10 directories entirely (internal-only; website jumped
  1.7 → 1.11), so the public README's "1.1–1.12" range claim is imprecise
  (F09).

## Authority decision

- **Scientific content authority (producing immutable releases): internal.**
  Corrections are adjudicated and releases built there
  (`CORRECTION_INTEGRATION/` workspace), then transferred under pinned hashes.
- **Code authority (builder, validators, manifests tooling, website,
  regressions): public.** All implementation iterations since the 1.7 switch —
  including every validator enhancement this audit traces — were committed
  there, and the internal copies are frozen ancestors whose validators would
  now produce wrong verdicts if run (e.g. internal `validate_website.py`
  expects frozen-lineage publication counts with no superseded handling).
- **Cleanup work (Iterations 101+) belongs in the public repository.** The
  internal repo should receive only release-production work; its stale
  `Scripts/` website copies should be marked superseded (F08) rather than
  maintained in parallel.
- **Iteration 99 needs no synchronization into internal.** Controlled
  synchronization already exists where it matters — the transfer gate imports
  nothing from internal code, it verifies internal *data* by pinned hashes.
  The next release transfer will carry 1.13 data the same way; if internal
  ever needs the new builder semantics, it would import the public builder
  wholesale at that point, not cherry-pick I99.
