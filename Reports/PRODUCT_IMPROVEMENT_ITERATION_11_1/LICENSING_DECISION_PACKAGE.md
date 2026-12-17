# Licensing Decision Package — Iteration 11.1

**No licence selected or created.** Owner decides; this package gives the
options, coverage, risks, and a recommendation. (A single licence for the
whole repo would misdescribe mixed materials.)

## 1. Website & build-tool code — `Site/src/**`, `Scripts/**`, configs

| Option | Covers | Does not cover | Risks/limits | Owner rights |
|---|---|---|---|---|
| **MIT** | Use/copy/modify/sublicense with notice retention | No patent grant; no warranty | Minimal; most permissive mainstream choice | Presumed owner-authored — owner confirms (incl. any employer IP claims) |
| **Apache-2.0** | As MIT + express patent grant + NOTICE file norm | Trademark rights | Slightly more friction for casual reuse; stronger patent protection | Same confirmation |

## 2. Original prose & educational content — root `*.md`, field documents, release READMEs, published reports

| Option | Covers | Does not cover | Risks/limits |
|---|---|---|---|
| **CC BY 4.0** | Reuse/redistribution with attribution (incl. commercial, derivatives) | Patents/trademarks; third-party excerpts embedded (none identified) | Attribution stacking if widely remixed; irrevocable — choose deliberately |
| **CC0 1.0** | Waiver of copyright to fullest extent | Moral rights where inalienable (retained by law) | No attribution required — owner can't mandate credit |

## 3. Taxonomy & structured research data — `Data/**`, derived `Site/src/data/**`

| Option | Covers | Does not cover | Risks/limits |
|---|---|---|---|
| **CC0 1.0** (recommended if max reuse) | Database rights + copyright in compilation, worldwide waiver | Facts themselves (not copyrightable in many jurisdictions); trademarks | Anyone may reuse commercially without credit (can request attribution in NOTICE as norm, not condition) |
| **CC BY 4.0** | As above with attribution condition | — | Ensures credit; adds compliance burden for reusers |

## 4. Bibliographic metadata & DOIs — `sources.json` (516 records)

Field-verified Iter. 11: keys are `id, title, authors_or_org, year, doi, locator, publisher, url, tier, verification_status, access_date, fields` — **no abstract/text fields**. Short factual metadata (titles, DOIs) is low-risk under CC0/CC-BY for the dataset. **Constraint:** do not add abstracts/full-text excerpts later without per-source rights review; keep third-party material under its original terms.

## 5. Faculty information & affiliations

Professional facts (names, institutions, ranks, ORCID/Scopus IDs, profile URLs — Iter. 11.1 scan: 0 emails/phones). Publish under the data licence as factual records. Risks are reputational/accuracy, not copyright: ensure tier wording never implies endorsement (see faculty review). Owner confirms no private material in free-text fields.

## 6. Images, logos, fonts, icons

Only project asset found: `Site/public/favicon.svg`. No webfonts/CDNs. KaTeX fonts are inside npm dependencies (their licences travel with the packages). Owner confirms favicon is original; if any third-party icon/logo is ever added, license separately or exclude.

## 7. Dependencies

`astro`, `katex`, `rehype-katex`, `remark-math` (+ transitives) are permissive MIT-family; per-package LICENSE files exist in `node_modules`. Obligations: retain notices in distributions; do not strip. Optional: generate `THIRD_PARTY_NOTICES` at publication.

## Recommended package (owner approval required)

1. **Code: MIT** (simpler) — or Apache-2.0 if patent grant preferred. → `LICENSE`
2. **Data + original content: CC0 1.0** (max reuse of taxonomy/data) — or CC BY 4.0 if attribution must be mandatory. → `DATA-LICENSE` (or license section in `LICENSE`)
3. **`NOTICE`**: attribution request, no-endorsement note, dependency pointer.
4. **Exclusions**: any material whose rights can't be established stays out of the public snapshot (boundary category C).

## Unresolved questions (owner)

- L1: MIT vs Apache-2.0? L2: CC0 vs CC BY 4.0? L3: Confirm sole ownership / no institutional IP constraint on code+prose+data?
- L4: Favicon original? L5: Faculty free-text clean (with privacy review)? L6: Reports (incl. screenshots) under content licence, summarized, or excluded?
