# 04 — Faculty Discovery Audit (AUT, UT, SUT)

Evidence: live `/faculty/`, `/faculty/?field=FLD-SE-01`, `/faculty/SUT-018/`, `/faculty/AUT-025/` (card), `/publications/PUB-0111/`, plus `Site/src/pages/faculty/index.astro`, `Site/src/pages/faculty/[id].astro`, `Site/src/data/faculty.json`, `links.json`, `pubs.json`, `publinks.json`, `faculty_topics.json`.

## 1. Can a student move from a research interest to relevant professors?

**Yes, at field level, with clear evidence caveats.** Path: field → "Researchers mapped to this field" / "All researchers for this field →" → `/faculty/?field=...` → profile → publication. Live test for Distillation (`FLD-SE-01`) returns exactly 4 researchers (UT-009 Farhang Jalali Farahani, AUT-005 Ali Kargari, AUT-010 Cavus Falamaki, AUT-025 Farzin Zokaee Ashtiani). On `/fields/FLD-RE-01/`, the collapsed "Researchers connected to this field (2 researcher–field links)" table shows university, tier, confidence, attribution and publication-title evidence.

**Not possible at question level:** 0 of 406 research questions have a direct researcher link; only 5 governed faculty–topic mappings exist across 101 faculty and 248 topics (`faculty_topics.json`: e.g. AUT-022 → `TOP-EM-02` with 3 supporting publications). Question pages state this explicitly rather than fabricating alignment.

## 2. Profile clarity and plain-language relevance

Live `/faculty/SUT-018/` (Farhad Khorasheh, Professor, Chemical and Petroleum Engineering, SUT):

- Opens with `SUT-018`, institution badge, `Active`, H1, rank/department lede, four stat tiles (`3 Primary fields`, `0 Secondary`, `2 Occasional`, `2 Publication links`).
- Four "Scope and evidence notes" paragraphs cover publication-link incompleteness, thin primary-link bases (3 of 3 rest on exactly one publication-title hit), confidence capping rules, and co-authorship meaning.
- Primary fields table (6 columns: Field, Confidence, Attribution, Evidence strength, Evidence, Evidence notes) with "In plain terms: based on 1 publication-title match…; core research area recorded; declared area does not record this field; at least one linked publication has a recorded DOI" and a collapsed "Audit detail (recorded notes)".
- Two linked publications (2023 *Langmuir*, 2025 *I&EC Research*), both with real DOIs and `AUTHORSHIP_VERIFIED`; "Basis sources for these mappings" explains that 6 parent `PSRC-*` sources have no public pages.

**Observed problem:** The page is scientifically honest but **never tells an undergraduate, in one or two sentences, what this researcher's work is about**. A student must infer relevance from publication titles and signal counts. The same applies to the index: `/faculty/?field=FLD-SE-01` cards display *global* tier counts ("4 primary · 2 secondary · 2 occasional") and the first three field names in stored order, not the tier or supporting publication for the *selected* field.

## 3. Evidence supporting each research-interest claim

**Strengths (should be retained):**
- 488 researcher–field links across 101 faculty: 147 `PRIMARY`, 217 `SECONDARY`, 124 `OCCASIONAL`; confidence 78 High / 286 Medium / 124 Low (display confidence is capped where a primary link rests on one title hit).
- Every mapping row states its basis in plain terms plus collapsed audit signals; no tier is presented as supervision, endorsement or institutional approval.
- `AUTHORSHIP_VERIFIED` means author names matched an external bibliographic record, explicitly "not proof of full-text authorship".
- Confirmed facts vs inferred alignment are distinguished: e.g. `/publications/PUB-0111/` states that its mapped fields describe the *researchers*, not a classification of the publication.

**Weaknesses / data limits:**
| Issue | Measured extent | Student impact |
| --- | --- | --- |
| Thin primary evidence | 106 of 147 primary links rest on exactly 1 publication-title hit (site discloses this) | A "primary research connection" can be a narrow signal; students may over-read it |
| Limited publication sample | 218 publications total; 6 faculty have no linked publication (UT-035, SUT-001, SUT-007, SUT-012, SUT-016, SUT-030) | "No linked publications" is a coverage fact, but 3 LIMITED-mapping faculty (SUT-007, SUT-012, SUT-027) offer very weak basis |
| DOI availability | 95 `REAL_DOI`, 123 `DOI_NOT_AVAILABLE` | Many publication links cannot be followed directly to the paper |
| Authorship qualifications | 145 `AUTHORSHIP_VERIFIED`, 40 `AUTHORSHIP_PARTIALLY_VERIFIED`, 7 `AUTHORSHIP_AMBIGUOUS`, 5 `AUTHORSHIP_UNVERIFIABLE`, 1 `PUBLICATION_IDENTITY_UNVERIFIED`, 20 `PLACEHOLDER_DOI_CONFIRMED` | Requires reading status badges before citing or assuming relevance |
| Recency | Years 2021–2027, median 2025 (88 in 2026; 6 online-first 2027 with explicit "issue year not a confirmed publication year" note) | Sample is recent, but not a complete or continuously refreshed publication record |
| Public profile coverage | 46 of 101 have `profile_url`; 5 have ORCID | External verification possible for fewer than half |
| Unfollowable basis sources | `PSRC-*` parent sources are counted but have no public pages | Students cannot inspect declared research-area text behind some mappings |

## 4. Institutional affiliation clarity and internal-note leakage

- Institutional scope is stated clearly on home, `/faculty/` and profiles: UT (42 faculty), SUT (31), AUT (28); 3-university scope is preserved. Department and rank appear in each profile lede.
- **Leakage (P1/P2):** 7 AUT `rank` values in `faculty.json` embed Persian verification/provenance notes rendered verbatim in English UI, e.g. `Associate Professor (ارتقا May 2026)` (AUT-016), `Professor (تأییدشده توسط فهرست رسمی ۲۰۲۶/۱۱/۲۸)` (AUT-017), `Professor؛ رئیس گروه` (AUT-025), and `Professor (تأییدشده توسط فهرست رسمی)؛ ریاست دانشکده نامشخص (دو صفحه رسمی متناقض)` (AUT-020). These appear on both `/faculty/` and `/faculty/AUT-xxx/`.
- `/publications/PUB-0111/` renders raw Persian triage prose in its "Research topic (as recorded in the source)" table row (`اعلامی: سینتیک… [Confirmed] … تحول: … [Supported]`), labelled "source wording, reproduced untranslated". This is internal curation language in an English student page.

## 5. Distinguishing confirmed facts from inference — and avoiding false inference

**Done well:** Tier and confidence labels, "not supervision or endorsement" disclaimers, authorship-status badges, explicit warnings on `/questions/` that field-level researcher lists do not mean work on that question, and exclusion of 1 `UNVERIFIED_ATTRIBUTION` publication link from active counts.

**Not done:** The site cannot tell a student *why* a specific professor is relevant to a specific narrow interest without clicking through evidence tables and reading paper titles. It also cannot report supervision availability, current projects, or teaching load — and must not infer them from publications.

## 6. Verdict

Faculty discovery is **functionally present and unusually careful about evidence**, but **student-facing relevance is opaque**. The improvement is to surface a short plain-language summary derived strictly from recorded field mappings and publication titles (no new inference), show the matched field's tier on filtered cards, and move internal Persian/audit notes out of the primary English display. No rankings, recommendation scores or invented supervision signals are needed.
