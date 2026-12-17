# Risks and Quality Control

**Status:** Standards and procedures for Phases 1–4. No audit has been executed in this planning stage.

---

## 1. Evidence quality standards

### 1.1 Claim types (controlled)

`VERIFIED_FACT` · `QUANTITATIVE_EXTRACTED` · `DERIVED` · `INTERPRETATION` · `ASSUMPTION` · `UNCERTAIN`. Definitions and extraction rules are in `RESEARCH_METHODOLOGY.md`, §3.

### 1.2 Evidence strength (controlled)

`DIRECT_PRIMARY` · `DIRECT_OFFICIAL` · `CORROBORATED_SECONDARY` · `SINGLE_SECONDARY` · `INFERRED` · `INSUFFICIENT`.

### 1.3 Source tiers

`S1` primary peer-reviewed · `S2` review · `S3` book/textbook · `S4` official institution/standards · `S5` government/inter-governmental · `S6` industrial/company/patent · `S7` scientific database/index · `S8` restricted science news. Note: these are **new-project** tiers and are not the parent project's `T1`/`T2` codes; a crosswalk is stored in `Data/registry/`.

### 1.4 Mandatory provenance

- Every important claim and every number has ≥1 source ID with title, type, year, URL/DOI and access date.
- A bibliography attached to a whole field is insufficient when individual claims need different evidence.
- **No fabricated citation, DOI, number, author, date or finding.** When nothing citable exists, write `NO_CITABLE_DATA_FOUND` for that specific sub-question.
- A filled field is **not** automatically a pass: it is accepted only with its supporting source (parent QC checklist precedent).
- Derived values carry their formula and input claim IDs; interpretations are labelled as such; assumptions are labelled and revisit-able.

### 1.5 Presentation honesty

- Distinguish publication trends / scientific developments / technological progress / industrial demand / commercial adoption in every D3 statement and chart.
- Publication counts are momentum signals only — never evidence of importance, maturity or quality.
- Established technologies, emerging technologies and speculative possibilities use different, explicit labels.
- Vendor claims are labelled `INDUSTRY_CLAIMED` unless independently corroborated.
- Absence of evidence is reported as absence, not as a negative finding.

## 2. Risk register

Likelihood/impact are qualitative (Low/Medium/High) based on verified conditions in the parent project and environment; they are triage aids, not measured probabilities.

| # | Risk | L / I | Mitigation | Owner decision? |
|---|---|---|---|---|
| R1 | Personalization leaks from parent Phase 3 into the global map (scores, relevance, shortlist) | M / H | Automated column blacklist; validation failure on blacklisted fields; no personalized vocabulary in content templates | Q7 (confirm exclusion) |
| R2 | Fashion/recency bias over-represents AI/ML/hydrogen and under-represents traditional unit operations | M / H | Taxonomy coverage checklist (`GLOBAL_CHE_TAXONOMY_DESIGN.md`, §8); explicit three time strata; no ranking by volume | No |
| R3 | Source access blocked (paywalls, anti-bot, 403/429 observed in prior work) | H / M | Prefer open authoritative sources; cache successful metadata; record access failures; use archived pages where legitimate; never use inaccessible sources as if read | Q1 (subscription access) |
| R4 | Fabricated or mismatched citations/DOIs | M / H | Crossref title/journal/year verification; DOI_NOT_AVAILABLE sentinel; link-check script; claim-level source links | No |
| R5 | Publication-count fallacy in D3 | M / H | Separate indicator dimensions; query/window metadata on every signal; chart labels; zero count-based "importance" language | No |
| R6 | Uneven faculty evidence misrepresented as uneven quality | H / M | Evidence-strength and confidence tiers with explicit meaning; coverage shown as coverage; no default cluster; unresolved stays unresolved | No |
| R7 | Wrong attribution (homonyms, dual affiliation, co-author papers) | M / H | Reuse parent homonym-rejection rule; affiliation + distinctive-publication check; `Publication Links.Association Type`; unresolved cases held | No |
| R8 | Mixed Persian/English data leads to inconsistent terminology | H / M | Canonical English vocabularies with aliases; original text preserved in `source_text`; terminology validator | Q5 (global-map source language) |
| R9 | Stale file paths in parent metadata | H / M | Re-resolve by Faculty ID and verified directory pattern; log unresolved; never trust path fields blindly | No |
| R10 | Taxonomy drift / unstable categories during research | M / M | Freeze taxonomy v1 at G1; change log with impact; IDs stable across renames; alias handling | Q2 (discipline boundary) |
| R11 | Website overengineering (graph, heavy framework, decorative charts) | M / M | Fixed capability list before coding; optional graph only if justified with fallback; Astro static output; content quality prioritized | Q4 (hosting only) |
| R12 | Parent project accidentally modified | L / H | Read-only scripts; output paths confined to new project; run manifest with source checksums | No |
| R13 | Effort creep from deep content across all fields | M / M | Content template with fixed required sections; no padding; saturation rule for searching; phase gates | Q3 (depth/length preference) |
| R14 | D4 started prematurely | L / H | Deferred deliverable has no content and no implementation task in Phases 1–4; only schema forward-compatibility | No |
| R15 | Toolchain friction (npm shim blocked by execution policy) | H / L | Use `cmd /c npm.cmd` for install/build; verify with a minimal scaffold before planning implementation tasks | No |
| R16 | Outdated time-sensitive data presented as current | M / M | Access dates on sources; dated-snapshot labels; refresh check before G3; no silent updates | Q8 (snapshot freshness) |
| R17 | Contradictory sources resolved silently | M / M | Contradiction register; preference hierarchy with retained losing claim; explicit "sources disagree" wording | No |
| R18 | Claim overstatement in prose ("proven", "always", "best") | M / M | Language scan; evidence-limited wording; independent phrasing review in Phase 3 | No |

## 3. Validation procedures

### 3.1 Automated (scripted, before each gate)

| Check | Procedure | Failure action |
|---|---|---|
| Schema validity | JSON parsed against `Data/config/schema.json` | Fix file; rerun |
| Referential integrity | Every `*_id` resolves; no dangling edges | Fix or retire ID properly |
| Duplicate detection | Normalised DOI/title/URL and ID uniqueness | Merge with provenance or reject |
| Citation completeness | Every `CLM-` reference resolves; every source has required metadata | Add source or downgrade claim |
| Blacklist scan | No personalized columns/terms in derived data or content | Remove before proceeding |
| Evidence-tier rule | `PRIMARY` links have publication-backed evidence | Downgrade tier |
| Vocabulary conformance | Methods/evidence classes/field IDs are canonical | Replace or add alias with definition |
| Chart-data link | Chart values exist in trend JSON with claim IDs | Rebuild chart data |
| Path safety | All script writes inside new project root; parent checksums unchanged | Abort run |

### 3.2 Human review (sampled, documented)

- Independent second-pass review of a sample of faculty field assignments; disagreements logged and resolved by evidence.
- Spot re-verification of high-impact claims and all numbers shown on the site.
- Two audits per research phase: coverage/balance audit and source-quality audit.
- Overstatement and terminology review of prose before freeze.
- Accessibility and data-vs-display review before deployment.

### 3.3 Acceptance gates

| Gate | Acceptance condition |
|---|---|
| G1 | Taxonomy v1 frozen; vocabularies and ID registry live; field template approved; coverage checklist passed; no source-less claims. |
| G2 | 101 faculty retained; tiers/evidence/confidence recorded; blacklist clean; trend dimensions separated; mapping QC report clean. |
| G3 | All automated checks pass; contradiction/gap register complete; data release frozen; authority hierarchy declared. |
| G4 | Static build passes validation; links/DOIs checked; accessibility reviewed; deployment instructions complete. |

## 4. Coverage and consistency checks

- **Taxonomy coverage matrix:** domains × required content sections; every field/subfield accounted for, with explicit gaps.
- **Faculty coverage:** all 101 IDs present; per-faculty evidence coverage reported descriptively; undocumented cases flagged, never silently omitted.
- **Dimension consistency:** a method appearing as a field must be justified by an `FLD-EM-*` record; an application appearing as a field must be reclassified as `APP`.
- **Overlap register audit:** each cross-listed field pair has a primary home, secondary tags and a rule; no contradictory primary homes.
- **Source-ID crosswalk:** every parent source ID used maps to a canonical `SRC-####`; no orphan aliases.
- **Time-stratum check:** each field document contains foundational, recent and latest material where the literature supports it; missing strata explained.
- **Terminology check:** one canonical term per concept; aliases searchable but not duplicated as entities.

## 5. Authority hierarchy (declare before Phase 3)

To prevent mixing corrected and obsolete versions across phases:

| Artefact type | Authoritative source in this project |
|---|---|
| Identifiers, counts, indicator numbers | `Data/registry/*.json`, `Data/faculty/*.json`, `Data/trends/*.json` (validated release) |
| Source metadata (titles, DOIs, URLs, dates, tiers) | `Data/registry/sources.json` |
| Interpretations, definitions, prose | Content Markdown in `Global_Research_Taxonomy/` with matching `taxonomy_version` |
| Faculty classification decisions | `Data/faculty/faculty_field_links.json` + `Reports/FACULTY_MAPPING_RATIONALE.md` |
| Open gaps and contradictions | `Reports/GAPS_AND_LIMITATIONS.md` + `claims.jsonl` contradiction links |
| Site display | Generated from the frozen data release only; the site never overrides data |

Superseded drafts are archived under `Reports/` with a date and reason; they remain searchable and are never silently overwritten. No phase's obsolete formulation is mixed into a later phase's authoritative artefact.

## 6. Conflict-resolution precedence

`S1` peer-reviewed > `S4/S5` official/institutional > `S2` review > `S6` industry > `S8` science news. Precedence is a preference, not erasure: the losing statement is retained in the contradiction register with its source and reason. If resolution is impossible, the text says so explicitly.

## 7. Boundaries of this document

This is a set of rules and checks, not an executed audit. Results appear in phase reports beginning with `Reports/FACULTY_QC_REPORT.md` and `Reports/PHASE3_QA_REPORT.md`.
