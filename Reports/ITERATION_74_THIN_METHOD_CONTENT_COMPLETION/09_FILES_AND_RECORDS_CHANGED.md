# 09 — Modified files and records

## Hand-authored
- `Data/Releases/CONTENT-RELEASE-1.11/config/vocabularies.json` — 19 method records: new `definition` + `educational` payload on MTH-035,036,037,038,039,040,041,042,043,044,045,046,047,048,049,050,051,053,055; `source_ids` enriched on 035,036,038,041,042,043,044,048,050,053,055 (recorded claim sources only). Names/aliases/kinds/verification_status untouched.
- `Data/Releases/CONTENT-RELEASE-1.11/STATUS_SEMANTICS.md` — Stage 11 section.
- `Data/Releases/CONTENT-RELEASE-1.11/RELEASE_MANIFEST.json` + `MANIFEST_SELF_SHA256.txt` — re-hash (vocabularies.json, STATUS_SEMANTICS.md entries only).
- `Scripts/validate_term_glosses.py` — gloss inventory 51→70 per its documented re-audit procedure (EXPECTED_IDS/EXCLUDED_IDS/fingerprint + docstring).
- `Site/src/pages/methods/[id].astro` — vocab-panel guard (promoted-only suppression) + panel note wording.
- `Site/src/pages/technologies/[id].astro` — same guard parity.

## Generated (builder/build/validators — not hand-edited)
`Site/src/data/vocab.json`, `term_glosses.json` (70), search shards/index, discovery files, downloads; `Site/dist/` (3,005 pages); validator reports where regenerated.

## Untouched (verified)
Educational Layer 1.2 package + internal source, all field documents, claims/sources/publications/faculty/topics/questions/trends records, taxonomy, dependencies/lockfiles. Pre-existing I66–73 working-tree changes preserved.
