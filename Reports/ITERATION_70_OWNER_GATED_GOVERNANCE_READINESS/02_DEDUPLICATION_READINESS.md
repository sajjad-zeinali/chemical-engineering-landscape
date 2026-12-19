# Duplicate Execution Readiness and Reference-Impact Matrix

Machine-readable matrix: `dedup_reference_matrix.json`. Revalidation in
I70 reproduced the I69 detector exactly (first-5-words / containment /
Jaccard ≥0.55 over 219 canonical publications): groups G1–G4, no others,
0 shared real DOIs.

## Groups and survivors

| Group | Records | Class | Survivor (rationale) | Superseded |
|---|---|---|---|---|
| G1 | PUB-0165 / PUB-0166 | CONFIRMED | PUB-0165 (DOI-resolved, CrossRef-verified, fuller authorship) | PUB-0166 (placeholder DOI, partial) |
| G2 | PUB-0099 / PUB-0094 | LIKELY | PUB-0099 (full title/year/journal/DOI; PUB-0094 is a yearless stub) | PUB-0094 — pending authorship confirmation (different faculty attributions SUT-013 vs SUT-010) |
| G3 | PUB-0177 / PUB-0176 | LIKELY | PUB-0177 (fuller title) | PUB-0176 (truncated variant) |
| G4 | PUB-0190 / PUB-0189 | LIKELY | PUB-0190 (expanded-acronym fuller title) | PUB-0189 |

## Reference impact (executed enumeration)

| Surface | G1 (Plan A) | G2 | G3 | G4 |
|---|---|---|---|---|
| Publication links to migrate | 3 (AUT-009 Primary ×2 records→1; AUT-022 co-author on survivor, unchanged) | 2 (SUT-010, SUT-013 → survivor links; attribution conflict to resolve first) | 2 (AUT-013 ×2→1) | 2 (AUT-018 ×2→1) |
| Register records affected | FTM-0004 AUT-009 (independence already 1; no status change) | none | none | none |
| Faculty profiles | AUT-009 (count −1), AUT-022 (unchanged) | SUT-010 (−1), SUT-013 (unchanged) | AUT-013 (−1) | AUT-018 (−1) |
| Publication pages | 1 superseded page → redirect/alias to survivor | same | same | same |
| Search records | PUB-0166 record removed/aliased | same pattern | same | same |
| Public count | 219→218 | →217 | →216 | →215 (cumulative Plan B) |
| Topic/question pages | none (no active mapping depends on superseded record after I68) | none | none | none |

## Execution plans (NOT executed)

**Plan A — confirmed only (G1).** Preconditions: owner authorization
AUTH-DEDUP-A. Transaction: (1) flag PUB-0166 superseded-by PUB-0165 in
canonical record (additive field, no deletion); (2) exclude its publink
from active statistics (existing exclusion mechanism); (3) alias
publication page + search record to survivor; (4) rebuild derived data;
validate (freeze-exempt governed change record, regression, F12–F14,
navigation). Postconditions: publications 218; AUT-009 profile count −1;
register unchanged (already collapsed). Rollback: revert the single
governed commit.

**Plan B — each likely group individually authorized (AUTH-DEDUP-B2/B3/B4).**
Same transaction shape per group, with G2 additionally requiring an
attribution ruling first (SUT-010 stub vs SUT-013 verified record:
confirm authorship via the records' verification notes or leave G2
unexecuted). No group is bundled with another.

Effects on independence counts: only G1 ever inflated one, and I68/I69
already corrected it; executing Plan A changes no independence count.
Effects on statistics/search/citations are limited to the counts and
aliases above; no topic/question page content changes.
