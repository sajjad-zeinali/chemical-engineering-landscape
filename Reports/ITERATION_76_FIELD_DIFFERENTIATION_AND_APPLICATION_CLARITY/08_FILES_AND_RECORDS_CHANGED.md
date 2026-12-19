# 08 — Exact changed records and files

## Hand-authored
- `Data/Releases/CONTENT-RELEASE-1.11/taxonomy/fields.json` — `scope_design` rewritten on 34 fields (list in `scope_register.csv`).
- `Data/Releases/CONTENT-RELEASE-1.11/config/vocabularies.json` — `definition` (+ mined `source_ids`) added to PRC-001…010, APP-001…009.
- `Data/Releases/CONTENT-RELEASE-1.11/STATUS_SEMANTICS.md` — Stage 12 section.
- `Data/Releases/CONTENT-RELEASE-1.11/RELEASE_MANIFEST.json` + `MANIFEST_SELF_SHA256.txt` — re-hash (3 entries).
- `Site/src/pages/applications/index.astro` — render definitions + lede/footer wording.

## Generated
Site data payloads (fields/vocab), search shards/index, discovery, downloads, `Site/dist/` build output.

## Explicitly unchanged
All field documents (incl. all 37 DIF-C2 passages), subfield names/records, topics (I75 state), methods/technologies, claims/sources/faculty/publications/trends/questions, taxonomy structure, dependencies. Pre-existing working-tree changes preserved.
