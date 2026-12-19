"""Phase 3 integrated validation across Phase 1, 1.1 and 2 datasets.

Run: python Scripts/validate_phase3.py
Writes Reports/PHASE3_VALIDATION_REPORT.md. Read-only except the report.
"""
import json, os, re, glob, collections, datetime, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "Data")
FAC = os.path.join(D, "faculty")
REG = os.path.join(D, "registry")
TAX = os.path.join(D, "taxonomy")
REP = os.path.join(ROOT, "Reports")
FLD = os.path.join(ROOT, "Global_Research_Taxonomy", "fields")

def loadj(p, d=None):
    try: return json.load(open(p, encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError): return d if d is not None else []

def loadl(p):
    if not os.path.exists(p): return []
    out=[]
    for line in open(p, encoding="utf-8"):
        if line.strip():
            try: out.append(json.loads(line))
            except json.JSONDecodeError: out.append({"id": "BAD_JSON"})
    return out

domains=loadj(os.path.join(TAX,"domains.json")); fields=loadj(os.path.join(TAX,"fields.json"))
vocab=loadj(os.path.join(D,"config","vocabularies.json"),{})
sources=loadj(os.path.join(REG,"sources.json")); claims=loadl(os.path.join(REG,"claims.jsonl"))
relations=loadl(os.path.join(REG,"relations.jsonl")); topics=loadj(os.path.join(TAX,"topics.json")); questions=loadj(os.path.join(TAX,"questions.json"))
faculty=loadj(os.path.join(FAC,"faculty.json")); links=loadj(os.path.join(FAC,"faculty_field_links.json"))
summary=loadj(os.path.join(FAC,"mapping_summary.json")); cross=loadj(os.path.join(FAC,"cross_institution_comparison.json"))
pubs=loadj(os.path.join(D,"publications","publications.json")); plinks=loadj(os.path.join(D,"publications","publication_links.json"))
trends=loadj(os.path.join(D,"trends","trend_signals.json")); srccross=loadj(os.path.join(REG,"source_crosswalk.json"),{})
reg=loadj(os.path.join(REP,"CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json"))
freeze=loadj(os.path.join(D,"PHASE3_DATA_FREEZE_MANIFEST.json"))
derived=loadj(os.path.join(D,"derived","run_manifest.json"),{})

errors=[]; warnings=[]; exceptions=[]
fieldids={f["id"] for f in fields}; domids={d["id"] for d in domains}
srcids={s["id"] for s in sources}; clmids={c["id"] for c in claims}
facids={f["id"] for f in faculty}; pubids={p["id"] for p in pubs}
psrc=set(srccross.get("parent_evidence_sources",{}).values())|set(srccross.get("parent_profile_sources",{}).values())
methodids={m["id"] for m in vocab.get("methods",[]) if isinstance(m,dict)}
techids={m["id"] for m in vocab.get("technologies",[]) if isinstance(m,dict)}
procids={m["id"] for m in vocab.get("processes",[]) if isinstance(m,dict)}
appids={m["id"] for m in vocab.get("applications",[]) if isinstance(m,dict)}
topicids={t["id"] for t in topics}; qids={q["id"] for q in questions}
subids={s["id"] for f in fields for s in f.get("indicative_subfields",[])}
alias_ids=set()
for s in sources:
    for a in s.get("aliases",[]): alias_ids.add(a)
known=fieldids|domids|srcids|clmids|facids|pubids|psrc|methodids|techids|procids|appids|topicids|qids|subids|alias_ids

# --- taxonomy & Phase 1 integrity ---
if len(fields)!=67 or len(domains)!=9: errors.append("Taxonomy counts %d/%d != 67/9"%(len(fields),len(domains)))
for f in fields:
    if f.get("domain_id") not in domids: errors.append("Field %s invalid domain"%f["id"])
for c in claims:
    for s in c.get("source_ids",[]):
        if s not in srcids: errors.append("Claim %s dangling source %s"%(c.get("id"),s))
    t=c.get("target_id")
    if t and t not in known and not re.match(r"^(SUB)-", str(t)): warnings.append("Claim target not registered: %s"%t)
    if not c.get("source_ids") and c.get("claim_type") in ("VERIFIED_FACT","QUANTITATIVE_EXTRACTED"):
        errors.append("Source-less factual claim %s"%c.get("id"))
for s in sources:
    if not s.get("url") or not s.get("tier") or not s.get("access_date"):
        warnings.append("Source %s incomplete metadata"%s.get("id"))
for r in relations:
    for k in ("from_id","to_id"):
        if r.get(k) not in known: warnings.append("Relation endpoint unregistered: %s"%r.get(k))
for q in questions:
    if q.get("topic_id") and q["topic_id"] not in topicids: warnings.append("Question %s dangling topic"%q.get("id"))

# --- field documents cross-phase markers ---
status_counts=collections.Counter()
for p in glob.glob(os.path.join(FLD,"FLD-*.md")):
    fid=os.path.basename(p)[:-3]; t=open(p,encoding="utf-8").read()
    m=re.search(r"^---\s*\n(.*?)\n---",t,re.S)
    if not m: errors.append("%s no front matter"%fid); continue
    st=re.search(r"^status:\s*(\S+)",m.group(1),re.M)
    status_counts[st.group(1) if st else "MISSING"]+=1
    body=t[m.end():]
    for marker in set(re.findall(r"\[CLM-([A-Z]{2}\d{5})\]",body)):
        if "CLM-"+marker not in clmids: errors.append("%s unresolved claim %s"%(fid,marker))
    for marker in set(re.findall(r"SRC-[A-Z]{2}\d{4}",body)):
        if marker not in srcids: errors.append("%s unresolved source %s"%(fid,marker))

# --- Phase 2 cross-phase references ---
for l in links:
    if l.get("faculty_id") not in facids: errors.append("Link bad faculty %s"%l.get("faculty_id"))
    if l.get("field_id") not in fieldids: errors.append("Link bad field %s"%l.get("field_id"))
    for e in l.get("evidence",[]):
        if e.startswith("PUB:") and e[4:] not in pubids: errors.append("Link bad pub %s"%e)
    for s in l.get("source_ids",[]):
        if s not in psrc: warnings.append("Link source not in crosswalk: %s"%s)
for l in plinks:
    if l.get("Publication Record ID","") not in pubids and l.get("publication_id","") not in pubids:
        warnings.append("Publication link has unknown publication")
for f in faculty:
    for k in ("methods","technologies","applications"):
        allowed={"methods":methodids,"technologies":techids,"applications":appids}[k]
        for x in f.get(k,[]):
            if x not in allowed: warnings.append("%s bad %s id %s"%(f["id"],k,x))
for t in trends:
    for x in t.get("field_ids",[]):
        if x not in fieldids: errors.append("Trend %s bad field %s"%(t["id"],x))
    if t.get("domain_id") not in domids: errors.append("Trend %s bad domain"%t["id"])
    for s in t.get("source_ids",[]):
        if s not in srcids: errors.append("Trend %s bad source %s"%(t["id"],s))

# --- duplicate IDs / DOIs ---
for label,arr in [("sources",sources),("claims",claims),("faculty",faculty),("pubs",pubs),
                  ("topics",topics),("questions",questions)]:
    c=collections.Counter(str(x.get("id")) for x in arr if x.get("id"))
    for k,v in c.items():
        if v>1: errors.append("Duplicate %s id %s"%(label,k))
c=collections.Counter(str(s.get("doi","")).strip().lower() for s in sources
                      if s.get("doi") not in (None,"","DOI_NOT_AVAILABLE"))
for k,v in c.items():
    if v>1: errors.append("Duplicate DOI %s"%k)

# --- coverage arithmetic (reconciled) ---
by=collections.defaultdict(set)
for l in links: by[l["tier"]].add(l["field_id"])
anytier=set().union(*by.values()) if by else set()
expected={"total_taxonomy_fields":len(fieldids),"fields_with_any_valid_mapping":len(anytier),
          "fields_with_primary_mapping":len(by["PRIMARY"]),"fields_without_primary":len(anytier-by["PRIMARY"]),
          "fields_with_secondary_but_no_primary":len(by["SECONDARY"]-by["PRIMARY"]),
          "fields_occasional_only":len(by["OCCASIONAL"]-by["PRIMARY"]-by["SECONDARY"]),
          "fields_with_no_valid_mapping":len(fieldids-anytier)}
for k,v in expected.items():
    if summary.get(k)!=v: errors.append("Summary %s=%s but recomputed %s"%(k,summary.get(k),v))
for key in ("any_valid_tier","primary_and_secondary_only"):
    v=cross.get(key,{})
    if not v: errors.append("Missing coverage view %s"%key); continue
    if v.get("represented_fields")+v.get("unrepresented_fields")!=len(fieldids):
        errors.append("Coverage view %s does not sum to 67"%key)
    if len(v.get("all_three",[]))+len(v.get("two_institutions",[]))+len(v.get("one_institution",[]))!=v.get("represented_fields"):
        errors.append("Coverage overlap view %s inconsistent"%key)
if status_counts.get("COMPLETE",0)+status_counts.get("PARTIAL",0)!=67:
    errors.append("Field status counts do not sum to 67: %s"%dict(status_counts))

# --- contradiction register ---
ids=[r.get("id") for r in reg]
if len(ids)!=len(set(ids)): errors.append("Duplicate contradiction IDs")
for r in reg:
    for s in r.get("source_ids",[]):
        if s not in srcids and s not in alias_ids and not re.match(r"^CLM-",s):
            warnings.append("Register %s bad source %s"%(r["id"],s))

# --- parent checksums unchanged ---
for inp in derived.get("inputs",[]):
    if os.path.exists(inp["path"]):
        h=hashlib.sha256()
        with open(inp["path"],"rb") as f:
            for ch in iter(lambda:f.read(1<<20),b""): h.update(ch)
        if h.hexdigest()!=inp["sha256"]: errors.append("Parent modified: %s"%inp["path"])

# --- freeze manifest (if present) ---
# Iteration 62 governance (I81): a frozen-report entry covered by a valid
# hash-refreshed amendment in Scripts/freeze_amendments.json (same rule as
# verify_freeze_checksums.py: latest amendment, category match, recorded
# current_sha256 must equal the file's actual hash) is not an error.
# Canonical-data entries are never excused; any other mismatch errors.
_amd={}
try:
    for _a in json.load(open(os.path.join(ROOT,"Scripts","freeze_amendments.json"),encoding="utf-8")).get("amendments",[]):
        _amd[_a.get("path","")]=_a
except Exception:
    _amd={}
if freeze:
    for f in freeze.get("files",[]):
        p=f.get("path")
        if not p or not os.path.exists(p): errors.append("Freeze manifest missing file %s"%p); continue
        h=hashlib.sha256()
        with open(p,"rb") as fh:
            for ch in iter(lambda:fh.read(1<<20),b""): h.update(ch)
        _actual=h.hexdigest()
        if _actual==f.get("sha256"): continue
        _a=_amd.get(p)
        _cat="frozen-report" if p.startswith("Reports/") else "canonical-data"
        if (_cat=="frozen-report" and _a and _a.get("category")=="frozen-report"
                and _a.get("action")=="hash-refreshed" and _a.get("current_sha256")==_actual):
            continue
        errors.append("Freeze checksum mismatch %s"%p)

exceptions=["16 source-less evidence-gap claims (ISS-0011)","4 PARTIAL fields (ISS-0012)",
            "OCCASIONAL/INFERRED faculty links (ISS-0019)","DOI_NOT_AVAILABLE records (ISS-0021)",
            "INDUSTRY_CLAIMED vendor claims (ISS-0022)","qualitative-only trend signals (ISS-0024)",
            "stale parent profile paths (ISS-0025)"]
L=["# Phase 3 Integrated Validation Report","",
   "**Generated:** %s"%datetime.date.today().isoformat(),"",
   "## Counts","","- Domains %d, fields %d, status %s"%(len(domains),len(fields),dict(status_counts)),
   "- Sources %d, claims %d, topics %d, questions %d, relations %d"%(len(sources),len(claims),len(topics),len(questions),len(relations)),
   "- Faculty %d, field links %d, publications %d, pub links %d"%(len(faculty),len(links),len(pubs),len(plinks)),
   "- Trend signals %d, contradiction/gap records %d"%(len(trends),len(reg)),"",
   "## Errors (%d)"%len(errors),""]
L+=["- "+e for e in errors[:200]] or ["- None"]
L+=["","## Warnings (%d)"%len(warnings),""]
L+=["- "+w for w in warnings[:200]] or ["- None"]
L+=["","## Accepted exceptions (%d)"%len(exceptions),""]
L+=["- "+e for e in exceptions]
L+=["","## Verdict","","PASS — integrated data structurally validated" if not errors else "FAIL — resolve errors before freeze","",
    "Structural validation does not prove scientific completeness; see the contradiction register and completion report.",""]
open(os.path.join(REP,"PHASE3_VALIDATION_REPORT.md"),"w",encoding="utf-8").write("\n".join(L))
print("errors",len(errors),"warnings",len(warnings),"exceptions",len(exceptions))
for e in errors[:20]: print(" ERR",e)
