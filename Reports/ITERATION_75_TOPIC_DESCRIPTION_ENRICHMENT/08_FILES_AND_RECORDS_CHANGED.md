# 08 — Modified records and files

## Hand-authored
- `Data/Releases/CONTENT-RELEASE-1.11/taxonomy/topics.json` — `description` rewritten/light-edited on **247 of 248** topics (register CSV lists every before/after). Material: 210 · Light: 37 · Unchanged: TOP-PI-35. Per-domain: TF 18, RE 16, SE 30, PS 24, MA 39, BI 40, EN 25, PI 36 + 1 light (PI-37), EM 19. No other field of any record changed.
- `Data/Releases/CONTENT-RELEASE-1.11/RELEASE_MANIFEST.json` + `MANIFEST_SELF_SHA256.txt` — re-hash of `taxonomy/topics.json` entry only.

## Generated (builder/build)
`Site/src/data/topics.json`, search shards/index, discovery files, `Site/dist/` (3,005 pages), validator outputs where regenerated.

## Untouched
All other canonical records (fields, claims, sources, methods/vocab — I74 state preserved, questions, faculty, publications, trends), taxonomy structure, dependencies. Pre-existing working-tree changes preserved throughout.
