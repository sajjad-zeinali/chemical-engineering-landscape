# Decisions and Open Questions

**Purpose:** separate decisions already fixed by the project owner from decisions the architect may make autonomously, and from the small set that genuinely needs owner input.

---

## 1. Decisions established by the project owner (binding)

All items below are `USER_CONFIRMED` from the project brief. They are not reopened by routine implementation.

| # | Decision | Source |
|---|---|---|
| D-01 | Ultimate purpose: comprehensive understanding of Chemical Engineering to support informed academic/research decisions | Brief §2 |
| D-02 | Three fundamental questions: fields & subfields; what researchers (incl. UT/SUT/AUT) are doing; future directions/opportunities and their decision value | Brief §2 |
| D-03 | Critical principle: global map is independent of personal interests; no preference-based ranking of fields in this stage | Brief §2 |
| D-04 | Four deliverables; Deliverable 4 (personal portfolio) explicitly deferred, with forward-compatible data structure only | Brief §3 |
| D-05 | Content depth DEEP; time horizon CURRENT with three strata (foundational / last 5–10 years / latest); sources PRIMARY AND AUTHORITATIVE with traceable evidence | Brief §4 |
| D-06 | Website: English, minimal modern, dark mode, static, local structured data, no backend, no online database | Brief §5 |
| D-07 | Taxonomy must separate disciplines, fields, subfields, topics, questions, methods, techniques, technologies, processes and applications; relational and extensible | Brief §6 |
| D-08 | Evidence system must distinguish verified facts, extracted quantities, derived values, interpretations, assumptions and uncertain info; claim-to-source linkage required | Brief §7 |
| D-09 | Parent professor project is read-only reference; reuse existing records, no duplicate database, no modification | Brief §8 |
| D-10 | Four broad phases (taxonomy & knowledge; faculty mapping & trends; synthesis & QA; website); no dozens of micro-stages | Brief §9 |
| D-11 | This stage is planning only: no research content, classifications, trend rankings, portfolio or website; parent untouched | Brief §10, §13, §14 |
| D-12 | English for all documentation and eventual website content | Brief §12.11 |
| D-13 | Avoid unnecessary approval gates for routine decisions; escalate only genuine owner decisions | Brief §12.4–5 |
| D-14 | Do not invent data, sources, files or project status; no speculative size/time estimates | Brief §12.6, §13 |
| D-15 | Deliverables saved inside the new project (eight named documents); no empty placeholder files for future deliverables | Brief §11 |

## 2. Recommended defaults for non-critical decisions (adopted autonomously; reversible)

These are architect decisions made under D-13. They are recorded so they can be changed without re-litigating the whole plan.

| Area | Default | Rationale |
|---|---|---|
| Taxonomy granularity | 9 domains, 67 fields, subfields inside fields | Comprehensive with bounded granularity; full enumeration is auditable in `GLOBAL_CHE_TAXONOMY_DESIGN.md` |
| Source tiers | New `S1`–`S8` scheme with crosswalk from parent `T1`/`T2` | Avoids conflating official-page tiers with peer-reviewed evidence tiers |
| File formats | Markdown+front matter for content; JSON for entities; JSONL for claims/edges; CSV only if needed for editable indicator tables | Small format set, build-time friendly, versionable |
| IDs | Prefix+number, never reused, aliases for renames | Stable links across a long-lived knowledge base |
| Website stack | Astro static output + TypeScript islands + build-time JSON/Markdown imports | Content-first, minimal JS, static deploy; node/npm available |
| Search/filter | Build-time index, client-side full-text + facets, URL-query state | No backend needed; shareable views |
| Visualization | Simple labelled charts from validated data; optional graph with fallback | Prevents decorative/invented visuals |
| Faculty tiers | `PRIMARY` / `SECONDARY` / `OCCASIONAL` / `UNVERIFIED` with evidence strength + confidence | Preserves uncertainty; matches brief §3 Deliverable 2 |
| Time window | Foundational (any date) / recent ≈5–10 years / latest available | Implements brief §4 without recency bias |
| Directory additions | `Site/`, `Data/derived/`, `Data/raw-reference/` only | Each has a clear technical reason; avoids directory sprawl |
| QA automation | Scripted schema/integrity/blacklist checks before every gate | Cheap, repeatable, catches leakage early |

## 3. Decisions the architect will make without escalation (routine)

- Exact search strings and databases used per field; which reviews seed a field.
- Wording, section order and length of field documents (within the fixed template; no padding).
- Canonical term chosen from synonyms, and aliases recorded.
- Normalisation/translation rules for Persian source values.
- Chart type, colours, component structure, file names and slug conventions.
- Which chart library or search library to use; whether the optional graph is included (subject to its justification rule).
- Minor schema additions that do not change entity semantics (e.g., a new optional metadata field), logged in the change log.

## 4. Owner-decision register (reviewed at handoff)

On review, only **Q1 and Q2** genuinely require an owner decision. Q3–Q9 are closed by architect default under D-13 and are recorded here for transparency; an owner may still override any of them, but they are not approval gates. Established decisions D-01…D-15 are **not** reopened (deep content, current horizon, primary/authoritative sources, static website, English documentation/site, no personalization, read-only faculty reuse, four phases).

| ID | Issue / why it matters | Owner decision? | Recommended default | Consequence of default | Blocks Phase 1? |
|---|---|---|---|---|---|
| **Q1** | Subscription DB access (Scopus/WoS/Reaxys) controls bibliometric/patent/industry depth in D3; prior work hit 403/429 | **YES — important** | Open authoritative sources (Crossref, OpenAlex, publisher pages, official reports); label coverage limits | Trend analysis limited to open indicators; explicit coverage caveat | **No** — Phase 1 uses open sources; affects Phase 2 depth |
| **Q2** | Adjacent-discipline boundary sets taxonomy scope and overlap rules (materials, mechanical/electrical equipment, nuclear, mining/metallurgy, environment) | **YES — important** | Include adjacent areas where chemical-process transformation is central, with cross-links and explicit boundaries; add `FLD-PI-09` (nuclear fuel cycle) only if confirmed | Taxonomy v1 stays at 9 domains / 67 fields; nuclear remains a documented Q2 item | **Gate G1 only** (taxonomy freeze), not the start of Phase 1 research |
| Q3 | Per-field depth affects workload and document structure | No — DEEP already fixed by D-05 | Full required-section template for every field; length follows documented evidence; no padding; thin subfields handled inside the field document | Uniform conceptual depth, variable length | No |
| Q4 | Hosting affects `base` path/build config only | No — routine technical | Host-agnostic static `dist/` plus a GitHub Pages recipe | No feature change; local preview works | No |
| Q5 | Global-map source language and translation workload | No — default adopted (D-12 fixes English docs/site) | English-language sources for the global map; Persian only for local UT/SUT/AUT facts, translated with original URL retained | Narrower global source pool; no loss of local facts | No |
| Q6 | Future portfolio placement | No — Deliverable 4 deferred | Same data model and site, separate section when authorized | No impact now; no later restructuring | No |
| Q7 | Personalization leakage risk (R1) | No — confirmation of D-03/D-11, not a new decision | Exclude Phase 3 scores/relevance/shortlist entirely; blacklist enforced automatically | Personalized artifacts remain in parent until D4 authorized | No |
| Q8 | Freshness of time-sensitive data | No — routine | Stamp access dates; label frozen release with its date; refresh-check before G3 | Dated snapshot, not real-time claim | No |
| Q9 | Reproducibility of evidence on a public static site | No — default adopted | Openly retrievable sources only; owner-supplied full text permitted as a documented local reference, no protected PDFs in site | Some gated sources excluded; traceability preserved | No |

**Escalation rule:** only Q1 and Q2 are put to the owner. If they are unanswered when work starts, the defaults above apply and are logged. Nothing prevents Phase 1 from beginning; Q2 must be settled before G1 freezes taxonomy v1.

## 5. Decision log convention

Every adopted default and every owner answer is appended to the project decision log with: ID, date, decision, basis (owner answer / architect default), scope, and any impact on taxonomy version or data schema. Changes to D-01…D-15 require explicit owner authorization and are recorded as a new decision superseding the old one — never a silent edit.
