"""Create the Phase 3 data-freeze manifest with verified SHA-256 checksums.

Only existing authoritative files are included. Staging artifacts, superseded
drafts and parent-project files are excluded.
Run: python Scripts/build_phase3_freeze_manifest.py
"""
import os, json, glob, hashlib, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""): h.update(ch)
    return h.hexdigest()
def rel(p): return os.path.relpath(p, ROOT).replace("\\", "/")

json_files = [
 "Data/taxonomy/domains.json","Data/taxonomy/fields.json","Data/taxonomy/topics.json",
 "Data/taxonomy/questions.json","Data/taxonomy/version.json",
 "Data/config/vocabularies.json",
 "Data/registry/sources.json","Data/registry/claims.jsonl","Data/registry/relations.jsonl",
 "Data/registry/source_crosswalk.json",
 "Data/faculty/faculty.json","Data/faculty/faculty_field_links.json",
 "Data/faculty/institution_coverage.json","Data/faculty/field_coverage.json",
 "Data/faculty/cross_institution_comparison.json","Data/faculty/mapping_summary.json",
 "Data/publications/publications.json","Data/publications/publication_links.json",
 "Data/trends/trend_signals.json","Data/trends/trend_register.json",
 "Data/derived/run_manifest.json",
 "Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json",
]
md_files = ["Global_Research_Taxonomy/GLOBAL_CHE_TAXONOMY.md"]
md_files += [rel(p) for p in sorted(glob.glob(os.path.join(ROOT,"Global_Research_Taxonomy","fields","FLD-*.md")))]
scripts = [rel(p) for p in sorted(glob.glob(os.path.join(ROOT,"Scripts","*.py")))]

def entry(p):
    full = os.path.join(ROOT, p)
    if not os.path.exists(full): raise SystemExit("Missing authoritative file: " + p)
    obj = json.load(open(full, encoding="utf-8")) if p.endswith(".json") else None
    e = {"path": p, "sha256": sha(full), "bytes": os.path.getsize(full)}
    if isinstance(obj, list): e["records"] = len(obj)
    elif isinstance(obj, dict): e["keys"] = sorted(obj.keys())
    return e

files = [entry(p) for p in json_files]
files += [{"path": p, "sha256": sha(os.path.join(ROOT,p)), "bytes": os.path.getsize(os.path.join(ROOT,p)), "format": "markdown"} for p in md_files]
manifest = {
  "freeze_id": "PHASE3-FREEZE-2026-12-12",
  "frozen_at": datetime.datetime.now().replace(microsecond=0).isoformat(),
  "project": "Chemical Engineering Research Landscape",
  "taxonomy": {"version": "1.0", "domains": 9, "fields": 67, "indicative_subfields": 301, "q2_boundary": "unchanged; FLD-PI-09 reserved and inactive"},
  "vocabulary": {"version": "1.1", "methods": 56, "technologies": 14, "processes": 10, "applications": 9},
  "record_counts": {"sources": 516, "claims": 1000, "claim_source_links": 1093, "topics": 248, "questions": 406,
                    "relations": 585, "field_documents": 67, "faculty": 101, "faculty_field_links": 488,
                    "publications": 219, "publication_links": 234, "trend_signals": 22, "contradiction_issues": 30},
  "validation": {
    "phase1": "Scripts/validate_phase1.py — 0 errors, 0 warnings",
    "phase2": "Scripts/validate_phase2.py — 0 errors, 0 warnings",
    "phase3": "Scripts/validate_phase3.py — 0 errors, 0 warnings, 7 accepted exceptions",
    "script_checksums": [{"path": p, "sha256": sha(os.path.join(ROOT,p))} for p in scripts],
  },
  "files": files,
  "known_exceptions": [
    "4 taxonomy fields remain PARTIAL (FLD-BI-07, FLD-EN-08, FLD-RE-05, FLD-SE-07)",
    "16 claim records intentionally have empty source_ids (evidence-gap/assumption records)",
    "123 of 219 parent publications carry DOI_NOT_AVAILABLE",
    "124 OCCASIONAL and 84 INFERRED faculty-field links remain explicitly labelled",
    "5 fields have no faculty mapping and 3 have OCCASIONAL-only mappings (coverage facts)",
    "trend signals are qualitative; no global quantitative claims are stored",
    "parent profile file paths are stale and preserved verbatim for later re-resolution",
  ],
  "excluded_from_freeze": ["Site/ (not built in Phase 3)","temporary reports and superseded drafts","parent professor project files (read-only)"],
}
p = os.path.join(ROOT, "Data", "PHASE3_DATA_FREEZE_MANIFEST.json")
with open(p, "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2); f.write("\n")
print("freeze files", len(files), "scripts", len(scripts), "id", manifest["freeze_id"])
