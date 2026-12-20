# 01 — Responsibility Map

**File:** `Scripts/build_website_data.py` — **1,453 lines / 80,332 B**, 234 top-level statements,
only **6 top-level function defs** (`domains_of` 461, `ctx_of` 465, `parent_field_of` 474,
`rels` 485, `href_for` 500, `add_discovery_edge` 865). It is a sequential script, not a class
hierarchy: shared state is module globals, chiefly the `files` dict (loaded L56, mutated in
place by the hygiene passes, dumped L281, then read by every later section through derived
index dicts — `field_by_id`, `faculty_by_id`, `claim_status`, `links_by_*`, … built L383–455).

Already extracted (I62/I82/I84/I107/I101): `builder_io.ReleaseIO` (load/dump/verify gate),
`builder_text` (19 pure text/sanitise helpers), `builder_derived` (2 transforms, imported
mid-script L105/L110), `builder_compare.build_compare_index`, `builder_tier3.build_tier3_contexts`,
`release_counts.resolve_active_release`, `_hashing.sha256_file`. Entry contract: exit code +
output files only — **no consumer parses builder stdout** (grep-verified across the battery).

| # | Section (lines) | Responsibility | Inputs → outputs | Side effects |
|---|---|---|---|---|
| 1 | Setup + verify (1–87) | Resolve active release (fail-closed), checksum-verify all 125 manifest files, load 19 inputs into `files` | `Data/Releases/<id>/` → `files`, `release_manifest` | reads only; aborts on mismatch |
| 2 | Provenance hygiene (88–378) | In-place public-text sanitisation of `files` (pubs, relations, trends, verified-pub derivation), `institution_view`/`summary_view` derivations; dumps core `src/data` (L281), `field_status` (289), `audit_semantics` (338), `meta` (377) | `files` → mutated `files` + 4 dumps | writes src/data |
| 3 | Search index construction (379–780) | ~20 lookup indexes; per-record search entries incl. educational merge (L624); 5 small helper defs | mutated `files` → `index` list (3,019) | none (in-memory) |
| 4 | Search shards (781–835) | Split index per type, facet derivation; dumps `search-index/<type>.json` + manifest | `index` → 16 public files | writes public |
| 5 | Discovery graph (836–1100) | Nodes + labelled edges (`add_discovery_edge` def L865; relation labels/notes L885–920; per-entity edge building) | section-3 indexes + `files` → `discovery` | writes index + 13 edge shards |
| 6 | Field guides (1101–1228) | Orientation-guide + subfield-scope derivation; dumps `field_guides.json`, `subfield_scopes.json` | `files` + vocab lookups (L1119–1122) | writes src/data |
| 7 | Evidence + downloads (1229–1331) | Evidence shards (dump L1254); BibTeX/CSV/JSON exports incl. crosswalk parent-alias resolution (L1293) | `files` (+ `files["crosswalk"]`) → 5 shards + 14 downloads | writes public |
| 8 | Derived Markdown (1332–1366) | Quote front-matter scalars in field copies; field citations dump | release `fields/*.md` → `Site/src/content/fields/` | writes content |
| 9 | Term glosses (1367–1409) | Contextual gloss derivation → `term_glosses.json` | fields/vocab → dump | writes src/data |
| 10 | Compare/tier3 + manifest (1410–1453) | Calls extracted builders; assembles `website-data-manifest.json` (glob inventory); summary prints | dumps on disk → manifest | writes manifest |

Filesystem access is concentrated in `dump/dump_compact` (21 call sites) and the verify gate —
extraction boundaries that follow dump sites are therefore the natural seams (and the pattern
`builder_compare` already uses: read dumps back from `Site/src/data`).
