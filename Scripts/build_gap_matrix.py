"""Generate the Phase 1.1 diagnosis gap matrix for the 36 PARTIAL fields.

Reads authoritative status from field front matter and curated corrective actions
from RESEARCH_ACTIONS below. Writes Reports/PHASE1_1_GAP_MATRIX.md.
"""
import os, re, glob, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLD = os.path.join(ROOT, "Global_Research_Taxonomy", "fields")
REP = os.path.join(ROOT, "Reports")

ACTIONS = {
"FLD-BI-01": "Retrieve verified kLa / oxygen-uptake / shear-damage data and a recent bioreactor-hydrodynamics review; upgrade method evidence.",
"FLD-BI-02": "Find verified industrial titer, yield or enzyme half-life and a recent enzyme-technology review; name only supported products.",
"FLD-BI-03": "Find purification yield / HCP log-reduction / resin-capacity data; resolve preprint vs journal status of 3D-printed stationary phase.",
"FLD-BI-04": "Find verified strain titer/yield; verify the FBA primer full text; add a recent systems/synthetic-biology review.",
"FLD-BI-05": "Find liposome circulation half-life / encapsulation-efficiency data; verify Higuchi source; add recent nanocarrier review.",
"FLD-BI-06": "Find scaffold pore-size / post-printing viability thresholds and a recent biomaterials or tissue-engineering review.",
"FLD-BI-07": "Find D/z/F0 values for a named product and a nutraceutical formulation/stability review.",
"FLD-EM-02": "Add recent (last 5-10 year) molecular/multiscale simulation developments and documented industrial deployment evidence.",
"FLD-EM-03": "Add recent microfluidics reviews, commercial platform evidence and pore-on-chip/organ-on-chip developments.",
"FLD-EN-02": "Add sourced material-based hydrogen storage chemistry, underground storage and safety-limit evidence.",
"FLD-EN-03": "Resolve photobioreactor subfield with a dedicated recent source.",
"FLD-EN-06": "Add sourced VOC abatement mechanisms/performance and continuous-emission monitoring evidence.",
"FLD-EN-07": "Add sourced electrocoagulation and desalination mechanism/performance evidence.",
"FLD-EN-08": "Resolve the waste-to-energy percentage denominator conflict with a consistent recent dataset.",
"FLD-EN-09": "Add sourced green-solvent performance data and a recent green-chemistry review.",
"FLD-MA-01": "Add a dedicated polymer-blend thermodynamics (Flory-Huggins) source and a recent review.",
"FLD-MA-05": "Add sources for layered double hydroxides and a recent 2D/framework-materials review.",
"FLD-MA-07": "Add dedicated adhesives/inks/detergents and rheology-modifier sources; document TRL/cost limits honestly.",
"FLD-PI-03": "Add TGA-FTIR protocol/results; document asphaltene structural and maturity-parameter disagreements with sources.",
"FLD-PI-08": "Add pulp-and-paper subfield source; resolve Haber-Bosch condition disagreement; stamp dated acid statistics.",
"FLD-PS-01": "Add a dedicated debottlenecking source and a recent process-synthesis review.",
"FLD-PS-02": "Add compartmental-model source and a recent digital-twin review.",
"FLD-PS-03": "Add adaptive/fuzzy control source and a recent process-control review.",
"FLD-PS-05": "Add an independent relief/flare design source beyond vendor documentation.",
"FLD-PS-06": "Add recent process-intensification review and dedicated reverse-flow/reactive-separation evidence.",
"FLD-RE-01": "Verify ideal-reactor mole-balance equations and add an industrial/RTD case study with recent review.",
"FLD-RE-02": "Add fixed/fluidized-bed catalytic reactor design correlations and a recent review.",
"FLD-RE-05": "Add quantitative heat/mass-transfer correlations, pilot data and a recent process-intensification review.",
"FLD-RE-07": "Add synthesis/characterization detail and post-2020 regeneration research.",
"FLD-SE-02": "Add an independent industrial case and quantitative solvent-performance data with recent review.",
"FLD-SE-04": "Add recent MOF adsorption review and plant-scale cycle-life/cost evidence or record explicit gap.",
"FLD-SE-06": "Add precipitation, washing and mother-liquor design rules and a recent crystallization review.",
"FLD-SE-07": "Add a post-2014 source, named industrial case and cross-flow filtration data.",
"FLD-SE-08": "Add static-mixer and powder-mixing performance data and a recent mixing review.",
"FLD-SE-09": "Add NGL/helium/hydrogen separation data, commercial ASU context and a recent cryogenics review.",
"FLD-TF-05": "Retrieve recent (last 5-10 year) primary/review sources for suspensions, gels and emulsions.",
}

def folded(fm, key):
    m = re.search(r"^%s:\s*>[-\+]?\s*\n((?:[ \t]+.*\n?)+)" % key, fm, re.M)
    if m:
        return " ".join(m.group(1).split())
    m = re.search(r"^%s:\s*(.*)$" % key, fm, re.M)
    return m.group(1).strip().strip("\"'") if m else ""

rows = []
for path in sorted(glob.glob(os.path.join(FLD, "FLD-*.md"))):
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^---\s*\n(.*?)\n---", text, re.S)
    fm = m.group(1)
    st = re.search(r"^status:\s*(\S+)", fm, re.M).group(1)
    if st != "PARTIAL":
        continue
    fid = os.path.basename(path)[:-3]
    title = re.search(r"^title:\s*(.*)$", fm, re.M).group(1).strip()
    note = folded(fm, "coverage_notes")
    weak = note[:230] + ("..." if len(note) > 230 else "")
    limit = "See coverage note and NO_CITABLE_DATA_FOUND records in document"
    rows.append((fid, title, st, weak, limit, ACTIONS.get(fid, "Targeted evidence deepening"), "TO BE DETERMINED"))

lines = [
 "# Phase 1.1 Diagnosis Gap Matrix", "",
 "**Generated:** %s  **Source of truth:** field-document front matter" % datetime.date.today().isoformat(),
 "",
 "The 36 fields below are the authoritative PARTIAL set. 'Missing or weak content' is derived from each document's coverage note; 'Required corrective action' is the assigned deepening task. Final statuses are filled after work is executed.",
 "",
 "| Field ID | Field name | Existing status | Missing or weak content | Evidence limitations | Required corrective action | Final status |",
 "|---|---|---|---|---|---|---|",
]
for r in rows:
    lines.append("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |")
lines += ["", "**Count:** %d PARTIAL fields." % len(rows), ""]
open(os.path.join(REP, "PHASE1_1_GAP_MATRIX.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("wrote gap matrix with", len(rows), "fields")
