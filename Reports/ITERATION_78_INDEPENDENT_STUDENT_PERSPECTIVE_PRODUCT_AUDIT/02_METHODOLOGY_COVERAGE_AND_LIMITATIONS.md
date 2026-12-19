# 02 — Audit methodology, coverage, and limitations

## Mandatory preflight (completed before inspecting the product)

1. **Prior reports read:** Iteration 72 (scientific content audit: executive
   summary, verdict, roadmap), Iteration 73 (evidence transparency: summary,
   cross-site consistency, validation/limitations, handoff), Iteration 74
   (thin methods: summary + handoff), Iteration 75 (topics: summary +
   handoff), Iteration 76 (differentiation: summary, DIF-C2 diagnosis,
   process/application register, structural deferrals, handoff), Iteration 77
   (completeness calibration: all eight files). Iteration 71 summary was read
   for governance context.
2. **Iteration 60 note (honesty record):** no standalone I60 report file
   exists in this tree (searched `Reports/` by name and content). Its
   outcomes are embodied in the I61–63 commit `a2949f6` ("student
   decision-support and build-governance updates") and summarised in the
   I67/I65 recovery record. The audit therefore treated I72's roadmap plus
   I73–I77 as the operative baseline and verified I61–63 features (shortlist,
   compare scope disclaimer) directly in the rendered product.
3. **Authoritative build identified:** internal candidate = working tree
   (`CONTENT-RELEASE-1.11` as amended in place by I73–I77; `Site/src/data/`
   regenerated; `Site/dist/` built 2026-12-19 21:47, after the last data
   write at 21:45). Public build = `a2949f6` on `origin/main` (verified
   identical after `git fetch`), deployed to GitHub Pages. The two were kept
   strictly separate; all task walkthroughs ran against the internal
   candidate served locally (`astro preview`, port 4321, production base
   path). Live public pages were spot-checked read-only to date the public
   deployment (TOP-BI-01 stub text, /applications/ without definitions,
   MTH-053 fragment-led lede).
4. **Working-tree state preserved:** 78 modified files and untracked
   I66–I77 folders pre-existed this audit and were not altered. The builder
   was **not** re-run (it would rewrite tracked generated files); validators
   run read-only against the existing `dist/`.

## Methods

- **Rendered task walkthroughs** (Chromium via Playwright, 1280×900 and
  390×844): the nine student tasks of Iteration 78 §2, executed as real
  clicks/typing (homepage → domains → taxonomy → field pages SE-04/EN-05/
  PS-01/PI-08/MA-07 → topics BI-01/33/36/37/40 → methods MTH-053/041 →
  questions index + QST-BI-01 → faculty index + UT-031/AUT-014/SUT-018 →
  publication PUB-0158 → claim CLM-EN00014 → applications, explore,
  compare (added a shortlist record and compared), search (name, facet,
  lay-term, ID, and no-match queries), institutions, TRD-0017, evidence,
  methodology, about, guides, subfield SUB-PS-01-04, 404). ~38 distinct
  routes visited; every route is listed in §12.
- **Data-level recomputation** (Python, read-only): faculty
  canonical-vs-display confidence sets for all 488 links; search-shard and
  discovery-index facet values; PRC/APP definition rendering across all
  built HTML; DIF-C2 phrase census in `dist/`; topics.json identity across
  release/root/Site copies; fragment-badge census; page-weight/DOM metrics.
  Outputs are preserved in `evidence/*.csv`.
- **Code inspection (targeted):** `Scripts/build_website_data.py` (display-
  confidence derivation, faculty search row, discovery notes),
  `Site/src/pages/search/index.astro` (facet plumbing),
  `Site/src/plugins/linkify-ids.mjs` (which ID families linkify),
  `Site/src/pages/faculty/index.astro` (display-confidence filter).
- **Validators:** `validate_website.py` (0 errors, 0 warnings, 3,006 pages,
  160,863 links) and `regression_current.py` (22/22 PASS) executed against
  the audited `dist/` — results in §13.

## Coverage choices

Risk-based and representative, per the brief: all nine domains touched;
confusable pairs exercised (SE-04↔EN-05, PS-01↔PS-02, TF/RE scopes via
domain/taxonomy pages); each record type visited at least once; both
viewports on homepage, a field page, search, questions, faculty, and
compare. Exhaustive per-page repetition of I72–I77 was avoided; prior
conclusions were re-verified only where the student would touch them.

## Limitations

- **No real students.** Findings rest on AI task walkthroughs and DOM/data
  evidence. Misinterpretation risks (e.g. F06) are marked *partially
  confirmed / hypothesis* where the label absence is observed but student
  misunderstanding is inferred, not tested.
- **Shared browser profile.** The Playwright profile carried a persisted
  shortlist (FLD-SE-01) from earlier iterations; the compare test added
  FLD-EN-05 in browser storage only. No repository state was affected.
- **Localhost performance only.** Page-weight findings (F08) use locally
  served timings; real-network cost will be higher, which strengthens rather
  than weakens the direction of the finding.
- **Live-site dating is spot-check based** (three pages). The public build's
  exact Pages source commit was not introspected beyond `origin/main`
  identity and live text markers.
- **Scientific correctness was not re-audited** claim-by-claim (I72's sampled
  scope stands); this audit assessed whether correct-by-I72 content is
  understandable, navigable, and honestly labelled for a student.
- Admissions, employment, supervision availability, funding, and career
  prospects were treated as out of scope per the brief and are not findings;
  the product's own disclaimers on these points were verified as present.
