# 03 — Validation results

## Byte-identical regeneration (the Step-4 gate)

SHA-256 of all **142** files listed in
`Site/src/data/website-data-manifest.json` (plus `meta.json` included
therein) was recorded before the builder change took effect, then:

```
python Scripts/build_website_data.py
→ release: CONTENT-RELEASE-1.12 | release files verified: 125
  site data files: 23 | search entries: 3019 | discovery nodes: 2997
  discovery edges: 15127 | skipped edges: 0 | derived markdown: 67
  claim-source links: 1310 | tier counts: {SECONDARY: 217, OCCASIONAL: 124, PRIMARY: 147}
  exit 0
```

Post-run hashes: **142/142 identical, 0 differing** (`BYTE_IDENTICAL`).
The derived ID took the exact former hard-coded code paths — including
`ReleaseIO.verify_release`’s 125-file checksum gate, which passed on the
resolved release — and every de-literalised note string renders
byte-identically for 1.12. `git diff --name-only HEAD` still lists
exactly 23 tracked files: the builder run introduced no new tracked
change (its writes reproduced existing bytes).

## Full battery (post-implementation)

| Command | Result | Time |
|---|---|---:|
| `verify_freeze_checksums.py` | PASS — verified 92, amended 17, problems 0 | 0.21 s |
| `validate_educational_layer.py` | PASS — `VERDICT: PASS` | 0.36 s |
| `transfer_release_1_12.py --verify-only` | PASS — source 133, public 125, exclusions absent | 0.43 s |
| `validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, errors 0, warnings 0 | 0.33 s |
| `regression_iteration_15.py` | PASS — all current-release checks | 0.37 s |
| `regression_iteration_96.py` | PASS — 13/13 | 0.22 s |
| `regression_iteration_99.py` | PASS — 24/24 | 0.29 s |
| `regression_current.py` | PASS — 27/27 | 2.18 s |
| `regression_iteration_101.py` | PASS — 17/17 incl. fixtures | 1.49 s |
| `validate_website.py` | PASS — errors 0, warnings 0, pages 3,023, links 164,981 | 4.69 s |

Fixture/negative suite (`02_…md`): **25/25 PASS**, including builder
fail-closed runtime replicas.

## Astro build — deliberately skipped, with dependency evidence

The Step-4 change cannot affect Astro inputs: it changes only how the
builder *resolves* the release directory/ID, and the regenerated outputs
are proven byte-identical (142/142 hashes, above) to those the current
`Site/dist/` was built from at Iteration 105. Rebuilding Astro would
re-render identical inputs into an identical site (asset hashes are
content-derived); the website validator already re-verifies the built
output, derived-data hashes (142/142) and release integrity (§2b) green
against it. No dependency or toolchain change is involved.

## Release/manifest invariants

- `Data/Releases` diff vs HEAD: empty; manifest self-hash
  `57bbc773…` still equals meta/website-manifest records (§2b green).
- No manifest schema changed; `release_counts`’ new helper is additive
  (existing functions untouched in behaviour: `current_release_id`,
  `expected_page_counts`, `verify_release_manifest` unmodified).
- Freeze verification green — builder edits do not touch any
  freeze-pinned file (the builder itself is not in
  `script_checksums`; its `builder_io` dependency is unchanged).
