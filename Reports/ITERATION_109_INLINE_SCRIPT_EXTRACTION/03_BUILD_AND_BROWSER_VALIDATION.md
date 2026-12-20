# 03 — Build and browser validation

## Static / build validation

| Check | Result |
|---|---|
| Original inline blocks removed from intended templates | PASS — each template now contains only the import-only `<script>` (compare line 87–89, search line 39–41); no other inline script in either file |
| External files included in Astro build | PASS — `src/scripts/compare.ts` and `search.ts` bundle into page chunks (below); server log shows both fetched with HTTP 200 at runtime |
| Missing imports / unresolved references / duplicate init | PASS — production build clean; browser runs show single init (counts stable, no double-add on compare list) |
| `astro check` | **Tooling-unavailable (pre-existing):** `@astrojs/language-server` crashes transforming the untouched `Badge.astro` (`convertToTsx is not a function`) before diagnosing project files — environment incompatibility, unrelated to this change (no file it touched is in the error path) |
| TypeScript (substitute gate) | PASS — `tsc --noEmit -p tsconfig.json` (project context, Astro types): **exit 0, no errors**. Bare `tsc` on the two modules flags only `import.meta.env` (line 2 each) — the Astro-provided augmentation absent outside the project context; the identical construct compiled in-template in every prior build |
| Astro production build | **PASS — 3,022 pages in 23.65 s** (Astro-reported; 27.58 s wall), exit 0, existing `node_modules` (no installs) |

## Generated-output differences (intended, explained)

| Output | Before (I105 build) | After (this build) | Explanation |
|---|---|---|---|
| Compare JS chunk | `xgiEN74c.js`, 26,516 B | **identical name and size** | Content-hashed filename unchanged ⇒ chunk bytes identical: verbatim move bundled to the same module graph |
| Search JS chunk | `Dudc25qF.js`, 18,795 B | `DXZPYktu.js`, 18,775 B (−20 B) | External-module bundling wrapper differs by 20 B; logic verbatim (browser parity below is the behavioural proof) |
| BaseLayout / publicLabels chunks, CSS | `DeQJY75x.js`, `D1GXi3Kl.js`, `BhwNo9Oc.css` | identical names/sizes | Untouched inputs bundle identically |
| Compare/Search HTML | inline-hoisted chunk refs; JSON-LD 263/250 B | same chunk refs (search filename updated); JSON-LD **identical sizes**; no large inline bodies | Only the search chunk filename in `search/index.html` changes |
| Scientific/generated tracked data | — | **unchanged** (no builder run; tracked diff shows no `Site/src/data|content`, `Site/public` or `Data/**` change beyond the preserved I99 set) | Extraction is build-pipeline-only |

Site output is therefore **not** claimed byte-identical as a whole —
two chunk references change as tabled — while every scientific and
unrelated artifact is unchanged.

## Browser functional validation (identical scenarios, before → after)

Headless Chromium on the locally served rebuilt site; every value
matches the `01_…md` baseline exactly:

| Scenario | Before | After |
|---|---|---|
| Search desktop: `hydrogen` | `60 shown of 185`, `?q=hydrogen` | **identical** |
| Search desktop: type = Field | `4 results`, `?q=hydrogen&type=field` | **identical** |
| Compare desktop: `?ids=FLD-EN-01,FLD-PI-01` | `(2 of 6)`, 2 items, 2 remove buttons | **identical** |
| Compare: click first Remove | `(1 of 6)`, URL `?ids=FLD-PI-01` | **identical** |
| Search mobile (390): `hydrogen` | `60 shown of 185`, no overflow (375=375) | **identical** |
| Compare mobile: shared-link ids | `(2 of 6)`, no overflow | **identical** |
| Console errors (desktop + mobile) | 0 | **0** |
| Screenshots (search results, compare after-remove, mobile compare) | rendered correctly | **visually identical layouts**, inspected |

Keyboard/focus: search inputs are native controls in unchanged markup
(typed/filtered via events in both runs); compare remove is a native
button exercised by click in both runs, with focus behaviour governed
by the unchanged template script logic — no regression observed.

## Integrity battery (post-extraction)

Freeze PASS (92/17/0) · educational-layer PASS · transfer 1.12
--verify-only PASS · discovery PASS (2,997/15,127, 0/0) · regressions
15 PASS · 96 PASS (13/13) · 99 PASS (24/24) · current PASS (27/27,
incl. retargeted R11c) · 101 PASS (17/17) · website validation PASS
(0/0, 3,023 pages, 164,981 links) — all against the **rebuilt** dist.
(One transient 144 s `regression_current` run during the first battery
— first-read contention after the rebuild — re-ran in 2.4–2.8 s;
recorded here for completeness, no check was affected.)
