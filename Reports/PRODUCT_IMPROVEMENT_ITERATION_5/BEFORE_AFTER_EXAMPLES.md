# Before / After Examples

All "before" text is taken from the Iteration 3/4 rendered pages inspected before editing; "after" text is taken from the final build.

## 1. Field Quick Orientation (FLD-SE-01)

**Before:** `Research topics — Equilibrium-stage design and the reflux–stage trade-off · Intensified and thermally coupled column configurations · Batch and azeotropic/extractive distillation`; `Technologies involved — packed column`.

**After:** each entry carries the release description and a canonical link, e.g. "Equilibrium-stage design and the reflux–stage trade-off — Object of study: how vapour–liquid equilibrium and column material/energy balances set the minimum number of stages and minimum reflux, and how practical designs choose an operating point between them." Technology: "packed column" links to `/technologies/TEC-004/`.

**Why better:** the visitor now sees what the topic actually studies before opening the long field document; the information already existed in `topics.json` but was hidden.

## 2. Topic page (TOP-TF-01)

**Before:** description paragraph; `Field: FLD-TF-01`; "Research questions" list of statement + ID; raw `Source identifiers:` line.

**After:** adds "Where this topic fits" with field name, domain and verbatim field scope; "Claims registered for this topic" with exact status badges and links; "Supporting sources" table with title, tier, year and DOI status.

**Why better:** converts an isolated name into a positioned research object connected to evidence, without asserting any new relationship.

## 3. Question page (QST-BI-01)

**Before:** `Research question` H1, statement, a Context panel with topic link and raw source IDs.

**After:** "Research context" panel with the topic's verbatim description ("Objects of study: gas-liquid oxygen transfer, volumetric mass-transfer coefficient…") and the parent field's scope; sources table with titles and DOI statuses; "Other questions in this topic" list.

**Why better:** the question is now understandable to a student who does not already know the topic; no question wording was altered.

## 4. Method page (MTH-035)

**Before:** name, definition if present, small table with type/aliases/sources.

**After:** "What this method is in this collection" explains that a method is a way of investigating a chemical system; "Fields that register this method" lists fields with scope and relation notes; field-level topics with descriptions.

**Why better:** 34 methods have no definition; they are no longer empty pages, and their role is grounded in registered field relations.

## 5. Technology page (TEC-004)

**Before:** `packed column`; "No further description is recorded for this technology."; aliases.

**After:** distinguishes technology from method and application; states absence of a recorded description; lists fields employing the technology with scope and relation notes, plus field-level topics.

**Why better:** all 14 technology records lack descriptions; the page is now informative without fabricating one.

## 6. Publication page (PUB-0001)

**Before:** metadata table and linked researchers only.

**After:** "Research context" states that the listed fields are the researchers' validated mappings, not a classification of the publication, and shows tier/confidence for each.

**Why better:** removes a common misreading of publication-to-field associations while adding useful context.

## 7. Taxonomy domain section

**Before:** `DOM-SE — Separation Processes and Unit Operations` followed directly by field cards.

**After:** adds "Coverage in this collection: N fields · N subfields · N topics · N methods · N mapped researchers · N trend signals. These counts describe the documented collection, not the size or importance of the domain."

**Why better:** all nine domains become comparable at a glance without inventing domain prose.

## 8. Integrity preserved

`CLM-SE00004` still reads "Partially supported — evidence is partial or weak; the claim is not fully verified." `TRD-0009` still displays `UNSUPPORTED`. `PUB-0113` still displays `UNVERIFIED_ATTRIBUTION` and its exclusion note.
