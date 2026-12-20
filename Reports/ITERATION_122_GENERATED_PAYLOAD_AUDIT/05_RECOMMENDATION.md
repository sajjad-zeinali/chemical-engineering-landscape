# 05 — Recommendation (file-level)

| Group | Files / bytes | Verdict | Rationale in one line |
|---|---|---|---|
| `Site/src/data/*.json` (incl. manifest) | 29 / 4,194,426 | **Remove from Git; regenerate at build** — owner decision to execute | Build-time only; absence fails loudly; CI regenerates; validators read the regenerated copies |
| `Site/public/search-index*`, `compare-index*`, `discovery-*`, `evidence-data/`, `tier3-contexts.json` | 43 / 9,807,024 | **Remove from Git; regenerate at build** — owner decision, **guard required** | Runtime payloads but fully regenerated pre-deploy in CI; silent-failure mode locally ⇒ prebuild guard is a precondition, not optional |
| `Site/public/downloads/` | 14 / 2,863,194 | **Owner decision — retain-leaning** | The one group plausibly cited externally as dataset URLs; Pages-relative today, but raw-git stability is worth ~2.9 MB. If owner accepts URL risk, it can join group above later |
| `Site/public/favicon.svg` | 1 / 499 | **Retain** | Hand-authored source asset, not generated |
| `Site/src/content/fields/*.md` | 67 / 1,140,869 | **Remove from Git; regenerate at build** — owner decision | Sanitized copies of release fields; collection emptiness is caught by validators |
| `Site/src/content/guides/*.md` | 22 / 46,098 | **Remove from Git; regenerate at build** — owner decision | Builder-written from the educational-layer package; same guard |
| History rewrite | — | **Not recommended** | Breaks append-only governance + 566 reports' commit references for ~6 MB class gain |

**Quantified expectation if owner approves groups 1+2+5+6 (15.2 MB of the 18.05 MB):**
working tree −15,190,348 B (−14.9% of tracked tree); clone size ≈unchanged until/unless history
is rewritten (not recommended); every future content release avoids re-committing ~15 MB of
payload churn. Full set incl. downloads would be −18,053,042 B (−17.7%).

**Preconditions if executed (separate authorized iteration):**
1. `.gitignore` entries for the untracked generated paths (src/data payloads, public payload
   groups, content fields/guides) — favicon explicitly excepted.
2. Fail-fast guard: npm `prebuild` (or Astro config check) asserting `website-data-manifest.json`
   exists and matches the active release, so a builder-less local build aborts loudly instead
   of deploying hollow `public/` 404s.
3. Fresh-clone simulation: clone → builder → build → full validator battery → dist hash-equal
   to a tracked-payload baseline build (the I118/I119 hash harness reused).
4. Explicit owner acceptance of the §03 residual risk (unverifiable external raw/blob consumers),
   recorded in the executing iteration's report.

**Safest-option statement (per brief):** external usage cannot be established or excluded from
inside the repository; therefore the defensible default is **retain downloads, and treat the
remaining untracking as an owner decision with the guard precondition** — not as a safe-removal
finding. This audit recommends the owner decide; it does not execute.
