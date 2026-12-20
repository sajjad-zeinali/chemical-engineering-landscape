# 04 — Build pipeline and dependencies

## 1. Pipeline as measured

Timed re-runs on this machine (Python 3.11.15), read-only commands only.
Builder and Astro build were **not** re-run (read-only audit); their
wall times are UNKNOWN here (prior phase timings exist in the untracked
I80/I85 evidence folders and are not quoted as current measurements).

| Stage | Command | Measured | Notes |
|---|---|---:|---|
| Freeze governance | `verify_freeze_checksums.py` | 0.20 s | 92 verified + 17 amended; also run *inside* `validate_website` |
| Discovery graph | `validate_discovery_relationships.py` | 0.32 s | 2,997 nodes / 15,127 edges |
| Transfer gate (1.12) | `transfer_release_1_12.py --verify-only` | 0.49 s | hashes 133 source + 125 public files |
| Tier-3 glosses (standalone) | `validate_tier3_glosses.py` | 0.69 s | includes canonical term-gloss subprocess |
| Regression-99 | `regression_iteration_99.py` | 0.38 s | reads generated data + existing `dist/` |
| Website validation | `validate_website.py` | **4.63 s** | dominant stage; see §2 |
| Builder | `build_website_data.py` | UNKNOWN (not re-run) | checksum-gates 125 files, writes 76 generated files |
| Astro build | `npm run build` (Site) | UNKNOWN (not re-run) | 3,022 pages per I99/I101 reports |

Total measured validation ≈ 7 s excluding builder/Astro. There is no
performance problem in the validation pipeline at current scale;
optimisation value lies in *coverage in CI* (C-01) and *shipped payload*
(C-06), not in shaving the 4.63 s.

## 2. Where `validate_website.py` spends its time (static analysis)

The 4.63 s is dominated by (a) the §4 link pass — every one of 3,023
HTML files opened, 164,981 hrefs regex-matched and set-resolved
(§4 still streams uncached by I101 design; the §7/§8 sampled-page cache
is correctly scoped); (b) §5/§5b re-reading sitemap/robots/home and all
search shards; (c) subprocesses for freeze verification, the canonical
gloss validator, and tier-3 (its own canonical run already suppressed
by I101-F05). No redundant full-rehash remains: §2 hashes 142 derived
files once via the shared helper, §2b hashes 125 release files once.
**No caching change is recommended** — a persistent cache would
reintroduce exactly the staleness class I101-F05/F06 closed, for a
~5 s saving. Deterministic output and all integrity checks are
preserved by leaving this stage alone.

### Subprocess chain (verified by inspection)

`validate_website` → `verify_freeze_checksums` (§1), ·
`validate_term_glosses` (once), · `validate_tier3_glosses
--skip-term-gloss`. Standalone tier-3 → `validate_term_glosses` unless
skipped. Educational transfers → `validate_educational_layer`.
Builder → no subprocesses (in-process modules; `normalize_claim_markers`
is a manual predecessor step referenced in a builder comment, not
invoked). CI (`.github/workflows/pages.yml`) runs builder → `npm ci` →
Astro build → `validate_website` → Pages upload, and nothing else.

## 3. Findings

### C-01 (P1) — Regression battery is not gated in CI

The workflow comments say it is “INERT until the owner pushes … and
enables Pages”, and on push it would build and validate but never run
`regression_current/15/96/99/101` (106 checks, ≈2 s total by analogy
with the measured 0.38 s regression-99). A green CI build could
therefore ship a regression that only a manual local run catches —
I102’s battery was entirely manual. **Recommendation (next phase,
owner approval required because it edits CI):** add the five regression
invocations after `validate_website` in `pages.yml` (they need the
built `dist/`, which CI already produces), keeping the job fail-closed.
Benefit: material reliability for near-zero cost. Risk: low (additive
steps; regressions are read-only against `dist/` + generated data).
Effort: <1 h + one CI run to prove. Automatable: steps are mechanical,
approval: **explicit** (CI/workflow change + owner’s Pages enablement).

### C-06 (P2) — Shipped JSON payload concentration

Measured `Site/public` (all builder-generated, copied verbatim into
`dist/`): 45 files / 12,670,726 B. Largest: `discovery-index.json`
2,472,313 B (fetched whole by `/explore/`), compare-index shards
(question 1,385,366 + subfield 1,349,148 + topic 976,237 + field
522,110 + method 173,934 B ≈ 4.42 MB, fetched by `/compare/`), then
search-index shards (claim 732,071 B largest of 15) and downloads.
By contrast shipped JS is negligible (6 files ≈70 KB; largest 26,516 B)
and CSS is one 55,055 B file.

This is **not** dead weight — every shard is consumed — but first-load
cost on `/explore/` and `/compare/` is dominated by multi-MB JSON
parsing on the client. Candidate redesign (separate iteration, not a
cleanup tweak): split `discovery-index.json` by node type or shard by
field domain (explore already navigates per-field), and/or defer
compare-index shardisation per entity type. Expected benefit: faster
interactive-page TTI on slow connections; magnitude **UNKNOWN** without
browser measurement (no analytics/perf data exists in-repo). Risk:
medium-high (builder output format change; byte-identical gate does
not apply — needs new regression assertions for shard completeness +
explore/compare live checks). Effort: 1–3 days. Automatable: no.
Approval: explicit, with its own iteration scope.

### C-07 (P2) — Inline client scripts in the largest templates

Measured inline `<script>` bodies in source templates: compare
43,199 B (826-line template), search 37,687 B (697 lines), evidence
12,580 B, explore 12,832 B, questions 3,441 B. The repo already has the
better pattern — extracted modules in `Site/src/scripts/`
(`filter-ui.ts` 98 lines, `shortlist.ts` 208, `term-gloss.ts` 53) —
used by layout/components but not by the four interactive pages.
Extracting compare/search scripts to `src/scripts/*.ts` (imported via
Astro `<script>` with `src`) would make them type-checkable by
`astro check`, unit-testable, and diff-reviewable separately from
markup. Shipped bytes would barely change (Astro already extracts
chunks; dist inline-script residue is only 250–1,224 B per top page).
Benefit: maintainability/testability, not weight. Risk: medium
(event-wiring regressions invisible to static validators; needs live
keyboard/mouse checks like I99’s). Effort: 2–5 h per page.
Automatable: no. Approval: phase scope.

### C-09 (P3) — Dependencies

- Direct (4): `astro ^5.0.0` (framework — used everywhere),
  `rehype-katex ^7.0.1` + `remark-math ^6.0.0` (wired in
  `astro.config.mjs`), `katex ^0.16.11` (**no import found** in
  `Site/src` or config; present transitively via `rehype-katex`).
- Dev (2): `@astrojs/check ^0.9.12`, `typescript ^5.9.3` — used only by
  the `astro check` script; legitimate dev tooling, zero shipped cost.
- Lockfile (v3): 460 `packages` entries — overwhelmingly Astro’s
  transitive tree. No duplicate-framework or overlapping-library signal
  was found (single markdown pipeline, single KaTeX path).
- **Outdated-dependency judgement is UNKNOWN:** no registry query was
  performed and `node_modules` is absent locally, so version freshness
  cannot be assessed read-only. Range strings (`^5.0.0` etc.) are
  conventional. Do not churn the lockfile without a dedicated,
  build-verified upgrade iteration.
- Removal candidate: drop direct `katex` **only after** `npm ci` +
  production build + KaTeX-render spot-check (math-heavy field pages)
  in the implementation phase. Expected benefit: one fewer direct pin
  (lockfile still contains KaTeX transitively; shipped output
  unchanged). Risk: low-medium (version drift of the transitive copy).
  Effort: <1 h + build. Approval: phase scope.

### C-10 (P3) — Local operational artifacts (not repository content)

`.playwright-mcp/` (1,359 files, 55,719,775 B) and
`Scripts/__pycache__/` are git-ignored local artifacts with zero
repository effect. A workstation tidy (delete when convenient, outside
any iteration) reclaims ≈56 MB locally. They must simply never be
staged; `.gitignore` already ensures this (verified: neither appears
in `git status`).

## 4. Error propagation / failure visibility — assessment

The pipeline fails closed and loudly by design (builder checksum gate
aborts before writing; validators surface problem lines verbatim;
transfer scripts `SystemExit` on first mismatch; §8/§2b/§3 convert
exceptions into validation errors rather than crashing silently).
Two visibility gaps, both P3: (a) `validate_website` imports
`_hashing`/`release_counts` at module top (lines 8–9), so a missing
helper crashes with a traceback instead of a validation-error entry —
acceptable fail-closed behaviour, but the report would not be written;
(b) CI currently hides regression failures entirely (C-01). No change
to validation *semantics* is recommended anywhere in this report.
