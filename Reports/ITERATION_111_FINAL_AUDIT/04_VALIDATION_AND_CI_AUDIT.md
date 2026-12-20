# 04 — Validation and CI Audit

## 1. Execution method (why the replica)

`validate_website.py` rewrites `Reports/WEBSITE_VALIDATION_REPORT.md` by design, the builder rewrites generated data, and `npm run build` rewrites `Site/dist`. To keep this audit strictly read-only on the working tree, the entire battery was executed in an isolated copy of the repository (including `node_modules` and `dist`) under the temp directory, plus a localhost-served replica `dist` for browser checks. Results below are therefore genuine executions of the current code and data — independent of prior iterations' logs — with zero writes to the working tree (409/409 pre-existing file hashes unchanged, §6 of `01_…md`).

## 2. Executed checks — exact results

| Check | Executed | Result | Exit |
|---|---|---|---:|
| Builder regeneration (`build_website_data.py`) | replica | PASS — "release files verified: 125 … nodes 2997, edges 15127, skipped 0"; **155/155 generated files byte-identical** before/after | 0 |
| Production build (`npm run build`, Astro) | replica | PASS — 3,022 pages built in 51.70 s | 0 |
| `verify_freeze_checksums.py` | replica (+ read-only in-tree) | PASS — verified 92, amended 17, problems 0 | 0 |
| `validate_discovery_relationships.py` | replica | PASS — nodes 2997, edges 15127, errors 0, warnings 0 (incl. shard duplicate/type/total asserts) | 0 |
| `validate_website.py` | replica | PASS — errors 0, warnings 0, pages 3023, links 164981; regenerated report **hash-identical** to the tree's `WEBSITE_VALIDATION_REPORT.md` (`9A5CD98D…`) | 0 (see §4!) |
| `regression_current.py` | replica | PASS — 27 checks, 27 passed | 0 |
| `regression_iteration_15.py` | replica | PASS — 26 checks (canonical recomputation guard) | 0 |
| `regression_iteration_96.py` | replica | PASS — 13 checks | 0 |
| `regression_iteration_99.py` | replica | PASS — 24 checks | 0 |
| `regression_iteration_101.py` | replica | PASS — 17 checks, including live negative fixtures (tampered script detected, invalid canonical-data amendment rejected, wrong recorded SHA detected) executed in temp dirs and cleaned up | 0 |
| `validate_tier3_glosses.py` (standalone, canonical re-run inside) | replica | PASS — 6 approved scoped, 4 rejected unpublished | 0 |
| `validate_term_glosses.py` | replica | PASS — 80 approved glosses intact | 0 |
| `validate_educational_layer.py` | replica | PASS — errors 0 | 0 |
| Release manifest re-verification (`release_counts`, public-side) | in-tree read-only | 0 problems (125 entries) | — |
| `tsc --noEmit -p tsconfig.json` | replica | no diagnostics | 0 |
| `astro check` | replica | **FAIL (pre-existing toolchain crash)** — `@astrojs/language-server` `convertToTsx is not a function` on untouched `Badge.astro` | 1 |
| Browser: Explore deep link `?path=FLD-EN-01` | replica dist via localhost | PASS — exactly 2 discovery requests (main + `field.json` shard), correct trail/groups, 0 console errors (desktop + 390×844 mobile, no overflow) | — |
| Browser: Explore shard-404 failure path | replica (shard temporarily removed, fresh browser context) | PASS — graceful "Relationship index unavailable" panel, no crash; shard restored | — |
| Browser: Search `?q=hydrogen&type=field` | replica | PASS — manifest + field shard only; "4 results", 4 cards; index count 3019 | — |
| Browser: Search `?q=hydrogen` (unfiltered) | replica | PASS — manifest + all 15 shards; "60 shown of 185", 60 cards | — |
| Browser: Compare `?ids=FLD-EN-01,FLD-EN-02` | replica | PASS — manifest + field shard only; two correct columns | — |

Not executed, with reasons: transfer `--verify-only` scripts (they read the internal repository, which this brief excludes — public-side substitute in `03_…md` §1); `validate_navigation_integrity.py` / phase validators (not in the I99+ gate chain; phase validators are freeze-pinned historical tools that also lack exit codes — converting them is out of scope); live-site checks (nothing new is deployed yet).

Independence notes: replica runs share the machine/toolchain with prior iterations but re-execute everything from the current tree; numbers that match prior reports (e.g. Search "60 shown of 185", Compare shard choice) were re-derived, not copied. The two genuine discrepancies found by re-execution are `astro check` (still broken, now attributed to the language server rather than left as an I109 qualification) and the `validate_website` exit code (§4).

## 3. CI workflow audit (`.github/workflows/pages.yml`, as modified by I104)

Order is correct: checkout → setup-python → **builder** (checksum-gated regeneration; shards/manifests recreated even if not committed) → setup-node 24 → `npm ci` (exact lockfile) → **Astro build** → `validate_website` → regressions current/15/96/99/101 → upload Pages artifact → deploy (needs: build). Regressions correctly run *after* the build they inspect. Trigger: push to `main` + manual dispatch; inert until the owner pushes/enables Pages.

Coverage gaps (in priority order):

1. **`validate_website` cannot fail the job** (§4) — this nullifies the gate value of its §1 freeze delegation, §2 derived-manifest checks, §2b release re-verification, and §3 route counts *in CI*, because no downstream step re-checks those against the real tree (regression_101 tests that logic on synthetic fixtures only).
2. **`validate_discovery_relationships.py` is not in CI** — the only duplicate-source/type-mismatch/edge-total shard asserts run locally only. Builder construction makes failure unlikely, and regression_96/99 would catch a *missing* shard file (exception → non-zero), but a mispartitioned shard would deploy green. One-line CI step fixes this (recommendation R-2 in `06_…md`).
3. `validate_educational_layer.py`, `validate_term_glosses.py` standalone, and `tsc` are not CI steps (term-gloss + tier-3 *are* exercised indirectly via `validate_website` subprocesses; educational-layer content is partially covered by regression_15). Acceptable; educational-layer step is a reasonable optional add.
4. `astro check` absent from CI — currently impossible anyway (crashes); revisit only if the language-server incompatibility is resolved upstream.

Negative-path coverage overall is good where it exists: regression_101's live fixtures (clean/tampered freeze root, invalid amendment shapes, wrong recorded SHA, missing self-hash file *when the fixture includes one*), discovery-validator shard asserts, and the browser 404 panel. The missing negative test is the most important one: **nothing tests that `validate_website` signals failure** — because it doesn't.

## 4. The exit-code flaw (F-111-01, P1)

`Scripts/validate_website.py` (335 lines) ends by writing the report and printing `errors N warnings M …`. It contains **no** `sys.exit`, `SystemExit`, or `raise` on errors — grep-verified. Its sibling validators (`validate_discovery_relationships`, `validate_tier3_glosses`, `validate_term_glosses`, `verify_freeze_checksums`, all regressions) exit 1 on failure. Consequences in CI: the "Validate built site" step succeeds regardless; execution proceeds to regressions (which exit properly and catch *some* classes) and then to artifact upload/deploy. A freeze-governance break, §2b release-tamper detection, or route-count regression introduced by a future change would be reported in `WEBSITE_VALIDATION_REPORT.md` but would **deploy anyway**. (Note the report file itself is not uploaded — Pages serves `Site/dist` only — so the failure would be invisible in the deployed artifact.)

This flaw is pre-existing at HEAD, was recorded at I108 (`01_…md` §5 there), and was not in I109/I110 scope. It does not indict the *current* artifact — the validator genuinely reports 0 errors on this tree, independently reproduced above — but it must be fixed before CI can be trusted as a release gate. Fix shape (for the follow-up iteration, not done here): `raise SystemExit(1 if errors else 0)` after the report write, plus a replica negative test (break a copy of dist/data in temp, assert exit 1 and FAIL verdict). `validate_website.py` is not freeze-pinned (not in `script_checksums`), so the fix needs no freeze amendment. The historical `validate_phase1/2/3.py` share the no-exit pattern but are freeze-pinned and not in CI — leave them.

## 5. Regression-suite accounting

CI-enforced today (all exit-coded): current (27) + I15 (26) + I96 (13) + I99 (24) + I101 (17) = **107 checks**, plus `validate_website`'s internal sections (freeze delegation, 155-file derived manifest, §2b release re-verification, route counts, 164,981-link pass, gloss/tier-3 subprocesses). Local-only but green in replica: discovery validator, educational layer, standalone tier-3/term-gloss. The battery is fast (builder + validators complete in well under a minute locally; build dominates at ~52 s) — there is no performance excuse for the two CI additions recommended.

## 6. What "PASS" does and does not mean here

All green results above establish: internal consistency, checksum/manifest integrity, route/link completeness, and browser behaviour parity on the replica. They do **not** establish that the first GitHub-hosted run will pass (different OS/toolchain provisioning; `npm ci` from lockfile untested on ubuntu for this tree), nor anything about scientific validity (`03_…md` §6). The first-CI-run observation is therefore an explicit release step, not a formality.
