# Owner Decision Package A — Dependency Installation (NOT executed)

**Request AUTH-DEPS-1:** install `@astrojs/check@0.9.12` +
`typescript@5.9.3` as devDependencies in `Site/`.

## Reconfirmed facts (I70)

- Astro locked/installed: **5.18.2** (`Site/package.json` ^5.0.0; lockfile agrees).
- `@astrojs/check@0.9.12`: peer `typescript ^5.0.0 || ^6.0.0` (registry
  re-queried read-only in I70, unchanged); deps `@astrojs/language-server
  ^2.17.3`, chokidar, kleur, yargs.
- TypeScript 5.9.3 present transitively; must become direct for a
  reproducible `astro check`.
- Current coverage without it: full builds (compiler) + `tsc --noEmit`
  (plain .ts only). `.astro` frontmatter typing is the uncovered gap
  (I66–I69 templates relied on build-time execution only).

## Exact proposed commands (owner/operator executes)

```
cd Site
npm install --save-dev @astrojs/check@0.9.12 typescript@5.9.3
npm run check
```

## Expected changes

- `Site/package.json`: two devDependency lines added.
- `Site/package-lock.json`: adds checker + language-server tree
  (dev-only; no production runtime change, no site output change —
  verify by two-build hash comparison like I70's).
- Possible first-run diagnostics in legacy `.astro` templates:
  classify before fixing; fix only issues in files touched by the
  installing iteration initially.

## Risks

Low: dev-only tooling; rollback = remove the two devDeps + lockfile
revert. Main risk is triage noise, not product behaviour.

## Validation after approval

`npm run check` output classified in the installing iteration's report;
full suite (register/relevance/regression/navigation/website/freeze)
re-run; two-build determinism re-proven.
