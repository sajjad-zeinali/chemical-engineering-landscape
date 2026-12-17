"""Iteration 15 regression checks (recomputed independently from Release 1.7).

Run after `python Scripts/build_website_data.py`:
    python Scripts/regression_iteration_15.py

Asserts the count definitions and presentation derivations used by the
website against the authoritative release records — without trusting the
builder's own outputs for the expected values. Exits non-zero on failure.
Does not modify the release, the freeze, or any generated file.
"""
import collections
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = os.path.join(ROOT, "Data", "Releases", "CONTENT-RELEASE-1.7")
failures = []


def check(label, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + label + ((" — " + detail) if detail else ""))
    if not cond:
        failures.append(label)


def load(p):
    return json.load(open(os.path.join(REL, p), encoding="utf-8"))


fields = {f["id"]: f for f in load("taxonomy/fields.json")}
claims = [json.loads(l) for l in open(os.path.join(REL, "registry/claims.jsonl"), encoding="utf-8") if l.strip()]
links = load("faculty/faculty_field_links.json")
relations = [json.loads(l) for l in open(os.path.join(REL, "registry/relations.jsonl"), encoding="utf-8") if l.strip()]
vocab = load("config/vocabularies.json")
pubs = {p["id"]: p for p in load("publications/publications.json")}
overlay = load("AUDIT_OVERLAY.json")
guides = json.load(open(os.path.join(ROOT, "Site/src/data/field_guides.json"), encoding="utf-8"))
audit = json.load(open(os.path.join(ROOT, "Site/src/data/audit_semantics.json"), encoding="utf-8"))

# --- Count definitions: direct vs linked (direct + subfield) claims/sources ---
for fid in sorted(fields):
    sub_ids = {s["id"] for s in fields[fid].get("indicative_subfields", [])}
    direct = [c for c in claims if c["target_id"] == fid]
    sub = [c for c in claims if c["target_id"] in sub_ids]
    g = guides[fid]
    ok = (g["direct_claim_count"] == len(direct)
          and g["subfield_claim_count"] == len({c["id"] for c in sub} - {c["id"] for c in direct})
          and g["linked_claim_count"] == len(direct) + len({c["id"] for c in sub} - {c["id"] for c in direct})
          and g["direct_source_count"] == len({s for c in direct for s in c.get("source_ids") or []})
          and g["linked_source_count"] == len({s for c in direct + sub for s in c.get("source_ids") or []}))
    if not ok:
        check("claim/source breakdown %s" % fid, False, str(g))
check("claim/source breakdowns recomputed for all 67 fields", not failures)

before = len(failures)
em = guides["FLD-EM-01"]
check("EM-01 linked claims = 12 (9 direct + 3 subfield)",
      (em["direct_claim_count"], em["subfield_claim_count"], em["linked_claim_count"]) == (9, 3, 12),
      "%s/%s/%s" % (em["direct_claim_count"], em["subfield_claim_count"], em["linked_claim_count"]))
check("EM-01 linked sources = 6 (4 direct)", em["linked_source_count"] == 6 and em["direct_source_count"] == 4)
tf_links = [l for l in links if l["field_id"] == "FLD-TF-01"]
check("TF-01 researcher links = 10 in guide and link table",
      guides["FLD-TF-01"]["faculty_count"] == len(tf_links) == 10)

# --- Registered relations vs document-derived mentions stay distinct --------
reg_methods = collections.defaultdict(set)
reg_techs = collections.defaultdict(set)
for r in relations:
    if r["to_id"].startswith("MTH-"):
        reg_methods[r["from_id"]].add(r["to_id"])
    if r["to_id"].startswith("TEC-"):
        reg_techs[r["from_id"]].add(r["to_id"])
bad = [fid for fid in fields
       if guides[fid]["registered_method_count"] != len(reg_methods.get(fid, set()))
       or guides[fid]["registered_technology_count"] != len(reg_techs.get(fid, set()))]
check("registered method/technology counts match relation register (67 fields)", not bad, str(bad[:5]))
zero_reg = [fid for fid in fields if not reg_methods.get(fid)]
check("27 fields have zero registered methods (document naming covers the gap honestly)",
      len(zero_reg) == 27 and all(guides[f]["doc_methods"] for f in zero_reg),
      "%d zero-registered fields" % len(zero_reg))
check("EM-01 has 0 registered but 11 document-named methods",
      guides["FLD-EM-01"]["registered_method_count"] == 0
      and len(guides["FLD-EM-01"]["doc_methods"]) == 11
      and len(guides["FLD-EM-01"]["doc_methods_unregistered"]) == 11)
check("no document-derived ID is marked registered unless in the register",
      all(m["registered"] == (m["id"] in reg_methods.get(fid, set()))
          for fid, g in guides.items() for m in g["doc_methods"])
      and all(t["registered"] == (t["id"] in reg_techs.get(fid, set()))
              for fid, g in guides.items() for t in g["doc_technologies"]))

# --- Methods/technologies completeness (no fabricated definitions) ----------
with_def = [m["id"] for m in vocab["methods"] if str(m.get("definition") or "").strip()]
check("22 of 56 methods carry a definition; 34 do not (shown as not recorded)",
      len(with_def) == 22, str(len(with_def)))
check("0 of 14 technologies carry a description (shown as not recorded)",
      all(not str(t.get("description") or t.get("definition") or "").strip() for t in vocab["technologies"]))

# --- Trends: exactly one UNSUPPORTED signal ---------------------------------
tc = overlay.get("trend_classification") or {}
unsup = sorted(k for k, v in tc.items() if v == "UNSUPPORTED")
check("UNSUPPORTED trend set is exactly [TRD-0009]", unsup == ["TRD-0009"], str(unsup))
check("trend classification counts copied (5/12/4/1)", audit.get("trend_classification_counts") ==
      {"SUPPORTED": 5, "SUPPORTED_WITH_QUALIFICATIONS": 12, "WEAKLY_SUPPORTED": 4, "UNSUPPORTED": 1},
      str(audit.get("trend_classification_counts")))

# --- Verification depth: metadata-only dominance stated, not upgraded -------
dc = audit.get("verification_depth_counts") or {}
check("REGISTRY_METADATA_ONLY = 921 of 1000 claims", dc.get("REGISTRY_METADATA_ONLY") == 921
      and sum(dc.values()) == 1000, str(dc.get("REGISTRY_METADATA_ONLY")))
sv = audit.get("source_verification_summary") or {}
check("17 of 516 sources mention full-text verification", sv.get("full_text_mentioned") == 17 and sv.get("total") == 516)

# --- Future-dated publications carry their recorded status ------------------
future = sorted(p["id"] for p in pubs.values()
                if str(p.get("year") or "").isdigit() and int(p["year"]) > 2026)
check("six 2027 records, all recorded online-first", len(future) == 6
      and all("Online-first" in str(pubs[i].get("publication_status") or "") for i in future), str(future))

# --- Beginner summaries: verbatim Section A, bounded length -----------------
wc = {fid: g["beginner_summary"]["word_count"] for fid, g in guides.items()}
check("beginner summaries present for all fields, 100-240 words",
      len(wc) == 67 and all(100 <= w <= 240 for w in wc.values()),
      "min %d max %d" % (min(wc.values()), max(wc.values())))
em_text = open(os.path.join(REL, "fields", "FLD-EM-01.md"), encoding="utf-8").read()
m = re.search(r"^## A\..*?$", em_text, re.M)
first_sentence = re.sub(r"[*`#>|]", " ", em_text[m.end():].strip().split(".")[0]).strip()
first_sentence = " ".join(first_sentence.split())
check("EM-01 summary opens with its Section A wording",
      guides["FLD-EM-01"]["beginner_summary"]["text"].startswith(first_sentence[:60]))

# --- PRIMARY mapping evidence profile ---------------------------------------
fac = load("faculty/faculty.json")
singles = sum(1 for f in fac for a in (f.get("primary_fields") or [])
              if (a.get("signals") or {}).get("publication_title_hits") == 1)
total_prim = sum(1 for f in fac for a in (f.get("primary_fields") or []))
check("108 of 150 PRIMARY links rest on a single publication-title hit",
      (singles, total_prim) == (108, 150), "%d/%d" % (singles, total_prim))

print()
if failures:
    print("FAILED: %d check(s)" % len(failures))
    sys.exit(1)
print("ALL ITERATION 15 REGRESSION CHECKS PASSED")
