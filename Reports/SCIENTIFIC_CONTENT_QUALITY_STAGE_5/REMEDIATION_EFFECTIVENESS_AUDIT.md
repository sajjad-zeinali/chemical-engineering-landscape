# Remediation Effectiveness Audit — all 25 packages

Verdicts from independent record inspection in 1.12 (internal canonical = public transferred,
hash-equal for all 125). Register: `package_verdicts.csv`.

## P1 packages (second-pass challenge)
- **R-01 SUT-016→FLD-PI-01 — RESOLVED.** Original: PRIMARY rested on PUB-0106 (Crossref
  authors exclude Jamshidi) + PUB-0107 (authorless). Now: pubs detached
  (`faculty_id null`, legacy kept, `UNVERIFIED_ATTRIBUTION`, excluded flags),
  link SECONDARY with evidence withdrawn, count 0, CORR-0081 traceable, surname census
  over all 147 PRIMARY links = **0 failures**. Challenge considered: SECONDARY vs UNVERIFIED
  tier — signals show core+declared hits (5 evidence rows), matching the SUT-019 precedent
  exactly; tier choice is defensible and disclosed. Attribution risk (the P1 substance) is gone.
- **R-02 SUT-010/PUB-0097 — PARTIALLY_RESOLVED.** Original: PRIMARY solely on unverifiable
  identity, counted as a publication. Now: SECONDARY, `UNVERIFIED_ATTRIBUTION`, excluded
  from counts (4→3, verified by full recount), record+uncertainty preserved.
  Residual: link `evidence[]` still lists PUB-0097 and tier asserts established work from
  signals alone — the honest tier would arguably be UNVERIFIED until a verifiable
  publication exists. Risk is contained (no count inflation, explicit notes) but not
  eliminated → PARTIALLY_RESOLVED, owner-visible.

## Remaining 23 packages
- **RESOLVED:** R-03 (overlay PUB-0015 synced), R-04 (PUB-0118 PARTIALLY_VERIFIED, honest
  downgrade), R-06 (PI-08→PRC-001 related_to only), R-10 (Fogler SRC-TF0017 substitution;
  canonical textbook content — passage not re-inspected, standard treatment), R-14 (overlay
  counts == recomputed), R-17 (BI0027 locator disambiguation mirrors BI0026 CORR-0032 note),
  R-18 (doc labels synced), R-22 (locators tightened), R-23 (MTH-061…066 + 8 edges; EM-02
  uses_method=6 verified), R-24 (TEC-002 single sourced-range definition on all surfaces),
  R-25 (TRD-0009 narrowed + gap sentence), R-26 (TRD-0010/0011 downgraded), R-27 (TRD-0012
  refreshed), R-28 (TRD-0018 softened, vendor label retained), R-29 (stale sentences gone —
  BI-03/EM-02/MTH-040 texts verified replaced), R-30 (MA-01=18+listed, PS-02=13, PI-08=27
  recomputed under O-4), R-31 (qualifiers present in vocab), R-33 (PRC-006 sourced + edge;
  source aptness indirect via CLM-EN00038 — accepted as wired, noted), R-39 (internal README
  synced at preparation; public README synced at transfer), R-43 (phrase fixed),
  R-44 (Ergun constants present).
- **R-16 — RESOLVED with deferral tail:** MA0049 third author applied (verified);
  PS0011/SE0010 edition years remain unverified (recorded DEFERRED, P3, non-blocking).
- **R-32 — RESOLVED (nuance):** adopted I74 definition already scopes MTH-045 as the
  liposome application of AF4 (MTH-039); no separate edit was needed and none was forced.
  Merge correctly rejected (ID stability); duplication risk is now explicit in-record.

## Side-effect scan
Changed-file set 1.11→1.12 (44 files) contains no unexpected files; topics.json unchanged
from internal 1.11; no claim statements altered outside specified locators/sources;
no status upgrades without evidence (PUB-0118 downgraded; gaps retained).
