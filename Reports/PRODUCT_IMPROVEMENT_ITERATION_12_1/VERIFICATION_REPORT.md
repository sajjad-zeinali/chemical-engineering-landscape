# Independent Verification Report — Iteration 12.1 (Release 1.6 & Pre-Git Readiness)

**Mode:** read-only review. No existing file modified; no external contact
(Crossref evidence relied upon is Iteration 12's recorded check, not re-fetched).
Only new files in this directory were created (this report set, per brief §6).

## 1. Release 1.6 verification — PASS (independently recomputed)

- Manifest: 133 files, **0 mismatches** (fresh SHA-256 recomputation);
  self-hash matches declared `4a46885dcd8163bd…` (`MANIFEST_SELF_SHA256.txt`).
- Successor structure: `release_id/version/previous_release/baseline/file_count`
  = `CONTENT-RELEASE-1.6 / 1.6 / CONTENT-RELEASE-1.5 / PHASE3-FREEZE-2026-12-12 / 133` ✓.
- **File-by-file diff vs 1.5 (all 133 paths): identical path sets; exactly 6 content files differ** —
  `CORRECTION_HISTORY.jsonl`, `README.md`, `VERSION.json`,
  `faculty/mapping_summary.json`, `registry/claims.jsonl`, `registry/claims_BI.jsonl`
  (+ manifest/self-hash by construction). No unintended file changed. ✅ minimal patch.
- `CONTENT-RELEASE-1.5`: 133/133, self-hash `e3a76ae6…` ✓ untouched.
  Phase 3 freeze: `verify_freeze_checksums.py` → **109/109 PASS** ✓ untouched.

## 2. CORR-0024 / CORR-0025 verification — PASS

- **CORR-0024:** `CLM-BI00097` in *both* `registry/claims.jsonl` and
  `registry/claims_BI.jsonl` (1.6) = `VERIFIED_FACT`/`HIGH`/`source_ids=[SRC-BI0063]`,
  notes preserve original ASSUMPTION state + resolution path. `SRC-BI0063` =
  Higuchi (1963), DOI `10.1002/jps.2600521210`, status `VERIFIED_CROSSREF_METADATA`
  in-dataset. FLD-BI-05 equation block cites `[CLM-BI00097]`/`[CLM-BI00179]` coherently.
  **Not overstated:** the source is the originating derivation paper; sister claim
  CLM-BI00179 already asserted traceability. (External Crossref match is
  Iteration-12 evidence, recorded in `CORRECTION_REGISTER.md`; not re-fetched here
  per read-only/no-external-contact constraint — reliance disclosed.)
- **CORR-0025:** 1.6 `faculty/mapping_summary.json` stamp =
  `CONTENT-RELEASE-1.6 / 2026-12-17`; tiers unchanged (150/214/124) ✓.
- **Count 1,301→1,302 consistency:** canonical claims recompute to 1,302 links;
  derived `meta.json` = 1.6/1,302; derived `summary.json` stamp = 1.6 ✓;
  **no `1,301` remains** in root README or Site README (grep clean) ✓.

## 3. Website authority & reproducibility — PASS

- Builder (`Scripts/build_website_data.py`): authority = 1.6 (`RELEASE`, `RELEASE_ID`,
  docstring, error strings). Remaining `1.2` strings (L96/L100) are historical
  code comments about data-shape origins — **legitimate, not stale authority**.
- Generated data binds to 1.6: `website-data-manifest.json` `release_id=CONTENT-RELEASE-1.6`,
  `release_manifest_sha256` prefix `4a46885dcd8163bd` = actual 1.6 manifest hash ✓.
- Site pages/layouts: sole `1.2` string is `StatusBadge.astro:9` code comment
  (non-presented; = Iter. 12 U3). No user-presented stale release-as-current refs found.
- Build instructions (root README + Site README) match actual pipeline
  (verify → builder → `npm ci` → build → validate; Node 24+/Python 3.11+) — re-confirmed
  against `package.json`/lockfile/builder header. Rebuild not re-run (read-only brief;
  Iter. 12 build evidence stands: 2,960 pages, validator 0/0).

## 4. Iteration 12 audit review

All 13 required deliverables present in `Reports/PRODUCT_IMPROVEMENT_ITERATION_12/`
(plus backups/hash snapshots). Coverage statements are **accurate and unusually
honest**: exec summary, claims audit, and limitations consistently separate
structural (100%) from semantic (sampled; 3 Crossref checks) verification.
No conclusion found stronger than evidence allows. Minor note: Scientific
Correctness Audit's negative ("no lab-scale as industrial practice in examined
passages") is correctly scoped to *examined* passages, resting on Iter. 8 —
not overclaimed.

**U1–U5 classification:**
| ID | Class | Blocking? |
|---|---|---|
| U1 status-vocab sprawl (71 strings) | (c) documentation/presentation | No |
| U2 HIGH on gap-marker claims | (b) non-blocking limitation (semantics in notes) | No |
| U3 StatusBadge stale comment | (c) presentation, non-presented | No |
| U4 institution.json regen hash | (c) documentation mystery, validator-clean | No |
| U5 FLD-RE zero equations | (b) scope limitation | No |

**None is (a) a public-release blocker.**

## 5. Pre-Git readiness

`.gitignore` (reviewed, unchanged): covers `node_modules`, `Site/dist`, `.astro`,
`.env*` (+`!.env.example`), Python caches, editor/OS, `**/_scratch*/`,
`**/_working*/`, `Reports/**/_external_cache.json`. It correctly does **not**
exclude generated inputs (`Site/src/data`, `Site/src/content`, `Site/public/*.json`)
needed for reproducible builds ✓.

Keep internal at first commit (already ignored): deps, dist, caches, scratch/
working trees, external cache. **Decide explicitly:** Iteration-12 backups inside
`Reports/PRODUCT_IMPROVEMENT_ITERATION_12/` (`*_BACKUP.*`, hash snapshots) are not
ignored — harmless locally; exclude from the *public* snapshot per ownership scope.
Licensing/attribution/privacy items from Iterations 11.1/11.2 remain owner
decisions (licence package, favicon originality, faculty disclaimer) — they gate
**public push**, not local initialization. No new third-party assets found;
dependency licences MIT (verified Iter. 11.2). AI-generated code/content confers
no rights over third-party material — none incorporated beyond metadata/DOIs (§licensing).

## 6. Verified claims vs discrepancies

**Verified:** 1.6 integrity 133/133 + self-hash; minimal 6-file diff vs 1.5;
1.5 + freeze untouched; CORR-0024/0025 correctly applied in both claim files;
1,302 consistent in canonical + derived + READMEs; website authority bound to
1.6 manifest hash; Iter. 12 coverage honest; U1–U5 all non-blocking.
**Discrepancies:** none material. Only pre-flagged cosmetic item (U3 comment).
