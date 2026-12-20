# 04 — Validation Results

## Builder-first workflow (post-untracking)

| Step | Result |
|---|---|
| `python Scripts/build_website_data.py` | exit 0 — **125/125 Release 1.12 manifest files verified**; search 3,019 entries; discovery 2,997 nodes / 15,127 edges / 0 skipped; claim-source links 1,310 |
| Generated-output census vs post-I119 baseline (176 files: src/data + public + content) | **0 removed / 0 added / 0 changed — byte-identical** (manifest same-day date; all payloads recreated locally exactly as before untracking) |
| Guard (direct) | exit 0 — 57 required public files present |
| Guard induced test | exit 1 naming `Site/public/search-index.json`; `npm run build` aborted at prebuild; restored sha256-identical, guard exit 0 (§02) |
| `npm.cmd run build` | exit 0 — prebuild guard fired (`57 required files present`), **3,022 pages built** |
| `tsc --strict` (search/compare/publicLabels) | exit 0 (`astro check` still blocked by pre-existing language-server issue, I118 — not re-run) |

## Battery

| Command | Exit | Result |
|---|---|---|
| `validate_website.py` | 0 | errors 0 warnings 0 pages 3023 links 164981 |
| `validate_discovery_relationships.py` | 0 | nodes 2997 edges 15127 errors 0 warnings 0 |
| `regression_current.py` | 0 | 27/27 |
| `regression_iteration_15.py` | 0 | ALL PASSED |
| `regression_iteration_96.py` | 0 | ALL PASSED |
| `regression_iteration_99.py` | 0 | ALL PASSED |
| `regression_iteration_101.py` | 0 | ALL PASSED |

Page/link counts identical to every prior iteration (3022 built / 3023 validated pages,
164,981 links) — no expected differences beyond the untracking itself, and none observed.

## downloads/ + favicon identity

`git diff HEAD -- Site/public/downloads Site/public/favicon.svg` → **empty** (byte-identical to
HEAD, including after the builder re-run that rewrites downloads deterministically). Both remain
tracked (`git ls-files` proof in §03). `validate_website.py`'s incidental report regeneration
was restored specifically, as in prior iterations.

Disclosure: a literal fresh-clone test requires committing first (not authorized); the equivalent
evidence executed here is (a) builder regeneration byte-identical from the release, (b) build +
full battery green with payloads present-but-untracked, (c) `git ls-files` proof of index state.
