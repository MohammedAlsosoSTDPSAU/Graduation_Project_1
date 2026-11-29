"""Independent QC of Stage 2 deliverables. Reads output files from disk only."""
import openpyxl, re, json, glob
O = '/home/claude/ch2v2/stage2/out/'
W1 = openpyxl.load_workbook('/home/claude/ch2v2/stage1/04_Evidence_Matrix_REVISED.xlsx')['Evidence matrix']
W2b = openpyxl.load_workbook(O + '12_Stage2_Evidence_Matrix_Additions.xlsx'); W2 = W2b['Evidence matrix']
h = [c.value for c in W2[1]]
r1 = [dict(zip(h, r)) for r in W1.iter_rows(min_row=2, values_only=True)]
r2 = [dict(zip(h, r)) for r in W2.iter_rows(min_row=2, values_only=True)]
md = {f.split('/')[-1]: open(f).read() for f in glob.glob(O + '*.md')}
L = [json.loads(l) for l in open('/home/claude/ch2v2/stage2/log/searches.jsonl')]
res = []
def chk(n, ok, d=''): res.append((n, 'PASS' if ok else 'FAIL', d))
ids1 = [r['ID'] for r in r1]; ids2 = [r['ID'] for r in r2]
chk('IDs [1]-[180] unchanged and in order', ids2[:180] == ids1)
new = ids2[180:]
chk('New IDs are [181]-[206], consecutive, unique', new == [f'[{i}]' for i in range(181, 207)], str(new[:3]) + '...' + str(new[-1:]))
chk('Frozen original sheet still present', 'Original v2 matrix (frozen)' in W2b.sheetnames)
# dedupe: identifiers of new rows absent from [1]-[180]
blob1 = ' '.join(' '.join(str(v) for v in r.values() if v) for r in r1).lower()
dups = []
for r in r2[180:]:
    for t in re.findall(r'10\.\d{4,9}/[^\s;,\)\]]+|\d{4}\.\d{4,5}', r['Full Reference'] + ' ' + r['DOI / Stable URL']):
        if t.lower().rstrip('.') in blob1: dups.append((r['ID'], t))
chk('No new source duplicates an identifier in [1]-[180]', not dups, str(dups))
# titles
def tkey(s):
    m = re.search(r'"([^"]{15,})', s or ''); return re.sub(r'[^a-z0-9]', '', (m.group(1) if m else '').lower())[:40]
t1 = {tkey(r['Full Reference']) for r in r1}
tdup = [r['ID'] for r in r2[180:] if tkey(r['Full Reference']) and tkey(r['Full Reference']) in t1]
chk('No new source duplicates a title in [1]-[180]', not tdup, str(tdup))
# existing rows changed only where an update was declared
cl = [dict(zip([c.value for c in W2b['Stage 2 change log'][1]], r)) for r in W2b['Stage 2 change log'].iter_rows(min_row=2, values_only=True)]
declared = {(c['Source ID'], c['Field']) for c in cl}
undeclared = [(a['ID'], k) for a, b in zip(r1, r2[:180]) for k in h if k != 'Change IDs' and (a[k] or '') != (b[k] or '') and (a['ID'], k) not in declared]
chk('Every change to an existing row is in the Stage 2 change log', not undeclared, str(undeclared[:5]))
# labels
allowed = {'VERIFIED', 'PARTIALLY VERIFIED', 'SECONDARY ONLY', 'UNVERIFIED', 'DROPPED', 'RETIRED (see kept record)', 'NOT ACCESSIBLE'}
chk('All rows use protocol verification labels', all(r['Verification Status'] in allowed for r in r2), str({r['Verification Status'] for r in r2} - allowed))
up = [r['ID'] for r in r2[180:] if r['Verification Status'] == 'VERIFIED']
chk('No abstract-only new source labelled VERIFIED', not up, str(up))
pre = [r['ID'] for r in r2[180:] if 'arxiv.org' in r['DOI / Stable URL'] and r['Peer-review Status'].startswith('Peer-reviewed')]
chk('arXiv-only new sources are not labelled peer-reviewed', not pre, str(pre))
loc = [r['ID'] for r in r2[180:] if re.search(r'\d', r['Key Verified Findings']) and r['Key Verified Findings'].count('|') < 3]
chk('Every new numeric finding carries location | version | status', not loc, str(loc))
# cross-file ID consistency
retired = {'[23]', '[30]', '[32]', '[33]', '[50]', '[157]'}
valid = set(ids2)
bad = {}
for f in ['11_Stage2_New_Source_Inventory.md', '13_Stage2_Comparative_Analysis.md', '14_Stage2_Research_Gaps_Update.md', '15_Stage2_Project_Implications.md', '16_Stage2_Unresolved_Issues.md']:
    cited = set(re.findall(r'\[(\d{1,3})\]', md[f]))
    b = [c for c in cited if f'[{c}]' not in valid or f'[{c}]' in retired]
    if b: bad[f] = b
chk('All IDs cited in 11, 13-16 exist and are not retired/dropped', not bad, str(bad))
miss11 = [i for i in new if i not in md['11_Stage2_New_Source_Inventory.md']]
chk('Every new ID is described in 11', not miss11, str(miss11))
# numbers in 13/14 traceable to 11 or workbook
src = md['11_Stage2_New_Source_Inventory.md'] + ' ' + ' '.join(' '.join(str(v) for v in r.values() if v) for r in r2)
nums = set(re.findall(r'\d+\.\d+%|\d+\.\d+ pp|\d{2,}/\d{2,}', md['13_Stage2_Comparative_Analysis.md'] + md['14_Stage2_Research_Gaps_Update.md']))
untr = sorted(n for n in nums if n.replace(' pp', '') not in src)
chk('Every decimal figure / ratio in 13-14 appears in 11 or the workbook', not untr, str(untr))
# search log integrity
inc = [r['qid'] for r in L if not (r['date'] and r['query'] and r['visible_count'])]
chk('Every search has date, exact query and the count shown', not inc, str(inc))
tot = sum(r['screened'] for r in L)
chk('Screened total in 10 matches the log', f'**{tot:,}**' in md['10_Stage2_Expanded_Search_Log.md'] or f'**{tot}**' in md['10_Stage2_Expanded_Search_Log.md'], str(tot))
fails = [r['qid'] for r in L if 'FAIL' in r['qid']]
chk('Failed searches are logged as failures with reasons', len(fails) == 2 and all('FAILED' in r['type'] for r in L if 'FAIL' in r['qid']), str(fails))
chk('Scopus recorded as not searched', 'Not searched: access unavailable' in md['10_Stage2_Expanded_Search_Log.md'])
# language
txt = ' '.join(md[f] for f in md if f[:2] in ('13', '14', '15', '16'))
risky = [m.group(0) for m in re.finditer(r'[^.]{0,60}\b(the first (?:hybrid|multi-agent|framework|system)|novel architecture|no existing stud\w+|clinically validated|is deployed|replaces? clinicians)[^.]{0,40}', txt, re.I)]
neg = [s for s in risky if not re.search(r'\b(not|never|no claim|must not|Never)\b', s)]
chk('No unsupported novelty, deployment or replacement claims', not neg, str(neg[:3]))
chk('No Chapter 2 prose (no 2.1-2.4 section drafting)', not re.search(r'^#+\s*2\.[1-4]\s', txt, re.M))
chk('Contrary evidence retained in G7 (supports-MAS sources cited)', all(x in md['14_Stage2_Research_Gaps_Update.md'] for x in ['[187]', '[188]', '[200]']))
chk('Stage 3 renumbering recorded (18/19/20)', all(x in md['16_Stage2_Unresolved_Issues.md'] for x in ['18_Core', '19_Team', '20_Final']))
json.dump(res, open('/home/claude/ch2v2/stage2/qc_results.json', 'w'), indent=1)
for n, s, d in res: print(s, '|', n, '|', d[:300])
