# Iteration 155 — F-09 End-to-End Migration Integrity Audit

**Executive verdict: PASS WITH LIMITATIONS.** The Builder registry, generated migration JSON, routes/redirects, Search, Sitemap, Compare and Shortlist runtime all implement the same migration policy with exact expected counts on every surface. Limitations are presentation-level (meta-refresh rather than HTTP redirects — inherent to static hosting; shortlist header count includes orphan migrated IDs until pruned; discovery edges to migrated subfields are skipped by the builder) and do not affect destination correctness. **F-09 can be considered complete** subject to those limitations and the still-optional editorial review of the 29 Uncertain pages.

## Initial state and scope

`HEAD = b5ae9a1` (unchanged throughout); 32 tracked modifications carried into the audit. Read-only: no source, data, config or generated tracked file was modified (builder determinism was checked with `meta.json` backed up in `%TEMP%` and restored byte-exact; publications downloads verified byte-identical). Components inspected: `Scripts/build_website_data.py` (registry constants, search loop, F10 routes, migration dump), `Scripts/builder_compare.py`, `Scripts/builder_text.py` (scope/gloss derivation), generated `subfield_migration.json`, `Site/astro.config.mjs`, `Site/src/plugins/linkify-ids.mjs`, templates (`fields/[id]`, `subfields/[id]`, `subfields/index`, `sitemap.xml.ts`), `Site/src/scripts/compare.ts` + `shortlist.ts`, built `dist` output, and reports I149–I154.

## Registry and Builder consistency

- Single authoritative definitions: `_F09_CONSOLIDATED` (183) and `_F09_RETIRED` (12) frozensets in `build_website_data.py` (asserted disjoint, union 195), dumped sorted to `subfield_migration.json` with a `parents` map (195 entries). Generated JSON matches the builder sets exactly; parents match `fields.json` for all 195.
- Downstream consumers traced (grep-verified, no second manually maintained list found anywhere): builder search exclusion, builder F10 route remap, `builder_compare` shard exclusion, linkify plugin routing, field records-map template, subfield route/index/sibling filters, sitemap endpoint filter, `compare.ts` notice logic, Astro redirect generation — all read the one generated registry (or the builder constants directly).
- Partition is exact and complete: Consolidate 183 + Retire 12 + Retain 8 + Uncertain 29 + claim-bearing 69 = **301**, pairwise disjoint, covering the whole universe recomputed from `fields.json` + claim targets. No migrated ID has direct claims; no ID appears in two groups.

## Reconciliation table (expected vs observed)

| Category | Expected | Builder registry | Migration JSON | Live routes | Redirect routes | Search | Sitemap | Compare shard | Shortlist/runtime |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Consolidate | 183 | 183 | 183 | 0 | 183 | 0 | 0 | 0 | Notice + prune (0 valid) |
| Retire | 12 | 12 | 12 | 0 | 12 | 0 | 0 | 0 | Notice + prune (0 valid) |
| **Migrated total** | **195** | **195** | **195** | **0** | **195** | **0** | **0** | **0** | **Graceful degrade** |
| Retain | 8 | — | — | 8 | 0 | 8 | 8 | 8 | Fully valid |
| Uncertain | 29 | — | — | 29 | 0 | 29 | 29 | 29 | Fully valid |
| Claim-bearing | 69 | — | — | 69 | 0 | 69 | 69 | 69 | Fully valid |
| **Live total** | **106** | — | — | **106** | **0** | **106** | **106** | **106** | **Valid** |
| Universe | 301 | — | — | 106 | 195 | 106 | 106 | 106 | — |

Every migrated ID has exactly one parent destination (`parents` map, field-page §C anchor present on all 67 parents), and no migrated ID is exposed as an independent destination on any surface. `idTypes` subfield count (106) agrees with the shard; sibling lists in live Compare records contain zero migrated IDs.

## Routes and redirects

All 195 migrated URLs exist as static redirect stubs with the exact expected `…/fields/<FLD>/#c-subfields-and-research-topics` target (scripted census, 0 problems); all 106 live pages render real content (scope panel present, 0 problems); no chains (every target is a live field page, none a stub) and no loops by construction. Implementation is **meta-refresh (`content="0;url=…"`) with canonical + `noindex` — not HTTP 301/308** — the only redirect mechanism available on the static host, identical to the pre-existing `/fields/` precedent; this audit makes no HTTP-status claim. Browser-verified (I153 + I155 spot checks): migrated URLs land on the correct parent §C anchor and remain there after reload.

## Search, Sitemap, Compare, Shortlist

- **Search:** subfield shard = exactly the 106 live IDs (script + in-browser fetch agree); parent field records (67) remain discoverable; total search entries 2,824.
- **Sitemap:** 106 subfield URLs, 0 migrated (custom endpoint filters from the same registry); field URLs intact.
- **Compare:** shard + `idTypes` = 106 live; runtime spot-checks this audit: shared migrated-only and retire-only URLs show the consolidated notice with working parent links and prune cleanly; valid-only and claim-bearing URLs render normally with no notice; malformed IDs keep the generic not-recognised path; no parent substitution ever occurs.
- **Shortlist:** persisted-storage tests (real `localStorage` across reloads): mixed storage renders valid items in order with one consolidated notice; prune rewrites storage to exactly the valid IDs in original order and the notice does not recur after reload; only-migrated storage prunes to `[]`.

**Shortlist header-count limitation — explicit assessment (severity: Low).** With storage `[SUB-PS-01-04 (live), SUB-BI-02-03 (migrated)]`, the global header on a live page reads "2 / Shortlist: 2 of 6 maximum" (truthful about *stored* entries), while the Compare page count shows "(1 of 6)" (valid rendered items) beside the consolidated notice explaining the orphan and offering prune. Consequences: (1) on non-Compare pages the inflated count is unexplained, but indistinguishable from normal accumulation across pages and presents no dead destination (toggles for live records remain accurate); (2) orphan IDs count toward the 6-item maximum until pruned, so a historical shortlist already at capacity with migrated IDs would block additions with the existing "shortlist is full" announcement until the user visits Compare and prunes. This is cosmetic-to-minor-functional, self-healing via the designed prune path, and invents no false destination. A future fix (exclude migrated IDs from the header count, or auto-prune with notice) is optional polish, not an integrity defect — **not implemented here (read-only)**.

## Validation commands and results

| Check | Result |
| --- | --- |
| Full scripted census (registry/JSON/partition/routes/redirects/sitemap/search/Compare) | **PASS** — all counts exact (table above), 0 problems |
| Builder determinism | **PASS** — rerun byte-identical to the I154 state on 71/72 hashed outputs; sole delta is `meta.json` `generated` date (today), restored byte-exact from backup afterwards; publications downloads unchanged |
| Production build | **PASS** — 2,827 pages (expected) |
| Navigation integrity | **PASS** — 121,168 links, 0 broken; 2,824 search records, 0 broken |
| Regression suite | **PASS** — 27/27 |
| Browser (fresh session, persisted storage) | Header-count investigation + shared retire-only/valid-only/malformed cases pass as documented above; **0 console errors** |

`validate_website.py` was not re-run: its known single pre-existing `meta.json` error (I137–I154) is byte-identical in state (meta restored), and the operative gates above supersede it for this audit.

## Remaining inconsistencies and risks (ranked)

1. **Low — Shortlist header count includes orphan migrated IDs until pruned** (above). User-visible only as an unexplained count/capacity effect on non-Compare pages; fully explained and fixable on the Compare page.
2. **Low — Redirect type is meta-refresh, not HTTP 301/308.** Search engines and browsers follow it (canonical points at the §C target); link equity/behaviour differs from server redirects, which the static host cannot provide. Fragments of deep links to subfield-internal anchors are replaced by the §C fragment.
3. **Low — Discovery-graph edges to migrated subfields are skipped by the builder** (1,248 reported in builder log; discovery nodes 2,802). Consistent with exclusion from independent destinations; no surface presents them.
4. **Informational — 29 Uncertain pages remain live pending editorial review** (by design, I150 D-phase policy); they are fully functional, not a migration defect.
5. **Informational — `meta.json` generated-date churn** on any builder run (pre-existing builder behaviour), handled by restore; the I147 manifest hash sync is intact (R00b PASS).

No inconsistencies were found in registry counts, parent mappings, destinations, index membership, or runtime classification on any surface.

## Final Git state

- `HEAD` unchanged (`b5ae9a1`); no commit, push, staging or deployment; no tracked file modified by this audit (builder determinism outputs were restored/identical as documented; `dist` and generated outputs are gitignored).
- Tracked modifications: **32** (all pre-existing I137–I154).
- Total `git status --porcelain -uall` lines: **377** (32 modified + untracked incl. this report).
- Temporary scripts/backups and the local validation server (PID-tracked, verified stopped) were removed.

**Verdict restated: PASS WITH LIMITATIONS — F-09 is complete** (Stages 1–3B implement one consistent policy end-to-end; limitations above are presentation-level and documented). Await owner review; no F-10 work begun.
