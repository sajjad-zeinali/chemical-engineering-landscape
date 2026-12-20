# Research Methodology

**Status:** Design of the research procedure for Phases 1–3. No field research has been conducted in this planning stage.

**Governing standard:** every important claim and numerical value must be traceable to a specific source; uncertainty is preserved, not hidden. Universally applicable across D1 (global map), D2 (faculty mapping) and D3 (trends/opportunities).

---

## 1. Research questions by deliverable

### D1 — Global map (per field and subfield)

1. Definition, scope and object of study; where the field sits inside Chemical Engineering.
2. Scientific fundamentals and governing concepts (conservation laws, transport, kinetics, thermodynamics, equilibrium, scale). The content must explain **mechanisms and causal relationships** — why a phenomenon occurs and how a change propagates — not merely name topics or list techniques. Governing assumptions and validity limits are stated with each explanation.
3. Important subfields and their internal structure.
4. Active research questions and current debates.
5. Academic/scientific applications and industrial applications/real use cases.
6. Technologies, equipment and processes; experimental, computational and analytical methods.
7. Representative industrial technologies and case studies.
8. Technical limitations and unresolved problems.
9. Recent developments and future research directions; foundational literature and key recent reviews/research papers.
10. Learning progression: introductory and advanced levels where appropriate.

### D2 — Faculty mapping (per faculty member)

1. Which fields/subsfields/topics are supported by actual publications and other credible evidence?
2. Which methods and technologies appear in that evidence?
3. Which specific publications support each classification?
4. Is the area primary, secondary or occasional/limited?
5. How does the work relate to global research directions (D1/D3), without any quality or preference ranking?
6. What is the evidence strength and what remains uncertain?

### D3 — Trends and opportunities

1. Which fields/topics show scientific momentum, and what kind of momentum (publication, citation, funding, conferences, patents, industrial adoption)?
2. What technological progress and industrial demand are documented?
3. What is the technology readiness/commercial maturity, and what barriers block implementation?
4. Which unresolved problems and data/dataset opportunities exist for experimental, computational, theoretical and data-driven work?

---

## 2. Source-selection framework

### 2.1 Source tiers (new project taxonomy)

These tiers are **specific to the new project** and must not be confused with the parent project's `T1`/`T2` source-type codes (parent `T1` ≈ official university page, `T2` ≈ Scholar profile). A crosswalk is stored in the derived layer.

| Tier | Category | Examples | Use rule |
|---|---|---|---|
| S1 | Primary peer-reviewed research | Original journal articles, conference papers with proceedings | Default evidence for factual, quantitative and "who did what" claims |
| S2 | High-quality reviews / meta-analyses | Review journals, annual reviews, systematic reviews | Map a landscape and find primary sources; verify load-bearing claims against S1 |
| S3 | Books and established textbooks | Springer/Elsevier/Wiley texts, standard reference works | Foundations, governing equations, terminology, historical development |
| S4 | Official institutional / research organisations | University pages, national labs, professional societies, standards bodies | Local facts, definitions, facilities, standards, official statistics |
| S5 | Government / inter-governmental reports | IEA, UN, EU, national energy/environment agencies, EPA-type bodies | Industrial demand, policy, scenarios, market and deployment data |
| S6 | Industrial / company technical sources | Technical reports, white papers, annual reports, process brochures, patents | Industrial technologies and case studies; label as vendor/industry-claimed unless independently corroborated |
| S7 | Scientific databases and indices | Crossref, OpenAlex, Semantic Scholar, Scopus/WoS (if licensed), PubMed, arXiv, Google Patents, databases of datasets | Discovery, bibliometrics, DOI verification; **counts alone are never evidence of importance or maturity** |
| S8 | Credible science communication / news (restricted) | Nature News, IEEE Spectrum, Chemical & Engineering News | Leads and context only; never sole support for a technical claim |

### 2.2 Inclusion and exclusion

**Include:** peer-reviewed material; authoritative institutional/governmental/industrial documents; sources with identifiable author/organisation, date and locator; sources retrievable or archived (e.g., Wayback Machine) at the time of use.

**Exclude as primary evidence:** uncited blogs, Wikipedia, undated lecture slides, AI-generated summaries, paywalled items that could not be read (record as "partial/inaccessible" instead), and any source whose authorship cannot be identified. S8 sources are leads only.

**Special care:** preprints are labelled `PREPRINT` and not treated as equivalent to peer-reviewed publications; retracted or corrected papers are flagged immediately; "2027" journal issues assigned in 2026 are handled as online-first/forthcoming (the parent project already documented this convention with specific DOIs).

### 2.3 Literature-search strategy (reproducible)

1. **Register the query.** For each field/subfield, store in `Scripts/` or `Reports/`: databases searched, exact query strings, filters, date of search, number of hits and screening decisions. This log is part of reproducibility.
2. **Build queries from the controlled vocabulary**, not ad-hoc words: field name + synonyms + subfield terms + method terms + application terms, joined with Boolean operators; include spelling variants (e.g., "fluidised/fluidized", "CO2/CO₂").
3. **Search in layers:** (a) one broad landscape query for reviews (S2) to map the field; (b) targeted queries for each active research question (S1); (c) backward citation chasing from key reviews and forward citation chasing from seminal papers; (d) targeted industrial search (S5/S6) for each industrial application; (e) dataset/ML search (S7) for D3.
4. **Screening:** title/abstract screen → full-text screen → include with a claim-extraction note. Record exclusions for borderline items and why.
5. **Saturation rule:** stop adding sources for a sub-question when two consecutive searches return no new, relevant, higher-tier sources; record the date and query. This prevents endless expansion without pretending completeness.
6. **Language:** the global map uses English-language sources as the default (owner decision Q5). Persian-language institutional material from the parent project is translated into English when used for local faculty facts, and the original URL is retained.

### 2.4 Source verification

- Resolve DOI through Crossref (`api.crossref.org`) and confirm title/journal/year match the cited source; never invent a DOI when the page lists none (the parent UT article pages commonly omit DOIs — record `DOI_NOT_AVAILABLE`).
- Check the publisher page or authoritative repository; verify that the claimed statement appears at the cited locator (section, page, table, figure).
- Check for retraction/correction notices for load-bearing sources.
- For vendor/industry claims, seek independent corroboration (peer-reviewed or government source); if none, label the claim `INDUSTRY_CLAIMED`.
- Detect duplicates by DOI, title normalisation and URL; merge only after confirming they are the same document.

---

## 3. Evidence extraction protocol

### 3.1 Claim types (controlled vocabulary)

| Type | Meaning | Example |
|---|---|---|
| `VERIFIED_FACT` | Directly stated in an authoritative source | "The process operates at X bar" (cited spec) |
| `QUANTITATIVE_EXTRACTED` | Number copied from a source with units/context | Conversion, yield, capacity, publication count |
| `DERIVED` | Calculated from extracted values | Growth rate, ratio, aggregated indicator |
| `INTERPRETATION` | Reasoned reading of evidence | "This indicates a shift toward electrochemical routes" |
| `ASSUMPTION` | Working assumption needed to proceed | Boundary choice for an adjacent discipline |
| `UNCERTAIN` | Conflicting/insufficient evidence | Two sources disagree; attribution unclear |

Each claim record stores: `claim_id`, `field/topic id`, `claim_type`, `statement`, `source_ids[]`, `locator`, `extraction_date`, `extractor` (agent/human), `confidence`, `notes`, `contradiction_ids[]`.

### 3.2 Extraction rules

1. One atomic claim per record. A paragraph with three facts becomes three claims.
2. Copy numbers with **units, definition, denominator, time window and source year**; never round invisibly or change basis.
3. Derived values store the formula and input claim IDs. They are never presented as directly measured.
4. Interpretations are labelled and linked to the evidence that motivated them.
5. When a source is inaccessible, record `NO_CITABLE_DATA_FOUND` for the specific sub-question. Never fill the gap with a plausible-sounding number.
6. If sources conflict, record both with their metadata and open a contradiction entry; do not silently choose one (see §6).

### 3.3 Quantitative-data handling for trends

- Separate **publication indicators** from **scientific developments**, **technological progress**, **industrial demand** and **commercial adoption**. Each indicator states its source, coverage, query and date.
- Normalise counts before comparison (same database, same query, same window); never compare a Scopus count with a Scholar count as if interchangeable (parent project already flags this error mode).
- Publication growth is a momentum signal only; it is **not** evidence of industrial importance, technology maturity or scientific correctness.
- Missing coverage is shown as missing; no interpolated or estimated series are presented as observed data.
- All chart data is generated from the stored indicator records by script, never hand-entered into the website.

---

## 4. Historical versus current coverage

Every field document maintains three explicitly labelled strata:

| Stratum | Window | Purpose |
|---|---|---|
| Foundations | Seminal and textbook material, any date | Define concepts, governing equations, historical development; retained even when old |
| Recent research | Approximately the last 5–10 years | Map the active research landscape and methods in current use |
| Latest advances | Most recent available (online-first, current-year conference and preprints clearly labelled) | Capture current direction without treating it as established |

Rule: recency is a lens, not a filter. A foundational paper is cited because it is foundational, not despite its age. A recent paper is cited for currency, not as proof of importance. Both are verified the same way.

---

## 5. Industrial-application research

1. For each claimed industrial application, identify: the process/technology, the sector, the scale (lab / pilot / demonstration / commercial), and the source type (S4/S5/S6).
2. Distinguish **documented commercial use**, **demonstration/pilot**, and **proposed potential use**. Vendor statements are labelled `INDUSTRY_CLAIMED`; peer-reviewed or agency corroboration upgrades the label.
3. Record barriers explicitly where the source gives them (cost, energy, corrosion/fouling, scale-up, regulation, supply chain, skills). If no barrier is documented, write "not documented in consulted sources" — not "none".
4. For technology maturity, prefer established public frameworks (e.g., TRL definitions) with the assigning source and date; never assign a maturity level by intuition.

---

## 6. Conflicting sources

1. Detect conflicts during extraction (different values, contradictory claims, attribution disputes, name homonyms).
2. Open a contradiction record: both statements, both source IDs, dates, scopes/definitions, and a note on why they differ (different definitions, different year, different system boundary, error).
3. Resolution order: primary peer-reviewed (S1) > official/institutional (S4/S5) > review (S2) > industry (S6) > science news (S8) — but this is a **preference, not automatic erasure**. The losing claim is retained in the contradiction register with its reason.
4. If resolution is impossible, the field document states the disagreement openly and uses wording such as "sources disagree; no citable consensus found".
5. Faculty attribution conflicts (homonyms, dual affiliation, wrong-paper attribution) are never resolved by guessing; the parent project's homonym-rejection precedent is reused, and unresolved cases remain unresolved.

---

## 7. Citation and provenance requirements

- Every content document has YAML front matter with `id`, `title`, `domain`, `fields[]`, `subsfields[]`, `topics[]`, `version`, `last_reviewed`, `source_count`, `status`.
- Inline claims reference `CLM-#####` IDs; the claim registry (`Data/registry/claims.jsonl`) maps each claim to source IDs; the source registry (`Data/registry/sources.json`) holds full metadata.
- A bibliography attached to a whole field is **not** sufficient for individual claims. Claim-level links are mandatory for important statements and all numbers.
- Source metadata required: `source_id`, `type` (S1–S8), `title`, `author/organisation`, `year`, `DOI` (or `DOI_NOT_AVAILABLE`), `URL`, `access_date`, `publisher`, `locator`, `verification_status`, `notes`.
- Website "show evidence" affordances display these fields. Broken DOI/URL resolution is a QC failure, not a cosmetic issue.

---

## 8. Reproducibility and change control

- Search logs, extraction notes and transformation scripts are versioned beside the data they produce.
- A decision/change log records taxonomy version changes, vocabulary additions and reclassifications with date and reason.
- Authority hierarchy (declared before Phase 3): JSON registries are authoritative for identifiers and numbers; Markdown content is authoritative for interpretation; the source register is authoritative for source metadata; older drafts are archived, never silently overwritten. See `Reports/PLANNING_BASELINE_2026-12-12/RISKS_AND_QUALITY_CONTROL.md`, §5.
- Scripts must be idempotent where possible and must write only inside the new project.

---

## 9. Quality-control procedures (method-level)

| Check | Method | Failure action |
|---|---|---|
| Unsupported claims | Automated scan of content for statements lacking a `CLM-` reference | Add source or remove/downgrade the claim |
| Citation completeness | Validate every source ID resolves and has required metadata | Fix registry or mark source unusable |
| Duplicate records | DOI/title/URL normalisation | Merge with provenance note |
| Incorrect classification | Re-check against publication evidence; sample audited by a second pass | Reclassify with rationale; log change |
| Outdated information | Compare access dates; re-check time-sensitive trend/data pages | Refresh or stamp as dated snapshot |
| Inconsistent terminology | Controlled-vocabulary validator | Replace with canonical term; record alias |
| Missing coverage | Coverage matrix (field × subfield × required sections) | Fill or explicitly list as gap |
| Overstated conclusions | Language scan for absolute/strong claims without support | Soften to evidence-limited wording |
| "Filled field ≠ PASS" | A populated record is accepted only with its supporting source | Reject field or mark `UNVERIFIED` |

Detailed standards, validation procedures and risk mitigations are in `Reports/PLANNING_BASELINE_2026-12-12/RISKS_AND_QUALITY_CONTROL.md`.
