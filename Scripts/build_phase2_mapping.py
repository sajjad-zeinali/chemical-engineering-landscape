"""Phase 2 faculty-to-taxonomy mapping from verified derived records.

Rules (FACULTY_DATA_INTEGRATION_PLAN.md §6):
- PRIMARY requires >=1 primary-publication title match plus declared/core-area coherence,
  or >=2 independent primary-publication matches for the field.
- SECONDARY requires declared/core evidence plus publication or claim-level corroboration.
- OCCASIONAL is declared-only, limited, or a single older/co-author signal.
- UNVERIFIED is used for identity/affiliation conflict or total absence of citable evidence.
Department names, course lists and co-authorship alone never create a primary assignment.
Run: python Scripts/build_phase2_mapping.py
"""
import json, os, re, collections, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "Data", "derived")
T = os.path.join(ROOT, "Data", "taxonomy")
CFG = os.path.join(ROOT, "Data", "config")
OUT = os.path.join(ROOT, "Data")

fields = json.load(open(os.path.join(T, "fields.json"), encoding="utf-8"))
vocab = json.load(open(os.path.join(CFG, "vocabularies.json"), encoding="utf-8"))
faculty = json.load(open(os.path.join(D, "faculty_identity.json"), encoding="utf-8"))
meta = {x["faculty_id"]: x for x in json.load(open(os.path.join(D, "profile_metadata.json"), encoding="utf-8"))}
pubs = json.load(open(os.path.join(D, "publications.json"), encoding="utf-8"))
links = json.load(open(os.path.join(D, "publication_links.json"), encoding="utf-8"))
evidence = json.load(open(os.path.join(D, "evidence_links.json"), encoding="utf-8"))
ev_sources = json.load(open(os.path.join(D, "evidence_sources_parent.json"), encoding="utf-8"))
psr = json.load(open(os.path.join(D, "profile_source_register.json"), encoding="utf-8"))

# ---- Field lexicon: specific, discipline-bearing phrases (method names excluded) ----
A = {
"FLD-TF-01":["multiphase flow","gas-liquid flow","gas-solid flow","two-phase flow","fluidized bed","fluidization","hydrodynamics","bubble column","gas holdup","porous media flow","slurry flow","flow regime","particle-laden"],
"FLD-TF-02":["heat transfer","mass transfer","boiling","condensation","evaporation","heat exchanger","convection","diffusion","interphase transfer","thermal conductivity"],
"FLD-TF-03":["thermodynamics","equation of state","phase equilibrium","vapour-liquid equilibrium","vle","fugacity","activity coefficient","statistical mechanics","molecular thermodynamics","saft","cosmo"],
"FLD-TF-04":["reaction kinetics","kinetics","rate law","reaction mechanism","activation energy","surface chemistry","catalytic kinetics"],
"FLD-TF-05":["rheology","viscoelastic","non-newtonian","complex fluid","yield stress","polymer melt","suspension"],
"FLD-TF-06":["particle technology","powder","particulate","size reduction","agglomeration","granulation","dust","particle formation","fluidization"],
"FLD-RE-01":["reactor design","reactor engineering","residence time distribution","rtd","plug flow reactor","cstr","reactor modeling","reactor modelling","reactor simulation","packed bed reactor"],
"FLD-RE-02":["heterogeneous catalysis","catalyst","catalytic reactor","fixed bed reactor","supported catalyst","catalytic"],
"FLD-RE-03":["photocatalysis","photocatalytic","electrocatalysis","electrocatalytic","plasma catalysis","plasma-catalytic","water splitting","co2 reduction"],
"FLD-RE-04":["biocatalysis","enzyme reactor","immobilized enzyme","enzymatic reaction","cofactor"],
"FLD-RE-05":["microreactor","microstructured reactor","process intensification","oscillatory flow","spinning disc","monolith reactor","modular plant"],
"FLD-RE-06":["polymerization","molecular weight distribution","emulsion polymerization","polymerization kinetics","chain growth"],
"FLD-RE-07":["catalyst synthesis","catalyst deactivation","catalyst characterization","coking","sintering","catalyst regeneration","catalyst preparation"],
"FLD-SE-01":["distillation","rectification","azeotropic","extractive distillation","column design"],
"FLD-SE-02":["absorption","gas treating","gas sweetening","alkanolamine","acid gas","stripping","scrubbing"],
"FLD-SE-03":["liquid-liquid extraction","solvent extraction","reactive extraction","solvent selection"],
"FLD-SE-04":["adsorption","adsorbent","pressure swing","psa","vsa","tsa","mof adsorption","zeolite","breakthrough"],
"FLD-SE-05":["membrane","reverse osmosis","nanofiltration","ultrafiltration","pervaporation","membrane contactor","gas separation membrane"],
"FLD-SE-06":["crystallization","crystal size","csd","precipitation","supersaturation"],
"FLD-SE-07":["filtration","centrifugation","cyclone","drying","solid-liquid separation","dryer"],
"FLD-SE-08":["mixing","agitation","impeller","static mixer","stirred tank"],
"FLD-SE-09":["cryogenic","air separation","lng","liquefaction","ngl","helium","refrigeration"],
"FLD-PS-01":["process synthesis","process design","flowsheet","conceptual design","superstructure","debottlenecking"],
"FLD-PS-02":["process modelling","process modeling","process simulation","flowsheeting","digital twin","dynamic simulation","equation-oriented","gproms","aspen"],
"FLD-PS-03":["process control","control system","model predictive control","mpc","pid","state estimation","observer","advanced control","fuzzy control"],
"FLD-PS-04":["optimization","minlp","scheduling","supply chain","multi-agent","mathematical programming","reinforcement learning"],
"FLD-PS-05":["process safety","hazop","lopa","risk assessment","relief system","consequence modelling","safety management"],
"FLD-PS-06":["process integration","pinch analysis","heat exchanger network","process intensification","reactive distillation","heat integration"],
"FLD-PS-07":["fault diagnosis","fault detection","soft sensor","process monitoring","predictive maintenance","condition monitoring"],
"FLD-MA-01":["polymer science","polymer chemistry","polymer blend","copolymer","molecular weight distribution"],
"FLD-MA-02":["polymer processing","extrusion","injection molding","composite","fiber reinforced"],
"FLD-MA-03":["nanomaterial","nanoparticle","nanofiber","nanotechnology","nanostructure"],
"FLD-MA-04":["metal-organic framework","mof","zeolite","porous material","activated carbon","cof","framework material"],
"FLD-MA-05":["graphene","graphene oxide","mxene","2d material","carbon nanotube","carbon material"],
"FLD-MA-06":["hydrogel","stimuli-responsive","smart material","self-healing","conductive polymer","functional material","double network"],
"FLD-MA-07":["coating","adhesive","formulation","ink","detergent","anticorrosion","antifouling","rheology modifier"],
"FLD-MA-08":["additive manufacturing","3d printing","4d printing","bioprinting","printed electronics"],
"FLD-BI-01":["bioreactor","biochemical engineering","cell culture","kla","oxygen transfer","mammalian cell","anaerobic"],
"FLD-BI-02":["fermentation","enzyme technology","enzyme stability","strain development","microbial production"],
"FLD-BI-03":["bioseparation","downstream processing","protein purification","chromatography","mab purification"],
"FLD-BI-04":["systems biology","metabolic engineering","synthetic biology","genome-scale","flux balance","pathway engineering"],
"FLD-BI-05":["drug delivery","nanocarrier","liposome","micelle","controlled release","pharmaceutical formulation","dosage form"],
"FLD-BI-06":["biomedical","biomaterial","tissue engineering","scaffold","bioprinting","biosensor","organ-on-chip","biocompatibility"],
"FLD-BI-07":["food engineering","food processing","food safety","haccp","preservation","nutraceutical","food packaging"],
"FLD-EN-01":["electrochemical","fuel cell","electrolyzer","battery","redox flow","orr","oer","her","membrane electrode"],
"FLD-EN-02":["hydrogen","h2 production","steam reforming","electrolysis","hydrogen storage"],
"FLD-EN-03":["biofuel","biomass","gasification","pyrolysis","photobioreactor","solar","wind","geothermal","renewable"],
"FLD-EN-04":["thermal energy storage","phase change material","latent heat","thermochemical storage","heat storage"],
"FLD-EN-05":["co2 capture","carbon capture","carbon utilization","co2 conversion","geological storage","ccus"],
"FLD-EN-06":["air pollution","nox","sox","scr","voc","emission control","particulate emission","flue gas"],
"FLD-EN-07":["wastewater","water treatment","activated sludge","mbr","desalination","advanced oxidation","electrocoagulation","water reuse"],
"FLD-EN-08":["solid waste","recycling","circular economy","e-waste","waste-to-energy","plastics recycling"],
"FLD-EN-09":["life cycle assessment","lca","green chemistry","sustainability","industrial ecology","green solvent"],
"FLD-PI-01":["reservoir","reservoir simulation","upscaling","digital rock","history matching","porous media flow"],
"FLD-PI-02":["enhanced oil recovery","eor","wag","low salinity","surfactant flooding","foam flooding","chemical eor"],
"FLD-PI-03":["petroleum characterization","geochemistry","asphaltene","biomarker","kerogen","oil shale","tga-ftir"],
"FLD-PI-04":["drilling","drilling fluid","cement slurry","well integrity","formation damage","stimulation","acidizing"],
"FLD-PI-05":["refining","petrochemical","gas processing","cracking","reforming","hydrocracking","light olefins"],
"FLD-PI-06":["heavy oil","residue upgrading","visbreaking","solvent deasphalting"],
"FLD-PI-07":["gas hydrate","hydrate","shale gas","coalbed methane","underground storage","uhs"],
"FLD-PI-08":["mineral processing","flotation","hydrometallurgy","fertilizer","cement","sulfuric acid","pulp and paper","bulk chemicals","leaching"],
"FLD-EM-01":["machine learning","deep learning","physics-informed","neural network","surrogate model","generative model","artificial intelligence","pinn","transformer","data-driven model"],
"FLD-EM-02":["molecular dynamics","monte carlo","dft","molecular simulation","multiscale simulation","cosmo","quantum chemistry"],
"FLD-EM-03":["microfluidic","lab-on-chip","organ-on-chip","droplet","microchip","pore-on-chip"],
"FLD-EM-04":["wearable sensor","flexible electronics","printed electronics","strain sensor","triboelectric","electronic skin","e-skin"],
"FLD-EM-05":["materials informatics","high-throughput screening","materials discovery","descriptor design","active learning"],
"FLD-EM-06":["autonomous laboratory","self-driving lab","robotic lab","digital twin","bayesian optimization"],
}
assert set(A) == {f["id"] for f in fields}, (set(A) ^ {f["id"] for f in fields})

def norm(s):
    s = str(s or "").lower()
    s = s.replace("co₂", "co2").replace("₂", "2").replace("–", "-").replace("—", "-")
    return s

def hits(text, terms):
    # word-boundary matching with an optional plural avoids substring false
    # positives such as "her" inside "thermodynamic" or "scr" inside "describe".
    t = norm(text)
    out = []
    for a in terms:
        if re.search(r"\b" + re.escape(a) + r"s?\b", t):
            out.append(a)
    return out

def any_hit(text, terms):
    return bool(hits(text, terms))

# Publication assignment: primary links only
primary_by_faculty = collections.defaultdict(list)
for l in links:
    if l["association_type"] == "Primary" and l["faculty_id"]:
        primary_by_faculty[l["faculty_id"]].append(l["publication_id"])
pub_by_id = {p["id"]: p for p in pubs}
coauthor_by_faculty = collections.defaultdict(list)
for l in links:
    if l["association_type"] != "Primary" and l["faculty_id"]:
        coauthor_by_faculty[l["faculty_id"]].append(l["publication_id"])
ev_by_faculty = collections.defaultdict(list)
for e in evidence:
    if e["faculty_id"]:
        ev_by_faculty[e["faculty_id"]].append(e)

# source crosswalk for parent evidence sources (separate prefix from Phase 1 SRC-####)
ev_sources_sorted = sorted(ev_sources, key=lambda x: x["id_parent"])
psrc_map = {s["id_parent"]: "PSRC-%04d" % (i + 1) for i, s in enumerate(ev_sources_sorted)}
psr_map = {s["id_parent"]: "PSRC-%04d" % (1000 + i + 1) for i, s in enumerate(sorted(psr, key=lambda x: x["id_parent"]))}

faculty_out, link_rows = [], []
for f in faculty:
    fid = f["id"]
    m = meta.get(fid, {})
    pids = primary_by_faculty.get(fid, [])
    core = m.get("core_areas_source", "")
    methods = m.get("method_tags_source", "")
    apps = m.get("application_tags_source", "")
    declared = f["main_research_areas_source"] + " ; " + f["research_keywords_source"]
    profile_text = " ; ".join(e["claim_source_text"] for e in ev_by_faculty.get(fid, []))
    identity_status = m.get("scholar_identity_status", "")
    conflict = bool(re.search(r"unverif|conflict|homonym|not confirmed|ambiguous", norm(identity_status)))
    has_no_pubs = not pids
    assignments = []

    for fid_field, terms in A.items():
        pub_hits = [pid for pid in pids if any_hit(pub_by_id[pid]["title"], terms)]
        core_hit = any_hit(core, terms)
        declared_hit = any_hit(declared, terms)
        co_hits = [pid for pid in coauthor_by_faculty.get(fid, []) if any_hit(pub_by_id[pid]["title"], terms)]
        ev_rows = [e for e in ev_by_faculty.get(fid, []) if any_hit(e["claim_source_text"], terms)]
        if not (pub_hits or core_hit or declared_hit or co_hits or ev_rows):
            continue
        ev_ids, status, conf, strength = [], None, None, None
        if len(pub_hits) >= 2 or (pub_hits and (core_hit or declared_hit)):
            status = "PRIMARY"; conf = "High" if core_hit or len(pub_hits) >= 2 else "Medium"
            strength = "DIRECT_PRIMARY"
            ev_ids = ["PUB:" + p for p in pub_hits]
        elif pub_hits:
            status = "SECONDARY"; conf = "Medium"; strength = "SINGLE_SECONDARY"
            ev_ids = ["PUB:" + p for p in pub_hits]
        elif (core_hit or declared_hit) and ev_rows:
            status = "SECONDARY"; conf = "Medium"; strength = "CORROBORATED_SECONDARY"
        elif core_hit or declared_hit:
            status = "OCCASIONAL"; conf = "Low"; strength = "INSUFFICIENT"
        elif ev_rows or co_hits:
            status = "OCCASIONAL"; conf = "Low"; strength = "INFERRED"
        if conflict:
            status = "UNVERIFIED"; conf = "Low"; strength = "INSUFFICIENT"
        src_ids = []
        for p in pub_hits + co_hits:
            src_ids += [psrc_map.get(s, s) for s in pub_by_id[p]["source_ids_parent"]]
        for e in ev_rows:
            if e["source_id_parent"] in psrc_map:
                src_ids.append(psrc_map[e["source_id_parent"]])
        src_ids = sorted(set(src_ids))
        for sid in m.get("reused_source_ids", []) + m.get("new_source_ids", []):
            if sid in psr_map:
                src_ids.append(psr_map[sid])
        assignments.append({
            "field_id": fid_field, "tier": status, "confidence": conf,
            "evidence_strength": strength,
            "evidence": sorted(set(ev_ids))[:8], "source_ids": sorted(set(src_ids))[:8],
            "rationale": "publication-title match" if pub_hits else (
                "declared/core research area" + (" with claim-level corroboration" if ev_rows else "")),
            "unresolved": (["identity/affiliation conflict flagged in parent profile"] if conflict else []),
            "signals": {"publication_title_hits": len(pub_hits), "core_area_hit": core_hit,
                        "declared_area_hit": declared_hit, "evidence_rows": len(ev_rows),
                        "coauthor_publication_hits": len(co_hits)},
        })

    # keep strongest tier per field, then order by tier/confidence
    rank = {"PRIMARY": 0, "SECONDARY": 1, "OCCASIONAL": 2, "UNVERIFIED": 3}
    assignments.sort(key=lambda a: (rank[a["tier"]], a["confidence"] != "High", a["field_id"]))
    primary = [a for a in assignments if a["tier"] == "PRIMARY"]
    secondary = [a for a in assignments if a["tier"] == "SECONDARY"]
    occasional = [a for a in assignments if a["tier"] == "OCCASIONAL"]
    unverified = [a for a in assignments if a["tier"] == "UNVERIFIED"]

    # method / technology / application IDs from controlled vocabularies
    def vocab_ids(kind, text):
        out = []
        for item in vocab.get(kind, []):
            if not isinstance(item, dict):
                continue
            names = [item.get("name", "")] + list(item.get("aliases", []))
            if any(any_hit(text, [n]) for n in names if n):
                out.append(item["id"])
        return sorted(set(out))

    faculty_out.append({
        "id": fid, "university": f["university"], "name": f["name"], "rank": f["rank"],
        "department": f["department"], "status": f["status"],
        "profile_url": f["profile_url"], "scholar_url": f["scholar_url"],
        "orcid": f["orcid"], "scopus_id": f["scopus_id"],
        "primary_fields": primary, "secondary_fields": secondary,
        "occasional_fields": occasional, "unverified_claims": unverified,
        "methods": vocab_ids("methods", methods + " ; " + declared),
        "technologies": vocab_ids("technologies", apps + " ; " + declared),
        "applications": vocab_ids("applications", apps),
        "publication_count": len(pids),
        "coverage_status": "NO_PUBLICATION_RECORD" if has_no_pubs else "PUBLICATION_BACKED",
        "identity_status": identity_status,
        "parent_profile_reference": f["profile_file_reference"],
        "evidence_limitations_source": m.get("evidence_limitations", ""),
        "mapping_status": "MAPPED" if (primary or secondary) else ("LIMITED" if occasional else "UNRESOLVED"),
    })
    for a in assignments:
        link_rows.append({"faculty_id": fid, "field_id": a["field_id"], "tier": a["tier"],
                          "confidence": a["confidence"], "evidence_strength": a["evidence_strength"],
                          "evidence": a["evidence"], "source_ids": a["source_ids"],
                          "rationale": a["rationale"], "unresolved": a["unresolved"]})

def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2); f.write("\n")

dump(os.path.join(OUT, "faculty", "faculty.json"), faculty_out)
dump(os.path.join(OUT, "faculty", "faculty_field_links.json"), link_rows)
dump(os.path.join(OUT, "publications", "publications.json"), pubs)
dump(os.path.join(OUT, "publications", "publication_links.json"), links)
dump(os.path.join(OUT, "registry", "source_crosswalk.json"),
     {"parent_evidence_sources": psrc_map, "parent_profile_sources": psr_map,
      "note": "Parent source IDs retained as aliases; PSRC-#### is a separate canonical space from Phase 1 SRC-####."})

# summaries
inst = collections.defaultdict(lambda: {"faculty": 0, "publications": 0, "primary_links": 0,
                                        "secondary_links": 0, "fields": collections.Counter()})
for f in faculty_out:
    u = f["university"]
    inst[u]["faculty"] += 1
    inst[u]["publications"] += f["publication_count"]
    for a in f["primary_fields"]:
        inst[u]["primary_links"] += 1; inst[u]["fields"][a["field_id"]] += 1
    for a in f["secondary_fields"]:
        inst[u]["secondary_links"] += 1
inst_out = {u: dict(v, fields=dict(v["fields"])) for u, v in inst.items()}
dump(os.path.join(OUT, "faculty", "institution_coverage.json"), inst_out)

byfield = collections.defaultdict(lambda: collections.Counter())
for l in link_rows:
    byfield[l["field_id"]][l["tier"]] += 1
dump(os.path.join(OUT, "faculty", "field_coverage.json"),
     {fid: dict(byfield.get(fid, {})) for fid in sorted(f["id"] for f in fields)})

summary = {
    "generated": datetime.date.today().isoformat(),
    "faculty_total": len(faculty_out),
    "faculty_mapped": sum(1 for f in faculty_out if f["mapping_status"] == "MAPPED"),
    "faculty_limited": sum(1 for f in faculty_out if f["mapping_status"] == "LIMITED"),
    "faculty_unresolved": sum(1 for f in faculty_out if f["mapping_status"] == "UNRESOLVED"),
    "faculty_no_publication_record": sum(1 for f in faculty_out if f["coverage_status"] == "NO_PUBLICATION_RECORD"),
    "links_by_tier": dict(collections.Counter(l["tier"] for l in link_rows)),
    "fields_with_any_faculty": sum(1 for fid in set(l["field_id"] for l in link_rows)),
    "fields_with_primary_faculty": len(set(l["field_id"] for l in link_rows if l["tier"] == "PRIMARY")),
}
dump(os.path.join(OUT, "faculty", "mapping_summary.json"), summary)
print(json.dumps(summary, indent=1))
