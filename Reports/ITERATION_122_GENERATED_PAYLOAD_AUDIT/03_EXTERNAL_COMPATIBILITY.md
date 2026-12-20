# 03 — External Compatibility Analysis

## Verifiable evidence (checked 2026-12-20)

| Channel | Finding |
|---|---|
| Raw GitHub URLs (`raw.githubusercontent.com`) | **Zero occurrences** in tracked repo content (site code, docs, scripts). No first-party use anywhere. |
| `github.com/…/blob/main/…` links | Point **only** at root documents (`CONTRIBUTING.md`, `CHANGELOG.md`, `RESEARCH_METHODOLOGY.md`) from site footer/about/methodology — never at `Site/src/data`, `Site/public`, or `Site/src/content` payloads |
| GitHub Pages URLs (`…github.io/chemical-engineering-landscape/…`) | All site-internal links are base-relative and resolve inside the deployed `dist/` artifact, not the Git tree. Untracking payloads does not change any deployed URL |
| Dataset downloads | Linked **site-relative** from `datasets/` (`base + 'downloads/' + file`) → served by Pages from `dist/`; no raw-git dependency |
| GitHub Releases | **`gh release list` returns empty — no releases or release assets exist** to migrate or break |
| Repo footprint signals | GitHub API: packed size **16,243 KiB**, forks 0, watchers 0, open issues 0. Small audience; no fork-based consumers visible |
| Documentation | `CONTRIBUTING.md`/`Site/README.md` prescribe builder-first regeneration; `README.md` describes downloads as site features, with no raw-path contract |

## Irreducible uncertainty (cannot be checked from inside the repo)

- Third-party hotlinks to `raw.githubusercontent.com/…/Site/public/…` or `…/blob/main/Site/…`
  (other websites, citation managers, search-engine indexes, LLM training corpora, bookmarks).
  Absence of evidence in-repo is **not** evidence of absence externally; these cannot be enumerated
  without off-repo analytics the project does not have (no telemetry exists in this static site).
- Downstream forks/mirrors that sync `main` and serve their own copies (GitHub API shows 0 forks,
  but mirrors need not fork).
- Any classroom/syllabus deep links to blob views of specific payload files.

**Assessment:** the most plausible external consumers (dataset downloaders) are served by Pages
today and would be unaffected. The residual risk concentrates in (a) `downloads/*` as citable
dataset URLs and (b) unknowable hotlinks. Because the cost of untracking is one-way-ish
(re-adding later is possible but blob URLs would 404 in the interim), this uncertainty must be
owned by an explicit owner decision — it cannot be discharged by repository inspection.
