# 02 — Navigation Repair

## Root cause (exact stale check)

`Scripts/validate_navigation_integrity.py` §2 (lines 87–98) read
`Site/src/pages/search/index.astro` and asserted (a) no `t + 's/'` pluralisation idiom and
(b) each of the 12 `ROUTES` prefixes (`fields/`, `subfields/`, …) appears as a literal.
I109 extracted the search script to `Site/src/scripts/search.ts`, where `RECORD_ROUTES`
(lines 51–55) now owns those literals. The `.astro` template consequently contained none of
them → 12 deterministic false failures (I126 measured), while both behavioral checks passed.

## Repair (minimal, intent-preserving)

```diff
-template = (ROOT / "Site/src/pages/search/index.astro").read_text(encoding="utf-8")
+# Iteration 127 repair: RECORD_ROUTES moved from the search page template to
+# Site/src/scripts/search.ts in I109; scan the script that now owns the map.
+template = (ROOT / "Site/src/scripts/search.ts").read_text(encoding="utf-8")
```

Nothing else changed: the pluralisation guard (now against `search.ts` — verified no match:
the only similar text is a historical comment reading `type+'s'` without spaces or trailing
`/'`, which the guard's `t + 's/'` pattern correctly does not flag), the 12-prefix presence
assertions, href resolution, search-record resolution, and `technologys/` scan all preserved.

## Before / after (same built site)

| Check | Before (I126) | After (I127) |
|---|---|---|
| Static internal links | 164,944 checked, 0 broken | 164,944 checked, **0 broken** |
| Search-window template prefixes | 12 missing (false) | all present in `search.ts` |
| Search records resolved via route map | 3,019 resolved, 0 broken | 3,019 resolved, **0 broken** |
| `technologys/` segments | 0 files | 0 files |
| Exit | 1 | **0** — `OK: navigation integrity checks passed` |
