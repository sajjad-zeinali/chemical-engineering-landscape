"""Phase 3 coverage reconciliation (Phase 2 discrepancy).

Recomputes faculty coverage from canonical faculty.json / faculty_field_links.json
with explicit, consistent definitions and rewrites the derived summary datasets.
Underlying mapping records are NOT changed.
Run: python Scripts/reconcile_phase3_coverage.py
"""
import json, os, collections, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAC = os.path.join(ROOT, "Data", "faculty")
TAX = os.path.join(ROOT, "Data", "taxonomy")

fields = json.load(open(os.path.join(TAX, "fields.json"), encoding="utf-8"))
links = json.load(open(os.path.join(FAC, "faculty_field_links.json"), encoding="utf-8"))
names = {f["id"]: f["name"] for f in fields}
allids = set(names)

by_tier = collections.defaultdict(set)
for l in links:
    by_tier[l["tier"]].add(l["field_id"])
anytier = set().union(*by_tier.values()) if by_tier else set()
primary = by_tier["PRIMARY"]
secondary = by_tier["SECONDARY"]
occasional = by_tier["OCCASIONAL"]
no_primary = anytier - primary

summary = {
    "generated": datetime.date.today().isoformat(),
    "definitions": {
        "valid_mapping": "any faculty_field_links record with tier PRIMARY, SECONDARY or OCCASIONAL",
        "primary_mapping": "tier PRIMARY (publication-backed and coherent)",
        "secondary_only": "has SECONDARY but no PRIMARY link",
        "occasional_only": "has OCCASIONAL but no PRIMARY or SECONDARY link",
        "no_mapping": "no link of any tier",
        "institution_coverage": "field has >=1 valid link at that institution; overlap counts use the same tier basis for all institutions",
    },
    "total_taxonomy_fields": len(allids),
    "fields_with_any_valid_mapping": len(anytier),
    "fields_with_primary_mapping": len(primary),
    "fields_without_primary": len(no_primary),
    "fields_with_secondary_but_no_primary": len(secondary - primary),
    "fields_secondary_only": len(secondary - primary - occasional),
    "fields_secondary_and_occasional_no_primary": len((secondary & occasional) - primary),
    "fields_occasional_only": len(occasional - primary - secondary),
    "fields_with_no_valid_mapping": len(allids - anytier),
    "no_mapping_ids": sorted(allids - anytier),
    "occasional_only_ids": sorted(occasional - primary - secondary),
    "secondary_only_ids": sorted(secondary - primary - occasional),
    "links_by_tier": {k: len(v) for k, v in by_tier.items()},
    "note": "counts derive from links (not from per-professor arrays); OCCASIONAL links are valid but weak, so 'represented' and 'no mapping' are distinct concepts.",
}
with open(os.path.join(FAC, "mapping_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2); f.write("\n")

def coverage(tiers):
    d = collections.defaultdict(lambda: collections.defaultdict(set))
    for l in links:
        if l["tier"] in tiers:
            d[l["field_id"]][l["faculty_id"]].add(l["tier"])
    return d

def overlap(d):
    us = ("UT", "SUT", "AUT")
    by_u = {u: {fid for fid, facs in d.items() if any(str(fid) and ff.startswith(u + "-") for ff in facs)} for u in us}
    allf = set().union(*by_u.values())
    tri = sorted(f for f in allf if all(f in by_u[u] for u in us))
    duo = sorted(f for f in allf if sum(f in by_u[u] for u in us) == 2)
    one = sorted(f for f in allf if sum(f in by_u[u] for u in us) == 1)
    return by_u, tri, duo, one

out = {}
for label, tiers in [("any_valid_tier", {"PRIMARY","SECONDARY","OCCASIONAL"}),
                     ("primary_and_secondary_only", {"PRIMARY","SECONDARY"})]:
    d = coverage(tiers)
    by_u, tri, duo, one = overlap(d)
    represented = set().union(*by_u.values()) if by_u else set()
    out[label] = {
        "basis": "field has >=1 link of tier " + "+".join(sorted(tiers)),
        "represented_fields": len(represented),
        "unrepresented_fields": len(allids - represented),
        "all_three": [{"id": x, "name": names[x]} for x in tri],
        "two_institutions": [{"id": x, "name": names[x]} for x in duo],
        "one_institution": [{"id": x, "name": names[x]} for x in one],
        "unrepresented": [{"id": x, "name": names[x]} for x in sorted(allids - represented)],
        "by_institution": {u: {"fields": len(by_u[u]), "field_ids": sorted(by_u[u])} for u in ("UT","SUT","AUT")},
    }
out["reconciliation_note"] = (
    "The Phase 2 report's '63 represented' used all tiers; its '7 unrepresented' and "
    "24/25/11 overlap used PRIMARY+SECONDARY only. Both are correct on their own bases but "
    "were presented without definitions. Canonical basis for 'represented' is any valid tier: "
    "63 represented / 4 unrepresented. The primary+secondary view is retained as a stricter view: "
    "60 represented / 7 unrepresented, where 3 of those 7 have OCCASIONAL-only mappings.")
with open(os.path.join(FAC, "cross_institution_comparison.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2); f.write("\n")
print(json.dumps({k: summary[k] for k in ["total_taxonomy_fields","fields_with_any_valid_mapping",
      "fields_with_primary_mapping","fields_without_primary","fields_secondary_only",
      "fields_occasional_only","fields_with_no_valid_mapping"]}, indent=1))
for k in out:
    if isinstance(out[k], dict) and "represented_fields" in out[k]:
        print(k, out[k]["represented_fields"], "unrepresented", out[k]["unrepresented_fields"],
              "tri/duo/one", len(out[k]["all_three"]), len(out[k]["two_institutions"]), len(out[k]["one_institution"]))
