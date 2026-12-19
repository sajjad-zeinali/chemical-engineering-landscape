# 06 — Cross-site consistency review

Every surface reusing the affected labels/rules was inspected (Site src + release docs + generated payloads/downloads):

| Surface | Treatment |
|---|---|
| Researcher page (`faculty/[id]`) | Display-cap badge, new strength wording, rewritten limitation, empty-primary panel |
| Field researcher tables (`fields/[id]`) | Display-cap badge; strength label inherits derivation wording |
| Researcher index filter (`faculty/index`) | Confidence sets now use `display_confidence` (filter matches badges) |
| Publication context (`publications/[id]`) | Tier/confidence line uses `display_confidence` |
| Methodology (#faculty-tiers, #claim-status) | Derivation + cap rule + confidence-axis clarifications |
| About page confidence bullet | Aligned to cap rule |
| Shared badge hints (`publicLabels`) | Axis-neutral confidence hints; DIRECT_PRIMARY label derivation-stating |
| Downloads (`faculty-field-links.csv/json`) | Carry **both** recorded `confidence` and `display_confidence` (488 rows; 15 capped) — canonical values preserved for reuse |
| Search index shards | Still index canonical `confidence` facets (documented limitation below; page badges remain honest) |
| Claims pages / Evidence page | Already separated confidence/status/depth correctly — verified, unchanged |
| `STATUS_SEMANTICS.md` (release) + `DATA_DICTIONARY.md` | Stage-10 derivation semantics added; DIRECT_PRIMARY defined precisely |
| Field pages (all 67) | References panel two-group labelling applies corpus-wide (TF-01 verified no spurious group) |

**Leftover sweeps (0 hits in Site/src and release fields):** "Direct primary link", "High confidence denotes the strongest", "registry definition (target_id", "counts the 11 claims", "counts only claims whose target_id".

**Known retained inconsistencies (documented, not silently fixed):**
1. Frozen Phase-3 copies (`Global_Research_Taxonomy/fields/FLD-PI-03.md`, `FLD-PI-08.md`, root `Data/faculty/faculty.json` 168-primary lineage) retain superseded notes. Builder authority policy: release 1.11 is the sole website source; frozen copies untouched to respect `verify_freeze_checksums` (PASS). A future release should regenerate/sync frozen copies under governance, not ad-hoc edits.
2. Search facets index canonical confidence — a capped-Medium link still matches a "High" facet search. Fix requires index schema decision (defer; badges/pages/downloads are consistent).
3. `public_copy.internal_manifest_sha256` in the release manifest predates prior amendments and does not match the current manifest file (pre-existing; builder gate uses `files[]` hashes + self-hash file, both updated). Left untouched to avoid inventing semantics.
