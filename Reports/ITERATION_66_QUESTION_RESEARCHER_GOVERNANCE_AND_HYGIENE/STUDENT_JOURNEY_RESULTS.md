# Student Journey Results

No human testing was performed or is claimed. Journeys were executed as
scripted checks over the built HTML (`six_question_battery.json` in this
directory) using representative cases chosen from the data, because the
named I63 Q5/six-question artifacts do not exist in this tree.

## Six-question battery (constructed equivalent)

| Case | Question | Type | People listed | Governance panel | Per-person pub counts |
|---|---|---|---|---|---|
| 1 | QST-SE-21 | Strongest PRIMARY field (13 PRIMARY) | 19 | yes | 19 counts |
| 2 | QST-EM-01 | Largest list (25 people, FLD-EM-01) | 25 | yes | 25 counts |
| 3 | QST-BI-08 | Parent-only, OCCASIONAL only, no PRIMARY | 3 | yes | 3 counts |
| 4 | QST-EM-25 | Zero mapped researchers (FLD-EM-05) | 0 | level-4 panel | n/a (none listed) |
| 5 | QST-TF-01 | Topic with registered claims (2) | 10 | yes | 10 counts |
| 6 | QST-BI-14 | Single OCCASIONAL researcher | 1 | yes | 1 count |

All six render the correct level treatment; the full validator extends
the same assertions to all 406 pages (lists exactly match the
parent-field register; every count matches the profile rule).

## Task walk-throughs

1. **"Which researchers are directly relevant to this question?"**
   Answer available on every question page: none is recorded as direct;
   the panel says so in the first bullet. The student is not misled
   into reading field membership as question work.
2. **"Direct vs broader association?"** The three-bullet panel
   distinguishes direct (absent) / topic-level (absent) / parent-field
   (populated), and group headings (Primary/Secondary/Occasional
   research connection) describe mapping-evidence strength only.
3. **"Open a profile and inspect publications."** Each name links to
   the profile; spot-verified for QST-SE-21: UT-013 profile lists
   PUB-0025/PUB-0026 (2 links — matches the "2 linked publications
   recorded" shown beside the name), UT-015 lists PUB-0029/PUB-0030.
   Validator V09 proves count equality for every listed person on
   every question page.
4. **"Why does this researcher appear here?"** Panel + line: recorded
   faculty–field mapping to the parent field; tier group; institution;
   publication-link count. The mapping basis/rationale is one click
   away on the profile (field rows with signals and audit detail).
5. **"Not enough evidence?"** Zero-field questions (21) show the
   level-4 panel naming the field and stating the gap is in recorded
   evidence, with topic/field pages as the honest starting points.

Pre-I66, tasks 1 and 5 were answerable only from a single disclaimer
sentence / a muted empty-list sentence; task 4 required opening each
profile with no count preview. The journey result is strictly more
informative with no stronger implied claim.

## Performance / UX on affected routes

- Question page mean size 18,204 → 19,313 bytes (+1,109; +6.1%),
  entirely the governance panel and per-person counts; no new scripts,
  styles, fonts, or assets. Max question page 25,223 bytes (QST-EM-01).
- Heading order remains h2 → h3; the panel is a labelled section with
  `aria-labelledby`; the level-4 `id` exists in only one rendered
  branch per page (no duplicate IDs).
- Researcher groups remain plain lists; mobile layout unaffected
  (no CSS change this iteration).
