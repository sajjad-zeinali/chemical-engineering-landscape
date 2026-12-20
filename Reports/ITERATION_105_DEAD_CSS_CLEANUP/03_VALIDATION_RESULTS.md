# 03 — Validation results

## Astro build (rebuilt output gate)

`cmd /c npm.cmd run build` in `Site/` (existing `node_modules`; **no
dependency was installed**): **PASS — 3,022 pages built in 30.76 s**
(Astro-reported; 35.15 s wall including npm overhead), exit 0. This
realises the roadmap Step-2 gate (“rebuild”) against the cleaned source.

## CSS and asset validation (post-build audit)

| Check | Result |
|---|---|
| Candidate names in source `global.css` | 0 hits for all 8 class names |
| Candidate names in rebuilt `dist` CSS (`index.BhwNo9Oc.css`) | 0 hits for all 8 |
| Candidate names in all 3,023 rebuilt HTML pages (text and class tokens) and all 6 JS chunks | 0 everywhere |
| Class-selector inventory, HEAD → now | 156 → 148; removed exactly `{compare-tools, empty-state-note, field-toc, glance-grid, header-meta, shortlist-actions, start-grid, start-step}`; **added: none** |
| Shipped CSS size | 55,055 → **53,873 bytes (−1,182 B)**; source `global.css` now 28,745 bytes |

## Full validation battery (post-removal, rebuilt `dist/`)

| Command | Result | Time |
|---|---|---:|
| `python Scripts/verify_freeze_checksums.py` | PASS — verified 92, amended 17, problems 0 | 0.22 s |
| `python Scripts/transfer_release_1_12.py --verify-only` | PASS — source 133, public 125, exclusions absent | 0.41 s |
| `python Scripts/validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, errors 0, warnings 0 | 0.34 s |
| `python Scripts/regression_iteration_15.py` | PASS — all current-release checks | 0.31 s |
| `python Scripts/regression_iteration_96.py` | PASS — 13/13 | 0.18 s |
| `python Scripts/regression_iteration_99.py` | PASS — 24/24 (incl. dist bundle assertions on the rebuilt output) | 0.23 s |
| `python Scripts/regression_current.py` | PASS — 27/27 | 1.95 s |
| `python Scripts/regression_iteration_101.py` | PASS — 17/17 incl. negative fixtures | 1.45 s |
| `python Scripts/validate_website.py` | PASS — errors 0, warnings 0, pages 3,023, links 164,981 | 4.45 s |

(Terms gloss/tier-3 guards run inside `validate_website` as part of its
green result, as in I102/I104.)

## Browser spot-checks (rebuilt output, existing Playwright tooling)

Served the rebuilt `Site/dist/` locally under its
`/chemical-engineering-landscape/` base path (temp junction + localhost
server, outside the repo; no tooling installed) and rendered with
headless Chromium at desktop (1280×900) and mobile (390×844):

| Route | Viewport | Result |
|---|---|---|
| `/` (home) | desktop + mobile | PASS — correct title/H1, dark theme (`rgb(11,15,20)`), Inter font stack applied, **0 candidate-class elements**, no horizontal overflow (1265 = 1265; mobile 375 = 375); screenshot shows intended card layout intact |
| `/institutions/` | desktop | PASS — coverage tables/bars and I99 joined-ID cell render correctly, 0 candidate elements, no overflow |
| `/compare/` | desktop + mobile | PASS — shortlist panels/buttons styled (live `.compare-notice`/`.shortlist-toggle` rules unaffected), 0 candidate elements, no overflow |
| `/explore/` | mobile | PASS — picker renders, no overflow (375 = 375) |

One stylesheet loaded on every checked page (`cssLoaded: 1`) — the
rebuilt CSS chunk — confirming styles are present and applied, not
missing. No console/layout anomaly was observed; screenshots were
visually inspected (home hero/cards, institutions bars, compare panels
all render as designed).

## Disposition completeness

All seven candidate groups have explicit dispositions in
`01_CANDIDATE_EVIDENCE.csv`: **7 removed, 0 retained**. No candidate was
ambiguous at removal time, and the post-build audit independently
confirms none reappears in any rendering path.
