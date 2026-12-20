# 04 — Diff and Scope Audit

## 1. Exact diffs of this iteration

`Scripts/validate_website.py` (on top of the preserved I101 modification; vs HEAD the file also contains I101, shown here only for the I112 hunk):

```diff
 print("errors",len(errors),"warnings",len(warnings),"pages",len(pages),"links",checked)
 for e in errors[:20]: print(" ERR",e)
 for w in warnings[:10]: print(" WARN",w)
+# Iteration 112 (F-111-01): propagate the verdict to callers/CI -- any
+# validation error must exit non-zero (this script formerly always
+# exited 0, so a FAIL report could not fail the CI gate).
+raise SystemExit(1 if errors else 0)
```

`.github/workflows/pages.yml` (vs HEAD: I104's +10 regression steps preserved, plus I112's +2):

```diff
       - name: Validate built site
         run: python Scripts/validate_website.py
+      - name: Validate discovery relationships
+        run: python Scripts/validate_discovery_relationships.py
       - name: Run regression suite (current release)
```

`Scripts/regression_iteration_101.py` (untracked file; no Git diff — content change): added `make_website_fixture()` helper and two checks (`I112 fixture: clean website root exits 0…`, `I112 fixture: validation failure exits 1…`) inside the existing temp-fixture `try` block; suite grows 17 → 19 checks. No existing check was altered.

Plus this report folder (`Reports/ITERATION_112_RELEASE_READINESS_FIXES/`, 5 files). Nothing else.

## 2. Scope compliance

- No Search/Compare/Discovery-sharding/frontend change; no dependency change (`package.json`/lockfile untouched); no scientific content, Release 1.12 manifest, transfer payload, or generated-data change; freeze-pinned historical validators untouched; internal repository not inspected or modified; no `.env`/credential file opened.
- No staging, commit, push, deploy, or Git-history operation was performed. `HEAD` remains `3eeaf505239147dfa9aa3a8c3e54b369a61c734e` on `main`; the two tracked edits sit in the working tree alongside the preserved 28 modifications (the edited files were already among the 28, so the tracked-modified count is unchanged).

## 3. Preservation proof

SHA-256 hashes of all 416 pre-existing status paths (28 tracked-modified + 388 untracked, including the 7 I111 audit reports) were recorded before editing and re-verified after all work:

- **Exactly 3 content changes** — the three authorized files in §1. The other 413 files are hash-identical.
- Status-line delta vs the pre-iteration snapshot is exactly the 5 new I112 report files (416 → 421 lines); tracked-modified set identical (28 files); no file added, deleted, renamed, or staged anywhere else.
- Replica-side experiments (builder/build/battery/tamper tests) ran under the temp directory; the tampered replica discovery index was restored from the working tree and re-verified PASS. The working tree's `Site/dist` was not rebuilt by this iteration.

## 4. Owner staging checklist (for the subsequent owner-controlled publication step)

Stage/commit, in one coherent change set: the 28 tracked modifications (incl. the two I112-edited files) **plus** the critical untracked sources — `Scripts/_hashing.py`, `Scripts/release_counts.py`, `Scripts/regression_iteration_99.py`, `Scripts/regression_iteration_101.py` (now carrying the I112 fixture checks), `Site/src/scripts/search.ts`, `Site/src/scripts/compare.ts` — **plus** the 13 generated `Site/public/discovery-edges/*.json` shards and `Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md`. Decide explicitly (per I111 §5): `Scripts/transfer_educational_layer_1_1.py` and the historical `Reports/` backlog including I111 (7 files) and I112 (5 files) reports — commit as documentation or leave untracked, but do not delete. After pushing `main`, observe the first hosted CI run: both validators now fail the job on error by design, and the deployment should serve Release 1.12 (verify via the site footer, then refresh the README deployment note).

## 5. Verdict restated

**PASS** — both P1 findings are resolved with minimal diffs, persistent regression coverage for the exit semantics, a structurally verified CI integration, a fully green battery, and hash-level proof that nothing else changed. The repository is ready for owner-controlled staging and publication per §4.
