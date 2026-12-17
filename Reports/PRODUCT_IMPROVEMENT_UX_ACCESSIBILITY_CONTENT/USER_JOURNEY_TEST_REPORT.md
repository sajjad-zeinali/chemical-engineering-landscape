# User Journey Test Report

**Date:** 2026-12-16
**Method:** Playwright-driven realistic journeys against the final local static build at 1440×900 and 390×844. Each journey records completion and key checks in `_qa_results.json`.

| # | Journey | Steps taken | Result |
|---|---|---|---|
| 1 | First-time visitor understands the site | Homepage → read purpose → four-way "Choose how to explore" panel → inspect seven-item nav and nine-item footer | **Complete.** Four distinct purposes visible; no competing six-card "Where to begin" block |
| 2 | Student explores an unfamiliar domain | Homepage → first domain card → taxonomy anchor → first field → Quick orientation | **Complete.** Domain link, field page and orientation panel all resolved |
| 3 | Find a particular field and its applications | Taxonomy search "distillation" → field page → Quick orientation + field document | **Complete.** Field page showed subfields, topics, technologies and the "Industrial applications" document section |
| 4 | Discover researchers in a specific area | Field page → "Researchers mapped to this field" → faculty explorer filtered by `FLD-SE-01` | **Complete.** Visible researcher cards remained |
| 5 | Publications and supporting evidence | Faculty profile → publication (authorship status) → field evidence panel → claim page (statement + assessment + sources) | **Complete.** Qualifications stayed visible throughout |
| 6 | Mobile visitor completes essentials | 390×844: homepage, search results, field page, claim page, guided path | **Complete.** 5/5 pages had no horizontal overflow |
| 7 | Keyboard-only user | Tab → skip link (visible focus) → Enter to `#main` → search input → query → results → visible focus | **Complete.** No mouse required for core path |

## Distinct destinations verified

The homepage now states each purpose in one sentence:
- Browse fields = see how the discipline is organized.
- Search = find a known name, topic or term across all records.
- Explore connections = follow validated links from a starting interest.
- Evidence = inspect claims, sources, uncertainty and gaps.

Primary navigation uses matching labels (Fields, Search, Explore, Evidence), and the footer repeats all nine section links, so the three discovery modes are distinguishable without learning internal terminology.

## Negative checks inside the journeys

- `CLM-SE00004` still displays `PARTIALLY_SUPPORTED` and "not fully verified".
- An evidence-gap claim displays "No source is registered for this claim".
- `TRD-0009` still displays `UNSUPPORTED`.
- `PUB-0113` still displays `UNVERIFIED_ATTRIBUTION` and its exclusion note.

## Limits

Journeys were scripted, not performed by external users. Screen-reader announcements were not captured by a dedicated assistive technology. Representative pages were used rather than every record.
