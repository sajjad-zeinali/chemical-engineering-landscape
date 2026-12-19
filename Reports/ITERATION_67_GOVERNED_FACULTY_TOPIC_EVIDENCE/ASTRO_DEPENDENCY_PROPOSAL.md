# Astro Diagnostics Dependency Proposal (not installed in I67)

## Current state (verified)

- Astro installed and locked: **5.18.2** (`Site/node_modules/astro`,
  `Site/package-lock.json` agree). `Site/package.json` deps: astro
  `^5.0.0`, katex, rehype-katex, remark-math. No `@astrojs/check` in
  lockfile.
- TypeScript **5.9.3** present in `node_modules` as a transitive
  dependency (not a direct dep).
- `npm run check` (`astro check`) fails: requires `@astrojs/check` +
  typescript; interactive installer declined in I66/I67.
- Existing overlapping checks: full Astro builds (compiler validates all
  templates/frontmatter execution) + `tsc --noEmit` exit 0 (plain `.ts`
  files only; `.astro` frontmatter is NOT type-checked by plain tsc —
  that gap is exactly what `@astrojs/check` closes).

## Compatible version (registry evidence gathered read-only via `npm view`)

- `@astrojs/check@0.9.12` (current latest of the 0.9.x line for Astro 5):
  peerDependencies `{ typescript: "^5.0.0 || ^6.0.0" }` — satisfied by
  the present 5.9.3, but it must become a **direct** dependency for the
  check command and for reproducibility.
  dependencies: `@astrojs/language-server ^2.17.3`, `chokidar`, `kleur`,
  `yargs`.
- Astro 5.18.2 + check 0.9.x is the supported pairing (0.9 line targets
  Astro 5; no newer major check line exists for Astro 5).

## Exact proposal (requires explicit owner approval; NOT executed)

```powershell
cd Site
npm install --save-dev @astrojs/check@0.9.12 typescript@5.9.3
npm run check
```

Expected changes:
- `Site/package.json`: adds `@astrojs/check` and `typescript` to
  `devDependencies` (direct, not transitive-only).
- `Site/package-lock.json`: adds `@astrojs/check`, `@astrojs/language-server`
  and small transitive deps (`chokidar`, `kleur`, `yargs`, vscode-languageserver
  family). No production dependency changes; no site output change.
- `npm run check` then type-checks `.astro` files. Findings must be
  classified (new vs pre-existing vs config) before any fix; expect
  possible pre-existing strictness findings in legacy templates —
  fixing only I68-introduced issues first, per established discipline.

## Alternatives considered

- Rely on builds+tsc only: leaves `.astro` frontmatter unchecked
  (the I66 changed files were covered only by build execution).
- Transitive-only typescript: fragile; `astro check` requires the
  checker package itself regardless.

## Effort/risk

Low risk, dev-only. Main cost is triaging first-run diagnostics.
Recommendation: approve and execute at I68 start, before any
presentation activation work, so new template code is checked from day one.
