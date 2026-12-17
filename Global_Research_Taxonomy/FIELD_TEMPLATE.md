# Field Document Template — Phase 1

Use this template for every `Global_Research_Taxonomy/fields/FLD-XXX-NN.md` document. It is a working instruction file, not a placeholder field document. Adapt depth to scientific complexity and available evidence, but cover every section; where evidence is unavailable, state `NO_CITABLE_DATA_FOUND` for the specific item rather than inventing content.

## Front matter (YAML)

```yaml
id: FLD-XX-NN
title: Exact field name
domain: DOM-XX
domain_name: Domain name
taxonomy_version: "1.0"
status: COMPLETE | PARTIAL
last_reviewed: YYYY-MM-DD
source_count: n     # registry records whose fields[] includes this field (may exceed cited markers)
claim_count: n      # registry claims whose target_id is this field (prose may also cite cross-field claims)
subfields_covered: n
coverage_notes: brief honest limitation statement
```

## Required body sections

### A. Overview and scope
Definition; role within Chemical Engineering; main objectives; boundaries and relationships with neighbouring fields (use field IDs); why it matters scientifically and industrially. State which topics are explicitly **out of scope** and where they live instead.

### B. Scientific and engineering foundations
Core principles; governing mechanisms; important physical/chemical/biological phenomena; relevant mathematical models and governing equations; thermodynamics, transport and reaction fundamentals where relevant. **Explain mechanisms and causal relationships**, not just names. For every equation: define every variable, state assumptions and engineering significance. Use claim markers `[CLM-...]` for important statements.

### C. Subfields and research topics
Major subfields (with `SUB-` IDs where assigned); important research topics (`TOP-` IDs); representative research questions (`QST-` IDs); relationships among topics; established versus emerging directions. A research topic is an object of study, **not** a method or a technology. Distinguish "open research question" from "known engineering limitation".

### D. Research methods
Experimental, computational/numerical, mathematical modelling, process simulation, analytical/characterization, optimization and data-driven methods. For each: what it investigates and what its limitations are. Use `MTH-` IDs from `Data/config/vocabularies.json` where possible; register new methods in your batch vocabulary file.

### E. Technologies and engineering systems
Important equipment, process configurations, industrial technologies, operating principles, process flows and system interactions. Use `TEC-` IDs. Add a simple text-based process flow or Mermaid diagram where it genuinely clarifies the system; label every diagram with its source or mark it as a schematic synthesis of cited sources.

### F. Industrial applications
Main sectors; representative processes (`PRC-` IDs); real applications (`APP-` IDs); commercial technologies; case studies with reliable evidence. Clearly separate **established commercial**, **pilot/demonstration** and **laboratory** status.

### G. Current research and open problems
Ongoing scientific questions; technical bottlenecks; limitations of existing technologies; scale-up challenges; economic, environmental, safety and operational constraints where documented. Keep unanswered questions distinct from established limitations.

### H. Recent developments and future directions
Developments over roughly the last 5–10 years; latest verifiable advances; new methods/technologies; plausible future directions. Label speculation explicitly; never present it as established.

### I. Learning and literature pathway
Foundational textbooks/authoritative educational sources; foundational research; high-quality review papers; representative recent original research; introductory and advanced reading recommendations. Each entry must have verifiable bibliographic metadata in the source register.

### Cross-references and evidence
End with a short table listing related fields (with IDs and relation type: `related_to`, `subset_of`, `uses_method`, `employs_technology`, `implemented_as`, `serves_application`) and a list of the claim IDs used in the document.

## Source and claim rules (binding)

- Record every source in `Data/registry/sources_<DOM>.json` with: `id` (`SRC-XXXX`), `tier` (S1–S8), `title`, `authors_or_org`, `year`, `doi` or `DOI_NOT_AVAILABLE`, `url`, `access_date`, `publisher`, `locator`, `verification_status`, `fields[]`.
- Record every important claim in `Data/registry/claims_<DOM>.jsonl` with: `id` (`CLM-XXXXX`), `target_id`, `claim_type` (`VERIFIED_FACT` / `QUANTITATIVE_EXTRACTED` / `DERIVED` / `INTERPRETATION` / `ASSUMPTION` / `UNCERTAIN`), `statement`, `source_ids[]`, `locator`, `confidence`, `notes`.
- **Never fabricate** titles, authors, DOIs, dates, numbers or URLs. If a source was not actually retrieved, do not cite it. If evidence is missing, write `NO_CITABLE_DATA_FOUND`.
- Where sources disagree, record both and explain; do not silently choose.
- English only. Do not include professor data, personal relevance, trend rankings, opportunity rankings or website code.
