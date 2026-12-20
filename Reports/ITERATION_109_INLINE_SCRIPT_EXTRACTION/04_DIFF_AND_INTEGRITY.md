# 04 — Diff and integrity

## Final diff

Tracked modifications: **26** = the 23 preserved pre-existing files plus
exactly three Step-6 files:

| File | Diff vs HEAD |
|---|---|
| `Site/src/pages/compare/index.astro` | +1 / −737 (inline block → import-only script) |
| `Site/src/pages/search/index.astro` | +1 / −656 (inline block → import-only script) |
| `Scripts/regression_current.py` | +9 / −2 (R11c retargeted to extracted modules, `02_…md` §3) |

New untracked source files: `Site/src/scripts/compare.ts` (40,473 B),
`Site/src/scripts/search.ts` (35,210 B). Nothing deleted, renamed or
moved; no other template, component, style, config or workflow file
changed. `Site/dist/` is rebuilt git-ignored output (chunk differences
explained in `03_…md`).

## Preservation verification (programmatic, post-implementation)

| Item | Result |
|---|---|
| 20 I99/I101 tracked files excl. builder | Byte-unchanged vs I104 snapshot manifest hashes |
| Builder (`build_website_data.py`) | Unchanged since I107 (`18eecff8…`) — not touched by Step 6 |
| `pages.yml` (I104) | `afd28654…` unchanged |
| `global.css` (I105) | `8c0c7d26…` unchanged |
| `transfer_educational_layer_1_2.py` (I106) | `721d2f81…` unchanged |
| `_hashing.py`, `release_counts.py` (I107 after-state) | `ee6ff28c…`, `8d8193d5…` unchanged |
| I104 snapshot | Intact (copies hash-match manifest; originals preserved) |
| Historical/freeze-pinned files | Zero diff (`Scripts/archive/**`, `validate_phase1/2/3.py`, regression-15/96/99/101 untouched — only `regression_current` R11c mapping changed, disclosed above) |
| Release 1.12 / manifests / generated scientific data (tracked) | Unchanged — `Data/Releases` diff empty; data-file diffs are exactly the pre-existing I99 regenerated set; no builder run performed |
| HEAD | `3eeaf505…` on `main`; nothing staged/committed/pushed/deployed |

## Answers to the required statements

- **Exact inline blocks extracted:** the single `<script>` block in each
  of `Site/src/pages/compare/index.astro` (737 lines) and
  `Site/src/pages/search/index.astro` (656 lines) — nothing else.
- **Exact source files created/modified:** created `Site/src/scripts/
  compare.ts` + `search.ts`; modified the two page templates and
  `Scripts/regression_current.py` (R11c retarget).
- **Execution order/behaviour preserved?** Yes — same Astro
  deferred-module mechanism and BaseLayout pattern; verbatim code (only
  import path + dedentation differ); browser parity exact on every
  scenario (`03_…md`).
- **Build/browser results:** Astro build PASS (3,022 pages); project
  `tsc` PASS; `astro check` unavailable due to a pre-existing
  language-server crash on untouched `Badge.astro` (qualification);
  browser desktop+mobile PASS with 0 console errors.
- **Generated-output differences:** compare chunk byte-identical (same
  hashed name/size); search chunk renamed −20 B (bundling wrapper);
  HTML otherwise identical incl. JSON-LD sizes; scientific data unchanged.
- **All pre-existing work preserved?** Yes — 23/23 prior modifications
  byte-identical (hash-verified), snapshot intact, no unrelated changes.
- **Step 6 complete? Yes — verdict `PASS_WITH_QUALIFICATIONS`**
  (sole qualification: `astro check` tooling failure, substituted by
  project `tsc` + production build + browser parity).
- **Step 7 safe to begin?** Yes — payload sharding is independent of
  script location; the extracted modules actually ease it (shard
  loading now lives in two reviewable files).

Stop honoured: Step 6 only. No commit, push, or deployment.
