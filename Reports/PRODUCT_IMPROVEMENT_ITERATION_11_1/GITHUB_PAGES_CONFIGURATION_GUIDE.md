# GitHub Pages Configuration Guide — Iteration 11.1

**Active config untouched.** Repository name unconfirmed → no guessed URL
inserted anywhere. Example file: `astro.config.pages.example.mjs` (this dir).

## Current active values (for reference only)

`Site/astro.config.mjs`: `site: 'https://example.org/che-research-landscape'`,
`base: '/che-research-landscape'`, `output: 'static'`. Works locally;
**must** be replaced before deployment (`example.org` canonicals would be wrong).

## Owner input needed (exactly two values)

1. **Publishing model** — project subpath vs. root domain (below).
2. **Owner/org login + repository name** (or custom domain) to fill `<owner>` / `<repository-name>`.

## Case A — Project subpath (most likely first release)

Published at `https://<owner>.github.io/<repository-name>/`

```js
site: 'https://<owner>.github.io/<repository-name>',
base: '/<repository-name>',
```

Tip: naming the repo `che-research-landscape` means the existing `base`
value is already correct — only `site` needs the owner login.

## Case B — Root domain (user site / org site / custom domain)

Published at `https://<owner>.github.io/` or `https://<custom-domain>/`

```js
site: 'https://<owner>.github.io',   // or the custom domain
base: '/',
```

## Everything else stays identical

Plugins (`remark-math`, `fixMultilineMath`, KaTeX chain), `inlineStylesheets`,
chunk warning limit, and `BASE_URL`-based links are deployment-independent.
Only the two values change. Full commented example:
`astro.config.pages.example.mjs` in this directory — copy values from it
at publication time, do not copy the file over the active config blindly.

## Deployment mechanism (recommendation, not enacted)

GitHub Actions: `setup-node` (24) → `npm ci` → (optional provenance:
`python Scripts/build_website_data.py` + `validate_website.py` gate) →
`npm run build` → upload-pages-artifact/deploy-pages. Keeps `dist/` out of
Git, matches the proven Iter. 11 clean-room build (~32s). No workflow file
was created (brief: do not activate deployment).

## Pre-deploy checklist

- [ ] Owner confirms Case A or B + fills `<owner>`/`<repository-name>`
- [ ] `site`/`base` updated in `Site/astro.config.mjs` only (owner-approved edit at publication)
- [ ] Local `npm run build` + `validate_website.py` pass with new base
- [ ] Spot-check asset/link resolution under subpath (preview server)
