# Iteration 128 — C-04: Builder Monolith Simplification Audit

**Date:** 2026-12-20 · **Baseline:** `b644fbf` + uncommitted I118–I127 (167 staged verified intact) · **Mode: READ-ONLY.**

## Verdict in one paragraph

`Scripts/build_website_data.py` is **1,453 lines** but is not a tangled monolith: it is a
sequential, top-to-bottom pipeline (verify → load → sanitise → derive indexes → emit) with only
6 helper defs, one shared mutable `files` dict, and ~60 progressively-built index globals.
Prior extractions (I62/I82/I84) already removed the pure-function layers (`builder_io`,
`builder_text`, `builder_derived`, `builder_compare`, `builder_tier3`). What remains is
**order-coupled transformation logic** whose extraction candidates either re-derive shared
indexes (net-neutral or worse) or save ≤7% of lines at nonzero risk to the single
correctness-critical script in the repo. **Recommendation: keep the current architecture (A);
bundle two bounded micro-improvements (C index-helper, B downloads extraction) into the next
content-driven builder change only, gated by the existing byte-identical hash harness.**
No standalone extraction iteration is justified on current evidence.

| File | Purpose |
|---|---|
| `01_RESPONSIBILITY_MAP.md` | Sections, line ranges, inputs/outputs, shared state |
| `02_DEPENDENCY_AND_COHESION_ANALYSIS.md` | Call/order coupling, existing modules, compatibility contracts |
| `03_SIMPLIFICATION_ALTERNATIVES.md` | Options A–D with honest net-line/risk estimates |
| `04_RECOMMENDATION_AND_RISK.md` | Bounded recommendation, interfaces if extracted, required gates |
