# Iteration 71 — Executive Summary and Verdict

**Verdict: PARTIALLY_COMPLETED** — three of four authorized actions
completed in full; AUTH-DEPS-1's installation completed exactly as
specified but its runtime check command crashes upstream
(`@astrojs/language-server` vs `@astrojs/astro2tsx` API mismatch),
which cannot be fixed inside the authorized version pins.

| Action | Outcome |
|---|---|
| AUTH-DEPS-1 | **PARTIAL** — `@astrojs/check@0.9.12` + `typescript@5.9.3` installed as devDependencies (lockfile updated); `astro check` crashes in `convertToTsx` before producing diagnostics (upstream incompatibility, documented in `02_…`). Site builds unaffected (PASS). |
| AUTH-RECORDS-1 | **COMPLETE** — internal commit `38a1653eba71ab7762bfaef94fc35fa20202d103`, exactly the 41 allowlisted files; all 41 blobs SHA-256-identical to the I67 manifest (2 CRLF baseline files stored byte-exact via plumbing after autocrlf normalization was detected and corrected). Not pushed. |
| AUTH-DEDUP-A | **COMPLETE** — PUB-0166 superseded by PUB-0165 in the release records (additive flag + existing exclusion mechanism), release manifest refreshed, builder derives active-only outputs. Publications 219→218; search entries 2994→2993; pages 3006→3005. Working canonical `Data/publications/` (freeze-protected) untouched; freeze PASS. |
| AUTH-SEARCH-1 | **COMPLETE** — behaviour/behavior and fertilizer/fertiliser stem equivalences implemented; browser-proven (UK-only TOP-RE-04 returned for “behavior”; US-only TOP-PI-32 for “fertiliser”); CFD golden intact (60 results). |

Validation: register validator 14/14 · I66 relevance 11/11 · regression
22/22 · navigation OK (0 broken after dedup link migration) · website
0 errors/0 warnings (3006 pages) · freeze PASS (canonical-data 89/89) ·
two-build determinism 0 differing / 3,117 files · question corpus
unchanged (7,859,876 bytes); dist 66,494,589 bytes.

Untouched, as required: G2/G3/G4 duplicates, abstract intake (still
zero admissible abstracts; nothing collected), evidence thresholds,
active faculty–topic set (5 mappings, presentation as I69),
public deployment (no commit/push in the public repo), unrelated
working-tree changes (I66–I70 diffs preserved and built upon).

Remaining blocker requiring a future decision: `astro check` cannot run
with the authorized pin pair against astro 5.18.2 — resolution needs a
version decision beyond AUTH-DEPS-1's exact pins (e.g. a newer
language-server/astro2tsx pairing), documented in `02_…`.
