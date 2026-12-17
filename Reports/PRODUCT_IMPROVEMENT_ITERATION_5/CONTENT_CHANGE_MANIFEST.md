# Content Change Manifest — Iteration 5

**Date:** 2026-12-16

## 1. Files changed

| File | SHA-256 | Purpose |
|---|---|---|
| `Scripts/build_website_data.py` | `a8fb8fbedbd9a15888c5bd990d6b1f0733e221f32202e90d428a9023b2ba114b` | Enrich field guides with verbatim topic/method/technology descriptions and trend assessments |
| `Site/src/data/field_guides.json` | `6171160fc02a27b18a990eb244c390b2c0e10441656b771ba175cf67cd2de325` | Regenerated; 178,761 bytes |
| `Site/src/pages/fields/[id].astro` | `e551a0ab7aaf497dc0dbc81a74b287a587e693390d2954c45ac3a1eb88734455` | Render richer Quick Orientation |
| `Site/src/pages/topics/[id].astro` | `6e985c91ae29cc33b82e4d40209a688365de6435298360fffc64f21ccc96b3f6` | Topic context, claims, sources |
| `Site/src/pages/questions/[id].astro` | `8ce898952dc219e29381d664e3b67f4d1f9cf2f70336e425d8692806f3e0577d` | Question context, sources, siblings |
| `Site/src/pages/methods/[id].astro` | `f6e940c0ce377e436109507551ff10121f6f25abcdab36effb44ead8e4573317` | Method role and field relations |
| `Site/src/pages/technologies/[id].astro` | `bbaae9e84adcd5b4d3b6b7a3328978dd0597e3ba3a657566322e15f86b5e5725` | Technology role and field relations |
| `Site/src/pages/publications/[id].astro` | `8757328c3ea7bb02f4ead847d32923ac64b9aef0f6c386afb93c5239ea3a0c20` | Researcher-level research context |
| `Site/src/pages/trends/[id].astro` | `5301e7c91e62fe6528e1f5c04ca7b88b42228653dff519b12887c9d320fac965` | Field-level topics, DOI status |
| `Site/src/pages/subfields/[id].astro` | `614321a390b15571095a60f65a056d59b1ba96f55bc5c9b8b72b3d8bb9364c79` | Topic descriptions, parent-field methods/technologies |
| `Site/src/pages/taxonomy/index.astro` | `6ba7382d7e7662a832dd2adcb1cb1ad41b92ceaaff2eaa38c1348ce1bee92dfc` | Domain coverage summaries |
| `Site/src/data/website-data-manifest.json` | `7bd25b53c324fd488dbe4d539f416b09f60cf8555b877e460662208c6faa4365` | Derived-input manifest refreshed |

## 2. Content provenance map

| Added text | Source record(s) | New claim? |
|---|---|---|
| Topic descriptions in field guides, topic/question/subfield/trend/method/technology pages | `topics.json` `description` | No — verbatim |
| Question statements and statuses | `questions.json` | No — verbatim |
| Claim statements and statuses | `claims.json`, `audit_semantics.json` | No — verbatim |
| Source titles, tiers, years, DOI statuses | `sources.json` | No — verbatim |
| Field names and scope | `fields.json` | No — verbatim |
| Method/technology field relations and notes | `relations.json` | No — registered relation |
| Publication research context | `publinks.json` (active only) + `links.json` | No — researcher-level, explicitly labelled |
| Role explanations ("a method is…", "a technology is…", "no definition recorded") | Editorial clarification of vocabulary structure | No scientific assertion |
| Domain coverage summaries | Derived counts from the above | No — descriptive of collection |

## 3. Explicitly unchanged

- `Data/Releases/CONTENT-RELEASE-1.2/` and all 133 checksums.
- PHASE3 freeze and historical releases.
- 1,000 claim statements, 1,301 claim–source links, 16 evidence-gap claims, all evidence statuses and confidence values.
- PUB-0113/SUT-019 exclusion and TRD-0009 `UNSUPPORTED`.
- 42 disclosed skipped topic→source references.
- `search-index.json` and `discovery-index.json` (deterministic, unchanged).

## 4. External evidence

None added. No external scientific source was consulted or cited; no content was silently added to the frozen release.
