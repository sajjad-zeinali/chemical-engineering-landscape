# Root-Cause Analysis & Architectural Decision — Iteration 8.2

**Project:** Chemical Engineering Research Landscape  
**Iteration:** 8.2  
**Date:** 2026-12-17

---

## 7. Root-cause analysis

### What went wrong in CORR-0021/CORR-0022

The six source IDs (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020) were treated as **nonexistent sources** because they are not primary `id` values in `sources.json`. The Integrity Scan that produced CORR-0021 checked whether each ID appeared as a record `id` and found none — concluding "the six source IDs have no record in sources.json." This was incorrect: all six exist as entries inside the `aliases` array of real primary records.

The root cause is a **conflation of "primary ID" with "any source identifier present in the registry"**:
- The Builder's source lookup is `source_by_id = {s["id"]: s}` — it keys on **primary IDs only**.
- An alias ID in a `source_ids` array therefore fails to resolve (skipped as a discovery edge), making it *functionally* dangling from the website's perspective.
- The integrity scan mistook *functional unresolvability by primary-ID lookup* for *nonexistence in the registry*, and recommended removal rather than normalization.

### Why the previous interpretation was inaccurate

| Claim in CORR-0021/CORR-0022 / Iteration 7-8 reports | Actual registry state |
|---|---|
| "the six source IDs have no record in sources.json" | False — all six exist as alias entries in real primary records |
| "no claim, no field page, and no crosswalk entry" | True for aliases as active references (they were only in topic/question source_ids), but the sources themselves exist |
| "They cannot be reinstated without fabricating sources" | False — the sources are real (REAL_DOI); only the identifier form was wrong |
| "the underlying evidence gap (the six source records never existed in the registry) remains" | False — the source records exist; only the alias→primary mapping was missing |

### Why removing the 21 relationships was still a defensible interim action

Even though the sources are real, the alias IDs were **unresolvable by the Builder**, so leaving them in `source_ids` would have produced broken discovery edges (silently skipped). Removal preserved graph integrity. The error was in the *documentation* (calling them nonexistent) and the *failure to normalize* (replacing aliases with primary IDs rather than removing them).

---

## 8. Architectural decision & alternatives considered

### Decision

**Normalize all 21 defensible relationships to canonical primary IDs** (replace/alias→primary in `source_ids`), creating Release 1.5. No alias-resolution layer was added to the Builder.

### Alternatives considered

| Option | Description | Decision | Reason |
|---|---|---|---|
| 1. Normalize valid references to canonical primary IDs | Rewrite alias IDs → primary IDs in taxonomy `source_ids` | **ADOPTED** | Works with existing `source_by_id` primary-ID-only lookup; minimal change; restores provenance; matches project preference for canonical IDs |
| 2. Introduce centralized alias-resolution layer | Add alias→primary map to Builder; resolve aliases at read time | Rejected | Adds complexity not currently needed; zero active alias references remain after normalization; mandate: do not implement alias system merely because possible |
| 3. Combination (normalization + alias resolution) | Normalize now + add resolver for future | Rejected | Over-engineering for this focused iteration; resolver not demonstrated necessary |
| 4. Keep relationships removed | Leave all 21 removed | Rejected | All 21 individually examined and found topically defensible; sources are real; removing loses legitimate provenance |

### Why no alias-resolution layer was implemented

- After normalization, the dataset contains **zero active alias references** (verified by scanning all non-source files in Release 1.5).
- The Builder already resolves all primary IDs correctly (0 skipped edges in the discovery graph).
- Adding alias resolution would introduce a new code path, cycle/collision/missing-target detection logic, and maintenance burden without a current data need.
- If future data entry introduces alias IDs as `source_ids`, they would be unresolvable — but that is a data-entry governance issue, best handled by validation, not by silently resolving aliases.

### Smallest robust architectural correction

Normalization (Option 1) is the smallest robust correction: it solves the actual problem (21 unresolvable provenance relationships) using the existing primary-ID-only lookup, with no new code complexity.
