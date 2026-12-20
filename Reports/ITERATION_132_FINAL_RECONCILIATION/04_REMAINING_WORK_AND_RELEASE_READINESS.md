# 04 — Remaining Work and Release Readiness

## Consolidated approved-change inventory (I118–I131)

- **Code:** builder dead-output removal (I118), hashing consolidation + `sha256_bytes` (I119),
  fetch dedup/retry ×3 pages (I121), payload guard + npm prebuild (I123), navigation repair (I127).
- **Index:** 164 generated payloads untracked (kept locally, ignored); 3 transfer scripts → `Scripts/archive/`; 4 planning docs → `Reports/PLANNING_BASELINE_2026-12-12/` (all rename-detected).
- **CI:** +3 validator steps (question-relevance, educational, navigation-repaired); faculty-register deliberately manual.
- **Docs:** archive README entries, EduLayer README path, Architecture D1 path, README archive pointer, CONTRIBUTING validator guide, Methodology ×2 path repairs.
- **Deliberately unchanged:** builder architecture (I128 keep verdict), downloads/favicon tracking, release snapshots/manifests, frozen suites, historical references.

## Unresolved risks / limitations (none blocking)

1. **Fresh-clone build unverified literally** — needs the commit; mitigations proven (deterministic regeneration + guard + loud src/data failure). Residual risk: low.
2. **First CI run with new steps unverified** — needs push; validators proven locally on identical dist/inputs. Residual risk: low (path/env conventions identical to existing steps).
3. **Faculty-register F05 drift** — known, documented, manual-only by design; not a release gate.
4. **`astro check` toolchain crash** — pre-existing (I118), unrelated; strict `tsc` + production build cover touched modules.
5. **Manifest date field** — cross-day rebuilds differ in that one field (known, documented I122/I123).

## Precise documentation-finalization list (next iteration; not done here)

1. `README.md:158-163` — rewrite stale deployment note ("not yet published… live serves 1.11" → live serves CONTENT-RELEASE-1.12 since `b644fbf`, verified I116).
2. `README.md:254` — root-table row still says "…architecture, and decisions documents" at root; adjust wording to reflect the planning archive (one line).
3. Optional: one-line index note inside `Reports/PLANNING_BASELINE_2026-12-12/` (currently bare folder of 4 docs) — only if owner wants discoverability beyond the README pointer.
4. Nothing else: CONTRIBUTING guide (I127), archive READMEs (I125/I130 pointers), and all live references (I130/I131) are already consistent.

## Verdict: **READY_WITH_QUALIFICATIONS**

The combined I118–I131 tree is coherent, fully reconciled, and evidence-backed; no blocking
defects were found. Qualifications are exactly §04's items 1–4 above plus the doc list:
documentation finalization (items 1–2) should precede or accompany the commit, and the
fresh-clone + first-CI-run verifications must be executed immediately after commit/push —
before the release is cited as verified. No further code cleanup is recommended or pending.
