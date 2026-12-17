# Iteration 13.3 Report — Publication Governance, Licensing & GitHub Project Configuration

**Date:** 2026-12-17 · **Repo name selected:** `chemical-engineering-landscape` (Project Pages)
**Verdict: `READY_WITH_QUALIFICATIONS`** · This report is **untracked**. No remote/push/deploy/publication occurred.

## Commits this iteration (branch `main`)

| Hash | Message | Contents |
|---|---|---|
| `4ce21d7` | `docs: record documentation path sanitization` | Iter. 13.2 report only (Part 5; scan clean — redacted shapes only) |
| `65110b2` | `chore: add licensing architecture, Pages configuration and faculty disclaimer` | LICENSE, LICENSE-CONTENT, LICENSE-DATA, NOTICE, README, astro.config, faculty index, pages workflow (8 files) |
| `345e8a5` | `fix: use syntactically valid Pages placeholder URL so builds pass` | astro.config `site` (see below) |
| `e72e395` | `fix: update site validator base path for Pages` | `Scripts/validate_website.py` hard-coded base |

## Licensing architecture implemented

- **`LICENSE` — MIT:** original code (`Site/src`, config, `Scripts/`). Holder line uses the
  configured Git identity name (“Sajjad”) — owner may amend to full legal name.
- **`LICENSE-CONTENT` — CC BY 4.0:** original prose/docs (READMEs, methodology, field narratives, release notes).
- **`LICENSE-DATA` — CC0 1.0:** project-authored structured taxonomy/datasets *to the extent
  the owner holds rights to dedicate them*; explicit scope limits (no rights in underlying
  third-party works/facts; no full text/abstracts relicensed).
- **`NOTICE`:** all five required clarifications (facts/DOIs don't transfer publication
  ownership; third-party assets keep original licenses; inclusion ≠ endorsement;
  no full-text/abstract relicensing) + deps note (astro/katex/rehype-katex/remark-math = MIT,
  verified Iter. 11.2) + provenance rule.
- **Owner-provided statement (recorded):** original project work was created by the owner
  using OpenCode. Scoped to original project work only — not extended to third-party
  publications/assets/external material. AI/tool authorship confers no rights over
  third-party material, and none is claimed.

**Unresolved asset rights:** `Site/public/favicon.svg` — sole project image asset;
originality **not established from project evidence**. NOTICE states it must be
owner-confirmed or replaced before public release. No other images/fonts/icons in
site assets (KaTeX fonts ride inside the MIT katex package). No license provenance invented.

## Faculty disclaimer locations

Exact sentence added to: (1) `Site/src/pages/faculty/index.astro` (under the lede);
(2) root `README.md` faculty-mapping section; (3) `NOTICE`; (4) LICENSE-CONTENT attribution note.
No contact details added; identifiers/links unchanged (public professional info only, Iter. 11.1/12).

## Repository identity & Pages configuration

- Repo: **`chemical-engineering-landscape`** → Project Pages at
  `https://<github-owner>.github.io/chemical-engineering-landscape/`
- `Site/astro.config.mjs`: `base: '/chemical-engineering-landscape'` (correct for project site);
  `site: 'https://github-owner.github.io/chemical-engineering-landscape'` — **`github-owner` is a
  syntactically-valid placeholder token the owner must replace** with the real username/org
  (unknown from project evidence; deliberately not guessed). Angle-bracket placeholders fail
  Astro URL validation (found + fixed this iteration, `345e8a5`). Canonical/OG URLs are wrong
  until the token is replaced; nothing deploys before then, so no live harm.
- `.github/workflows/pages.yml` (new, inert until push + Pages enabled by owner):
  Python 3.11 builder (checksum-gated on 1.6) → Node 24 `npm ci` → build → validate →
  upload-pages-artifact → deploy-pages. YAML parsed OK (jobs build/deploy).
- Local reproducibility preserved: `npm run build` passes (2,960 pages); validator base
  fixed to match (`e72e395`) and passes 0/0.

## Historical path exposure — recommendation (Part 4; nothing performed)

18 historical reports contain Class-C user paths; they are committed history since
`2510070`. Editing current files does not purge earlier blobs.

- **A. Rewrite local history** (e.g. filter-repo string replacement): cheap *now* (3→7 local
  commits, never pushed, no collaborators), but rewrites audit-evidence file bytes,
  creates dangling-object hygiene duties, and only pays off if the public repo is to carry
  *identical* history. Becomes expensive/risky after any push or collaborator.
- **B. Clean public snapshot (RECOMMENDED):** export a reviewed, sanitized tree into a fresh
  public repo (single reviewed baseline commit); keep this internal repo private with full
  history as evidence. Matches the already-decided selective public scope (scrubbed living
  docs, curated Reports, excluded internals), avoids surgery on evidence, and makes the
  public history's cleanliness auditable in one commit.
- **Recommendation: B**, executed at publication time (owner-approved step). A remains
  acceptable only if the owner explicitly wants continuous identical history publicly.

## Validation results

| Check | Result |
|---|---|
| Local production build (`npm run build`) | ✅ 2,960 pages (after placeholder fix) |
| `validate_website.py` | ✅ 0 errors / 0 warnings / 96,388 links (after base fix) |
| Release 1.6 manifest | ✅ 133 files, 0 mismatches |
| Phase 3 freeze | ✅ 109/109 PASS |
| License files present/consistent | ✅ LICENSE + LICENSE-CONTENT + LICENSE-DATA + NOTICE; README updated |
| Astro site/base | ✅ base correct; site valid-placeholder (owner token pending) |
| Workflow syntax/commands | ✅ YAML parses; commands mirror proven local pipeline |
| Secret scan (changed/staged files) | ✅ clean (sole hit: benign `id-token:` permission name) |
| Git state | 7 commits on `main`; **no remotes**; tracked tree clean (241 intentional untracked) |

*A clean secret scan does not establish legal publication rights* — rights rest on the
owner attestations in `NOTICE` + favicon resolution below.

## Remaining blockers before public publication

1. **Owner GitHub username** → replace `github-owner` token (1 line) — needed for correct canonicals/deploy.
2. **Favicon provenance** — owner confirm original, or replace asset.
3. **Public-history approach (Part 4)** — approve B (recommended) and execute snapshot+scrub at publication.
4. Licence holder name amend if desired (“Sajjad” → full legal name) — cosmetic/legal hygiene.
5. Optional: NVDA session (accessibility wording), faculty disclaimer already added ✓.

**Verdict rationale:** governance package complete and validated locally; publication
itself remains owner-gated on items 1–3. Repository stays private and under owner control.
