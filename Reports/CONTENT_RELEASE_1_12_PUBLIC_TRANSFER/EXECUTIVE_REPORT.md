# CONTENT-RELEASE-1.12 — Controlled Public Transfer: Executive Report

**Result: TRANSFER + LOCAL INTEGRATION COMPLETE.** Internal 1.12 transferred fail-closed into the public repo, builder switched, site rebuilt, all validators pass. **Nothing committed, pushed, deployed, or published** (owner authorization for those steps was not granted in this task).

## Key facts
- Source (internal): `CONTENT-RELEASE-1.12`, manifest SHA-256 `409fd521…c9a6`, 133 files verified pre-transfer.
- Transferred: **125 files** → `Data/Releases/CONTENT-RELEASE-1.12/`; 8 internal-only excluded (same contract as 1.11). Public manifest SHA: `57bbc773748b9738f25ec9d51573b9c176d9c8597467b0367b6ef25cece43369`.
- Transfer record: `Data/Transfer/CONTENT-RELEASE-1.12_MANIFEST.json`.
- Builder: `Scripts/build_website_data.py` pointer switched 1.11→1.12 (10 string replacements); builder verified 125 release files and rebuilt site data (3,019 search entries).
- Site build: **3,022 pages** built; `validate_website`: **0 errors** (3,023 pages / 164,981 links checked).
- Validators: educational-layer **PASS 0 errors** · term-gloss **PASS** (80 glosses after documented fingerprint/expected-set regeneration for MTH-061…066 + TEC-002) · regression I15 **ALL PASS** (3 expectations rebased to 1.12 arithmetic with recorded justification) · regression I96 **ALL PASS** · navigation integrity **PASS** (164,944 links, 0 broken).
- Browser spot-checks (local dist): SUT-016 (0 linked pubs, 0 Primary — R-01 rendered), SUT-010 (0 Primary, 3 links — R-02 rendered), TEC-002 (harmonised definition + caveat), MTH-061 (new method page), TRD-0009 (narrowed maturity + Unsupported badge), TRD-0010 (established research), EM-02, MTH-057 (SEC/GPC), Search — all render correctly.

## Defects fixed during integration (transfer-caused only)
1. Term-gloss expected set/fingerprint — documented regeneration procedure applied (MTH-061…066 added; TEC-002 wording changed).
2. Regression-15 expectations (zero-method fields 1→0 via R-23; methods 60→66; PRIMARY 149→147 / single-hit 107→106 via R-01/R-02) — rebased with arithmetic verified against 1.12 records.
3. README/CHANGELOG counts + deployment note synced to 1.12 (R-39 public part).
No canonical scientific content was altered in the public repo; no validator was bypassed.

## Preservation confirmations
Internal 1.11 (`7c19042e…`) and 1.12 (`409fd521…`) both re-verified after transfer (`--verify-only` PASS); internal repo untouched (HEAD `38a1653…` before/after). Public 1.11 directory untouched. Pre-existing untracked work preserved. No secrets transferred (8-file exclusion enforced; postflight exact-set check).

## Remaining (owner-gated)
Commit/push/deploy/publication — explicitly not performed. Deferred scientific items (16) carry into the deployed 1.12 exactly as documented in the internal preparation report.
