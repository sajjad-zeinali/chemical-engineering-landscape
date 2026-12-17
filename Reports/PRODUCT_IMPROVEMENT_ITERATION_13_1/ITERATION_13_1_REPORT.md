# Iteration 13.1 Report — Post-Commit Hygiene & Publication Exposure Review

**Date:** 2026-12-17 · **Mode:** read-only (this report is the only new file; it remains **untracked**)
**Verdict: `PASS_WITH_QUALIFICATIONS`** — baseline is sound locally; public push needs the §5 fixes/decisions.

## 1. Initial commit verification

- `HEAD` = `2510070f7bd10434deaeac2b78d845683b857d23` on `main`, message
  `chore: establish version-controlled project baseline` ✓; no remotes ✓.
- Tracked = **1,351 files**: Data 864 · Reports 239 · Site 140 ·
  Global_Research_Taxonomy 71 · Scripts 24 · Faculty_Research_Mapping 2 ·
  Research_Trends 1 · root docs/config 10. Matches intended scope exactly.
- Release 1.6 authoritative in-tree; Phase 3 freeze + Releases 1.1–1.5 present.
  (Integrity re-verified in Iterations 12/12.1 immediately prior: 1.6 133/133,
  1.5 133/133, freeze 109/109 — no file changed since; no re-run needed.)
- No backups tracked (`git ls-files | grep BACKUP` = empty) ✓; no `.env*` tracked ✓.

## 2. Absolute-path findings (45 tracked files, 85 matching lines)

Shapes: **B** = drive-rooted project path (`<drive>:\…\Chemical_Engineering_Research_Landscape\…`, 66 lines);
**C** = user-profile path (`C:\Users\<username>\…`, incl. temp-dir paths, 23 lines; 4 lines match both).
No **A** (generic examples) and no **D** (secrets/credentials — scan pattern matched paths only) found.
Usernames are redacted in this report; line numbers are exact (from `git grep --cached -n`).

### Class B — Historical project path (retain in history; scrub only in living docs before public)

| File | Lines |
|---|---|
| `Data/Releases/CONTENT-RELEASE-1.1/README.md` | 35 *(immutable — never edit)* |
| `FACULTY_DATA_INTEGRATION_PLAN.md` | 5, 33, 41–49, 65 |
| `PROJECT_MASTER_PLAN.md` | 6, 7, 33, 41–45 |
| `Faculty_Research_Mapping/FACULTY_MAPPING_RATIONALE.md` | 9 |
| `Reports/CORRECTION_INTEGRATION/06_DEPENDENCY_IMPACT_REPORT.md` | 107 |
| `Reports/CORRECTION_INTEGRATION_1_2/01_BASELINE_VERIFICATION.md` | 28 |
| `Reports/CORRECTION_INTEGRATION_1_2/16_STAGE_5_3_FINAL_REPORT.md` | 53, 89 |
| `Reports/INDEPENDENT_CONTENT_AUDIT/01_AUDIT_INVENTORY.md` | 20 |
| `Reports/INDEPENDENT_CONTENT_AUDIT/05_FACULTY_AND_PUBLICATION_AUDIT.md` | 4 |
| `Reports/INDEPENDENT_CONTENT_AUDIT/10_INDEPENDENT_AUDIT_FINAL_REPORT.md` | 5, 6 |
| `Reports/PHASE1_COMPLETION_REPORT.md` | 252 |
| `Reports/PHASE2_COMPLETION_REPORT.md` | 97 (also C:73) |
| `Reports/PHASE3_COMPLETION_REPORT.md` | 86 |
| `Reports/PHASE4_COMPLETION_REPORT.md` | 76 |
| `Reports/PLANNING_EXECUTIVE_SUMMARY.md` | 8, 9, 17–24, 62, 77 |
| `Reports/POST_CORRECTION_AUDIT_5_2/01_AUDIT_BASELINE_AND_INVENTORY.md` | 7, 8, 22 |
| `Reports/POST_CORRECTION_AUDIT_5_2/17_STAGE_5_2_FINAL_REPORT.md` | 6 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_6/IMPLEMENTATION_REPORT.md` | 63 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_6/INDEPENDENT_AUDIT_SUMMARY.md` | 4 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_6_1/MATH_RENDERING_VERIFICATION.md` | 4 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_7/EXECUTIVE_SUMMARY.md` | 4 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_7_1/EXECUTIVE_SUMMARY.md` | 4 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_7_2/EXECUTIVE_SUMMARY.md` | 4 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_8/EXECUTIVE_SUMMARY.md` | 4 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_8_1/EXECUTIVE_SUMMARY.md` | 4 |
| `Reports/WEBSITE_AUDIT_RELEASE_1_2/01_WEBSITE_BASELINE.md` | 5 (also C:11) |
| `Reports/WEBSITE_AUDIT_RELEASE_1_2/17_STAGE_6_FINAL_REPORT.md` | 59–61, 69, 73 |
| `Scripts/_phase1_1_bi_registry_append.py` | 6 |
| `Scripts/build_phase2_derived.py` | 11 |

*Public-suitability:* reveals only drive + project folder name. Acceptable in historical
reports; **smallest safe correction (pre-public, living docs only):** replace with
repo-relative paths in `FACULTY_DATA_INTEGRATION_PLAN.md`, `PROJECT_MASTER_PLAN.md`,
`FACULTY_MAPPING_RATIONALE.md` (3 files, future docs commit on a branch — never in releases).

### Class C — Personal / machine-specific path (scrub before any public push)

| File | Lines |
|---|---|
| `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.md` | 284 |
| `Reports/FINAL_EDITORIAL_POLISH/FINAL_QA_REPORT.md` | 22 |
| `Reports/FINAL_WEBSITE_QA_REPORT.md` | 7 |
| `Reports/PHASE2_COMPLETION_REPORT.md` | 73 |
| `Reports/PHASE2_EVIDENCE_AND_UNCERTAINTY.md` | 25 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_1/VISUAL_QA_REPORT.md` | 4 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_2/VISUAL_QA_REPORT.md` | 4 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_3/VISUAL_QA_REPORT.md` | 4 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_8/IMPLEMENTATION_REPORT.md` | 33 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_11/FILE_REGISTER.md` | 34 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_11/REPRODUCIBILITY_ASSESSMENT.md` | 6, 40 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_11/SECURITY_AND_PRIVACY_ASSESSMENT.md` | 14 |
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_11_1/REPORTS_PUBLICATION_ASSESSMENT.md` | 42 |
| `Reports/PRODUCT_IMPROVEMENT_UX_ACCESSIBILITY_CONTENT/IMPLEMENTATION_REPORT.md` | 40 |
| `Reports/PRODUCT_IMPROVEMENT_UX_ACCESSIBILITY_CONTENT/INITIAL_AUDIT.md` | 17 |
| `Reports/WEBSITE_AUDIT_RELEASE_1_2/01_WEBSITE_BASELINE.md` | 11 |
| `Reports/WEBSITE_AUDIT_RELEASE_1_2/10_VISUAL_QA_REPORT.md` | 3 |
| `Reports/WEBSITE_AUDIT_RELEASE_1_2/14_FINAL_VALIDATION_REPORT.md` | 14 |

*Public-suitability:* discloses the OS username (and temp paths) — unnecessary exposure.
*Smallest safe correction:* mechanical replace `C:\Users\<username>\…` → `<project-root>\…`
in these 18 report files in a single pre-publication docs commit (history preserved via Git;
released trees untouched). **No correction needed for the local baseline.**

## 3. Untracked inventory (351 files; 241 collapsed status entries)

| Group | Files | Intentional? |
|---|---|---|
| `POST_CORRECTION_AUDIT_5_2` bulk (scratch/evidence/caches) | 114 | Yes — working artifacts |
| `CORRECTION_INTEGRATION_1_2` bulk | 50 | Yes — working copies |
| `WEBSITE_AUDIT_RELEASE_1_2` (`_working`, screenshots) | 37 | Yes |
| `INDEPENDENT_CONTENT_AUDIT` (`_evidence`) | 31 | Yes |
| `FINAL_EDITORIAL_POLISH` (`_working`, screenshots) | 30 | Yes |
| `CORRECTION_INTEGRATION` (`_evidence`) | 16 | Yes |
| Iteration screenshot/misc subdirs (UX, Iters 1/2/3/5/8/9/10…) | ~48 | Yes |
| Backups: Iter12 (`ROOT_/Site_README_PRE_1_6_BACKUP.md`, `build_website_data_ORIGINAL_BACKUP.py`, 2 hash `.txt`), Iter11.1 (`Site_README_ORIGINAL_BACKUP.md`, `astro.config.pages.example.mjs`*) | 7 | Yes |
| `ITERATION_8_2/relationships_restored.json` | 1 | Yes — bulk evidence JSON |
| Root intermediates (`PHASE1/2_RESEARCH_LOG.md`, `PHASE1_1_GAP_*.md`, `PHASE1_1_INTEGRITY_AUDIT.md`) | 5 | Yes |
| `Site/_test_remark.js` | 1 | Yes — stray dev script |
| **`ITERATION_13/ITERATION_13_REPORT.md`** | 1 | **Created post-commit by design** |

*`astro.config.pages.example.mjs` is inert (report-dir example) — intentional.
Extensions: .py 117 · .png 98 · .json 57 · .txt 27 · .csv 24 · .jsonl 17 · .md 9 · .js 1 (+1 .mjs).
Ignored (correctly excluded): **14,029 files** (node_modules/dist/caches).

**Essential-for-build untracked? None.** All builder inputs are tracked
(`Data/Releases/CONTENT-RELEASE-1.6`, Phase 3 registry, `Site/src/**` incl. generated
data — whose manifest binds to the 1.6 hash, Iter. 12.1). No accidental omissions found:
every untracked file maps to the deliberate Iter. 13 exclusion policy.

## 4. Public-boundary review

- **Credentials/secrets:** none tracked; zero pattern hits (Iter. 13 scan stands;
  re-confirmed: no `.env*` in `git ls-files`). A clean scan proves *no credential
  exposure* — it does **not** establish legal publication rights (below).
- **Personal/machine info:** Class C paths (§2) + faculty professional records
  (verified Iter. 11.1/12: no emails/phones; endorsement disclaimer still pending D4).
- **Backups:** none tracked ✓ (3 `.md` + 1 `.py` backups + 2 hash lists remain untracked).
- **Internal artifacts:** untracked bulk is correctly out of the commit (§3).
- **Third-party:** sole image = `favicon.svg` (originality = owner attestation, pending);
  deps MIT (Iter. 11.2). AI/tool-generated original content grants no rights over
  third-party material — none incorporated beyond DOI/bibliographic metadata.
- **Licensing/ownership:** still **undecided** (Iter. 11.2 D1) — the gating item for public push.

## 5. Prioritized next actions

**Must fix before public push**
1. Licence package + ownership attestation (D1) — no licence exists yet.
2. Scrub Class-C user paths (18 files, §2) + decide Class-B living-doc scrubs (3 files).
3. Repo identity → `base`/`site` (D2); secret scan (gitleaks) on first push candidate.

**Should fix before public push**
4. Faculty disclaimer line (D4); `${PHASE}`-era screenshot glance if screenshots publish.
5. Classication of untracked bulk for public snapshot (keep out per §3).

**Safe to retain internally (do nothing)**
6. All 351 untracked files + 14,029 ignored artifacts; immutable releases as-is.

**Safe to commit locally now**
7. **Iteration 13 report: YES** — commit locally as a separate docs commit
   (`docs: add Iteration 13 git baseline report`). It is accurate, secret-free
   (redacted path shapes), and preserves baseline provenance. This 13.1 report:
   likewise safe to commit locally in the same/next docs commit; both remain
   untracked until owner commits (this review modified nothing).

## Verdict

**`PASS_WITH_QUALIFICATIONS`** — baseline commit verified clean and correctly scoped;
qualifications are the pre-publication items in §5 (licence, path scrub, identity),
none of which affects the local baseline's integrity.
