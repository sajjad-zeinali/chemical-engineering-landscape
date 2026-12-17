# Initial Implementation Plan — Iteration 3

**Date:** 2026-12-16
**Status:** Written before any file was edited in this iteration.

## 1. Current state (inspected)

- Iteration 2 delivered the Research Explorer at `/search/`, a 2,959-record deterministic index, 12 searchable categories, progressive facets and shareable URL state. Subfield results opened the parent field page and claim results opened the Evidence Explorer because no canonical routes existed.
- The site is Astro 5 static, base `/che-research-landscape`, no backend, no new dependencies installed in previous iterations.
- Authoritative release: `Data/Releases/CONTENT-RELEASE-1.2/` (133 files, self-hash verified by the generator).
- Available validated relationships: `relations.json` (585 field-origin edges; 12 targets are `SUB-*` with `subset_of`), `faculty_field_links.json` (488), `publication_links.json` (234, one excluded), `claims.source_ids` (1,301; 16 claims have none), `topics.field_id/question_ids/source_ids`, `trends.field_ids/source_ids`, `sources.fields`.
- Subfields: 301 records with `id`, `name`, `field_id` only. Claims targeting subfields: 143. No subfield→method/technology/faculty/publication edges exist in the release.
- Claims: 1,000 records with statement, claim type, target, source IDs, locator, confidence, notes; audit overlay supplies the evidence status for every claim.
- No Git repository exists; provenance is recorded with SHA-256 in `CHANGE_MANIFEST.json`.

## 2. Design decision for Guided Research Discovery

A **structured, list-based step explorer** is the simplest design that delivers real value: no graph library, no SVG/canvas, accessible by default, usable on mobile, and backed by validated edges. Every step shows the selected entity, the labelled available next entities, why each connection exists, a persistent trail, Back/Forward, direct canonical links, and a clear empty state when no validated next connection exists.

Discovery state will be a `path` query parameter of slash-separated canonical IDs (e.g. `?path=DOM-SE/FLD-SE-01/SUB-SE-01-01/CLM-SE00001/SRC-SE0002`). Entity types are derived from ID prefixes, matching existing route conventions. Invalid IDs truncate the path with a visible notice.

## 3. Planned changes

### Data generation (deterministic)
1. Extend `Scripts/build_website_data.py`:
   - Change `href_for('subfield')` to `subfields/<id>/` and `href_for('claim')` to `claims/<id>/`.
   - Generate `Site/public/discovery-index.json` from release records only: nodes (id, type, title, sub, href, status, domains) and edges keyed by source id with a human relationship label and optional qualification note.
   - Include the new file in `website-data-manifest.json`.
2. Add `Scripts/validate_discovery_relationships.py` to verify every edge endpoint exists, every relation label is registered, qualifications are retained, and no excluded attribution enters the graph.

### New routes
3. `/explore/` — Guided Research Discovery interface. Fetches only `discovery-index.json`; entry points populated from real domains, fields, topics, faculty, trends and questions. URL `path` state with `pushState`/`popstate`, trail, restart, direct canonical links, list-based alternative (the UI itself is list-based).
4. `/subfields/[id]/` — 301 canonical pages generated at build time. Show only available data: parent field, domain, claims targeting the subfield (with evidence badges and source links), other subfields of the same field, and parent-field topics/faculty/publication links explicitly labelled as field-level context. Omit unavailable sections with a short note.
5. `/claims/[id]/` — 1,000 canonical claim pages. Separate the scientific statement from its evidence assessment; show claim type, target context, evidence status with exact code and explanation, recorded confidence, locator and notes, and supporting sources with DOI status. No clickable placeholder or unverified DOI; no invented claim-claim relations.

### Integration
6. Update Research Explorer (via generated `href`s), Evidence Explorer claim IDs, field-page reference panel and source-page claim list to link to the new canonical pages; keep the Evidence Explorer independent.
7. Add "Explore connections" to the header navigation and a homepage entry point; reuse Iteration 1/2 design tokens and components (`StatusBadge`, `Related`, `Limitations`, `Badge`).
8. Add restrained CSS for discovery steps, subfield and claim pages; no animation beyond existing reduced-motion-safe rules.

## 4. Verification plan

- Regenerate data, build, run all validators (`verify_freeze_checksums`, `validate_website`, `regression_1_2`, Phase 1–3), plus the new relationship validator.
- Browser QA with existing headless Chrome: all entry categories, forward/back trail, URL persistence/refresh/direct URL/Back-Forward, invalid IDs, canonical routing for every claim/subfield sample, evidence-status negatives (PUB-0113, TRD-0009, partially supported claim, evidence-gap claim, DOI statuses), desktop/tablet/mobile overflow, console errors and broken links.
- Compare representative screenshots with Iteration 2.

## 5. Non-goals

No backend, API, AI/semantic search, saved sessions, personalisation, rankings, new dependencies, release edits, deployment or Iteration 4 work.
