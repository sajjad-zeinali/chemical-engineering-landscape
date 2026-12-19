"""Question-to-researcher relevance governance validator (Iteration 66).

Verifies, from Site/src/data (derived from the canonical release) and the
built Site/dist HTML, that question pages present researchers exactly as
the recorded evidence supports:

  * LEVEL 1 (direct question evidence) does not exist in the data model:
    no claim targets a question, no relation involves a question, and
    question source IDs are disjoint from publication/link parent
    source IDs. If this ever becomes false, the presentation layer must
    be revisited before any "works on this question" language is used.
  * LEVEL 2 (topic/subfield-level researcher evidence) does not exist:
    faculty mappings (links.json) are field-level only.
  * LEVEL 3 (parent-field context): every researcher listed on a
    question page is mapped to that question's parent field, shown
    with the governance explanation and a linked-publication count
    that matches the active-links rule used on researcher profiles.
  * LEVEL 4 (no supported researcher): questions whose field has no
    mapped researcher render the honest no-supported-researcher panel
    and list nobody.

Run after: python Scripts/build_website_data.py && (cd Site && npm run build)
Then:      python Scripts/validate_question_researcher_relevance.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "Site", "src", "data")
DIST = os.path.join(ROOT, "Site", "dist")


def load(name):
    return json.load(open(os.path.join(DATA, name), encoding="utf-8"))


checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))


questions = load("questions.json")
topics = {t["id"]: t for t in load("topics.json")}
claims = load("claims.json")
links = load("links.json")
pubs = load("pubs.json")
publinks = load("publinks.json")
relations = load("relations.json")
faculty = load("faculty.json")

qids = {q["id"] for q in questions}

# --- Level 1 must be absent from the canonical/derived model ---------------
check("V01 no claim targets a research question",
      not any(c["target_id"] in qids for c in claims))
check("V02 no relation involves a research question",
      not any(r["from_id"] in qids or r["to_id"] in qids for r in relations))
q_sources = set()
for q in questions:
    q_sources.update(q.get("source_ids") or [])
pub_sources = set()
for p in pubs:
    pub_sources.update(p.get("source_ids_parent") or [])
link_sources = set()
for l in links:
    link_sources.update(l.get("source_ids") or [])
check("V03 question sources disjoint from publication parent sources",
      not (q_sources & pub_sources))
check("V04 question sources disjoint from faculty-link sources",
      not (q_sources & link_sources))

# --- Level 2 must be absent: faculty mappings are field-level only ----------
check("V05 every faculty mapping is field-level (field_id present, no topic/question key)",
      all(l.get("field_id") and "topic_id" not in l and "question_id" not in l
          for l in links))

# --- Recompute the expected Level-3 lists ------------------------------------
field_by_topic = {}
for q in questions:
    t = topics.get(q.get("topic_id") or "")
    field_by_topic[q["id"]] = t["field_id"] if t else None
check("V06 every question resolves to a topic and a field",
      all(fid for fid in field_by_topic.values()))

people_by_field = {}
for l in links:
    people_by_field.setdefault(l["field_id"], set()).add(l["faculty_id"])

active_count = {}
for l in publinks:
    if not l.get("exclude_from_active_statistics"):
        active_count[l["faculty_id"]] = active_count.get(l["faculty_id"], 0) + 1

FACULTY_LINK = re.compile(r'href="[^"]*faculty/([A-Za-z]+(?:-[A-Za-z]+)*-\d+)/"')
PTEXT = re.compile(r"(\d+) linked publications? recorded|no linked publication recorded")


def pub_text_ok(html, fid):
    # find the person line and check its publication-count wording
    m = re.search(r"faculty/%s/[^<]*</a>(.*?)</li>" % re.escape(fid), html, re.S)
    if not m:
        return False
    tail = re.sub(r"<[^>]+>", " ", m.group(1))
    n = active_count.get(fid, 0)
    if n == 0:
        return "no linked publication recorded" in tail
    return ("%d linked publication" % n) in tail


bad_people, bad_text, bad_zero, bad_governance = [], [], [], []
for q in questions:
    path = os.path.join(DIST, "questions", q["id"], "index.html")
    if not os.path.exists(path):
        bad_governance.append((q["id"], "missing page"))
        continue
    html = open(path, encoding="utf-8", errors="ignore").read()
    fid = field_by_topic[q["id"]]
    expected = people_by_field.get(fid, set())
    listed = set(FACULTY_LINK.findall(html))
    # the page also links "browse all researchers for this field"; that
    # href is faculty/?field=... and carries no faculty id, so every
    # faculty/<id>/ link in the researcher section must be expected.
    section = html.split("Researchers mapped to the parent field", 1)[-1]
    section = section.split("Other questions in this topic", 1)[0]
    listed = set(FACULTY_LINK.findall(section))
    if listed != expected:
        bad_people.append((q["id"], sorted(listed - expected)[:3],
                           sorted(expected - listed)[:3]))
    if expected:
        if "Direct evidence for this specific question" not in html \
                or "nobody below is presented as working on this question" not in html \
                or "Parent-field context" not in html:
            bad_governance.append((q["id"], "governance panel missing"))
        for person_id in sorted(expected):
            if not pub_text_ok(section, person_id):
                bad_text.append((q["id"], person_id))
    else:
        if "No supported researcher identified" not in html or listed:
            bad_zero.append(q["id"])

check("V07 every question page lists exactly the parent-field researchers",
      not bad_people, str(bad_people[:3]))
check("V08 parent-field pages carry the level-1/2/3 governance explanation",
      not bad_governance, str(bad_governance[:3]))
check("V09 per-person linked-publication counts match the profile rule",
      not bad_text, str(bad_text[:3]))
check("V10 zero-researcher fields render the honest no-supported-researcher panel",
      not bad_zero, str(bad_zero[:5]))
# wording scan: no page may present a researcher as working on the question
bad_wording = []
for q in questions:
    path = os.path.join(DIST, "questions", q["id"], "index.html")
    if not os.path.exists(path):
        continue
    html = open(path, encoding="utf-8", errors="ignore").read()
    if re.search(r"works on this question|working on this question(?!<)", html) \
            and "nobody below is presented as working on this question" not in html \
            and "None is shown as working" not in html and "no researcher" not in html.lower():
        bad_wording.append(q["id"])
check("V11 no unsupported 'works on this question' presentation",
      not bad_wording, str(bad_wording[:5]))

print("validate_question_researcher_relevance: %d checks, %d passed, %d failed"
      % (len(checks), sum(1 for _, ok, _ in checks if ok),
         sum(1 for _, ok, _ in checks if not ok)))
for name, ok, detail in checks:
    print(("  PASS " if ok else "  FAIL ") + name + (" :: " + detail if detail and not ok else ""))
sys.exit(0 if all(ok for _, ok, _ in checks) else 1)
