"""Merge per-domain Phase 1 registries into project-level registries.

Reads Data/registry/*_<DOM>.json / .jsonl and Data/taxonomy/topics_<DOM>.json,
plus cross-reference tables in field documents. Writes merged files.
Run: python Scripts/merge_phase1_registries.py
"""
import json, os, re, glob, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'Data', 'registry')
TAX = os.path.join(ROOT, 'Data', 'taxonomy')
FLD = os.path.join(ROOT, 'Global_Research_Taxonomy', 'fields')
REP = os.path.join(ROOT, 'Reports')
os.makedirs(REG, exist_ok=True)
os.makedirs(REP, exist_ok=True)

def load_json(path):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as e:
        print('BAD JSON', path, e)
        return []

def load_jsonl(path):
    out = []
    if not os.path.exists(path):
        return out
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError as e:
            print('BAD JSONL', path, 'line', n, e)
    return out

sources, claims, topics, questions = [], [], [], []
for path in sorted(glob.glob(os.path.join(REG, 'sources_*.json'))):
    sources += load_json(path)
for path in sorted(glob.glob(os.path.join(REG, 'claims_*.jsonl'))):
    claims += load_jsonl(path)
for path in sorted(glob.glob(os.path.join(TAX, 'topics_*.json'))):
    obj = load_json(path)
    if isinstance(obj, dict):
        obj = obj.get('topics', []) + obj.get('questions', [])
    for item in obj:
        (questions if str(item.get('id', '')).startswith('QST-') else topics).append(item)

def dedupe(items, key):
    seen, out = set(), []
    for it in items:
        k = it.get(key)
        if k in seen:
            continue
        seen.add(k)
        out.append(it)
    return out

sources = dedupe(sources, 'id')
claims = dedupe(claims, 'id')
topics = dedupe(topics, 'id')
questions = dedupe(questions, 'id')

# --- relations from field-document cross-reference tables ---
relations = []
seen_rel = set()
for path in sorted(glob.glob(os.path.join(FLD, 'FLD-*.md'))):
    fid = os.path.basename(path)[:-3]
    text = open(path, encoding='utf-8').read()
    for line in text.splitlines():
        if not line.strip().startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 2:
            continue
        target_cell = re.sub(r'`', '', cells[0])
        rel = re.sub(r'`', '', cells[1])
        if rel not in ('related_to', 'subset_of', 'uses_method', 'employs_technology',
                       'implemented_as', 'serves_application', 'cross_link', 'related'):
            continue
        targets = re.findall(
            r'(?:FLD|SUB|TOP|QST)-[A-Z]{2}-\d{2}(?:-\d{2})?|(?:MTH|TEC|PRC|APP)-\d{3}',
            target_cell)
        for target in targets:
            key = (fid, rel, target)
            if key in seen_rel:
                continue
            seen_rel.add(key)
            relations.append({'from_id': fid, 'relation': rel, 'to_id': target,
                              'evidence': [], 'confidence': 'DOCUMENTED',
                              'notes': 'Extracted from field document cross-reference table'})

def dump(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(os.path.basename(path), len(obj))

def dump_jsonl(path, items):
    with open(path, 'w', encoding='utf-8') as f:
        for item in items:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
    print(os.path.basename(path), len(items))

dump(os.path.join(REG, 'sources.json'), sources)
dump_jsonl(os.path.join(REG, 'claims.jsonl'), claims)
dump(os.path.join(TAX, 'topics.json'), topics)
dump(os.path.join(TAX, 'questions.json'), questions)
dump_jsonl(os.path.join(REG, 'relations.jsonl'), relations)

manifest = {
    'generated': datetime.date.today().isoformat(),
    'sources': len(sources), 'claims': len(claims), 'topics': len(topics),
    'questions': len(questions), 'relations': len(relations),
    'source_tiers': {t: sum(1 for s in sources if s.get('tier') == t)
                     for t in sorted(set(str(s.get('tier')) for s in sources))},
    'claim_types': {t: sum(1 for c in claims if c.get('claim_type') == t)
                    for t in sorted(set(str(c.get('claim_type')) for c in claims))},
}
dump(os.path.join(REP, 'PHASE1_REGISTRY_MANIFEST.json'), manifest)
