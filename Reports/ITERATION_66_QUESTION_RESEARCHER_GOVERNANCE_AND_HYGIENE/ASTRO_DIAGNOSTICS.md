# Astro Diagnostics

## Command attempted

`npm run check` (`astro check`) in `Site/`, non-interactively.

## Result: tooling unavailable — pre-existing configuration gap

```
> astro check
To continue, Astro requires the following dependency to be installed: @astrojs/check
[ERROR] [check] The `@astrojs/check` and `typescript` packages are required for this command to work.
```

`@astrojs/check` is **not** in `Site/package.json` dependencies (only
`astro`, `katex`, `rehype-katex`, `remark-math`); `typescript` exists in
`node_modules` only as a transitive dependency. Installing
`@astrojs/check` would modify `package.json`/`package-lock.json` —
a dependency installation that this iteration's constraints (and the
harness contract) do not authorize without explicit user approval. The
install prompt was declined; nothing was installed.

## Classification

| Finding | Class | I66-caused? |
|---|---|---|
| `@astrojs/check` missing; `astro check` cannot run | Configuration/tooling gap, pre-existing | No |
| Interactive install prompt | Tooling behaviour | No |
| Code errors/warnings from the checker | **None obtainable** | n/a |

No finding was suppressed: there is no checker output to suppress.
This is recorded as an open tooling gap, not a pass.

## Diagnostics actually executed

- **Astro compiler (full builds):** two complete `npm run build` runs
  succeeded (3,006 pages each) — every changed `.astro` template
  (`StatusBadge.astro`, `BaseLayout.astro`, `questions/[id].astro`)
  compiles and renders. Runtime frontmatter errors would fail the
  build; none occurred.
- **`tsc --noEmit -p tsconfig.json`:** exit 0. Covers the plain
  TypeScript library (`src/lib/publicLabels.ts` etc.); plain `tsc`
  does not type-check `.astro` frontmatter — stated here so the check
  is not over-claimed.
- **Project validators:** website validator 0 errors/0 warnings;
  navigation integrity OK; regression 22/22; relevance validator 11/11
  (see `REGRESSION_AND_INTEGRITY.md`).

Recommendation (I67, with approval): add `@astrojs/check` (+ pinned
typescript) as a devDependency and run `npm run check` in CI; then
re-classify any resulting diagnostics, fixing only I67-introduced
issues as before.
