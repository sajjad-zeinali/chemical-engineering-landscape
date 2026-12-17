# 08 — Unresolved, Deferred and Rejected Issues

This register preserves uncertainty after integration. Nothing here was guessed, silently deleted or promoted.

## 1. Rejected correction (not integrated)

| ID | Proposal | Why rejected |
|---|---|---|
| `CORR-0012` | Treat `FLD-PI-07` apparent permeability `k_app = k∞(1+b/p)` as unverified | The Stage 5 flag was mistaken. This is the standard Klinkenberg (1941) gas-slippage correction, confirmed by SPE OnePetro, Wu et al. (Texas A&M, 1998), *Geofluids* 2017, *JGR* 2019 and COMSOL 6.3 documentation. The field defines `b` [Pa], `p` [Pa] and its assumptions. No change made; the correction remains traceable in `01_CORRECTION_ADJUDICATION.csv`. |

## 2. Partially accepted correction

| ID | Accepted part | Deferred part |
|---|---|---|
| `CORR-0022` | Qualification notes added to `TRD-0010`, `TRD-0011`, `TRD-0018` | Wholesale maturity relabelling deferred: no independent deployment evidence exists to justify replacing the labels, and inventing a new label would be unsupported. |

## 3. Publication authorship still unresolved (35 records)

| Status | Count | Notes |
|---|---:|---|
| `PLACEHOLDER_DOI_CONFIRMED` | 20 | No confident title-search candidate found; author lists remain empty |
| `AUTHORSHIP_AMBIGUOUS` | 7 | Conflicting or variant author lists / homonym risk |
| `AUTHORSHIP_UNVERIFIABLE` | 5 | Author list obtained but linked faculty surname absent |
| `PUBLICATION_IDENTITY_UNVERIFIED` | 3 | Neither DOI nor title search established a reliable identity |

Specific cases requiring human review:

- `PUB-0014` — two near-identical title hits with conflicting author lists; linked faculty tokens match the chosen list but the conflict makes the record `AUTHORSHIP_AMBIGUOUS`.
- `PUB-0015` — DOI `10.1016/j.ces.2026.124916` resolves but its title similarity to the registered title is only 0.309 and the author list (Khani, Ale Ebrahim, Habibzadeh) excludes the linked UT-008 Hosein Abolghasemi. Classified `PUBLICATION_IDENTITY_UNVERIFIED`, not a confirmed authorship claim.
- `PUB-0106` — linked Saeid Jamshidi; verified authors Masroor, Emami Niri, Nosrati (no Jamshidi).
- `PUB-0113` — linked Hassan Mahani; verified authors Lazo Vasquez et al. **Outcome:** link marked `UNVERIFIED_ATTRIBUTION`; SUT-019/FLD-PI-01 PRIMARY withdrawn to SECONDARY. Correct attribution to SUT-019 not established; not guessed.
- `PUB-0132` — linked Ehsan Vafa; sole verified author Roderich Wallrath.
- `PUB-0133` — linked Ehsan Vafa; verified authors Gibson, Liu, Harris, McAuley.
- `PUB-0131` — title-search candidate lists Wrobel & Meurer; no Shahrokhi. Candidate evidence only.
- `PUB-0119` — two near-exact title hits with conflicting author lists.
- `PUB-0154`, `PUB-0155` — linked Fariborz Rashidi (AUT-006); candidate author "Alimorad Rashidi" — same surname, conflicting given name. `AUTHORSHIP_AMBIGUOUS`, not a confirmed mismatch.
- `PUB-0192`, `PUB-0193`, `PUB-0194` — linked Gholamreza Pazouki (AUT-020); CrossRef "Gholamreza Pazuki" — probable transliteration variant, flagged not corrected.
- `PUB-0097`, `PUB-0118` — registered DOIs absent from both CrossRef and doi.org; identity unverified.

## 4. Faculty–field mappings requiring future verification

- **68 PRIMARY links** were retained with `confidence: Medium` and an audit note because their sole publication evidence has a placeholder DOI. Declared/core-area corroboration was judged sufficient to avoid an automatic downgrade, but they are **not** verified by publication authorship.
- **7 PRIMARY links** were downgraded to SECONDARY (indices 110, 182, 286, 349, 364, 457, 470). They remain in the dataset with provenance.
- **4 faculty without publications** (`UT-035`, `SUT-001`, `SUT-007`, `SUT-012`) retain zero mappings. No default assignment was made.
- **55 faculty without a profile URL** remain unverified at profile level.
- **77 common-name identity flags** from Stage 5 remain `UNVERIFIED`; ambiguity is not disproof.

## 5. Claim-level uncertainty retained

- 255 claims carry `AUDIT_OVERLAY.claim_audit_status = PARTIALLY_SUPPORTED`. Their statements and sources are unchanged; the overlay is reversible.
- 9 `UNVERIFIABLE` and 7 `UNSUPPORTED` claims retain their documented gap/assumption status. No plausible replacement data was inserted.
- 191 HIGH-confidence claims with low-quality source support remain flagged in the overlay for future full-text work.

## 6. Bibliographic uncertainty retained

- Five sources (`SRC-MA0064`, `SRC-PI0025`, `SRC-PI0072`, `SRC-SE0020`, `SRC-SE0040`) are publisher-resolved but CrossRef-unverified.
- Two legitimate manifestation pairs per correction are documented rather than collapsed (`SRC-TF0002`, `SRC-PS0011`, `SRC-PS0025`, `SRC-SE0010`, `SRC-EN0057`).
- 137 source DOI placeholders and 13 missing publication years remain explicit missing values.
- 37 weak verification-status sources remain available but are not treated as proof.

## 7. Scientific and trend uncertainty retained

- `FLD-SE-05` / `FLD-EN-07` RO energy: both figures retained with a boundary note; no single value was forced.
- Plasma-catalysis figures in `FLD-RE-03`: qualified as review-reported and contested; no value replaced.
- `TRD-0001`, `TRD-0002`… all 22 signals retain their Stage 5 classification in `AUDIT_OVERLAY.trend_classification`; only the four evidence-defective signals were modified. Signals still `WEAKLY_SUPPORTED` / `UNSUPPORTED` in the audit are flagged, not deleted.
- All 30 contradiction/evidence-gap records are unchanged; genuine scientific disagreements remain preserved.

## 8. Deferred by scope

- **Website integration:** `Site/src/data/` still derives from the original frozen inputs. Regenerating the site from `CONTENT-RELEASE-1.1` is explicitly the next stage's work. No website file was touched.
- **Frozen manifest:** `PHASE3_DATA_FREEZE_MANIFEST.json` still records 1,093 claim-source links. The new release manifest records 1,301; the original remains byte-identical by design.

## 9. Checkpoint

All 33 correction proposals have a decision. All 219 publications have an authorship status. All 75 affected mappings (74 weak + PUB-0113) were individually reassessed. Everything listed above is deliberately unresolved and must not be silently promoted in a later stage.
