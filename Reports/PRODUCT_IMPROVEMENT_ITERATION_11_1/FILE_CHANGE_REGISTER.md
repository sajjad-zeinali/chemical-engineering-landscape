# File Change Register — Iteration 11.1

## Permitted edit to existing file (1) — with original preserved

| File | Original preserved at | Exact changes |
|---|---|---|
| `Site/README.md` | `Reports/PRODUCT_IMPROVEMENT_ITERATION_11_1/Site_README_ORIGINAL_BACKUP.md` (5,052 bytes, copied before editing) | (1) Developer-doc header + root-README pointer added. (2) Intro: Release 1.2→**1.5**. (3) Data-flow bullet: 1.2→**1.5**. (4) Search row: 1,658/1.2→**2,959/1.5**. (5) "new freeze"→"new content release (immutable…)" wording. Verified by diff (84→86 lines) |

Reversibility: restore backup over `Site/README.md` (owner action) returns
byte-identical original.

## Newly created files

| File | Purpose |
|---|---|
| `Reports/PRODUCT_IMPROVEMENT_ITERATION_11_1/EXECUTIVE_SUMMARY.md` | §11.1 |
| `…/PUBLIC_REPOSITORY_BOUNDARY.md` | §11.2 |
| `…/RECOMMENDED_PUBLIC_REPOSITORY_STRUCTURE.md` (+ checklist) | §11.3 |
| `…/LICENSING_DECISION_PACKAGE.md` | §11.4 |
| `…/REPORTS_PUBLICATION_ASSESSMENT.md` | §11.5 |
| `…/FACULTY_AND_PRIVACY_REVIEW.md` | §11.6 |
| `…/DOCUMENTATION_CONSISTENCY_REVIEW.md` | §11.7 |
| `…/GITHUB_PAGES_CONFIGURATION_GUIDE.md` | §11.8 |
| `…/astro.config.pages.example.mjs` | Safe example config (inert; placeholders only) |
| `…/OWNER_DECISION_SHEET.md` | §11.9 |
| `…/VALIDATION_RESULTS.md` | §11.10 |
| `…/FILE_CHANGE_REGISTER.md` | §11.11 (this file) |
| `…/FINAL_VERDICT.md` | §11.12 |
| `…/Site_README_ORIGINAL_BACKUP.md` | Preserved original of edited file |

## Explicit confirmation

- ❌ Nothing deleted, moved, or renamed
- ❌ No release/freeze/data/script/config modified (`astro.config.mjs` untouched)
- ❌ No `LICENSE` created · ❌ Git not initialized · ❌ Nothing committed, pushed, deployed, or published
- ❌ No secret-bearing file opened; no personal values exposed (counts/IDs only)
- ✅ Single permitted documentation edit fully backed up and diff-recorded above
