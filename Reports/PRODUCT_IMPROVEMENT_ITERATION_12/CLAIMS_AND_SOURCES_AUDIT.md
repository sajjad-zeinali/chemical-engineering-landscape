# Claims and Sources Audit — Iteration 12

## Structural results (100% recomputed from canonical files)

| Check | Result (Release 1.5 → 1.6 where changed) |
|---|---|
| Claim records / empty statements / duplicate statements | 1,000 / 0 / 0 |
| Claim types | VERIFIED_FACT 736 · QUANTITATIVE_EXTRACTED 144 · INTERPRETATION 99 · UNCERTAIN 17 · ASSUMPTION 3→* · DERIVED 1 (*CLM-BI00097 retyped VERIFIED_FACT in 1.6) |
| Confidence | HIGH 759→760 · MEDIUM 228 · LOW 11→10 · N_A 2 |
| Claim–source links | 1,301 → **1,302** (CORR-0024); **0 unresolved** |
| Topic→source refs / question→source refs | 668 / 0 bad · 679 / 0 bad |
| Source records / duplicate IDs / duplicate real DOIs | 516 / 0 / 0 |
| DOI field | 380 well-formed DOIs; 136 sentinel `DOI_NOT_AVAILABLE` (honest no-DOI marking); **0 genuinely malformed** |
| Alias IDs (CORR-0023 six) | Absent from 1.5/1.6 registry (normalized to primaries); 0 dangling references |

## Sourceless claims (16 in 1.5 → 15 in 1.6) — examined individually

All remaining 15 are `INTERPRETATION`/`UNCERTAIN`/`ASSUMPTION` gap markers:
statements of the form "NO_CITABLE_DATA_FOUND for a verified … value" with
notes like "Gap deliberately left unfilled." These are *honest non-claims*
(recording searched-and-not-found), mostly `LOW`, with `HIGH` used only
where confidence refers to the search result itself. **Not errors** —
but a reader must see the label; the website renders type/confidence
verbatim from data (verified in templates, Iter. 10). Recorded as a
presentation-awareness note, no data change.

## Verification-depth honesty

`verification_status` spans **71 distinct strings** (e.g. `VERIFIED` ×196,
`VERIFIED_PUBLISHER_PAGE` ×84, Crossref variants, `PARTIAL_*` ×7). All but
7 begin `VERIFIED`. Assessment: **class C** — descriptive provenance notes,
not a controlled vocabulary; sprawl is untidy but not deceptive (each
string names the method actually used, e.g. `VERIFIED_PUBLISHER_PAGE_DOI_INFERRED_FROM_PI`).
Recommendation (future release, cosmetic): normalize to a small controlled
vocabulary. Not corrected here — rewriting 516 statuses for tidiness would
churn the release without improving truth.

## External (independent) verification — exactly 3 records

Crossref API metadata matched dataset records **exactly** (title, authors,
journal, year, pages/vol) for:
1. `SRC-BI0063` — Higuchi 1963, DOI 10.1002/jps.2600521210 (also the CORR-0024 basis)
2. `SRC-BI0001` — García-Ochoa & Gómez, *Biotechnol. Adv.* 27 (2009), DOI 10.1016/j.biotechadv.2008.10.006
3. `SRC-PI0003` — Whitaker 1986, *Transp. Porous Media* 1:3–25, DOI 10.1007/BF01036523

**Semantic claim-support verification was NOT performed at scale** in this
iteration (no full texts retrieved; 1,000 claims cannot be honestly
described as independently verified). A valid DOI proves a source *exists*,
not that it supports each linked claim — the dataset's own per-source
`verification_status`/`tier` fields are the current evidence for support,
audited in depth in Iterations 2/8 and relied upon here with the 3-record
external confirmation above. Any public wording must preserve this boundary.
