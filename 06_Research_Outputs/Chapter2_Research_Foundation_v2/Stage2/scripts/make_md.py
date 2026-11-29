import json, sys
sys.path.insert(0, '/home/claude/ch2v2/stage2')
from data_stage2 import NEW, UPD
L = [json.loads(l) for l in open('/home/claude/ch2v2/stage2/log/searches.jsonl')]
C = json.load(open('/home/claude/ch2v2/stage2/counts.json'))
P = json.load(open('/home/claude/ch2v2/stage2/pool.json'))
OUT = '/home/claude/ch2v2/stage2/out/'
e = lambda s: str(s).replace('|', '/').replace('\n', ' ')
EX = {'E1': 'not a clinical decision/reasoning task, or not health', 'E2': 'domain system or single-model study; title shows no evaluation usable for the gaps (title-level)',
      'E3': 'review, survey, commentary, position paper or book-chapter overview', 'E5': 'patient- or lay-facing tool (outside physician-facing scope)', 'E6': 'earlier version of a record already counted',
      'E7': 'perception/attitude/adoption survey (not a governance source)', 'E8': 'MAS efficiency/optimisation method with no single- vs multi-agent budget-matched comparison (title-level)',
      'E9': 'thesis, conference abstract or non-indexed grey literature', 'E10': 'biomedical scientific-claim or misinformation fact-checking, not verification of clinical LLM outputs'}
# ---------------- 10 ----------------
A = []
a = A.append
a('# 10 Stage 2 Expanded Search Log')
a('')
a('*An Agentic Framework for Clinical Decision Support in Healthcare*: GP1 Research Track, Stage 2 of the Research Closure Protocol. All searches were run on **29 November 2026** in the Claude desktop app\'s built-in browser on the student\'s Mac.')
a('')
a('**This is not a systematic review.**')
a('- Screening was at title level, to a fixed depth per query.')
a('- One reviewer screened, so there was no dual screening.')
a('- No protocol was registered.')
a('- The counts below are the real numbers shown on screen and screened. They must not be presented as a PRISMA systematic review.')
a('')
a('## 1. What was searched, and how')
a('')
a('| Database / platform | Access route | Status | Searches |')
a('|---|---|---|---|')
for row in [
 ('PubMed / MEDLINE', 'Public site, built-in browser', 'Searched directly', 'PM1-PM7'),
 ('IEEE Xplore', 'Public search (no sign-in), built-in browser', 'Searched directly (metadata only; full text not used)', 'IE1, IE2'),
 ('arXiv', 'arXiv advanced search, built-in browser', 'Searched directly (preprint server)', 'AX1, AX2'),
 ('Google Scholar', 'Built-in browser', 'Searched directly, after one CAPTCHA that the user solved; one attempt blocked (HTTP 429)', 'GS0 (access test), GS1-FAIL, GS1-GS4'),
 ('Web of Science Core Collection', 'SDL > OCLC EZproxy; the user signed in through PSAU Blackboard', 'Searched directly', 'WS1-WS3'),
 ('ACM Digital Library', 'Public site blocked by Cloudflare (403); reached through the SDL proxy', 'Public: failed. Via SDL: searched directly', 'AC1-FAIL, AC2'),
 ('Saudi Digital Library (SDL)', 'Login link for the digital repository does not list PSAU; publisher databases reached through the PSAU LMS', 'Used as the gateway to WoS and ACM. SDL\'s own discovery search was not run', '-'),
 ('Scopus', 'Not in the SDL A-Z list of 76 databases (checked 29 Nov 2026)', '**Not searched: access unavailable**', '-'),
 ('ACL Anthology, NeurIPS proceedings', 'Used for record verification only', 'Not searched as databases; the NeurIPS page did not load', '-'),
 ('Official Saudi sites (SDAIA, SFDA)', 'Public web search (WebSearch tool) and the SFDA site', 'Public web search, not a database search', 'WG1-3')]:
    a('| ' + ' | '.join(row) + ' |')
a('')
a('## 2. Study-selection summary (PRISMA-style, counts as recorded)')
a('')
a('| Stage | Count | Note |')
a('|---|---|---|')
a(f'| Database searches executed and screened | {C["db_runs"]} | Plus 1 access test, 2 failed attempts and 1 public web search (23 log entries in total) |')
a('| Results shown by databases | not summed | Each count is a per-query total, as displayed (for example "337 results"). These totals overlap and are not de-duplicated, so they cannot be added up |')
a(f'| Records screened (title + venue) | **{C["screened"]}** | The screening depth for each query is recorded in §3 |')
a(f'| Already in the matrix [1]-[180] | {C["exist"]} | They update existing IDs and get no new ID |')
a(f'| Duplicates of a record already seen in an earlier Stage 2 query | {C["s2dup"]} | |')
a(f'| Excluded at title level | {sum(C["excl"].values())} | ' + '; '.join(f'{k} {v}' for k, v in sorted(C['excl'].items(), key=lambda x: int(x[0][1:]))) + ' |')
a(f'| Shortlisted (screened in) | **{C["short"]}** | |')
a(f'| Full record + abstract checked on a primary page | 26 new + 17 updates | Abstract level only. Full text was read for the [17] and [9] journal pages only |')
a(f'| New IDs assigned ([181]-[206]) | **{C["new"]}** | 24 from the shortlist plus 2 external-register candidates found by DOI ([181], [183]) |')
a(f'| Shortlisted but not yet verified (no ID) | {C["pending"]} | Held in the candidate pool (workbook 12) |')
a('| Full texts sought / unavailable | not counted systematically | PMC full texts blocked by CAPTCHA; journal pages at nature.com readable |')
a('')
a('Check: 46 + 128 + 1,079 + 167 = 1,420 screened records.')
a('')
a('Exclusion codes: ' + '; '.join(f'**{k}** {v}' for k, v in EX.items()) + '.')
a('')
a('## 3. Complete search records')
a('')
for r in L:
    a(f'### {r["qid"]} - {r["db"]}')
    a('')
    a(f'- **Type:** {r["type"]}')
    a(f'- **Date:** {r["date"]}')
    a(f'- **Workstream:** {r["workstream"]}')
    a(f'- **Query:** `{r["query"]}`')
    a(f'- **Filters / sort:** {r["filters"]}')
    a(f'- **Results shown:** {r["visible_count"]}')
    a(f'- **Screened:** {r["screened"]} ({r["screen_level"]})')
    if r['existing']: a('- **Already in matrix:** ' + '; '.join(f'{k} at position {v}' for k, v in r['existing'].items()))
    if r.get('stage2_dup'): a('- **Duplicates of earlier Stage 2 queries (positions):** ' + '; '.join(f'{k}: {v}' for k, v in r['stage2_dup'].items()))
    if r['shortlist']:
        a(f'- **Shortlisted ({len(r["shortlist"])}):**')
        for kx, v in r['shortlist'].items(): a(f'  - #{kx} {e(v)}')
    if r['excluded']:
        a('- **Excluded (positions by reason):**')
        for kx, v in r['excluded'].items(): a(f'  - {kx}: {v}')
    if r['notes']: a(f'- **Notes:** {e(r["notes"])}')
    a('')
a('## 4. Query package for the team (not executed by Claude)')
a('')
a('| Database | Reason not run | Strings to use |')
a('|---|---|---|')
a('| Scopus | Not available through SDL | 02 §7.3 Scopus strings; also run WS1-WS3 as `TITLE-ABS-KEY(...)` with `PUBYEAR > 2021` |')
a('| SDL discovery (EDS) | Time | WS1-WS3 terms in SDL "بحث متقدم", limited to peer-reviewed and 2022-2026 |')
a('| WoS WS2/WS3 beyond the screened depth | Virtual list rendering / budget | Re-run WS2 (267 results) and WS3 (102) and screen positions 43-100 |')
a('| IEEE Xplore and ACM full text via SDL | Not needed for title screening | Use for full-text checks of IE1/IE2/AC2 shortlist items |')
a('')
a('Record each run with: database, date, exact string, filters, results shown, export filename (RIS/CSV), records screened, decisions.')
open(OUT + '10_Stage2_Expanded_Search_Log.md', 'w').write('\n'.join(A) + '\n')

# ---------------- 11 ----------------
B = []; b = B.append
b('# 11 Stage 2 New Source Inventory')
b('')
b('This inventory covers new sources [181]-[206] and Stage 2 updates to existing IDs. IDs [1]-[180] are unchanged.')
b('')
b('**How the 26 new sources were checked.** Each one passed both of these checks before getting an ID:')
b('- a duplicate check against all 180 records (DOI, arXiv ID, title);')
b('- a check of its record on a primary page (PubMed, publisher, arXiv or WoS) on 29 Nov 2026.')
b('')
b('**Reading level:** abstract only. That is why every new source is **PARTIALLY VERIFIED** and none is VERIFIED.')
b('')
b('## 1. Decisions on the external register (Stage2_External_Source_Register.xlsx)')
b('')
b('| Register entry | Decision | Justification | Supporting source |')
b('|---|---|---|---|')
for row in [
 ('MedAgentBoard (two rows)', 'DUPLICATE - UPDATE EXISTING ID [19]', 'Same work. The register\'s DOI 10.52202/085713-4851 could not be verified (NeurIPS page did not load). arXiv 2505.12371 confirmed as its preprint.', 'AX1 #59; attempted proceedings page'),
 ('AgentClinic (journal)', 'DUPLICATE - UPDATE EXISTING ID [9] (CONFIRMED WITH CORRECTIONS)', 'Journal counts 260 / 749 / 23 biases confirmed. These are different subsets from the arXiv v5 counts in the matrix, not a contradiction. The register calls it "one-tenth"; the text says "below a tenth".', 'nature.com s41746-026-02674-7'),
 ('MedAgentBench (NEJM AI)', 'DUPLICATE - UPDATE EXISTING ID [10] (PARTIALLY VERIFIED)', '69.67% is attributed to the journal version but was verified only in arXiv v2. Journal page not opened.', 'Matrix [10]'),
 ('SourceCheckup (Nat Commun)', 'DUPLICATE - UPDATE EXISTING ID [17] (CONFIRMED WITH CORRECTIONS)', '88.7%, 34.7%, 85.7% and 95.8% now located in the journal Results. Corrections to the register: (a) the figures were unverified, not "withdrawn"; (b) 95.8% is doctors\' agreement with "unsupported" labels, and 105/110 is a separate count (105/110 = 95.5%).', 'nature.com s41467-025-58551-6'),
 ('MedQAbstain (ACL 2026)', 'DUPLICATE - UPDATE EXISTING ID [31]', 'Register said "likely new"; same DOI as [31].', 'Matrix [31]'),
 ('Knowing When to Abstain (EACL 2026)', 'DUPLICATE - UPDATE EXISTING ID [29]', 'Register treats it as separate from "[29] MedAbstain"; it is [29] (MedAbstain is its benchmark).', 'Matrix [29]'),
 ('Tran & Kiela arXiv 2604.02460', 'DUPLICATE - UPDATE EXISTING ID [22]', 'Same arXiv ID.', 'Matrix [22]; AX2 #61'),
 ('JAMA systematic review', 'DUPLICATE - UPDATE EXISTING ID [40] (CONFIRMED WITH CORRECTIONS)', 'Register Year cell corrupted (0.9995...). The addendum names "Li et al."; the first author is Bedi S.', 'Matrix [40]'),
 ('Liu et al. npj Digit Med 2026', 'PARTIALLY VERIFIED -> new ID [181]', 'PubMed 41708802; all abstract numbers match the register.', 'PubMed'),
 ('Agweyu et al. Nat Med 2026', 'PARTIALLY VERIFIED -> new ID [182]', 'PubMed 42362867. Volume and pages added (32(8):3032-3039). Overlap with [156] assessed (§3).', 'PubMed; arXiv 2507.16947'),
 ('CSEDB npj Digit Med', 'PARTIALLY VERIFIED -> new ID [183]', 'Authors now known (Wang S et al., 38 authors), Art. 91, vol 9 (2026). Abstract numbers match.', 'nature.com s41746-025-02277-8')]:
    b('| ' + ' | '.join(row) + ' |')
b('')
b('No register entry was REJECTED. None of its sources looks fabricated; its errors are in attribution and duplicate detection.')
b('')
b('## 2. New sources [181]-[206]')
b('')
b('| ID | Short name | Type / peer review | Version read | Gaps | Stance on multi-agent premise | Status |')
b('|---|---|---|---|---|---|---|')
for n in NEW:
    b(f'| {n["id"]} | {e(n["short"])} | {e(n["ptype"])} | {e(n["version"])} | {e(n["relevance"])} | {e(n["stance"])} | {n["status"]} |')
b('')
for n in NEW:
    b(f'**{n["id"]}** {e(n["ref"])}')
    b(f'- **Theme:** {n["theme"]}')
    b(f'- **Peer review:** {n["peer"]}')
    b(f'- **URL:** {n["url"]}')
    b(f'- **Design:** {e(n["method"])}')
    b(f'- **Data:** {e(n["dataset"])}')
    b(f'- **Baseline:** {e(n["baseline"])}')
    b(f'- **Findings (claim | location | version | status):** {e(n["findings"])}')
    b(f'- **Compute / cost:** {e(n["compute"])}')
    b(f'- **Limits:** {e(n["limits"])}')
    b(f'- **Verified via:** {n["meta"]}')
    b(f'- **Retraction check:** not done')
    b(f'- **Found in:** {n["found"]}')
    b('')
b('## 3. The [156] / [182] overlap question')
b('')
b('The two are **related but distinct studies**. They should not be merged, and they should not be treated as independent evidence from unrelated settings.')
b('')
b('| | [156] Korom et al. (arXiv 2507.16947, preprint) | [182] Agweyu et al. (Nat Med 2026) |')
b('|---|---|---|')
b('| Design | Quality-improvement study | Pragmatic cluster-randomised trial (PACTR registered) |')
b('| Setting | Penda Health, Nairobi; 15 clinics | 16 primary-care facilities, Kenya; Penda Health among affiliations |')
b('| Sample | 39,849 visits | 9,691 patients; 103 clinical officers |')
b('| Outcome | Physician-rated diagnostic/treatment errors (16% and 13% relative reductions) | 14-day expert-adjudicated treatment failure (2.2% vs 2.0%, aOR 0.77, P = 0.13) |')
b('| Tool | "AI Consult" | Not named in the abstract |')
b('| Shared authors | Korom, Kiptinness, Adan | Korom, Kiptinness, Adan |')
b('')
b('**Unresolved:** whether [182] used AI Consult, and whether the clinics or time periods overlap. Neither abstract says. When both are cited, describe them as two evaluations in the same health network.')
b('')
b('## 4. Updates to existing IDs (no new ID)')
b('')
b('| ID | Field | Update | Source | Status | Remaining uncertainty |')
b('|---|---|---|---|---|---|')
for u in UPD:
    b('| ' + ' | '.join(e(x)[:600] for x in u) + ' |')
b('')
b('## 5. Candidate pool (screened in, not verified, no ID)')
b('')
b(f'There are {sum(1 for p in P if not p["decision"])} shortlisted records with no ID yet; they are listed in workbook 12, sheet "Stage 2 candidate pool". Those that matter most for the gaps:')
b('- **G10prime prior art:**')
b('  - Lin et al. "Evidence-graded decision authorization" (medRxiv)')
b('  - CliCARE (WS2 #11)')
b('  - GC-DPG (WS2 #39)')
b('  - TRAG (WS3 #40)')
b('  - MAGDA (WS1 #91)')
b('  - Ucdal & Ekingen neuro-symbolic system vs physicians (BMC Med Inform Decis Mak; GS2 #25, WS1 #40)')
b('  - Safranek HEART score (PM2 #22)')
b('  - CORE-Acu (GS2 #33)')
b('  - Provably safe action spaces (IE1 #53)')
b('- **G7:**')
b('  - MAP (PM1 #42)')
b('  - Almasoud rare-disease MAS architectures (GS1 #8)')
b('  - Feng diagnostic teams (GS1 #49)')
b('  - "Structure matters" (AX1 #34)')
b('  - ACM BCB 25 safety evaluation (AC2 #27)')
b('- **G11 / G12:**')
b('  - Artemenko "agreement does not track truth" (GS4 #1)')
b('  - Zhou single-reference benchmarks (GS2 #20)')
b('  - "Clinical warrant" (WS3 #7)')
b('  - multi-agent audit (AX1 #21)')
b('  - contamination percolation (IE1 #99)')
b('- **G6a / G6b:**')
b('  - Vladika atomic fact checking (PM5 #99)')
b('  - MedCite (GS4 #23)')
b('  - MedRAGChecker (GS4 #19)')
b('  - Zhou automated fact-checking assessment (GS4 #5)')
b('- **Reviews worth tracing (not for numbers):**')
b('  - Silveira SR, Appl Soft Comput 2025 (GS2 #15)')
b('  - Gorenshtein neuro-symbolic SR (GS2 #45)')
open(OUT + '11_Stage2_New_Source_Inventory.md', 'w').write('\n'.join(B) + '\n')
print('ok')
