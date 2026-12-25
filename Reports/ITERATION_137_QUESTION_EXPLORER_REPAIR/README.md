# Iteration 137 — Research Question Explorer Repair (F-01)

**Status:** **F-01 FULLY RESOLVED** (local production build verified; live GitHub Pages deployment not performed, per scope).
**Baseline:** commit `b5ae9a1`, `CONTENT-RELEASE-1.12`.
**Date:** 2026-12-25.

## Root cause

`Site/src/pages/questions/index.astro` uses `<script define:vars={{ fieldIndex }}>` for the browser-side filter. In this Astro build, inline `define:vars` scripts are emitted verbatim into HTML without TypeScript transpilation. The inline script contained TypeScript-only syntax that browsers cannot parse:

- `as HTMLInputElement`, `as HTMLSelectElement` (6 declarations, lines 146–151)
- non-null assertions `!` on `getElementById('count')` and `getElementById('empty-state')` (lines 152–153)
- generic type argument `document.querySelectorAll<HTMLElement>('.question-item')` (line 154)
- `Object.entries(fieldIndex as Record<string, { domain: string; name: string }>)` (line 162)

The built `Site/dist/questions/index.html` shipped those annotations, producing the browser console error `Unexpected identifier 'as'`. The entire inline script failed to execute, so `restore()`, `apply()` and `syncUrl()` never ran: every `?field=FLD-*` link rendered all 406 questions with `#field` unpopulated (1 empty option) and no working filter. Other checked pages had zero console errors; the defect was isolated to this file.

## Exact code change

Removed only the invalid TypeScript annotations from the inline browser script; all logic, controls, event listeners, URL parameter conventions and frontmatter were preserved verbatim:

```diff
   <script define:vars={{ fieldIndex }}>
-    const q = document.getElementById('q') as HTMLInputElement;
-    const domainSel = document.getElementById('domain') as HTMLSelectElement;
-    const fieldSel = document.getElementById('field') as HTMLSelectElement;
-    const statusSel = document.getElementById('status') as HTMLSelectElement;
-    const methodSel = document.getElementById('method') as HTMLSelectElement;
-    const techSel = document.getElementById('tech') as HTMLSelectElement;
-    const count = document.getElementById('count')!;
-    const emptyState = document.getElementById('empty-state')!;
-    const cards = Array.from(document.querySelectorAll<HTMLElement>('.question-item'));
+    const q = document.getElementById('q');
+    const domainSel = document.getElementById('domain');
+    const fieldSel = document.getElementById('field');
+    const statusSel = document.getElementById('status');
+    const methodSel = document.getElementById('method');
+    const techSel = document.getElementById('tech');
+    const count = document.getElementById('count');
+    const emptyState = document.getElementById('empty-state');
+    const cards = Array.from(document.querySelectorAll('.question-item'));
...
-      for (const [id, info] of Object.entries(fieldIndex as Record<string, { domain: string; name: string }>)) {
+      for (const [id, info] of Object.entries(fieldIndex)) {
```

`restore()`, `apply()`, `syncUrl()`, `rebuildFields()`, the six filter controls and all `q/domain/field/status/method/tech` URL parameters are unchanged. TypeScript annotations in the Astro frontmatter/template expressions (processed at build) were left intact.

## Files changed

- **Tracked:** `Site/src/pages/questions/index.astro` only (10 lines changed: 10 insertions, 10 deletions).
- **Build output regenerated (untracked):** `Site/dist/` via `npm.cmd run build` (3,022 pages).
- **Created:** `Reports/ITERATION_137_QUESTION_EXPLORER_REPAIR/README.md`.
- `Scripts/validate_website.py` rewrote `Reports/WEBSITE_VALIDATION_REPORT.md` when run; it was restored byte-for-byte to its committed content. No other tracked file is modified.

## Before / after filtering behavior

| Case | Before (published `b5ae9a1`) | After (local build of repaired source) |
| --- | --- | --- |
| `/questions/` | 406 visible; `#field` 1 option; `#count` empty; console `Unexpected identifier 'as'` | **406 of 406 questions shown**; `#field` 68 options; 0 console errors |
| `/questions/?field=FLD-RE-01` | 406 visible (all 406 shown) | **3 of 406** (`QST-RE-01`, `QST-RE-02`, `QST-RE-03`) |
| `/questions/?field=FLD-BI-01` | 406 visible | **8 of 406** (`QST-BI-01`… `QST-BI-08` prefix) |
| `/questions/?field=FLD-SE-01` | 406 visible | **5 of 406** (`QST-SE-01`… `QST-SE-05`) |

## Tests performed and results

**Production build and generated HTML**
- `npm.cmd run build` in `Site`: **PASS** — prebuild payload guard `57 required files present`; `astro build` completed (`3022 page(s) built in 28.67s`).
- Inspection of `Site/dist/questions/index.html`: exactly 1 inline explorer script containing `fieldIndex`; **0 matches** for `\bas\s+(HTML\w+|any|Record<|HTMLElement)`, `!<space/;`, or `<HTMLElement>`.

**Browser tests (Playwright against local build of `Site/dist`, desktop 1280×900)**

| Test | Expected | Observed | Result |
| --- | --- | --- | --- |
| `/questions/` no params | 406 visible, no errors | 406 of 406; `#field` 68 options; `#empty-state` hidden; 0 console errors | PASS |
| `?field=FLD-RE-01` | 3 questions | 3 of 406 (`QST-RE-01/02/03`) | PASS |
| `?field=FLD-BI-01` (different count) | 8 questions | 8 of 406 | PASS |
| `?field=FLD-SE-01` (different count) | 5 questions | 5 of 406 | PASS |
| `?domain=DOM-SE` | all DOM-SE questions | 51 of 406 | PASS |
| `?status=OPEN` | 244 open questions | 244 of 406 | PASS |
| `?method=MTH-001` | questions in fields registering CFD | 137 of 406 | PASS |
| `?tech=TEC-001` | questions in fields employing fluidized bed | 73 of 406 | PASS |
| `?q=RTD` | text-matched questions | 2 of 406 (`QST-RE-01`, `QST-RE-02`) | PASS |
| Combined `domain + field + status + method` | intersection | 2 of 406 (`QST-SE-01`, `QST-SE-03`) | PASS |
| URL restoration after reload (`?field=FLD-RE-01` loaded twice) | 3 visible, `#field=FLD-RE-01` | 3 of 406; control values restored | PASS |
| URL updating on control change | URL reflects filters | `#field=FLD-RE-01` → `?field=FLD-RE-01`; adding `OPEN` → `?field=FLD-RE-01&status=OPEN`; typing `RTD` → `?field=FLD-RE-01&status=OPEN&q=RTD` | PASS |
| Empty state | 0 visible, empty notice shown | `q=zzzznotfound` → 0 visible, `#empty-state` visible | PASS |
| Clearing filters back to unfiltered view | 406 visible, URL empty | via controls → `406 of 406`, `location.search === ""`, empty notice hidden | PASS |
| Question links from filtered view | valid question pages | `QST-RE-01`, `QST-RE-02`, `QST-RE-03` all loaded with correct titles | PASS |
| Unrelated page console errors | none | `/`, `/taxonomy/`, `/faculty/`, `/compare/`, `/search/`, `/explore/`, `/evidence/`, `/fields/FLD-RE-01/`, `/guides/`, `/questions/QST-RE-02/`: **0 errors** | PASS |

**Existing project validators**
- `python Scripts/validate_navigation_integrity.py`: **PASS** — `static internal links checked: 164944, broken: 0`; `search records resolved: 3019, broken: 0`.
- `python Scripts/regression_current.py`: **PASS** — `27 checks, 27 passed, 0 failed`.
- `python Scripts/validate_website.py`: **1 pre-existing baseline error** — `Derived website files changed: Site/src/data/meta.json`. Verified that `Site/src/data/meta.json` is byte-identical to `HEAD` (`git status` clean for that file); `HEAD:Site/src/data/meta.json` SHA-256 `3405b0a0…` differs from `Site/src/data/website-data-manifest.json` expectation `a401fe79…` at baseline (Windows checkout CRLF normalization vs generated manifest). Not caused by this repair; report file was restored to committed content.
- `npm.cmd run check` (`astro check`): **pre-existing tooling failure** — `@astrojs/language-server` throws `TypeError: (0, astro2tsx_1.convertToTsx) is not a function` while transforming `Badge.astro`, unrelated to the edited file. No dependencies installed or checks weakened.

## Remaining limitations

- F-01's broken filter is fully fixed in the local build, but the **published GitHub Pages site has not been deployed**; the live site will keep showing 406 questions until the owner approves and publishes this commit.
- The educational limitations documented in Iteration 136 remain: `Open`/`Partly addressed` mean collection documentation status, question wording is specialist-level, and 0 of 406 questions link directly to researchers. Those are F-07 / evidence-curation items, outside this repair's scope.
- The two pre-existing validator issues above (`validate_website.py` meta.json checksum mismatch on Windows checkout; `astro check` language-server incompatibility) are not modified or weakened.

## Final Git state

- `HEAD`: `b5ae9a1` (unchanged; no commit, push, staging, publish or deploy).
- Tracked modifications: **only** `Site/src/pages/questions/index.astro` (`M`, 10+/10-).
- Untracked files: `327` = 318 pre-existing + 8 reports from Iteration 136 + 1 report from Iteration 137 (`Reports/ITERATION_137_QUESTION_EXPLORER_REPAIR/README.md`). `git status --porcelain -uall` shows 328 lines total (1 modified + 327 untracked). No `git clean`, `git reset`, `git restore`, force operations or history rewriting used.
- Local validation HTTP server was stopped and its temporary helper script removed.

**Stop condition:** Repair and validation complete. Await explicit approval before commit, push, deployment or work on F-02.
