# 12 — Files and routes inspected

## Authoritative builds identified (preflight result)

| Layer | Identifier | Evidence |
|---|---|---|
| Internal content authority | `CONTENT-RELEASE-1.11` (as amended in place by I73–I77) | `Site/src/data/meta.json`: release_id CONTENT-RELEASE-1.11, manifest SHA-256 `8e05a27d…` = actual `RELEASE_MANIFEST.json` hash (recomputed) |
| Internal website build (audited) | `Site/dist/` built 2026-12-19 21:47 (after last data write 21:45) | directory mtimes; 3,004 section index pages + 404 (inventory CSV); Astro/I77-reported 3,005 pages; validator counted 3,006 |
| Public repository | `origin/main` = `a2949f6` (I61–63), identical to local HEAD after `git fetch` | `git log`/`rev-parse` this audit |
| Live public deployment | GitHub Pages from `a2949f6`-era build | Live TOP-BI-01 = pre-I75 stub ("Objects of study:…", old field scope); live /applications/ = pre-I76 ("No fuller descriptions are recorded…"); live MTH-053 lede = fragment sentence (HEAD template behaviour for scope-phrase definitions — HEAD vocab definition is the 5-word limitation phrase, verified via `git show`) |

The audit verdict applies to the **internal candidate**. Public-site
students today see the pre-I73–I77 experience (still honest, thinner topics/
methods/applications). No public-repo state was modified.

## Prior reports read (preflight)

- Iteration 72: `00_README_AND_VERDICT`, `01_EXECUTIVE_SUMMARY`,
  `06_PRIORITIZED_ISSUE_REGISTER` context via summaries/roadmap references.
- Iteration 73: `01_EXECUTIVE_SUMMARY_AND_VERDICT`, `06_CROSS_SITE_CONSISTENCY`,
  `07_VALIDATION_AND_LIMITATIONS`, `09_HANDOFF`.
- Iteration 74: `01_EXECUTIVE_SUMMARY_AND_VERDICT`, `10_HANDOFF`.
- Iteration 75: `01_EXECUTIVE_SUMMARY_AND_VERDICT`, `09_HANDOFF`.
- Iteration 76: `01_EXECUTIVE_SUMMARY_AND_VERDICT`, `02_DIF_C2_DIAGNOSIS`,
  `04_PROCESS_APPLICATION_REGISTER`, `06_STRUCTURAL_ISSUES_DEFERRED`,
  `09_HANDOFF`.
- Iteration 77: `00_README`, `01_EXECUTIVE_SUMMARY_AND_VERDICT`,
  `02_COMPLETENESS_AUDIT`, `04_STUDENT_FACING_GAPS`,
  `05_DIF_C2_AND_STRUCTURAL_STATUS`, `06_VALIDATION_AND_RENDERED_INSPECTION`,
  `07_FILES_AND_RECORDS_CHANGED`, `08_HANDOFF`.
- Iteration 60: **no standalone report file exists in-tree** (name/content
  search); outcomes via I61–63 commit `a2949f6` diff-stat and I67 recovery
  record (`ITERATION_65_RECORD_STATUS.md`). Recorded as a preflight gap, not
  silently assumed.

## Rendered routes visited (internal candidate, ~38 distinct)

```
/                                /domains/DOM-PS/        /taxonomy/
/fields/FLD-SE-04/               /fields/FLD-EN-05/      /fields/FLD-PS-01/
/fields/FLD-PI-08/               /fields/FLD-MA-07/      /topics/TOP-BI-01/
/topics/TOP-BI-33/               /topics/TOP-BI-36/      /topics/TOP-BI-37/
/topics/TOP-BI-40/               /methods/MTH-053/       /methods/MTH-041/
/subfields/SUB-PS-01-04/         /questions/             /questions/QST-BI-01/
/faculty/                        /faculty/UT-031/        /faculty/AUT-014/
/faculty/SUT-018/                /publications/PUB-0158/ /claims/CLM-EN00014/
/applications/                   /explore/               /compare/
/institutions/                   /trends/TRD-0017/       /evidence/
/methodology/                    /about/                 /guides/
/search/ (queries: Ale-Ebrahim + HIGH facet; Farhad Khorasheh + MEDIUM
 facet; steam reforming; PRC-003; clean water; distillation)
/nonexistent-page/ (404 check)
Live (read-only spot checks): /methods/MTH-053/, /topics/TOP-BI-01/, /applications/
```

Interactions exercised: search typing + facet selects; faculty-index search
+ confidence filter (High/Medium A/B); shortlist add (FLD-EN-05) and compare
render; advanced-filters disclosure; mobile resize (390×844) on home, field,
search, questions, faculty, compare, MA-07 table.

## Source/data files inspected

- `README.md`, `Site/astro.config.mjs`, `Site/package.json`,
  `Site/src/data/meta.json`, `topics.json`, `vocab.json`, `links.json`,
  `faculty.json`, `fields.json`, `relations.json`, `pubs.json`, `publinks.json`.
- `Scripts/build_website_data.py` (display-confidence derivation `:116-156`,
  faculty search row `:585-600`, discovery notes `:861-923`, topics write
  `:1198`), `Site/src/pages/search/index.astro` (facet/badge `:367-397`),
  `Site/src/pages/faculty/index.astro` (`:18`), `Site/src/pages/faculty/[id].astro`
  (via rendered output), `Site/src/plugins/linkify-ids.mjs` (VALID/ROUTES —
  no PRC family).
- Generated indexes: `Site/public/search-index.json` + shards (faculty),
  `discovery-index.json`, downloads header (`faculty-field-links.csv`).
- Release/root copies: `Data/Releases/CONTENT-RELEASE-1.11/taxonomy/topics.json`,
  `RELEASE_MANIFEST.json`, `Data/taxonomy/topics.json` (hash/length census).
- Built HTML census across `Site/dist/**/*.html` for PRC/APP definitions,
  DIF-C2 phrases, fragment badges, jargon leaks (`evidence/*.csv`).

## Files created by this audit

Only under `Reports/ITERATION_78_INDEPENDENT_STUDENT_PERSPECTIVE_PRODUCT_AUDIT/`:
this package (14 markdown files `00`–`13`, `findings_register.csv`,
`evidence/` with 9 screenshots + 3 CSVs). Scratch analysis scripts were kept outside the
repository (Temp) and are not deliverables. No production file, generated
data file, or dist file was modified; the pre-existing dirty working tree
(78 files, I66–I77 untracked reports) is byte-preserved aside from this new
report folder. The local preview server used for inspection was stopped
after the audit; `Site/dist/` is gitignored build output and was not rebuilt.
