# 01 — Script dependency and behaviour baseline (pre-extraction)

## Locations and sizes (measured)

| Page | Template | Inline block | Script-tag line | Pre-extraction template SHA-256 (prefix) |
|---|---|---|---|---|
| Compare | `Site/src/pages/compare/index.astro` (826 lines) | lines 88–824 | 87 | `9730c2d7…` |
| Search | `Site/src/pages/search/index.astro` (697 lines) | lines 40–695 | 39 | `85d36ec0…` |

Each file contains exactly one `<script>` block (no `define:vars`
anywhere). Both blocks were already TypeScript modules: ES imports from
`../../lib/publicLabels`, typed DOM lookups (`as HTMLInputElement`,
non-null assertions), `import.meta.env.BASE_URL`. Built output at
baseline (I105 build): Compare chunk
`index.astro_astro_type_script_index_0_lang.xgiEN74c.js` (26,516 B);
Search chunk `…Dudc25qF.js` (18,795 B); shared BaseLayout chunk
`DeQJY75x.js` (5,326 B) and `publicLabels.D1GXi3Kl.js` (5,314 B) loaded
on both pages; generated HTML inline residue only the 263 B (compare) /
250 B (search) JSON-LD blocks — Astro already hoisted the inline
scripts into those chunks.

## Established pattern followed

`Site/src/layouts/BaseLayout.astro` lines 125–129 loads the three
existing extracted scripts exactly as:

```astro
<script>
  import '../scripts/filter-ui';
  import '../scripts/term-gloss';
  import '../scripts/shortlist';
</script>
```

(extensionless side-effect imports of `src/scripts/*.ts` top-level
modules, no exports). The extraction mirrors this pattern relative to
each page (`../../scripts/<name>`), preserving Astro’s deferred-module
execution timing and initiation order (BaseLayout’s script defines
`window.CERLShortlist`; page modules consume it at runtime via
`api()` calls, not at import time — order-insensitive by design and
proven live below).

## Dependencies and contracts (both scripts)

- **DOM structure:** fixed element IDs (search: `q/type/domain/uni/
  evidence/confidence/authorship/doi` controls, `results`, `count`,
  `advanced`, `index-count`; compare: `sl-*`, `cmp-*`, confirm dialog).
  Templates’ markup outside the script block was not changed.
- **Data:** client-side `fetch` only — Search: `search-index.json`
  manifest, per-type `search-index/<type>.json` shards,
  `tier3-contexts.json`; Compare: `compare-index.json` + per-type
  `compare-index/<type>.json` shards. All paths derive from
  `import.meta.env.BASE_URL` — identical in an external bundled module.
- **State/URL:** Search reads `URLSearchParams` on load and
  push/replace-states on filter changes; Compare parses `?ids=` on
  load (`parseUrlIds`) and rewrites it on remove (`writeUrlIds` via
  `history.replaceState`). No serialized props, no inline configuration.
- **Globals:** Compare reads `window.CERLShortlist` lazily through
  `api()`; Search touches no page globals beyond DOM/history/fetch.
  Event handling is direct listeners + delegation on page-owned
  elements — all preserved by verbatim relocation.

## Baseline behaviour (I105-built dist, before extraction)

Headless Chromium against the locally served built site, desktop
1280×900 and mobile 390×844 (identical scenario re-run after extraction
in `03_…md`):

| Scenario | Baseline result |
|---|---|
| Search: type `hydrogen` | `60 shown of 185`; URL `?q=hydrogen`; no overflow |
| Search: set type = Field | `4 results`; URL `?q=hydrogen&type=field` |
| Compare: open `?ids=FLD-EN-01,FLD-PI-01` | `(2 of 6)`, 2 list items, 2 remove buttons, loading hidden |
| Compare: click first Remove | `(1 of 6)`, 1 item left, URL rewritten to `?ids=FLD-PI-01` |
| Mobile (390) search + compare | same counts (`60 shown of 185`, `(2 of 6)`), no horizontal overflow (375 = 375) |
| Console errors (all pages) | **0** |

These values are the parity contract for the post-extraction build.
