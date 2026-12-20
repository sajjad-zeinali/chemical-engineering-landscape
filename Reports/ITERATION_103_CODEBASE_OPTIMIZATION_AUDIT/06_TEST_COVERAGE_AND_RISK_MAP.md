# 06 — Test coverage and risk map

## 1. Test inventory (all passing at I102; spot re-runs at I103)

| Suite / gate | Checks | Type | Run by |
|---|---:|---|---|
| `validate_website.py` | ~30 report checks + §1–§8 incl. 164,981 links, 3,023 pages | Build gate (CI) | CI + manual |
| `verify_freeze_checksums.py` | 92 files + 19 script checksums + 17 amendments | Governance gate | CI via §1 delegation |
| `validate_discovery_relationships.py` | graph errors/warnings | Validator | Manual (0.32 s) |
| `regression_iteration_15.py` | 25 | Current-release semantics (counts, DOI, labels) | Manual |
| `regression_iteration_96.py` | 13 | Discovery/method-registration | Manual |
| `regression_iteration_99.py` | 24 | I99 behaviours (symmetry, PUB-0166, truncation, dist) | Manual |
| `regression_current.py` | 27 | Release-generic invariants (R00–R11) | Manual |
| `regression_iteration_101.py` | 17 (incl. 6 negative fixtures) | Validator/manifest reconciliation | Manual |
| `validate_term_glosses.py` | 51-entry inventory | Subprocess guard | In website gate |
| `validate_tier3_glosses.py` | 6 approved + 4 rejected | Subprocess guard | In website gate |
| `transfer_release_1_12.py --verify-only` | 133 + 125 hash checks | Transfer gate | Manual / release time |
| Standalone, not in default battery | `validate_navigation_integrity` (route integrity, Iteration 50), `validate_question_researcher_relevance` (Iteration 66), `validate_faculty_topic_register` + `build_faculty_topic_register` (Iteration 67 register), `validate_educational_layer` (invoked by educational transfers), `validate_phase1/2/3` (frozen lineage) | Historical/purpose gates | Manual, by design |

Standalone regression total: **106 checks**. Every critical module
below has at least one behavioural test; the gaps are of *automation*
(C-01: none of the five suites runs in CI) and *directness*, not of
existence.

## 2. Critical-functionality → coverage map

| Critical function | Primary coverage | Secondary / defence-in-depth | Gap |
|---|---|---|---|
| Release checksum gate (builder) | Builder `verify_release` (fail-closed abort) + transfer 1.12 verify | Website §2b; regression-current R00b | None identified |
| Freeze governance | `verify_freeze_checksums` (categories, amendments, script checksums) | Website §1 delegation; regression-101 F03 fixtures (tampered script, invalid amendment) | None |
| Derived-data integrity | Website §2 (142 manifest hashes) | Regression-15/current count recomputation | None |
| Route/link integrity 3,023 pp. | Website §4 | `validate_navigation_integrity` standalone (D-02 overlap) | CI runs §4 only — acceptable, documented |
| Discovery symmetry (I99) | Regression-99 B01 (all-67 closure) + discovery validator | Regression-96 hop checks | Live-graph behaviour beyond static asserts: covered by I99 browser evidence, not automatable cheaply |
| Superseded-publication exclusion | Regression-99 B02 + regression-101 F02 fixture | Website publication-page count (218) | Field-guide count consequence (I102 Q2) has no dedicated assert — add one if C-04 touches builder spots |
| Truncation (`short()`) | Regression-99 B06 unit + census | Website spot checks | None |
| Gloss inventories (51 + tier-3) | Term/tier-3 validators in gate | Regression-101 F05 wiring assert | None |
| Educational layer 1.2 | `validate_educational_layer` (via transfers) | Transfer 1.12 edu-hash gate | Not in default battery/CI — run manually at release time (documented) |
| Faculty-topic register (I67) | Its builder + validator pair | Page render (`faculty_topics.json`) | Not in default battery; register is internal-only — risk accepted since I67 |
| Client JS (compare/search/explore) | Dist-string assertions in regression-99/current; website §5/§6 | I99 live browser verification (one-off) | **Weakest area:** no DOM-level automated tests; inline-script extraction (C-07) is the prerequisite for any future jsdom-style tests |

## 3. Fragile tests and redundant tests

- **No redundant suite was found** in the sense of duplicate purpose:
  15 (semantics), 96 (discovery registration), 99 (I99), current
  (release-generic), 101 (validator reconciliation) partition the
  behaviour space. The only true overlap is website §8 ⊂ regression-15
  spot checks (C-05 — intentional dual surface, keep).
- **Fragility risks to respect during cleanup:**
  - Regression-99/101/current assert on **built `dist/` chunks and
    pages**; they fail spuriously if `Site/dist/` is stale (I102 limitation).
    Any cleanup iteration must rebuild before judging failures.
  - Regression-101 fixtures write only to temp dirs (verified) — safe
    to re-run freely; regression-15/99 assert exact counts (218 pubs,
    893 relations) that must move only via governed release amendments.
  - `transfer_release_1_11 --verify-only` **must keep failing** (F01);
    a future “fix the red test” instinct would falsify history. It is
    documented in the addendum and in `04_…md` here.
  - Freeze-pinned scripts (`validate_phase3`, archive) are themselves
    checksummed test/governance code — editing them is a governance
    act, not a refactor.

## 4. High-risk cleanup areas (gate accordingly)

1. **`build_website_data.py` internals** — sole generator of 76 files;
   any extraction (C-03, optional modularisation) requires the
   byte-identical hash gate over all generated files before/after.
2. **JSON payload shapes** (C-06) — discovery/search/compare schemas
   are consumed by inline scripts with no contract tests beyond dist
   string asserts; needs new completeness assertions + live checks.
3. **`builder_text` sanitisation** — public-vocabulary hygiene for
   published pages; regressions R11/current + regression-15 label
   checks are the guard.
4. **CI workflow** (C-01) — additive only; prove with a real run.
5. **Anything freeze-pinned** — excluded entirely (see guardrails in
   `07_…md`).

## 5. Scientific-integrity coverage statement

Cleanup risk to science is concentrated in data paths, and every data
path is hash-gated at three lifecycle points (builder, transfer,
website §2b) plus count-recomputed by two independent suites. No
recommendation in this audit touches canonical records, attribution,
faculty mappings, relations or taxonomies; the only science-adjacent
code changes proposed are the builder release-ID derivation (C-03,
output-proven identical) and payload sharding (C-06, separately scoped
with new assertions). Release-governance mechanisms (freeze manifest,
amendments, transfer pins, self-hashes) are preserved without
exception in every roadmap step.
