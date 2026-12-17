# Information-Architecture Decisions — Iteration 9

## D1. One name per destination (canonical label set)

| Route | Label everywhere | Retired aliases |
|---|---|---|
| `/` | Overview | — |
| `/explore/` | Explore | Guided Discovery, Guided Research Discovery (footer/title only) |
| `/taxonomy/` | Fields | Taxonomy Explorer, Fields & taxonomy, field browser |
| `/faculty/` (+ publications) | Researchers | People, Faculty Explorer, faculty explorer |
| `/evidence/` (+ claims/sources/topics/questions/methods/technologies) | Evidence | Evidence Explorer (nav/footer; the page H1 keeps the descriptive words) |
| `/search/` | Search | Research Explorer |
| `/about/` | About | About & limitations (nav/footer) |

Rationale: header, footer, page titles, breadcrumbs, and in-text links now use the same
words, so "where does this go?" never requires a synonym dictionary. Descriptive page
headings (e.g. "Explore research connections", "Evidence Explorer") may still explain
what the page does; they are headings, not navigation labels.

## D2. Field-page reading order (educational sequence first)

Title/scope → **On this page (contents)** → **field document** → collection stats →
orientation lists → evidence status → limitations → references → open questions →
researchers → continue exploring.

Rationale: Journey C asks what/why/principles first. Provenance and coverage stay fully
visible but stop gating the lesson. Nothing was removed; panels were re-sequenced.

## D3. Breadcrumb ancestry follows the taxonomy, not the storage layer

Topic/question pages breadcrumb through Fields → Domain → Field (→ Topic), because that
is the reader's mental map. Evidence remains the breadcrumb parent for claims/sources/
publications, which are evidence records by nature. Methods/technologies keep their
Evidence ancestry (no standalone index pages exist for them; inventing routes was out
of scope).

## D4. Titles lead with names; IDs stay as handles, not headlines

`<title>` and headings use field/topic/question/claim/source/person names or statements;
internal IDs remain in meta rows, tables, and URLs where they serve citation and lookup.
Question pages now head with the question statement itself.

## D5. Search landing state vs browse state

No query + no filters ⇒ guided empty state (examples). Query or any filter ⇒ results/
browse as before (including type-only browsing such as `?type=field`). URL parameters
remain the deep-link contract; nothing about existing links changed.

## D6. Progressive disclosure without hiding

Existing patterns retained: evidence claims behind `<details>` on field pages, advanced
filters behind a summary on Search, "how to read" legend on Evidence. Iteration 9 only
changed defaults where a first-time visitor needs the content *before* knowing to ask
(Evidence legend now starts open; Search starts with guidance instead of results).

## D7. What was not restructured

Route structure, URL scheme, record-type model, and the static-build architecture are
unchanged. No pages were added or removed (2,960 before and after), so every existing
link, bookmark, and `?type=`/`?field=`/`?path=` deep link keeps working.
