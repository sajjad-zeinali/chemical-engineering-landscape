# Validation and Regression Results

| Suite | Result |
|---|---|
| `validate_faculty_topic_register.py` (F01–F11, updated for activation) | **11/11 PASS** — incl. F06 independence rule (active ⇒ independent ≥2, == supporting count, field-consistent, approved) and F10 exact-public-presentation. One validator bug found+fixed during I68 (fall-through to “unknown class” for active eligible records); re-run green. |
| `validate_question_researcher_relevance.py` (I66) | **11/11 PASS** unchanged — level-3 lists exact on all 406 pages; level-2 group sits before the split point and does not perturb V07. |
| `regression_current.py` (22 invariants) | **22/22 PASS** |
| `validate_navigation_integrity.py` | **OK** — 0 broken links (link count rose 160,189 → 160,212 with level-2 links) |
| `validate_website.py` | **0 errors, 0 warnings** (3,007 pages) |
| `verify_freeze_checksums.py` | **PASS** — canonical release untouched; `Data/` diff empty |
| Builder determinism | Register builder deterministic (I67); site builds ×2 byte-identical across **3,118 files, 0 differing** (`dist_hashes_build1/2.json`); 0 HTML comments; 0 duplicate hint IDs (8,499) |
| Search goldens / compare lazy-shard / shortlist | No search/compare/shortlist code changed in I68; shards untouched. Navigation validator resolved all 2,994 search records. |
| Browser journeys | Playwright on local dist: QST-EM-03 level-2 region correct at desktop **and 390px mobile** (heading, disclaimer, faculty + 3 publication links, basis line). Local base-path asset 404s noted; DOM/content unaffected. |
| Targeted new tests | Independence (AUT-009 duplicate collapse asserted via F06 equality rule + explicit provisional class), incorrect attribution (F05 active-link + PUB-0097 exclusion precedent), sibling ambiguity (queue records inactive + F10 non-presentation), historical-only (all supporting pubs 2025–2027; rule recorded), provisional/inactive (11 provisional all inactive), invalid activation (F03/F06 fail on any active-without-approval shape), question-level claims (template disclaimer + I66 V11 wording scan) |

## Performance / coverage accounting

- Deeply audited this iteration: 16 (4 eligible + 12 queue).
- Ready for activation: **4** · Provisional: 11 · Returned to review: 6 ·
  Rejected: 5 · Insufficient: 1 (register-wide adjudication counts).
- Evidence availability by mapping: bibliographic metadata + titles for
  all; full text/abstracts: **none exist in project records** (recorded
  limitation in every adjudication rationale).
- Genuine topic coverage activated: 4/248 topics (1.6%), 4/101 faculty,
  **7/406 questions (1.7%)** gain related-topic context.
- Page-size impact: question corpus +17,016 bytes total (+0.22% vs I66
  state); affected pages 19.8–26.4 KB. Dist total 66,511,568 bytes.
- Astro: proposal reconfirmed (`@astrojs/check@0.9.12`, typescript
  ^5||^6; Astro locked 5.18.2); **not installed** — no
  `package.json`/lockfile change. Existing build + `tsc` checks continue.
