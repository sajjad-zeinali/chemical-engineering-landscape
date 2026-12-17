# Owner Decision Sheet — Iteration 11.1 (one page)

## Decisions that genuinely require your approval

| # | Decision | Options | Recommendation |
|---|---|---|---|
| **D1** | Licence package | Code: MIT / Apache-2.0. Data+content: CC0 / CC BY 4.0. (+ NOTICE) | MIT + CC0 (max reuse), or MIT + CC BY 4.0 (mandatory credit). Irrevocable — choose once |
| **D2** | Repository identity | Owner/org login + repo name; Pages model A (subpath) or B (root) | Name it `che-research-landscape` under Case A — existing `base` already correct |
| **D3** | Publication scope | Reports: finals+summaries public, scratch/caches internal (per `REPORTS_PUBLICATION_ASSESSMENT.md`)? Screenshots in/out? `Global_Research_Taxonomy/` in/out? | Approve the boundary in `PUBLIC_REPOSITORY_BOUNDARY.md` as-is |
| **D4** | Rights confirmations | You own code/prose/data (no employer IP constraint)? Favicon original? Faculty free-text glance done? | Confirm each; 15-min skim closes faculty item |
| **D5** | Faculty disclaimer line | Add "mapping ≠ endorsement" line (website change + rebuild) or defer? | Add before publishing faculty pages |

## Technical tasks for later (no decision needed now; scripted in reports)

- T1 `git init` + first commit with `.gitignore` review + secret scan
- T2 Set `site`/`base` in `astro.config.mjs` from D2 (2 lines; example ready)
- T3 Pages Actions workflow (designed, not created) + README licence line update
- T4 Regenerate derived data at next build (`summary.json` stamp fixes itself); optional `CONTRIBUTING.md` promotion, `THIRD_PARTY_NOTICES`
- T5 Manual NVDA session (30-min protocol in Iter. 10) → upgrade accessibility wording

## Already verified — no further attention needed

- ✅ Release 1.5 intact & authoritative (133/133); Phase 3 freeze intact (109/109)
- ✅ Clean-room build proven (2,960 pages; validator 0/0) — Iter. 11
- ✅ No secrets/env files; no emails/phones in faculty data; no abstracts stored
- ✅ Root README accurate incl. accessibility wording; `Site/README.md` fixed (backup preserved)
- ✅ Sizes safe (<100 MB public tree; max file 3.89 MB excluded cache)

**Once D1–D5 are answered, publication is a short mechanical step — no further analysis required.**
