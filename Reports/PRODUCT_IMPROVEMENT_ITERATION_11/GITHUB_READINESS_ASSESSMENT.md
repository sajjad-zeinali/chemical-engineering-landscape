# GitHub Readiness Assessment — Iteration 11

**Date:** 2026-12-17 · **Baseline:** `CONTENT-RELEASE-1.5` (unchanged)

## Overall

Technically ready. The blockers to a public repository are decisions (licence,
publication scope, repository identity) plus the mechanical step of putting
the tree under Git for the first time — deliberately **not** done here.

## Category 1 — Suitable for public release

| Material | Evidence |
|---|---|
| Website source (`Site/src/`, `Site/astro.config.mjs`, `tsconfig.json`) | Original Astro code; no secrets; links use `BASE_URL` |
| Canonical taxonomy & research data (`Data/Releases/CONTENT-RELEASE-1.5/`, `Data/registry/`, `Data/taxonomy/`, `Data/faculty/`, `Data/publications/`, `Data/trends/`) | Structured original records, checksummed (133-file manifest); bibliographic metadata only — no abstracts stored (field-verified) |
| Historical releases 1.1–1.4 + Phase 3 freeze | Immutable provenance; release READMEs document corrections; include to preserve audit chain |
| Validation/build scripts (`Scripts/`) | Original Python tooling; no credential references found |
| Root methodology/architecture docs (`*.md`, `Data/DATA_DICTIONARY.md`, `Data/EVIDENCE_AUTHORITY_POLICY.md`) | Original project writing |
| Generated site data (`Site/src/data/`, `Site/src/content/fields/`, `Site/public/search-index.json` + `discovery-index.json`) | Deterministic builder output; committing it lets visitors build without Python. Regenerable — see reproducibility report |
| Favicon (`Site/public/favicon.svg`) | Only image asset in the site; appears project-original (owner to confirm) |

## Category 2 — Suitable after clarification or review

| Material | Review needed |
|---|---|
| `Reports/` iteration/audit reports (51 MB incl. screenshots) | Professional record; recommend publishing final reports (`EXECUTIVE_SUMMARY`, verdicts, audits) and reviewing screenshot bulk. Harmless but large; owner decides depth |
| `Site/README.md` | **Stale**: describes Release 1.2 / 133 checksums re 1.2; builder reads 1.5 (`build_website_data.py:1-24`). Needs owner-approved update before release; root `README.md` (new) is accurate meanwhile |
| `Site/src/data/summary.json` | Derived file still stamped `release: CONTENT-RELEASE-1.2` while `meta.json` says 1.5 — minor inconsistency; regenerate or annotate at release time (do not hand-edit derived data) |
| Faculty records (`Data/faculty/`, derived `faculty.json`) | Public professional information (names, affiliations, publications, DOIs). No contact details found in schema. Owner should confirm no personal emails/phones/private notes exist in free-text fields before publishing |
| `Global_Research_Taxonomy/fields/*.md` | Original field documents superseded as website input by Release 1.5 copies; publish as provenance or exclude — owner choice |
| Empty dirs `Personal_Research_Exploration/`, `Research_Opportunities/` | Empty; Git does not track empty dirs. Note only |

## Category 3 — Potentially private or sensitive (recommend excluding from public repo)

| Material | Reason |
|---|---|
| `Site/node_modules/` (141 MB), `Site/dist/` (43.8 MB), `Site/.astro/` | Reinstallable/regenerable build artifacts — excluded via new `.gitignore` |
| `Reports/**/\_scratch*/`, `Reports/**/\_working*/` | Intermediate working copies duplicating release data (~several MB each) |
| `Reports/POST_CORRECTION_AUDIT_5_2/_external_cache.json` (3.89 MB — largest file in project) | Audit cache artifact; no public value |
| Any future `.env*` | None exist today; `.gitignore` blocks them |

Nothing in Category 3 was deleted or moved — exclusion is a recommendation
for the future repository snapshot, per preservation rules.

## Category 4 — Rights/licensing uncertain

See `LICENSING_AND_RIGHTS_ASSESSMENT.md`. Summary: original code and writing
are the owner's to license; structured data needs an explicit choice;
bibliographic metadata (titles/DOIs) is factual but database-rights regimes
vary; dependency licences (Astro/KaTeX/etc., all permissive) must simply not
be stripped. **No LICENSE file was created.**

## Size & history risks

- Largest single file: 3.89 MB (Category 3 cache). Typical repo total
  excluding `node_modules`/`dist`/scratch: **<100 MB** — well within GitHub
  limits (100 MB/file hard limit; 1 GB soft repo guidance).
- **No Git repository exists** (`no .git at root`): no history to audit, no
  accidental prior commits of sensitive material, and no `git log` exposure
  risk. First `git init` + commit is an owner-approved future step.
- No `.gitignore` existed before this iteration; one was created new
  (root `.gitignore`) without altering any existing file.
