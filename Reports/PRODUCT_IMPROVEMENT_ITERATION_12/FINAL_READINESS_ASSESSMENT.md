# Final Public-Release Readiness Assessment — Iteration 12

## Verdict: `PASS_WITH_QUALIFICATIONS`

The research landscape is suitable for public release **on Release 1.6**,
with the limitations in `UNRESOLVED_ISSUES_AND_LIMITATIONS.md` stated
wherever coverage is described (README/landing wording must not claim
full-text verification of all 1,000 claims).

## Required statements (brief §12)

- **Checked:** 100% structural recomputation of all canonical records
  (516 sources, 1,000 claims, 101 faculty, 219 publications, 67 fields,
  248 topics, 406 questions, 488+234 links, 1,302 claim–source links in 1.6);
  targeted re-examination of Iteration-8 equation corrections; website
  consistency end-to-end (build + validator).
- **Independently verified externally:** 3 source records against Crossref
  metadata (all exact matches). Everything else rests on in-dataset
  provenance + prior audits, disclosed as such.
- **Structural vs. semantic:** structural = 100%; semantic = sampled
  (equations re-read at high-risk points; claim support NOT full-text
  re-verified at scale).
- **Corrected:** 2 canonical defects (CORR-0024 Higuchi claim sourcing;
  CORR-0025 mapping-summary stamp) + presentation/authority updates.
  Affected: CLM-BI00097 (+derived views), `mapping_summary.json`,
  builder/READMEs, generated website data.
- **Successor release:** **yes — `CONTENT-RELEASE-1.6` created** (133 files,
  self-hash `4a46885d…`); 1.5/1.4/1.3/1.2/1.1 + Phase 3 freeze byte-unchanged
  (re-verified after all work). Website now builds on 1.6 (2,960 pages,
  validator 0/0).
- **Remains uncertain:** full-text claim support beyond sampled checks;
  live faculty/affiliation currency; complete equation re-derivation;
  status-vocabulary tidiness (U1–U5). None blocks a defensible release
  with honest limitation wording.

## Governance compliance

No historical release, manifest, freeze file, audit report, .env/secret
file, Git, deployment, or publication action was touched. Every edit was
backed up first (this directory) and is recorded in `CORRECTION_REGISTER.md`.
STOP — per brief, no packaging/publishing step taken.
