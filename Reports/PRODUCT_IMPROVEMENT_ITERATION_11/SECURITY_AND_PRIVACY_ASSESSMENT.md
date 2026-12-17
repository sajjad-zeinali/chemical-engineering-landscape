# Security and Privacy Assessment — Iteration 11

**Method:** filename inventory, configuration-reference inspection, and
content pattern scans. No secret-bearing file was opened (none exist).
No secret values were printed. Any future finding of this type must be
reported by location/type only and remediated only with explicit approval.

## Findings

| Check | Result |
|---|---|
| `.env*` files anywhere in tree | **None found** (recursive filename search, incl. hidden) |
| Credential-shaped assignments in `Scripts/` (`api_key`/`secret`/`password`/`token`/`credential`/`private_key` + `:`/`=`) | **No matches** |
| Machine absolute paths (`<user-profile>`, `<drive>:…`) in `Site/src/` | **No matches** |
| External runtime dependencies (CDN fonts/scripts/APIs in CSS/layout) | **None** — no `http(s)://` refs in `global.css`/`BaseLayout.astro`; site is fully static/offline-buildable |
| Git tracking / history exposure | **Not applicable — no Git repository exists.** Nothing has ever been committed, so no secret can have leaked via history. First-commit hygiene is governed by the new root `.gitignore` |
| Personal data in public schemas | Source/publication/faculty schemas inspected by key: names, affiliations, DOIs, journals, years. **No email/phone/address fields observed.** Owner should still eyeball free-text fields (`notes`, `research_topic_source`) before publishing |
| Local-only material to exclude | `node_modules` (141 MB), `dist` (43.8 MB), `.astro` cache, `Reports/**/_scratch*/`, `**/_working*/`, `_external_cache.json` (3.89 MB) — all covered by new `.gitignore`; nothing deleted locally |

## New protections created (new files only — nothing overwritten)

- Root `.gitignore`: `node_modules/`, `Site/dist/`, `Site/.astro/`,
  `.env`, `.env.*` (except `.env.example`), `__pycache__/`, `.venv/`,
  editor/OS noise, `**/_scratch*/`, `**/_working*/`,
  `Reports/**/_external_cache.json`.
- Root `.nvmrc`: pins Node 24.

No pre-existing `.gitignore` existed to preserve rules from (verified:
recursive search empty before creation).

## Residual risks / owner actions before publishing

1. **Free-text sweep:** grep-derived schemas were checked, but prose fields
   in `Data/faculty/` and field documents were not line-audited for personal
   notes. Recommend a one-pass owner review (publication scope decision).
2. **First-commit discipline:** run `git status` review + a secret scan
   (e.g. `gitleaks`) before the first push; never `git add -A` blindly
   until the `.gitignore` exclusions are confirmed in `git status`.
3. **Screenshots in `Reports/**/screenshots/`** may show local paths/URLs in
   browser chrome. Owner to glance before publishing those folders.
4. No destructive remediation is needed or proposed: **no secret was found.**

## Privacy statement accuracy

The website presents professional/public information about researchers
(names, institutions, publications). The README describes counts and tiers
only. No claim of personal-data processing beyond what is in the records
is made, and none should be added without owner review.
