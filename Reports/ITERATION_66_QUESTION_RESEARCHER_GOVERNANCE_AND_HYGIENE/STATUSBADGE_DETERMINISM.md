# StatusBadge Determinism

## Cause (byte-level, identified before changing code)

`Site/src/components/StatusBadge.astro` derived the hint element ID as:

```ts
const hintId = hint ? `status-hint-${code}-${Math.random().toString(36).slice(2, 8)}` : '';
```

Every badge instance with a hint therefore emitted a fresh random
6-character suffix per build (pre-change dist sample:
`status-hint-PARTIALLY_SUPPORTED-8s773m`, `-fe43b2`, `-068jzc`, …;
8,499 hint elements site-wide). Two builds of identical source could
never be byte-identical wherever a StatusBadge with a hint rendered —
this, not build ordering, was the nondeterminism source.

## Fix

Deterministic, collision-safe IDs derived from
`page path + status code + hint text + per-page occurrence counter`
(Map on `globalThis`, keyed per page). Properties:

- **Unique per instance:** repeated identical badges on one page get
  incrementing counters (`…-1`, `…-2`, …); verified 0 pages with
  duplicate hint IDs after the change.
- **Stable across build orders:** the page path is part of the key and
  within-page render order is DOM order, so page generation order
  cannot change an ID's assignment.
- **Accessibility preserved:** `aria-controls`/`aria-describedby` still
  reference the real hint element ID; the toggle script interacts via
  DOM traversal (`closest('.status-wrap')`, `querySelectorAll`) and
  never reads the ID value (verified: no `getElementById` in the
  component), so behaviour is unchanged.
- Code is sanitized for ID use (`[^A-Za-z0-9_-]` → `-`, hyphen-safe).

## Verification (executed)

Two consecutive clean-equivalent builds (`npm run build`, 3,006 pages
each, ~29s and ~32s). SHA-256 manifest of every dist file
(`dist_hashes_build1.json`, `dist_hashes_build2.json` in this
directory): **3,118 files, 0 differing, identical key sets.**
Post-change scans: 8,499 hint IDs, 0 pages with duplicates.
