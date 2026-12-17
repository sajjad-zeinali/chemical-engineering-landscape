# Licensing and Rights Assessment — Iteration 11

**No licence was created or selected.** This assessment exists so the owner
can make a defensible choice. One licence for everything would be wrong:
the repository mixes original code, original writing, structured data,
third-party bibliographic metadata, and permissive-licensed dependencies.

## Per-material assessment

| Material | Rights position | Options / recommendation |
|---|---|---|
| **Original website code** (`Site/src/**`, `Scripts/**`) | Owner-authored; presumably owner-owned | **MIT** or **Apache-2.0** recommended (standard, permissive). Owner confirms authorship/ownership first |
| **Original written content** (root `*.md`, field documents, release READMEs, reports) | Owner-authored synthesis | **CC-BY 4.0** if attribution desired; or fold into code licence. Decide whether reports publish at all (scope decision) |
| **Taxonomy & structured research data** (`Data/**`, derived `Site/src/data/**`) | Original compilation of facts | **CC0-1.0** (max reuse) or **CC-BY-4.0** (credit). Facts/DOIs themselves are not copyrightable in many jurisdictions, but compilation + EU database rights argue for an explicit grant. Recommended: CC0 or CC-BY — owner's call |
| **Bibliographic metadata & DOIs** (`sources.json`: title, authors, year, DOI, locator, publisher, URL, tier, verification status) | Factual metadata; **verified by field inspection: no abstract/full-text fields exist** (516 records, keys listed in validation). Titles/DOIs are short factual strings | Low risk under either data licence above. Do **not** add abstracts later without re-review. Crossref/OpenAlex-style metadata norms support open redistribution |
| **Third-party abstracts/excerpts** | **None stored.** Website renders original field documents and metadata, not paper abstracts | Keep it that way. If excerpts are ever added, per-source rights review required |
| **Faculty information & affiliations** | Public professional facts (names, institutions, publications). No contact fields in schema | Publishable as factual data under data licence; owner confirms no private material in free-text fields pre-release (see security assessment) |
| **Images, logos, fonts, icons** | Only asset: `Site/public/favicon.svg` (appears original). No webfonts; no CDN assets; KaTeX fonts ship inside npm deps | Owner confirms favicon originality. No font/icon licences to clear |
| **Dependencies** (`astro`, `katex`, `rehype-katex`, `remark-math` + transitives) | Permissive (MIT-family; per-package LICENSE files present in `node_modules`) | Keep dependency LICENSE notices intact inlockfile installs; no action needed beyond not stripping them. Generate a THIRD-PARTY-NOTICES file at release time if desired |

## Recommended licensing package (for owner approval)

1. `LICENSE` (code) — MIT **or** Apache-2.0 for `Site/src`, `Scripts/`.
2. `DATA-LICENSE` — CC0-1.0 **or** CC-BY-4.0 covering `Data/` and derived
   data, with a carve-out note: bibliographic metadata redistributed as
   factual records; no abstracts included.
3. `NOTICE` — attribution request + dependency licence pointer.

If the owner prefers a single file for simplicity, MIT (code) +
CC-BY-4.0 (content/data) stated in one `LICENSE` with section scopes is
defensible. **Until decided, the root README states rights are under review
and material is available for reading/evaluation** — accurate, and safer
than an unlicensed public dump (default copyright = all rights reserved).

## Decisions required (owner)

- D-L1: Code licence choice (MIT vs Apache-2.0 vs other).
- D-L2: Data/content licence (CC0 vs CC-BY vs restrictive).
- D-L3: Confirm favicon + all written content are owner's to license
  (no employer/institutional IP constraints).
- D-L4: Confirm faculty free-text fields contain no private notes.
- D-L5: Whether `Reports/` (including screenshots) publishes under the
  content licence or stays out of the public repo.
