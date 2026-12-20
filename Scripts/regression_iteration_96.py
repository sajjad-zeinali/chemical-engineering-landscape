"""Focused regression checks for Iteration 96 (I95-F01/F04/F05/F06/F07).

Run after Scripts/build_website_data.py (and, for the dist checks, after
`npm run build` in Site/). Exits non-zero on any failure. Stdlib only.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "Site", "src", "data")
DIST = os.path.join(ROOT, "Site", "dist")
PUB = os.path.join(ROOT, "Site", "public", "discovery-index.json")

failures = []


def check(label, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print("[%s] %s%s" % (status, label, (" — " + detail) if detail and not ok else ""))
    if not ok:
        failures.append(label)


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as fh:
        return json.load(fh)


relations = load("relations.json")
guides = load("field_guides.json")
fields = {f["id"]: f for f in load("fields.json")}

# --- I95-F06: registered counts are typed-relation counts -------------------
typed_m = {}
typed_t = {}
for r in relations:
    if r.get("relation") == "uses_method":
        typed_m.setdefault(r["from_id"], set()).add(r["to_id"])
    if r.get("relation") == "employs_technology":
        typed_t.setdefault(r["from_id"], set()).add(r["to_id"])

bad_counts = [fid for fid in fields
              if guides[fid]["registered_method_count"] != len(typed_m.get(fid, set()))
              or guides[fid]["registered_technology_count"] != len(typed_t.get(fid, set()))]
check("F06 registered counts match typed relations (all 67 fields)", not bad_counts, str(bad_counts[:6]))

bad_rows = [fid for fid in fields
            if {m["id"] for m in guides[fid]["methods"]} != typed_m.get(fid, set())
            or {t["id"] for t in guides[fid]["technologies"]} != typed_t.get(fid, set())]
check("F06/F04 guide rows equal typed registered sets (no prefix-only rows)", not bad_rows, str(bad_rows[:6]))

check("F06 EM-02 registered technologies = 0 (TEC-011/013 are related_to, not employs)",
      guides["FLD-EM-02"]["registered_technology_count"] == 0
      and not guides["FLD-EM-02"]["technologies"],
      str(guides["FLD-EM-02"]["technologies"]))

# --- I95-F04: rows never truncated below the stated count -------------------
check("F04 guide method/tech rows match registered counts (no silent cap)",
      all(len(g["methods"]) == g["registered_method_count"]
          and len(g["technologies"]) == g["registered_technology_count"]
          for g in guides.values()))

# --- I95-F07/F01: discovery notes are student-facing; doc-named edges exist --
with open(PUB, encoding="utf-8") as fh:
    disc = json.load(fh)
edges = disc.get("edges")
if edges is None:  # Iteration 110 (Step 7): merge per-type edge shards
    edges = {}
    for _f in disc.get("edge_shards", {}).values():
        with open(os.path.join(ROOT, "Site", "public", _f.replace("/", os.sep)), encoding="utf-8") as fh:
            edges.update(json.load(fh).get("edges", {}))
raw_notes = []
for src, bucket in edges.items():
    for e in bucket:
        n = e.get("note") or ""
        if "Confidence:" in n or "Row cites" in n or "Release 1.7" in n or n.startswith("/"):
            raw_notes.append((src, e["id"], n[:80]))
check("F07 no raw provenance notes in discovery index", not raw_notes, str(raw_notes[:3]))

em02_rels = {e["rel"] for e in edges.get("FLD-EM-02", [])}
check("F01 EM-02 trail has a Methods group (document-named DEM)",
      any(r.startswith("Methods") for r in em02_rels), str(sorted(em02_rels)))
em02_methods = [e["id"] for e in edges.get("FLD-EM-02", []) if e["rel"].startswith("Methods")]
check("F01 EM-02 doc-named method edge targets MTH-003 (DEM)",
      "MTH-003" in em02_methods, str(em02_methods))

# --- Dist checks (after npm run build) --------------------------------------
def dist_text(rel):
    p = os.path.join(DIST, rel)
    if not os.path.exists(p):
        return ""
    with open(p, encoding="utf-8", errors="ignore") as fh:
        return fh.read()


pi01 = dist_text(os.path.join("fields", "FLD-PI-01", "index.html"))
check("F02 PI-01 renders static flow figure", 'class="flow-figure"' in pi01)
check("F02 PI-01 flowchart source preserved in fallback details",
      "flowchart LR" in pi01 and "flow-source" in pi01)
pi_all = all('class="flow-figure"' in dist_text(os.path.join("fields", "FLD-PI-0%d" % i, "index.html"))
             for i in range(1, 9))
check("F02 all PI-01..08 render flow figures", pi_all)

methods_idx = dist_text(os.path.join("methods", "index.html"))
check("F05 methods index has no 'other methods' section hiding CFD family",
      "other methods" not in methods_idx.lower())
comp_sec = methods_idx.split("computational methods", 1)
check("F05 CFD appears in computational grouping",
      len(comp_sec) == 2 and "MTH-001" in comp_sec[1].split("analytical methods")[0])

en01 = dist_text(os.path.join("fields", "FLD-EN-01", "index.html"))
check("F04 EN-01 field page lists all 11 registered methods",
      en01.count("methods/MTH-") >= 11, "count=%d" % en01.count("methods/MTH-"))

print()
if failures:
    print("FAILED: %d check(s)" % len(failures))
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("ALL ITERATION 96 CHECKS PASSED")
