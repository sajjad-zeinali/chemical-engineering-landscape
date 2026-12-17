"""Phase 1: build the structured taxonomy baseline from the approved design document.

Reads GLOBAL_CHE_TAXONOMY_DESIGN.md and emits versioned JSON records.
Run: python Scripts/build_taxonomy_baseline.py
Writes only inside this project. Idempotent.
"""
import json, re, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(ROOT, 'GLOBAL_CHE_TAXONOMY_DESIGN.md')
OUT = os.path.join(ROOT, 'Data', 'taxonomy')
CFG = os.path.join(ROOT, 'Data', 'config')
os.makedirs(OUT, exist_ok=True)
os.makedirs(CFG, exist_ok=True)

text = open(DOC, encoding='utf-8').read()

# --- Domains: headings "### DOM-XX — Name" ---
domains = []
for m in re.finditer(r'^### (DOM-[A-Z]+) — (.+)$', text, re.M):
    domains.append({'id': m.group(1), 'name': m.group(2).strip(), 'taxonomy_version': '1.0'})

# --- Fields: table rows beginning "| FLD-XXX-NN Name |" ---
def split_top(s):
    parts, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur.strip())
            cur = ''
        else:
            cur += ch
    if cur.strip():
        parts.append(cur.strip())
    return parts

fields = []
for line in text.splitlines():
    if not re.match(r'^\|\s*FLD-[A-Z]+-\d+', line):
        continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if len(cells) < 3:
        continue
    first = cells[0]
    m = re.match(r'(FLD-([A-Z]+)-(\d+))\s+(.+)', first)
    if not m:
        continue
    fid, dom_prefix, num, name = m.groups()
    dom_id = 'DOM-' + dom_prefix
    if dom_id not in [d['id'] for d in domains]:
        continue
    subs = []
    for i, s in enumerate(split_top(cells[2]), 1):
        s = s.strip()
        if not s:
            continue
        subs.append({'id': 'SUB-%s-%s-%02d' % (dom_prefix, num, i),
                     'name': s, 'field_id': fid})
    fields.append({
        'id': fid,
        'name': name.strip(),
        'domain_id': dom_id,
        'scope_design': cells[1],
        'indicative_subfields': subs,
        'taxonomy_version': '1.0',
        'status': 'BASELINE',
    })

# --- Controlled vocabularies from section 5 ---
def vocab_line(label):
    m = re.search(r'^- \*\*' + label + r'[^\n]*:\*\* (.+)$', text, re.M)
    return m.group(1).strip() if m else ''

methods_raw = vocab_line('Methods')
tech_raw = vocab_line('Technologies')
proc_raw = vocab_line('Industrial processes')
app_raw = vocab_line('Applications')

def parse_methods(raw):
    out = []
    kindmap = {'computational': 'computational', 'computational/theoretical': 'theoretical',
               'analytical/statistical': 'analytical', 'data-driven': 'data-driven',
               'experimental': 'experimental', 'analytical/engineering': 'analytical'}
    for chunk in re.split(r';\s*(?=[A-Z])', raw):
        if '(' not in chunk:
            continue
        names, kind = chunk.split('(', 1)
        kind = kind.rstrip(').').strip()
        canonical = kindmap.get(kind, 'other')
        for n in names.split(','):
            n = n.strip()
            if n:
                out.append({'id': 'MTH-%03d' % (len(out) + 1), 'name': n, 'kind': canonical})
    return out

def parse_simple(raw, prefix):
    return [{'id': '%s-%03d' % (prefix, i), 'name': n.strip()}
            for i, n in enumerate([x.strip() for x in raw.split(',') if x.strip()], 1)]

vocab = {
    'version': '1.0',
    'generated': datetime.date.today().isoformat(),
    'methods': parse_methods(methods_raw),
    'technologies': parse_simple(tech_raw, 'TEC'),
    'processes': parse_simple(proc_raw, 'PRC'),
    'applications': parse_simple(app_raw, 'APP'),
    'scales': ['molecular', 'pore', 'particle', 'equipment', 'plant', 'supply-chain', 'societal'],
    'note': 'MTH/TEC/PRC/APP are cross-cutting dimensions, not fields. Additions require a canonical name, aliases and a source.',
}

version = {
    'taxonomy_version': '1.0',
    'baseline_date': datetime.date.today().isoformat(),
    'domains': len(domains),
    'fields': len(fields),
    'reserved_not_active': ['FLD-PI-09'],
    'q2_decision': ('Adjacent disciplines included only where chemical engineering is central. '
                    'Nuclear chemical-processing topics are placed inside existing fields '
                    '(separation/purification FLD-SE-02/04/05, waste treatment FLD-EN-07/08, '
                    'bulk/minerals FLD-PI-08); no standalone nuclear field activated.'),
    'source_document': 'GLOBAL_CHE_TAXONOMY_DESIGN.md',
}

for path, obj in [
    (os.path.join(OUT, 'domains.json'), domains),
    (os.path.join(OUT, 'fields.json'), fields),
    (os.path.join(CFG, 'vocabularies.json'), vocab),
    (os.path.join(OUT, 'version.json'), version),
]:
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')

print('domains:', len(domains), 'fields:', len(fields),
      'subfields:', sum(len(x['indicative_subfields']) for x in fields))
print('methods:', len(vocab['methods']), 'technologies:', len(vocab['technologies']),
      'processes:', len(vocab['processes']), 'applications:', len(vocab['applications']))
