# 01 — README Updates

Preflight matched I132 exactly (HEAD `b644fbf`; staged 171, unstaged 18, untracked 392).
README's only pre-existing unstaged change was I130's archive pointer — preserved below and
identified separately in the diff.

## 1. Deployment note (was lines 158–163)

Before:
> **Deployment note:** this repository describes the current local candidate
> built from `CONTENT-RELEASE-1.12` (3,022 pages). It is **not yet
> published**: the live GitHub Pages deployment still serves the
> `CONTENT-RELEASE-1.11` build. Publishing is the owner's act of pushing
> `main`, which rebuilds and deploys via GitHub Actions; always check the
> release and content named in the site footer before citing a page.

After:
> **Deployment note:** this repository describes the website built from
> `CONTENT-RELEASE-1.12` (3,022 pages), which is published: the live
> GitHub Pages deployment at
> <https://sajjad-zeinali.github.io/chemical-engineering-landscape/> serves
> the `CONTENT-RELEASE-1.12` build (pushing `main` rebuilds and redeploys
> via GitHub Actions); always check the release and content named in the
> site footer before citing a page.

Structure/style kept (blockquote, same closing advice). No new date, workflow status, or
guarantee introduced — see evidence basis in `02_…md`.

## 2. Root-table row (line 254)

- Before: `| Root \*.md | Project methodology, taxonomy design, architecture, and decisions documents |`
- After: `| Root \*.md | Project methodology, taxonomy design, and architecture documents (planning baseline archived in \`Reports/PLANNING_BASELINE_2026-12-12/\`) |`

The I130 Documentation-list pointer (line 261) is untouched; the two mentions live in
different sections (repository-contents table vs Documentation list), as prescribed by I132 —
no duplicate link within either list, no dangling references introduced.
