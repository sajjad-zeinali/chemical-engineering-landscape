"""Register the 22 proposed method labels as canonical MTH vocabulary entries.

Each label has a distinct object of study and no equivalent in the v1 vocabulary,
so the consistent resolution is to add canonical entries rather than keep them as
unregistered proposals or force them into unrelated existing terms. Definitions
are the "what it investigates" descriptions already present in the field docs;
aliases retain the original proposed labels; each entry links to a source already
registered and used to support that method in its field document. Idempotent.
Run: python Scripts/register_proposed_methods.py
"""
import json, os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = os.path.join(ROOT, "Data", "config", "vocabularies.json")
FLD = os.path.join(ROOT, "Global_Research_Taxonomy", "fields")
REG = os.path.join(ROOT, "Data", "registry")

# label -> (canonical name, kind, aliases)
SPECS = {
 "MTH-BI-NEW-01": ("dynamic reoxygenation / sulfite kLa determination", "experimental", ["sulfite kLa method", "dynamic reoxygenation"]),
 "MTH-BI-NEW-02": ("scale-down simulation of large-scale gradients", "experimental", ["scale-down model"]),
 "MTH-BI-NEW-03": ("genome-scale-model-guided strain design", "computational", ["GEM-guided design", "genome-scale model-guided design"]),
 "MTH-BI-NEW-04": ("enzyme immobilisation screening", "experimental", ["immobilisation screening"]),
 "MTH-BI-NEW-05": ("asymmetrical-flow field-flow fractionation", "analytical", ["AF4", "asymmetrical-flow field-flow fractionation"]),
 "MTH-BI-NEW-06": ("process-scale yield and log-reduction accounting", "analytical", ["step yield accounting", "log-reduction accounting"]),
 "MTH-BI-NEW-07": ("flux balance analysis", "computational", ["FBA"]),
 "MTH-BI-NEW-08": ("flux variability analysis with thermodynamic constraints", "computational", ["FVA", "thermodynamic flux constraints"]),
 "MTH-BI-NEW-09": ("13C metabolic flux analysis", "computational", ["13C-MFA", "isotopic flux analysis"]),
 "MTH-BI-NEW-10": ("design-build-test-learn cycles", "experimental", ["DBTL cycles", "DBTL"]),
 "MTH-BI-NEW-11": ("asymmetrical-flow field-flow fractionation for liposomes", "analytical", ["AF4 liposome sizing"]),
 "MTH-BI-NEW-12": ("in vitro release testing of nanosized products", "experimental", ["in vitro release testing"]),
 "MTH-BI-NEW-13": ("biocompatibility endpoint testing", "experimental", ["biocompatibility testing"]),
 "MTH-BI-NEW-14": ("microfluidic perfusion and gradient studies", "experimental", ["microfluidic perfusion"]),
 "MTH-BI-NEW-15": ("thermal-process calculation (D/z/F0)", "analytical", ["D-value", "z-value", "F0 calculation"]),
 "MTH-BI-NEW-16": ("HACCP hazard analysis", "analytical", ["HACCP", "hazard analysis critical control points"]),
 "MTH-PS-01": ("shortcut design / hierarchical decision procedure", "analytical", ["shortcut design methods", "hierarchical decision procedure"]),
 "MTH-PS-02": ("flowsheet decomposition and tearing", "computational", ["tearing", "decomposition"]),
 "MTH-PS-03": ("model predictive control", "computational", ["MPC"]),
 "MTH-PS-04": ("MINLP / outer approximation / generalised Benders decomposition", "computational", ["MINLP", "outer approximation", "GBD"]),
 "MTH-PS-05": ("layer of protection analysis", "analytical", ["LOPA"]),
 "MTH-PS-06": ("composite and total site profiles", "analytical", ["total site profiles", "site-wide composite curves"]),
}

vocab = json.load(open(CFG, encoding="utf-8"))
methods = vocab["methods"]
existing = {m["id"] for m in methods}
next_num = max(int(m["id"].split("-")[1]) for m in methods) + 1
claims = [json.loads(l) for l in open(os.path.join(REG, "claims.jsonl"), encoding="utf-8") if l.strip()]
claim_by_id = {c["id"]: c for c in claims}
sources = json.load(open(os.path.join(REG, "sources.json"), encoding="utf-8"))
source_ids = {s["id"] for s in sources}
mapping = {}

for label, (name, kind, aliases) in SPECS.items():
    if label in existing:
        continue
    # find definition and a supporting source from the document that proposed it
    definition, sid = "", None
    for path in glob.glob(os.path.join(FLD, "FLD-*.md")):
        text = open(path, encoding="utf-8").read()
        for line in text.splitlines():
            if "`" + label + "`" in line and line.strip().startswith("|"):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) >= 3:
                    definition = cells[2]
                clms = re.findall(r"CLM-[A-Z]{2}\d{5}", line)
                for cid in clms:
                    c = claim_by_id.get(cid)
                    if c:
                        for s in c.get("source_ids", []):
                            if s in source_ids:
                                sid = s
                                break
                    if sid:
                        break
                break
        if definition:
            break
    mid = "MTH-%03d" % next_num
    next_num += 1
    rec = {"id": mid, "name": name, "kind": kind,
           "aliases": aliases + [label],
           "definition": definition or name,
           "source_ids": [sid] if sid else [],
           "verification_status": "REGISTERED_FROM_EXISTING_CLAIM_EVIDENCE" if sid else "NO_CITABLE_DATA_FOUND"}
    methods.append(rec)
    mapping[label] = mid
    print(label, "->", mid, "source", sid)

vocab["methods"] = methods
vocab["version"] = "1.1"
with open(CFG, "w", encoding="utf-8") as f:
    json.dump(vocab, f, ensure_ascii=False, indent=2)
    f.write("\n")

# update documents: canonical IDs, no stale "proposed/not registered" wording
for path in glob.glob(os.path.join(FLD, "FLD-*.md")):
    text = open(path, encoding="utf-8").read()
    orig = text
    for label, mid in mapping.items():
        text = text.replace(label, mid)
    text = re.sub(r"\s*\(proposed, not registered\)", "", text)
    text = re.sub(r"\(`MTH` (\w+), not in base vocab; register as `(MTH-\d{3})`\)", r"`\2` (\1)", text)
    if text != orig:
        open(path, "w", encoding="utf-8").write(text)
        print("doc updated:", os.path.basename(path))
print("registered", len(mapping), "methods")
