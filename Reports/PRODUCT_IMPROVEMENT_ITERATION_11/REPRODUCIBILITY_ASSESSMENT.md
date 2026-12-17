# Reproducibility Assessment — Iteration 11

## Verdict: REPRODUCIBLE (clean-room proven)

A new contributor can clone, install, and build. Proven in an isolated
temporary copy (`<project-root>/AppData\Local\Temp\opencode\iter11-cleanroom`)
containing only `Data/`, `Scripts/`, `Site/src` + `public`, `package.json`,
`package-lock.json`, `astro.config.mjs`, `tsconfig.json` — **no**
`node_modules`, **no** `dist`. The original working environment was never
touched.

## Clean-room evidence (this iteration)

| Step | Command | Result |
|---|---|---|
| Freeze verification (in-place, read-only) | `python Scripts/verify_freeze_checksums.py` | `PHASE3-FREEZE-2026-12-12` — **109 verified, 0 problems, PASS** |
| Release manifest check (in-place, read-only) | inspected `RELEASE_MANIFEST.json` | `CONTENT-RELEASE-1.5`, **133 files** |
| Data generation (clean room) | `python Scripts/build_website_data.py` | exit 0 — 133 release files verified; 23 site data files; 2,959 search/discovery records; 14,179 edges, 0 skipped; 67 derived Markdown docs; 1,301 claim–source links; tiers 150/214/124 |
| Dependency install (clean room) | `npm ci` (lockfile) | exit 0 (warnings only: `sharp`/`esbuild` postinstall allow-scripts notice; build unaffected) |
| Production build (clean room) | `npm run build` | exit 0 — **2,960 pages built in 32.06s, 0 errors** (matches Iteration 10) |
| Site validation (clean room) | `python Scripts/validate_website.py` | **0 errors / 0 warnings / 2,960 pages / 96,385 links** |

An intermediate validator error in the clean room (missing
`Global_Research_Taxonomy/` in the partial copy) was a copy-completeness
artifact, resolved by copying that directory; final clean-room result is
above. The in-place freeze check passed independently.

## Environment facts

- Node **v24.18.1**, npm **11.16.0**, Python **3.11.15** on this machine;
  `Site/README.md` requires Node v24+ / Python 3.11+ — consistent.
  Root `.nvmrc` (`24`) added this iteration; no `engines` field exists in
  `package.json` (optional polish, owner-approved only).
- Package manager: **npm with committed `package-lock.json`** (201 KB) —
  `npm ci` used for the test. `package.json` is `"private": true`
  (prevents accidental publishing; harmless on GitHub).
- Dependencies: `astro ^5`, `katex`, `rehype-katex`, `remark-math` only.
  No runtime/external services; no env vars; no secrets required.
- No hardcoded absolute machine paths in `Site/src/` or `Scripts/`
  (searched `<user-profile>` / `<drive>:…` patterns — **no matches**); scripts
  derive paths from `__file__`. Build is case-sensitive-safe in practice
  (Astro content globs matched 67/67 fields in clean room).

## Caveats for a future contributor

1. `astro.config.mjs` hardcodes `site: https://example.org/…` and
   `base: '/che-research-landscape'` — local `astro dev` works, but
   deployment under any other subpath requires changing `base` (see
   Pages assessment). Not a build blocker.
2. Windows PowerShell may block `npm.ps1`; use `cmd /c npm.cmd …`
   (already noted in root README).
3. `npm ci` emits allow-scripts warnings for `sharp`/`esbuild`
   postinstalls in this environment; an unrestricted `npm ci` on a
   normal contributor machine runs them. Build succeeds regardless
   here — flag for owner awareness, not a blocker.
4. Full pipeline order matters: builder **before** `npm run build`
   (builder verifies Release 1.5 checksums and aborts on mismatch).
