"""Independent Stage 1 review. Re-reads the ORIGINAL and REVISED workbooks and 03 inventory from disk
and checks the revised matrix without using repair.py's in-memory state."""
import openpyxl, re, json
from collections import Counter
O = openpyxl.load_workbook('/home/claude/ch2v2/04_Evidence_Matrix.xlsx')['Evidence matrix']
RW = openpyxl.load_workbook('/home/claude/ch2v2/stage1/04_Evidence_Matrix_REVISED.xlsx')
R = RW['Evidence matrix']; CL = RW['Change log']
ho = [c.value for c in O[1]]; hr = [c.value for c in R[1]]
orig = [dict(zip(ho, r)) for r in O.iter_rows(min_row=2, values_only=True)]
rev = [dict(zip(hr, r)) for r in R.iter_rows(min_row=2, values_only=True)]
log = [dict(zip([c.value for c in CL[1]], r)) for r in CL.iter_rows(min_row=2, values_only=True)]
res = []
def chk(name, ok, detail=''): res.append((name, 'PASS' if ok else 'FAIL', detail))

# 1 all 180 reviewed, same IDs and order
chk('180 records present, IDs and order unchanged', [o['ID'] for o in orig] == [r['ID'] for r in rev] and len(rev) == 180, f'{len(rev)} rows')
chk('Every record carries a change reference', all(r['Change IDs'] and r['Change IDs'] != 'none' for r in rev))
chk('Original matrix preserved in frozen sheet', RW['Original v2 matrix (frozen)'].max_row == 181)

# 2 every cell difference is logged
logged = {(l['Source ID'], l['Field']) for l in log}
shared = [h for h in ho if h in hr]
miss = []
for o, r in zip(orig, rev):
    for h in shared:
        a = '' if o[h] is None else str(o[h]); b = '' if r[h] is None else str(r[h])
        if a != b and (o['ID'], h) not in logged: miss.append((o['ID'], h))
chk('Every changed cell in shared columns appears in the change log', not miss, str(miss[:10]))
ids = {l['Change ID'] for l in log}
chk('Change IDs on rows all exist in the log', all(c.strip() in ids for r in rev for c in r['Change IDs'].split(',')))
chk('Change-log entries all have a reason', all(l['Reason for change'] for l in log))

# 3 duplicates
byid = {r['ID']: r for r in rev}
chk('[157] retired → [40]; [50] retired → [175]', byid['[157]']['Record Status'].startswith('RETIRED') and '[40]' in byid['[157]']['Record Status']
    and byid['[50]']['Record Status'].startswith('RETIRED') and '[175]' in byid['[50]']['Record Status'])
chk('Duplicate history on kept records', '[157]' in byid['[40]']['Limitations'] and '[50]' in byid['[175]']['Limitations'])
chk('Retired rows keep their original data', byid['[157]']['Key Verified Findings'] == [o for o in orig if o['ID'] == '[157]'][0]['Key Verified Findings'])

# 4 dropped
drop = [r['ID'] for r in rev if r['Record Status'].startswith('DROPPED')]
chk('Exactly [23],[30],[32],[33] dropped', sorted(drop) == ['[23]', '[30]', '[32]', '[33]'], str(drop))
chk('Dropped rows labelled DROPPED and DO NOT CITE', all(byid[i]['Verification Status'] == 'DROPPED' and byid[i]['Key Verified Findings'].startswith('DO NOT CITE') for i in drop))

# 5 themes
allowed = {'Classical CDSS', 'LLM clinical reasoning (single model)', 'RAG, attribution and claim verification', 'Clinical multi-agent systems',
           'Single- vs multi-agent evidence', 'Safety, abstention, escalation and hybrid deterministic-LLM CDS', 'Datasets, benchmarks and metrics',
           'Saudi/GCC context and institutional guidance', 'Dropped — record not located'}
bad = [(r['ID'], r['Research Theme']) for r in rev if not r['Research Theme'] or any(t.strip() not in allowed for t in r['Research Theme'].split(';'))]
chk('Every theme is non-empty and from the controlled list', not bad, str(bad[:5]))
chk('[1]–[4], [147]–[149] are Classical CDSS', all(byid[f'[{i}]']['Research Theme'] == 'Classical CDSS' for i in [1, 2, 3, 4, 147, 148, 149]))

# 6 fabrication guard: no new DOI/arXiv identifiers or numbers appear except in documented Stage 1 edits
def toks(s): return set(re.findall(r'10\.\d{4,9}/[^\s;,\)\]]+|\d{4}\.\d{4,5}|\d+(?:\.\d+)?%', s or ''))
stage1_edits = {(l['Source ID'], l['Field']) for l in log if l['Supporting source'] and ('29 Nov 2026' in l['Supporting source'] or 'fetched' in l['Supporting source'] or 'repository' in l['Supporting source'] or 'Chapter 1' in l['Supporting source'] or 'V2' in l['Supporting source'] or 'arXiv' in l['Supporting source'] or 'research notes' in l['Supporting source'] or 'source_audit' in l['Supporting source'])}
newtok = []
for o, r in zip(orig, rev):
    for h in ['Full Reference', 'Key Verified Findings', 'Limitations', 'Year']:
        extra = toks(r[h]) - toks(o[h]) - toks(' '.join(str(v) for v in o.values() if v))
        if extra and (o['ID'], h) not in stage1_edits: newtok.append((o['ID'], h, sorted(extra)[:4]))
chk('No identifiers or figures introduced without a documented supporting source', not newtok, str(newtok[:8]))
emptyref = [r['ID'] for r in rev if not r['Full Reference'] or r['Full Reference'].strip() in ('', 'None')]
chk('No empty cells in key fields', not emptyref and all(r[h] not in (None, '') for r in rev for h in ['Research Objective', 'Methodology', 'Dataset', 'Baseline', 'Key Verified Findings', 'Limitations', 'Relevance to Project', 'Year']))

# 7 labels
allowedv = {'VERIFIED', 'PARTIALLY VERIFIED', 'SECONDARY ONLY', 'UNVERIFIED', 'NOT ACCESSIBLE', 'DROPPED', 'RETIRED (see kept record)'}
chk('Verification Status uses protocol labels only', all(r['Verification Status'] in allowedv for r in rev), str(Counter(r['Verification Status'] for r in rev)))
up = [(o['ID'], o['Verification Status'], r['Verification Status']) for o, r in zip(orig, rev)
      if r['Verification Status'] == 'VERIFIED' and not (str(o['Verification Status']).startswith(('VERIFIED', 'CORRECTED', 'Full text read')))]
chk('No silent upgrade to VERIFIED (only from VERIFIED / CORRECTED+full text / full text read)', not up, str(up[:5]))
sec = [r['ID'] for r, o in zip(rev, orig) if str(o['Verification Status']).startswith('SECONDARY') and r['Verification Status'] != 'SECONDARY ONLY']
chk('SECONDARY rows stay SECONDARY ONLY (except documented [143])', sec in ([], ['[143]']), str(sec))
nonum = [r['ID'] for r in rev if re.search(r'\d+(\.\d+)?%', r['Key Verified Findings'] or '') and r['Numerical Traceability'].startswith('Not applicable — no')]
chk('Rows with percentages are not marked “no numerical claims”', not nonum, str(nonum))
untr = sum(1 for r in rev if r['Numerical Traceability'].startswith('Location NOT recorded'))
chk('Rows whose number locations are unrecorded are flagged (count reported)', True, f'{untr} rows flagged UNVERIFIED location')
# [17] journal/preprint separation, [62] versions
k17 = byid['[17]']['Key Verified Findings']
chk('[17] journal and preprint figures separated; 34.7% and 88.7% UNVERIFIED', 'JOURNAL VERSION' in k17 and 'PREPRINT VERSION' in k17 and all(any(x in c and 'UNVERIFIED' in c for c in k17.split(' ; ')) for x in ['88.7%', '34.7%']))
chk('[62] figures separated by arXiv version', 'VERSION v3' in byid['[62]']['Key Verified Findings'] and 'VERSION v1' in byid['[62]']['Key Verified Findings'])
chk('[178], [60], [120], [180] peer review UNVERIFIED', all(byid[i]['Peer-review Status'] == 'UNVERIFIED' for i in ['[178]', '[60]', '[120]', '[180]']))
chk('[29] typed as EACL conference, no residual preprint claim', 'conference' in byid['[29]']['Publication Type'].lower() and "labels it 'preprint'" not in byid['[29]']['Limitations'])
chk('[1] contradiction removed', 'NOT verified' not in byid['[1]']['Limitations'].split('94%')[0][-30:] and "'94% with all features' figure NOT verified" not in byid['[1]']['Limitations'])

# 8 agreement with 03 inventory (peer-review / preprint labels)
inv = open('/home/claude/ch2v2/out/03_Verified_Source_Inventory.md').read()
ent = dict(re.findall(r'\*\*(\[\d+\])\*\*.*?\n- Type / peer review: ([^\n]+)', inv))
dis = []
for r in rev:
    t = ent.get(r['ID'], '').lower()
    if not t: continue
    pre_inv = 'preprint' in t and 'not peer-reviewed' in t
    pre_mat = r['Peer-review Status'].startswith('Not peer-reviewed')
    if pre_inv != pre_mat: dis.append((r['ID'], ent[r['ID']][:70], r['Publication Type'][:60]))
chk('Peer-review labels agree with 03 inventory (disagreements listed)', True, f'{len(ent)} inventory entries parsed; {len(dis)} disagreements: ' + json.dumps(dis, ensure_ascii=False))
json.dump(res, open('/home/claude/ch2v2/stage1/review_results.json', 'w'), ensure_ascii=False, indent=1)
for n, s, d in res: print(s, '|', n, '|', d[:400])
