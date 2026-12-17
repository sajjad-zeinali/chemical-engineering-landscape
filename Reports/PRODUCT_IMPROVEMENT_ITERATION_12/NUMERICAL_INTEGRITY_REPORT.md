# Numerical Integrity Report — Iteration 12

All figures below were **recomputed from canonical Release 1.5 files**
(1.6 differs only where noted) and cross-checked against
`Site/src/data/meta.json`, root README, `Site/README.md`, and release
metadata. No discrepancies remain after CORR-0024/0025 + README fixes.

| Metric | Recomputed | Published (pre-audit) | Match? |
|---|---|---|---|
| Domains / fields / subfields | 9 / 67 / 301 | 9 / 67 / 301 | ✅ |
| Topics / questions | 248 / 406 | 248 / 406 | ✅ |
| Sources (380 real DOIs + 136 `DOI_NOT_AVAILABLE`) | 516 | 516 | ✅ |
| Claims | 1,000 | 1,000 | ✅ |
| Claim–source links | 1,301 (1.5) → **1,302 (1.6)** | 1,301 | ✅ after CORR-0024; READMEs updated to 1,302 |
| Confidence HIGH/MED/LOW/N_A | 759/228/11/2 → 760/228/10/2 (1.6) | — (derived) | ✅ consistent |
| Claim types VF/QE/INT/UNC/ASS/DER | 736/144/99/17/3→2/1 | — | ✅ |
| Faculty / links / tiers P·S·O | 101 / 488 / 150·214·124 | 101 / 488 / 150·214·124 | ✅ |
| Fields w/ any · PRIMARY · P-or-S mapping | 63 · 47 · 60 (of 67) | 63 · 47 · 60 | ✅ |
| Publications / publication links | 219 / 234 | 219 / 234 | ✅ |
| Trends / methods / technologies | 22 / 56 / 14 | 22 / 56 / 14 | ✅ (derived metadata) |
| Search/discovery records | 2,959 (builder, both releases) | 2,959 (Site README, fixed Iter. 11.1) | ✅ |
| Discovery edges | 14,179 (1.5) → 14,181 (1.6 builder) | — | ✅ (+claim edge propagates) |
| Website pages / internal links | 2,960 / 96,385 (1.5) → 96,388 (1.6) | 2,960 / 96,385 | ✅ (+3 links from new claim edge) |
| Verification-status distinct values | 71 (7 `PARTIAL_*`, rest `VERIFIED_*`) | not previously aggregated | documented, class C |
| Sourceless claims | 16 (1.5) → 15 (1.6), all labelled gap markers | — | ✅ |

**Percentages:** none of the headline counts involve percentages in
Release metadata; tier proportions (150/488 etc.) are exact counts above.
The one stale numeric-adjacent item was the `mapping_summary.json`
provenance stamp (CORR-0025) — counts inside it were already correct.
