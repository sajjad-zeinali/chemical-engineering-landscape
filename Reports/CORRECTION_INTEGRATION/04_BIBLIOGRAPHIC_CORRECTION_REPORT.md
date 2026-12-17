# 04 — Bibliographic Correction Report

**Scope:** all 11 bibliographic correction proposals from Stage 5 (`CORR-0004`, `CORR-0010`, `CORR-0025`–`CORR-0033`), reopened against live CrossRef/DOI/publisher evidence on 2026-12-12.
**Method:** CrossRef REST API via Python `urllib` with polite User-Agent; `doi.org` HEAD checks for CrossRef-404 DOIs; publisher pages via web fetch where accessible. Exact URLs are recorded in `_evidence/biblio_adjudication.json`.
**Rule applied:** no bibliographic value was replaced by a guessed one. Where two values are legitimate manifestations of one work (print/e-book, original/reissue, language variants), both are recorded.

## 1. Adjudication summary

| Correction | Entity | Decision | Outcome |
|---|---|---|---|
| `CORR-0004` | `SRC-RE0023` | `ACCEPTED` | DOI, authors, publisher, status and locator restored |
| `CORR-0010` | `SRC-EN0052` | `ACCEPTED` | year → null; access_date and explanatory note added |
| `CORR-0025` | `SRC-TF0002` | `ACCEPTED` | 1967 print vs 2000 Cambridge e-book documented |
| `CORR-0026` | `SRC-PS0011` | `ACCEPTED_WITH_MODIFICATION` | 2001 print vs 2010 e-book documented; authors not changed |
| `CORR-0027` | `SRC-SE0010`, `SRC-PS0025` | `ACCEPTED_WITH_MODIFICATION` | manifestation differences documented; no overwrite |
| `CORR-0028` | 5 CrossRef-404 sources | `ACCEPTED` | marked publisher-resolved / CrossRef-unverified |
| `CORR-0029` | 27 title mismatches | `ACCEPTED_WITH_MODIFICATION` | both titles recorded; no silent replacement |
| `CORR-0030` | 40 author no-overlap sources | `ACCEPTED_WITH_MODIFICATION` | cause corrected: metadata-capture gap, not wrong attribution |
| `CORR-0031` | 37 weak-status sources | `ACCEPTED` | weak-status warning appended |
| `CORR-0032` | 4 near-duplicate title pairs | `ACCEPTED` | records retained as distinct |
| `CORR-0033` | 137 DOI placeholders | `ACCEPTED` | represented as missing values, not duplicates |

## 2. Detailed findings

### `SRC-RE0023` — fully confirmed
CrossRef, doi.org and the publisher page all agree on:
- DOI `10.1039/C9RE00301K`
- Authors in order: Eman M. M. Abdelraheem, Hanna Busch, Ulf Hanefeld, Fabio Tonin
- 2019, *Reaction Chemistry & Engineering* 4(11):1878–1894, Royal Society of Chemistry
- The exact claim sentence ("Using 2.5 kg of Lipozyme RM IM … one ton of crude oil can be converted to biodiesel in 60 min at 50 °C") appears verbatim in the publisher full text. The direct RSC fetch returned HTTP 403 to an automated client, but the same indexed publisher page supplied the text.

The registry's `DOI_NOT_AVAILABLE` / `NOT_STATED_IN_RETRIEVED_PAGE` values were incomplete, not wrong. Original values are preserved in `07_CORRECTION_HISTORY.jsonl`.

### Manifestation differences (not errors)
- `SRC-TF0002`: 1967 is the original print edition of Batchelor's *An Introduction to Fluid Dynamics*; the registered DOI resolves to the 2000 Cambridge e-book/reissue. Both years are valid for different manifestations. `ACCEPTED` as a documentation correction only.
- `SRC-PS0011`: 2001 CCPS print vs 2010 Wiley e-book; authorship is an organization (CCPS), so surname-overlap checks are inapplicable — the "author mismatch" was a false positive.
- `SRC-PS0025`: 1995 first publication vs 1999 print edition (CCPS).
- `SRC-SE0010`: 1992 second-edition original vs 1997 paperback of an edited volume.
- `SRC-EN0057`: the publisher's own English title is correct; CrossRef deposited the Spanish title. Both are recorded.

### Sources absent from CrossRef but live
`SRC-MA0064`, `SRC-PI0025`, `SRC-PI0072`, `SRC-SE0020`, `SRC-SE0040` return HTTP 404 from CrossRef but resolve through doi.org (four HTTP 200; one HTTP 403 bot-block with a valid publisher redirect). They are **not dead, not disproven, and not CrossRef-verified**. The release records this distinction explicitly.

### Author no-overlap: corrected diagnosis
Of ten re-queried cases, only genuine CCPS monographs/edited books have organizational authorship. The remainder are journal articles whose `authors_or_org` field holds a capture placeholder (`NOT_STATED_IN_RETRIEVED_PAGE`, a journal name, `"Authors of Chemical Reviews review"`). `SRC-PI0050` is a normalizer false positive (`"E. Dendy Sloan Jr"` vs CrossRef surname `Sloan`). The right remedy is restoring author lists from authoritative metadata, not alleging wrong attribution.

### Weak-status and duplicate checks
- Weak statuses confirmed for the named examples (`SRC-PI0093/0094/0095` search snippet, `SRC-PS0039` vendor claim, `SRC-SE0034` lead only, `SRC-RE0025/0049` inferred DOI). Warnings appended; the sources remain available but are not treated as proof.
- `SRC-BI0026`/`SRC-BI0027` share a title but have different DOIs and entirely different author sets — distinct papers. `SRC-BI0005`/`SRC-BI0006` are distinct editions. Neither pair was merged.
- 137 literal `DOI_NOT_AVAILABLE` placeholders confirmed; **zero real duplicate DOIs**.

## 3. DOI classification used in the release

| Class | Count (sources) | Treatment |
|---|---:|---|
| Real DOI, CrossRef-resolved | 374 | metadata verified |
| Real DOI, CrossRef-404 / doi.org-resolved | 5 | publisher-resolved, CrossRef-unverified |
| Placeholder `DOI_NOT_AVAILABLE` | 137 | represented as missing DOI; not a duplicate |

## 4. Dependent records checked

Corrected `SRC-RE0023` supports `CLM-RE00034`, whose statement was independently confirmed in full text. `SRC-EN0052` supports `CLM-EN00071`; its safety figures are unchanged, only the year representation changed. No claim was removed or weakened because of a bibliographic correction, and no new source was invented.
