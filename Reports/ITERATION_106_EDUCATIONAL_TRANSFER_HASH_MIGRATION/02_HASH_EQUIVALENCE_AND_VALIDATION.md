# 02 — Hash equivalence and validation

## 1. Equivalence harness (old body vs shared helper vs migrated module)

The verbatim pre-migration body (captured above) was executed side-by-side
with `_hashing.sha256_file` and the migrated module’s `sha256` alias
(identity check: `mig.sha256 is sha256_file` → True). All cases PASS —
identical hex digests:

| Case | Size | Result |
|---|---:|---|
| Public educational package (`educational-layer-1.2.json`) | 126,671 B | PASS (`92e805e5…`) |
| Educational transfer manifest | 15,381 B | PASS |
| `_hashing.py` itself | 717 B | PASS (`ee6ff28c…`) |
| Empty file | 0 B | PASS (`e3b0c442…`) |
| Small text | 6 B | PASS |
| Unicode UTF-8 text | 650 B | PASS |
| Exactly 1 MiB binary | 1,048,576 B | PASS |
| 1 MiB + 12,345 B binary | 1,060,921 B | PASS |
| All-byte-values binary ×5000 | 1,280,000 B | PASS |
| Missing file | — | PASS — `FileNotFoundError` from old, shared and migrated alike |

## 2. Focused transfer verification (roadmap gate)

The script defines **no `--verify-only` flag**: `main()` runs a read-only
Phase-1 gate (lines 344–361) and then writes the transfer. Running it
bare would rewrite guides/package/manifests, so the gate was exercised
exactly as written but read-only, by importing the migrated module and
executing its Phase-1 checks with the migrated `sha256`:

| Gate check (exact `main()` logic) | Result |
|---|---|
| Layer-1.2 manifest (`F_release_manifest.json`) entries verified (hash + bytes) | PASS — all entries (`bad=[]`) |
| Source pin `c5c9971915…` for `educational_layer_1_2.json` | PASS |
| Predecessor pin `0dd0380891…` for 1.1 file | PASS |
| Public package pin `92e805e575…` (= transfer-1.12 `EXPECTED_EDU_SHA`, roadmap gate) | PASS — unchanged |

`python Scripts/validate_educational_layer.py` (the roadmap’s named
focused test): **PASS — `errors: 0`, `VERDICT: PASS`**, exit 0. It
re-checks the public package schema/counts, all guide bodies, the
transfer-manifest hashes and the rendered HTML educational sections
against the rebuilt `dist/`. Tracked-diff count after these runs:
still exactly the intended 23 files (no side-effect writes).

## 3. Full battery (post-migration)

| Command | Result | Time |
|---|---|---:|
| `verify_freeze_checksums.py` | PASS — verified 92, amended 17, problems 0 | 0.33 s |
| `transfer_release_1_12.py --verify-only` | PASS — source 133, public 125, exclusions absent (incl. edu-package pin `92e805e5…`) | 0.85 s |
| `validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, errors 0, warnings 0 | 0.87 s |
| `regression_iteration_15.py` | PASS — all current-release checks | 0.52 s |
| `regression_iteration_96.py` | PASS — 13/13 | 0.29 s |
| `regression_iteration_99.py` | PASS — 24/24 | 0.44 s |
| `regression_current.py` | PASS — 27/27 | 3.21 s |
| `regression_iteration_101.py` | PASS — 17/17 incl. negative fixtures | 1.88 s |
| `validate_website.py` | PASS — errors 0, warnings 0, pages 3,023, links 164,981 | 5.12 s |

## 4. Astro build — deliberately not re-run, with reason

The changed file is an offline, manually invoked transfer tool. It is
not imported by `build_website_data.py`, by any Astro page/plugin, or by
CI’s build steps (only mentioned in a docstring of the 1.11 transfer
script); its hashing reaches only transfer-time manifest recording, not
site generation. Generated site outputs are therefore provably
unaffected — and empirically unchanged: the tracked diff contains no
`Site/src/data/**`, `Site/src/content/**` or `Site/public/**` change
beyond the preserved 22, and `validate_website` (which re-verifies all
142 derived-data hashes and Release-1.12 §2b integrity on the existing
I105-built `dist/`) is green. Re-running Astro would prove nothing new
about this change.
