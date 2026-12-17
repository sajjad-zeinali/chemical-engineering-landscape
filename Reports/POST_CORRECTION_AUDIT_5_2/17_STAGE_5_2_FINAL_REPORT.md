# 17 — Stage 5.2 Independent Post-Correction Audit: Final Report

**Stage:** STAGE 5.2 — independent audit, not content development
**Release audited:** `CONTENT-RELEASE-1.1` — `Data/Releases/CONTENT-RELEASE-1.1/`
**Baseline:** `PHASE3-FREEZE-2026-12-12` — immutable, verified 90/90 + 19/19 checksums
**Parent project:** `D:\ChE_MSc_Selection` — read-only; checksum snapshot recorded
**Date:** 2026-12-12
**Verdict:** **`CONDITIONAL_PASS`**

---

## 1. Definition of the verdict (evidence-based)

`CONDITIONAL_PASS` means: the corrected release is structurally sound, clearly distinguishable from the frozen baseline, and scientifically more reliable than the pre-correction state; **no critical ID relationship is corrupted and no fabricated content was found**. The audit does not fail the release. However, one publication-blocking display contradiction and a set of important unresolved evidentiary/representation issues must be resolved or explicitly surfaced **before** any website audit or publication. This is not `PASS_WITH_QUALIFICATIONS` because a canonical/derived contradiction (`PC-0009`) would present a disproven faculty attribution as a normal primary link on the website; it is not `FAIL` because the contradiction is confined to the derived display layer and the canonical release already labels it `UNVERIFIED_ATTRIBUTION`.

---

## 2. The twelve required answers

### 2.1 Is `CONTENT-RELEASE-1.1` scientifically more reliable than the previous release?

**Yes, with qualifications.** Independently confirmed improvements: the `FLD-EN-06` filtration equation was corrected (dimensional error removed); `FLD-MA-02` and `FLD-PS-03` defects repaired; `SRC-RE0023` bibliographic identity restored and live-verified; `SRC-EN0052` access year removed; `PUB-0113/SUT-019` misattribution correctly excluded from active statistics; six weak PRIMARY mappings downgraded and 68 given explicit weak-anchor notes; the RO-energy cross-boundary qualification added; four trend signals corrected; authoritative claim–source count set to 1,301. No original record was deleted and uncertainty is preserved as explicit status. The scientific core (equations, units, definitions, contradictions) remains sound. Reliability is still limited by evidence anchoring (see 2.5, 2.6, 2.7), which the corrections did not and could not fix by metadata alone.

### 2.2 Which Stage 5.1 corrections were independently confirmed?

Confirmed: `CORR-0001` (EN-06 equation — the residual `/A` is the legitimate `u = Q/A` definition), `0002` (MA-02 artefact removed), `0003` (PS-03 delimiter), `0004` (SRC-RE0023 DOI/authors, live Crossref 200), `0006` (EN0052 year null), `0007` (RO boundary note), `0008` (BI-05 temporal qualifier), `0011`/`0013`–`0016`/`0018`/`0019`–`0021` (bibliographic and status work), `0023` (status semantics), `0024` (gaps retained), `0025`–`0028` and `0031`/`0032` (authorship restoration — 184 lists restored, all 219 records labelled), `0029`/`0030` (documented manifestation differences), the seven PRIMARY downgrades, the PUB-0113 link exclusion, and the trend corrections for `TRD-0007`, `0009`, `0015`, `0016`. `CORR-0012` was **correctly rejected**: the flagged expression is the standard Klinkenberg correction. The 1,301 count is independently corroborated.
**Not fully confirmed:** `CORR-0033` — the "missing-value representation" of DOI placeholders exists in release notes but not in the data records (136 source + 123 publication placeholders remain literal strings).

### 2.3 Which previous issues remain unresolved?

From the 30-record register: **11 still open** (six genuine contradictions `ISS-0001/0002/0005/0006/0008/0009`, two open questions `ISS-0003/0004`, `ISS-0025` path staleness, plus retained open statuses) and **2 partially resolved** (`ISS-0006` boundary note added but regimes distinct; `A5-004` history coverage). Accepted exceptions (12) are deliberately retained gaps, not defects. Scientifically unresolved: 292 in-scope claims remain `PARTIALLY_SUPPORTED`; 35 publications have no author list; 75 non-verified authorship statuses; 79 PRIMARY links with placeholder-only evidence; 55 faculty without profile URLs; four faculty without publication records.

### 2.4 Which new issues were discovered?

1. **A5-001 / PC-0015** — release manifest self-entry stale (43,729 B / `0c648b8e…` declared vs 44,037 B / `4fe3c747…` actual); cause traced to validator rewrite order; other 129 files verify.
2. **A5-002 / PC-0007** — DOI placeholders still literal in data despite report wording.
3. **A5-003** — README lists a nonexistent `issues/` directory.
4. **A5-004** — history covers 26 of 32 accepted correction IDs (provenance distributed elsewhere).
5. **A5-006** — parent project had no published numeric checksum baseline (Stage 5.2 snapshot now recorded).
6. **FD-001 / PC-0008** — 75 array↔link desyncs (52 confidence High vs Medium, 68 missing audit notes, 7 primary-array/SECONDARY-link).
7. **FD-002 / PC-0009 (blocking)** — `PUB-0113/SUT-019` is `UNVERIFIED_ATTRIBUTION` canonically but `Primary` in `derived/publication_links.json`.
8. **FD-003 / PC-0010** — derived publications carry no `authorship_status` (0/219).
9. **FC** — 18 sources with Crossref title similarity <0.50 and 35 with year/author mismatches; five CrossRef-404 DOIs retain uncertainty.
10. **FG** — two fields need substantial deepening (`FLD-RE-05`, `FLD-SE-07`); five process-safety field docs cite no direct SRC IDs.

### 2.5 How many claims are now in each evidence-status category?

**Current release (unchanged by this audit; overlay statuses):** `VERIFIED_WITH_QUALIFICATIONS` 729, `PARTIALLY_SUPPORTED` 255, `UNVERIFIABLE` 9, `UNSUPPORTED` 7 (total 1,000).

**Stage B in-scope reassessment (608 of 1,000 claims — exact coverage in `03_SCIENTIFIC_CLAIM_FINDINGS.md`):** `VERIFIED_WITH_QUALIFICATIONS` 301, `PARTIALLY_SUPPORTED` 292, `NOT_APPLICABLE` 15, `VERIFIED` 0, `CONTRADICTED` 0.

**If all Stage B proposals were applied (NOT integrated):** `VERIFIED_WITH_QUALIFICATIONS` 693, `PARTIALLY_SUPPORTED` 292, `NOT_APPLICABLE` 15 (total 1,000). No claim was upgraded to `VERIFIED`; 52 status changes are proposed, 36 of them `VERIFIED_WITH_QUALIFICATIONS → PARTIALLY_SUPPORTED` for precise numbers on metadata-only sources. The 392 claims outside Stage B scope were not individually reassessed.

### 2.6 How reliable are publication and faculty attribution records?

Structurally complete and well provenanced, evidentially qualified. 219/219 records carry authorship status and DOI status; 184 have restored author lists (144 `AUTHORSHIP_VERIFIED` = CrossRef token overlap, **not** full-text proof), 40 partial, 20 placeholder, 7 ambiguous, 5 unverifiable, 3 identity-unverified. 35 records still have no author list and 123 no real DOI. `PUB-0113/SUT-019` is a confirmed attribution failure, correctly excluded from statistics in the canonical layer but **not** in the derived layer. Identity attribution for common-name cases remains unresolved by design. No author was inferred from a profile page.

### 2.7 How defensible are the 488 faculty–field mappings?

Defensible as **provisional research-area indicators**, not as verified specialisations. All 74 Stage 5.1 decisions are structurally coherent (every one has declared/core-area corroboration). However, 79 of 161 PRIMARY links rest on a single placeholder-DOI publication; 124 links have `INFERRED`/`INSUFFICIENT` evidence at Low confidence; 32 faculty depend on one evidence publication for all PRIMARY links; and 75 array↔link desyncs create two different confidence values for the same fact. Coverage counts (161/203/124; 48/63/60/4/7) are independently confirmed. Tier assignment is consistent with its declared evidence-strength scheme; confidence labels match that scheme, but the scheme itself overstates evidential sufficiency where only metadata anchors exist.

### 2.8 How reliable are the 22 global trend signals?

Reasonable as **qualitative syntheses**: 5 `SUPPORTED`, 15 `SUPPORTED_WITH_QUALIFICATIONS`, 2 `WEAKLY_SUPPORTED`, 0 unsupported/contradicted. All 22 remain non-quantitative; no growth rates, market sizes or rankings were created or found. Sources are curated rather than representative, and this limitation must be displayed. `TRD-0009` and `TRD-0015` corrections are independently confirmed; `TRD-0016` remains partially corrected. No signal blocks publication by itself.

### 2.9 Which fields are scientifically adequate for the current scope?

Of 67 field documents: **28 `ADEQUATE_FOR_CURRENT_SCOPE`**, **37 `ADEQUATE_WITH_GAPS`**, **2 `NEEDS_SUBSTANTIAL_DEEPENING`** (`FLD-RE-05`, `FLD-SE-07`), 0 `INSUFFICIENT_EVIDENCE`, 0 `NOT_ASSESSABLE`. Structural completeness is high (all frontmatter counts verified, 5,240 CLM markers well-formed, zero dangling references), but structural completeness is not scientific completeness. Five process-safety fields (`FLD-PS-01/02/03/05/06`) cite no SRC IDs directly. Legitimate differences in evidence availability were preserved; no content was added for uniformity.

### 2.10 What must be resolved before the website is audited / considered publishable?

- **Blocking (CATEGORY_A_CRITICAL):** `PC-0009` — propagate `UNVERIFIED_ATTRIBUTION` into `derived/publication_links.json` for `PUB-0113/SUT-019`, or suppress the derived primary link.
- **Important (CATEGORY_B_IMPORTANT):** resolve array↔link confidence desync (`PC-0008`); carry authorship status into derived data (`PC-0010`); implement or correct DOI-placeholder representation (`PC-0007`); add page/table/section anchors before upgrading the 36 downgraded numeric claims (`PC-0001`); classify the 16 gap records as `NOT_APPLICABLE` in the schema (`PC-0002`); preserve mAb and RO boundary qualifications (`PC-0003`, `PC-0004`); confirm 53 bibliographic discrepancies against publisher records (`PC-0005`); keep weak-anchor notes visible for 68 PRIMARY mappings (`PC-0011`); complete `TRD-0016` (`PC-0013`); deepen the two flagged fields (`PC-0014`); fix release manifest self-checksum documentation (`PC-0015`).
- Display rule regardless of fixes: never present `PARTIALLY_SUPPORTED`, `UNVERIFIED`, vendor `INDUSTRY_CLAIMED`, or intentional gap records as verified findings.

### 2.11 What limitations remain unavoidable?

Not a full-text audit of every source (125 of 516 externally queried; 608 of 1,000 claims reassessed, group (f) sampled at 86 of 171); paywalls and HTTP 429/403/202 access failures; 35 publications without author lists and common-name identity ambiguity; no prior numeric checksum register for the parent project; no experimental reproduction of laboratory results; manifest self-verification is mathematically impossible without a documented convention; genuine scientific contradictions and evidence gaps must remain open rather than be resolved by authority.

### 2.12 Final verdict

**`CONDITIONAL_PASS`.** Structural integrity: PASS (90/90 baseline, 129/130 release files with the sole mismatch explained, zero dangling IDs, 42/42 structural validators). Scientific core: PASS_WITH_QUALIFICATIONS. Publication gate: held pending `PC-0009` and the important items above. The frozen baseline and `CONTENT-RELEASE-1.1` were not modified by this audit.

---

## 3. Exact audit coverage

| Stage | Coverage | Depth |
|---|---|---|
| A — integrity | 90 baseline files + 19 scripts + 130 release files + 5 parent files | full checksum verification; full recomputation |
| B — claims | 608 / 1,000 unique claims | full for priority groups (a)–(e); 86/171 systematic sample for (f); 1 live Crossref check |
| C — sources | 516 / 516 registry-level; 125 Crossref + 19 doi.org live | registry full; external targeted |
| D — faculty/publications/mappings | 101 faculty, 219 publications, 488 mappings, 75 prioritized pubs, 75 mapping rows | full structural; selective external identity checks inherited from Stage 5.1 |
| E — trends | 22 / 22 signals, 59 distinct source IDs | full; 4 external checks |
| F — cross-dataset | all canonical layers, 30 issues, 86 history entries | full |
| G — fields | 67 / 67 documents | high-level all; deeper on 14 issue-linked fields |
| H — validators | 6 existing validators | isolated re-run, no production writes |

No completion percentage is fabricated; sampled layers are labelled as samples.

## 4. Safeguard confirmation

| Safeguard | Confirmed |
|---|---|
| Phase 3 freeze immutable | Yes — 90/90 + 19/19 hashes |
| `CONTENT-RELEASE-1.1` unmodified | Yes — all reads; validator run on isolated scratch copy |
| Parent project read-only | Yes — snapshot only |
| No IDs / canonical identities changed | Yes |
| No uncertain information silently normalized | Yes — all disagreements registered with confidence |
| No fabricated authors, DOIs, numbers, references or explanations | Yes |
| Website not used as scientific authority | Yes |
| No corrections integrated; no website audit / Stage 6 | Yes |
| No secrets opened | Yes |

## 5. Recommended next stage

After review of this report and explicit approval: resolve `PC-0009` and the CATEGORY_B items in a **new versioned release** (not by editing `CONTENT-RELEASE-1.1`), then begin the website audit. Do not migrate or publish the website in Stage 5.2.

**Deliverables:** `01`–`17` plus `AUDIT_MANIFEST.json`, supporting CSV/JSONL/JSON evidence files and isolated audit scripts, all in `Reports/POST_CORRECTION_AUDIT_5_2/`.
