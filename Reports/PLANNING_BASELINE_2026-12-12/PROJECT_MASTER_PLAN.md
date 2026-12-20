# Project Master Plan — Chemical Engineering Research Landscape

**Document status:** Planning-stage deliverable. This document contains strategy and execution design only. It does **not** contain global research content, completed faculty classifications, trend rankings, or website code.

**Prepared:** 2026-12-12
**Project root (confirmed):** `<project-root>`
**Parent project (read-only reference):** `<parent-project>`

Supporting design documents: `RESEARCH_METHODOLOGY.md`, `GLOBAL_CHE_TAXONOMY_DESIGN.md`, `FACULTY_DATA_INTEGRATION_PLAN.md`, `DATA_AND_WEBSITE_ARCHITECTURE.md`, `RISKS_AND_QUALITY_CONTROL.md`, `DECISIONS_AND_OPEN_QUESTIONS.md`, `Reports/PLANNING_EXECUTIVE_SUMMARY.md`.

---

## 1. Purpose and scope

The project builds a structured, evidence-based understanding of the global research landscape of Chemical Engineering and presents it through a static interactive website. It must answer three questions:

1. **What** are the major fields and subfields of Chemical Engineering worldwide, what do they study, how do they work, and where are they applied?
2. **Who** is investigating what: what researchers worldwide are doing, and how faculty at UT, SUT and AUT contribute to those areas?
3. **What next:** which directions, technologies, unresolved problems and opportunities exist, and how can this support future MSc specialization, independent projects and publications?

### Critical principle (binding)

The global map is built **before and independently of** the project owner's personal interests. No field is ranked by personal preference; no "relevance", "fit" or "interest" score is assigned to any field, topic, professor or technology during Phases 1–4. The existing parent project contains personalized layers (Phase 3 scores, preliminary relevance labels, shortlist). Those layers are **excluded** from the global map and must not leak into it through dataset reuse (see `FACULTY_DATA_INTEGRATION_PLAN.md`, §3).

Deliverable 4 (Personal Research Exploration Portfolio) is **deferred**. Only the data structures needed to add it later are designed now; no content is generated.

## 2. Verified starting state

Facts below were verified by direct filesystem inspection during this planning stage, not taken from earlier documentation.

| Item | Verified finding |
|---|---|
| Working directory | `<project-root>` |
| New project structure | Eight directories exist and are **empty of files**: `Global_Research_Taxonomy/`, `Faculty_Research_Mapping/`, `Research_Trends/`, `Research_Opportunities/`, `Personal_Research_Exploration/`, `Data/`, `Scripts/`, `Reports/`. No pre-existing content to preserve or migrate. |
| Parent scale | 101 faculty records (UT 42, SUT 31, AUT 28 including one watch-list record); 219 publication records (96 with DOI); 234 publication links (219 primary + 15 co-author); 1,060 claim-evidence rows resolving to 176 distinct sources; 218 profile-source rows; 348 group/facility rows; 104 metadata rows resolving to 101 faculty IDs. See `FACULTY_DATA_INTEGRATION_PLAN.md` §1.1 for the reconciliation. |
| Parent data condition | Mixed structured (Excel), semi-structured (profile `.docx`/`.pdf` with consistent sections) and narrative (Persian Markdown reports) material. Evidence coverage varies substantially between faculty. |
| Runtime available | Python 3.11.15 with `openpyxl` 3.1.5; Node v24.18.1; npm 11.16.0 available via `cmd /c npm.cmd` (the `npm.ps1` shim is blocked by the local execution policy). This constrains but does not block a static-site toolchain. |

**Authoritative parent sources (exact paths):** see `FACULTY_DATA_INTEGRATION_PLAN.md`, §2, for the full table. Primary among them:

- `<parent-project>/Faculty_Master_Database.xlsx`
- `<parent-project>/professor_profiles\Professor_Profile_Metadata.xlsx`
- `<parent-project>/professor_profiles\sources\Professor_Profile_Source_Register.xlsx`
- `<parent-project>/professor_profiles\{UT,SUT,AUT}\*_profile.docx` / `.pdf`
- `<parent-project>/phase3\02_Research_Area_Taxonomy.md` and `Phase3_Decision_Analysis.xlsx` (seed vocabulary **only**; personalized columns excluded)

## 3. Deliverables and stage boundaries

| ID | Deliverable | In scope for this project | Explicitly not in scope now |
|---|---|---|---|
| D1 | Global Chemical Engineering Research Map | Comprehensive taxonomy; per-field and per-subfield deep content; methods, technologies, industrial processes, applications, research questions, limitations, foundational and recent literature, with claim-level sources | Writing the actual field content during planning; fashion-biased shortlists; superficial topic lists |
| D2 | Faculty Research Mapping | Faculty→field/subfield/topic links with primary / secondary / occasional tiers, publication-level evidence, uncertainty and evidence-strength flags | Rebuilding the professor database; classifying by department or self-description alone; importing personal scores/relevance |
| D3 | Global Research Trends and Opportunities | Multi-dimensional framework (scientific momentum, technology maturity, industrial demand, unresolved challenges, feasibility/data availability); separated indicators; identified datasets and ML opportunities | Final opportunity rankings; treating publication growth as maturity or importance |
| D4 | Personal Research Exploration Portfolio | Forward-compatible identifiers and relationships only | Any personalized ranking, recommendation, interest score, shortlist or content. Deferred until the owner has studied D1–D3. |

## 4. Content standard (binding)

- **Depth: DEEP.** Each field/subfield eventually combines foundations, engineering fundamentals, research literature, technologies and industrial processes, current research questions, applications/case studies and future directions, with introductory and advanced learning levels where useful. Diagrams, charts and quantitative data are used where they genuinely aid understanding — not as decoration.
- **Time horizon: CURRENT.** Three strata are maintained explicitly: (a) foundational knowledge and essential historical development; (b) research and technology over roughly the last 5–10 years; (c) the latest available advances. Older foundational work is retained on its own merits, never dropped for recency.
- **Sources: PRIMARY AND AUTHORITATIVE.** Peer-reviewed original research, high-quality reviews, books/textbooks, official institutional reports, government/inter-organisation reports, industrial technical reports and company publications where relevant. Reviews map the landscape; important claims are checked against originals. Every important claim and number carries traceable evidence (DOI, URL, year, source type, access date, locator where available). No fabricated citation, value or finding.

**Scope realism (without lowering the depth standard):** DEEP applies to *conceptual coverage* — every field must explain mechanisms, governing concepts, methods, technologies, applications, limitations and evidence — not to page count. Document length follows available documented evidence; no padding is added to simulate depth. Subfields with thin literature are treated inside the field document rather than becoming separate documents, and cross-field overlap is handled by links rather than repeated prose. The search saturation rule in `RESEARCH_METHODOLOGY.md` §2.3 bounds effort without asserting completeness. This keeps the 67-field map tractable while preserving genuine understanding.

## 5. Architecture at a glance

- The parent project stays **untouched and read-only**. A separate **derived layer** inside the new project holds normalized copies and transformation outputs; the original files are referenced, never edited.
- A relational but flat-file-friendly model separates scientific fields from methods, technologies, industrial processes, applications, topics, questions, publications, faculty, universities, sources and claims. See `DATA_AND_WEBSITE_ARCHITECTURE.md`.
- Long-form narrative lives in Markdown with YAML front matter; entities/relationships/config live in JSON; simple indicator tables may use CSV. Everything is under `Data/` and loadable at build time by a static site.
- Website: static, English, minimal/dark, local data, no backend, no online database. Stack recommendation and rationale in `DATA_AND_WEBSITE_ARCHITECTURE.md`, §6.

## 6. Four-phase execution plan

Routine research and implementation decisions are made autonomously inside each phase. Only the owner decisions listed in `DECISIONS_AND_OPEN_QUESTIONS.md`, §4 are escalated.

### Phase 1 — Global Research Taxonomy and Knowledge Development

| Aspect | Specification |
|---|---|
| **Objective** | Establish the comprehensive, owner-independent taxonomy and build the foundational knowledge base for each field and subfield. |
| **Activities** | Freeze taxonomy v1 (domains, fields, subfields, cross-cutting dimensions, overlap rules); build controlled vocabularies and stable IDs; define per-field content template; research and write foundational + recent + latest content; register sources and claims; add diagrams/charts where justified; run terminology and coverage checks. |
| **Deliverables** | `GLOBAL_CHE_TAXONOMY.md` (final taxonomy), vocabulary files, one content document per field/subfield, `Data/sources.json`, `Data/claims.jsonl`, taxonomy QC report. |
| **Dependencies** | Taxonomy design (this planning stage); source-access decision (owner question Q1 if subscription databases matter). |
| **Acceptance criteria** | Every domain/field/subfield has a definition, boundaries and at least one traceable source; traditional and industrial areas are represented alongside emerging ones; every important claim has a resolvable source ID; no personal preference language appears. |
| **QC** | Unsupported-claim scan; duplicate/overlap detection; citation resolution check; terminology consistency; "fashion bias" coverage audit; intro/advanced progression check. |
| **Risks / mitigation** | Source access limits → prioritize open authoritative sources and record access failures; scope sprawl → content template caps and a "stop rule" per field; taxonomy drift → change-control log with version numbers. |
| **Autonomy** | All routine field research, structure and wording decisions are autonomous. Only boundary questions about adjacent disciplines (Q2) are escalated. |

### Phase 2 — Faculty Mapping and Global Trends

| Aspect | Specification |
|---|---|
| **Objective** | Connect faculty evidence to the taxonomy and build the global trends/opportunities datasets. |
| **Deliverables** | `Data/faculty.json`, `Data/publications.json`, `Data/faculty_field_links.json`, `Data/trends.json`, `Data/opportunities.json`, mapping rationale register, trend-source register. |
| **Activities** | Build derived layer from parent Excel/profile files (no parent writes); normalize languages and evidence classes; resolve IDs and stale paths; verify DOIs via Crossref; map each faculty to primary/secondary/occasional fields with publication-level evidence; construct trend indicators from multiple source types; identify datasets and ML opportunities; document uncertainty. |
| **Dependencies** | Phase 1 taxonomy v1 and vocabularies; Python/`openpyxl` (verified); parent files read-only. |
| **Acceptance criteria** | All 101 faculty IDs retained; no classification rests solely on department/self-description; each primary classification cites ≥1 publication-backed evidence record; uncertain/undocumented cases carry explicit `UNVERIFIED`/`INSUFFICIENT_EVIDENCE` flags; no Phase 3 scores or relevance labels present; trend dimensions are separately labelled. |
| **QC** | Source-ID crosswalk validation; homonym/affiliation re-check; filled-field-is-not-a-PASS rule; inter-rater consistency sample; publication-count fallacy check; conflict log. |
| **Risks / mitigation** | Uneven evidence → explicit confidence tiers, never invented coverage; stale file paths → re-resolve from authoritative IDs; DOI gaps (UT articles) → mark missing, enrich only when verified; Crossref rate limits → cache and back off; personalization leakage → automated column blacklist. |
| **Autonomy** | Mapping logic and routine verification are autonomous; only decisions that would change the meaning of "primary" or the boundary of included disciplines are escalated. |

### Phase 3 — Research Synthesis and Quality Assurance

| Aspect | Specification |
|---|---|
| **Objective** | Integrate all outputs, verify completeness/balance, resolve inconsistencies and freeze website-ready data. |
| **Activities** | Cross-link fields ↔ methods ↔ technologies ↔ applications ↔ faculty ↔ publications; taxonomy balance audit; source-quality audit; duplicate and inconsistency resolution; gap/limitation register; schema validation and referential-integrity checks; freeze data release. |
| **Deliverables** | Integrated validated datasets, `Reports/PHASE3_QA_REPORT.md`, `Reports/GAPS_AND_LIMITATIONS.md`, frozen data release manifest. |
| **Dependencies** | Phase 1 and Phase 2 complete; authority hierarchy declared (see `RISKS_AND_QUALITY_CONTROL.md`, §5). |
| **Acceptance criteria** | No dangling IDs; every claim resolves to a source; every source has type/URL/access date; taxonomy coverage matrix reviewed; all unresolved items recorded, not silently resolved; data release passes schema validation. |
| **QC** | Independent validation pass; automated cross-reference checks; spot re-verification of high-impact claims; overstatement review. |
| **Risks / mitigation** | Late taxonomy changes → change freeze after this gate; conflicting sources → disagreement register; hidden gaps → coverage matrix. |
| **Autonomy** | All QA execution autonomous; owner is shown the gap register, not asked to routine-approve each fix. |

### Phase 4 — Interactive Website Development

| Aspect | Specification |
|---|---|
| **Objective** | Build the static website that explores the validated data and deploy it. |
| **Activities** | Scaffold static site; implement content collections from Markdown; load JSON data at build time; global search; faceted filters; field/subfield/topic and professor/field navigation; publication/source links; charts from actual data; optional knowledge graph only if justified; dark minimal responsive accessible UI; data-validation pre-build step; deployment instructions. |
| **Deliverables** | Site source in `Site/`, build output, `Site/README.md` with deploy instructions, `Reports/WEBSITE_VALIDATION_REPORT.md`. |
| **Dependencies** | Frozen Phase 3 data; Node/npm (verified). |
| **Acceptance criteria** | Site builds with no broken references; all displayed numbers trace to data files; search/filter/navigation work on a static host; dark-mode contrast and keyboard/ARIA checks pass; no backend or runtime database used. |
| **QC** | Data-vs-display spot checks; link/DOI checks; accessibility review; build-time schema validation; responsive sanity check. |
| **Risks / mitigation** | Overengineering → capability list is fixed before coding; graph complexity → optional and filterable, with graceful fallback; npm shim policy → use `cmd /c npm.cmd`. |
| **Autonomy** | All implementation decisions autonomous within the fixed capability list. Owner input only on hosting destination (Q4) if it affects build configuration. |

**Sequencing note:** Phase 2 does not begin until Phase 1 taxonomy v1 is frozen; Phase 3 begins after both research phases; Phase 4 begins after Phase 3 data freeze. Phase gates are review points, not repeated approval gates for routine work.

## 7. Decision rights

- **Autonomous:** source selection within the stated tiers, search strings, extraction formats, ID schemes, file formats, normalisation rules, routine classification decisions, wording, UI details, chart types, QC thresholds.
- **Owner input required:** only the small, batched set in `DECISIONS_AND_OPEN_QUESTIONS.md`, §4 (subscription source access, adjacent-discipline boundary, depth preference, hosting, language of global sources, deferred-portfolio placement, personalized-layer exclusion, snapshot freshness, gated-source citation policy).
- Recommendations are supplied with every question so that a decision can be made quickly; silence on a non-critical question means the recommended default applies.

## 8. Phase gates (definition of done)

| Gate | Condition to pass |
|---|---|
| G1 | Taxonomy v1 frozen; content template and source/claim registers live; coverage audit clean. |
| G2 | Faculty mapping complete with evidence tiers; trend datasets built with separated dimensions; no personalization artifacts present. |
| G3 | Integrated data passes schema + referential integrity; gap register complete; data release frozen. |
| G4 | Static site builds from frozen data; validation report clean; deployment instructions written. |

## 9. Parent project protection rules

**Never:** modify, rename, move, delete or reorganize any parent file; create a second professor database; copy personal scores/relevance into the new project; overwrite source registers.

**Always:** reference exact paths; read through transformation scripts that write only inside the new project; preserve original IDs and add crosswalk IDs in the derived layer; record any detected parent data defect in the new project's gap register without fixing it in place.

## 10. Proposed project organization

The eight existing directories are retained. Three small additions are recommended, each with a clear reason:

```
Chemical_Engineering_Research_Landscape/
  Global_Research_Taxonomy/     # taxonomy definition + per-field content (D1)
  Faculty_Research_Mapping/     # mapping rationale, evidence notes (D2)
  Research_Trends/              # trend analysis and indicator notes (D3)
  Research_Opportunities/       # opportunity framework (D3)
  Personal_Research_Exploration/# intentionally empty until owner authorizes D4
  Data/
    raw-reference/              # manifest + pointers to parent sources (no copied master DB)
    derived/                    # normalized faculty/publication extracts (from parent)
    registry/                   # sources, claims, vocabularies, IDs
    taxonomy/  faculty/  publications/  trends/  opportunities/
  Scripts/                      # extraction, validation and build-check scripts
  Site/                         # NEW: static website source (build output excluded)
  Reports/                      # phase reports, QA, gaps, validation
  PROJECT_MASTER_PLAN.md
  RESEARCH_METHODOLOGY.md
  GLOBAL_CHE_TAXONOMY_DESIGN.md
  FACULTY_DATA_INTEGRATION_PLAN.md
  DATA_AND_WEBSITE_ARCHITECTURE.md
  RISKS_AND_QUALITY_CONTROL.md
  DECISIONS_AND_OPEN_QUESTIONS.md
```

`Site/` is added because the website needs its own source tree separate from research content (reason: build configuration and assets must not be mixed with research documents). `Data/derived/` and `Data/raw-reference/` make the read-only-parent rule explicit and auditable. No other new directories are proposed.

## 11. Planning-stage limitations

This document deliberately contains **no** field content, completed professor classifications, trend results, opportunity rankings, personal recommendations or site implementation. Those are the outputs of Phases 1–4 and are produced only after the owner reviews this plan.
