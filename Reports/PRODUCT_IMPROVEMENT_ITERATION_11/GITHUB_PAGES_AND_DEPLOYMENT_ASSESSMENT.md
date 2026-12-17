# GitHub Pages and Deployment-Readiness Assessment — Iteration 11

**Nothing was created, pushed, enabled, or deployed.** This assessment
describes what *would* be needed, so the owner can approve it knowingly.

## Current state (inspected)

- Output: fully static (`output: 'static'` in `Site/astro.config.mjs`) —
  ideal for GitHub Pages.
- Link discipline: layouts/pages use `import.meta.env.BASE_URL` with
  normalized trailing slash (e.g. `BaseLayout.astro` favicon/brand/nav) —
  subpath-safe **provided `base` is correct**.
- Hardcoded placeholder: `site: 'https://example.org/che-research-landscape'`,
  `base: '/che-research-landscape'` in `astro.config.mjs`.
- No CI/deploy workflow exists (`.github/` absent); no custom domain/CNAME.

## What GitHub Pages deployment would require (owner-approved steps)

1. **Choose publishing model:**
   - *Project site* (`<user>.github.io/<repo>/`): set
     `base: '/<repository-name>'` and `site: 'https://<user>.github.io/<repo>'`.
   - *User/org site or custom domain root:* `base: '/'`, `site: 'https://<domain>'`.
   This is a **one-file, two-line change** to `astro.config.mjs` — not made
   here (preservation rule: no overwriting existing files; also the repo
   name is unknown until the owner creates it).
2. **Publish mechanism (pick one):** (a) deploy-from-branch — point Pages at
   build output (requires committing `dist/` or a `docs/` build copy —
   conflicts with current `.gitignore`, so not recommended); or
   (b) **GitHub Actions workflow** running `npm ci && npm run build` and
   uploading `Site/dist/` via `actions/upload-pages-artifact` —
   **recommended**: reproducible, keeps `dist/` out of Git, matches the
   proven clean-room build. A workflow file was *designed* for but **not
   created** here, per "preparation only / do not deploy" scope. Sketch:
   `actions/setup-node@v4` (node 24) → `npm ci` → `npm run build` → deploy Pages.
3. **Data step in CI (optional):** if committed derived data
   (`Site/src/data/`) is trusted, CI needs only `npm ci && build`.
   For full provenance, CI can also run
   `python Scripts/build_website_data.py` first (Python available on
   runners) — recommended for the release pipeline, with validator step
   (`validate_website.py`) as a gate.
4. **404 behaviour:** Astro emits `404.astro` page — Pages serves it
   automatically. SPA fallback not needed (MPA, 2,960 static pages).

## Risks / notes

- `base` mismatch is the #1 Pages failure mode (broken assets/links). The
  current `/che-research-landscape` base **will break** under any repo name
  that isn't literally `che-research-landscape`. Flagged in README deploy
  notes.
- Canonical/OG URLs derive from `site` — placeholder `example.org` must be
  replaced before any public deployment, or share cards/sitemap point to a
  dead domain.
- No server code, env secrets, or database — Pages compatibility is total
  once (1)–(2) are done. Build time ~32s locally; CI equivalent expected.
- Repository size for Pages source: fine (<100 MB public tree; largest file
  3.89 MB excluded cache).

## Verdict on this axis

**Deployment-ready after two owner decisions** (repo name → `base`/`site`
values; Actions-vs-branch publishing) and the licence decision.
No technical rework needed.
