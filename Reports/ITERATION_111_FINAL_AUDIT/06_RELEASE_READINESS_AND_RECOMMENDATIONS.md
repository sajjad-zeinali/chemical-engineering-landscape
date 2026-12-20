# 06 — Release Readiness and Recommendations

## 1. Readiness determination

Against the published Release 1.12 baseline (HEAD `3eeaf50`, live site serving a 1.11 build per the README deployment note):

- **Coherence:** all 28 tracked modifications + 21 non-report untracked files form one consistent change set; builder, validators, CI, and client code agree on contracts (release resolution, shard formats, manifest membership). No contradictions or duplicate active implementations were found.
- **Confidence from build/tests:** sufficient for the *artifact* — builder byte-identical regeneration, production build green, 107 regression checks + website validator (164,981 links) + freeze/discovery/gloss/educational validators green in an isolated replica, browser parity and failure-path verified at desktop and mobile widths.
- **P0 issues:** none. **P1 issues:** two, both gating the *process* rather than the current output — the `validate_website` exit-code flaw (F-111-01) and untracked-critical-source staging (F-111-02). Neither requires redesign; both must be closed before the push that publishes.
- **Local output ready for a release candidate:** yes, conditional on §2.1 below. No new content release is needed — Release 1.12 content is unchanged; this release publishes the accumulated website/validator/CI implementation work on top of it.

## 2. Prioritized decision list

### 2.1 Must fix before release (separate small iteration, then publish)

| # | Action | Why |
|---|---|---|
| M-1 | Make `Scripts/validate_website.py` exit non-zero when `errors` is non-empty (after writing the report); add a temp-copy negative test proving exit 1 + FAIL verdict on an injected defect, and exit 0 on the clean tree | Without it, CI cannot enforce freeze/derived/release/route validation and would deploy a failed validation (F-111-01). `validate_website.py` is not freeze-pinned, so no amendment is needed. |
| M-2 | Stage and commit the critical untracked set: `Scripts/_hashing.py`, `Scripts/release_counts.py`, `Scripts/regression_iteration_99.py`, `Scripts/regression_iteration_101.py`, `Site/src/scripts/search.ts`, `Site/src/scripts/compare.ts`, `Site/public/discovery-edges/*.json` (13), `Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md`, together with the 28 tracked modifications | CI imports/executes all of them; a tracked-only commit fails the build (F-111-02). Decide explicitly in the same staging act: `Scripts/transfer_educational_layer_1_1.py` (historical tool — commit or archive-record) and the 360-file historical `Reports/` backlog (commit as docs or leave; do not delete). |
| M-3 | After pushing `main`, observe the first GitHub Actions run end-to-end (ubuntu) and confirm the Pages deployment serves Release 1.12 (footer check per README); only then update the README deployment note | The workflow has never run on this tree (I104 qualification, still open). Local replica of every CI command is green, but the hosted run is the release gate that counts. |

### 2.2 Should fix (fold into the M-1 iteration; each is minutes)

| # | Action | Justification |
|---|---|---|
| S-1 | Add a CI step `python Scripts/validate_discovery_relationships.py` after website validation | Only shard-completeness assert (duplicate source / wrong-type shard / edge-total); currently local-only while CI is where shards are regenerated (F-111-03). |
| S-2 | Parallelise `ensurePathEdges` (`Promise.all` over types) | Deep links serialise up to path-length shard fetches; trivial latency win, zero behaviour change. |
| S-3 | Failure-cache consistency: evict `ensureDiscovery`'s cached promise and Search `shardPromises`/manifest promises on failure (mirror the Explore-shard pattern) | Transient network failure currently poisons Explore-start/Search-type for the session; reload-only recovery is poor failure handling (F-111-04). |

### 2.3 Can safely defer (P2/P3, disclose at release)

- `MANIFEST_SELF_SHA256.txt` optional-if-present hardening in builder gate + §2b (F-111-07; mitigated by recorded-SHA cross-checks).
- Explore step double-click re-check after `await` (F-111-05); Search filtered-mode domain-boost/`byId` degradation (F-111-06) — both pre-existing-graceful; fix opportunistically when those files are next touched for other reasons.
- Regression shard-merge duplication (have regressions reuse the discovery validator's merge/asserts) — maintainability only.
- `Scripts/` import-convention fragility (documented; works for all sanctioned invocations).
- `DATA_AND_WEBSITE_ARCHITECTURE.md` refresh (stale `build_search_index.py` references); `astro check` toolchain crash (upstream language-server issue; `tsc` + build cover the risk meanwhile).
- Deferred-by-design content governances: canonical PUB-0166 publink cleanup, PS cross-reference census, internal `PROJECT_STATUS.md` refresh, Release 1.11 divergence remediation beyond documentation.

### 2.4 Should not be pursued (permanently or until evidence changes)

- **Search payload redesign** (lite index, progressive partial results, domain sharding) — see `05_…md` §3. No dedicated feasibility study now; revisit only on the listed triggers.
- **Discovery node sharding** as a standalone project — potentially useful, not justified (§1 of `05_…md`).
- **Compare payload trimming**, deeper sharding anywhere (per-domain/per-field files).
- **Consolidating website §8 with regression_15**, migrating hash helpers inside historical regressions, or extracting the 15 `load()` variants (I108 decisions — re-affirmed).
- **Removing the direct `katex` dependency** — used via CSS `@import 'katex/dist/katex.min.css'`; removal breaks the build's CSS.
- **Deleting or "cleaning" historical untracked reports, freeze-pinned/archive scripts, or superseded release evidence** — governance record; the remedy for the backlog is an owner staging decision, not deletion.
- **A new optimization roadmap** — the I103 roadmap Steps 0–7 are fully executed and audited; remaining work is M-1/S-1 gate integrity plus optional P3 hardening.

### 2.5 Potential future improvements (separate approved scope required)

1. First-party, privacy-respecting usage measurement for Search/Explore entry latency — *only* if the owner wants an evidence base for any future payload work (this is what would change the §2.4 Search verdict).
2. Client hardening bundle (S-2/S-3 + F-111-05/F-111-06) as one small browser-tested iteration.
3. Discovery node sharding design — only with before/after browser measurements and a rollback criterion.
4. `astro check` restoration if/when the upstream language-server incompatibility is fixed; consider adding `tsc --noEmit` to CI in the meantime (one line, currently clean).

## 3. Verdict (exactly one)

# RELEASE_READY_WITH_QUALIFICATIONS

**Confidence and basis.** High confidence in the current tree's correctness and scientific-release integrity: independent replica execution of builder (byte-identical), production build, and the full validator/regression battery; independent recomputation of discovery graph, derived-data diffs, and script-extraction fidelity; browser verification of the three interactive surfaces including a failure path. Medium confidence regarding the first hosted CI run, which has never executed on this tree and is therefore an explicit release step (M-3), not an assumption.

**Recommended next action.** A single small release-fix iteration implementing M-1 + S-1 (+ optionally S-2/S-3), followed by owner staging/commit of the full set (M-2), push, and first-CI observation (M-3). That sequence publishes Release 1.12's accumulated implementation work with a gate that can actually fail.

**Optimization roadmap:** not justified. **Search dedicated feasibility/design study:** not justified at this time (triggers in `05_…md` §3.3). Stop here — no implementation was performed in Iteration 111, per its read-only brief.
