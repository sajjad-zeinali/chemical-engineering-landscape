# Website-Content Consistency Report — Iteration 12

Authority now: **`CONTENT-RELEASE-1.6`** (builder `RELEASE`/`RELEASE_ID`
switched this iteration; diff vs. backup = exactly 10 authority strings).
Derived data regenerated in place; 8 of 29 hashed derived/index files
changed (claims, meta, summary, audit_semantics, institution, search +
discovery indexes, website-data-manifest) — pre/post hashes preserved in
this directory (`derived_hashes_PRE_1_6.txt`, `derived_hashes_POST_1_6.txt`).
Rebuild: 2,960 pages, exit 0. Validator: 0 errors / 0 warnings / 96,388 links.

## Checks

| Check | Result |
|---|---|
| Build authority = current release | ✅ builder + `meta.json` (`release_id CONTENT-RELEASE-1.6`, manifest SHA = 1.6 self-hash chain via builder verification "release files verified: 133") |
| Counts/labels vs. canonical | ✅ meta counts recomputed by builder from 1.6 (links 1,302; tiers 150/214/124); homepage summary counts traced to canonical links (63/47/60 verified independently) |
| Stale release-as-current references | ✅ Fixed: `summary.json` stamp now `CONTENT-RELEASE-1.6 / 2026-12-17` (was 1.2). Root README + Site README authority refs → 1.6; link counts → 1,302. Remaining "1.2" in `StatusBadge.astro` is a code comment about vocabulary origin (not user-presented) — left unchanged deliberately, documented here |
| Removed/alias relationships in derived data | ✅ None: 0 unresolved refs; builder edges 14,181, skipped 0 |
| Faculty attribution presentation | ✅ Tiers/statuses rendered verbatim (Iter. 10 templates); no presentation-layer claims added by this audit |
| Source/verification communication | ✅ Statuses rendered verbatim from data (71-value vocabulary noted as class C in claims audit) |
| No scientific statements introduced by templates | ✅ Audit made presentation-only changes (authority strings); no template prose altered |

## Known leftover (documented, not hidden)

`Site/src/components/StatusBadge.astro` line 9 comment still reads
"(CONTENT-RELEASE-1.2 canonical vocabulary)". It is not rendered. Updating
it is a harmless future tidy; changing it now would add churn without
user-facing effect. Recorded here so the next maintainer is not surprised.
