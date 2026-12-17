# 11 — Manifest Integrity Report (Stage H)

**Correction:** `PC-0015` (`CATEGORY_B_IMPORTANT`)
**Defect in 1.1:** `RELEASE_MANIFEST.json` declared `bytes: 43729`, `sha256: 0c648b8e…` for itself while the final file was 44,037 B / `4fe3c747…`. Cause: the Stage 5.1 `_validate_release.py` computes the file list (line 122) and then **rewrites** the manifest with a fresh `validation` object (line 130), so the self-entry is computed from pre-rewrite bytes. A manifest that contains its own checksum can never be verified after the checksum is written into it.

---

## 1. Deterministic policy implemented

- All content files are written and finalized first.
- `_h_manifest.py` then hashes **every final file except** `RELEASE_MANIFEST.json` and `MANIFEST_SELF_SHA256.txt`, and writes `RELEASE_MANIFEST.json` **last**.
- `checksum_policy` in the manifest records: `self_inclusion: false`, the exact policy text, `external_self_checksum: MANIFEST_SELF_SHA256.txt`, and `hashed_after_final_writes: true`.
- The manifest's own SHA-256 is written to `MANIFEST_SELF_SHA256.txt` **after** the manifest; that file is also excluded from `files[]` because it is written later.
- No circular self-hash. The manifest's `file_count` equals the number of listed files.

## 2. Results on `CONTENT-RELEASE-1.2`

| Check | Result |
|---|---|
| Files listed in manifest | 133 |
| Listed checksums verified | **133/133 PASS** |
| Listed byte sizes verified | 133/133 PASS |
| Manifest listed in its own `files[]` | No |
| `MANIFEST_SELF_SHA256.txt` listed in `files[]` | No |
| External self-checksum matches actual manifest | **PASS** (`9403b104ba02be37147f674ed20c71ff1ab08fdcc70887d5aabdfaa701a38e84`) |
| `_test_manifest.py` on `CONTENT-RELEASE-1.1` (negative control) | FAIL — self-listed and stale checksum |
| `_test_manifest.py` on `CONTENT-RELEASE-1.2` | **PASS** |

## 3. Validator compatibility

`_test_manifest.py` is the release-aware validator for this policy. The older `_validate_release.py` was not modified in production; a patched copy used during Stage J is instructed to skip the manifest and external self-checksum file when enumerating `files[]` and to verify `MANIFEST_SELF_SHA256.txt` separately. This keeps historical validation reports intact while making the new policy verifiable.

## 4. Regression test

`_test_manifest.py <release_dir>` fails if the manifest lists itself or the external checksum file, if any listed checksum/size differs, if `file_count` is inconsistent, or if the external self-checksum does not match the manifest. It passes only for the new deterministic policy.

**Evidence:** `_h_manifest.py`, `_test_manifest.py`, `CONTENT-RELEASE-1.2/RELEASE_MANIFEST.json`, `CONTENT-RELEASE-1.2/MANIFEST_SELF_SHA256.txt`.
