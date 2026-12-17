# Validation Results — Iteration 11.1

Targeted checks only (docs-only iteration; no rebuild required or run).

| # | Check | Method | Result |
|---|---|---|---|
| W1 | Phase 3 freeze intact | `python Scripts/verify_freeze_checksums.py` (read-only) after all edits | **PASS** — 109 verified, 0 problems |
| W2 | Release 1.5 intact | SHA-256 re-verification of all 133 manifest files + self-hash (read-only) | **133 files, 0 mismatches; self-hash match** |
| W3 | `Site/README.md` edit integrity | `Compare-Object` backup vs. live file | Only the 4 recorded edits; backup = original 5,052 bytes; no other lines changed |
| W4 | Root README consistency | Cross-checked counts/commands vs. `meta.json`, `package.json`, builder header | Consistent (see `DOCUMENTATION_CONSISTENCY_REVIEW.md`) |
| W5 | Faculty privacy scan | Schema keys + email/phone/mailto pattern counts (values never printed) | 0 / 0 / 0 in all four files |
| W6 | No Git / publish actions | `Test-Path .git` = False; no LICENSE created; no workflow added | Confirmed untouched |
| W7 | Preservation | File register review | 1 permitted edit (`Site/README.md`, backed up); all else new files; **0 deletions/moves/renames** |
| W8 | Build still valid | Not re-run: change set is documentation-only (`Site/README.md` not consumed by build; report-dir examples inert) | No rebuild triggered per brief §10 ("unless relevant change") |

## Notes

- `astro.config.pages.example.mjs` lives in this report directory with
  placeholder `<owner>` tokens — syntactically illustrative only, never
  loaded by the site (not in `Site/`). No production-looking URL inserted.
- Accessibility wording in root README retains Iter. 10 boundary
  (keyboard + AX-tree verified; screen-reader session pending).
