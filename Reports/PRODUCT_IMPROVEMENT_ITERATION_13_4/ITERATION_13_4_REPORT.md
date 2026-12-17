# Iteration 13.4 Report — Public Snapshot Design & Final Release Boundary Audit

**Date:** 2026-12-17 · **Verdict: `PUBLIC_SNAPSHOT_READY_WITH_BLOCKERS`** · Both deliverables **untracked**.
Companion machine-readable manifest: `public-manifest.json` (this directory) — exact paths, actions, sizes.

## Part 1 — Public file manifest (design)

Generated from the tracked tree at HEAD (`e72e395`+) plus 3 listed untracked finals.
**1,362 entries · 1,341 include · 20 include-scrubbed · 1 exclude-replace · ≈62.4 MB included.**
All paths unique; every non-self path verified to exist on disk.

| Group | Count | Rationale |
|---|---|---|
| `Data/` (freeze, registry/taxonomy/faculty/publications/trends, Releases 1.1–1.6) | 864 | Authoritative data + required history; 1.6 build authority |
| `Reports/` (239 tracked finals + Iters. 13.3/13.4 reports) | ~242 | Conclusions only; **no subdirectories** (screenshots/evidence/scratch stay out) |
| `Site/` (src incl. generated data, public indexes/favicon-replaced, config, lockfile) | ~140 | Build inputs; reproducible via `npm ci`+builder |
| `Global_Research_Taxonomy/` 71 · `Scripts/` 24 · roots (.github, LICENSE×3, NOTICE, README, .gitignore, .nvmrc, methodology docs, mapping/trends docs) | ~110 | Provenance + tooling + governance |

**Scrubbed-copy inclusions (20):** 18 historical reports with Class-C user paths
(replace `C:\Users\<username>\…` → `<project-root>/…` in the *copy only*) +
2 scripts with Class-B prefixes (`_phase1_1_bi_registry_append.py`,
`build_phase2_derived.py`). Internal originals and Git history untouched.
Historical Class-B project paths in other reports are retained as-is (folder/drive
only, no username — provenance value outweighs risk; living docs already sanitized).

**Excluded:** favicon original (replaced, §3); all untracked bulk (351 files:
working/evidence/screenshot trees); backups (7); internal logs/gap intermediates;
`Site/_test_remark.js`; ignored artifacts (`node_modules`, `dist`, `.astro` — 14k files).

## Part 2 — Snapshot procedure (designed; NOT executed)

1. Create empty dir outside repo; copy exactly `public-manifest.json` paths (binary-safe).
2. Apply scrubs to the 20 flagged copies; replace favicon (§3); replace astro token (§4).
3. In snapshot only: `git init -b main`, add reviewed `.gitignore`, single baseline commit.
4. Verify: file count/size vs manifest; 1.6 manifest + freeze scripts pass *inside snapshot*;
   `npm ci && npm run build && validate_website.py` clean-room pass.
5. Push to GitHub (separate approval), enable Pages (Actions), verify first Actions run.

A fresh `git init` in the snapshot **cannot** inherit internal history — no `.git` is copied,
so none of the 45 path findings' earlier blobs exist publicly. Internal repo remains private evidence.

## Part 3 — Licensing & assets

Split architecture (`LICENSE` MIT / `LICENSE-CONTENT` CC BY 4.0 / `LICENSE-DATA` CC0 / `NOTICE`)
matches the manifest: code+scripts MIT ✓, prose CC BY ✓, datasets CC0 with scope limits ✓.
Deps re-verified: astro/katex/rehype-katex/remark-math all **MIT** ✓. Owner holder line
(“Sajjad”, from Git identity) — owner may amend to full legal name (non-blocking).
**Favicon: BLOCKER (asset).** Provenance search found no project record establishing
originality (only NOTICE's own flag). *Smallest safe fix (in snapshot procedure):* exclude the
original; generate a new demonstrably-original placeholder SVG at snapshot creation
(validator requires a favicon artifact — new file satisfies it). Do not ship the current favicon publicly.

## Part 4 — GitHub Pages configuration

- `base: '/chemical-engineering-landscape'` ✓ correct for Project Pages repo of that name.
- `site:` placeholder token — **exact one-line replacement** (username verified via
  read-only `gh api user` in preflight: login `sajjad-zeinali`):
  `site: 'https://github-owner.github.io/chemical-engineering-landscape'`
  → `site: 'https://sajjad-zeinali.github.io/chemical-engineering-landscape'`
  (apply in snapshot copy; internal repo may keep token or fix separately).
- Workflow (`.github/workflows/pages.yml`, committed): permissions
  `contents:read, pages:write, id-token:write` ✓; sequence checkout → Python 3.11 builder
  (checksum-gated on 1.6) → Node 24 `npm ci` → build → validate → artifact → deploy ✓;
  artifact path `Site/dist` ✓. Deployment will work for the project repo once pushed with
  Pages source = GitHub Actions (first-run verification still pending — normal residual risk).

## Part 5 — Public README review

Accurate scope/audience ✓ · Release 1.6 identified as current authority ✓ ·
reproducible steps match actual config (Node 24+, Python 3.11+, builder→`npm ci`→build→validate) ✓ ·
evidence limitations stated honestly (tiers ≠ quality, gaps shown, trends qualitative,
no WCAG claim — keyboard/AX-tree wording) ✓ · faculty non-endorsement disclaimer present ✓ ·
three licensing layers explained ✓ · **zero absolute paths** in README (grep clean) ✓.
Missing public docs: none material — `CONTRIBUTING.md` remains optional promotion
(content pre-drafted in Iter. 11).

## Part 6 — Targeted checks

Freeze 109/109 PASS ✓ · Release 1.6: 133 files, 0 mismatches ✓ · manifest paths unique/exist ✓ ·
no `.env*`/credentials in proposed set ✓ (secret scan ≠ rights proof — rights rest on NOTICE
attestations + favicon fix) · post-scrub Class-C exposure in snapshot: **zero by construction**
(18 files scrubbed) · astro/workflow/validator bases mutually consistent ✓.

## Verdict breakdown

- **Technical blockers:** none. (Residual: first real Pages/Actions run unverifiable until publication.)
- **Licensing/asset blockers:** favicon provenance (replace per §3 — in-procedure fix, owner approves).
- **Owner decisions:** approve snapshot execution + favicon replacement; confirm holder name;
  approve scrubbed-copy treatment of the 18 historical reports.
- **Optional improvements:** `CONTRIBUTING.md` promotion; NVDA session; status-vocab normalization (U1).

**`PUBLIC_SNAPSHOT_READY_WITH_BLOCKERS`** — snapshot can be built from `public-manifest.json`
without repeating this audit; publication itself remains owner-gated.
