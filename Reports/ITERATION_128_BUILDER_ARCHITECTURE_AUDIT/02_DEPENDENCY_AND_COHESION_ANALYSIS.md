# 02 — Dependency and Cohesion Analysis

## Coupling structure (measured, not assumed)

- **Sequential order dependence is the architecture.** Section 2 mutates `files` in place;
  the L281 dump serializes the mutated state; sections 3–7 read the *same in-memory mutated*
  dict (equivalently, the dumps). ~60 derived index globals are built progressively
  (L383–455 in §3) and consumed downstream (§5 discovery uses §3's `field_names`/`faculty_by_id`;
  §6 uses vocab lookups built at L1119; §7 uses `files["crosswalk"]` at L1293). Extracting any
  of §3/§5/§6 requires either (a) passing 10–20 indexes as parameters — an interface as complex
  as the section, or (b) re-deriving indexes from dumped JSON (the `builder_compare` pattern) —
  which duplicates §3's index-building logic in the new module.
- **Truly separable seams are the dump-terminated sections.** §7 (evidence+downloads, ~102 lines)
  consumes only `files` fields that are already dumped by §2 (plus crosswalk, loaded in-memory),
  `write_csv`/`bib_escape` (already in `builder_text`), and `dump/dump_compact` — exactly the
  `builder_compare` shape. §9 (glosses, ~42 lines) and §8 (derived markdown, ~34 lines) are
  similarly self-contained but small.
- **The 6 helper defs are already factored** and cohesive (record→domain/ctx/parent/href
  derivations; edge insertion with dedup/skip accounting). `parent_field_of` has exactly one
  call site (L745) — inlining it is net-neutral (~9-line def vs one inline block) and churn-only.
- **No dead weight found to delete instead:** all imports used (`datetime` ×2, `glob` ×13,
  `collections` ×20 — no I119-style dead imports); no unreachable sections identified;
  backward-compat aliases (`summary_view` key, legacy manifest fallback in compare) are
  deliberate contracts, not cruft.

## Compatibility contracts (what any extraction must preserve)

1. **Byte-identical outputs** — proven achievable and routinely checked: 176-file SHA-256 census
   identical across I118/I119/I123 builder reruns; this is the regression gate for any move.
2. **Entry contract** — `python Scripts/build_website_data.py` from CI (pages.yml) +
   CONTRIBUTING; exit codes (fail-closed SystemExit on gate failure). Stdout is informational
   only (no consumer parses it — grep-verified).
3. **Manifest-date caveat** — `website-data-manifest.json` embeds the build date; same-day
   comparisons are exact, cross-day diffs differ in that one field (known, acceptable).
4. **Freeze/provenance** — builder is **not** in `script_checksums` (0 hits, I119-verified) and
   not pinned anywhere; extraction needs no freeze amendment. `verify_freeze_checksums` unaffected.
5. **Determinism** — dict iteration order + sorted derivations are load-bearing for byte-identity;
   extraction must not reorder any transformation.

## Testability reality check

The builder currently has **no unit tests** — and doesn't need the extracted kind: its contract
is end-to-end (release in → byte-identical site data out), exercised by the checksum gate,
`validate_website`, discovery validation, and six regression suites on every CI run. Extracting
§7 would enable a hypothetical unit test of downloads formatting, but the byte-identical census
already covers that behavior more strongly. Extraction-for-testability alone buys little here.
