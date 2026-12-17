# Faculty and Publication Mapping Audit — Product Improvement Iteration 6

**Project:** Chemical Engineering Research Landscape
**Authoritative release:** `Data/Releases/CONTENT-RELEASE-1.2` (frozen, immutable)
**Audit scope:** Faculty research mapping, publication attribution, faculty profile consistency, research-area coverage
**Coverage:** Complete inspection of faculty.json, faculty_field_links.json, publications.json, publication_links.json, research_profiles.json, crosswalk files

---

## 1. Faculty mapping overview

| Metric | Value |
|--------|-------|
| Faculty records | 101 (UT 42, SUT 31, AUT 28) |
| Faculty–field links | 488 |
| Publications | 219 |
| Publication links | 234 |

**Tier distribution:**
- PRIMARY: 150 (publication-backed, coherent work)
- SECONDARY: 214 (distinct supporting line)
- OCCASIONAL: 124 (declaration or limited evidence)

**Coverage by institution:**
- UT: 42 faculty
- SUT: 31 faculty
- AUT: 28 faculty (including one watch-list record)

---

## 2. Research mapping quality

### 2.1 Tier definitions

The tier system describes **evidence strength, not research quality**:
- **PRIMARY:** Publication-backed and coherent work in the field
- **SECONDARY:** A distinct supporting line of evidence
- **OCCASIONAL:** Rests on a declaration or limited evidence

### 2.2 Attribution statuses on faculty–field links

| Status | Meaning |
|--------|---------|
| VERIFIED_ATTRIBUTION | Canonical author-token match between faculty name and publication author list |
| ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS | Partial/uncertain author match |
| UNVERIFIED_ATTRIBUTION | No author-token match; excluded from active statistics |
| INSUFFICIENT_EVIDENCE_TO_ASSESS | Weak corroboration |

79 weak PRIMARY mappings were reviewed (PC-0011): 68 retained, 11 downgraded; attribution status is explicit on all links.

### 2.3 Publication attribution

All 219 publications carry `authorship_status`:
- AUTHORSHIP_VERIFIED — CrossRef name-token overlap
- AUTHORSHIP_PARTIALLY_VERIFIED — partial match
- PLACEHOLDER_DOI_CONFIRMED — confirmed but no DOI
- AUTHORSHIP_AMBIGUOUS — identity could not be resolved
- AUTHORSHIP_UNVERIFIABLE — could not be verified against external record
- PUBLICATION_IDENTITY_UNVERIFIED — publication identity not verified

**PUB-0113:** `authorship_status: AUTHORSHIP_UNVERIFIABLE`, `attribution_status: UNVERIFIED_ATTRIBUTION`, `active_attribution: false`. Properly excluded.

### 2.4 Faculty profile consistency

Faculty profile pages show:
- University badge
- Field mappings organized by tier (Primary/Secondary/Occasional/Unverified claims)
- Confidence badges (High/Medium/Low)
- Attribution status badges
- Publication lists (active only, excluding unverified attributions)
- Source cross-references (parent evidence sources and profile sources)

Each page includes limitations stating that:
- The collection is not a complete publication record
- Tiers describe evidence strength, not research quality
- High/Medium/Low confidence are not equivalent
- Co-authored papers show collaboration, not sole ownership

---

## 3. Research-area coverage

Faculty are mapped to fields across all 9 domains. No faculty is ranked or recommended. Mapping is based on publication-level evidence where available, with explicit flags for uncertain or insufficient cases.

**Fields with no mapped faculty:** Some fields have no faculty links. The site states: "A field with no mapped researcher reflects coverage in this collection, not the field's importance or local activity."

---

## 4. Potential duplication and misleading generalizations

### 4.1 No faculty ranking

The site does not rank faculty, compute relevance scores, or produce shortlists. Personalized layers from the parent project are excluded.

### 4.2 No misleading generalizations

Faculty profiles avoid generalizations like "expert in X" or "leader in Y". They show documented field links with evidence tiers and confidence levels.

### 4.3 PUB-0113 handling

The PUB-0113/SUT-019 attribution was made explicitly UNVERIFIED and excluded from active statistics. No faculty was guessed. The original attribution is retained only as legacy provenance.

---

## 5. Conclusion

The faculty research landscape is useful and defensible. The site gives readers an accurate impression of researchers' documented research activities, with explicit evidence tiers, confidence levels, and attribution statuses. No misleading generalizations were found. PUB-0113 is properly excluded. The mapping does not constitute a faculty ranking or recommendation exercise.
