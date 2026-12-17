# README and Documentation Deliverables — Iteration 11

## 1. Root `README.md` (NEW — created this iteration)

Professional, external-facing README at the repository root covering:
what the project is; intended audience; what users can explore (fields,
taxonomy, researchers, institutions, trends, evidence, search); taxonomy
organisation (9 domains → 67 fields → 301 subfields/248 topics/406
questions); faculty mapping tiers (488 links: 150 Primary / 214 Secondary /
124 Occasional); claims→sources→verification model (516 sources, 1,000
claims, 1,301 claim–source links — counts taken from Release-1.5-derived
`Site/src/data/meta.json`); authoritative-release vs. website-presentation
distinction; scope/limitations; accessibility status stated accurately
("keyboard- and accessibility-tree-verified; manual screen-reader session
pending" — **no WCAG conformance claim**, per Iteration 10 boundary);
install/build/run instructions verified against actual config
(`npm ci` via lockfile, `python Scripts/build_website_data.py`,
`npm run build/dev/preview`, Windows `cmd /c npm.cmd` note, Node 24+ /
Python 3.11+); repository layout table; documentation pointers; and a
licence-status note pointing to this iteration's licensing assessment
instead of asserting a licence.

No internal iteration IDs are foregrounded in the README narrative
(status/tier vocabulary is explained because it is user-facing content).

## 2. `Site/README.md` — stale, NOT edited

Existing file describes `CONTENT-RELEASE-1.2` as the sole source and
Release-1.2 counts. The builder (`Scripts/build_website_data.py`) now reads
`CONTENT-RELEASE-1.5` (header lines 1–24, `RELEASE_ID` constant). Per
preservation rules ("do not overwrite existing documentation") this file
was left untouched. **Recommended owner-approved fix:** update the three
release references (1.2→1.5, "67 field documents", search-record count
2,959 per this iteration's clean-room builder run) or replace the file's
data-flow section with a pointer to the root README. Flagged as a
pre-release documentation fix, not a blocker to repository creation.

## 3. Architecture & contributor documentation (concise)

**Architecture.** Authoritative records (`Data/Releases/CONTENT-RELEASE-1.5/`,
133 SHA-256-checked files + self-hash) → checksum-gated generator
(`Scripts/build_website_data.py`) → derived inputs (`Site/src/data/*.json`,
`Site/src/content/fields/*.md`, `Site/public/search-index.json`,
`discovery-index.json`; 23 data files, 2,959 search/discovery records,
14,179 edges, 0 skipped) → Astro static build (`Site/`, remark/rehype math
plugins + KaTeX) → `Site/dist/` (2,960 pages) → validated by
`Scripts/validate_website.py` (0 errors/0 warnings/96,385 links) and freeze
verification (`Scripts/verify_freeze_checksums.py`, 109/109 PASS).

**Website-only changes:** edit `Site/src/` presentation (components, layouts,
styles, pages); rebuild; revalidate. Never hand-edit `Site/src/data/` or
`Site/src/content/` as a source of truth.

**Scientific-data corrections:** never edit a published release. Create a
new dated release with `VERSION.json`, correction-history entry, and fresh
`RELEASE_MANIFEST.json` + self-hash (pattern: Releases 1.2→1.5, CORR-0021…
0023); re-run builder + validators. Phase 3 freeze stays immutable
provenance.

**Tests/validators:** `verify_freeze_checksums.py`,
`build_website_data.py` (includes release verification),
`validate_website.py`, plus Phase 1–3 validators in `Scripts/`
(`validate_phase1/2/3.py`, `regression_1_2.py`) and `npm run check`
(Astro type check) in `Site/`.

## 4. Suggested `CONTRIBUTING.md` (content prepared; file creation deferred to owner)

Not created at root this iteration to keep new root files minimal; promote
§3 above verbatim if desired. It should state: (a) presentation vs. data
change paths; (b) release immutability + correction-history requirement;
(c) build/validate commands; (d) no derived-file hand edits; (e) licence
status once decided.
