# 02 — Implementation report

## Extraction mechanics (verbatim, no refactoring)

A scripted move (assertions on exactly one `<script>` block per file)
relocated each block’s body into a new module under
`Site/src/scripts/`, with only two mechanical adjustments:

1. uniform 4-space dedentation (the block’s template indentation);
2. the relative import path `../../lib/publicLabels` →
   `../lib/publicLabels` (one occurrence per file), required by the
   new location — the resolved module is the same file.

Each template’s block was then replaced, in place and at the same
position in the document, by the established import-only pattern:

```astro
<script>
  import '../../scripts/compare';
</script>
```

```astro
<script>
  import '../../scripts/search';
</script>
```

No logic, selector, fetch URL, event wiring, timing or data contract
was altered; nothing was minified or optimized; no globals or new
abstractions were introduced; explore/evidence/questions inline
scripts were not touched (out of Step-6 scope).

## Files created / modified (complete list)

| Action | Path | Detail |
|---|---|---|
| Created (untracked) | `Site/src/scripts/compare.ts` | 40,473 B, 737 lines moved; SHA-256 `2b2d52d4684cadf96d9e1a2599ee1540777e6ef82d64621dc06dea668382a17e` |
| Created (untracked) | `Site/src/scripts/search.ts` | 35,210 B, 656 lines moved; SHA-256 `1810da46271e603eaf0981966dd50d9c0d46a7bfb77dd75f8263b54ee31af72d` |
| Modified (tracked) | `Site/src/pages/compare/index.astro` | +1/−737 → import-only script; 7,788 B, SHA-256 `18c3ab3d…` |
| Modified (tracked) | `Site/src/pages/search/index.astro` | +1/−656 → import-only script; 3,318 B, SHA-256 `9fc1cd59…` |
| Modified (tracked, test follow-up) | `Scripts/regression_current.py` | +9/−2 (see §3) |

Templates shrink from 51,040 B → 7,788 B (compare) and 41,044 B →
3,318 B (search), i.e. markup-only pages whose client logic is now
reviewable/type-checkable as standalone modules, matching
`filter-ui.ts`/`shortlist.ts`/`term-gloss.ts` conventions.

## 3. Regression-current R11c follow-up (necessary, non-weakening)

First full battery after extraction failed exactly one check:
`regression_current` **R11c** (“client pages import canonical labels and
keep no local status maps”), which asserted the four page *templates*
contain `lib/publicLabels`. After extraction that import lives in the
new modules. Two options existed: (a) leave dummy imports in the
templates to satisfy the substring test — rejected as test-gaming;
(b) retarget the identical assertion at the extracted sources —
implemented:

```python
_consumers = {"search": _src("scripts/search.ts"),
              "compare": _src("scripts/compare.ts"),
              "explore": _src("pages/explore/index.astro"),
              "evidence": _src("pages/evidence/index.astro")}
```

Strength is unchanged: same import requirement, same banned
local-map list, scanned where the logic now lives; verified directly —
both modules import `../lib/publicLabels` at line 1 and contain none of
the banned consts, and the assertion still fails if the import is
removed (in-memory teeth check). `regression_current.py` is an actively
maintained CI suite (not historical/freeze-pinned), so this tracked
follow-up (+9/−2, comment + mapping) is part of Step 6’s authorized
scope; it is disclosed here and in `04_…md` rather than folded in
silently. With it, R11c and the suite pass 27/27.

## Behaviour-change check

None required and none introduced: no `define:vars` existed to convert,
no props/global plumbing was needed, execution timing is the same
Astro deferred-module mechanism as the BaseLayout pattern, and
before/after browser parity is exact (`03_…md`).
