"""Build the qualitative global research-trend dataset for Phase 2.

All claims are evidence-anchored to Phase 1 sources. No publication counts,
global growth rates, market shares or popularity rankings are computed: the
Phase 1 source registry and the 219-parent-publication set are curated and
non-representative samples, so those calculations would be unsupported.
Run: python Scripts/build_phase2_trends.py
"""
import json, os, datetime, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "Data")
OUT = os.path.join(D, "trends")
os.makedirs(OUT, exist_ok=True)
RT = os.path.join(ROOT, "Research_Trends")
os.makedirs(RT, exist_ok=True)

T = [
 ("TRD-0001","DOM-TF","Electrochemical and multiphase transport coupling",
  ["FLD-TF-01","FLD-TF-02"],"scientific activity","emerging",
  "Recent reviews keep multiphase hydrodynamics and phase-change transport coupled to energy and nuclear systems; closure of interphase exchange remains the central modelling bottleneck.",
  ["SRC-TF0003","SRC-TF0009"],"Sources are reviews/textbooks selected for conceptual coverage, not a representative publication sample; no global activity rate is asserted."),
 ("TRD-0002","DOM-TF","Yield-stress and complex-fluid rheology",
  ["FLD-TF-05"],"scientific activity","established research",
  "A cluster of 2023-2024 studies revisits yielding, thixotropy and suspension/gel rheology, indicating renewed attention to constitutive behaviour rather than a new industrial deployment.",
  ["SRC-TF0025","SRC-TF0026","SRC-TF0027"],"Three recent sources only; this is a qualitative currency signal, not a growth measurement."),
 ("TRD-0003","DOM-RE","Process intensification and microreactor design",
  ["FLD-RE-05","FLD-PS-06"],"technological development","pilot/laboratory",
  "Recent reviews address microreactor design, reverse-flow intensification and operando catalyst regeneration; quantitative transferable correlations and named commercial capacities remain unavailable in the curated sources.",
  ["SRC-RE0031","SRC-RE0056","SRC-PS0058","SRC-RE0059"],"Review-level evidence; maturity is described, not assigned by intuition or TRL guess."),
 ("TRD-0004","DOM-RE","Non-conventional reaction activation",
  ["FLD-RE-03"],"scientific activity","emerging",
  "Electrocatalytic CO2 reduction and plasma catalysis reviews document active mechanistic debate (e.g. chain-growth pathway on Cu; synergy requirements in plasma catalysis).",
  ["SRC-RE0046","SRC-RE0043"],"Mechanistic debate is open; no claim of commercial maturity."),
 ("TRD-0005","DOM-SE","Low-energy CO2 capture and swing cycles",
  ["FLD-SE-02","FLD-SE-04","FLD-EN-05"],"industrial relevance","pilot/demonstration",
  "Recent work covers amine biphasic absorbents, MOF sorbents and a DOE engineering study of a solid-sorbent cycle at an SMR hydrogen plant; operating-plant datasets remain scarce.",
  ["SRC-SE0031","SRC-SE0039","SRC-SE0041"],"Industrial case is an engineering study, not a verified commercial guarantee; vendor figures are not treated as independent proof."),
 ("TRD-0006","DOM-SE","Membrane fouling and solution-diffusion debate",
  ["FLD-SE-05"],"unresolved challenge","established research",
  "Desalination fouling reviews and a defence of the solution-diffusion model show that both practical durability and the descriptive model itself remain active topics.",
  ["SRC-SE0017","SRC-SE0032"],"Contradiction preserved; no consensus asserted."),
 ("TRD-0007","DOM-SE","Continuous crystallization for pharmaceuticals",
  ["FLD-SE-06","FLD-BI-05"],"technological development","laboratory/pilot",
  "Continuous crystallization reviews address CSD control and drug-substance manufacture; full-scale plant CSD datasets were not retrieved.",
  ["SRC-SE0042","SRC-BI0049"],"Review and standards-scope evidence only."),
 ("TRD-0008","DOM-PS","Digital twins and AI-assisted process design",
  ["FLD-PS-01","FLD-PS-02","FLD-PS-07","FLD-EM-01"],"enabling method","emerging",
  "Recent reviews cover digital twins, AI-assisted conceptual design, data-driven monitoring and multi-agent systems; industrial deployment statements are largely review- or vendor-reported.",
  ["SRC-PS0053","SRC-PS0047","SRC-PS0032","SRC-PS0035","SRC-PS0039"],"Vendor documentation is labelled INDUSTRY_CLAIMED; no independently verified deployment count or benchmark is claimed."),
 ("TRD-0009","DOM-PS","Inherently safer design and relief sizing",
  ["FLD-PS-05"],"unresolved challenge","established practice",
  "CCPS relief-sizing guidance and peer-reviewed discussion of its scope show continued work on quantitative safety margins; STPA process-industry case studies were not retrieved.",
  ["SRC-PS0050","SRC-PS0051"],"Standards/practice evidence; not a global adoption measure."),
 ("TRD-0010","DOM-MA","Fiber-reinforced and compatibilized polymer systems",
  ["FLD-MA-01","FLD-MA-02"],"industrial relevance","commercial with active research",
  "Multiple 2024-2025 reviews address FRP manufacturing, raw materials and immiscible-blend compatibilization, indicating both established use and active formulation research.",
  ["SRC-MA0008","SRC-MA0050","SRC-MA0051","SRC-MA0056"],"Review density is not measured here; these sources anchor a qualitative statement only."),
 ("TRD-0011","DOM-MA","Formulation and functional inks/coatings",
  ["FLD-MA-06","FLD-MA-07"],"technological development","laboratory/commercial mix",
  "Dedicated studies on inkjet pigment dispersants and associative thickeners show active formulation science; cost, tonnage and formal TRL remain undocumented in the curated set.",
  ["SRC-MA0064","SRC-MA0061"],"Two product-specific studies; no market-size claim."),
 ("TRD-0012","DOM-BI","Biopharmaceutical downstream processing",
  ["FLD-BI-03","FLD-BI-05"],"technological development","laboratory/pilot",
  "Membrane-adsorber and 3D-printed stationary-phase studies target monoclonal-antibody purification; numerical yield and log-reduction values remain unverified and one key record is a preprint.",
  ["SRC-BI0058","SRC-BI0057","SRC-BI0049"],"Preprint qualification preserved; no commercial throughput asserted."),
 ("TRD-0013","DOM-BI","Organ-on-chip and non-animal safety testing",
  ["FLD-BI-06","FLD-EM-03"],"scientific activity","emerging",
  "FDA biocompatibility guidance and a 2026 review of integrated microphysiological systems with digital twins indicate a direction toward computational/organ-on-chip qualification; replacement of animal testing remains an open question.",
  ["SRC-BI0043","SRC-BI0050","SRC-EM0030"],"Regulatory-scope evidence; no claim that replacement is achieved."),
 ("TRD-0014","DOM-BI","Risk-based food-safety systems",
  ["FLD-BI-07"],"industrial relevance","established practice",
  "FAO/WHO and Codex-aligned sources document risk-based food control and HACCP; nutraceutical formulation stability remains an evidence gap.",
  ["SRC-BI0037","SRC-BI0036"],"Official guidance; not an adoption-rate measure."),
 ("TRD-0015","DOM-EN","Hydrogen and electrochemical energy conversion",
  ["FLD-EN-01","FLD-EN-02"],"industrial relevance","commercial/pilot mix",
  "Agency hydrogen-safety and CCS outlooks plus reviews of solid-state hydrogen storage document technology families and deployment drivers; material-storage chemistry details remain thin in the curated set.",
  ["SRC-EN0052","SRC-EN0049","SRC-EN0019"],"Agency and review evidence; no global capacity share asserted."),
 ("TRD-0016","DOM-EN","Circular economy for plastics and e-waste",
  ["FLD-EN-08","FLD-EN-09"],"industrial relevance","emerging",
  "Recent reviews cover chemical recycling/upcycling and e-waste statistics guidelines; waste-to-energy percentages disagree across sources with different denominators.",
  ["SRC-EN0037","SRC-EN0036","SRC-EN0045"],"Contradictory percentages retained; no single global rate given."),
 ("TRD-0017","DOM-EN","Air-quality monitoring and thermal storage",
  ["FLD-EN-06","FLD-EN-04"],"technological development","established/emerging mix",
  "Continuous-emission-monitoring regulations and reviews of concentrated-solar thermal storage show parallel mature regulation and developing storage materials.",
  ["SRC-EN0056","SRC-EN0047"],"Regulatory and review evidence from specific jurisdictions; not global coverage."),
 ("TRD-0018","DOM-PI","Residue upgrading and unconventional resources",
  ["FLD-PI-05","FLD-PI-06","FLD-PI-07"],"industrial relevance","commercial with research",
  "Industry process descriptions, hydrate/CO2-storage reviews and recent characterization work show continuing attention to low-value feeds and non-conventional resources.",
  ["SRC-PI0047","SRC-PI0054","SRC-PI0086"],"Vendor process descriptions labelled INDUSTRY_CLAIMED; characterization source is peer-reviewed."),
 ("TRD-0019","DOM-PI","Mineral processing and critical-metal separations",
  ["FLD-PI-08","FLD-SE-03"],"scientific activity","established research",
  "Recent reviews of flotation mechanisms, REE leaching/separation and solvent extraction reflect sustained work on critical-metal recovery; nuclear fuel-cycle chemistry remains a cross-referenced topic under Q2.",
  ["SRC-PI0064","SRC-PI0070","SRC-SE0022"],"Review evidence; no production-volume or market-share claim."),
 ("TRD-0020","DOM-EM","Physics-informed learning and autonomous experimentation",
  ["FLD-EM-01","FLD-EM-06"],"enabling method","emerging",
  "Autonomous laboratory, PINN and digital-twin sources show a direction toward self-steering experimentation; extrapolation reliability and trust remain open problems.",
  ["SRC-EM0024","SRC-EM0002","SRC-EM0025"],"Method-development evidence; maturity is not asserted from funding or media attention."),
 ("TRD-0021","DOM-EM","Data-driven materials discovery",
  ["FLD-EM-05","FLD-MA-04"],"enabling method","emerging",
  "Materials Project and machine-learned interatomic-potential reviews document data-driven discovery infrastructure and the gap between small-scale models and realistic systems.",
  ["SRC-EM0020","SRC-EM0026"],"Database and review evidence; no count-based importance claim."),
 ("TRD-0022","DOM-EM","Microfluidics and lab-on-chip integration",
  ["FLD-EM-03","FLD-BI-06"],"technological development","laboratory/pilot",
  "Recent lab-on-chip and organ-on-chip reviews describe platform use; chip-performance numbers and independently verified regulatory qualification were not extracted.",
  ["SRC-EM0029","SRC-EM0013"],"Review-level evidence; no commercial-maturity ranking."),
]

sources = json.load(open(os.path.join(D, "registry", "sources.json"), encoding="utf-8"))
srcids = {s["id"] for s in sources}
signals = []
for row in T:
    tid, dom, title, fields, dim, maturity, assessment, sids, limits = row
    bad = [s for s in sids if s not in srcids]
    if bad:
        raise SystemExit("Unknown source IDs in %s: %s" % (tid, bad))
    signals.append({
        "id": tid, "domain_id": dom, "field_ids": fields,
        "title": title, "dimension": dim, "maturity_label": maturity,
        "assessment": assessment, "source_ids": sids,
        "evidence_note": limits,
        "analysis_type": "QUALITATIVE_SYNTHESIS",
        "quantitative_claim": False,
        "status": "DOCUMENTED",
    })

with open(os.path.join(OUT, "trend_signals.json"), "w", encoding="utf-8") as f:
    json.dump(signals, f, ensure_ascii=False, indent=2); f.write("\n")

by_dom = collections.Counter(t["domain_id"] for t in signals)
by_dim = collections.Counter(t["dimension"] for t in signals)
with open(os.path.join(OUT, "trend_register.json"), "w", encoding="utf-8") as f:
    json.dump({"generated": datetime.date.today().isoformat(), "signals": len(signals),
               "by_domain": dict(by_dom), "by_dimension": dict(by_dim),
               "method": "Qualitative synthesis from a curated source registry; no bibliometric counts."},
              f, ensure_ascii=False, indent=2); f.write("\n")
print("trend signals", len(signals), "domains", len(by_dom), "dimensions", len(by_dim))
