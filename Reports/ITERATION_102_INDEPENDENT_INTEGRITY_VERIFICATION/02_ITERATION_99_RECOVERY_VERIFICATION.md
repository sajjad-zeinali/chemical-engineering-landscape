# 02 — Iteration 99 preservation and recovery verification

## 1. The five hand-edited I99 files, inspected against HEAD

All diffs below are `git diff HEAD -- <file>` in this audit.

### `Scripts/build_website_data.py` (+39/−1, three hunks)

1. **Superseded-link exclusion (I95B-02).** `active_publinks` (line 397)
   gains `publication_id not in _SUPERSEDED_PUB_IDS`. The set is derived
   at line 97 (`exclude_superseded_publications(files)`, Iteration 71/81
   machinery) before first use — no new machinery, no hard-coded PUB-0166.
   The comment correctly limits the change to derived outputs and defers
   canonical publink cleanup to a future governed amendment.
2. **`sub_full` node field (I95B-06).** `_field_scope_full` is precomputed
   from the release fields’ `scope_design`; a discovery node gains
   `sub_full` only where the full text differs from the truncated `sub`
   (lines 827–845).
3. **FLD↔FLD symmetrisation (I95B-01).** `_related_fld_pairs` is built
   from the register’s `related_to` FLD→FLD pairs (lines 907–910); the
   relation-edge loop adds a reverse edge labelled “Related fields” with
   note *“Recorded in the other field's cross-references as a related
   field.”* only where `(to_id, fid)` has no reciprocal record. MTH/TEC/
   PRC/TOP relations are untouched, matching the documented semantics.

### `Scripts/builder_text.py` (+9/−1)

`short()` now returns the string unchanged when within budget; otherwise
it cuts at the last space inside the budget, strips trailing `,;:`, and
appends the ellipsis. Identifiers are therefore included whole or dropped
whole. This is the shared display-truncation helper, so the truncation
points in search titles/subs, field-guide details and question statements
all change together — confirmed in §4 below.

### `Site/src/pages/explore/index.astro` (+18/−4)

- Step-group headings carry `tabindex="-1"`; the Show-all handler calls
  `focus({ preventScroll: true })` on the group `<h3>` **before**
  disabling the button (I95B-04).
- New `scrollTrailIntoView()` (reduced-motion aware, mirroring the
  step-click handler) is called after render on `?path=` deep-link load,
  on popstate with a path, and after Start; plain `/explore/` still
  renders without scrolling (I95B-05).
- The current-node card paragraph gains `title="<sub_full>"` when
  `sub_full` exists; the canonical-page link is unchanged (I95B-06).

### `Site/src/pages/institutions/index.astro` (+1/−1)

The “Fields with no mapping” cell now renders
`((summary).fields_with_no_valid_mapping as string[]).join(', ')`,
matching the pattern already used elsewhere on the page (I95B-03).

### `Scripts/regression_iteration_99.py` (new, untracked)

See §2 — the recovery subject of this audit.

## 2. Recovery of `regression_iteration_99.py`

**Incident (as documented in I101 `01_…md`):** during Iteration 101 the
file was “briefly overwritten with a placeholder by a mistaken write; it
was immediately rewritten from the session-authored content (including
the chunk-search fix) and re-verified passing all 24 checks.”

### What a trustworthy baseline would require — and why none exists

- The file was created in I99 and never committed: it is untracked,
  `git ls-files` has no entry, `git log --all` has no history, so no Git
  blob exists for any version.
- Neither the I99 nor the I101 report records a hash, byte count or
  line count for the file. A full-text search of `Reports/` for
  `regression_iteration_99` finds only prose references (check counts
  and coverage descriptions).

**Therefore byte-identical recovery cannot be claimed, and this audit
does not claim it.** What can be verified — and was — is functional and
documentary completeness against three independent references: the I99
implementation report, the I99 validation report’s coverage inventory,
and the current I99 implementation behaviour.

### Current file state

- 8,079 bytes, 180 lines, SHA-256
  `920c90f8a690300d4275d461e7900f6e8f02169ff9035dea918c5e2bea0251c8`
  (recorded here as the baseline for the next phase).
- Syntactically complete: module docstring, `check()` harness, ordered
  B01/B02/B06/dist sections, terminal failure summary and
  `ALL ITERATION 99 CHECKS PASSED` print. No placeholder text
  (case-insensitive search for “placeholder” is negative), no truncation,
  no TODO markers.
- The **chunk-search fix is present**: lines 156–164 concatenate the
  explore page HTML with every `Site/dist/_astro/*.js` chunk before
  asserting `preventScroll`, `tabindex`, `scrollIntoView` and `sub_full`.
  This matches both the I99 validation report’s explanation (“Astro
  extracts the page script to a minified chunk — assertions now search
  page + chunks”) and the I101 incident note’s “including the
  chunk-search fix”.

### Coverage mapping: documented inventory vs current code vs execution

Static count: 22 `check(...)` call sites; one site is inside a 3-field
loop (PS-03/05/06), so execution performs **24 checks**, exactly the
documented count. Independent re-run in this audit: **24/24 PASS**
(exit 0), against the current builder outputs and the existing
`Site/dist/`.

| I99 validation-report inventory item | Code location | Observed |
|---|---|---|
| All 67 trails = undirected register closure | lines 54–57 | PASS |
| PS-03/05/06 pinned individually | lines 59–62 (loop) | PASS ×3 |
| PS-01↔PS-02 hop both ways | lines 64–66 | PASS |
| EN-01 pinned | lines 70–72 | PASS |
| Zero duplicate edges; zero dangling endpoints | lines 79–85 | PASS |
| Register still 893 records | lines 87–88 | PASS |
| Reversed edges carry other-field note | lines 91–95 | PASS |
| `skipped_edges == 0` | lines 98–99 | PASS |
| PUB-0166 absent from nodes/edges and search shard | lines 100–120 | PASS |
| AUT-009 links PUB-0165 only | lines 104–106 | PASS |
| Release pubs unchanged (219, `superseded_by` intact) | lines 109–115 | PASS |
| `short()` word-boundary + identifier unit checks | lines 124–130 | PASS |
| No severed identifier in any node `sub` | lines 132–134 | PASS |
| EN-01 `sub_full` present, longer, contains FLD-EN-02 | lines 136–140 | PASS |
| Institutions cell joined, no concatenated IDs | lines 152–154 | PASS |
| Show-all `preventScroll`; focusable headings | lines 165–168 | PASS |
| Deep-link `scrollIntoView` ×≥2 in bundle | lines 169–170 | PASS |
| `sub_full` in built bundle | lines 171–172 | PASS |

Every documented assertion is present and passing against the current
implementation. Two cosmetic observations (not defects): lines 75–76
compute a `dups` list with `bucket.count(e)` that is immediately
overwritten by the correct `Counter` version on lines 79–80 — dead but
harmless code, consistent with an edited-then-restored file; and the
second `short()` identifier check is permissively phrased (whole-token
**or** clean drop), which still enforces “never severed”.

**Conclusion on recovery:** complete and consistent to the full extent
verifiable without a byte baseline. The residual risk is precisely
bounded: an unrecorded cosmetic difference (comment wording, dead code)
cannot be excluded, but no documented check, assertion or behaviour is
missing, weakened or altered.

## 3. I99 behaviour verified independently of the regression file

The regression suite was not taken on trust; its premises were recomputed
from the HEAD-vs-working-tree diffs (see §4) and the discovery validator
was re-run (`validate_discovery_relationships.py`: nodes 2,997, edges
15,127, errors 0, warnings 0).

## 4. Independent characterisation of the regenerated I99 outputs

Parsed comparison of HEAD vs working tree (this audit):

- **`discovery-index.json`:** nodes 2,997 → 2,997 (none added/removed);
  edges 14,952 → **15,127 (+175, 0 removed)**, all 175 additions are
  FLD→FLD “Related fields” reverses; `skipped_edges` 9 → **0**; no
  pre-existing edge payload changed; node `title` truncations 782,
  `sub` truncations 124, `sub_full` added on exactly 17 nodes.
- **Search shards:** claim 708 `title` truncations only; field 13 `sub`;
  question 74 `title`; topic 111 `sub` — all verified as pure
  word-boundary truncations (new text is a prefix of the old). Faculty
  shard: exactly **one** change — AUT-009 `rels.publications`
  `[PUB-0164, PUB-0165, PUB-0166]` → `[PUB-0164, PUB-0165]`.
- **`field_guides.json`:** structure and key sets identical (67 fields);
  1,075 string leaves differ, every one a word-boundary truncation
  (`detail` 906, `statement` 137, `description` 18, `assessment` 14) —
  **plus 7 integer changes the I99 implementation report does not
  mention**: `publication_count` decreases by exactly 1 in FLD-EN-02,
  FLD-MA-04, FLD-PI-05, FLD-RE-02, FLD-RE-03, FLD-SE-04, FLD-SE-06.
  Mechanism traced in `build_website_data.py` line 1186: the field-guide
  count is the distinct set of `pubs_by_faculty` IDs over the field’s
  faculty; PUB-0166’s sole link is AUT-009 (Primary, no exclusion flag),
  and AUT-009’s field links are exactly those 7 fields. Excluding the
  superseded duplicate therefore removes one distinct ID from each —
  scientifically the correct deduplication (survivor PUB-0165 remains),
  and covered by the I99 validation report’s summary phrase
  “superseded-link exclusion in derived indexes”. The separate faculty
  `publication_count` basis (line 190, `_verified_pubs` over all
  publinks) is unchanged, as the I99 report’s deferred-items note
  intended; `faculty.json` indeed shows no diff.
- **`website-data-manifest.json`:** exactly 7 `sha256` values updated,
  corresponding to the 7 regenerated files above; no schema, path or
  record-count changes.
- **Unchanged derived data** (not in the diff, as documented):
  `relations.json`, `publinks.json`, `pubs.json`, `faculty.json`,
  `Site/public/search-index.json` manifest, `meta.json`, all field
  documents and the canonical register (893 relations).

The I99 report sentence “the regenerated diffs in those files are
exclusively these boundary cuts” is therefore imprecise for
`field_guides.json` (qualification Q2). The underlying data is correct
and consistent with I95B-02’s intent; no scientific content was altered.
