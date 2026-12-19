"""Validator for the Iteration 67 faculty-topic candidate register.

Internal-only register:
  Reports/ITERATION_67_GOVERNED_FACULTY_TOPIC_EVIDENCE/
    faculty_topic_candidate_register.json

Checks referential integrity against Site/src/data, unique mapping IDs,
attribution/evidence-rule compliance, single-hit flags, review/exclusion
statuses, and — critically — that NO mapping is activated: every record
must carry active=false and review_status must not claim human review.
Also verifies no public dist page presents a faculty-topic relationship.

Run: python Scripts/validate_faculty_topic_register.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "Site", "src", "data")
DIST = os.path.join(ROOT, "Site", "dist")
REG = os.path.join(ROOT, "Reports", "ITERATION_67_GOVERNED_FACULTY_TOPIC_EVIDENCE",
                   "faculty_topic_candidate_register.json")


def load(p):
    return json.load(open(p, encoding="utf-8"))


checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))


reg = load(REG)
faculty = {f["id"] for f in load(os.path.join(DATA, "faculty.json"))}
topics = {t["id"]: t for t in load(os.path.join(DATA, "topics.json"))}
pubs = {p["id"]: p for p in load(os.path.join(DATA, "pubs.json"))}
publinks = load(os.path.join(DATA, "publinks.json"))
active_links = {(l["faculty_id"], l["publication_id"]) for l in publinks
                if not l.get("exclude_from_active_statistics")}
links = load(os.path.join(DATA, "links.json"))
fac_fields = {}
for l in links:
    fac_fields.setdefault(l["faculty_id"], set()).add(l["field_id"])

mappings = reg["mappings"]
ids = [m["mapping_id"] for m in mappings]
check("F01 mapping IDs unique and well-formed",
      len(ids) == len(set(ids)) and all(re.fullmatch(r"FTM-\d{4}", i) for i in ids))
check("F02 register status is the Iteration 68 adjudicated state",
      reg.get("status") == "ADJUDICATED_ITERATION_68")
check("F03 active only where APPROVED_FOR_GOVERNED_ACTIVATION (no accidental activation)",
      all(m.get("active") == (m.get("activation_status") == "APPROVED_FOR_GOVERNED_ACTIVATION")
          for m in mappings)
      and reg.get("active_mappings") == sum(1 for m in mappings if m.get("active")))
check("F04 no human-review claim anywhere in review statuses",
      all("HUMAN" not in m.get("review_status", "") or "PENDING_HUMAN" in m["review_status"]
          for m in mappings))

bad_ref = []
for m in mappings:
    if m["faculty_id"] not in faculty or m["topic_id"] not in topics:
        bad_ref.append((m["mapping_id"], "faculty/topic"))
        continue
    if topics[m["topic_id"]]["field_id"] != m["field_id"]:
        bad_ref.append((m["mapping_id"], "field mismatch"))
    for sp in m["supporting_publications"]:
        if sp["publication_id"] not in pubs:
            bad_ref.append((m["mapping_id"], "unknown pub"))
        elif (m["faculty_id"], sp["publication_id"]) not in active_links:
            bad_ref.append((m["mapping_id"], "no active link " + sp["publication_id"]))
check("F05 referential integrity (faculty/topic/field/publications/active links)",
      not bad_ref, str(bad_ref[:4]))

bad_class = []
for m in mappings:
    n = len(m["supporting_publications"])
    adj = m.get("adjudication") or {}
    if adj.get("final_class") == "READY_FOR_AI_GOVERNED_ACTIVATION":
        # Iteration 68 activation rule: >=2 independent supporting publications,
        # field-consistent, explicitly approved status recorded.
        if adj.get("independent_supporting_publications", 0) < 2 \
                or adj["independent_supporting_publications"] != n \
                or m["field_id"] not in fac_fields.get(m["faculty_id"], set()) \
                or m.get("activation_status") != "APPROVED_FOR_GOVERNED_ACTIVATION":
            bad_class.append((m["mapping_id"], "activation rules"))
    if m["candidate_class"] in ("ELIGIBLE_AI_AUDITED", "TITLE_FIRST_AUDITED"):
        # downgraded at adjudication (e.g. duplicate-publication collapse):
        # inactive eligible records must carry a non-ready final class so
        # the demotion is explicit. Active ones are checked above.
        if not m.get("active") and (not adj or adj.get("final_class") == "READY_FOR_AI_GOVERNED_ACTIVATION"):
            bad_class.append((m["mapping_id"], "eligible-but-inactive without adjudication"))
    elif m["candidate_class"] == "SINGLE_HIT":
        if n != 1 or not m.get("single_hit"):
            bad_class.append((m["mapping_id"], "single-hit flag"))
    elif m["candidate_class"] == "EXCLUDED":
        if n != 0 or m["review_status"] != "EXCLUDED":
            bad_class.append((m["mapping_id"], "excluded shape"))
    elif m["candidate_class"] == "REVIEW_QUEUE":
        if m["review_status"] != "REVIEW_QUEUE_AI_AUDITED":
            bad_class.append((m["mapping_id"], "review status"))
    else:
        bad_class.append((m["mapping_id"], "unknown class"))
check("F06 evidence-rule compliance (activation independence rule, single-hit flag, excluded empty)",
      not bad_class, str(bad_class[:4]))

pairs = [(m["faculty_id"], m["topic_id"]) for m in mappings]
check("F07 no duplicate (faculty, topic) pairs in register",
      len(pairs) == len(set(pairs)))
check("F08 counts block matches computed classes",
      reg["counts"]["eligible_ai_audited"] == sum(1 for m in mappings if m["candidate_class"] == "ELIGIBLE_AI_AUDITED")
      and reg["counts"]["single_hit"] == sum(1 for m in mappings if m["candidate_class"] == "SINGLE_HIT")
      and reg["counts"]["review_queue"] == sum(1 for m in mappings if m["candidate_class"] == "REVIEW_QUEUE")
      and reg["counts"]["excluded_after_audit"] == sum(1 for m in mappings if m["candidate_class"] == "EXCLUDED")
      and reg["counts"]["screened_candidates"] + reg["counts"].get("title_first_admissions", 0) == len(mappings))

bad_pres = [e for e in reg.get("not_registered_preserved", [])
            if not e.get("exclusion_reason") or e["candidate_class"] not in
            ("EXCLUDED_FIELD_INCONSISTENT", "INSUFFICIENT_SINGLE_PUB", "INSUFFICIENT_MULTI_PUB")]
check("F09 preserved non-registered candidates all carry exclusion reasons",
      not bad_pres and len(reg.get("not_registered_preserved", [])) ==
      reg["counts"]["preserved_not_registered"])

# F10: public output must present EXACTLY the activated mappings (Iteration 68):
# level-2 group on questions under activated topics, listing the mapped faculty
# and supporting publications; no FTM ids; inactive mappings never appear.
bad_public = []
if os.path.isdir(DIST):
    activated = {(m["faculty_id"], m["topic_id"]) for m in mappings if m.get("active")}
    for dp, _dn, fns in os.walk(DIST):
        for fn in fns:
            if fn.endswith(".html"):
                path = os.path.join(dp, fn)
                txt = open(path, encoding="utf-8", errors="ignore").read()
                if "FTM-" in txt:
                    bad_public.append(("ftm-id", os.path.relpath(path, DIST)))
    # every activated mapping's questions must show the group with that faculty;
    # every inactive mapping's faculty must not be presented as topic-recorded.
    all_q = load(os.path.join(DATA, "questions.json"))
    for m in mappings:
        for qid in m.get("question_ids", []):
            p = os.path.join(DIST, "questions", qid, "index.html")
            if not os.path.exists(p):
                continue
            txt = open(p, encoding="utf-8", errors="ignore").read()
            has_group = "Researchers recorded for this topic" in txt
            fac_link = ('faculty/%s/' % m["faculty_id"]) in txt.split("Researchers recorded for this topic")[-1].split("Researchers mapped to the parent field")[0] if has_group else False
            if m.get("active") and not fac_link:
                bad_public.append(("missing-activated", qid, m["faculty_id"]))
            if not m.get("active") and has_group and fac_link and m["topic_id"] == next(
                    (q.get("topic_id") for q in all_q if q["id"] == qid), None):
                bad_public.append(("inactive-presented", qid, m["faculty_id"]))
check("F10 public output presents exactly the activated mappings (no FTM ids, no inactive leakage)",
      not bad_public, str(bad_public[:4]))

# F11: question_ids recorded for eligible mappings resolve to real questions
qids = {q["id"] for q in load(os.path.join(DATA, "questions.json"))}
bad_q = [m["mapping_id"] for m in mappings
         if any(q not in qids for q in m.get("question_ids", []))]
check("F11 recorded question IDs resolve (context only, no direct claim)", not bad_q, str(bad_q[:4]))

# F12 (Iteration 69 duplicate regression fixture): PUB-0165/PUB-0166 are the
# same underlying publication. AUT-009's record must count it once
# (independent == 1) and must not be active.
DUP_GROUPS = [frozenset(g) for g in
              ({"PUB-0165", "PUB-0166"}, {"PUB-0094", "PUB-0099"},
               {"PUB-0176", "PUB-0177"}, {"PUB-0189", "PUB-0190"})]
aut009 = next((m for m in mappings if m["faculty_id"] == "AUT-009" and m["topic_id"] == "TOP-EN-03"), None)
check("F12 duplicate fixture: PUB-0165/PUB-0166 counted once for AUT-009 (provisional, inactive)",
      aut009 is not None
      and aut009["adjudication"]["independent_supporting_publications"] == 1
      and aut009.get("active") is False
      and aut009["adjudication"]["final_class"] == "RETAIN_AS_PROVISIONAL")
# F13: no active mapping may draw two supporting publications from one
# duplicate group (independence cannot be satisfied by duplicates).
bad_dup_active = []
for m in mappings:
    if not m.get("active"):
        continue
    sup_ids = {sp["publication_id"] for sp in m["supporting_publications"]}
    for g in DUP_GROUPS:
        if len(sup_ids & g) > 1:
            bad_dup_active.append((m["mapping_id"], sorted(sup_ids & g)))
check("F13 no active mapping double-counts a duplicate group", not bad_dup_active, str(bad_dup_active[:3]))
# F14: same real DOI must not appear under two publication IDs in supporting sets.
doi_to_pubs = {}
for pid, p in pubs.items():
    doi = (p.get("doi_value") or "").strip().lower()
    if doi and p.get("doi_status_normalized") == "REAL_DOI":
        doi_to_pubs.setdefault(doi, set()).add(pid)
shared_doi_active = [doi for doi, pids in doi_to_pubs.items() if len(pids) > 1]
check("F14 no real DOI is shared by multiple publication IDs", not shared_doi_active, str(shared_doi_active[:3]))

print("validate_faculty_topic_register: %d checks, %d passed, %d failed"
      % (len(checks), sum(1 for _, ok, _ in checks if ok), sum(1 for _, ok, _ in checks if not ok)))
for name, ok, detail in checks:
    print(("  PASS " if ok else "  FAIL ") + name + (" :: " + detail if detail and not ok else ""))
sys.exit(0 if all(ok for _, ok, _ in checks) else 1)
