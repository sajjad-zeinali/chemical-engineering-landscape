"""Phase 1 validation: schema, references, coverage, traceability, leakage.

Run: python Scripts/validate_phase1.py
Writes Reports/PHASE1_VALIDATION_REPORT.md. Read-only except the report.
"""
import json, os, re, glob, collections, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAX = os.path.join(ROOT, 'Data', 'taxonomy')
REG = os.path.join(ROOT, 'Data', 'registry')
CFG = os.path.join(ROOT, 'Data', 'config')
FLD = os.path.join(ROOT, 'Global_Research_Taxonomy', 'fields')
REP = os.path.join(ROOT, 'Reports')

def load_json(path, default=None):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default if default is not None else []

def load_jsonl(path):
    out = []
    if not os.path.exists(path):
        return out
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        if line.strip():
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                out.append({'_bad_line': n})
    return out

domains = load_json(os.path.join(TAX, 'domains.json'))
fields = load_json(os.path.join(TAX, 'fields.json'))
vocab = load_json(os.path.join(CFG, 'vocabularies.json'), {})
sources = load_json(os.path.join(REG, 'sources.json'))
claims = load_jsonl(os.path.join(REG, 'claims.jsonl'))
relations = load_jsonl(os.path.join(REG, 'relations.jsonl'))

errors, warnings = [], []
field_ids = {f['id'] for f in fields}
domain_ids = {d['id'] for d in domains}
source_ids = {s.get('id') for s in sources}
claim_ids = {c.get('id') for c in claims}
valid_claim_types = {'VERIFIED_FACT', 'QUANTITATIVE_EXTRACTED', 'DERIVED',
                     'INTERPRETATION', 'ASSUMPTION', 'UNCERTAIN'}
valid_tiers = {'S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8'}

# ---- taxonomy integrity ----
if len(fields) != 67:
    errors.append('Expected 67 fields, found %d' % len(fields))
if len(domains) != 9:
    errors.append('Expected 9 domains, found %d' % len(domains))
for f in fields:
    if f.get('domain_id') not in domain_ids:
        errors.append('%s has invalid domain_id %s' % (f['id'], f.get('domain_id')))
    subids = [s['id'] for s in f.get('indicative_subfields', [])]
    if len(subids) != len(set(subids)):
        errors.append('%s has duplicate subfield IDs' % f['id'])

# ---- source integrity ----
for s in sources:
    for k in ('id', 'tier', 'title', 'year', 'doi', 'url', 'access_date', 'fields'):
        if k not in s:
            warnings.append('Source %s missing %s' % (s.get('id'), k))
    if s.get('tier') not in valid_tiers:
        errors.append('Source %s invalid tier %s' % (s.get('id'), s.get('tier')))
    if s.get('doi') is None:
        errors.append('Source %s has no doi field' % s.get('id'))

# ---- claim integrity ----
for c in claims:
    if c.get('claim_type') not in valid_claim_types:
        errors.append('Claim %s invalid claim_type %s' % (c.get('id'), c.get('claim_type')))
    for sid in c.get('source_ids', []):
        if sid not in source_ids:
            errors.append('Claim %s references missing source %s' % (c.get('id'), sid))
    if c.get('target_id') and c['target_id'] not in field_ids and not re.match(r'^(TOP|QST|SUB)-', str(c['target_id'])):
        warnings.append('Claim %s target %s not in field registry' % (c.get('id'), c.get('target_id')))

# ---- relations ----
for r in relations:
    for key in ('from_id', 'to_id'):
        if r.get(key) not in field_ids and not re.match(r'^(TOP|QST|SUB|MTH|TEC|PRC|APP)-', str(r.get(key))):
            warnings.append('Relation %s -> %s has unregistered endpoint' % (r.get('from_id'), r.get('to_id')))

# ---- field documents ----
required_sections = {
    'A': r'Overview and scope', 'B': r'Scientific and engineering foundations',
    'C': r'Subfields and research topics', 'D': r'Research methods',
    'E': r'Technologies and engineering systems', 'F': r'Industrial applications',
    'G': r'Current research and open problems', 'H': r'Recent developments',
    'I': r'Learning and literature pathway',
}
leak_terms = ['Preliminary Relevance', 'Priority Tier', 'Initial Shortlist',
              'admission probability', 'supervision capacity', 'Phase 3 score', 'Overall Score']
status_counts = collections.Counter()
files = sorted(glob.glob(os.path.join(FLD, 'FLD-*.md')))
doc_ids = {os.path.basename(p)[:-3] for p in files}
for fid in sorted(field_ids - doc_ids):
    warnings.append('No field document for %s' % fid)
for fid in sorted(doc_ids - field_ids):
    errors.append('Field document with unknown ID %s' % fid)

for path in files:
    fid = os.path.basename(path)[:-3]
    text = open(path, encoding='utf-8').read()
    fm = re.search(r'^---\s*\n(.*?)\n---', text, re.S)
    if not fm:
        errors.append('%s missing YAML front matter' % fid)
        continue
    front = fm.group(1)
    st = re.search(r'^status:\s*(\S+)', front, re.M)
    status_counts[st.group(1) if st else 'MISSING'] += 1
    if st and st.group(1) not in ('COMPLETE', 'PARTIAL'):
        errors.append('%s invalid status %s' % (fid, st.group(1)))
    if not re.search(r'^taxonomy_version:\s*"?1\.0"?', front, re.M):
        errors.append('%s missing taxonomy_version 1.0' % fid)
    if not re.search(r'^source_count:\s*\d+', front, re.M):
        warnings.append('%s missing source_count' % fid)
    if not re.search(r'^claim_count:\s*\d+', front, re.M):
        warnings.append('%s missing claim_count' % fid)
    body = text[fm.end():]
    for key, pattern in required_sections.items():
        if not re.search(pattern, body, re.I):
            errors.append('%s missing section %s (%s)' % (fid, key, pattern))
    for clm in set(re.findall(r'\[CLM-([A-Z]+)(\d+)\]', body)):
        full = 'CLM-' + clm[0] + clm[1]
        if full not in claim_ids:
            errors.append('%s references unresolved %s' % (fid, full))
    for term in leak_terms:
        if term.lower() in text.lower():
            errors.append('%s contains personalization term: %s' % (fid, term))
    if 'NO_CITABLE_DATA_FOUND' not in text and len(body) < 2500:
        warnings.append('%s is short (%d chars) and has no evidence-limitation note' % (fid, len(body)))

# ---- coverage ----
for d in domains:
    n = sum(1 for f in fields if f['domain_id'] == d['id'])
    m = sum(1 for fid in doc_ids if fid.startswith('FLD-' + d['id'].replace('DOM-', '') + '-'))
    if m == 0:
        errors.append('Domain %s has no field documents' % d['id'])

lines = [
    '# Phase 1 Validation Report', '',
    '**Generated:** %s' % datetime.date.today().isoformat(),
    '**Taxonomy:** %d domains / %d fields / %d indicative subfields' %
        (len(domains), len(fields), sum(len(f.get('indicative_subfields', [])) for f in fields)), '',
    '## Counts', '',
    '- Field documents: %d / %d' % (len(files), len(fields)),
    '- Sources: %d distinct IDs' % len(source_ids),
    '- Claims: %d claim-to-source records' % len(claims),
    '- Topics: %d; Questions: %d; Relations: %d' % (
        len(load_json(os.path.join(TAX, 'topics.json'))),
        len(load_json(os.path.join(TAX, 'questions.json'))), len(relations)),
    '- Field status: %s' % dict(status_counts), '',
    '## Errors (%d)' % len(errors), '',
]
lines += ['- ' + e for e in errors[:200]] or ['- None']
lines += ['', '## Warnings (%d)' % len(warnings), '']
lines += ['- ' + w for w in warnings[:200]] or ['- None']
lines += ['', '## Verdict', '',
          'PASS' if not errors else 'FAIL — resolve listed errors before marking Phase 1 complete']
open(os.path.join(REP, 'PHASE1_VALIDATION_REPORT.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('errors:', len(errors), 'warnings:', len(warnings), 'field docs:', len(files),
      'sources:', len(source_ids), 'claims:', len(claims))
print('statuses:', dict(status_counts))
