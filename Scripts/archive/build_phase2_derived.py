"""Phase 2 read-only extraction of the parent professor project into Data/derived/.

Only writes inside this project. Inputs are opened read-only. Verifies the
authoritative entity counts from FACULTY_DATA_INTEGRATION_PLAN.md and records a
checksum manifest so parent modification can be detected.
Run: python Scripts/build_phase2_derived.py
"""
import openpyxl, json, os, hashlib, datetime, collections, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARENT = r"<parent-project>"
MASTER = os.path.join(PARENT, "Faculty_Master_Database.xlsx")
META = os.path.join(PARENT, "professor_profiles", "Professor_Profile_Metadata.xlsx")
SRCREG = os.path.join(PARENT, "professor_profiles", "sources", "Professor_Profile_Source_Register.xlsx")
OUT = os.path.join(ROOT, "Data", "derived")
os.makedirs(OUT, exist_ok=True)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def rows(path, sheet):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[sheet]
    it = ws.iter_rows(values_only=True)
    hdr = [str(x).strip() if x is not None else "" for x in next(it)]
    out = []
    for r in it:
        if not any(x is not None and str(x).strip() for x in r):
            continue
        out.append({hdr[i]: ("" if v is None else v) for i, v in enumerate(r) if i < len(hdr)})
    wb.close()
    return out

def S(v):
    return "" if v is None else str(v).strip()

manifest = {"generated": datetime.date.today().isoformat(), "inputs": [], "outputs": [], "counts": {}, "reconciliation": {}}

# ---- Faculty identity: authoritative Faculty Overview ----
overview = rows(MASTER, "Faculty Overview")
faculty = {}
for r in overview:
    fid = S(r.get("Faculty ID"))
    if not re.fullmatch(r"(UT|SUT|AUT|W-AUT)-\d{3}", fid):
        continue
    faculty[fid] = {
        "id": fid,
        "university": S(r.get("University")),
        "name": S(r.get("Faculty Name")),
        "rank": S(r.get("Academic Rank")),
        "department": S(r.get("Department")),
        "status": S(r.get("Faculty Status")),
        "profile_url": S(r.get("Official Profile URL")),
        "scholar_url": S(r.get("Google Scholar URL")),
        "orcid": S(r.get("ORCID")),
        "scopus_id": S(r.get("Scopus Author ID")),
        "main_research_areas_source": S(r.get("Main Research Areas")),
        "research_keywords_source": S(r.get("Research Keywords")),
        "research_group_source": S(r.get("Research Group")),
        "laboratory_source": S(r.get("Laboratory")),
        "evidence_coverage_source": S(r.get("Evidence Coverage")),
        "data_limitations_source": S(r.get("Data Limitations")),
        "profile_file_reference": S(r.get("Profile File Reference")),
    }
manifest["counts"]["faculty_unique"] = len(faculty)
manifest["counts"]["faculty_by_university"] = dict(collections.Counter(f["university"] for f in faculty.values()))

# ---- Research profiles: evidence dimension text, keyed by Faculty ID ----
profiles = {}
for r in rows(MASTER, "Research Profiles"):
    fid = S(r.get("Faculty ID"))
    if fid in faculty:
        profiles[fid] = {k: S(v) for k, v in r.items() if k != "Faculty ID"}
manifest["counts"]["research_profiles"] = len(profiles)

# ---- Publications and links ----
pubs = {}
for r in rows(MASTER, "Publications"):
    pid = S(r.get("Publication Record ID"))
    if not pid.startswith("PUB-"):
        continue
    pubs[pid] = {
        "id": pid, "faculty_id": S(r.get("Faculty ID")), "title": S(r.get("Publication Title")),
        "year": S(r.get("Publication Year")), "journal": S(r.get("Journal")),
        "doi": S(r.get("DOI")) or "DOI_NOT_AVAILABLE",
        "authors": S(r.get("Authors")), "type": S(r.get("Publication Type")),
        "research_topic_source": S(r.get("Research Topic")),
        "publication_status": S(r.get("Publication Status")),
        "source_ids_parent": [x.strip() for x in S(r.get("Source ID")).split(",") if x.strip()],
        "notes_source": S(r.get("Additional Notes")),
    }
manifest["counts"]["publications_unique"] = len(pubs)

links = []
for r in rows(MASTER, "Publication Links"):
    pid, fid = S(r.get("Publication Record ID")), S(r.get("Faculty ID"))
    if pid in pubs and (fid in faculty or not fid):
        links.append({"publication_id": pid, "faculty_id": fid,
                      "association_type": S(r.get("Association Type")),
                      "title": S(r.get("Publication Title"))})
manifest["counts"]["publication_links"] = len(links)
manifest["counts"]["link_types"] = dict(collections.Counter(l["association_type"] for l in links))

# ---- Evidence & Sources: claim-to-source rows, dedupe sources by parent Source ID ----
evidence, ev_sources = [], {}
for r in rows(MASTER, "Evidence & Sources"):
    sid = S(r.get("Source ID"))
    rec = {
        "source_id_parent": sid, "faculty_id": S(r.get("Faculty ID")),
        "dimension": S(r.get("Evaluation Dimension")),
        "claim_source_text": S(r.get("Claim or Evidence Description")),
        "evidence_class_source": S(r.get("Evidence Classification")),
        "source_type_parent": S(r.get("Source Type")),
        "source_title": S(r.get("Source Title")), "url": S(r.get("URL")),
        "publication_date": S(r.get("Publication Date")), "access_date": S(r.get("Access Date")),
        "verification_notes": S(r.get("Verification Notes")),
    }
    evidence.append(rec)
    if sid and sid not in ev_sources:
        ev_sources[sid] = {"id_parent": sid, "title": rec["source_title"], "url": rec["url"],
                           "type_parent": rec["source_type_parent"], "access_date": rec["access_date"],
                           "verification_notes": rec["verification_notes"]}
manifest["counts"]["evidence_rows"] = len(evidence)
manifest["counts"]["distinct_evidence_sources"] = len(ev_sources)
manifest["counts"]["university_level_evidence_rows"] = sum(1 for e in evidence if not e["faculty_id"])

# ---- Profile metadata: 104 rows -> 101 Faculty IDs, production row canonical ----
meta_rows = rows(META, "Pilot Profiles")
meta_by_fid = collections.defaultdict(list)
for r in meta_rows:
    fid = S(r.get("Faculty ID"))
    if fid in faculty:
        paths = S(r.get("Profile File Paths"))
        production = bool(re.search(r"professor_profiles[\\/](UT|SUT|AUT)[\\/]", paths, re.I))
        meta_by_fid[fid].append({"row": r, "paths": paths, "production": production})
meta = {}
dups = []
for fid, candidates in meta_by_fid.items():
    chosen = next((c for c in candidates if c["production"]), candidates[0])
    r = chosen["row"]
    meta[fid] = {
        "faculty_id": fid,
        "core_areas_source": S(r.get("Core Areas")),
        "method_tags_source": S(r.get("Method Tags")),
        "application_tags_source": S(r.get("Application Tags")),
        "recent_publication_ids": [x.strip() for x in S(r.get("Recent Publication IDs")).split(",") if x.strip()],
        "representative_publication_ids": [x.strip() for x in S(r.get("Representative Publication IDs")).split(",") if x.strip()],
        "reused_source_ids": [x.strip() for x in S(r.get("Reused Source IDs")).split(",") if x.strip()],
        "new_source_ids": [x.strip() for x in S(r.get("New Source IDs")).split(",") if x.strip()],
        "evidence_limitations": S(r.get("Evidence and Limitation Notes")),
        "profile_paths_source": chosen["paths"], "production_row": chosen["production"],
        "superseded_rows": [c["paths"] for c in candidates if c is not chosen],
        "scholar_identity_status": S(r.get("Scholar Identity Status")),
    }
    if len(candidates) > 1:
        dups.append(fid)
manifest["counts"]["metadata_rows"] = len(meta_rows)
manifest["counts"]["metadata_unique_faculty"] = len(meta)
manifest["counts"]["metadata_duplicate_faculty_resolved"] = sorted(dups)

# ---- Profile source register ----
psr = {}
for r in rows(SRCREG, "Source Register"):
    sid = S(r.get("Source ID"))
    if sid.startswith("PP-SRC-"):
        psr[sid] = {"id_parent": sid, "professor_id": S(r.get("Professor ID")),
                    "claim_supported": S(r.get("Claim / profile field supported")),
                    "title": S(r.get("Source title")), "url": S(r.get("URL")),
                    "type_parent": S(r.get("Source type")), "access_date": S(r.get("Access date")),
                    "verification_status": S(r.get("Verification status")),
                    "notes": S(r.get("Notes and limitations")), "disposition": S(r.get("Disposition"))}
manifest["counts"]["profile_source_register"] = len(psr)

# reconciliation against the authoritative entity counts
rec = {
    "faculty_101": manifest["counts"]["faculty_unique"] == 101,
    "publications_219": manifest["counts"]["publications_unique"] == 219,
    "links_234": manifest["counts"]["publication_links"] == 234,
    "evidence_1060": manifest["counts"]["evidence_rows"] == 1060,
    "evidence_sources_176": manifest["counts"]["distinct_evidence_sources"] == 176,
    "metadata_104_rows_101_faculty": manifest["counts"]["metadata_rows"] == 104 and manifest["counts"]["metadata_unique_faculty"] == 101,
    "profile_sources_218": manifest["counts"]["profile_source_register"] == 218,
}
manifest["reconciliation"] = rec

outputs = {
    "faculty_identity.json": list(faculty.values()),
    "research_profiles.json": profiles,
    "publications.json": list(pubs.values()),
    "publication_links.json": links,
    "evidence_links.json": evidence,
    "evidence_sources_parent.json": list(ev_sources.values()),
    "profile_metadata.json": list(meta.values()),
    "profile_source_register.json": list(psr.values()),
}
for name, obj in outputs.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")
    manifest["outputs"].append(name)
for p in (MASTER, META, SRCREG):
    manifest["inputs"].append({"path": p, "sha256": sha256(p)})
with open(os.path.join(OUT, "run_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps(manifest["counts"], indent=1))
print("reconciliation:", rec)
if not all(rec.values()):
    raise SystemExit("RECONCILIATION FAILED — inspect before mapping")
