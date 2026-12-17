# 03 — Scientific Claim Findings (Stage B)

**Scope:** targeted independent reassessment of the highest-risk claims in `CONTENT-RELEASE-1.1`.
**Method:** deterministic, documented evidence-quality rules applied to the release registry plus selective live Crossref checks. No claim was upgraded on the basis of plausibility alone.

---

## 1. Authority and inputs

- `registry/claims.jsonl` (1,000 claims) — statements, `target_id`, `source_ids`, `locator`, `confidence`, `notes`.
- `AUDIT_OVERLAY.json` → `claim_audit_status` (1,000 entries) — the **previous** Stage 5 statuses.
- `registry/sources.json` (516 sources) — DOI, `verification_status`, publisher, locator.
- `CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json` (30 issues).
- Prior audit CSVs and reports were read as context only.

## 2. Exact coverage (not a completion percentage)

| Group | Population | Covered | Depth |
|---|---:|---:|---|
| (a) previously `PARTIALLY_SUPPORTED` | 255 | 255 | full |
| (b) previously `UNVERIFIABLE` | 9 | 9 | full |
| (c) previously `UNSUPPORTED` | 7 | 7 | full |
| (d) intentional source-less evidence-gap records | 16 | 16 | full (same records as b+c) |
| (e) precise numeric/unit/range/condition claims detected | 347 | 347 | full of the detected set |
| (f) metadata-only or locator-less sources outside (a)–(e) | 171 detected | 86 | systematic 1-in-2 by claim ID, capped at 120 |
| **Unique claims reassessed** | — | **608** | — |

`02_HIGH_RISK_CLAIM_REASSESSMENT.csv` contains 608 rows. **This is not a reassessment of all 1,000 claims**, and no full-text audit of every claim was performed. The 392 claims outside the scope retain their Stage 5 overlay status.

## 3. Reassessment rules (transparent)

1. **Source-less deliberate gap / governance records:** reclassified `NOT_APPLICABLE` (schema/scope annotation, not a falsifiable empirical claim). Active Category A correction `CORR-0024` and issue `ISS-0011` already require their exemption from "claim without source" validation.
2. **Higuchi boundary record (`CLM-BI00097`):** the equation is scientifically standard and corroborated by sibling claims `CLM-BI00179/00180` in the same field, but the row itself has no source anchor → `PARTIALLY_SUPPORTED` rather than `UNSUPPORTED` ("unsupported" implies a failed empirical test).
3. **Previously `PARTIALLY_SUPPORTED`:** retained. No new full-text anchor was introduced in Stage B, so no upgrade to `VERIFIED` is justified. Where the locator claims full-text access but the source is Crossref metadata only, an internal inconsistency is registered.
4. **Previously `VERIFIED_WITH_QUALIFICATIONS` with a precise numeric assertion, metadata-only source, and no page/table/figure/section anchor:** downgraded to `PARTIALLY_SUPPORTED`. This is the single largest change category (36 claims).
5. **Contradiction-register participation, vendor/`INDUSTRY_CLAIMED` derivation, and temporal-qualifier loss:** status retained but an explicit qualification finding is recorded.
6. No `CONTRADICTED` claim was created: no source was found that directly refutes a claim at the evidence tier examined.

## 4. Results

### 4.1 In-scope results (608 claims)

| `new_assessment` | Count |
|---|---:|
| `VERIFIED_WITH_QUALIFICATIONS` | 301 |
| `PARTIALLY_SUPPORTED` | 292 |
| `NOT_APPLICABLE` | 15 |
| `VERIFIED` | 0 |
| `UNVERIFIABLE` / `UNSUPPORTED` / `CONTRADICTED` | 0 |

No claim was upgraded to `VERIFIED`: bibliographic existence checks do not establish the truth of a numerical statement.

### 4.2 Changes from previous status (52 claims)

| Transition | Count |
|---|---:|
| `UNVERIFIABLE` → `NOT_APPLICABLE` | 9 |
| `UNSUPPORTED` → `NOT_APPLICABLE` | 6 |
| `UNSUPPORTED` → `PARTIALLY_SUPPORTED` | 1 |
| `VERIFIED_WITH_QUALIFICATIONS` → `PARTIALLY_SUPPORTED` | 36 |

The last group is dominated by numerically precise claims whose only accessible support is Crossref/publisher metadata with a generic locator. The mAb-purification cluster `CLM-BI00164`–`CLM-BI00172` is the clearest example: live Crossref queries confirmed bibliographic identity and open-access status for the four cited papers, but the exact purification yields/log-reduction values are not present in metadata and were not independently reopened. They remain qualified or partially supported, **not verified**.

### 4.3 Most vulnerable clusters confirmed

- **mAb purification** (`CLM-BI00164`–`172`): numeric values lack page/table anchors; no upgrade.
- **RO specific energy** (`CLM-SE00040`, `CLM-EN00090`, `CLM-EN00091`): 1.8 vs 2.5–4.0 vs 3.5–4.5 kWh m⁻³ reflect different system boundaries (membrane step vs plant vs thermodynamic minimum); `CORR-0007`'s boundary note is confirmed as the correct treatment — do not merge the numbers.
- **mAb/therapeutic count qualifier** (`CLM-BI00183`): claim says "at the time of publication (2021)" but `FLD-BI-05` prose drops it. `CORR-0008` is independently justified.
- **Registered contradictions**: waste-treatment denominators (`ISS-0001`), impeller exponent (`ISS-0005`), asphaltene/maturity proxies (`ISS-0003/4`) — claims participate in genuine open questions and must not be presented with a single universal value.

## 5. External verification actually performed

- Live Crossref API query for DOI `10.1016/j.chroma.2024.464873` (mAb cluster) — HTTP 200; title/authors/journal confirmed; no numerical values inferred from metadata.
- A single HTTP error or rate limit would have been recorded as an access failure, not as disproof. No source was marked false because it could not be opened.

## 6. Limitations

1. Evidence-tier reassessment, **not** experimental reproduction or systematic full-text reopening.
2. 392 claims outside the priority groups were not individually reassessed in Stage B.
3. Group (f) was sampled (86 of 171); the sampling method is documented and no completion percentage is fabricated.
4. `PARTIALLY_SUPPORTED` does not assert falsity; it records that the exact assertion is not confirmable at the available evidence tier.
5. No status changes were integrated into the release; all are proposals in `_b_findings.jsonl`.

**Deliverables:** `02_HIGH_RISK_CLAIM_REASSESSMENT.csv`, `_b_summary.json`, `_b_findings.jsonl`, `_b_stats.json`, `_claims_features.json`, `_scope_tags.json`.
