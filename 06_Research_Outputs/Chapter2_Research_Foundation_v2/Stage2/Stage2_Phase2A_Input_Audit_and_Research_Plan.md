# Stage 2: Phase 2A Input Audit and Research Plan

*An Agentic Framework for Clinical Decision Support in Healthcare*, GP1 Research Track. 29 November 2026.

**Status:** Phase 2A is complete. Phase 2B (the expanded searches) has **not** started; it waits for your review of this plan and the decisions in §7. No searches have been counted, no sources added and no files changed, apart from one access test (§4).

---

## 1. Inputs inspected

| # | File | Inspected | Notes for Stage 2 |
|---|---|---|---|
| 1–3 | 00 README, 01 Critical Audit, 02 Expanded Search Log | Yes | 02 §7 holds the prepared database strings (concept blocks, date range, per-database syntax). Stage 2 reuses them. |
| 4 | 03 Verified Source Inventory | Yes | 180 entries. The 18 V2 leads (V2-L1 to V2-L18) are still UNVERIFIED; Liu et al. is V2-L8. |
| 5–6 | 04 REVISED matrix, 04A change log | Yes | The approved Stage 1 baseline: 174 active, 2 retired, 4 dropped. |
| 7–11 | 05 Gaps, 06 Comparative, 07 Mapping, 08 Outline, 09 Unresolved | Yes | Gap definitions G1–G13 (G10 replaced by G10′; G8 merged into G5) govern Stage 2. |
| 12 | 00 Research Closure Progress Log | Yes | Updated with this phase. |
| 13 | Stage2_External_Research_Addendum.md | Yes, every claim | Treated as leads only. Validation in §2. |
| 14 | Stage2_External_Source_Register.xlsx | Yes, both sheets, 12 rows | Validation in §2. |

## 2. Validation of the external research files

Each candidate was compared against all 180 matrix rows by DOI, arXiv ID, title words and first author. The decisions below are **provisional**: in Phase 2A I compared records but did not re-read the papers. Final decisions come in Phase 2C.

| Register entry | Matrix match | Provisional decision | Justification |
|---|---|---|---|
| MedQAbstain (Cocchieri et al., ACL 2026) | **[31]** (same DOI 10.18653/v1/2026.acl-long.1365) | **DUPLICATE: UPDATE [31]** | The addendum calls it "likely new"; it is already [31]. [31] has no numbers attributed, so Stage 2 should extract them with locations. |
| Knowing When to Abstain (Machcha et al., EACL 2026) | **[29]** (same DOI 10.18653/v1/2026.eacl-long.291) | **DUPLICATE: UPDATE [29]** | The addendum says to "compare carefully with [29] MedAbstain", as if these were two papers. They are one: MedAbstain is the benchmark introduced in [29]. |
| Tran & Kiela, arXiv:2604.02460 | **[22]** | **DUPLICATE: UPDATE [22]** | [22] already holds the v2 abstract (VERIFIED, preprint). |
| JAMA systematic review, doi 10.1001/jama.2024.21700 | **[40]** (and retired [157]) | **DUPLICATE: UPDATE [40] (CONFIRMED WITH CORRECTIONS)** | The addendum attributes it to "**Li et al.**", but the first author is **Bedi S.** (senior author Shah NH). The register's Year cell is corrupted (0.9995…). "519 studies / 5% real patient-care data" agrees with [40]. |
| Liu et al., npj Digit Med 2026, doi 10.1038/s41746-026-02443-6 | None (03 lead V2-L8, UNVERIFIED) | **CANDIDATE: verify, then [181]+** | New to the matrix. Still to check: authors, the 89.9% hallucination-filtering figure, the ">10× tokens, >2× latency" figures, and baselines. |
| Agweyu et al., Nature Med 2026, doi 10.1038/s41591-026-04503-6 | None | **CANDIDATE: verify, then [181]+** | New. Related setting to **[156]** Korom et al. (Kenyan primary care, arXiv preprint); whether the two studies share a programme or sites must be checked, not assumed. Arithmetic note: 4,693 + 4,654 = 9,347 analysed versus 9,691 enrolled, so the analysed population needs confirming. |
| CSEDB, npj Digit Med, doi 10.1038/s41746-025-02277-8 | None | **CANDIDATE: UNVERIFIED** | The register gives "Authors to verify" and an abstract taken from search results only. The DOI's "025" segment versus the stated 2026 year needs checking. Compare with [13] HealthBench and [14] MedHELM. |
| [9] AgentClinic (journal) | [9] | **DUPLICATE: UPDATE [9]**, with a number conflict | Addendum: "260 patient cases; 749 multilingual". Matrix [9]: AgentClinic-MedQA n = 215, MIMIC-IV n = 200 (arXiv v5); the journal reports 23 vs 24 biases. The counts are probably version-dependent and must be resolved per version, not merged. |
| [10] MedAgentBench (NEJM AI) | [10] | **DUPLICATE: UPDATE [10]**, with a version conflict | The addendum attributes 69.67% to the "original study". The matrix holds 69.67% from **arXiv v2**; the NEJM AI text was not read, and HAI news says "~70%" for the published version. Confirm in the journal. |
| [17] SourceCheckup (Nat Commun) | [17] | **DUPLICATE: UPDATE [17]**, with corrections | The addendum says the journal page "surfaced" 88.7% and 95.8%, which corroborates the V2 run but gives no location. 95.8% is a **construct conflict**: the addendum says verifier agreement on "a sample of 110 pairs", while the V2 notes say doctors agreed with the verifier's *unsupported* labels in 105/110. The addendum also calls 34.7% / 85.7% "withdrawn"; they are **unverified, not withdrawn**. |
| [19] MedAgentBoard (two register rows) | [19] | **DUPLICATE: UPDATE [19]** | The register lists [19] twice. The new DOI 10.52202/085713-4851 still needs verifying. The addendum's caution (not compute-matched) agrees with the matrix note on [19] (the same backbone is used in only some tasks). |

**Totals:**
- 12 register rows cover 11 distinct works:
  - 8 match existing IDs ([9], [10], [17], [19], [22], [29], [31], [40]).
  - **3 are genuinely new candidates** (Liu, Agweyu, CSEDB).
- The addendum's candidate list therefore overstates novelty: 4 of its 7 "likely new" items already exist.
- The addendum contains no fabricated sources that I could detect. Its errors are attribution and duplication errors.

## 3. Other duplicates and conflicts found in this audit

1. **[156] and Agweyu.** Possible overlap, as described in §2.
2. **[65] Optimization Paradox.** The matrix says "MAS generally outperformed single-agent systems". This is contrary evidence that 05/G7 must keep; Stage 3 verifies it.
3. **[120].** Han & Choi's KTAS multi-agent CDSS (arXiv:2408.07531) appeared in the access test. It reports MAS *superior* to single-agent and is not in the matrix; [120] is a different KTAS paper. Contrary evidence of this kind is a coverage priority.
4. **File-number collision.** The Stage 2 prompt numbers its outputs 10–17, but the Research Closure Protocol already reserves 11, 12 and 13 for the Stage 3 outputs. I propose renaming the Stage 3 files 18–20 (decision §7-B).

## 4. Database access, tested and expected

**Access test performed (29 Nov 2026, about 22:30 local).** In the built-in browser on your Mac, the Google Scholar query `"multi-agent" "clinical decision support" LLM` returned "حوالى ٣٬٤٦٠ نتيجة" (about 3,460 results), with result counts visible and no CAPTCHA.
- This was an **access test only**. It is not counted as a Stage 2 search and will be re-run and logged properly in 2B.
- The first page alone showed at least 3 relevant records not in the matrix:
  - Silveira et al., systematic review, *Applied Soft Computing* 2025;
  - Han & Choi, arXiv 2024;
  - Öğdü et al., *IEEE Access*.
- So direct database coverage is likely to change the evidence base, not just confirm it.

| Database | Route | Expected status | Needs from you |
|---|---|---|---|
| Google Scholar | Built-in browser, direct | **Accessible (tested)** | Nothing. Caveat: Scholar results are personalised and not exactly reproducible. I will record the date, the UI language (Arabic) and the screening depth. |
| PubMed / MEDLINE | Built-in browser, direct (public) | Expected accessible | One site approval |
| IEEE Xplore | Built-in browser; search and abstracts public | Expected: search yes, full text no | Site approval |
| ACM Digital Library | Built-in browser; search and abstracts public | Expected: search yes, full text partly | Site approval |
| ACL Anthology, NeurIPS proceedings, arXiv | Built-in browser / WebFetch | Accessible (used in Stage 1) | Site approvals |
| Saudi Digital Library (SDL) | Needs university sign-in | **Not accessible without you** | You sign in yourself in the built-in browser. I never see or type the password. |
| Scopus, Web of Science | Through SDL / university subscription | **Not accessible without you** | Same as SDL, if SDL links to them |
| Crossref API (metadata, retraction checks) | Shell | **Blocked** (not on the allowlist) | Optional: allow `api.crossref.org` in Settings → Capabilities |

If a database stays inaccessible, it will be logged "Not searched — access unavailable", and the team gets a ready-to-run query package (strings from 02 §7.3).

## 5. Most important missing research areas

1. **Fair-comparison evidence for G7.** The matrix has few medical studies with matched tokens, tools and retrieval. Targets:
   - equal-budget comparisons;
   - self-consistency/voting baselines in medicine;
   - coordination-failure audits;
   - cost and latency reporting.
2. **Hybrid deterministic–LLM prior art for G10′.** Much of 05's prior art (EndoGov, MedDEx, CDR-Agent, C-Mind, CPGPrompt, Guideline2Graph) is preprint-heavy. Targets:
   - peer-reviewed systems using guideline trees, calculators or rule engines with LLM extraction;
   - for each, the 10 questions of Workstream B.
3. **Contrary and positive multi-agent evidence**, such as Han & Choi (KTAS) and [65]. The search must look for these deliberately, not only for null results.
4. **Bidirectional escalation errors (G4′).** Under- and over-triage with LLMs, using peer-reviewed sources. The first-pass anchors [32] and [33] were dropped.
5. **Verifier error propagation (G11) and status stability (G2′).** Thinly covered; targets include NLI/LLM verifier false acceptance and rejection rates, and perturbation-induced status flips.
6. **Real-world and prospective evidence (Workstream F).** Only [156] (a preprint) and now Agweyu. Targets: other pragmatic trials and prospective evaluations, keeping null results.
7. **Saudi/GCC official texts (Workstream G).** [143]–[146] rest on secondary or non-official copies.
8. **Dataset suitability (Workstream E).** Which public datasets carry labels usable for multi-status, missing-information and escalation evaluation. This feeds decision D1.

## 6. Stage 2 research plan

### 6.1 Sequence

| Phase | Work | Output |
|---|---|---|
| 2B | Run query families per workstream in Google Scholar, PubMed, IEEE Xplore, ACM DL, ACL Anthology and NeurIPS proceedings, plus SDL/Scopus/WoS if you sign in. Then citation chaining from core papers ([9], [17], [19], [22], [29], [31], [55], [62], [65]) and from the three new candidates. Log every search as it runs. | `10_Stage2_Expanded_Search_Log.md` (running) |
| 2C | Deduplicate against the 180 IDs. Verify each kept record against primary pages (protocol §7, 15 steps). Compare preprint and published versions. Extract numbers with locations. Settle the decisions for the 11 register works. | Candidate register (working) |
| 2D | Assign [181]+ to verified, accepted records only. Build deliverables 11–16. Run an independent QC (a separate check script plus a fresh reviewer) and write 17. Update the progress log, then stop. | 11–17; updated progress log |

### 6.2 Query families

Built from 02 §7.1 concept blocks and the prompt's §6 examples. Exact strings are adapted per database and logged verbatim.

| Workstream | Core query family (Scholar form) | Gaps |
|---|---|---|
| A: MAS vs single agent | `("multi-agent" OR "agentic") (medical OR clinical) (benchmark OR evaluation) ("single-agent" OR "single LLM")`; `("equal compute" OR "token budget" OR "inference cost") "multi-agent" LLM`; `"self-consistency" OR "majority voting" medical "multi-agent"` | G7, RQ4 |
| B: Hybrid deterministic–LLM | `(neuro-symbolic OR "rule-based" OR deterministic OR "decision tree" OR guideline) LLM "clinical decision support"`; `"clinical calculator" LLM agent`; `LLM extraction "deterministic" validation clinical` | G10′ |
| C: Uncertainty, abstention, escalation | `(medical OR clinical) LLM (abstention OR "selective prediction" OR "conformal prediction" OR calibration)`; `LLM triage (undertriage OR overtriage OR "over-triage")`; `"missing information" OR "incomplete information" clinical LLM "ask"` | G3, G4′, G2′ |
| D: RAG and verification | `medical (RAG OR "retrieval-augmented") (citation OR attribution OR "source support")`; `("claim verification" OR "fact-checking" OR NLI) medical LLM verifier agreement`; `verifier "false acceptance" OR "error propagation" LLM` | G6a, G6b, G11 |
| E: Benchmarks and datasets | `clinical LLM benchmark (abstention OR escalation OR "missing information")`; `"label quality" OR "annotation error" medical benchmark LLM` | G5, G12, D1 |
| F: Real-world evidence | `LLM "clinical decision support" (randomized OR "cluster-randomized" OR prospective OR pragmatic)` | Scope, P1 |
| G: Saudi/GCC | Official sites (sdaia.gov.sa, sfda.gov.sa, moh.gov.sa) plus `Saudi healthcare AI governance` in Scholar and SDL | Context, D8 |

### 6.3 Screening and counting rules

- **Date range:** 2022 to November 2026 for LLM work. Classical CDSS has no lower bound, but only foundational works are kept.
- **Screening depth:**
  - Google Scholar: the first 50 results per query, sorted by relevance (5 pages).
  - PubMed, IEEE Xplore and ACM DL: all results when there are ≤ 100; otherwise the first 100 by relevance.
  - The depth used is logged for every query.
- **Counts:** only counts shown on screen are logged. Nothing is estimated, and the earlier web-search screening (2,715) is never converted into database hits.
- **Inclusion:** original studies or systematic reviews directly relevant to P1–P4 / RQ1–RQ4 or to a gap.
- **Exclusion:** off-topic, non-scholarly, no full record, or duplicate. The reason is logged.
- **Preprints:** kept only with a label, and never used as the sole support for a gap.
- **IDs:** [181]+ are assigned in 2D only, in order of acceptance, after deduplication. A duplicate updates its existing ID. A preprint and its published version share one ID with separate version notes, unless their methods or results differ materially; then each gets its own record.
- **Volume:** there is no target count. I expect roughly 15–40 accepted additions, but the number will be whatever the evidence supports.

### 6.4 Verification standard

- Every accepted source goes through protocol §7 steps 1–15.
- An abstract-only reading caps the record at PARTIALLY VERIFIED.
- Every number carries version | location | status.
- Retraction checks are run on the publisher page or PubMed notice where reachable; otherwise the record says "Not independently verified".

## 7. Decisions needed before Phase 2B

| # | Decision | Options | My recommendation |
|---|---|---|---|
| A | **SDL / Scopus / WoS access** | (1) You sign in to SDL in the built-in browser and I run the searches. (2) The team runs the prepared queries and sends exports (RIS/CSV). (3) Log them "Not searched — access unavailable". | (1) is the most complete. The Seminar specifically asks for Scholar and SDL, so (3) leaves a known gap. |
| B | **File numbering** | Keep the Stage 2 files as 10–17 (per this prompt) and rename the Stage 3 files 18–20 (11 → 18 Core Source Verification, 12 → 19 Team Decision Register, 13 → 20 Final Closure); or another scheme | Rename Stage 3 to 18–20 |
| C | **Screening depth** (§6.3) | 50 per Scholar query / 100 per database, or deeper | As proposed. It keeps the search reproducible and the effort finite. |
| D | **Site approvals** | Approve, when prompted: PubMed, IEEE Xplore, ACM DL, ACL Anthology, NeurIPS proceedings, nature.com, and publisher sites for verification | Approve with "site" scope to reduce interruptions |
| E | **Crossref (optional)** | Allow `api.crossref.org` | Allow it. It enables batch DOI and retraction checks here and in Stage 3. |

## 8. What has not been done (honest status)

- No Stage 2 searches have been run or counted. The single Scholar query in §4 was an access test.
- The external register entries were **compared with the matrix**, not re-verified against the papers. That happens in 2C.
- No IDs have been assigned. Neither the matrix nor files 00–09 have been changed.
- No Chapter 2 prose.
