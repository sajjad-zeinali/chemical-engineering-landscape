# 01 — Validator Inventory

Invocation trace (all four): **absent** from `.github/workflows/pages.yml`, `Site/package.json`,
`CONTRIBUTING.md`, `validate_website.py` (and its subprocess chain: freeze/term-gloss/tier3-gloss),
and every regression suite (current/15/96/99/101). Invocation is manual-only, documented
in each file's own docstring/`Run:` line; historical manual runs are recorded throughout
`Reports/` (I66–I88, I103, I106–I112 …). All four are **read-only** (zero file writes in code;
confirmed by AST/grep scan and by clean `git status` after today's runs).

## 1. `Scripts/validate_navigation_integrity.py` — 7,039 B, 165 lines (I50)

- **Purpose:** route integrity of the generated site. (1) Every internal href in `Site/dist`
  HTML resolves to an existing generated file. (2) Search template defines an explicit
  record-type→route map, and every record in every shipped search shard resolves through it to
  an existing page. (3) No href contains the misspelled segment `technologys/`.
- **Inputs:** `Site/dist/**` (HTML + `search-index/*.json` shards); template text at
  `Site/src/pages/search/index.astro` (line 87). **Output:** counts + defect list; exit 0/1.
- **Today:** substantive checks pass (164,944 links / 0 broken; 3,019 search records / 0 broken;
  0 `technologys` segments) but **exit 1** from 12 false "route map is missing prefix" errors —
  the template scan looks for literal prefixes in the `.astro` file, but I109 extracted the search
  script to `Site/src/scripts/search.ts` (`RECORD_ROUTES`), where the validator never looks.

## 2. `Scripts/validate_question_researcher_relevance.py` — 7,409 B, 172 lines (I66)

- **Purpose:** governance invariants for researcher presentation on question pages, in four
  levels: L1 no direct question evidence exists in the data model (no claim targets a question,
  no relation involves one, source-ID disjointness); L2 no topic/subfield-level faculty mappings
  (field-level only); L3 every listed researcher is mapped to the parent field with the governance
  explanation and a linked-publication count matching the profile rule; L4 zero-researcher fields
  render the honest empty panel and list nobody. Also guards against any "works on this question"
  language creeping in (V11).
- **Inputs:** `Site/src/data/{questions,topics,claims,links,pubs,publinks,relations,faculty}.json`
  + built `Site/dist` question pages. **Output:** V01–V11 check list; exit 0/1 (top-level execution).
- **Today:** **PASS 11/11** (0.6 s). Cited by the question page template comment
  (`questions/[id].astro:112`).

## 3. `Scripts/validate_faculty_topic_register.py` — 10,838 B, 202 lines (I67)

- **Purpose:** guard the internal-only faculty–topic candidate register
  (`Reports/ITERATION_67_GOVERNED_FACULTY_TOPIC_EVIDENCE/faculty_topic_candidate_register.json`,
  built by `build_faculty_topic_register.py` from Release 1.11): referential integrity vs current
  `Site/src/data`, unique mapping IDs, evidence/attribution rules, and — critically — **no mapping
  activated** (`active=false`, no human-review claims) and no public page presenting a
  faculty–topic relationship beyond exactly the activated set (F03/F04/F10).
- **Inputs:** I67 register JSON + `faculty/topics/pubs/publinks/links/questions` data + `dist`.
  **Output:** F01–F14 list; exit 0/1.
- **Today:** **13/14 PASS, exit 1**: F05 fails on one stale reference —
  `FTM-0012: no active link PUB-0107` (PUB-0107's link was demoted by the 1.12 governance
  amendments; the 1.11-era register was never regenerated). All activation/leakage guards pass.

## 4. `Scripts/validate_educational_layer.py` — 25,382 B, 407 lines (I37)

- **Purpose:** fail-closed validation of the public educational package (Layer 1.2): schema
  whitelist, exact promoted/fragment classification sets **hard-coded from the I23 contract**
  (deliberately independent of builder/transfer so a transfer error cannot redefine expectations),
  deferred-record exclusion, caveat strings (TEC-002/008/010), guide bodies + rendered HTML,
  search-shard educational text. Supports `--skip-dist`.
- **Inputs:** `educational-layer-1.2.json`, `Data/EducationalLayer/TRANSFER_MANIFEST.json`,
  `vocab.json`/`fields.json`, `Site/dist` (guides/technologies/shards). **Output:** per-item
  PASS/FAIL + `VERDICT`; exit 0 only if all pass.
- **Today:** **PASS, errors 0** (0.5 s).
