# 03 — Simplification Alternatives

Estimates are measured from current section sizes (§01 map); ranges given where interface shape
is genuinely uncertain. "Net lines" counts the new module's interface/docstring overhead honestly.

## A. Keep current architecture

- **Change:** none. **Net lines:** 0. **Files:** 0. **Risk:** 0.
- The sequential script's data flow is top-to-bottom auditable; every section is already
  comment-delimited with iteration provenance. Size (1,453 lines) overstates complexity:
  ~55% is linear transformation code with one-way data flow and no recursion/indirection.

## B. Extract cohesive modules (per-section verdicts)

| Candidate | Builder −lines | New module +lines | Net | Coupling verdict |
|---|---|---|---|---|
| §7 Evidence+downloads → `builder_downloads.py` | −~95 | +~110 (interface: PUB, dump fns, read dumps or accept `files`) | **≈ +15** | ✅ Clean seam (compare precedent); independent testability gain small but real |
| §3 Search index → `builder_search.py` | −~400 | +~430 (re-derive indexes from dumps) | **≈ +30** | ⚠️ Largest, highest-value section, but re-derivation duplicates §3 index logic or needs 15-param interface; medium-high regression surface against the most-checked outputs (shards) |
| §5 Discovery → `builder_discovery.py` | −~265 | +~300 (needs §3 indexes passed/re-derived) | **≈ +35** | ❌ Interface-heavy; sequential per-type edge building interleaves with §3 globals. Abstraction ≥ duplication |
| §6 Field guides → `builder_guides.py` | −~120 | +~135 | ≈ +15 | ⚠️ Feasible; depends on §3/§5 vocab lookups — moderate seam |

## C. Simplify in place (no new modules)

- **Index-construction helper:** ~10 near-identical `by_id`/grouping loops (L383–455) →
  one local `index_by(rows, key)` helper. Net **−~20 lines**, 1 file, ~10 touched sites,
  byte-identical gate protects. Small but real duplication removal.
- Inline `parent_field_of` (1 call site): net ≈ 0 — churn, skip.
- No dead imports/branches to delete (verified §02) — C's remaining yield is just the index helper.

## D. Combination (only if independently justified)

C-index-helper now-ish + B-§7-downloads, **bundled into the next content-driven builder change**
(not a standalone iteration): combined net ≈ −5 lines but two fewer responsibilities in the
monolith and one fewer repeated pattern. Justification is maintainability-at-touch-time, not
measurable complexity reduction today.

**No option reduces total system complexity by more than ~2%.** The builder's complexity is
intrinsic (19 input files → 176 outputs with sanitisation/governance rules), not accidental.
