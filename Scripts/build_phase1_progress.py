"""Generate the Phase 1 progress register from field-document front matter.

Run: python Scripts/build_phase1_progress.py
Writes Global_Research_Taxonomy/PHASE1_PROGRESS.md.
"""
import json, os, re, glob, collections, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAX = os.path.join(ROOT, 'Data', 'taxonomy')
FLD = os.path.join(ROOT, 'Global_Research_Taxonomy', 'fields')
OUT = os.path.join(ROOT, 'Global_Research_Taxonomy', 'PHASE1_PROGRESS.md')

domains = json.load(open(os.path.join(TAX, 'domains.json'), encoding='utf-8'))
fields = json.load(open(os.path.join(TAX, 'fields.json'), encoding='utf-8'))

def front(path):
    text = open(path, encoding='utf-8').read()
    m = re.search(r'^---\s*\n(.*?)\n---', text, re.S)
    d = {}
    if m:
        for line in m.group(1).splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                d[k.strip()] = v.strip().strip('"')
    return d, len(text)

status = {}
for p in glob.glob(os.path.join(FLD, 'FLD-*.md')):
    fid = os.path.basename(p)[:-3]
    d, size = front(p)
    status[fid] = (d.get('status', 'UNKNOWN'), d.get('source_count', '?'),
                   d.get('claim_count', '?'), d.get('coverage_notes', ''), size)

lines = ['# Phase 1 Progress Register', '',
         '**Generated:** %s' % datetime.date.today().isoformat(),
         '**Taxonomy version:** 1.0 (9 domains / 67 fields)',
         '**Rule:** a field is COMPLETE only when it passes all 10 Phase 1 quality gates and has a validation-clean record. This register is generated from field-document front matter; it is not a claim of research quality by itself.', '',
         '## Overall', '']
counts = collections.Counter(v[0] for v in status.values())
lines += ['- Field documents present: %d / 67' % len(status),
          '- Status counts: %s' % dict(counts),
          '- Domains represented: %d / 9' % len({f['domain_id'] for f in fields if f['id'] in status}), '']

for d in domains:
    lines += ['## %s — %s' % (d['id'], d['name']), '',
              '| Field | Name | Status | Sources | Claims | Coverage note |',
              '|---|---|---|---:|---:|---|']
    for f in fields:
        if f['domain_id'] != d['id']:
            continue
        s, src, clm, note, size = status.get(f['id'], ('PENDING', '—', '—', 'not yet researched', 0))
        lines.append('| %s | %s | %s | %s | %s | %s |' %
                     (f['id'], f['name'], s, src, clm, note[:90]))
    lines.append('')

lines += ['## Completion rules', '',
          '1. `COMPLETE` requires: clear scope/boundaries; explained foundations and mechanisms; subfields and topics; methods distinguished from topics; technologies and industrial applications; open problems and limitations; foundational and recent literature; traceable claims; explicit uncertainty; valid IDs and relations.',
          '2. `PARTIAL` is honest and acceptable when accessible evidence is limited; the coverage note must say what is missing.',
          '3. `PENDING` means no field document has been produced yet.',
          '4. Regenerate this register after each batch and at Phase 1 close.']
open(OUT, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('wrote', OUT, '| documents:', len(status), '| statuses:', dict(counts))
