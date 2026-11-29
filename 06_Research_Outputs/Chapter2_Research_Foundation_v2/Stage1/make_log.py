import json
from collections import Counter, defaultdict
ch = json.load(open('/home/claude/ch2v2/stage1/changes.json'))
num = lambda i: int(i.strip('[]'))
rule = lambda c: c['reason'][:7] if c['reason'].startswith('RULE R') else None
sub = [c for c in ch if not rule(c)]
rules = defaultdict(list)
for c in ch:
    if rule(c): rules[rule(c)].append(c)
esc = lambda s: (s or '').replace('|', '/').replace('\n', ' ')
def short(s, n=260):
    s = esc(s); return s if len(s) <= n else s[:n] + ' …'
L = []
A = L.append
A('# 04A Evidence Matrix Change Log')
A('')
A('**Stage 1 of the Research Closure Protocol.** Changes made to `04_Evidence_Matrix.xlsx` to produce `04_Evidence_Matrix_REVISED.xlsx` (29 November 2026). The original workbook is unchanged; its matrix is also frozen inside the revised workbook. The **Change log** sheet of the revised workbook lists every changed cell in full; this file explains the changes and gives the substantive ones.')
A('')
A('## 1. Summary')
A('')
A('| Item | Count |')
A('|---|---|')
A(f'| Records reviewed | 180 of 180 |')
A(f'| Cell-level changes logged | {len(ch)} |')
A(f'| Records with a substantive change (beyond label normalisation) | {len({c["id"] for c in sub})} |')
A(f'| Records touched only by the label rules R1–R3 | {180 - len({c["id"] for c in sub})} |')
A('| Duplicates retired | 2 ([157] → [40]; [50] → [175]) |')
A('| Records dropped (not located) | 4 ([23], [30], [32], [33]) |')
A('| Records whose metadata was re-checked in Stage 1 | 11: against a primary page for 9 ([35], [55], [58], [59], [60], [62], [120], [178], [180]); [114] year from its arXiv identifier; [143] edition from the Chapter 1 audit |')
A('| New sources added | 0 (new IDs [181]+ start in Stage 2) |')
A('')
A('**Columns added** (the original 13 columns are kept): Record Status, Peer-review Status, Version Used, DOI / Stable URL, Numerical Traceability, Content Reading Level, Metadata Verification, Retraction / Correction Check, Original v2 Verification Status, Change IDs.')
A('')
A('## 2. Global rules')
A('')
A('These rules changed labels only. They add no facts.')
A('')
A(f'**R1. Publication type normalised** ({len(rules["RULE R1"])} cells). Free-text labels such as "peer-reviewed journal (cross-sectional evaluation)" become a controlled label. Study-design words move to the Version Used or Limitations columns. Peer review is now a separate column. Its value comes from the venue record, so for journals and conferences it reads "Peer-reviewed (per venue record; not independently verified)". Venue claims that have not been confirmed read **UNVERIFIED**.')
A('')
A('| Original label (examples) | Revised label |')
A('|---|---|')
for o, n in sorted(Counter((c['original'], c['revised']) for c in rules['RULE R1']).items(), key=lambda x: -x[1])[:14]:
    A(f'| {esc(o[0])} ({n}×) | {esc(o[1])} |')
A('')
A(f'**R2. Verification status mapped to the protocol labels** ({len(rules["RULE R2"])} cells: every row). The original text is kept in "Original v2 Verification Status". The mapping is deliberately conservative:')
A('')
A('| Original status | Content read | Revised label |')
A('|---|---|---|')
A('| VERIFIED (source audit, [1]–[39]) | full or partial text | VERIFIED |')
A('| VERIFIED (source audit) | abstract or record only | PARTIALLY VERIFIED (downgrade: only the abstract was read) |')
A('| CORRECTED (source audit) | full text | VERIFIED |')
A('| CORRECTED (source audit) | partial / abstract | PARTIALLY VERIFIED |')
A('| PARTIALLY VERIFIED | any | PARTIALLY VERIFIED |')
A('| UNVERIFIED (record not found) | none | DROPPED |')
A('| "Full text read" ([40]+) | full | VERIFIED, unless peer-review status is UNVERIFIED (then PARTIALLY VERIFIED) |')
A('| "Partly read" / "Abstract/record only" ([40]+) | partial / abstract | PARTIALLY VERIFIED |')
A('| "SECONDARY ONLY" | secondary | SECONDARY ONLY (exception: [143], see §3) |')
A('| Duplicate | | RETIRED (see kept record) |')
A('')
dist = Counter(c['revised'] for c in rules['RULE R2'])
A('Result: ' + '; '.join(f'{k} {v}' for k, v in dist.most_common()) + '. No record moved up to VERIFIED unless the original status already supported it (checked in §5).')
A('')
A(f'**R3. Empty fields replaced by explicit labels** ({len(rules["RULE R3"])} cells). Blank cells now read "Not verified (not extracted)", "Not applicable (institutional document)" or "Not applicable — dropped". Nothing was inferred. Fields affected: ' + ', '.join(f'{k} ({v})' for k, v in Counter(c['field'] for c in rules['RULE R3']).most_common()) + '.')
A('')
A('**Derived columns** (filled from existing records, so not logged cell by cell):')
A('- Version Used, Metadata Verification and Retraction / Correction Check come from the source-audit sheet for [1]–[39], and from the verification note for [40]+. For [40]+, Metadata Verification reads "PARTIALLY VERIFIED: record page checked at extraction; not re-verified in Stage 1".')
A('- DOI / Stable URL comes from the reference (DOI, else arXiv ID, else the URL in the research notes).')
A('- Numerical Traceability:')
A('  - For [1]–[39] and [62], each number carries claim | location | version | status.')
A('  - For 110 rows the page, table or section of the numbers was never recorded. These rows are flagged "Location NOT recorded … re-check before citing".')
A('')
A('## 3. Substantive changes by record')
A('')
A('Columns follow the protocol: source ID, original value, revised value, reason, supporting source, verification status and remaining uncertainty. Long values are shortened here; the full text is in the workbook\'s Change log sheet under the given Change ID.')
A('')
A('| Change | ID | Field | Original | Revised | Reason | Supporting source | Status | Remaining uncertainty |')
A('|---|---|---|---|---|---|---|---|---|')
for c in sorted(sub, key=lambda c: (num(c['id']), c['cid'])):
    A(f"| {c['cid']} | {c['id']} | {c['field']} | {short(c['original'], 160) or '(empty)'} | {short(c['revised'])} | {short(c['reason'], 220)} | {short(c['support'], 160)} | {esc(c['status'])} | {short(c['uncertainty'], 200)} |")
A('')
A('## 4. What could not be repaired in Stage 1')
A('')
A('| ID / scope | Open issue | Why not repaired | Where it goes |')
A('|---|---|---|---|')
for row in [
 ('[58]', 'arXiv ID, year and fifth author', 'Microsoft Research listing gives no ID or date; no arXiv record found (29 Nov 2026)', 'Stage 2 search; otherwise drop before citing'),
 ('[59]', 'Nature author list', 'PubMed page shows no authors; list taken from arXiv v3', 'Stage 3 (nature.com)'),
 ('[35]', 'Journal name (DOI prefix s44355)', 'No publisher page reached', 'Stage 3'),
 ('[178]', 'Publisher confirmation of J. Healthc. Inform. Res. 10:731–748', 'Only the authors\' institutional repository was reached', 'Stage 3 (link.springer.com)'),
 ('[60]', 'Venue for ACM DOI 10.1145/3696410.3714877', 'No venue field on arXiv; ACM page not reached', 'Stage 3'),
 ('[120]', 'Which World Scientific proceedings', 'arXiv HTML names the publisher only', 'Stage 3'),
 ('[180]', 'Workshop archival / peer-review status', 'ICML page silent; OpenReview not opened', 'Stage 3'),
 ('[17]', 'Published-version figures 34.7%, 85.7%, 88.7%, 95.8%', 'PMC full text behind captcha; nature.com page not found by search', 'Stage 3 (core source)'),
 ('[29]', 'Whether arXiv v2 precision/recall match the EACL text', 'EACL PDF not read in Stage 1', 'Stage 3 (core source)'),
 ('[55]', 'Whether "35.1%" holds in v3', 'Abstract re-check of v3 not done', 'Stage 3'),
 ('[143]', 'Official SDAIA URL; edition to cite', 'Official page not located; edition choice is decision D8', 'Stage 3 / team'),
 ('[144]–[146]', 'Official texts of the Saudi and Kuwaiti guidance', 'Only law-firm or news reports reached', 'Stage 3'),
 ('[5]', 'Content not read', 'Theme assigned from title; abstract not opened', 'Stage 3, or read before citing'),
 ('[37]', 'Newer PhysioNet notice (24 Sep 2025) may supersede the 2023 post', 'A new source needs an ID [181]+, which belongs to Stage 2', 'Stage 2 (add); affects D2'),
 ('[40]+ (139 active rows)', 'Bibliographic metadata not re-verified one by one', 'Crossref API not on the network allowlist; Scholar Sidekick returns "not subscribed"; WebFetch accepts only URLs returned by a search', 'Stage 3, prioritised; or allow api.crossref.org'),
 ('110 rows', 'Page, table or section of numbers never recorded', 'Needs re-reading each source', 'Stage 3 for core sources; others before citing'),
 ('All rows except [3], [28], [59]', 'Retraction / correction status', 'Same tool limits', 'Stage 3'),
 ('09 §1.2 items', 'Figures for [1], [2], [9]–[13], [15], [16], [19], [21], [26]–[28]', 'Stage 3 core-source checklist', 'Stage 3'),
]:
    A('| ' + ' | '.join(row) + ' |')
A('')
A('## 5. Independent review of the revised workbook')
A('')
A('`review.py` re-reads both workbooks and `03_Verified_Source_Inventory.md` from disk, independently of the repair script. Results:')
A('')
A('| Check | Result | Detail |')
A('|---|---|---|')
for n, s, d in json.load(open('/home/claude/ch2v2/stage1/review_results.json')):
    A(f'| {esc(n)} | {s} | {short(d, 200)} |')
A('')
A('Two checks failed on the first run and were fixed before this log was written:')
A('1. [29] and [30] cited figures and identifiers without naming their source. The source is now named.')
A('2. One [17] entry was punctuated so that its UNVERIFIED label could not be tied to the 34.7% claim. Fixed.')
A('')
A('## 6. Downstream files')
A('')
A('- The retired IDs [50] and [157] are not cited in 05–08.')
A('- The dropped IDs [23], [30], [32] and [33] appear in 05 and 08 only, where they are already marked as dropped or not to be cited.')
A('- 03 already flags both duplicate pairs and all four drops.')
A('- No downstream file needed changing in Stage 1. 03 is updated in Stage 2, as the protocol directs.')
open('/home/claude/ch2v2/stage1/04A_Evidence_Matrix_Change_Log.md', 'w').write('\n'.join(L) + '\n')
print(len(L), 'lines;', len(sub), 'substantive changes')
