# Planning Executive Summary — Chemical Engineering Research Landscape

**Stage:** Master planning only. No research content, faculty classifications, trend rankings, portfolio or website produced.
**Prepared:** 2026-12-12

## 1. Confirmed environment

- **Project root:** `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape`
- **Parent (read-only reference):** `D:\ChE_MSc_Selection`
- New project contains eight directories and **no files**: `Global_Research_Taxonomy/`, `Faculty_Research_Mapping/`, `Research_Trends/`, `Research_Opportunities/`, `Personal_Research_Exploration/`, `Data/`, `Scripts/`, `Reports/`.
- Runtime: Python 3.11.15 + openpyxl 3.1.5; Node v24.18.1; npm 11.16.0 via `cmd /c npm.cmd` (npm.ps1 blocked by execution policy).

## 2. Existing faculty data sources (verified)

| Source (exact path) | Key content |
|---|---|
| `D:\ChE_MSc_Selection\Faculty_Master_Database.xlsx` | 101 unique faculty IDs (UT 42/SUT 31/AUT 28); 219 unique publications (96 with DOI); 234 unique links = 219 primary + 15 co-author; 348 group/facility rows; 1,060 claim-evidence rows resolving to 176 distinct sources |
| `D:\ChE_MSc_Selection\professor_profiles\Professor_Profile_Metadata.xlsx` | 104 rows but 101 unique faculty IDs — UT-014/SUT-003/AUT-024 each have a pilot and a production row (production is canonical); all 104 file paths are stale (`C:\Users\AST\Desktop\...`) |
| `D:\ChE_MSc_Selection\professor_profiles\sources\Professor_Profile_Source_Register.xlsx` | 218 `PP-SRC-###` source records with URL, tier, verification status |
| `D:\ChE_MSc_Selection\professor_profiles\{UT,SUT,AUT}\*_profile.docx` / `.pdf` | ~101 structured narrative profiles with core areas, methods, applications, publications, traceability |
| `D:\ChE_MSc_Selection\professor_profiles\quality_control\*` | QC checklist and UT/SUT/AUT/pilot QC reports |
| `D:\ChE_MSc_Selection\01_Faculty_Overview_and_Screening.md`, `02_Source_Register.md` | Persian faculty tables and source URLs with verification statuses |
| `D:\ChE_MSc_Selection\phase2\03–05_Faculty_Profiles_*.md`, `09_Phase2_Source_Register.md`, `10_Stage2_Quality_Audit.md` | Detailed profiles and audit cross-checks |
| `D:\ChE_MSc_Selection\phase3\02_Research_Area_Taxonomy.md`, `Phase3_Decision_Analysis.xlsx` (`Candidate Pool` only) | 16 faculty clusters `C01–C16` as **seed crosswalk only**; all scores/relevance/shortlist excluded |

## 3. Proposed taxonomy

Nine domains and 67 fields, with subfields inside fields: **Foundations & Transport; Reaction Engineering & Catalysis; Separations & Unit Operations; Process Systems, Design & Control; Materials, Polymers & Product Engineering; Biotechnology, Pharmaceutical & Biomedical; Energy, Environment & Sustainability; Petroleum, Minerals & Heavy Industries; Emerging & Interdisciplinary Frontiers**. Scientific fields are kept separate from research topics/questions, methods, technologies, industrial processes, applications and scale levels; connections are explicit many-to-many edges. Established/traditional industrial areas are included on equal terms with emerging ones; the parent `C01–C16` clusters are crosswalked, not inherited.

## 4. Research methodology and evidence framework

Every field is investigated through a registered search (databases, exact queries, dates, screening), source tiers S1–S8, backward/forward citation chasing, and industrial/dataset searches. Claims are atomised into six controlled types, each linked to sources with DOI/URL/year/access date/locator; numbers carry units, basis and window; derived values and interpretations are labelled. Three time strata (foundational / ~5–10 years / latest) prevent recency bias. Conflicts are registered, not silently resolved. `NO_CITABLE_DATA_FOUND` replaces invented values. Crossref verification, duplicate detection and a claim-level citation rule enforce traceability.

## 5. Faculty integration strategy

Read-only extraction into `Data/derived/`; normalise languages, evidence classes and IDs; resolve stale paths by Faculty ID; map each of 101 faculty to `PRIMARY` / `SECONDARY` / `OCCASIONAL` / `UNVERIFIED` fields using publication-backed evidence, with evidence strength and confidence. Department names and self-descriptions are insufficient. Personalized Phase 3 columns are blacklisted automatically. Every classification links to publication/source IDs; gaps remain explicit.

## 6. Data and website architecture

Markdown+front matter for narrative content; JSON for entities and registries; JSONL for claims and edges; scripts for extraction/validation/indexing. Website: **Astro static output** with TypeScript islands, build-time data imports, client-side global search and faceted filters, entity navigation, evidence drawers, labelled charts from validated data, optional graph with fallback; dark minimal theme, accessible and responsive; deploy as static `dist/`. No backend and no runtime database.

## 7. Four-phase execution

1. **Taxonomy & knowledge** — freeze taxonomy v1, build vocabularies and field content, source/claim registers, coverage audit.
2. **Faculty mapping & global trends** — derived layer, evidence-based mapping, multi-dimensional trend datasets, dataset/ML opportunity notes.
3. **Synthesis & QA** — integrate, validate schema/integrity, resolve inconsistencies, register gaps, freeze data release; declare authority hierarchy.
4. **Website** — static implementation of the fixed capability list, validation, deployment instructions.

Gates G1–G4 correspond to phase completion. Routine decisions are autonomous; only the batched questions in `DECISIONS_AND_OPEN_QUESTIONS.md` §4 are escalated. Deliverable 4 remains deferred with forward-compatible IDs only.

## 8. Critical dependencies and issues before Phase 1

1. **Handoff of planning documents into the project directory — complete** (see §9). All eight documents are in place.
2. **Owner answers for Q1 (source access) and Q2 (adjacent-discipline boundary)** only; Q3–Q9 were closed by architect default and do not require escalation. Neither Q1 nor Q2 blocks the start of Phase 1; Q2 must be resolved before Gate G1 freezes taxonomy v1.
3. **Read-only access to parent files** must remain true; all extraction writes inside the new project.
4. **npm shim workaround** (`cmd /c npm.cmd`) must be used when implementation begins.

Key risks: personalization leakage (R1), fashion/recency bias (R2), source-access blocks (R3), citation fabrication (R4), publication-count fallacy (R5), uneven faculty evidence (R6), homonym errors (R7), stale paths (R9), taxonomy drift (R10), effort creep (R13).

## 9. Files produced in this planning stage

The eight deliverables were initially staged in `C:\Users\AST\.opencode\plan\Chemical_Engineering_Research_Landscape\` because Plan mode restricted writes. **They have now been transferred into the actual project** at `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape\`:

- `PROJECT_MASTER_PLAN.md`
- `RESEARCH_METHODOLOGY.md`
- `GLOBAL_CHE_TAXONOMY_DESIGN.md`
- `FACULTY_DATA_INTEGRATION_PLAN.md`
- `DATA_AND_WEBSITE_ARCHITECTURE.md`
- `RISKS_AND_QUALITY_CONTROL.md`
- `DECISIONS_AND_OPEN_QUESTIONS.md`
- `Reports/PLANNING_EXECUTIVE_SUMMARY.md`

The two temporary inspection scripts (`inspect_xlsx.py`, `inspect_docx.py`) were **not** copied into the project; they remain only in the plan directory. No parent-project file was created or modified.

## 10. Parent project confirmation

No file in `D:\ChE_MSc_Selection` outside the new project was created, modified, renamed, moved or deleted. All parent inspection was read-only (directory listings, Markdown reads, openpyxl read-only workbook access and DOCX text extraction).

## 11. Readiness for Phase 1

**Ready after owner review.** The handoff is complete and all eight documents are in the project directory. The taxonomy design, methodology, evidence standards, vocabulary and QC rules are sufficient for Phase 1. Only Q1 (source access) and Q2 (adjacent-discipline boundary) remain genuine owner decisions; all other questions were closed by architect default in `DECISIONS_AND_OPEN_QUESTIONS.md` §4. Neither blocks the start of Phase 1 (Q2 is needed only at Gate G1). Phase 1 must not start before the owner reviews this master plan, as required by the brief.
