# 00 Research Closure Progress Log

Research Closure Protocol for the GP1 Chapter 2 research foundation, *An Agentic Framework for Clinical Decision Support in Healthcare*. Use this file to resume work in a new session without repeating completed steps.

## Current stage

**Stage 2 (Phases 2A–2D) — complete; AWAITING USER REVIEW AND APPROVAL. Stage 3 has NOT started.**
Stage 1 was explicitly approved by the user (29 Nov 2026). Stage 2 runs under the user's Stage 2 Master Prompt (phases 2A–2D).

| Stage | Status | Date |
|---|---|---|
| Stage 1: Evidence matrix repair and inventory cleanup | **Approved** | 29 Nov 2026 |
| Stage 2, Phase 2A: input audit and plan | Approved (user decisions A–E) | 29 Nov 2026 |
| Stage 2, Phases 2B–2D: searches, verification, deliverables 10–17 | **Complete, awaiting approval** | 29 Nov 2026 |
| Stage 3: Core source verification, decision register and closure | Not started | |

## Completed tasks (Stage 1)

1. Read the package (00–09).
2. Inspected all four workbook sheets:
   - Evidence matrix: 180 rows × 13 columns.
   - Search log: 545 rows.
   - Existing source audit: 39 rows.
   - Read me.
   - The workbook contains no formulas.
3. Applied every correction in 09 §3:
   - Duplicates: [157] retired (kept [40]); [50] retired (kept [175]).
   - Themes:
     - [1]–[4] and [147]–[149] changed to Classical CDSS.
     - The empty themes of [5], [20], [25], [27], [31], [34], [35] and [37] were assigned.
     - [23], [30], [32] and [33] were marked Dropped.
   - Specific source fixes:
     - [1]: the internal contradiction was removed.
     - [17]: journal and preprint figures were separated; 34.7%, 85.7%, 88.7% and 95.8% are UNVERIFIED.
     - [29]: EACL 2026; the arXiv figures are flagged.
     - [55]: author conflict and title change resolved.
     - [58]: year marked Not verified.
     - [59]: authors added from arXiv.
     - [62]: the conflict is explained by arXiv versions v1 and v3; numbers are separated by version.
     - [114]: year 2026.
     - [143]: the edition actually read is recorded.
     - [178], [60], [120], [180]: peer review marked UNVERIFIED.
     - [23], [30], [32], [33]: dropped.
4. Re-checked metadata for 11 records. For 9 of them the check was made on primary pages on 29 Nov 2026.
5. Added columns:
   - Record status, peer-review status, version used, DOI/URL, numerical traceability, reading level, metadata verification, retraction check, original status and change IDs.
6. Applied labelling rules:
   - Labels were normalised (rules R1–R3).
   - Empty fields now carry explicit labels.
   - Verification statuses use the protocol vocabulary, with a conservative mapping.
7. Logged every cell change: 434 changes, 57 of them substantive across 35 records.
8. Ran an independent scripted review (`review.py`): 26/26 checks pass after two fixes.

## Pending tasks

**Stage 1:**
- User review and approval.

**Stage 2** (after approval):
- Run the prepared database queries (02 §7) in Google Scholar, SDL, Scopus, WoS, IEEE Xplore and ACM DL, where accessible.
- Record access limits.
- Screen and deduplicate the results.
- Assign [181]+ only to verified, accepted records.
- Produce 10 and 10A.
- Update 03, the REVISED matrix and this log.
- Add the newer PhysioNet notice (24 Sep 2025) as a candidate source.

**Stage 3:**
- Core-source verification (09 §1).
- Metadata re-verification for [40]+.
- Recording of number locations for core sources.
- Retraction checks.
- Saudi/GCC institutional texts.
- Decision register D1–D9.
- Outputs 18, 19 and 20 (renumbered from 11–13 by decision B).

## Files created or modified

All Stage 1 files are in `06_Research_Outputs/Chapter2_Research_Foundation_v2/Stage1/`.

| File | Action |
|---|---|
| `04_Evidence_Matrix_REVISED.xlsx` | Created. Sheets: Evidence matrix (23 columns), Change log, Search log (+ search-type column), Existing source audit, Original v2 matrix (frozen), Read me |
| `04A_Evidence_Matrix_Change_Log.md` | Created |
| `00_Research_Closure_Progress_Log.md` | Created (this file) |
| `repair.py`, `review.py`, `make_log.py` | Created: reproducible repair, independent check and log generator |
| `04_Evidence_Matrix.xlsx` and files 00–09 | **Not modified** |

## Important findings

- **[62] MedAgentAudit:** the "conflict" between streams comes from two arXiv versions.
  - v1 (Oct 2025): first author Gu, 10 authors, 3,600 logs, flawed consensus 19.7%, κ = 0.82.
  - v3 (May 2026): first author Zhu, 14 authors, 14,400 audited cases, 16.63% / 98.42%.
  - The v1 figures do not appear in v3, so the two sets must never be combined.
- **[55]:** Shao is first author. The title changed in v3 (16 Jun 2026) to "MedicalAgentsBench for Complex Medical Reasoning…".
- **[178]:** the authors' repository gives J. Healthc. Inform. Res. 10:731–748 (2026), doi 10.1007/s41666-026-00239-7. This is not yet confirmed on the publisher's site.
- **[180]:** this is an ICML 2026 workshop poster. arXiv 2605.10286 by the same authors is a different paper (AgentRx).
- **[37]:** PhysioNet posted a newer notice (24 Sep 2025). It strongly recommends local models and sets zero-retention / no-training / no-human-review conditions for cloud services. This bears on decision D2.
- **Search log:** every executed search is a general web search or a targeted page fetch. None is a direct database query. Rows labelled with a database name ran through a general search engine and are now marked so.
- **Numbers:** 110 rows hold numbers whose page, table or section was never recorded. They are flagged, not treated as verified.

## Unresolved blockers

1. **Tool access:**
   - The Crossref API is not on this session's network allowlist.
   - The Scholar Sidekick API returns "not subscribed".
   - WebFetch opens only URLs that a search returned.
   - As a result, the batch DOI and retraction checks for all 180 records cannot run.
   - Fix: allow `api.crossref.org` in claude.ai Settings → Capabilities, or provide a Scholar Sidekick key.
2. **Blocked pages:** PMC full texts are behind a captcha (affects [17], [26], [40] and others).
3. **Stage 2 databases:** Scopus, WoS, IEEE Xplore full text, ACM DL full text and SDL need the university login. Claude cannot use credentials or get past the login.
   - Possible routes: the team runs the prepared queries and shares the exports, or a browser session the student signs into.
   - **Decision needed at the Stage 2 start.**

## Decisions awaiting approval

| Item | Who |
|---|---|
| Approve Stage 1 outputs | User |
| How Stage 2 reaches login-only databases (team-run exports vs signed-in browser vs "Not searched — access unavailable") | User / team |
| D1–D9 (09 §5) | Team / supervisor (Stage 3 register) |

## Stage 2, Phase 2A (29 Nov 2026)

- **Inputs inspected:** files 00–09, the REVISED matrix, 04A, this log, and the two external files.
- **External register:** 12 rows covering 11 works.
  - 8 duplicate existing IDs: [9], [10], [17], [19], [22], [29], [31] and [40].
  - The register mislabels MedQAbstain = [31], Knowing When to Abstain = [29] and Tran & Kiela = [22] as likely new.
  - The JAMA review is wrongly attributed to "Li et al."; it is Bedi et al. [40].
  - 3 are new candidates: Liu (npj DM 2026), Agweyu (Nat Med 2026) and CSEDB.
- **Conflicts logged:**
  - [9]: case counts.
  - [10]: arXiv vs NEJM AI version.
  - [17]: 95.8% construct, and "withdrawn" vs unverified.
  - [156] vs Agweyu: possible overlap.
- **Access test:** direct Google Scholar in the built-in browser works and shows counts (about 3,460 results for one test query). This was not counted as a search.
- **Decisions pending (Phase 2A §7):**
  - A: SDL/Scopus/WoS access.
  - B: renumber Stage 3 files to 18–20.
  - C: screening depth.
  - D: site approvals.
  - E: Crossref.
- **Files:**
  - `Stage2/Stage2_Phase2A_Input_Audit_and_Research_Plan.md`
  - This log has moved to `Chapter2_Research_Foundation_v2/00_Research_Closure_Progress_Log.md`.
  - The Stage 1 copy is kept for history.

## Stage 2, Phases 2B–2D (29 Nov 2026)

- **User decisions applied.**
  - A: SDL login by the user. PSAU access goes through Blackboard → SDL → OCLC EZproxy.
  - B: Stage 3 files renumbered 18–20.
  - C: screening depth 50 (Scholar) / 100 (others), with documented shortfalls.
  - D: site approvals limited to academic and publisher sites.
  - E: Crossref deferred.
- **Searches (23 log entries).**
  - PubMed: PM1–PM7.
  - IEEE Xplore: IE1–IE2.
  - arXiv: AX1–AX2.
  - Google Scholar: GS1–GS4 (plus GS0, the access test).
  - Web of Science via SDL: WS1–WS3.
  - ACM via SDL: AC2.
  - Failed attempts, logged: GS1-FAIL (CAPTCHA) and AC1-FAIL (Cloudflare).
  - Public web search for Saudi sources: WG1-3.
  - Scopus: not searched (not in the SDL A–Z list).
- **Counts.**
  - 1,420 records screened (title level).
  - 46 hits on existing IDs.
  - 128 duplicates within Stage 2.
  - 1,079 excluded.
  - 167 shortlisted.
  - **26 new IDs, [181]–[206]**, verified at abstract level (all PARTIALLY VERIFIED).
  - 17 updates to existing IDs.
  - 143 candidates held in a pool (no ID).
- **Key findings.**
  - The external register overstated novelty: 8 of its 11 works already exist in the matrix.
  - [17] journal figures are verified at section level.
  - [156] and [182] are related but distinct studies.
  - G7 evidence runs in both directions ([187], [188], [200] vs [181], [198], [199]); no medical study matched on tokens, tools and retrieval was found.
  - G10′ prior art is now peer-reviewed ([184]–[187]).
  - Bidirectional escalation errors are documented ([190], [191], [193]).
- **Change proposals (not applied).**
  - CP1–CP5 (15 §8), including a rules-only baseline (P-B1) and a self-consistency baseline at equal tokens (P-B2).
- **Deliverables** (`Stage2/`):
  - 10 – Expanded Search Log
  - 11 – New Source Inventory
  - 12 – Evidence Matrix Additions (xlsx)
  - 13 – Comparative Analysis
  - 14 – Research Gaps Update
  - 15 – Project Implications
  - 16 – Unresolved Issues
  - 17 – Quality Control Report
  - Scripts: `data_stage2.py`, `build_stage2.py`, `make_md.py`, `qc_stage2.py`, `log/searches.jsonl`, `log/chk.py`
- **QC:** 21/21 automated checks pass. 7 concrete errors were found and corrected (17 §2).
- **Open items (16).**
  - Not yet screened to depth: WoS WS2/WS3 and ACM.
  - Pool of 143 candidates not verified.
  - Crossref needed for retraction checks in Stage 3.
  - Official SDAIA texts still missing.

## Stage 2 addendum: eight uploaded papers (30 Nov 2026)

- **Trigger:** the user's "MASTER PROMPT: Stage 2 Research Expansion, Source Verification & Evidence Integration", with 8 PDFs (N1–N8). Instruction: "Start with Phase 2A-1 only."
- **Phase 2A-1 done:** `Stage2_Addendum/Stage2_Phase2A1_Eight_Papers_Preliminary_Audit.md`.
- **Decisions:**

  | Paper | Decision |
  |---|---|
  | N1 | NEW_SOURCE_CANDIDATE |
  | N2 | VERSION_RELATIONSHIP_UNRESOLVED (excluded at title level in AX1 #60 / IE1 #21; to be re-opened) |
  | N3 | NEW_SOURCE_CANDIDATE, high priority (Hawashin et al., Clinical eHealth 2026) |
  | N4–N8 | REJECTED_FROM_CORE_EVIDENCE |

- **No ID assigned. Files 10–17 unchanged.** Any new IDs will start at [207].
- **Open:**
  - Q1: file-number 18 conflict with Stage 3.
  - Q2: the Stage 2 approval route.
  - Q3–Q6: listed in the audit, §8.

## Exact next action

**Current (addendum):** wait for the user's approval of Phase 2A-1 and the answers to Q1–Q6. Then run addendum 2B (searches S1–S5 as approved), 2C (full-text checks, the Hawashin-vs-project comparison, the G10′ reassessment), and 2D (change-logged updates to 10–17, the audit report file, QC). Stop after each phase if the user asks. Do not start Stage 3. Do not draft Chapter 2.

**Previous instruction (still pending):** wait for the user's approval of Stage 2, or change requests.
- **If changes are requested:** edit `data_stage2.py` or the search log, re-run `build_stage2.py`, then `make_md.py`, then `qc_stage2.py`, and ask for approval again.
- **If approved:** start Stage 3 and produce:
  - 18_Core_Source_Verification_Report.md
  - 19_Team_Decision_Register.md
  - 20_Final_Research_Closure_Report.md

  Begin by enabling Crossref (D-S2-4) and verifying the top candidates in the pool. Do not draft Chapter 2.

**Previous Phase 2A instruction (completed):**

**Current (Stage 2):** wait for the user's review of the Phase 2A plan and the decisions A–E. Then run Phases 2B → 2C → 2D and stop at the end of Stage 2. Do not start Stage 3.

**Previous Stage 1 instruction (completed):**

Wait for the user's explicit Stage 1 approval or change requests.
- **If changes are requested:** edit `repair.py`, rerun `repair.py`, then `review.py`, then `make_log.py`, update this log, and ask for approval again.
- **If approved:** start Stage 2 by reading 02 §7 and settling how the login-only databases will be reached.
