# Iteration 153 — F-09 Stage 3A: Subfield Route Redirects

**Status:** **STAGE 3A COMPLETE — 195 migrated routes redirect to parent §C anchors; Search and sitemap no longer present them as independent destinations. Compare and Shortlist compatibility intentionally untouched (next stage).**
**Baseline:** `HEAD = b5ae9a1`; I137–I152 preserved.

## Registry verification (single authoritative source)

The builder registry in `Scripts/build_website_data.py` (`_F09_CONSOLIDATED` 183 + `_F09_RETIRED` 12 + `_F09_MIGRATED` union, with a disjointness/count assertion) is the only maintained list; it dumps `Site/src/data/subfield_migration.json` (`consolidated`/`retired`/`migrated`, sorted), which the Astro config, linkify plugin and templates all read. Verified programmatically: 183 + 12 = 195, union consistent, sets disjoint, **zero overlap with the 8 Retain or 29 Uncertain IDs, zero migrated IDs with direct claims, zero IDs missing from `fields.json`**, and every parent mapping resolves to a built field page with the `#c-subfields-and-research-topics` anchor (67/67 fields).

## Exact route inventory and mapping

Every migrated route `/subfields/<SUB-ID>/` redirects to `/chemical-engineering-landscape/fields/<FLD-ID>/#c-subfields-and-research-topics`:

| Subfield | Parent destination |
|---|---|
| `SUB-BI-01-01` (Consolidate) | `/fields/FLD-BI-01/#c-subfields-and-research-topics` |
| `SUB-BI-01-02` (Consolidate) | `/fields/FLD-BI-01/#c-subfields-and-research-topics` |
| `SUB-BI-01-03` (Consolidate) | `/fields/FLD-BI-01/#c-subfields-and-research-topics` |
| `SUB-BI-01-04` (Consolidate) | `/fields/FLD-BI-01/#c-subfields-and-research-topics` |
| `SUB-BI-02-01` (Consolidate) | `/fields/FLD-BI-02/#c-subfields-and-research-topics` |
| `SUB-BI-02-02` (Consolidate) | `/fields/FLD-BI-02/#c-subfields-and-research-topics` |
| `SUB-BI-02-03` (Consolidate) | `/fields/FLD-BI-02/#c-subfields-and-research-topics` |
| `SUB-BI-02-04` (Consolidate) | `/fields/FLD-BI-02/#c-subfields-and-research-topics` |
| `SUB-BI-03-01` (Consolidate) | `/fields/FLD-BI-03/#c-subfields-and-research-topics` |
| `SUB-BI-03-02` (Consolidate) | `/fields/FLD-BI-03/#c-subfields-and-research-topics` |
| `SUB-BI-03-03` (Consolidate) | `/fields/FLD-BI-03/#c-subfields-and-research-topics` |
| `SUB-BI-03-04` (Consolidate) | `/fields/FLD-BI-03/#c-subfields-and-research-topics` |
| `SUB-BI-04-01` (Consolidate) | `/fields/FLD-BI-04/#c-subfields-and-research-topics` |
| `SUB-BI-04-02` (Consolidate) | `/fields/FLD-BI-04/#c-subfields-and-research-topics` |
| `SUB-BI-04-03` (Consolidate) | `/fields/FLD-BI-04/#c-subfields-and-research-topics` |
| `SUB-BI-04-04` (Consolidate) | `/fields/FLD-BI-04/#c-subfields-and-research-topics` |
| `SUB-BI-05-01` (Consolidate) | `/fields/FLD-BI-05/#c-subfields-and-research-topics` |
| `SUB-BI-05-02` (Consolidate) | `/fields/FLD-BI-05/#c-subfields-and-research-topics` |
| `SUB-BI-05-03` (Consolidate) | `/fields/FLD-BI-05/#c-subfields-and-research-topics` |
| `SUB-BI-05-04` (Consolidate) | `/fields/FLD-BI-05/#c-subfields-and-research-topics` |
| `SUB-BI-05-05` (Consolidate) | `/fields/FLD-BI-05/#c-subfields-and-research-topics` |
| `SUB-BI-06-01` (Consolidate) | `/fields/FLD-BI-06/#c-subfields-and-research-topics` |
| `SUB-BI-06-02` (Consolidate) | `/fields/FLD-BI-06/#c-subfields-and-research-topics` |
| `SUB-BI-06-03` (Consolidate) | `/fields/FLD-BI-06/#c-subfields-and-research-topics` |
| `SUB-BI-06-04` (Consolidate) | `/fields/FLD-BI-06/#c-subfields-and-research-topics` |
| `SUB-BI-06-05` (Consolidate) | `/fields/FLD-BI-06/#c-subfields-and-research-topics` |
| `SUB-BI-07-01` (Consolidate) | `/fields/FLD-BI-07/#c-subfields-and-research-topics` |
| `SUB-BI-07-02` (Consolidate) | `/fields/FLD-BI-07/#c-subfields-and-research-topics` |
| `SUB-BI-07-03` (Consolidate) | `/fields/FLD-BI-07/#c-subfields-and-research-topics` |
| `SUB-BI-07-04` (Consolidate) | `/fields/FLD-BI-07/#c-subfields-and-research-topics` |
| `SUB-BI-07-05` (Consolidate) | `/fields/FLD-BI-07/#c-subfields-and-research-topics` |
| `SUB-EM-01-02` (Consolidate) | `/fields/FLD-EM-01/#c-subfields-and-research-topics` |
| `SUB-EM-01-04` (Consolidate) | `/fields/FLD-EM-01/#c-subfields-and-research-topics` |
| `SUB-EM-01-05` (Consolidate) | `/fields/FLD-EM-01/#c-subfields-and-research-topics` |
| `SUB-EM-02-01` (Consolidate) | `/fields/FLD-EM-02/#c-subfields-and-research-topics` |
| `SUB-EM-02-04` (Consolidate) | `/fields/FLD-EM-02/#c-subfields-and-research-topics` |
| `SUB-EM-03-02` (Retire) | `/fields/FLD-EM-03/#c-subfields-and-research-topics` |
| `SUB-EM-04-01` (Retire) | `/fields/FLD-EM-04/#c-subfields-and-research-topics` |
| `SUB-EM-04-04` (Retire) | `/fields/FLD-EM-04/#c-subfields-and-research-topics` |
| `SUB-EM-05-02` (Consolidate) | `/fields/FLD-EM-05/#c-subfields-and-research-topics` |
| `SUB-EM-05-04` (Consolidate) | `/fields/FLD-EM-05/#c-subfields-and-research-topics` |
| `SUB-EM-06-04` (Retire) | `/fields/FLD-EM-06/#c-subfields-and-research-topics` |
| `SUB-EN-01-01` (Consolidate) | `/fields/FLD-EN-01/#c-subfields-and-research-topics` |
| `SUB-EN-01-02` (Consolidate) | `/fields/FLD-EN-01/#c-subfields-and-research-topics` |
| `SUB-EN-01-03` (Consolidate) | `/fields/FLD-EN-01/#c-subfields-and-research-topics` |
| `SUB-EN-01-04` (Consolidate) | `/fields/FLD-EN-01/#c-subfields-and-research-topics` |
| `SUB-EN-01-05` (Consolidate) | `/fields/FLD-EN-01/#c-subfields-and-research-topics` |
| `SUB-EN-02-01` (Consolidate) | `/fields/FLD-EN-02/#c-subfields-and-research-topics` |
| `SUB-EN-02-02` (Consolidate) | `/fields/FLD-EN-02/#c-subfields-and-research-topics` |
| `SUB-EN-02-03` (Consolidate) | `/fields/FLD-EN-02/#c-subfields-and-research-topics` |
| `SUB-EN-02-04` (Consolidate) | `/fields/FLD-EN-02/#c-subfields-and-research-topics` |
| `SUB-EN-02-05` (Consolidate) | `/fields/FLD-EN-02/#c-subfields-and-research-topics` |
| `SUB-EN-03-01` (Consolidate) | `/fields/FLD-EN-03/#c-subfields-and-research-topics` |
| `SUB-EN-03-02` (Consolidate) | `/fields/FLD-EN-03/#c-subfields-and-research-topics` |
| `SUB-EN-03-03` (Consolidate) | `/fields/FLD-EN-03/#c-subfields-and-research-topics` |
| `SUB-EN-03-04` (Consolidate) | `/fields/FLD-EN-03/#c-subfields-and-research-topics` |
| `SUB-EN-04-01` (Consolidate) | `/fields/FLD-EN-04/#c-subfields-and-research-topics` |
| `SUB-EN-04-02` (Consolidate) | `/fields/FLD-EN-04/#c-subfields-and-research-topics` |
| `SUB-EN-05-01` (Consolidate) | `/fields/FLD-EN-05/#c-subfields-and-research-topics` |
| `SUB-EN-05-02` (Consolidate) | `/fields/FLD-EN-05/#c-subfields-and-research-topics` |
| `SUB-EN-05-03` (Consolidate) | `/fields/FLD-EN-05/#c-subfields-and-research-topics` |
| `SUB-EN-06-01` (Consolidate) | `/fields/FLD-EN-06/#c-subfields-and-research-topics` |
| `SUB-EN-06-04` (Consolidate) | `/fields/FLD-EN-06/#c-subfields-and-research-topics` |
| `SUB-EN-07-03` (Consolidate) | `/fields/FLD-EN-07/#c-subfields-and-research-topics` |
| `SUB-EN-07-04` (Consolidate) | `/fields/FLD-EN-07/#c-subfields-and-research-topics` |
| `SUB-EN-07-05` (Consolidate) | `/fields/FLD-EN-07/#c-subfields-and-research-topics` |
| `SUB-EN-08-03` (Consolidate) | `/fields/FLD-EN-08/#c-subfields-and-research-topics` |
| `SUB-EN-08-04` (Consolidate) | `/fields/FLD-EN-08/#c-subfields-and-research-topics` |
| `SUB-EN-09-02` (Consolidate) | `/fields/FLD-EN-09/#c-subfields-and-research-topics` |
| `SUB-EN-09-03` (Consolidate) | `/fields/FLD-EN-09/#c-subfields-and-research-topics` |
| `SUB-PI-01-01` (Consolidate) | `/fields/FLD-PI-01/#c-subfields-and-research-topics` |
| `SUB-PI-01-02` (Consolidate) | `/fields/FLD-PI-01/#c-subfields-and-research-topics` |
| `SUB-PI-01-04` (Consolidate) | `/fields/FLD-PI-01/#c-subfields-and-research-topics` |
| `SUB-PI-02-01` (Consolidate) | `/fields/FLD-PI-02/#c-subfields-and-research-topics` |
| `SUB-PI-02-02` (Consolidate) | `/fields/FLD-PI-02/#c-subfields-and-research-topics` |
| `SUB-PI-02-03` (Consolidate) | `/fields/FLD-PI-02/#c-subfields-and-research-topics` |
| `SUB-PI-02-04` (Consolidate) | `/fields/FLD-PI-02/#c-subfields-and-research-topics` |
| `SUB-PI-02-05` (Consolidate) | `/fields/FLD-PI-02/#c-subfields-and-research-topics` |
| `SUB-PI-03-02` (Consolidate) | `/fields/FLD-PI-03/#c-subfields-and-research-topics` |
| `SUB-PI-03-03` (Consolidate) | `/fields/FLD-PI-03/#c-subfields-and-research-topics` |
| `SUB-PI-04-01` (Consolidate) | `/fields/FLD-PI-04/#c-subfields-and-research-topics` |
| `SUB-PI-04-02` (Consolidate) | `/fields/FLD-PI-04/#c-subfields-and-research-topics` |
| `SUB-PI-04-03` (Consolidate) | `/fields/FLD-PI-04/#c-subfields-and-research-topics` |
| `SUB-PI-04-04` (Consolidate) | `/fields/FLD-PI-04/#c-subfields-and-research-topics` |
| `SUB-PI-04-05` (Consolidate) | `/fields/FLD-PI-04/#c-subfields-and-research-topics` |
| `SUB-PI-05-01` (Consolidate) | `/fields/FLD-PI-05/#c-subfields-and-research-topics` |
| `SUB-PI-05-02` (Consolidate) | `/fields/FLD-PI-05/#c-subfields-and-research-topics` |
| `SUB-PI-05-03` (Consolidate) | `/fields/FLD-PI-05/#c-subfields-and-research-topics` |
| `SUB-PI-06-01` (Consolidate) | `/fields/FLD-PI-06/#c-subfields-and-research-topics` |
| `SUB-PI-06-02` (Consolidate) | `/fields/FLD-PI-06/#c-subfields-and-research-topics` |
| `SUB-PI-06-03` (Consolidate) | `/fields/FLD-PI-06/#c-subfields-and-research-topics` |
| `SUB-PI-06-04` (Consolidate) | `/fields/FLD-PI-06/#c-subfields-and-research-topics` |
| `SUB-PI-07-01` (Consolidate) | `/fields/FLD-PI-07/#c-subfields-and-research-topics` |
| `SUB-PI-07-02` (Consolidate) | `/fields/FLD-PI-07/#c-subfields-and-research-topics` |
| `SUB-PI-07-03` (Consolidate) | `/fields/FLD-PI-07/#c-subfields-and-research-topics` |
| `SUB-PI-08-01` (Consolidate) | `/fields/FLD-PI-08/#c-subfields-and-research-topics` |
| `SUB-PI-08-02` (Consolidate) | `/fields/FLD-PI-08/#c-subfields-and-research-topics` |
| `SUB-PS-01-01` (Consolidate) | `/fields/FLD-PS-01/#c-subfields-and-research-topics` |
| `SUB-PS-01-02` (Consolidate) | `/fields/FLD-PS-01/#c-subfields-and-research-topics` |
| `SUB-PS-02-01` (Consolidate) | `/fields/FLD-PS-02/#c-subfields-and-research-topics` |
| `SUB-PS-02-03` (Consolidate) | `/fields/FLD-PS-02/#c-subfields-and-research-topics` |
| `SUB-PS-02-04` (Consolidate) | `/fields/FLD-PS-02/#c-subfields-and-research-topics` |
| `SUB-PS-03-04` (Consolidate) | `/fields/FLD-PS-03/#c-subfields-and-research-topics` |
| `SUB-PS-03-05` (Consolidate) | `/fields/FLD-PS-03/#c-subfields-and-research-topics` |
| `SUB-PS-04-02` (Consolidate) | `/fields/FLD-PS-04/#c-subfields-and-research-topics` |
| `SUB-PS-04-03` (Consolidate) | `/fields/FLD-PS-04/#c-subfields-and-research-topics` |
| `SUB-PS-05-01` (Consolidate) | `/fields/FLD-PS-05/#c-subfields-and-research-topics` |
| `SUB-PS-05-03` (Consolidate) | `/fields/FLD-PS-05/#c-subfields-and-research-topics` |
| `SUB-PS-05-04` (Consolidate) | `/fields/FLD-PS-05/#c-subfields-and-research-topics` |
| `SUB-PS-06-01` (Consolidate) | `/fields/FLD-PS-06/#c-subfields-and-research-topics` |
| `SUB-PS-06-02` (Consolidate) | `/fields/FLD-PS-06/#c-subfields-and-research-topics` |
| `SUB-PS-07-03` (Consolidate) | `/fields/FLD-PS-07/#c-subfields-and-research-topics` |
| `SUB-RE-01-01` (Consolidate) | `/fields/FLD-RE-01/#c-subfields-and-research-topics` |
| `SUB-RE-01-02` (Consolidate) | `/fields/FLD-RE-01/#c-subfields-and-research-topics` |
| `SUB-RE-01-03` (Consolidate) | `/fields/FLD-RE-01/#c-subfields-and-research-topics` |
| `SUB-RE-01-05` (Consolidate) | `/fields/FLD-RE-01/#c-subfields-and-research-topics` |
| `SUB-RE-02-01` (Consolidate) | `/fields/FLD-RE-02/#c-subfields-and-research-topics` |
| `SUB-RE-02-02` (Consolidate) | `/fields/FLD-RE-02/#c-subfields-and-research-topics` |
| `SUB-RE-02-03` (Consolidate) | `/fields/FLD-RE-02/#c-subfields-and-research-topics` |
| `SUB-RE-02-04` (Consolidate) | `/fields/FLD-RE-02/#c-subfields-and-research-topics` |
| `SUB-RE-03-01` (Consolidate) | `/fields/FLD-RE-03/#c-subfields-and-research-topics` |
| `SUB-RE-03-02` (Consolidate) | `/fields/FLD-RE-03/#c-subfields-and-research-topics` |
| `SUB-RE-03-03` (Consolidate) | `/fields/FLD-RE-03/#c-subfields-and-research-topics` |
| `SUB-RE-04-01` (Consolidate) | `/fields/FLD-RE-04/#c-subfields-and-research-topics` |
| `SUB-RE-04-02` (Consolidate) | `/fields/FLD-RE-04/#c-subfields-and-research-topics` |
| `SUB-RE-04-03` (Consolidate) | `/fields/FLD-RE-04/#c-subfields-and-research-topics` |
| `SUB-RE-05-01` (Consolidate) | `/fields/FLD-RE-05/#c-subfields-and-research-topics` |
| `SUB-RE-05-02` (Consolidate) | `/fields/FLD-RE-05/#c-subfields-and-research-topics` |
| `SUB-RE-05-03` (Consolidate) | `/fields/FLD-RE-05/#c-subfields-and-research-topics` |
| `SUB-RE-05-04` (Consolidate) | `/fields/FLD-RE-05/#c-subfields-and-research-topics` |
| `SUB-RE-06-01` (Consolidate) | `/fields/FLD-RE-06/#c-subfields-and-research-topics` |
| `SUB-RE-06-04` (Consolidate) | `/fields/FLD-RE-06/#c-subfields-and-research-topics` |
| `SUB-RE-07-01` (Consolidate) | `/fields/FLD-RE-07/#c-subfields-and-research-topics` |
| `SUB-RE-07-02` (Consolidate) | `/fields/FLD-RE-07/#c-subfields-and-research-topics` |
| `SUB-RE-07-03` (Consolidate) | `/fields/FLD-RE-07/#c-subfields-and-research-topics` |
| `SUB-SE-01-01` (Consolidate) | `/fields/FLD-SE-01/#c-subfields-and-research-topics` |
| `SUB-SE-01-02` (Retire) | `/fields/FLD-SE-01/#c-subfields-and-research-topics` |
| `SUB-SE-01-03` (Consolidate) | `/fields/FLD-SE-01/#c-subfields-and-research-topics` |
| `SUB-SE-01-04` (Consolidate) | `/fields/FLD-SE-01/#c-subfields-and-research-topics` |
| `SUB-SE-01-05` (Consolidate) | `/fields/FLD-SE-01/#c-subfields-and-research-topics` |
| `SUB-SE-02-01` (Consolidate) | `/fields/FLD-SE-02/#c-subfields-and-research-topics` |
| `SUB-SE-02-02` (Consolidate) | `/fields/FLD-SE-02/#c-subfields-and-research-topics` |
| `SUB-SE-02-03` (Consolidate) | `/fields/FLD-SE-02/#c-subfields-and-research-topics` |
| `SUB-SE-02-04` (Consolidate) | `/fields/FLD-SE-02/#c-subfields-and-research-topics` |
| `SUB-SE-03-01` (Consolidate) | `/fields/FLD-SE-03/#c-subfields-and-research-topics` |
| `SUB-SE-03-02` (Consolidate) | `/fields/FLD-SE-03/#c-subfields-and-research-topics` |
| `SUB-SE-03-03` (Consolidate) | `/fields/FLD-SE-03/#c-subfields-and-research-topics` |
| `SUB-SE-03-04` (Consolidate) | `/fields/FLD-SE-03/#c-subfields-and-research-topics` |
| `SUB-SE-04-01` (Consolidate) | `/fields/FLD-SE-04/#c-subfields-and-research-topics` |
| `SUB-SE-04-02` (Consolidate) | `/fields/FLD-SE-04/#c-subfields-and-research-topics` |
| `SUB-SE-04-03` (Consolidate) | `/fields/FLD-SE-04/#c-subfields-and-research-topics` |
| `SUB-SE-04-04` (Consolidate) | `/fields/FLD-SE-04/#c-subfields-and-research-topics` |
| `SUB-SE-05-01` (Consolidate) | `/fields/FLD-SE-05/#c-subfields-and-research-topics` |
| `SUB-SE-05-02` (Consolidate) | `/fields/FLD-SE-05/#c-subfields-and-research-topics` |
| `SUB-SE-05-03` (Consolidate) | `/fields/FLD-SE-05/#c-subfields-and-research-topics` |
| `SUB-SE-05-04` (Retire) | `/fields/FLD-SE-05/#c-subfields-and-research-topics` |
| `SUB-SE-05-05` (Consolidate) | `/fields/FLD-SE-05/#c-subfields-and-research-topics` |
| `SUB-SE-06-01` (Consolidate) | `/fields/FLD-SE-06/#c-subfields-and-research-topics` |
| `SUB-SE-06-02` (Consolidate) | `/fields/FLD-SE-06/#c-subfields-and-research-topics` |
| `SUB-SE-06-03` (Consolidate) | `/fields/FLD-SE-06/#c-subfields-and-research-topics` |
| `SUB-SE-06-04` (Consolidate) | `/fields/FLD-SE-06/#c-subfields-and-research-topics` |
| `SUB-SE-06-05` (Consolidate) | `/fields/FLD-SE-06/#c-subfields-and-research-topics` |
| `SUB-SE-07-01` (Consolidate) | `/fields/FLD-SE-07/#c-subfields-and-research-topics` |
| `SUB-SE-07-02` (Consolidate) | `/fields/FLD-SE-07/#c-subfields-and-research-topics` |
| `SUB-SE-07-03` (Consolidate) | `/fields/FLD-SE-07/#c-subfields-and-research-topics` |
| `SUB-SE-07-04` (Consolidate) | `/fields/FLD-SE-07/#c-subfields-and-research-topics` |
| `SUB-SE-07-05` (Consolidate) | `/fields/FLD-SE-07/#c-subfields-and-research-topics` |
| `SUB-SE-07-06` (Retire) | `/fields/FLD-SE-07/#c-subfields-and-research-topics` |
| `SUB-SE-08-01` (Consolidate) | `/fields/FLD-SE-08/#c-subfields-and-research-topics` |
| `SUB-SE-08-02` (Consolidate) | `/fields/FLD-SE-08/#c-subfields-and-research-topics` |
| `SUB-SE-08-03` (Consolidate) | `/fields/FLD-SE-08/#c-subfields-and-research-topics` |
| `SUB-SE-08-04` (Consolidate) | `/fields/FLD-SE-08/#c-subfields-and-research-topics` |
| `SUB-SE-08-05` (Consolidate) | `/fields/FLD-SE-08/#c-subfields-and-research-topics` |
| `SUB-SE-09-01` (Consolidate) | `/fields/FLD-SE-09/#c-subfields-and-research-topics` |
| `SUB-SE-09-02` (Consolidate) | `/fields/FLD-SE-09/#c-subfields-and-research-topics` |
| `SUB-SE-09-03` (Consolidate) | `/fields/FLD-SE-09/#c-subfields-and-research-topics` |
| `SUB-SE-09-04` (Retire) | `/fields/FLD-SE-09/#c-subfields-and-research-topics` |
| `SUB-TF-01-01` (Consolidate) | `/fields/FLD-TF-01/#c-subfields-and-research-topics` |
| `SUB-TF-01-02` (Consolidate) | `/fields/FLD-TF-01/#c-subfields-and-research-topics` |
| `SUB-TF-01-03` (Retire) | `/fields/FLD-TF-01/#c-subfields-and-research-topics` |
| `SUB-TF-01-04` (Consolidate) | `/fields/FLD-TF-01/#c-subfields-and-research-topics` |
| `SUB-TF-01-05` (Consolidate) | `/fields/FLD-TF-01/#c-subfields-and-research-topics` |
| `SUB-TF-01-06` (Retire) | `/fields/FLD-TF-01/#c-subfields-and-research-topics` |
| `SUB-TF-01-07` (Consolidate) | `/fields/FLD-TF-01/#c-subfields-and-research-topics` |
| `SUB-TF-02-01` (Consolidate) | `/fields/FLD-TF-02/#c-subfields-and-research-topics` |
| `SUB-TF-02-02` (Consolidate) | `/fields/FLD-TF-02/#c-subfields-and-research-topics` |
| `SUB-TF-02-03` (Consolidate) | `/fields/FLD-TF-02/#c-subfields-and-research-topics` |
| `SUB-TF-02-04` (Consolidate) | `/fields/FLD-TF-02/#c-subfields-and-research-topics` |
| `SUB-TF-02-05` (Retire) | `/fields/FLD-TF-02/#c-subfields-and-research-topics` |
| `SUB-TF-03-01` (Retire) | `/fields/FLD-TF-03/#c-subfields-and-research-topics` |
| `SUB-TF-04-01` (Consolidate) | `/fields/FLD-TF-04/#c-subfields-and-research-topics` |
| `SUB-TF-05-02` (Consolidate) | `/fields/FLD-TF-05/#c-subfields-and-research-topics` |
| `SUB-TF-05-03` (Consolidate) | `/fields/FLD-TF-05/#c-subfields-and-research-topics` |
| `SUB-TF-06-03` (Consolidate) | `/fields/FLD-TF-06/#c-subfields-and-research-topics` |
| `SUB-TF-06-05` (Consolidate) | `/fields/FLD-TF-06/#c-subfields-and-research-topics` |

## Redirect implementation

- **Astro config (`Site/astro.config.mjs`):** `loadSubfieldRedirects()` reads the generated registry + `fields.json` parent map at config load and spreads 195 generated entries into `redirects:` alongside the pre-existing `/fields/` redirect. No hand-maintained redirect list exists anywhere.
- **Page generation:** `subfields/[id].astro` `getStaticPaths` filters migrated IDs (106 pages now generated: 69 claim-bearing + 8 Retain + 29 Uncertain); the `/subfields/` index and sibling lists filter identically (index total now 106), so no built page presents a migrated subfield as a destination except via the redirect stubs themselves. Field records-map links (I152) already target §C anchors for all 195 migrated IDs (scripted census: 195 anchor links, 106 standalone links).
- **Hosting behaviour — stated plainly:** these are **static meta-refresh stubs** (`<meta http-equiv="refresh" content="0;url=…">` with canonical link and `noindex`, the same mechanism as the pre-existing `/fields/` redirect verified in `dist`), **not HTTP 301/308 responses** — the site is statically hosted (GitHub Pages) and no server redirect layer exists. Browsers follow the refresh immediately (verified in browser, including after manual reload); crawlers receive the canonical target. No loops or chains are possible by construction: every target is a live field page (never another redirect), verified across all 195 stubs.

## Search and sitemap changes

- **Search:** builder search loop now skips migrated IDs. Subfield shard: **301 → 106 records** (migrated absent, all 106 live IDs present — verified in script and in-browser fetch); total search entries 3,019 → 2,824. Parent field records remain fully discoverable. Observed builder side-effect, disclosed: discovery-graph edges referencing migrated subfields are now reported as skipped (1,248) in the builder log — the discovery index no longer contains those nodes, consistent with exclusion; no validation failed because of it.
- **Sitemap:** the custom `sitemap.xml.ts` endpoint now filters migrated IDs from the same registry: **301 → 106 subfield URLs**, migrated absent, live complete. The `/subfields/` index URL itself remains listed.
- **Compare/Shortlist:** deliberately untouched this stage (shard still contains all 301 subfields; stored IDs still resolve there). Residual risk carried to the next stage, exactly as designed in I150 Part C: when Compare compatibility is addressed, stored/shared migrated IDs will need the warn-and-prune (or alias) decision D4; URL redirects do not fix ID-based resolution.

## Retain/Uncertain preservation

Scripted census: all 106 live subfield pages built with scope panels (0 missing); Retain 8 and Uncertain 29 explicitly present; browser-verified `SUB-PS-01-04` (special panel intact, URL unchanged) and Uncertain `SUB-PS-07-01` (live page, no-direct-claims panel). No protected file was edited.

## Validation results

| Check | Result |
| --- | --- |
| Route inventory | **195/195** redirect stubs present in `dist` with exact parent-anchor targets (0 problems); 106 live pages |
| Search/sitemap exclusion | Search shard 106 (0 migrated), sitemap 106 (0 migrated) |
| Production build | **PASS** — 2,827 pages (3,022 − 195 retired routes; redirect stubs generated by Astro config) |
| Navigation integrity | **PASS** — 121,168 links, 0 broken; 2,824 search records resolved, 0 broken |
| Regression suite | **PASS** — 27/27 (incl. R00b release integrity — `meta.json` restored to exact I147 bytes after builder date churn; publications downloads byte-identical) |
| Builder determinism | **PASS** — two consecutive builder runs byte-identical (67 content files + migration registry + search shard + meta) |
| Browser (desktop + 390px) | Consolidate `SUB-BI-02-03` → FLD-BI-02 §C (stable after reload); Retire `SUB-SE-01-01` → FLD-SE-01 §C; mobile `SUB-TF-01-05` → FLD-TF-01 §C with no overflow (375px); Retain/Uncertain pages live at original URLs; **0 console errors** |

Pre-existing failure note: `validate_website.py` was not re-run this stage (its single known pre-existing `meta.json` checksum error from I137–I152 is unchanged by design — meta bytes were restored, so its state is identical to I152); navigation integrity and the regression suite above are the operative gates.

## Remaining Compare/Shortlist compatibility risks

Unchanged by design (Stage 3B scope): Compare shard still lists all 301 subfields, so shortlisted/shared migrated IDs still resolve in Compare today; sitemap/search exclusion does not affect them. When Stage 3B removes/aliases them, the I150 D4 decision (warn-and-prune acceptance vs alias stubs) must be taken first. Redirect stubs preserve all URL-based references (bookmarks, external links, search-engine results) in the interim.

## Final Git state

- `HEAD` unchanged (`b5ae9a1`); no commit, push, staging or deployment.
- Tracked modifications: **31** = 27 pre-existing + I153 edits to `Site/src/pages/subfields/[id].astro`, `Site/src/pages/subfields/index.astro`, `Site/src/pages/sitemap.xml.ts`, `Site/astro.config.mjs` (`build_website_data.py`, `linkify-ids.mjs`, `fields/[id].astro` and `meta.json` carry their I152/I147 states plus I153 hunks in the first three).
- Total `git status --porcelain -uall` lines: **374** (31 modified + untracked incl. this report; generated `subfield_migration.json`/content/search files are gitignored builder outputs).
- Temporary backups/scripts and the local validation server (PID-tracked, verified stopped) were removed.

**Stop condition:** Stage 3A complete. Await explicit approval before Compare/Shortlist compatibility work or any retirement-adjacent change.
