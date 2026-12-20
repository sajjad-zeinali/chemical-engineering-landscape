# Scratch Test Results — transfer_release_1_12.py

Harness: copies of the internal 1.12 tree under a temp scratch root; script pointed at
scratch via `INTERNAL_ROOT`/`PUBLIC_ROOT`. Real public destination untouched during tests.
Machine-readable: `scratch_test_results.csv`.

| Test | Manipulation | Exit | Result |
|---|---|---:|---|
| T1 success | pristine copy | 0 | `OK copied=125 excluded=8` — 127 files on disk (125 + manifest + self-checksum); excluded files absent ✓ |
| T2 manifest mismatch | byte appended to scratch manifest | 1 | FAIL CLOSED (pin mismatch); destination never created ✓ |
| T3 source hash mismatch | byte appended to `registry/sources.json` copy | 1 | FAIL CLOSED (source hash mismatch); no writes ✓ |
| T4 missing source | `registry/claims.jsonl` deleted from copy | 1 | FAIL CLOSED (hash mismatch on missing file); no writes ✓ |
| T5 unexpected file | extra `EXTRA.txt` in source release dir | 1 | FAIL CLOSED (source file-set mismatch); no writes ✓ |

Internal-only exclusion verified in T1 destination (8 excluded names absent). Postflight
hash verification is intrinsic to T1 success + the official run's postflight. All scratch
trees remain under the temp scratch area only; nothing was written to either repository
during testing.
