# AUTH-DEPS-1 — Dependency Installation (installed; check command blocked upstream)

## Executed exactly as authorized

```
cd Site && npm install --save-dev @astrojs/check@0.9.12 typescript@5.9.3
```

- `Site/package.json`: +4 lines (`devDependencies` block only).
- `Site/package-lock.json`: +960/−4 (checker tree: @astrojs/check 0.9.12,
  @astrojs/language-server 2.17.4, @volar/* 2.4.34, @astrojs/astro2tsx 0.1.6,
  typescript 5.9.3 promoted to direct devDependency).
- No production dependency changes. `npm run build` re-verified PASS
  after installation (3005 pages post-dedup also PASS).

## `astro check` failure (upstream, not project code)

```
Error: TypeError: (0 , astro2tsx_1.convertToTsx) is not a function
  at @astrojs/language-server/dist/core/astro2tsx.js:22
```

Root cause: `@astrojs/language-server@2.17.4` (the version resolved by
`@astrojs/check@0.9.12`'s `^2.17.3` range) requires
`@astrojs/astro2tsx.convertToTsx`; the installed
`@astrojs/astro2tsx@0.1.6` (satisfying `^0.1.6`) does not export it
against astro 5.18.2's compiler stack. The checker crashes while
transforming the first `.astro` file (Badge.astro) and produces **zero
diagnostics against project code**. 0.9.12 is the latest published
`@astrojs/check` (registry re-queried I71), so no in-pin upgrade path exists.

## Classification and boundary

- Installation scope: COMPLETE as authorized.
- Check execution: BLOCKED by upstream incompatibility. Fixing it
  (different check/language-server/astro2tsx versions, or an npm
  override) would exceed AUTH-DEPS-1's exact pins → stopped here per
  the brief's boundary rule; documented for a future decision.
- No project code was changed in response; no diagnostics were
  suppressed (none were ever produced).
- Existing coverage continues: full Astro builds + `tsc --noEmit`
  (I66–I70), now joined by an installed-but-crashing checker binary.
  Recommend owner decision: authorize a version-pairing adjustment
  (e.g. newer language-server line) or accept build+tsc coverage.
