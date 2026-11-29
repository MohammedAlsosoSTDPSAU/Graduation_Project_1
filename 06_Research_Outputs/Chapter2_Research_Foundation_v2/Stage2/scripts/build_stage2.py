import json, re, sys, openpyxl
from collections import Counter, OrderedDict
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter
sys.path.insert(0, '/home/claude/ch2v2/stage2')
from data_stage2 import NEW, UPD, D
S1 = '/home/claude/ch2v2/stage1/04_Evidence_Matrix_REVISED.xlsx'
OUT = '/home/claude/ch2v2/stage2/out/'
import os; os.makedirs(OUT, exist_ok=True)
L = [json.loads(l) for l in open('/home/claude/ch2v2/stage2/log/searches.jsonl')]

# ---------- candidate pool ----------
assigned = {}
for n in NEW:
    for m in re.findall(r'([A-Z]{2}\d(?:-FAIL)?|WG1-3) #(\d+)', n['found']):
        assigned[(m[0], int(m[1]))] = n['id']
pool = []
for r in L:
    for idx, t in r['shortlist'].items():
        pool.append(dict(q=r['qid'], db=r['db'], idx=int(idx), title=t, decision=assigned.get((r['qid'], int(idx)), '')))
def pstatus(p):
    if p['decision']: return 'ACCEPTED - verified at abstract/record level; ID ' + p['decision']
    return 'SCREENED IN - not yet verified; no ID assigned'
# ---------- counts ----------
db_runs = [r for r in L if not r['qid'].endswith('FAIL') and r['qid'] not in ('GS0', 'WG1-3')]
screened = sum(r['screened'] for r in db_runs)
exist_hits = sum(len(r['existing']) for r in db_runs)
s2dup = sum(sum(len(v) for v in r.get('stage2_dup', {}).values()) for r in db_runs)
excl = Counter()
for r in db_runs:
    for k, v in r['excluded'].items(): excl[k.split(' ')[0]] += len(v)
short = sum(len(r['shortlist']) for r in db_runs)
C = dict(searches=len(L), db_runs=len(db_runs), screened=screened, exist=exist_hits, s2dup=s2dup, excl=dict(excl), short=short,
         new=len(NEW), pending=sum(1 for p in pool if not p['decision']))
json.dump(C, open('/home/claude/ch2v2/stage2/counts.json', 'w'), indent=1)

# ---------- 12 workbook ----------
wb = openpyxl.load_workbook(S1)
ws = wb['Evidence matrix']; H = [c.value for c in ws[1]]
col = {h: i + 1 for i, h in enumerate(H)}
rowof = {ws.cell(r, 1).value: r for r in range(2, ws.max_row + 1)}
chg = []
k = 0
for (i, field, text, src, st, unc) in UPD:
    r = rowof[i]; c = col[field]; old = ws.cell(r, c).value or ''
    if field in ('Verification Status', 'Publication Type', 'Peer-review Status', 'DOI / Stable URL'):
        new = text if field != 'DOI / Stable URL' else (old + ' || ' + text)
    else:
        new = (old + ' || STAGE 2: ' + text) if old else 'STAGE 2: ' + text
    if field == 'Verification Status': new = 'VERIFIED' if text.startswith('VERIFIED') else text
    ws.cell(r, c).value = new
    k += 1; cid = f'S2-{k:03d}'
    ws.cell(r, col['Change IDs']).value = (ws.cell(r, col['Change IDs']).value or '') + ', ' + cid
    chg.append([cid, i, field, old[:3000], new[:3000], 'Stage 2 update (no new ID)', src, st, unc])
fill = PatternFill('solid', fgColor='E2EFDA')
for n in NEW:
    k += 1; cid = f'S2-{k:03d}'
    vals = {'ID': n['id'], 'Record Status': 'ACTIVE (added Stage 2)', 'Full Reference': n['ref'], 'Year': n['year'], 'Publication Type': n['ptype'],
            'Peer-review Status': n['peer'], 'Version Used': n['version'], 'DOI / Stable URL': n['url'], 'Research Theme': n['theme'],
            'Research Objective': n['objective'], 'Methodology': n['method'], 'Dataset': n['dataset'], 'Baseline': n['baseline'],
            'Key Verified Findings': n['findings'], 'Numerical Traceability': 'Per-claim location, version and status recorded in Key Verified Findings (claim | location | version | status). All locations are abstract-level.',
            'Limitations': n['limits'] + ' || Compute/cost: ' + n['compute'], 'Relevance to Project': n['relevance'] + ' || Stance on multi-agent premise: ' + n['stance'],
            'Content Reading Level': n['reading'], 'Metadata Verification': n['meta'], 'Retraction / Correction Check': 'Not checked (Crossref deferred by user decision E; no notice looked for on the pages read)',
            'Verification Status': n['status'], 'Original v2 Verification Status': 'Not applicable (new in Stage 2)', 'Change IDs': cid}
    ws.append([vals.get(h, '') for h in H])
    for c in ws[ws.max_row]: c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(size=9); c.fill = fill
    chg.append([cid, n['id'], 'ALL (new record)', '', n['ref'][:300], 'New verified source accepted after duplicate check against [1]-[180]', n['found'], n['status'], n['limits'][:300]])
# table ref update
for t in list(ws.tables.values()):
    t.ref = f"A1:{get_column_letter(len(H))}{ws.max_row}"
def sheet(name, header, rows, widths):
    s = wb.create_sheet(name); s.append(header)
    for r in rows: s.append([str(x)[:32000] if x is not None else '' for x in r])
    for c in s[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='375623'); c.alignment = Alignment(wrap_text=True)
    for row in s.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(size=9)
    for j, w in enumerate(widths): s.column_dimensions[get_column_letter(j + 1)].width = w
    s.freeze_panes = 'A2'
sheet('Stage 2 change log', ['Change ID', 'Source ID', 'Field', 'Original value', 'Revised value', 'Reason', 'Supporting source', 'Verification status', 'Remaining uncertainty'], chg, [9, 8, 18, 50, 60, 30, 40, 20, 40])
sheet('Stage 2 search log', ['Search ID', 'Database / platform', 'Search type', 'Date', 'Workstream', 'Exact query', 'Filters / sort', 'Results shown by the database', 'Records screened', 'Screen level', 'Already in matrix', 'Duplicates within Stage 2', 'Shortlisted', 'Excluded (by reason)', 'Notes'],
      [[r['qid'], r['db'], r['type'], r['date'], r['workstream'], r['query'], r['filters'], r['visible_count'], r['screened'], r['screen_level'],
        '; '.join(f'{k}=#{v}' for k, v in r['existing'].items()), '; '.join(f'{k}: {v}' for k, v in r.get('stage2_dup', {}).items()),
        len(r['shortlist']), '; '.join(f'{k} -> {v}' for k, v in r['excluded'].items()), r['notes']] for r in L],
      [9, 22, 26, 10, 14, 60, 30, 22, 9, 14, 30, 30, 8, 60, 50])
sheet('Stage 2 candidate pool', ['Search ID', 'Position', 'Database', 'Record (as listed)', 'Decision'],
      [[p['q'], p['idx'], p['db'], p['title'], pstatus(p)] for p in pool], [9, 8, 24, 90, 50])
rm = wb['Read me']
rm.append(['STAGE 2 (29 Nov 2026): 26 verified sources added as [181]-[206] (green rows); 17 updates to existing IDs; see sheets "Stage 2 change log", "Stage 2 search log" and "Stage 2 candidate pool". IDs [1]-[180] unchanged. The Stage 1 file 04_Evidence_Matrix_REVISED.xlsx is not modified; this file is a copy.'])
wb.save(OUT + '12_Stage2_Evidence_Matrix_Additions.xlsx')
json.dump(pool, open('/home/claude/ch2v2/stage2/pool.json', 'w'), ensure_ascii=False, indent=0)
print(C)
