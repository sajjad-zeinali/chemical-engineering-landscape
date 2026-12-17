# GitHub Pages Readiness Notes — Iteration 1

**Date:** 2026-12-14
**Status:** Readiness notes only. No publishing, remote changes or deployment workflow edits were performed.

## Current static configuration

`Site/astro.config.mjs`:

- `output: 'static'`
- `site: 'https://example.org/che-research-landscape'`
- `base: '/che-research-landscape'`
- `build.inlineStylesheets: 'auto'`
- Rehype: local citation-stripping plugin, new local heading-ID plugin, `rehype-katex`
- No adapter, server output, environment secrets or runtime API.

## Observations

1. **Static-only build confirmed.** All 1,658 routes are plain HTML. Search reads a build-time `search-index.json` with `fetch(basePath + 'search-index.json')`, where `basePath` comes from `import.meta.env.BASE_URL`, so it works under a repository subpath.
2. **Internal links are base-aware.** Layout, components and pages use `import.meta.env.BASE_URL` with a normalised trailing slash. New links added in this iteration (hero actions, domain cards, entry-point cards, TOC hashes) follow the same pattern or are fragment-only, so no absolute-path assumption was introduced.
3. **Assets are local.** KaTeX fonts and CSS are bundled into `dist/_astro/`; the favicon is base-relative. There are no CDN, font-service or tracking requests.
4. **404 route exists** (`dist/404.html`), which GitHub Pages can use directly.
5. **The glow pseudo-element overflow found on mobile was fixed** by anchoring it within the shell at ≤640 px; this also avoids an unintended horizontal scroll on subpath hosting.

## Readiness issues to resolve in a dedicated later stage

| Issue | Why it matters | Recommended action (not done here) |
|---|---|---|
| `site` is the placeholder `https://example.org/...` | Astro uses `site` for canonical/absolute URL generation. It should match the real Pages URL. | Replace with the actual `https://<owner>.github.io/<repo>/` when the repository identity is known. |
| `base` must equal the repository name | A mismatch breaks assets and links on a project Pages site. | Confirm the repository slug and keep `base` in sync; use `/` only for a user/organisation root site. |
| No deployment workflow or `CNAME` was added | Publication mechanics are out of scope for this iteration. | Add a GitHub Actions Pages workflow (or use the built-in Pages source) in the dedicated deployment stage. |
| `astro check` requires extra dev dependencies | Not a deployment blocker, but static type checking is unavailable with the current locked dependency set. | Decide whether adding `@astrojs/check` + `typescript` as dev dependencies is acceptable, then run it in CI. |
| Inherited malformed math on `FLD-EN-07` / `FLD-EN-08` | Rendering issue, not a deployment issue. | Address editorially in a content stage; do not modify the authoritative release without a new documented release. |

## Verdict for this iteration

No change in this iteration introduces a server-side dependency or a GitHub Pages blocker. The site remains deployable as a static directory at `/che-research-landscape/`. The placeholder `site` URL and the absence of a deployment workflow are deliberately recorded for a later dedicated stage.
