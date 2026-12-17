# UX and Information Architecture — Redesign Plan

## 1. First-time visitor questions

| Question | Current answer | Problem |
|---|---|---|
| What is this site? | Hero on homepage; title on every page | Clear on homepage, but not in the navigation |
| What can I learn? | Nine domains, 67 fields, researchers, publications, trends, evidence | Too many parallel cards on the homepage; no prioritization |
| Where should I start? | Six "Where to begin" cards plus hero buttons | Competing calls to action |
| Find a research field | Taxonomy explorer | Label "Taxonomy" is discipline jargon; a student may not know it means "browse fields" |
| Explore researchers/publications | Faculty explorer + publications pages | "Faculty" is understandable, but "Institutions" duplicates some of this |
| Find evidence and sources | Evidence Explorer vs Research Explorer vs Guided Discovery | Three destinations with similar labels and no explanation of their distinct purposes |
| Return to a broader section | Breadcrumbs exist on detail pages; no footer navigation | Secondary sections hard to reach after simplifying nav |

## 2. Simplified primary navigation

Reduce the nine top-level items to seven with familiar labels:

`Overview · Explore · Fields · People · Evidence · Search · About`

- **Fields** replaces "Taxonomy" (browse domains, fields and subfields).
- **People** replaces "Faculty" (researchers and their publications).
- **Search** replaces "Research Explorer" (find any record by name or term).
- **Evidence** stays (verify claims, sources, uncertainty).
- **Explore** stays (follow validated connections step by step).
- **Institutions** and **Trends** leave the primary bar but remain linked from the homepage and added to the footer "All sections" row. Routes are unchanged.

This is a terminology and grouping change only; no route is removed.

## 3. Clear distinction between discovery destinations

The homepage and each destination will use a consistent one-line purpose:

- **Browse fields** — "See how the discipline is organized, domain by domain."
- **Search** — "You know a name or term: find matching records across the whole collection."
- **Explore connections** — "You have a starting interest: follow validated links to related records."
- **Evidence** — "Inspect claims, sources, status labels and documented uncertainty."

These four purposes are mutually exclusive enough to be explained in one sentence each and will appear together on the homepage and in the footer.

## 4. Homepage structure

1. Short hero: what the site is, who it is for, two primary actions (Browse fields, Search).
2. One "Choose how to explore" panel with four concise routes and one sentence each.
3. Four key collection figures only (domains, fields, researchers, sources); the remaining counts move into a collapsed "More about this collection" `<details>`.
4. Nine domains remain, presented as the primary browse entry point.
5. A short "How to read evidence" note linking to the Evidence Explorer.

Goal: reduce the number of competing choices from nine to four without hiding information.

## 5. Page-level standardization

Every major page type keeps: H1 → one-sentence purpose → contextual navigation → primary content → evidence/context section → "Continue exploring" links. Field pages gain a **Quick orientation** panel directly after the intro; claim pages gain an H1; faculty pages gain a short "How to read this profile" panel; evidence pages gain a status legend.

## 6. Return paths

- Breadcrumbs unchanged on detail pages.
- Footer gains an "All sections" navigation list covering every route previously in the header, including Trends and Institutions.
- Mobile navigation remains a single horizontally scrollable row, but each link gets a ≥24 px touch target and the active item keeps a visible pill.

## 7. Complexity deliberately not added

No mega-menu, no command palette, no new graph, no onboarding tour, no filter redesign beyond clearer labels and a legend. The Guided Discovery interface stays list-based.
