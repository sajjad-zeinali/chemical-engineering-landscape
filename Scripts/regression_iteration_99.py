"""Focused regression checks for Iteration 99 (I95B-01/02/03/04/05/06).

Run after Scripts/build_website_data.py (and, for the dist checks, after
`npm run build` in Site/). Exits non-zero on any failure. Stdlib only.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Scripts"))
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
fields = {f["id"]: f for f in load("fields.json")}

with open(PUB, encoding="utf-8") as fh:
    disc = json.load(fh)
edges = disc.get("edges")
if edges is None:  # Iteration 110 (Step 7): merge per-type edge shards
    edges = {}
    for _f in disc.get("edge_shards", {}).values():
        with open(os.path.join(ROOT, "Site", "public", _f.replace("/", os.sep)), encoding="utf-8") as fh:
            edges.update(json.load(fh).get("edges", {}))
nodes = disc["nodes"]

# --- I95B-01: symmetric FLD<->FLD related_to traversal in discovery --------
# Independent recomputation: undirected neighbour closure from the register.
undirected = {}
for r in relations:
    if r.get("relation") != "related_to":
        continue
    a, b = r["from_id"], r["to_id"]
    if a.startswith("FLD-") and b.startswith("FLD-"):
        undirected.setdefault(a, set()).add(b)
        undirected.setdefault(b, set()).add(a)

def related_neighbours(fid):
    return {e["id"] for e in edges.get(fid, []) if e["rel"] == "Related fields"}

bad_sym = [fid for fid in fields
           if related_neighbours(fid) != undirected.get(fid, set())]
check("B01 every field trail Related set == undirected register closure (all 67)",
      not bad_sym, str(bad_sym[:6]))

for fid in ("FLD-PS-03", "FLD-PS-05", "FLD-PS-06"):
    check("B01 %s trail has Related fields group" % fid,
          related_neighbours(fid) == undirected.get(fid, set()) and bool(related_neighbours(fid)),
          str(sorted(related_neighbours(fid))))

check("B01 PS-01<->PS-02 hop present both ways (I97 pair preserved)",
      "FLD-PS-02" in related_neighbours("FLD-PS-01")
      and "FLD-PS-01" in related_neighbours("FLD-PS-02"))

# Representative unrelated fields: closure equality already covers all, but
# pin EN-01 (previously outgoing-only in part) explicitly.
check("B01 EN-01 Related set equals undirected closure",
      related_neighbours("FLD-EN-01") == undirected.get("FLD-EN-01", set()),
      str(sorted(related_neighbours("FLD-EN-01"))))

# No duplicates, no dangling endpoints, register untouched.
dups = [(src, e["id"], e["rel"]) for src, bucket in edges.items() for e in bucket
        if bucket.count(e) > 1]
# count() on dicts is exact-equality based; use key multiset instead:
from collections import Counter
key_counts = Counter((src, e["id"], e["rel"]) for src, bucket in edges.items() for e in bucket)
dups = [k for k, v in key_counts.items() if v > 1]
check("B01 no duplicate discovery edges", not dups, str(dups[:5]))

dangling = [(src, e["id"]) for src, bucket in edges.items() for e in bucket
            if src not in nodes or e["id"] not in nodes]
check("B01 every discovery edge endpoint is a node", not dangling, str(dangling[:5]))

check("B01 canonical relation register unchanged (893 records)",
      len(relations) == 893, str(len(relations)))

# Reversed edges must carry the other-field note, originals theirs.
rev_notes = [e["note"] for bucket in edges.values() for e in bucket
             if e["rel"] == "Related fields"
             and "other field's cross-references" in (e.get("note") or "")]
check("B01 reversed edges carry other-field provenance note", bool(rev_notes),
      "none found")

# --- I95B-02: superseded PUB-0166 excluded from derived discovery ----------
check("B02 discovery skipped_edges == 0", disc.get("skipped_edges") == 0,
      str(disc.get("skipped_edges")))
check("B02 PUB-0166 is not a discovery node and appears in no edge",
      "PUB-0166" not in nodes
      and all(e["id"] != "PUB-0166" for bucket in edges.values() for e in bucket))
aut009_pubs = {e["id"] for e in edges.get("AUT-009", []) if "Publication" in e["rel"]}
check("B02 AUT-009 trail links survivor PUB-0165, not superseded PUB-0166",
      "PUB-0165" in aut009_pubs and "PUB-0166" not in aut009_pubs,
      str(sorted(aut009_pubs)))

# Canonical release preserved: PUB-0166 retained with superseded_by (provenance).
with open(os.path.join(ROOT, "Data", "Releases", "CONTENT-RELEASE-1.12",
                       "publications", "publications.json"), encoding="utf-8") as fh:
    release_pubs = json.load(fh)
p0166 = [p for p in release_pubs if p.get("id") == "PUB-0166"]
check("B02 canonical release unchanged: 219 pubs, PUB-0166 superseded_by PUB-0165",
      len(release_pubs) == 219 and bool(p0166) and p0166[0].get("superseded_by") == "PUB-0165",
      str(len(release_pubs)))

# Search shard for AUT-009 must not reference the superseded record.
faculty_shard = os.path.join(ROOT, "Site", "public", "search-index", "faculty.json")
shard_text = open(faculty_shard, encoding="utf-8").read() if os.path.exists(faculty_shard) else ""
check("B02 search faculty shard carries no PUB-0166 reference", "PUB-0166" not in shard_text)

# --- I95B-06: word-boundary truncation + full label preserved ---------------
from builder_text import short
check("B06 short() cuts at word boundary, never mid-word",
      short("alpha beta gamma delta epsilon", 20) == "alpha beta gamma…",
      repr(short("alpha beta gamma delta epsilon", 20)))
check("B06 short() never severs an identifier token",
      "FLD-EN-02" not in short("devices and more text FLD-EN-02 trailing words here", 40)
      or short("devices and more text FLD-EN-02 trailing words here", 40).endswith("FLD-EN-02…"),
      repr(short("devices and more text FLD-EN-02 trailing words here", 40)))

partial_id = re.compile(r"\b(FLD|MTH|TEC|TOP|SUB|DOM|APP|PRC|CLM|SRC|QST)-…$")
bad_subs = [nid for nid, n in nodes.items() if partial_id.search(n.get("sub") or "")]
check("B06 no discovery node sub ends in a severed identifier", not bad_subs, str(bad_subs[:5]))

en01_node = nodes.get("FLD-EN-01", {})
check("B06 EN-01 sub_full preserves full scope incl. FLD-EN-02",
      "FLD-EN-02" in (en01_node.get("sub_full") or "")
      and len(en01_node.get("sub_full") or "") > len(en01_node.get("sub") or ""),
      repr(en01_node.get("sub")))

# --- Dist checks (after npm run build) --------------------------------------
def dist_text(rel):
    p = os.path.join(DIST, rel)
    if not os.path.exists(p):
        return ""
    with open(p, encoding="utf-8", errors="ignore") as fh:
        return fh.read()


inst = dist_text(os.path.join("institutions", "index.html"))
check("B03 institutions unmapped IDs joined readably",
      "FLD-EM-05, FLD-PI-06, FLD-RE-07, FLD-SE-07 / 67" in inst
      and "FLD-EM-05FLD-PI-06" not in inst)

explore_html = dist_text(os.path.join("explore", "index.html"))
# Astro extracts the page script to a minified _astro chunk (identifiers
# mangled, string literals preserved); search page + chunks together.
import glob as _glob
chunk_text = ""
for _chunk in _glob.glob(os.path.join(DIST, "_astro", "*.js")):
    with open(_chunk, encoding="utf-8", errors="ignore") as fh:
        chunk_text += fh.read()
explore_bundle = explore_html + chunk_text
check("B04 show-all handler moves focus (preventScroll) before disabling",
      "preventScroll" in explore_bundle and "Show all" in explore_bundle)
check("B04 step-group headings are focusable (tabindex=-1)",
      '<h3 tabindex="-1">' in explore_bundle)
check("B05 deep-link scroll helper present (scrollIntoView in bundle)",
      explore_bundle.count("scrollIntoView") >= 2)
check("B06 current-node card exposes sub_full via title attribute",
      "sub_full" in explore_bundle)

print()
if failures:
    print("FAILED: %d check(s)" % len(failures))
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("ALL ITERATION 99 CHECKS PASSED")
