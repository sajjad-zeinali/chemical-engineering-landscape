# Browser Spot-Check Report (local built dist, headless Chromium via Playwright)

Served `Site/dist` locally under the site base path; pages fetched and text-extracted.
All 9 checks rendered the expected 1.12 state:

| Page | Verified content |
|---|---|
| `/faculty/SUT-016/` | "No linked publications recorded", 0 Primary / 2 Secondary fields — R-01 rendered (PUB-0106/0107 no longer linked) |
| `/faculty/SUT-010/` | 0 Primary fields, 3 publication links — R-02 rendered (PUB-0097 excluded) |
| `/technologies/TEC-002/` | Harmonised definition ("micrometre-to-millimetre scales (published definitions vary…)") + caveat badge |
| `/methods/MTH-061/` | New molecular-dynamics method page renders with vocabulary explanation (CONTENT-RELEASE-1.12) |
| `/trends/TRD-0009/` | Maturity "established practice (relief sizing)", Unsupported badge, STPA-gap sentence visible |
| `/trends/TRD-0010/` | Maturity "established research" |
| `/fields/FLD-EM-02/` | Field page renders (Documentation complete) with new-method context |
| `/methods/MTH-057/` | SEC/GPC method page renders (adopted DIF-C2 content) |
| `/search/` | Search interface renders with all record-type filters |

Limitations: text-extraction checks only (no visual layout audit, no screen-reader session —
pre-existing WCAG limitation unchanged). Discovery/explore trails were covered by
`regression_iteration_96` + navigation-integrity validators rather than manual clicks.
No network writes occurred; the local servers used for serving were stopped after checks.
