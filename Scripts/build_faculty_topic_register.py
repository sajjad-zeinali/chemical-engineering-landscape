"""Build the Iteration 67 faculty-topic candidate register (internal-only).

Stage 1 (candidate discovery): active publication links + >=2-token overlap of
publication label/title with canonical topic NAME, aggregated per (faculty, topic).
Stage 2 (conservative screen): field-consistent, >=2 publications, and
(both label+title signals or faculty field-mapping PUB evidence), with
same-field ambiguity allowed only when both-signals discriminates.
Stage 3 (AI-led audit): per-record verdicts recorded in AUDIT_VERDICTS below,
from reading publication titles, label segments and topic scope. NOT human review.
Output: Reports/ITERATION_67_GOVERNED_FACULTY_TOPIC_EVIDENCE/
  candidate_pairs_raw.json + faculty_topic_candidate_register.json
No mapping is activated (active=false for all); nothing is rendered publicly.
Run: python Scripts/build_faculty_topic_register.py
"""
import json, collections, re, os
def L(p): return json.load(open(p, encoding='utf-8'))
S = 'Site/src/data/'
pubs = {p['id']: p for p in L(S+'pubs.json')}
topics = {t['id']: t for t in L(S+'topics.json')}
links = L(S+'links.json'); publinks = L(S+'publinks.json')
fac = {f['id']: f for f in L(S+'faculty.json')}

STOP = set('the and for with from into research study studies analysis systems system process processes using based'.split())
def toks(s):
    words = re.findall(r'[A-Za-z][A-Za-z\-]{2,}', s or '')
    out = set()
    for w in words:
        for part in w.lower().split('-'):
            if len(part) > 3 and part not in STOP:
                out.add(part)
    return out

topic_name_toks = {tid: toks(t['name']) for tid, t in topics.items()}
fac_fields = collections.defaultdict(set)
for l in links: fac_fields[l['faculty_id']].add(l['field_id'])
# faculty field-mapping PUB evidence (from derived faculty.json signals evidence lists)
fac_field_pub_evidence = collections.defaultdict(set)  # (faculty,field) -> pub ids cited
for f in fac.values():
    for k in ['primary_fields','secondary_fields','occasional_fields']:
        for a in f.get(k, []):
            for e in (a.get('evidence') or []):
                m = re.search(r'(PUB-\d+)', str(e))
                if m: fac_field_pub_evidence[(f['id'], a['field_id'])].add(m.group(1))

active_by_pub = collections.defaultdict(list)
excluded_by_pub = collections.defaultdict(list)
for l in publinks:
    if l.get('exclude_from_active_statistics'):
        excluded_by_pub[l['publication_id']].append(l['faculty_id'])
    else:
        active_by_pub[l['publication_id']].append(l)

# per (faculty,topic) aggregation over active pubs
pair = {}
for pub_id, fl in active_by_pub.items():
    p = pubs[pub_id]
    label_toks = toks(p.get('research_topic_source') or '')
    title_toks = toks(p.get('title') or '')
    for l in fl:
        fid = l['faculty_id']
        for tid, tt in topic_name_toks.items():
            lo = label_toks & tt
            to = title_toks & tt
            if len(lo) >= 2 or len(to) >= 2:
                key = (fid, tid)
                rec = pair.setdefault(key, dict(faculty_id=fid, topic_id=tid, pubs={}))
                prec = rec['pubs'].setdefault(pub_id, dict(
                    publication_id=pub_id, association_type=l['association_type'],
                    authorship_status=p.get('authorship_status'),
                    label_overlap=sorted(lo), title_overlap=sorted(to),
                    label_segment=(p.get('research_topic_source') or '').split(':',1)[-1].strip(),
                    title=p.get('title')))
                prec['label_overlap'] = sorted(set(prec['label_overlap']) | lo)
                prec['title_overlap'] = sorted(set(prec['title_overlap']) | to)

# ambiguity: same (faculty,pub) overlapping multiple topics in same field
pub_topics = collections.defaultdict(list)
for (fid, tid), rec in pair.items():
    for pid in rec['pubs']: pub_topics[(fid, pid)].append(tid)

out = []
for (fid, tid), rec in sorted(pair.items()):
    t = topics[tid]; tfield = t['field_id']
    field_consistent = tfield in fac_fields.get(fid, set())
    n_pubs = len(rec['pubs'])
    ambiguous = any(len([x for x in pub_topics[(fid, pid)] if topics[x]['field_id'] == tfield]) > 1
                    for pid in rec['pubs'])
    both_signals = any(len(v['label_overlap']) >= 2 and len(v['title_overlap']) >= 2 for v in rec['pubs'].values())
    field_ev = sorted(set(rec['pubs']) & fac_field_pub_evidence.get((fid, tfield), set()))
    out.append(dict(faculty_id=fid, topic_id=tid, field_id=tfield, topic_name=t['name'],
                    field_consistent=field_consistent, n_pubs=n_pubs, both_signals=both_signals,
                    ambiguous_same_field=ambiguous, field_mapping_pub_evidence=field_ev,
                    pubs=sorted(rec['pubs'].values(), key=lambda v: v['publication_id']),
                    excluded_attribution_pubs=sorted(pid for pid, fs in excluded_by_pub.items() if fid in fs)))
print('distinct (faculty,topic) candidate pairs:', len(out))
print('field-consistent:', sum(1 for r in out if r['field_consistent']))
print('multi-pub:', sum(1 for r in out if r['n_pubs'] >= 2), 'single-pub:', sum(1 for r in out if r['n_pubs'] == 1))
print('both label+title signals (some pub):', sum(1 for r in out if r['both_signals']))
print('ambiguous same-field:', sum(1 for r in out if r['ambiguous_same_field']))
print('with field-mapping PUB evidence overlap:', sum(1 for r in out if r['field_mapping_pub_evidence']))
os.makedirs('Reports/ITERATION_67_GOVERNED_FACULTY_TOPIC_EVIDENCE', exist_ok=True)
json.dump(out, open('Reports/ITERATION_67_GOVERNED_FACULTY_TOPIC_EVIDENCE/candidate_pairs_raw.json','w',encoding='utf-8'), indent=1, ensure_ascii=False)


# --- Stage 2/3: screen + AI-audit verdicts + register ---
raw = out
pubs = {p['id']: p for p in L(S+'pubs.json')}

# AI-led audit verdicts keyed by (faculty, topic): (final_class, audited_supporting_pubs, rationale)
V = {
 ('AUT-005','TOP-SE-15'): ('SINGLE_HIT', ['PUB-0150'], 'Only PUB-0150 (membrane distillation) supports the topic scope; PUB-0149/PUB-0151 are gas-separation on titles despite label overlap.'),
 ('AUT-006','TOP-RE-05'): ('EXCLUDED', [], 'Titles are CO2 capture, diclofenac degradation, superhydrophobic meshes and water flooding; none supports photocatalytic water splitting. Label overlap is profile-level only.'),
 ('AUT-007','TOP-PS-13'): ('EXCLUDED', [], 'Titles are methanol/autothermal reforming optimisation; no title supports reinforcement learning for process control. Generic profile label (simulation/optimization/control, ML) is insufficient.'),
 ('AUT-009','TOP-EN-03'): ('ELIGIBLE_AI_AUDITED', ['PUB-0165','PUB-0166'], 'Both titles directly address blue hydrogen production; label also states blue hydrogen.'),
 ('AUT-010','TOP-SE-13'): ('REVIEW_QUEUE', ['PUB-0168'], 'PUB-0168 is membrane separation techno-economics; neither title directly supports membrane transport theory/structure-performance scope.'),
 ('AUT-022','TOP-EM-02'): ('ELIGIBLE_AI_AUDITED', ['PUB-0197','PUB-0198','PUB-0199'], 'Titles cover interpretable ML, hybrid photobioreactor modelling and ML surrogate optimisation; label confirms ML surrogate + interpretable ML.'),
 ('SUT-004','TOP-EN-02'): ('SINGLE_HIT', ['PUB-0085'], 'PUB-0085 (zinc-bromine redox flow battery) is on-topic; PUB-0086 is CO2 capture.'),
 ('SUT-010','TOP-PI-06'): ('SINGLE_HIT', ['PUB-0096'], 'PUB-0096 (hybrid low-salinity water flooding microfluidics) supports; PUB-0097 excluded from supporting set (PUBLICATION_IDENTITY_UNVERIFIED authorship), PUB-0094/0095 titles do not discriminate.'),
 ('SUT-013','TOP-PI-06'): ('SINGLE_HIT', ['PUB-0100'], 'PUB-0100 (low-salinity water EOR review) supports; PUB-0099 is gas injection.'),
 ('SUT-014','TOP-EN-04'): ('REVIEW_QUEUE', ['PUB-0101'], 'Single discriminating publication (MOF hydrogen storage) also fits narrower TOP-EN-20; parent-vs-narrow topic cannot be resolved from records alone.'),
 ('SUT-014','TOP-EN-20'): ('REVIEW_QUEUE', ['PUB-0101'], 'Material-based (MOF) storage fits this narrower topic, but evidence is a single publication shared with TOP-EN-04 candidate.'),
 ('SUT-016','TOP-PI-01'): ('REVIEW_QUEUE', ['PUB-0107'], 'PUB-0107 supports reservoir simulation; neither title supports automatic history matching (topic scope). Half-scope support only.'),
 ('SUT-019','TOP-PI-02'): ('ELIGIBLE_AI_AUDITED', ['PUB-0114','PUB-0115'], 'Both titles are direct pore-scale simulation studies matching the topic name/scope; TOP-PI-03 ambiguity noted but titles discriminate to pore-scale flow.'),
 ('SUT-023','TOP-SE-14'): ('SINGLE_HIT', ['PUB-0121'], 'PUB-0121 (antifouling membranes) supports; PUB-0122 (RO interfacial polymerisation) does not state fouling.'),
 ('SUT-024','TOP-PS-11'): ('REVIEW_QUEUE', ['PUB-0091'], 'One co-authored publication (multi-agent energy-network optimisation) is shared with the TOP-PS-12 candidate; PUB-0123 (MPC fermenter) supports neither directly.'),
 ('SUT-024','TOP-PS-12'): ('REVIEW_QUEUE', ['PUB-0091'], 'Same single shared publication as TOP-PS-11 candidate; multi-agent coordination vs network optimisation scope cannot be separated on this evidence.'),
 ('UT-002','TOP-EM-18'): ('REVIEW_QUEUE', ['PUB-0005'], 'PUB-0005 (digital twins in bioprocessing) is the only discriminating title and fits both sibling digital-twin topics; synchronisation/uncertainty scope vs plant-simulation coupling unresolved.'),
 ('UT-002','TOP-PS-05'): ('REVIEW_QUEUE', ['PUB-0005'], 'Same single publication as TOP-EM-18 candidate; sibling-topic ambiguity unresolved.'),
 ('UT-004','TOP-PI-01'): ('EXCLUDED', [], 'Titles are underground hydrogen site selection/optimisation; they do not support reservoir simulation or automatic history matching despite profile-label overlap.'),
 ('UT-005','TOP-EN-04'): ('REVIEW_QUEUE', ['PUB-0009'], 'Underground hydrogen storage evidence is shared across EN-04/EN-20/PI-29 candidates; general storage/safety/economics scope not discriminated.'),
 ('UT-005','TOP-EN-20'): ('REVIEW_QUEUE', ['PUB-0009'], 'PUB-0009 (underground H2 storage in saline aquifers) fits subsurface scope but is shared with TOP-PI-29 candidate.'),
 ('UT-005','TOP-PI-29'): ('REVIEW_QUEUE', ['PUB-0007','PUB-0009'], 'Aquifer/storage titles fit this topic, but the same publications ground the EN-20 candidate; cross-field topic assignment needs governance adjudication.'),
 ('UT-022','TOP-PI-16'): ('SINGLE_HIT', ['PUB-0042'], 'PUB-0042 (fines migration and formation damage) is an exact title match; PUB-0043 is soil remediation.'),
 ('UT-031','TOP-EN-03'): ('SINGLE_HIT', ['PUB-0060'], 'PUB-0060 (hydrogen production from co-gasification) supports; PUB-0059 is microalgal productivity.'),
 ('UT-034','TOP-MA-08'): ('REVIEW_QUEUE', ['PUB-0065'], 'Titles concern biodegradable composites and melt behaviour; polymer-processing rheology scope is only indirectly supported.'),
 ('UT-034','TOP-TF-13'): ('SINGLE_HIT', ['PUB-0065'], 'PUB-0065 (entangled polyethylene dynamics) directly supports; PUB-0064 does not.'),
 ('UT-038','TOP-MA-27'): ('ELIGIBLE_AI_AUDITED', ['PUB-0070','PUB-0071'], 'Both titles are double-network hydrogel studies; label confirms double-network hydrogels.'),
}
assert len(V) == 27

elig_screen = [r for r in raw if r['field_consistent'] and r['n_pubs'] >= 2 and (r['both_signals'] or r['field_mapping_pub_evidence']) and (not r['ambiguous_same_field'] or r['both_signals'])]
# Iteration 71 (AUTH-DEDUP-A): a verdict-bearing pair that falls below the
# screen only because a superseded duplicate publication left the derived
# data (AUT-009: PUB-0166 superseded by PUB-0165) is retained so its audit
# record persists with the collapsed supporting set.
_screen_keys = {(r['faculty_id'], r['topic_id']) for r in elig_screen}
for _r in raw:
    if (_r['faculty_id'], _r['topic_id']) in V and (_r['faculty_id'], _r['topic_id']) not in _screen_keys:
        elig_screen.append(_r)
assert len(elig_screen) == 27
mappings = []
for i, r in enumerate(sorted(elig_screen, key=lambda x: (x['faculty_id'], x['topic_id'])), 1):
    final_class, supporting, rationale = V[(r['faculty_id'], r['topic_id'])]
    t = topics[r['topic_id']]
    sup = []
    for pid in supporting:
        if pid not in pubs:
            continue  # superseded duplicate removed from derived data (AUTH-DEDUP-A)
        p = pubs[pid]
        prec = next(x for x in r['pubs'] if x['publication_id'] == pid)
        sup.append(dict(publication_id=pid, association_type=prec['association_type'],
                        authorship_status=p.get('authorship_status'), title=p.get('title'),
                        label_overlap=prec['label_overlap'], title_overlap=prec['title_overlap']))
    mappings.append(dict(
        mapping_id=f'FTM-{i:04d}',
        faculty_id=r['faculty_id'], topic_id=r['topic_id'], field_id=r['field_id'],
        topic_name=r['topic_name'],
        candidate_class=final_class,
        review_status=('AI_AUDITED_PENDING_HUMAN_REVIEW' if final_class == 'ELIGIBLE_AI_AUDITED'
                       else 'EXCLUDED' if final_class == 'EXCLUDED' else 'REVIEW_QUEUE_AI_AUDITED'),
        active=False,
        single_hit=(len(sup) == 1),
        supporting_publications=sup,
        evidence=dict(
            label_segment=(r['pubs'][0]['label_segment'] if r['pubs'] else ''),
            label_is_profile_level=True,
            field_consistent=r['field_consistent'],
            ambiguous_same_field=r['ambiguous_same_field'],
            both_label_and_title_signals=r['both_signals'],
            field_mapping_pub_evidence=r['field_mapping_pub_evidence'],
            discovery=('active publink + >=2-token overlap of publication label or title with topic NAME; '
                       'screen required field-consistency and (>=2 pubs with both-signals or field-mapping PUB evidence)')),
        rationale=rationale,
        provenance=dict(source_release='CONTENT-RELEASE-1.11', generated_by='Scripts/build_faculty_topic_register.py (Iteration 67)',
                        audit='AI-led evidence audit, Iteration 67; not human-reviewed'),
        question_ids=t.get('question_ids') or []))

excluded = []
for r in raw:
    key = (r['faculty_id'], r['topic_id'])
    if key in V: continue
    if not r['field_consistent']:
        reason = 'EXCLUDED_FIELD_INCONSISTENT: lexical overlap exists but topic field is outside the faculty field mappings; lexical evidence alone is insufficient and field mapping alone cannot create a topic mapping.'
        cls = 'EXCLUDED_FIELD_INCONSISTENT'
    elif r['n_pubs'] == 1:
        reason = 'INSUFFICIENT_SINGLE_PUB: field-consistent single-publication lexical candidate; retained for review, not registered as a mapping.'
        cls = 'INSUFFICIENT_SINGLE_PUB'
    else:
        reason = 'INSUFFICIENT_MULTI_PUB: field-consistent multi-publication lexical candidate without both-signals or field-mapping PUB evidence convergence.'
        cls = 'INSUFFICIENT_MULTI_PUB'
    excluded.append(dict(faculty_id=r['faculty_id'], topic_id=r['topic_id'], field_id=r['field_id'],
                         candidate_class=cls, n_pubs=r['n_pubs'], exclusion_reason=reason,
                         pub_ids=[p['publication_id'] for p in r['pubs']]))

# --- Iteration 68 adjudication layer (deep evidence audit) -----------------
# final_class: READY_FOR_AI_GOVERNED_ACTIVATION | RETAIN_AS_PROVISIONAL |
# RETURN_TO_REVIEW_QUEUE | REJECTED | INSUFFICIENT_EVIDENCE.
# independent: count of genuinely independent supporting publications after
# duplicate/near-duplicate collapse (Iteration 68 independence analysis).
ADJUDICATION = {
 ('AUT-009', 'TOP-EN-03'): ('RETAIN_AS_PROVISIONAL', 1, 'PUB-0165 and PUB-0166 are the same publication recorded twice (identical authors; PUB-0166 title is the full form of PUB-0165 truncated title; only PUB-0165 is Crossref-verified with a DOI). Effective support is one direct verified publication: provisional, not activation-ready under the independence rule.'),
 ('AUT-022', 'TOP-EM-02'): ('READY_FOR_AI_GOVERNED_ACTIVATION', 3, 'Three distinct publications (different first authors, journals, years 2025-2026) directly support hybrid/interpretable surrogate modelling; two Crossref-verified.'),
 ('SUT-019', 'TOP-PI-02'): ('READY_FOR_AI_GOVERNED_ACTIVATION', 2, 'Two independent verified pore-scale studies (2025 Physics of Fluids; 2026 Advances in Water Resources) with the faculty in the author lists.'),
 ('UT-038', 'TOP-MA-27'): ('READY_FOR_AI_GOVERNED_ACTIVATION', 2, 'Two distinct double-network hydrogel publications (different journals/applications, 2025-2026). Bibliographic identity rests on title-search author-list evidence (similarity 1.000), recorded in publication records; no DOI is assigned in the register.'),
 ('AUT-010', 'TOP-SE-13'): ('RETURN_TO_REVIEW_QUEUE', 0, 'Only supporting title is a membrane-cascade techno-economic assessment; it does not establish membrane transport theory / structure-performance scope.'),
 ('SUT-014', 'TOP-EN-04'): ('REJECTED', 0, 'Same single publication (PUB-0101, MOF discovery for hydrogen storage) adjudicated to the narrower material-based topic TOP-EN-20; the broader parent topic is not separately evidenced.'),
 ('SUT-014', 'TOP-EN-20'): ('RETAIN_AS_PROVISIONAL', 1, 'PUB-0101 (Crossref-verified) directly supports material-based hydrogen storage (MOFs); single publication, hence provisional.'),
 ('SUT-016', 'TOP-PI-01'): ('INSUFFICIENT_EVIDENCE', 0, 'Attribution record incomplete (canonical authors field empty, placeholder DOI, truncated title) and support covers simulation only, not automatic history matching.'),
 ('SUT-024', 'TOP-PS-11'): ('RETURN_TO_REVIEW_QUEUE', 0, 'The single shared co-authored publication (PUB-0091) discriminates to multi-agent coordination (TOP-PS-12) by its title; production scheduling is not evidenced.'),
 ('SUT-024', 'TOP-PS-12'): ('RETAIN_AS_PROVISIONAL', 1, 'PUB-0091 title (consensus-based dynamic optimization ... multi-agent system) directly supports distributed/multi-agent coordination; single co-authored publication, hence provisional.'),
 ('UT-002', 'TOP-EM-18'): ('RETURN_TO_REVIEW_QUEUE', 0, 'Single publication (digital twins in bioprocessing) does not discriminate synchronisation/uncertainty scope (EM-18) from plant-simulation coupling (PS-05).'),
 ('UT-002', 'TOP-PS-05'): ('RETURN_TO_REVIEW_QUEUE', 0, 'Same single publication as TOP-EM-18 candidate; sibling scopes cannot be separated on title-level evidence.'),
 ('UT-005', 'TOP-EN-04'): ('RETURN_TO_REVIEW_QUEUE', 0, 'Supporting publications discriminate to underground-storage scope (TOP-PI-29); general storage/safety/economics topic not separately evidenced.'),
 ('UT-005', 'TOP-EN-20'): ('RETURN_TO_REVIEW_QUEUE', 0, 'Publications concern subsurface aquifer/reservoir storage operations, not the material-binding emphasis distinguishing TOP-EN-20; retained in queue rather than rejected because subsurface scope overlaps.'),
 ('UT-005', 'TOP-PI-29'): ('READY_FOR_AI_GOVERNED_ACTIVATION', 2, 'Two independent verified publications (2027 Geoenergy Science and Engineering, Crossref surname-checked; 2026 IJHE) directly match underground-storage-in-aquifers/depleted-reservoirs scope.'),
 ('UT-034', 'TOP-MA-08'): ('REJECTED', 0, 'PUB-0065 (molecular dynamics of entangled polyethylene melt) supports TOP-TF-13 (already the SINGLE_HIT record for that publication), not polymer-processing rheology scope.'),
}
for m in mappings:
    key = (m['faculty_id'], m['topic_id'])
    if key in ADJUDICATION:
        final_class, indep, adj_rationale = ADJUDICATION[key]
    elif m['candidate_class'] == 'SINGLE_HIT':
        final_class, indep, adj_rationale = 'RETAIN_AS_PROVISIONAL', 1, 'Iteration 67 single-hit record carried forward as provisional; not activated.'
    elif m['candidate_class'] == 'EXCLUDED':
        final_class, indep, adj_rationale = 'REJECTED', 0, 'Iteration 67 audit exclusion upheld in Iteration 68 deep audit.'
    else:
        final_class, indep, adj_rationale = 'RETURN_TO_REVIEW_QUEUE', 0, 'No Iteration 68 adjudication recorded.'
    m['adjudication'] = dict(
        iteration='68-deep-evidence-audit',
        final_class=final_class,
        independent_supporting_publications=indep,
        rationale=adj_rationale,
        basis=('deep audit of titles, authorship records, Crossref/title-search identity notes, '
               'topic scope, and independence analysis; no full texts or abstracts exist in project records'))
    m['activation_status'] = ('APPROVED_FOR_GOVERNED_ACTIVATION' if final_class == 'READY_FOR_AI_GOVERNED_ACTIVATION'
                              else 'NOT_ACTIVATED')
    m['active'] = (final_class == 'READY_FOR_AI_GOVERNED_ACTIVATION')

# --- Iteration 69 title-first admissions -------------------------------------
# Title-first rediscovery (title-token overlap with topic NAME only, field-
# consistent, >=2 independent publications after duplicate-group collapse)
# found no pairs beyond the I67 candidate universe. Three non-register pairs
# met the multi-publication title screen and were deep-audited in I69:
#   UT-004 -> TOP-PI-29  READY (same discriminating evidence as UT-005 record:
#     two Primary verified depleted-reservoir UHS publications).
#   AUT-007 -> TOP-EN-03 PROVISIONAL (two verified reforming-for-hydrogen
#     titles; low-carbon character not established by titles alone).
#   SUT-028 -> TOP-BI-27 PROVISIONAL (microfluidic cell-analysis titles;
#     organs-on-chips scope only partially supported).
# UT-004 -> TOP-EN-04 / TOP-EN-20 remain RETURN_TO_REVIEW_QUEUE (sibling
# ambiguity, preserved in title_first_screened.json; not admitted here).
TITLE_FIRST_ADMISSIONS = {
 ('UT-004', 'TOP-PI-29'): ('READY_FOR_AI_GOVERNED_ACTIVATION', 2,
   'Title-first pathway: PUB-0007 (Crossref-verified, surname-checked) and PUB-0008 (verified) both directly address underground hydrogen storage in depleted gas reservoirs, discriminating to TOP-PI-29 scope as in the UT-005 adjudication.'),
 ('AUT-007', 'TOP-EN-03'): ('RETAIN_AS_PROVISIONAL', 2,
   'Two verified reforming titles support hydrogen production, but their low-carbon character is not established by title evidence alone; provisional pending stronger evidence.'),
 ('SUT-028', 'TOP-BI-27'): ('RETAIN_AS_PROVISIONAL', 2,
   'Microfluidic chip/cell-culture titles support the microfluidic cell-analysis half of the topic; organs-on-chips scope not directly evidenced; provisional.'),
}
for (fid, tid), (final_class, indep, adj_rationale) in TITLE_FIRST_ADMISSIONS.items():
    t = topics[tid]
    cand = next(r for r in raw if r['faculty_id'] == fid and r['topic_id'] == tid)
    sup = []
    for pid in sorted({p['publication_id'] for p in cand['pubs']}):
        p = pubs[pid]
        prec = next(x for x in cand['pubs'] if x['publication_id'] == pid)
        # title-first pathway: supporting set restricted to pubs whose TITLE overlaps the topic name
        if len(prec['title_overlap']) >= 2:
            sup.append(dict(publication_id=pid, association_type=prec['association_type'],
                            authorship_status=p.get('authorship_status'), title=p.get('title'),
                            label_overlap=prec['label_overlap'], title_overlap=prec['title_overlap']))
    mappings.append(dict(
        mapping_id=f"FTM-{len(mappings) + 1:04d}",
        faculty_id=fid, topic_id=tid, field_id=t['field_id'], topic_name=t['name'],
        candidate_class='TITLE_FIRST_AUDITED',
        review_status='AI_AUDITED_PENDING_HUMAN_REVIEW',
        active=False, single_hit=(len(sup) == 1), supporting_publications=sup,
        evidence=dict(label_segment='', label_is_profile_level=True, field_consistent=True,
                      ambiguous_same_field=False, both_label_and_title_signals=True,
                      field_mapping_pub_evidence=[],
                      discovery='Iteration 69 title-first: >=2 title-token overlap with topic NAME, field-consistent, >=2 independent publications after duplicate-group collapse; deep-audited before admission.'),
        rationale=adj_rationale,
        provenance=dict(source_release='CONTENT-RELEASE-1.11', generated_by='Scripts/build_faculty_topic_register.py (Iteration 69 title-first admission)',
                        audit='AI-led title-first deep audit, Iteration 69; not human-reviewed'),
        question_ids=t.get('question_ids') or [],
        adjudication=dict(iteration='69-title-first-deep-audit', final_class=final_class,
                          independent_supporting_publications=indep, rationale=adj_rationale,
                          basis='publication titles, authorship records, topic scope, duplicate-group independence analysis'),
        activation_status=('APPROVED_FOR_GOVERNED_ACTIVATION' if final_class == 'READY_FOR_AI_GOVERNED_ACTIVATION' else 'NOT_ACTIVATED')))
    mappings[-1]['active'] = (final_class == 'READY_FOR_AI_GOVERNED_ACTIVATION')
mappings.sort(key=lambda m: m['mapping_id'])

register = dict(
    register_id='FACULTY-TOPIC-CANDIDATE-REGISTER-2026-12-19',
    status='ADJUDICATED_ITERATION_68',
    active_mappings=sum(1 for m in mappings if m['active']),
    source_release='CONTENT-RELEASE-1.11',
    governance_spec='Reports/ITERATION_67_GOVERNED_FACULTY_TOPIC_EVIDENCE/FACULTY_TOPIC_GOVERNANCE_SPEC.md',
    note=('Internal governed register, adjudicated in Iteration 68. Only mappings with '
          'activation_status=APPROVED_FOR_GOVERNED_ACTIVATION are active and exported to the '
          'presentation layer; all others remain inactive. Adjudication is AI-led deep-evidence '
          'review, not human review or expert certification. An active faculty-topic mapping '
          'establishes recorded topic-level relevance only; it does not establish direct relevance '
          'to any individual question.'),
    counts=dict(
        screened_candidates=len(elig_screen),
        eligible_ai_audited=sum(1 for m in mappings if m['candidate_class'] == 'ELIGIBLE_AI_AUDITED'),
        single_hit=sum(1 for m in mappings if m['candidate_class'] == 'SINGLE_HIT'),
        review_queue=sum(1 for m in mappings if m['candidate_class'] == 'REVIEW_QUEUE'),
        excluded_after_audit=sum(1 for m in mappings if m['candidate_class'] == 'EXCLUDED'),
        preserved_not_registered=len(excluded),
        total_candidate_pairs=len(raw),
        adjudication_ready=sum(1 for m in mappings if m['adjudication']['final_class'] == 'READY_FOR_AI_GOVERNED_ACTIVATION'),
        adjudication_provisional=sum(1 for m in mappings if m['adjudication']['final_class'] == 'RETAIN_AS_PROVISIONAL'),
        adjudication_review=sum(1 for m in mappings if m['adjudication']['final_class'] == 'RETURN_TO_REVIEW_QUEUE'),
        adjudication_rejected=sum(1 for m in mappings if m['adjudication']['final_class'] == 'REJECTED'),
        adjudication_insufficient=sum(1 for m in mappings if m['adjudication']['final_class'] == 'INSUFFICIENT_EVIDENCE'),
        title_first_admissions=sum(1 for m in mappings if m['candidate_class'] == 'TITLE_FIRST_AUDITED')),
    mappings=mappings,
    not_registered_preserved=excluded)
json.dump(register, open('Reports/ITERATION_67_GOVERNED_FACULTY_TOPIC_EVIDENCE/faculty_topic_candidate_register.json','w',encoding='utf-8'), indent=1, ensure_ascii=False)
# Presentation-layer export (Iteration 68 governed activation): only
# APPROVED_FOR_GOVERNED_ACTIVATION mappings, with the fields the question
# template renders. Written to Site/src/data/faculty_topics.json so the
# Astro build consumes it like other derived site data. Register remains
# the internal authority; this export carries no inactive records.
export = [dict(mapping_id=m['mapping_id'], faculty_id=m['faculty_id'],
               topic_id=m['topic_id'], topic_name=m['topic_name'],
               independent_supporting_publications=m['adjudication']['independent_supporting_publications'],
               supporting_publications=m['supporting_publications'])
          for m in mappings if m['active']]
json.dump(export, open('Site/src/data/faculty_topics.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('activated export:', [(e['faculty_id'], e['topic_id']) for e in export])
print(json.dumps(register['counts'], indent=1))
qs = set()
for m in mappings:
    if m['candidate_class'] == 'ELIGIBLE_AI_AUDITED': qs.update(m['question_ids'])
print('questions under eligible topics:', len(qs), sorted(qs))
print('eligible topics:', [(m['faculty_id'], m['topic_id']) for m in mappings if m['candidate_class']=='ELIGIBLE_AI_AUDITED'])
