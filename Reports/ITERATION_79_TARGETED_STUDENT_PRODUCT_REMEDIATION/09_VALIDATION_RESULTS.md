# 09 — Validation and regression results

All checks run against the rebuilt site from the final I79 sources.
Complete outputs read (not tail-only), per I77/R06b lesson.

## Required suite

| Check | Result |
|---|---|
| `python Scripts/build_website_data.py` | PASS — release verified (125 files); search entries 3,003; discovery nodes 2,981, edges 14,818, skipped 0 |
| `cmd /c npm run build` (Site) | PASS — 3,006 pages built (one new: `/processes/`) |
| `python Scripts/validate_website.py` | **0 errors, 0 warnings** — 3,007 pages checked, 164,011 links, exit 0 |
| `python Scripts/regression_current.py` | **22/22 PASS**, exit 0 (R00–R10 incl. R06b, R08, R09) |

## Additional relevant validators

| Check | Result |
|---|---|
| `validate_navigation_integrity.py` | Initial run FAILed only with `search shard 'process' has no route-map entry` — expected for the new record type. Fixed by extending the validator's route resolution with an anchor-existence check mirroring applications (no check removed/weakened). Re-run: **OK** — 163,974 static links broken 0; 3,003 search records resolved, broken 0 |
| `validate_discovery_relationships.py` | PASS — nodes 2,981, edges 14,818, errors 0, warnings 0 |
| `validate_term_glosses.py` | PASS — 70 glosses intact, destinations resolve |

No pre-existing validation blockers were encountered in this suite. (The
long-standing `validate_phase3` freeze-checksum item documented since I73
was not run in this iteration and is unaffected by I79 changes, which touch
no frozen Phase-3 files.)

## Targeted acceptance evidence

| # | Criterion | Result |
|---|---|---|
| 1 | Display-confidence consistency (search + discovery) | Payload recomputation: capped edges 0×High / 30×Medium; faculty shard matches display sets for all 12 capped faculty (§03, evidence CSV) |
| 2 | AUT-014 / SUT-018 cases | Live: AUT-014 HIGH→No matches, MEDIUM→match, badge `MEDIUM`; SUT-018 MEDIUM→match (§03) |
| 3 | 10 PRC records render | Static + browser: 10 anchored cards, 10/10 definitions verbatim, topics correct |
| 4 | PRC searchability | Live: `PRC-003` → process first, anchor link; `steam reforming` → Industrial process group (PRC-001) |
| 5 | Field-doc PRC navigation | Built HTML: SE-01→#PRC-003, EN-05→#PRC-004, SE-04→#PRC-004 hrefs present; anchors exist |
| 6 | Applications/fields navigation intact | Applications page unchanged (9 cards, serving fields); link validator 0 broken |
| 7 | Mobile compare 390px | No page overflow (375=375); stacked cards; screenshot 02 |
| 8 | Desktop compare | 1280px table unchanged; screenshot 03; 768px contained scroll, no page overflow |
| 9 | SUB-PS-01-04 cross-reference | Rendered panel + FLD-PS-02 link verified (screenshot 04) |
| 10 | Derived-publication label | Live: “Publications by mapped researchers:” on FLD-SE-01 search card |
| 11 | DIF-C2 preservation | Census identical: 36 passages (§07) |
| 12 | Routes/links/regression valid | Validators above; page count 3,006 |

## Determinism

Builder rerun after the Astro build: SHA-256 identical for
`search-index.json`, faculty/process shards, `discovery-index.json`,
`vocab.json`, `links.json`, faculty-links download CSV, and
`website-data-manifest.json` (8/8 IDENTICAL). Release manifest SHA
unchanged (`8e05a27d…`).
