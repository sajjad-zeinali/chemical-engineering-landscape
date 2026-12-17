# Documentation Consistency Review — Iteration 11.1

## Audiences

- **Root `README.md`** (created Iter. 11): public/first-visitor document.
- **`Site/README.md`**: developer/build document (prerequisites, pipeline,
  data flow, routes, components, contributor path). Genuinely a developer
  doc — updating it was necessary and permitted (brief §7), with original
  preserved first.

## `Site/README.md` — permitted edit (original preserved)

- **Backup:** `Reports/PRODUCT_IMPROVEMENT_ITERATION_11_1/Site_README_ORIGINAL_BACKUP.md`
  (byte copy, 5,052 bytes = original size, taken before editing).
- **Exactly 4 edits** (verified by diff vs. backup; 84→86 lines):
  1. Added developer-doc header + pointer to root README.
  2. "built only from CONTENT-RELEASE-1.2" → **1.5** (133-checksum sentence unchanged — still 133 in 1.5).
  3. "Sole authoritative current data: …1.2…" → **1.5**.
  4. Search row: "1,658 records from release 1.2" → "**2,959 records from release 1.5**" (clean-room builder count, Iter. 11).
  5. (within edit 3's paragraph) "create a documented new freeze" → "new content release (immutable; corrections in history)" — matches actual 1.2→1.5 process.
- Unchanged & still accurate: 67 field docs, 101 professors, 22 trends, tiers 150/214/124, 1,301 links, build commands, `cmd /c npm.cmd` note.
- No other existing documentation edited.

## Root `README.md` review

| Check | Result |
|---|---|
| Project description / audience | Accurate; no overclaim |
| Counts (9/67/301, 101 faculty, 516 sources, 1,000 claims, 1,301 links, 248 topics, 406 questions, 219 pubs, 22 trends) | Match Release-1.5-derived `meta.json` (Iter. 11) |
| Build instructions | Consistent with `package.json` scripts, lockfile, builder header (verify→builder→`npm ci`→build→validate); Windows note present; Node 24+/Python 3.11+ correct |
| Accessibility wording | "keyboard- and accessibility-tree-verified; manual screen-reader session pending" — **no WCAG claim** ✓ |
| Release info | 1.5 authoritative; freeze = provenance ✓ |
| Licensing status | "under review; reading/evaluation" + pointer to licensing package — accurate, no licence asserted ✓ |
| Unsupported claims | None found (tiers = evidence strength; trends qualitative; gaps shown) |

## Minor known inconsistency (no action without owner approval)

`Site/src/data/summary.json` still stamped `release: CONTENT-RELEASE-1.2`
(it is builder-derived; `meta.json` correctly says 1.5). Fix = next builder
run regenerates derived data — do not hand-edit. Cosmetic; flagged in
Iter. 11, carried here for the publication checklist.
