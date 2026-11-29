"""Stage 1 repair: builds 04_Evidence_Matrix_REVISED.xlsx from 04_Evidence_Matrix.xlsx.
Original workbook is never modified. Every cell change is logged (Change log sheet + changes.json)."""
import openpyxl, re, json, glob, os, copy, difflib
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

SRC = '/home/claude/ch2v2/04_Evidence_Matrix.xlsx'
OUT = '/home/claude/ch2v2/stage1/04_Evidence_Matrix_REVISED.xlsx'
NOTES = '/home/claude/research_notes/Chapter 2 literature evidence base/'
D = '29 Nov 2026'

wb0 = openpyxl.load_workbook(SRC)
m0 = wb0['Evidence matrix']
H0 = [c.value for c in m0[1]]
orig = {}
order = []
for r in m0.iter_rows(min_row=2, values_only=True):
    orig[r[0]] = dict(zip(H0, r)); order.append(r[0])
assert len(order) == 180
audit = {r[0]: dict(zip([c.value for c in wb0['Existing source audit'][1]], r))
         for r in wb0['Existing source audit'].iter_rows(min_row=2, values_only=True)}

# study records (for URLs of [40]+)
studies = []
for f in glob.glob(NOTES + '*_studies.jsonl'):
    for l in open(f):
        if l.strip(): studies.append(json.loads(l))
norm = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower())

def study_for(ref):
    nr = norm(ref)
    best, sc = None, 0
    for s in studies:
        t = norm(s.get('title', ''))
        if len(t) > 20 and t[:60] in nr:
            if len(t) > sc: best, sc = s, len(t)
    return best

NEWH = ['ID', 'Record Status', 'Full Reference', 'Year', 'Publication Type', 'Peer-review Status', 'Version Used',
        'DOI / Stable URL', 'Research Theme', 'Research Objective', 'Methodology', 'Dataset', 'Baseline',
        'Key Verified Findings', 'Numerical Traceability', 'Limitations', 'Relevance to Project',
        'Content Reading Level', 'Metadata Verification', 'Retraction / Correction Check', 'Verification Status',
        'Original v2 Verification Status', 'Change IDs']

rows = {}
changes = []  # (cid, id, field, original, revised, reason, support, status, uncertainty)
cnt = [0]
def log(i, field, o, n, reason, support='', status='', unc=''):
    cnt[0] += 1
    cid = f'C{cnt[0]:04d}'
    changes.append(dict(cid=cid, id=i, field=field, original='' if o is None else str(o), revised='' if n is None else str(n),
                        reason=reason, support=support, status=status, uncertainty=unc))
    rows[i].setdefault('_c', []).append(cid)
    return cid

def setf(i, field, n, reason, support='', status='', unc=''):
    o = rows[i].get(field)
    if (o or '') == (n or ''): return
    rows[i][field] = n
    log(i, field, o, n, reason, support, status, unc)

# ---------- 1. carry over ----------
for i in order:
    o = orig[i]
    rows[i] = {'ID': i, 'Full Reference': o['Full Reference'], 'Year': o['Year'], 'Publication Type': o['Publication Type'],
               'Research Theme': o['Research Theme'], 'Research Objective': o['Research Objective'], 'Methodology': o['Methodology'],
               'Dataset': o['Dataset'], 'Baseline': o['Baseline'], 'Key Verified Findings': o['Key Verified Findings'],
               'Limitations': o['Limitations'], 'Relevance to Project': o['Relevance to Project'],
               'Verification Status': o['Verification Status'], 'Original v2 Verification Status': o['Verification Status']}

num = lambda i: int(i.strip('[]'))

# ---------- 2. Record status: duplicates and dropped ----------
for i in order: rows[i]['Record Status'] = 'ACTIVE'
setf('[157]', 'Record Status', 'RETIRED — duplicate of [40]',
     'Duplicate: same paper (Bedi et al., JAMA 2025;333(4):319) entered by two streams. [40] carries the DOI, so it is kept (09 §3).',
     '09 §3; 03 §C; DOI 10.1001/jama.2024.21700 recorded on [40]', 'VERIFIED (duplicate identity)',
     'Retired row kept for history. Its extra figures (patient education 17.7%, treatment 9.2%) were read in medRxiv v2, a preprint, not in JAMA.')
setf('[50]', 'Record Status', 'RETIRED — duplicate of [175]',
     'Duplicate: [50] is the arXiv 2407.01502 version of Kapoor et al.; [175] is the peer-reviewed TMLR 2025 version. Cite [175] (09 §3).',
     'mlanthology TMLR record (via [175]); arXiv 2407.01502', 'VERIFIED (duplicate identity)', 'Retired row kept for history.')
for i in ['[23]', '[30]', '[32]', '[33]']:
    setf(i, 'Record Status', 'DROPPED — record not located',
         'The identifier given in the first pass resolves to no record. The source audit, the V2 stream and a Stage 1 re-search (29 Nov 2026) found nothing.',
         'source_audit.jsonl; 03 §C1; Stage 1 WebSearch on 29 Nov 2026 (arXiv 2611.17610 / 2611.08780 / PMC13795786 / J Clin Med 15(4):1512: no match)',
         'DROPPED', 'Restore only if the team supplies the original record. No numbers from this row may be cited.')
# cross-reference on kept rows
rows['[40]']['_dupnote'] = 'Consolidates retired duplicate [157].'
rows['[175]']['_dupnote'] = 'Consolidates retired duplicate [50] (arXiv version).'

# ---------- 3. Themes ----------
CL = 'Classical CDSS'
for i in ['[1]', '[2]', '[3]', '[4]', '[147]', '[148]', '[149]']:
    setf(i, 'Research Theme', CL, 'Pre-LLM clinical decision support / alerting / automation-bias literature, mis-themed as LLM clinical reasoning (09 §3).',
         'Full Reference (titles and years)', 'VERIFIED (theme from title/abstract)')
TH = {
 '[5]': (CL, 'Systematic review of automation bias in clinical decision support (JAMIA 2017); grouped with [4] Goddard.'),
 '[20]': ('Datasets, benchmarks and metrics; Single- vs multi-agent evidence', 'MedChain is a benchmark whose results compare multi-agent frameworks with single-agent CoT/RAG.'),
 '[25]': ('Single- vs multi-agent evidence', 'Iso-call comparison of multi-agent vs single agent (non-medical).'),
 '[27]': ('Safety, abstention, escalation and hybrid deterministic-LLM CDS', 'Confidence/uncertainty of clinical LLM answers.'),
 '[31]': ('Safety, abstention, escalation and hybrid deterministic-LLM CDS', 'Abstention under medical uncertainty.'),
 '[34]': ('Safety, abstention, escalation and hybrid deterministic-LLM CDS', 'Under-triage/escalation fairness in LLM ED triage.'),
 '[35]': ('Safety, abstention, escalation and hybrid deterministic-LLM CDS', 'Self-reported confidence/calibration of LLMs.'),
 '[37]': ('Datasets, benchmarks and metrics', 'Data-use rules for MIMIC with online LLM services (dataset governance).'),
}
for i, (t, why) in TH.items():
    setf(i, 'Research Theme', t, 'Theme was empty. ' + why, 'Full Reference; Relevance to Project', 'VERIFIED (theme from title/abstract)')
for i in ['[23]', '[30]', '[32]', '[33]']:
    setf(i, 'Research Theme', 'Dropped — record not located', 'Theme was empty; record cannot be located, so no theme is invented (protocol Stage 1 §2).', '', 'DROPPED')

# ---------- 4. Specific source corrections ----------
r = rows['[1]']
setf('[1]', 'Limitations', r['Limitations'].replace("'94% with all features' figure NOT verified; ", ''),
     "Internal contradiction: Key Verified Findings marks '30 of 32 systems (94%)' VERIFIED from the abstract, while this remark said NOT verified. The source audit read the abstract, so the remark is removed (09 §3).",
     'BMJ 2005;330:765 abstract (source audit)', 'VERIFIED (abstract)', "'48 of 71' and 95% CI 56–78% remain UNVERIFIED (full text not read).")

setf('[17]', 'Key Verified Findings',
 "JOURNAL VERSION — Nat. Commun. 16:3615 (2025), doi 10.1038/s41467-025-58551-6; abstract read; full text (PMC12003634) NOT ACCESSIBLE (captcha, 29 Nov 2026):"
 " 7 LLMs, 800 questions, 58,000 statement–source pairs | abstract | journal | VERIFIED ;"
 " 50%–90% of responses not fully supported | abstract | journal | VERIFIED ;"
 " GPT-4o (Web Search): approximately 30% of statements unsupported, nearly half of responses not fully supported | abstract | journal | VERIFIED ;"
 " verifier–doctor-consensus agreement 88.7% (GPT-4o verifier) | reported by the V2 extended run for the published version; not located in the abstract | journal | UNVERIFIED ;"
 " SourceCleanup REMOVED 34.7% (52/150) of unsupported statements, and of 98 modified statements 84 (85.7%) were judged supported | reported by the V2 extended run; not in preprint v1 | journal | UNVERIFIED (note: 'removed', not 'fixed') ;"
 " doctors agreed with 'unsupported' labels in 95.8% (105/110) | V2 extended run | journal | UNVERIFIED ;"
 " 87.0% (Claude Sonnet 3.5) | secondary source only | - | SECONDARY ONLY"
 " || PREPRINT VERSION — arXiv:2402.02008 v1 (2024), GPT-4 verifier; do NOT combine with journal figures:"
 " GPT-4 (RAG) statement support 0.694 (95% CI 0.685–0.703) => 30.6% unsupported | Appendix Table 4 | preprint v1 | VERIFIED (preprint) ;"
 " response support 0.543 (0.519–0.569) => 45.7% not fully supported | Table 4 | preprint v1 | VERIFIED (preprint) ;"
 " verifier–doctor agreement 88.0% (284 pairs) vs inter-doctor 85.2%, p = 0.21 | Sec 4.1.2 | preprint v1 | VERIFIED (preprint) ;"
 " GPT-4 (RAG) URL validity 99.2%; GPT-4 API 69.2/42.2/22.7%; Claude v2.1 62.1/25.2/13.7%; Gemini Pro 41.3/14.3/7.6% | location not recorded | preprint v1 | PARTIALLY VERIFIED (location to be recorded)",
 'Journal and preprint figures were mixed in one cell; 34.7% and 88.7% were not confirmed against the published full text (09 §3, §1.2).',
 'Nat Commun abstract; arXiv 2402.02008 v1; V2 key-findings notes (inputs/extended_search_v2_key_findings.md)', 'PARTIALLY VERIFIED',
 'Published Results section unread (PMC captcha). Stage 3 must read it before 34.7%, 85.7%, 88.7% or 95.8% are cited.')

setf('[29]', 'Limitations',
 "Peer-reviewed: EACL 2026 long paper, pp. 6153–6182 (the first-pass foundation had called it a preprint; corrected). arXiv v2 figures (model abstention precision 71.43%, recall 13.16% against human judgment, AP subset) are NOT yet matched to the EACL version — UNVERIFIED for EACL. MedQA + AMBOSS detail from the foundation not re-checked. || Abstract only; MCQ setting",
 "Text still described the paper via its old 'preprint' label; publication type is EACL 2026 (09 §3).", 'ACL Anthology record (source audit); arXiv v2 figures from safety_hybrid_studies.jsonl (research notes) and 09 §1.2', 'VERIFIED (venue)',
 'Whether arXiv v2 numbers match the EACL text (Stage 3).')

setf('[55]', 'Full Reference',
 "Y. Shao, X. Tang, J. Sohn, J. Chen, Y. Liao, J. Zhang, J. Xiang, F. Wu, Y. Zhao, C. Wu, W. Shi, A. Cohan, and M. Gerstein, “MedicalAgentsBench for complex medical reasoning: comparing internalized reasoning models versus externalized agent-based frameworks,” arXiv:2503.07459v3, Jun. 2026 (v1, 10 Mar. 2025, titled “MedAgentsBench: Benchmarking thinking models and agent frameworks for complex medical reasoning”).",
 "First-author conflict (Shao vs Tang) and title discrepancy (09 §3). arXiv record: Shao is first author, Tang second; the title changed in a later version.",
 f'arXiv abstract page 2503.07459 (fetched {D}): v1 10 Mar 2025; v3 16 Jun 2026; no journal-ref; no DOI', 'VERIFIED (metadata)',
 "Headline '35.1% (o3-mini + MDAgents)' was taken from the abstract when v2 was current; not re-checked against v3.")
setf('[55]', 'Year', '2025 (v1); 2026 (v3)', 'Two versions with different titles; year now states both.', 'arXiv abstract page', 'VERIFIED')

setf('[58]', 'Year', 'Not verified', 'Year was empty. No date on the Microsoft Research listing; no arXiv record located.',
     f'Microsoft Research publication page (fetched {D}); WebSearch {D}', 'UNVERIFIED', 'Cite only if the arXiv record is found.')
setf('[58]', 'Full Reference',
     "T. Ellis-Caleo, T. Keyes, N. Ambers, F. N. Bekheet, [fifth author not shown on the listing], N. Kotecha, N. H. Shah, and J. Neal, “Development, evaluation, and deployment of a multi-agent system for thoracic tumor board,” listed as arXiv by Microsoft Research; arXiv ID and date not located.",
     'Reference contained a dangling year and an unconfirmed ID; rewritten to state only what the listing shows.',
     f'Microsoft Research listing (fetched {D}); arXiv 2509.06602 checked and found to be a different paper (HAO demo)', 'UNVERIFIED')

setf('[59]', 'Full Reference',
     "W. Zhao, C. Wu, Y. Fan, X. Zhang, P. Qiu, Y. Sun, X. Zhou, Y. Wang, X. Sun, Y. Zhang, Y. Yu, K. Sun, and W. Xie, “An agentic system for rare disease diagnosis with traceable reasoning,” Nature, online ahead of print 18 Feb. 2026, doi: 10.1038/s41586-025-10097-9. [Author list from arXiv:2506.20430v3; the Nature author list was not shown on the PubMed page and is not confirmed.]",
     'Author list was empty (09 §3).', f'arXiv 2506.20430 abstract page (v1 25 Jun 2025, v2 26 Aug 2025, v3 16 Feb 2026); PubMed 41708847 (fetched {D})',
     'PARTIALLY VERIFIED', 'Journal author list and order may differ from arXiv v3; confirm on nature.com before citing.')

setf('[62]', 'Full Reference',
     "Y. Zhu, L. Gu, Z. Wang, H. Sang, D. Sui, W. Tang, L. Mi, Y. Wang, J. Gao, L. Yao, T. Fu, E. Harrison, L. Yu, and L. Ma, “Auditing medical multi-agent AI reveals risks of false consensus,” arXiv:2510.10185v3, May 2026. [v1, Oct. 2025: L. Gu, Y. Zhu, et al. (10 authors), “MedAgentAudit: Diagnosing and quantifying collaborative failure modes in medical multi-agent systems.”]",
     'Conflicting author lists, titles and numbers between streams (09 §3, §4). Cause established: the two streams read different arXiv versions.',
     f'arXiv PDF v3 (dated 27 May 2026) and arXiv HTML v1 (fetched {D})', 'VERIFIED (metadata, both versions)')
setf('[62]', 'Key Verified Findings',
     "VERSION v3 (May 2026; 14,400 audited MAS test cases across 144 combinations; 3,600 logs for taxonomy): unsupported observations 16.63% | abstract & results | v3 | VERIFIED ; repeating initial views 98.42% | abstract | v3 | VERIFIED ; failure to activate specialist reasoning 42.73%; authority bias 28.76% (35.30% → 68.75% across rounds); self-contradiction 18.53%; contradiction neglect 5.48%; minority suppression 5.11% | abstract | v3 | VERIFIED (abstract)"
     " || VERSION v1 (Oct 2025; 3,600 logs) — do NOT combine with v3: flawed consensus 19.7%; incorrect medical knowledge 13.5%; minority suppression 5.9% | Sec 5 | v1 | VERIFIED (v1) ; superfluous collaboration 68.6% of successes | Sec 6.1 | v1 | VERIFIED (v1) ; Cohen's κ = 0.82 | Introduction; Sec 3.2 | v1 | VERIFIED (v1) ; v1 figures 19.7% and κ 0.82 do NOT appear in v3 (v3 reports κ values such as 0.76 and 0.730)",
     'Numbers from two versions were reported as conflicting; now separated by version with locations.', f'arXiv 2510.10185 v1 HTML and v3 PDF (fetched {D})', 'VERIFIED (per version)',
     'Cite v3 (current). Use v1 figures only if explicitly labelled as v1.')
setf('[62]', 'Year', '2025 (v1); 2026 (v3)', 'Two versions.', 'arXiv', 'VERIFIED')

setf('[114]', 'Year', '2026', 'Year was empty. arXiv identifier 2607.04907 encodes a July 2026 submission (arXiv YYMM scheme).',
     'arXiv identifier 2607.04907 (arXiv PDF read at extraction)', 'VERIFIED (from identifier)')
setf('[114]', 'Full Reference', rows['[114]']['Full Reference'].replace('arXiv 2607.04907, .', 'arXiv:2607.04907, Jul. 2026.'),
     'Dangling year filled.', 'arXiv identifier', 'VERIFIED')

setf('[143]', 'Full Reference',
     "Saudi Data and Artificial Intelligence Authority (SDAIA), AI Ethics Principles (in Arabic), 1st ed. Riyadh: SDAIA, Sept. 2023. [Edition read: Arabic first edition, full text, via a university-hosted copy (same document as Chapter 1 ref. [22], p. 20). The English 'Principles and Controls of AI Ethics, version 2.0' reported by law firms was NOT read.]",
     "Matrix said SECONDARY ONLY, which conflicted with Chapter 1 ref. [22], where the Arabic 1st edition was read in full (09 §3). The row now records the edition actually read.",
     'Chapter 1 refs.py entry "sdaia" (verified 27 Nov 2026, p. 20)', 'PARTIALLY VERIFIED',
     'Official SDAIA URL not located; the copy read is not hosted by SDAIA. The edition to cite is team decision D8.')
setf('[143]', 'Key Verified Findings',
     "Seven principles (fairness; privacy and security; humanity; social and environmental benefits; reliability and safety; transparency and explainability; accountability and responsibility) | law-firm summaries | - | SECONDARY ONLY (list not re-checked against the Arabic text in Stage 1) ; Principle of Reliability and Safety | Arabic 1st ed., p. 20 | Arabic 1st ed. | VERIFIED (via Chapter 1 audit)",
     'Separates what was read in the primary text from what is only reported secondarily.', 'Chapter 1 audit; secondary sources listed in Verification Status', 'PARTIALLY VERIFIED')

setf('[178]', 'Publication Type', 'Journal article — peer-review status UNVERIFIED',
     "Was 'Peer-reviewed journal' without publisher evidence (09 §3).",
     f'Drexel Research Discovery repository record (fetched {D}): J. Healthc. Inform. Res., vol. 10, pp. 731–748, 27 May 2026, doi 10.1007/s41666-026-00239-7, labelled "Peer reviewed"; Springer page not reached',
     'UNVERIFIED (peer review)', 'An institutional repository is not the publisher. Confirm on link.springer.com in Stage 3.')
setf('[178]', 'Full Reference',
     "X. Wang and C. C. Yang, “MediHive: a decentralized agent collective for medical reasoning,” J. Healthc. Inform. Res., vol. 10, pp. 731–748, 2026, doi: 10.1007/s41666-026-00239-7. [Volume, pages and DOI from the authors' institutional repository; publisher page not checked.] Preprint: arXiv:2603.27150.",
     'Volume, pages and DOI were missing.', 'Drexel repository record', 'PARTIALLY VERIFIED', 'Publisher confirmation pending.')

setf('[60]', 'Publication Type', 'Conference paper (ACM DOI) — peer-review status UNVERIFIED',
     "Was 'Peer-reviewed conference'; the venue (likely The Web Conference 2025) is not confirmed on a publisher page (09 §3).",
     f'arXiv 2410.02551v2 abstract page (fetched {D}): DOI 10.1145/3696410.3714877 listed; no venue/journal-ref', 'UNVERIFIED (peer review)', 'Confirm venue on dl.acm.org.')
setf('[120]', 'Publication Type', 'Book/proceedings chapter (World Scientific, open access) — peer-review status UNVERIFIED',
     "Was 'other'. arXiv HTML v2 states 'Open Access chapter published by World Scientific Publishing Company' (CC BY-NC 4.0); the proceedings volume is not identified (09 §3).",
     f'arXiv 2504.16273v2 HTML (fetched {D})', 'UNVERIFIED (peer review)', 'Identify the proceedings (possibly a symposium volume) before treating as peer-reviewed.')
setf('[180]', 'Publication Type', 'Workshop poster (ICML 2026 workshop) — peer-review status UNVERIFIED',
     "Was 'other'. ICML page lists it as a poster at the workshop 'Failure Modes in Agentic AI: Reproducible Triggers, Trace Diagnostics, and Verified Fixes'; archival status not stated (09 §3).",
     f'icml.cc/virtual/2026/77963 (fetched {D}); OpenReview forum GYxEWKDVEq not opened', 'UNVERIFIED (peer review)',
     'arXiv 2605.10286 by the same authors is a different paper (AgentRx), not this one.')

setf('[35]', 'Full Reference',
     "N. Naderi, S. A. A. Safavi-Naini, T. Savage, Z. Atf, P. Lewis, G. Nadkarni, and A. Soroush, “Across generations, sizes, and types, large language models poorly report self-confidence in gastroenterology clinical reasoning tasks,” 2026, doi: 10.1038/s44355-026-00053-3. [Journal name not verified. Preprint: arXiv:2503.18562 v1, 24 Mar. 2025, titled “Self-reported confidence of large language models in gastroenterology: analysis of commercial, open-source, and quantized models”.]",
     'Author list and preprint version were missing; journal name still unknown (09 §1.2).',
     f'arXiv 2503.18562 abstract page (fetched {D}) lists the related DOI', 'PARTIALLY VERIFIED',
     'Journal name (DOI prefix s44355) not confirmed on a publisher page; preprint title differs from journal title.')

setf('[37]', 'Limitations',
     (rows['[37]']['Limitations'] or '') + ' || Stage 1 finding: PhysioNet posted a newer notice, “Use of MIMIC Data with Large Language Models and Online Services” (24 Sep. 2025), which strongly recommends local models and requires zero retention, no training use and no human review for any cloud/API service, and names no permitted services. The April 2023 post’s named options may be out of date.',
     'A newer PhysioNet notice on the same subject exists; the row could mislead decision D2.', f'physionet.org/news/post/llm-responsible-use/ (fetched {D})',
     'VERIFIED (page read)', 'Whether the 2025 notice formally replaces the 2023 one is not stated. Candidate new source for Stage 2 ([181]+).')

# ---------- 5. Normalisation (global rules) ----------
def ptype(i, p):
    s = (p or '').lower()
    if num(i) in (23, 30, 32, 33): return 'Not applicable — dropped'
    if 'unverified' in s and 'journal' not in s and 'conference' not in s: return 'Peer-review status UNVERIFIED'
    if 'workshop' in s or 'chapter' in s or '— peer-review status unverified' in s: return p
    if 'journal' in s and 'preprint' in s: return 'Peer-reviewed journal (a preprint version also exists)'
    if 'journal' in s and 'per doi link' in s: return 'Journal article (journal not confirmed)'
    if 'journal' in s: return 'Peer-reviewed journal'
    if 'conference' in s: return 'Peer-reviewed conference'
    if 'preprint' in s: return 'Preprint (not peer-reviewed)'
    if 'guidance' in s or 'report' in s: return 'Institutional guidance / report'
    if 'dataset' in s: return 'Dataset (data resource)'
    return p
for i in order:
    n = ptype(i, rows[i]['Publication Type'])
    if n != rows[i]['Publication Type']:
        setf(i, 'Publication Type', n, 'RULE R1: publication-type labels normalised to a controlled vocabulary (detail moved to Version Used / Limitations).', 'Original label', 'n/a (label only)')

def peer(i):
    p = rows[i]['Publication Type']
    if num(i) in (23, 30, 32, 33): return 'Not applicable — dropped'
    if 'UNVERIFIED' in p or 'not confirmed' in p: return 'UNVERIFIED'
    if p.startswith('Peer-reviewed'): return 'Peer-reviewed (per venue record; not independently verified)'
    if p.startswith('Preprint'): return 'Not peer-reviewed (preprint)'
    if p.startswith('Institutional'): return 'Not applicable (institutional document)'
    if p.startswith('Dataset'): return 'Not applicable (data resource)'
    return 'UNVERIFIED'
for i in order: rows[i]['Peer-review Status'] = peer(i)

# version used / DOI / reading level / metadata verification
def reading(i):
    if num(i) <= 39:
        ft = (audit[i].get('full_text_inspected') or '').lower()
        return {'yes': 'Full text read', 'partial': 'Partly read', 'abstract': 'Abstract / record only', 'no': 'Not read (record level only)'}.get(ft, ft or 'Not verified')
    v = rows[i]['Original v2 Verification Status'] or ''
    for k in ['Full text read', 'Partly read', 'Abstract/record only', 'SECONDARY ONLY']:
        if v.startswith(k): return {'Abstract/record only': 'Abstract / record only', 'SECONDARY ONLY': 'Secondary source only'}.get(k, k)
    return 'Not verified'
for i in order:
    rows[i]['Content Reading Level'] = 'Not accessible — record not located' if num(i) in (23, 30, 32, 33) else reading(i)
    v = rows[i]['Original v2 Verification Status'] or ''
    if num(i) <= 39:
        a = audit[i]
        rows[i]['Version Used'] = f"Published version: {a.get('published_version') or 'Not reported'}; verified via: {a.get('verified_via') or 'Not reported'}"
        rows[i]['Metadata Verification'] = (a.get('verification_status') or '') + ' (line-by-line source audit, 27 Nov 2026)'
        rc = a.get('retraction_check') or 'Not checked'
        rows[i]['Retraction / Correction Check'] = rc
    else:
        mv = re.search(r'metadata via: ([^|]+)', v); pv = re.search(r'published version: (.+)$', v)
        rows[i]['Version Used'] = f"Read: {mv.group(1).strip() if mv else 'Not reported'}; published version: {pv.group(1).strip() if pv else 'Not verified'}"
        rows[i]['Metadata Verification'] = 'PARTIALLY VERIFIED — record page checked at extraction (' + (mv.group(1).strip() if mv else 'source not recorded') + '); not re-verified in Stage 1'
        rows[i]['Retraction / Correction Check'] = 'Not checked — Crossref API not reachable and Scholar Sidekick not subscribed in this session (Stage 3)'
    ref = rows[i]['Full Reference'] or ''
    d = re.findall(r'10\.\d{4,9}/[^\s;,\)\]]+', ref); ax = re.findall(r'arXiv[: ]*(?:preprint )?(\d{4}\.\d{4,5})', ref)
    url = ''
    if d: url = 'https://doi.org/' + d[0].rstrip('.')
    elif ax: url = 'https://arxiv.org/abs/' + ax[0]
    else:
        if num(i) <= 39: url = audit[i].get('url') or ''
        else:
            s = study_for(ref); url = (s or {}).get('url', '') if s else ''
    rows[i]['DOI / Stable URL'] = url or ('Not applicable — dropped' if num(i) in (23, 30, 32, 33) else 'Not verified (no DOI or stable URL recorded)')
# Stage-1 re-verified metadata
RE = {'[55]': 'VERIFIED — arXiv abstract page re-checked ' + D, '[62]': 'VERIFIED — arXiv v1 HTML and v3 PDF re-checked ' + D,
      '[59]': 'PARTIALLY VERIFIED — PubMed + arXiv re-checked ' + D + '; Nature author list not shown', '[58]': 'UNVERIFIED — arXiv record not located ' + D,
      '[178]': 'PARTIALLY VERIFIED — institutional repository record ' + D + '; publisher page not checked', '[60]': 'PARTIALLY VERIFIED — arXiv page re-checked ' + D + '; venue not confirmed',
      '[120]': 'PARTIALLY VERIFIED — arXiv HTML re-checked ' + D + '; proceedings not identified', '[180]': 'PARTIALLY VERIFIED — ICML page re-checked ' + D + '; archival status not stated',
      '[35]': 'PARTIALLY VERIFIED — arXiv page re-checked ' + D + '; journal name not confirmed', '[114]': 'PARTIALLY VERIFIED — year from arXiv identifier',
      '[143]': 'PARTIALLY VERIFIED — Arabic 1st ed. read via non-official host (Chapter 1 audit); official URL not located'}
for i, v in RE.items(): rows[i]['Metadata Verification'] = v
rows['[59]']['Retraction / Correction Check'] = 'PubMed page: no erratum/retraction notice shown (' + D + '); Crossref not checked'
rows['[55]']['Version Used'] = 'arXiv v3 (16 Jun 2026) is current; extraction was made from the abstract when v2 was current'
rows['[62]']['Version Used'] = 'arXiv v3 (27 May 2026) PDF and v1 (Oct 2025) HTML; numbers kept separate by version'
rows['[17]']['Version Used'] = 'Journal (Nat. Commun. 2025): abstract only; preprint arXiv 2402.02008 v1: partly read. Figures separated by version.'
rows['[143]']['Version Used'] = 'Arabic 1st edition (Sept. 2023), full text, university-hosted copy'

# overall verification label (protocol vocabulary)
def label(i):
    if num(i) in (23, 30, 32, 33): return 'DROPPED'
    if num(i) in (157, 50): return 'RETIRED (see kept record)'
    if i == '[58]': return 'UNVERIFIED'
    if num(i) <= 39:
        a = audit[i]; s = (a.get('verification_status') or '').upper(); ft = (a.get('full_text_inspected') or '').lower()
        if i == '[143]': return 'PARTIALLY VERIFIED'
        if s == 'VERIFIED': return 'VERIFIED' if ft in ('yes', 'partial') else 'PARTIALLY VERIFIED'
        if s == 'CORRECTED': return 'VERIFIED' if ft == 'yes' else 'PARTIALLY VERIFIED'
        return 'PARTIALLY VERIFIED'
    rl = rows[i]['Content Reading Level']
    if i == '[143]': return 'PARTIALLY VERIFIED'
    if rl.startswith('Secondary'): return 'SECONDARY ONLY'
    if rl == 'Full text read' and rows[i]['Peer-review Status'] != 'UNVERIFIED': return 'VERIFIED'
    return 'PARTIALLY VERIFIED'
for i in order:
    n = label(i)
    setf(i, 'Verification Status', n, 'RULE R2: verification status mapped to the protocol label set (VERIFIED / PARTIALLY VERIFIED / SECONDARY ONLY / UNVERIFIED / NOT ACCESSIBLE / DROPPED). Original text kept in “Original v2 Verification Status”.',
         'Mapping rule in 04A §2', n)

# numerical traceability
pct = re.compile(r'\d')
for i in order:
    k = rows[i]['Key Verified Findings'] or ''
    if num(i) in (23, 30, 32, 33): t = 'Not applicable — dropped; numbers must not be cited'
    elif num(i) <= 39 or i in ('[62]',): t = 'Per-claim location, version and status recorded in Key Verified Findings (claim | location | version | status)'
    elif not pct.search(k) or k.strip().lower().startswith('no quantitative'): t = 'Not applicable — no numerical claims'
    else:
        rl = rows[i]['Content Reading Level']
        t = f'Location NOT recorded (page/table/section). Numbers taken from: {rl.lower()}; version: see Version Used. Status of numbers: UNVERIFIED location — re-check before citing'
        if rl.startswith('Secondary'): t = 'SECONDARY ONLY — numbers must not be cited'
    rows[i]['Numerical Traceability'] = t

rows['[143]']['Content Reading Level'] = 'Full text read (Arabic 1st ed., via the Chapter 1 audit; not re-read in Stage 1)'
rows['[143]']['Numerical Traceability'] = 'Not applicable — no numerical claims'
for i in order:
    if (rows[i]['Publication Type'] or '').startswith(('Institutional', 'Dataset')):
        rows[i]['Retraction / Correction Check'] = 'Not applicable (institutional document or data resource; no retraction graph)'
    if num(i) in (23, 30, 32, 33): rows[i]['Retraction / Correction Check'] = 'Not applicable — dropped'

# explicit labels for empty fields
FIELDS = ['Research Objective', 'Methodology', 'Dataset', 'Baseline', 'Key Verified Findings', 'Limitations', 'Relevance to Project', 'Year', 'Full Reference']
for i in order:
    dropped = num(i) in (23, 30, 32, 33)
    guide = (rows[i]['Publication Type'] or '').startswith('Institutional')
    for f in FIELDS:
        v = rows[i].get(f)
        if v is None or str(v).strip() in ('', 'None', 'n/a', '-'):
            if dropped: n = 'Not applicable — dropped'
            elif guide and f in ('Dataset', 'Baseline', 'Methodology'): n = 'Not applicable (institutional document)'
            elif f == 'Full Reference': n = 'Not verified'
            else: n = 'Not verified (not extracted)'
            setf(i, f, n, 'RULE R3: empty field replaced by an explicit label; nothing inferred.', '', 'n/a (label only)')
DROPREF = {'[23]': '[first-pass entry] “PACE: More agents, more samples, or more thinking? …”, arXiv:2611.17610 — record not located',
         '[30]': '[first-pass entry] audit of biomedical fine-tuning and abstention, arXiv:2611.08780 — record not located',
         '[32]': '[first-pass entry] real-world ED triage cohort comparing physicians and LLMs, PMC13795786 — record not located',
         '[33]': '[first-pass entry] LLM ESI triage agreement study, J. Clin. Med. 15(4):1512 — record not located'}
for i in DROPREF:
    setf(i, 'Full Reference', DROPREF[i], 'Reference was empty; the identifier given in the first pass is recorded so the drop is traceable.', '03 §C1 (first-pass identifiers, as logged in source_audit.jsonl and the V2 arXiv/PMC/MDPI fetch attempts)', 'DROPPED')
    setf(i, 'Key Verified Findings', 'DO NOT CITE. First-pass figures were: ' + (orig[i]['Key Verified Findings'] or ''), 'Record dropped; figures kept for history only.', '', 'DROPPED')
for i in ['[40]', '[175]']:
    setf(i, 'Limitations', rows[i]['_dupnote'] + ' ' + (rows[i]['Limitations'] or ''), 'Duplicate history recorded on the kept record.', '09 §3', 'VERIFIED (duplicate identity)')
rows['[175]']['DOI / Stable URL'] = 'https://arxiv.org/abs/2407.01502 (arXiv version; TMLR URL not recorded)'
rows['[143]']['DOI / Stable URL'] = 'Not verified (official SDAIA URL not located)'

for i in order:
    rows[i]['Change IDs'] = ', '.join(rows[i].get('_c', [])) or 'none'

json.dump(changes, open('/home/claude/ch2v2/stage1/changes.json', 'w'), ensure_ascii=False, indent=0)

# ---------- write workbook ----------
wb = Workbook(); ws = wb.active; ws.title = 'Evidence matrix'
ws.append(NEWH)
for i in order: ws.append([str(rows[i].get(h, '') if rows[i].get(h) is not None else '')[:32000] for h in NEWH])
W = [7, 22, 50, 10, 22, 22, 30, 30, 26, 32, 34, 30, 28, 60, 34, 40, 34, 18, 30, 30, 18, 30, 16]
def style(ws, W, name, hdr='632423'):
    for c in ws[1]:
        c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor=hdr); c.alignment = Alignment(wrap_text=True, vertical='center')
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(size=9)
    for k, w in enumerate(W): ws.column_dimensions[get_column_letter(k + 1)].width = w
    ws.freeze_panes = 'B2'
    t = Table(displayName=name, ref=f"A1:{get_column_letter(len(W))}{ws.max_row}"); t.tableStyleInfo = TableStyleInfo(name='TableStyleLight1', showRowStripes=True); ws.add_table(t)
style(ws, W, 'Matrix')
grey = PatternFill('solid', fgColor='E7E6E6')
for row in ws.iter_rows(min_row=2):
    if row[1].value != 'ACTIVE':
        for c in row: c.fill = grey

cl = wb.create_sheet('Change log')
CH = ['Change ID', 'Source ID', 'Field', 'Original value', 'Revised value', 'Reason for change', 'Supporting source', 'Verification status', 'Remaining uncertainty']
cl.append(CH)
for c in changes: cl.append([c['cid'], c['id'], c['field'], c['original'][:32000], c['revised'][:32000], c['reason'], c['support'], c['status'], c['uncertainty']])
style(cl, [9, 8, 18, 50, 50, 50, 40, 20, 40], 'Changes')

sl0 = wb0['Search log']; sl = wb.create_sheet('Search log')
sh = [c.value for c in sl0[1]] + ['Search type (Stage 1 classification)']
sl.append(sh)
for r in sl0.iter_rows(min_row=2, values_only=True):
    tool = (r[2] or '').lower(); st = (r[3] or '').lower()
    if 'websearch' in tool: k = 'Executed — general web search (not a direct database query' + ('; label names a database but the search went through a general web search engine' if any(x in st for x in ['scholar', 'pubmed', 'scopus', 'ieee', 'acm']) else '') + ')'
    elif 'webfetch' in tool or 'curl' in tool or 'urllib' in tool: k = 'Executed — targeted page/API fetch (not a database search)'
    elif 'not run' in tool: k = 'Prepared but not executed'
    else: k = 'Other (local file read or tool loading)'
    sl.append(list(r) + [k])
style(sl, [16, 11, 12, 24, 60, 30, 30, 40, 40], 'Log')

au0 = wb0['Existing source audit']; au = wb.create_sheet('Existing source audit')
for r in au0.iter_rows(values_only=True): au.append(list(r))
style(au, [6, 40, 30, 6, 24, 20, 24, 30, 20, 24, 12, 24, 16, 60, 40, 40, 18], 'Audit')

ov = wb.create_sheet('Original v2 matrix (frozen)')
for r in m0.iter_rows(values_only=True): ov.append(list(r))
style(ov, [7, 48, 7, 20, 26, 34, 38, 34, 30, 60, 40, 36, 30], 'Orig', hdr='7F7F7F')

rm = wb.create_sheet('Read me')
for line in [
 'Evidence matrix — REVISED (Stage 1 of the Research Closure Protocol, 29 Nov 2026). The original 04_Evidence_Matrix.xlsx is unchanged; its matrix is frozen in the sheet “Original v2 matrix (frozen)”.',
 'IDs [1]–[180] are preserved and not renumbered. Record Status: ACTIVE, RETIRED (duplicate; see kept ID) or DROPPED (record not located). Retired and dropped rows are greyed and must not be cited.',
 'Verification Status uses the protocol labels: VERIFIED, PARTIALLY VERIFIED, SECONDARY ONLY, UNVERIFIED, NOT ACCESSIBLE, DROPPED. The mapping rule is in 04A_Evidence_Matrix_Change_Log.md §2; the original wording is kept in “Original v2 Verification Status”.',
 'Content Reading Level says how much of the source was read; Metadata Verification says how its bibliographic details were checked; Peer-review Status is separate from Publication Type.',
 'Numerical Traceability: for [1]–[39] and [62] each number carries location | version | status in Key Verified Findings. For other rows the location was not recorded at extraction; those numbers must be re-checked before citing.',
 'Retraction / Correction Check: not run for most rows. Crossref API is not on this session’s network allowlist and the Scholar Sidekick API is not subscribed; this is a Stage 3 task.',
 'Labels “Not verified (not extracted)”, “Not applicable”, “Not accessible” and “Secondary source only” mark missing information; nothing was inferred.',
 'Change log sheet: every cell changed from the original, with reason, supporting source, status and remaining uncertainty. Change IDs on each row point to it.',
 'Search log sheet: unchanged rows plus a “Search type” column. All executed searches were general web searches or targeted page fetches; none is a direct database search (Scopus, WoS, IEEE Xplore, ACM DL, SDL, Google Scholar).']:
    rm.append([line])
rm.column_dimensions['A'].width = 160
for c in rm['A']: c.alignment = Alignment(wrap_text=True)
wb.save(OUT)
from collections import Counter
print('changes', len(changes), 'rows changed', len({c['id'] for c in changes}))
print(Counter(rows[i]['Verification Status'] for i in order))
print(Counter(rows[i]['Record Status'] for i in order))
print(Counter(rows[i]['Peer-review Status'] for i in order))
print(Counter(c['field'] for c in changes))
subst={c['id'] for c in changes if not c['reason'].startswith(('RULE R2','RULE R3','RULE R1'))}
print('substantive rows', len(subst), sorted(subst, key=num))
print('no-url', [i for i in order if rows[i]['DOI / Stable URL'].startswith('Not verified')])
