# Evidence and Authority Policy — Integrated Phase 1–3 Knowledge Base

**Version:** 3.0 · **Date:** 2026-12-12 · **Applies to:** all data and reports in this project

## 1. Authority hierarchy (binding for Phase 4)

| Artefact type | Authoritative source |
|---|---|
| Identifiers, counts, indicator numbers | Validated JSON registries and derived datasets (`Data/registry/`, `Data/faculty/`, `Data/trends/`, `Data/taxonomy/`) |
| Source metadata (titles, DOIs, URLs, dates, tiers) | `Data/registry/sources.json` and `Data/registry/source_crosswalk.json` |
| Claim-level evidence links | `Data/registry/claims.jsonl` |
| Scientific interpretation, definitions, prose | Field Markdown in `Global_Research_Taxonomy/fields/` with matching `taxonomy_version` |
| Faculty classification decisions | `Data/faculty/faculty.json` + `faculty_field_links.json`, explained in `Faculty_Research_Mapping/FACULTY_MAPPING_RATIONALE.md` |
| Global trend claims | `Data/trends/trend_signals.json`, narrated in `Research_Trends/TREND_SYNTHESIS.md` |
| Open gaps and contradictions | `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json/.md` |
| Site display | Derived only from the frozen release; the site never overrides data |

Superseded drafts remain searchable. No obsolete formulation is silently mixed into a later authoritative artefact.

## 2. Source hierarchy (preference, not automatic erasure)

1. **Primary experimental / observational evidence** — peer-reviewed original research (S1), including DOI- or publisher-verified articles and the parent publication records with official URLs.
2. **High-quality systematic / authoritative reviews** — S2 reviews and meta-analyses; used to map landscapes and locate primary sources. Load-bearing claims are checked against S1 where possible.
3. **Textbooks and established reference works** — S3; authoritative for foundations, governing equations, terminology and historical development, retained regardless of age.
4. **Official institutional / government sources** — S4/S5 (standards bodies, agencies, IEA/EPA/UN/EU, university pages); authoritative for their own facts, statistics and regulations.
5. **Scientific databases and indices** — S7 (Crossref, OpenAlex, publisher pages); used for discovery and metadata verification. Counts alone are never evidence of importance or maturity.
6. **Industrial / vendor reports and patents** — S6; labelled `INDUSTRY_CLAIMED` unless independently corroborated by a higher tier.
7. **Preprints and preliminary findings** — labelled `PREPRINT`; never treated as equivalent to peer-reviewed work. A later peer-reviewed version may be added while the preprint record is retained for provenance.
8. **Interpretations and assumptions** — explicitly labelled; they never become facts without supporting evidence.

Resolution order is a **preference**, not automatic deletion. The losing statement is retained in the contradiction register with its source, date and reason. If resolution is impossible, text states "sources disagree; no citable consensus found".

## 3. Conflict-resolution rules

- Do not average incompatible values from different definitions, denominators, scopes or reporting years.
- Do not select the newest source automatically.
- Do not resolve homonyms or dual affiliations by guessing; unresolved cases remain `UNVERIFIED`.
- Distinguish an open scientific question from a documented engineering limitation and from a missing evidence record.
- Distinguish established commercial use from pilot/demonstration and laboratory work; vendor claims never establish commercial maturity by themselves.
- Publication counts are momentum signals only; they are not evidence of importance, maturity, quality or industrial demand.
- Absence of evidence is reported as absence (`NO_CITABLE_DATA_FOUND`), never as a negative finding or a plausible invented value.

## 4. Issue status vocabulary

| Status | Meaning |
|---|---|
| `UNRESOLVED` | Both positions retained; no defensible single answer from available evidence |
| `OPEN_QUESTION` | Genuine scientific question; not a missing-evidence defect |
| `ACCEPTED_EXCEPTION` | Documented limitation that does not invalidate the dataset |
| `RESOLVED` | Defect corrected from authoritative records; audit trail retained |
| `RESOLVED_WITH_PROVENANCE` | Resolution applied while retaining superseded records/aliases |
| `OPEN_FOR_FUTURE_RESOLUTION` | Maintenance item requiring later work (e.g., stale paths) |

## 5. Quantitative-claim restrictions

The following are **not** reported by this knowledge base without a representative dataset and reproducible calculation: global publication growth rates, field popularity rankings, publication or citation shares, market sizes, funding totals, university or professor rankings, composite opportunity scores. Only descriptive counts with explicit denominators are permitted (for example "101 canonical faculty records", "219 parent publication records", "63 of 67 fields with at least one faculty-field link").

Trend signals are qualitative syntheses anchored to curated sources; `quantitative_claim: false` is stored on every signal. Technology maturity labels describe what cited sources document (fundamental research, laboratory validation, pilot/demonstration, pre-commercial, commercial) and are never invented TRL assignments.

## 6. Personalization boundary

Phase 3 data contains no professor ranking, relevance score, priority tier, shortlist, MSc recommendation, contact suggestion or personal research portfolio. The parent project's personalized columns remain in the parent only and are excluded by an automated blacklist. Local faculty coverage is never used as a measure of global scientific importance, and absence of local representation is never treated as an opportunity without further analysis.

## 7. Freeze rule

A data freeze is valid only after integrated referential validation succeeds, coverage statistics reconcile, material discrepancies are documented, and this policy is established. Frozen files are listed with SHA-256 checksums in `Data/PHASE3_DATA_FREEZE_MANIFEST.json`. Staging artifacts and incomplete intermediate outputs are not frozen as authoritative.
