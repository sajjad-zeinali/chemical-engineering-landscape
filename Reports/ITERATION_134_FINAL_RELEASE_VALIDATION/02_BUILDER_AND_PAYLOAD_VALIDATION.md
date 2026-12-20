# 02 — Builder and Payload Validation

## Builder run (actual release builder, documented command)

`python Scripts/build_website_data.py` → exit 0:
`release: CONTENT-RELEASE-1.12 | release files verified: 125` (checksum gate 125/125);
search entries 3,019; discovery nodes 2,997 / edges 15,127 / skipped 0; claim-source links 1,310.

## Generated-output reconciliation (176-file SHA-256 census vs I123 baseline)

- **174/176 byte-identical**; 0 added, 0 removed.
- 2 changed files explained, both solely the build-date stamp (baseline built 2026-12-20,
  this run 2026-12-21): `Site/src/data/meta.json` (`"generated": datetime.date.today()`,
  builder line 351 — all counts identical: 9 domains, 67 fields, 1,005 claims, 1,310 links,
  tiers 217/124/147…) and `Site/src/data/website-data-manifest.json` (line 1422, same date field;
  152 entries). No other content drift — **no unexpected generated-output changes**.

## Guard — pass + induced failure (isolated temp copy, worktree never touched)

Copied guard + manifest into a temp mirror with placeholder payloads:
pass-case exit 0 (`57 required files present`); after deleting one placeholder
(`tier3-contexts.json`) exit 1 naming the missing file + regeneration hint. Temp copy removed;
**no working-tree payload was moved or modified** in this test (contrast I123's proven
move-and-restore). Guard also fires inside every `npm run build` via `prebuild`
(observed in Phase-3 build log).

## `.gitignore` exactness (`git check-ignore` samples)

Ignored: `Site/src/data/claims.json`, `Site/public/search-index.json`,
`Site/public/compare-index/question.json`, `Site/src/content/guides/we-1.md`.
Not ignored (tracked): `Site/public/downloads/claims.json`, `Site/public/favicon.svg`.
`downloads/` + favicon diff vs HEAD still empty after the builder run.
