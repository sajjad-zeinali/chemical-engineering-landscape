# Faculty Data Integration Plan

**Status:** Design of reuse of the existing professor-research project. No faculty classification has been performed in this planning stage.

**Binding rule:** the parent project at `<parent-project>` is read-only. All transformation output is written inside `<project-root>/Data\derived\`.

---

## 1. What was verified

Direct inspection confirmed 101 faculty records (UT 42, SUT 31, AUT 28 including watch-list record `W-AUT-016`), structured Excel workbooks, per-professor `.docx`/`.pdf` profiles, a profile-source register, and extensive Persian/English Markdown reports. Data quality is **uneven by design**: some profiles have detailed publication-backed evidence; others have declared areas with little or no retrievable publication evidence. This variation must be represented, not averaged away.

### 1.1 Count reconciliation (read-only verification, this handoff)

The apparently conflicting counts were investigated and **do not indicate lost or duplicated master data**. They count different entity types:

| Reported count | What it actually counts | Integration rule |
|---|---|---|
| 101 | Rows in `Faculty Overview` / `Research Profiles`; **101 unique Faculty IDs** (UT 42 / SUT 31 / AUT 28) | Canonical faculty set; no deduplication needed |
| 219 | Rows in `Publications`; **219 unique Publication Record IDs**; 97 distinct faculty have publication records (4 have none) | Canonical publication set; absence of a publication row is not absence of research |
| 234 | Rows in `Publication Links`; **234 unique (Publication, Faculty) pairs** = 219 `Primary` links + 15 `Co-author faculty (same publication)` links | One primary link per publication; co-author links are evidence of collaboration, **not** evidence of a primary research direction |
| 1,060 | Rows in `Evidence & Sources`; **176 distinct Source IDs** and 101 faculty IDs plus 8 university-level rows with a blank Faculty ID | Rows are **claim-to-source links**, not sources. Deduplicate to 176 canonical sources; route the 8 blank-faculty rows to university-level entities, not to a professor |
| 104 | Rows in `Pilot Profiles` metadata; **101 unique Faculty IDs**. UT-014, SUT-003 and AUT-024 each occur twice: once as a *pilot* profile (`professor_profiles/pilot/`) and once as the *production* profile (`professor_profiles/{UT,SUT,AUT}/`) | Deduplicate by Faculty ID; **production row is canonical** (its path is under `professor_profiles/<university>/` and it carries newer `PP-SRC-` IDs); retain the pilot row as a superseded alias |
| 218 | Rows in `Professor_Profile_Source_Register`; **218 unique `PP-SRC-` IDs** covering 101 professors | Canonical profile-source register. 156 of these are referenced from metadata; the other 62 are registered but unreferenced and are retained as registry entries, not discarded |
| 96 / 219 | Publications with a DOI | 123 publication records have no DOI; use `DOI_NOT_AVAILABLE` and verify/enrich via Crossref only on a title/journal/year match |

**Unresolved:** none of the above count differences remain unexplained. A separate open item is *semantic*: the parent workbook's evidence-class field contains combined values (e.g. `UNAVAILABLE / CONFIRMED / SUPPORTED`, `—`), which are mapped to the controlled vocabulary with an `UNMAPPED` fallback and the original string preserved (§4).

## 2. Authoritative source inventory (exact paths)

| Path | Sheets / parts | Observed structure | Role |
|---|---|---|---|
| `<parent-project>/Faculty_Master_Database.xlsx` | `Dashboard` (30×3) | Metric summary | Orientation only |
| same | `Faculty Overview` (102×21) | Faculty ID, University, Name, Rank, Department, Status, Official Profile URL, Scholar URL, ORCID, Scopus ID, Main Research Areas, Research Keywords, Research Group, Laboratory, Publication/Industrial/International/Graduate summaries, Evidence Coverage, Data Limitations, Profile File Reference | **Authoritative identity + summary table** (101 rows) |
| same | `Research Profiles` (102×21) | 8 dimensions (Research Areas, Research Activity, Depth/Coherence, Group, Facilities, International, Industrial, Supervision), each with detail + evidence status; `Source IDs` | **Authoritative classification-evidence table** |
| same | `Publications` (220×14) | Publication Record ID, Faculty ID, Name, University, Title, Year, Journal, DOI, Authors, Type, Research Topic, Publication Status, Source ID, Notes | **Authoritative publication records** (219 rows) |
| same | `Publication Links` (235×5) | Publication Record ID ↔ Faculty ID, `Association Type` (219 `Primary` + 15 `Co-author faculty (same publication)`) | Many-to-many faculty–publication evidence; **co-author links are not primary-direction evidence** |
| same | `Groups & Facilities` (349×17) | Group/lab names, equipment, experimental/computational capabilities, collaborations, projects, evidence status | Supporting context; many cells narrative or empty — **not** authoritative for classification alone |
| same | `Evidence & Sources` (1061×13) | Source ID, Faculty ID, dimension, claim description, evidence class, source type, title, URL, publication date, access date, verification notes | **Authoritative claim-to-source links**: 1,060 rows = 176 distinct source IDs; 8 rows are university-level with blank Faculty ID |
| same | `Read Me` (17×2) | Workbook documentation | Orientation only |
| `<parent-project>/professor_profiles\Professor_Profile_Metadata.xlsx` | `Pilot Profiles` (105×23) | Identity, scholarly metrics, Core Areas, Method Tags, Application Tags, recent/representative publication IDs, source IDs, limitation notes, profile file paths | Supplementary structured metadata: 104 rows but **101 unique Faculty IDs** (3 pilot/production duplicates: UT-014, SUT-003, AUT-024). **All 104 file paths are stale** (`<user-profile>/Desktop/...`; none use `<drive>:\`) |
| `<parent-project>/professor_profiles\sources\Professor_Profile_Source_Register.xlsx` | `Source Register` (219×10) | Source ID (`PP-SRC-###`), Professor ID, supported field/claim, title, URL, source type (`T1`/`T2`), access date, verification status, notes, disposition | **Authoritative profile-level source register** |
| `<parent-project>/professor_profiles\Faculty_Review_Tracker.xlsx` | `Faculty Review` (105×5) | Faculty ID, name, university, "Further Review?" | Workflow queue; informative only |
| `<parent-project>/professor_profiles\{UT,SUT,AUT}\*_profile.docx` and `.pdf` | ~101 pairs | Consistent sections: identity/rank/group, Scholar metrics table with access date and identity check, Research Keywords (Core Areas / Methods / Applications), Research Overview narrative, Three Most Recent Relevant Publications, Two Representative Publications, Traceability + limitations | **Narrative evidence**; the `docx` is the editable structured source and the `pdf` its rendered counterpart |
| `<parent-project>/professor_profiles\quality_control\*` | UT/SUT/AUT/Pilot QC + production reports, `QC_Checklist_Template.md` | Review outcomes and checklist rules | QC Procedure reference |
| `<parent-project>/01_Faculty_Overview_and_Screening.md`, `02_Source_Register.md` | Persian Markdown | Faculty tables with representative publications; source register with statuses | Context and source URL recovery; Persian → English translation required |
| `<parent-project>/phase2\03–05_Faculty_Profiles_*.md`, `09_Phase2_Source_Register.md`, `10_Stage2_Quality_Audit.md`, `11_Excel_Database_Build_Report.md` | Markdown | Detailed profiles, source register, audit | Cross-check only |
| `<parent-project>/phase3\02_Research_Area_Taxonomy.md` | Markdown | 16 clusters `C01`–`C16`, definitions, primary/secondary members, **personalized relevance labels** | Seed vocabulary + crosswalk (`GLOBAL_CHE_TAXONOMY_DESIGN.md`, §7) |
| `<parent-project>/phase3\Phase3_Decision_Analysis.xlsx` | `Candidate Pool` (102×19) | Faculty ID, areas, `Phase 3 Cluster`, `Primary Research Cluster`, `Secondary Research Clusters`, `Preliminary Relevance`, `Classification Confidence`, `Classification Rationale`, `Evidence References`, `Unresolved Ambiguities` | **Seed only:** cluster columns and rationale/confidence; blacklist relevance and all score columns |
| same | Other sheets: `Framework`, `Evidence Register`, `Professor Scores`, `University Scores`, `Initial Shortlist`, `Gap Register`, `Question Bank`, `Direct Contact Log`, `University Context`, `University Evidence`, `Read Me` | Personalized decision analysis, scores, shortlist, contact questions | **Excluded entirely** from the new project |

## 3. Reuse vs exclusion (blacklist)

**Reuse:** all 101 faculty identities and official profile URLs; research-area/keyword fields as *candidate* topics; publication records and links; evidence rows and source registers; profile-docx sections (Core Areas / Methods / Applications / Overview / publications / traceability); Phase 3 cluster IDs as a crosswalk seed; QC/checklist rules.

**Never import (blacklist):** `Preliminary Relevance`, `Priority Tier`, `Overall Score`, `Overall Band`, any `P1`–`P8` or `U1`–`U8` scores, `Initial Shortlist`, `Framework` weights, `Question Bank`, `Gap Register` (parent-personalized), supervisor-capacity or admission-probability claims. These encode the owner's personal decision process and would violate the owner-independence principle. The blacklist is enforced by an automated column filter in the extraction script, not by memory.

**Also excluded:** department-name-only classification, self-description-only classification, scholar-metric counts used as quality grades, and any inference of supervision availability.

## 4. Known data-quality findings and handling

| Finding | Handling |
|---|---|
| Mixed languages (Persian fields/reports, English taxonomy/profiles) | Translate Persian field values to canonical English terms in the derived layer; retain the original URL and original text in a `source_text` field. Never lose the source string. |
| Stale profile file paths (`<user-profile>/Desktop/...`) in `Professor_Profile_Metadata.xlsx` | Re-resolve by `Faculty ID` and known naming pattern under the verified `<parent-project>/professor_profiles\{UT,SUT,AUT}\` directories. Log unresolved paths; never copy from a path without verification. |
| Multiple overlapping source-ID systems (`U-UT-01`, `PP-SRC-###`, `T4-06`, `PUB-####`, `P3-S###`) | Build a source-ID crosswalk table mapping parent IDs to new canonical `SRC-####` IDs; keep all original IDs as aliases. |
| UT article pages lack DOIs; SUT/AUT partially have DOIs | Store `DOI_NOT_AVAILABLE` explicitly; enrich via Crossref only when a title/journal/year match is confirmed; never fabricate. Handle 2026-registered/2027-issue articles as online-first. |
| Evidence classes are free-text (`CONFIRMED`, `SUPPORTED`, `INFERRED`, `UNAVAILABLE`, etc., sometimes combined) | Map to a controlled vocabulary with an explicit `UNMAPPED` fallback; retain the original string. Combined statuses are split into separate dimension records. |
| Some `Groups & Facilities` cells are narrative, empty or partly templated | Treat as supporting context with the original evidence status; never the sole basis for a field classification. |
| Homonym / affiliation conflicts already flagged in the parent (e.g., Edrisi blue-hydrogen misattribution, Kariminia/Taghikhani dual affiliation) | Re-run homonym screening with affiliation + distinctive-publication checks; unresolved cases stay `UNVERIFIED`. |
| Uneven evidence coverage | Explicit confidence/evidence-strength tiers; no professor is assigned a default cluster to "complete" the table. |
| 1,060 evidence rows vs 176 distinct source IDs | Treat rows as claim-links; deduplicate sources by `Source ID` into `SRC-####`; keep every claim link. Never report 1,060 as "number of sources". |
| 234 publication links = 219 primary + 15 co-author | Use `Association Type`; co-author links support collaboration statements only, not a primary field assignment. |
| 104 metadata rows vs 101 faculty IDs | Deduplicate by Faculty ID; prefer the `professor_profiles/<university>/` production row over the `pilot/` row; keep the pilot version as an alias with its source IDs noted. |
| 8 evidence rows with blank Faculty ID (`General / university-level`) | Attach to university-level entities (`UT`/`SUT`/`AUT`) or domain-level claims; never assign to an arbitrary professor. |
| Only 97 of 101 faculty have publication rows | Record `NO_PUBLICATION_RECORD` as a coverage fact; do not infer the professor is inactive or classify by department. |
| 123 of 219 publications lack a DOI | Use `DOI_NOT_AVAILABLE`; enrich only on verified Crossref title/journal/year match; preserve official article URLs as the evidence link. |

## 5. Transformation pipeline (derived layer)

1. **Extract** — read-only openpyxl access to the parent workbooks; extract `.docx` text with a standard library (e.g., `python-docx`) into structured sections. Write raw extracts to `Data/derived/raw_extracts/` with a manifest of source path, sheet/section, extraction date and checksum. Deduplicate metadata by Faculty ID (production row over pilot row) and evidence by `Source ID` at extraction time; keep the originals for audit.
2. **Identity resolution** — join all records on `Faculty ID`; validate that IDs are unique and that university codes match; produce `Data/derived/faculty_identity.json`.
3. **Normalise** — canonical vocabularies for university names, ranks, evidence classes, source types, methods and field IDs; translate Persian values; keep aliases. Output `Data/derived/normalized_*`.
4. **Path resolution** — re-resolve profile file paths by ID/pattern; log failures.
5. **Deduplicate** — merge duplicate publication/source records by DOI and normalised title; keep all provenance IDs.
6. **Crosswalk** — parent source IDs ↔ canonical `SRC-####`; parent `PUB-####` ↔ canonical `PUB-####`; parent `C01–C16` ↔ new field/method IDs.
7. **Validate** — schema check, referential integrity, blacklist check, "no fabricated DOI" check, and count reconciliation against the verified values: 101 faculty IDs; 219 publication IDs; 234 links (219 primary + 15 co-author); 1,060 claim-evidence rows resolving to 176 distinct source IDs; 104 metadata rows resolving to 101 faculty IDs; 218 `PP-SRC-` sources. A mismatch against these *entity* counts fails the run; a mismatch against the *row* counts is expected and explained by §1.1.
8. **Publish** — final derived JSON files in `Data/faculty/`, `Data/publications/`, `Data/registry/`. The parent files are never written.

Scripts live in `Scripts/` and are idempotent. A run manifest records input paths, output paths and validation results.

## 6. Faculty-to-taxonomy mapping logic

### 6.1 Evidence hierarchy (strongest first)

1. Publication title/abstract/full text that directly demonstrates the topic (with DOI or verified URL) — `PUB`-backed.
2. Official university profile article listing with title/journal/year — `CONFIRMED`, no DOI.
3. Evidence register row with `CONFIRMED`/`SUPPORTED` class and a resolvable source.
4. Declared research area in an official profile or metadata with no supporting publication — `DECLARED_ONLY`.
5. Department name, group name, self-description or inference from a collaborator — **not sufficient alone**.

### 6.2 Assignment tiers

| Tier | Requirement | Representation |
|---|---|---|
| `PRIMARY` | ≥1 publication-backed evidence record for the field, plus coherence across the evidence set (depth/coherence dimension supports it) | `primary_fields[]` with per-field `evidence[]` and `confidence` |
| `SECONDARY` | ≥1 credible evidence record (publication-backed or confirmed source) for a meaningful distinct line, but not central | `secondary_fields[]`, evidence required, `confidence` |
| `OCCASIONAL` | Single paper, older work, declared-only area, or limited/incidental activity | `occasional_fields[]`, status `DECLARED_ONLY` / `LIMITED_EVIDENCE` |
| `UNVERIFIED` | Conflicting evidence, homonym/affiliation problem, or no citable data | `unverified_claims[]` with reason; **no field assigned by default** |

A professor may have multiple secondary fields. Multidisciplinary profiles are not compressed into one label. No professor is excluded from the database because of a topic mismatch.

### 6.3 Confidence and evidence strength (controlled values)

- **Evidence strength:** `DIRECT_PRIMARY` (publication with DOI/full text), `DIRECT_OFFICIAL` (official article listing), `CORROBORATED_SECONDARY`, `SINGLE_SECONDARY`, `INFERRED`, `INSUFFICIENT`.
- **Classification confidence:** `High` (specific, consistent, publication-backed), `Medium` (usable but partly inferred or limited), `Low` (unavailable/uncertain/conflicting). Low confidence never implies low research quality.
- Every field assignment stores: `field_id`, `tier`, `confidence`, `evidence_strength`, `evidence[]` (publication and/or source IDs), `rationale`, `unresolved[]`.

### 6.4 Topic/method/technology extraction

- From publication titles/abstracts, propose `TOP`, `MTH`, `TEC` candidates using the controlled vocabularies; each candidate must cite the publication ID that supports it.
- Machine-suggested candidates are labelled `PROPOSED` until reviewed; review is a separate pass with a logged decision.
- Co-authored publications use `Publication Links.Association Type`; a co-author link is not treated as evidence of a primary research direction for that co-author.

### 6.5 Missing-data handling

- Never fill an absent field with a plausible guess. Use `UNVERIFIED` / `INSUFFICIENT_EVIDENCE` / `NO_CITABLE_DATA_FOUND` exactly as defined in `RESEARCH_METHODOLOGY.md`, §3.2.
- Where the parent already flags a case as uncertain, retain that flag. Where this project disagrees with a parent classification, record both and the reason; do not overwrite the parent.
- Report missing-data rates per university as descriptive coverage information, never as a quality ranking.

## 7. Traceability and QC

- Every faculty field assignment links to ≥1 evidence record in `Evidence & Sources` or `Publications` (+ `Publication Links`); every evidence record links to a canonical source with URL, type and access date.
- QC checks: (a) filled field without supporting source → reject (`QC_Checklist_Template.md` rule: a populated field is not automatically a PASS); (b) invalid field ID → reject; (c) primary tier without publication-backed evidence → downgrade; (d) blacklisted column present → fail build; (e) homonym flag unhandled → hold; (f) counts not reconciled with parent → investigate before proceeding.
- A sample of assignments receives an independent second-pass review; disagreements are logged and resolved by evidence, not by majority.
- Deliverables at the end of this workstream: `Data/faculty.json`, `Data/publications.json`, `Data/faculty_field_links.json`, `Data/registry/sources.json`, `Data/registry/claims.jsonl`, `Reports/FACULTY_MAPPING_RATIONALE.md`, `Reports/FACULTY_QC_REPORT.md`.

## 8. Confirmation

No parent file is modified, renamed, moved or deleted. All scripts open parent files read-only and write only under the new project root.
