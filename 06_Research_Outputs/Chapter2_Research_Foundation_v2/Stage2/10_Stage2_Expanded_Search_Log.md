# 10 Stage 2 Expanded Search Log

*An Agentic Framework for Clinical Decision Support in Healthcare*: GP1 Research Track, Stage 2 of the Research Closure Protocol. All searches were run on **29 November 2026** in the Claude desktop app's built-in browser on the student's Mac.

**This is not a systematic review.**
- Screening was at title level, to a fixed depth per query.
- One reviewer screened, so there was no dual screening.
- No protocol was registered.
- The counts below are the real numbers shown on screen and screened. They must not be presented as a PRISMA systematic review.

## 1. What was searched, and how

| Database / platform | Access route | Status | Searches |
|---|---|---|---|
| PubMed / MEDLINE | Public site, built-in browser | Searched directly | PM1-PM7 |
| IEEE Xplore | Public search (no sign-in), built-in browser | Searched directly (metadata only; full text not used) | IE1, IE2 |
| arXiv | arXiv advanced search, built-in browser | Searched directly (preprint server) | AX1, AX2 |
| Google Scholar | Built-in browser | Searched directly, after one CAPTCHA that the user solved; one attempt blocked (HTTP 429) | GS0 (access test), GS1-FAIL, GS1-GS4 |
| Web of Science Core Collection | SDL > OCLC EZproxy; the user signed in through PSAU Blackboard | Searched directly | WS1-WS3 |
| ACM Digital Library | Public site blocked by Cloudflare (403); reached through the SDL proxy | Public: failed. Via SDL: searched directly | AC1-FAIL, AC2 |
| Saudi Digital Library (SDL) | Login link for the digital repository does not list PSAU; publisher databases reached through the PSAU LMS | Used as the gateway to WoS and ACM. SDL's own discovery search was not run | - |
| Scopus | Not in the SDL A-Z list of 76 databases (checked 29 Nov 2026) | **Not searched: access unavailable** | - |
| ACL Anthology, NeurIPS proceedings | Used for record verification only | Not searched as databases; the NeurIPS page did not load | - |
| Official Saudi sites (SDAIA, SFDA) | Public web search (WebSearch tool) and the SFDA site | Public web search, not a database search | WG1-3 |

## 2. Study-selection summary (PRISMA-style, counts as recorded)

| Stage | Count | Note |
|---|---|---|
| Database searches executed and screened | 19 | Plus 1 access test, 2 failed attempts and 1 public web search (23 log entries in total) |
| Results shown by databases | not summed | Each count is a per-query total, as displayed (for example "337 results"). These totals overlap and are not de-duplicated, so they cannot be added up |
| Records screened (title + venue) | **1420** | The screening depth for each query is recorded in §3 |
| Already in the matrix [1]-[180] | 46 | They update existing IDs and get no new ID |
| Duplicates of a record already seen in an earlier Stage 2 query | 128 | |
| Excluded at title level | 1079 | E1 379; E2 423; E3 152; E5 4; E6 2; E7 40; E8 53; E9 13; E10 13 |
| Shortlisted (screened in) | **167** | |
| Full record + abstract checked on a primary page | 26 new + 17 updates | Abstract level only. Full text was read for the [17] and [9] journal pages only |
| New IDs assigned ([181]-[206]) | **26** | 24 from the shortlist plus 2 external-register candidates found by DOI ([181], [183]) |
| Shortlisted but not yet verified (no ID) | 143 | Held in the candidate pool (workbook 12) |
| Full texts sought / unavailable | not counted systematically | PMC full texts blocked by CAPTCHA; journal pages at nature.com readable |

Check: 46 + 128 + 1,079 + 167 = 1,420 screened records.

Exclusion codes: **E1** not a clinical decision/reasoning task, or not health; **E2** domain system or single-model study; title shows no evaluation usable for the gaps (title-level); **E3** review, survey, commentary, position paper or book-chapter overview; **E5** patient- or lay-facing tool (outside physician-facing scope); **E6** earlier version of a record already counted; **E7** perception/attitude/adoption survey (not a governance source); **E8** MAS efficiency/optimisation method with no single- vs multi-agent budget-matched comparison (title-level); **E9** thesis, conference abstract or non-indexed grey literature; **E10** biomedical scientific-claim or misinformation fact-checking, not verification of clinical LLM outputs.

## 3. Complete search records

### PM1 - PubMed

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** A
- **Query:** `("multi-agent"[tiab] OR multiagent[tiab] OR agentic[tiab]) AND ("large language model*"[tiab] OR LLM*[tiab]) AND (clinical[tiab] OR medical[tiab])`
- **Filters / sort:** Publication date 2022-2026; sort Best match; 100 per page
- **Results shown:** 337 results
- **Screened:** 100 (title + journal)
- **Already in matrix:** [59] at position 2; [67] at position 3; [52] at position 5; [73] at position 7; [97] at position 17; [68] at position 53; [51] at position 78; [42]? at position 8
- **Shortlisted (14):**
  - #4 Low - Answering real-world clinical questions using LLM, retrieval-augmented... (Digit Health 2025) PMID 40510193
  - #9 Li - CARE-AD multi-agent LLM framework for Alzheimer disease (NPJ Digit Med 2025) 40849361
  - #11 Bousquet - Advantages and Inconveniences of a Multi-Agent LLM System (J Med Internet Res) 39832364
  - #32 Liu - Optimizing Order Sets With a LLM-Powered Multiagent System (JAMA Netw Open 2025) 40986301
  - #39 Xu - DxDirector: agentic LLM driving full-process clinical diagnosis (Nat Commun 2026) 42026083
  - #42 Chen - MAP: evaluation and multi-agent enhancement of LLMs for inpatient... (Npj Health Syst 2026) 42527484
  - #44 Miao - MedARC adaptive multi-agent refinement (Int J Med Inform 2026) 41109093
  - #56 Shi - MedGuard: LLM-based gatekeeper for detecting clinical risks (NPJ Digit Med 2026) 43078886
  - #60 Altermatt - Performance of single-agent and multi-agent language models in Spanish language medical... (BMC Med Educ 2025) 40336004
  - #69 Sorka - A multi-agent approach to neurological clinical reasoning (PLOS Digit Health) 41343478
  - #84 Tao - OEMA ontology-enhanced multi-agent collaboration (JAMIA Open 2026) 42146755
  - #85 Yan - Multiagent LLM framework for emergency treatment recommendation (J Med Internet Res 2026) 42531250
  - #94 Jia - Agentic memory-augmented retrieval and evidence grounding for medical QA (Int J Med Inform 2026) 41713127
  - #98 Amagai - PAUSE-Agents clinician-in-the-loop multi-agent pipeline (medRxiv 2026) 42528499
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task: [1, 6, 12, 13, 15, 18, 22, 24, 25, 27, 34, 38, 47, 49, 59, 62, 63, 65, 66, 67, 70, 71, 75, 76, 86, 88, 89, 93, 97, 99]
  - E2 domain system; title shows no comparative/safety/verification evaluation (title-level): [21, 26, 28, 31, 33, 41, 45, 55, 68, 79, 81, 82]
  - E3 review/survey/commentary/position: [10, 14, 16, 19, 20, 23, 29, 30, 35, 36, 37, 40, 43, 46, 48, 50, 51, 52, 54, 57, 58, 61, 64, 72, 74, 77, 80, 83, 87, 90, 91, 92, 95, 96, 100, 73]
- **Notes:** #8 PubMed title differs from [42] (arXiv) - treated as probable version of [42], to confirm.

### PM2 - PubMed

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** B
- **Query:** `("large language model*"[tiab] OR LLM[tiab] OR LLMs[tiab]) AND ("rule-based"[tiab] OR "neuro-symbolic"[tiab] OR neurosymbolic[tiab] OR "knowledge graph"[tiab] OR "decision tree"[tiab] OR deterministic[tiab] OR "guideline-based"[tiab]) AND ("decision support"[tiab] OR "clinical decision"[tiab])`
- **Filters / sort:** Publication date 2022-2026; sort Best match; 100 per page
- **Results shown:** 280 results
- **Screened:** 100 (title + journal)
- **Already in matrix:** [103] at position 6; [100] at position 17; [72] at position 52
- **Duplicates of earlier Stage 2 queries (positions):** PM1: [4, 13, 51, 58]
- **Shortlisted (15):**
  - #1 Ong - LLM as clinical decision support system augments medica... (Cell Rep Med 2025) 40997804
  - #10 Arriola-Montenegro - A deterministic LLM framework for safe, protocol-... (Front Artif Intell) 41459576
  - #18 Hou - Decision Tree Extraction for CDSS With If-Else... (IEEE J Biomed Health Inform) 40030896
  - #20 Meka - Measuring Accuracy of ConsultBot, Hybrid AI Tool... (AMIA Annu Symp Proc) 41726415
  - #22 Safranek - Automated HEART score determination via ChatGPT (J Am Coll Emerg Phys Open) 38481520
  - #26 Deng - CPGPrompt: translating clinical guidelines into LLM-executable... (JAMIA) 41746783
  - #42 Hu - A self-correcting Agentic Graph RAG for CDS in hepatology (Front Med) 41476879
  - #48 Verdi - Comparing the Performances of a 54-Year-Old Computer-Based Consultation... (Appl Clin Inform 2025) 40480275
  - #50 Rose - Development of a hybrid AI framework for pharmacotherapy... (Int J Clin Pharm 2026) 42627626
  - #57 Bizer - Protocol-constrained AI enhances tacrolimus dosing accuracy... (Front Artif Intell) 42253298
  - #63 Yin - KGR-MAS: Knowledge Graph-Enhanced Multi-Agent LLM Framework for Evidence... (IEEE JBHI) 42848569
  - #68 Feldman - Dedicated AI Expert System vs Generative AI With LLM... (JAMA Netw Open 2025) 40440012
  - #77 Venkatesh - LLM-enhanced decision tree framework for MS... (Mult Scler Relat Disord) 43014132
  - #81 Wu - Orchestrator multi-agent clinical decision support system for secondary... (JAMIA) 42364078
  - #85 Wong - Multi-Evidence Clinical Reasoning With RAG... (JMIR Med Inform) 41587455
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task: [2, 7, 16, 23, 28, 29, 33, 44, 47, 55, 56, 60, 61, 65, 69, 70, 78, 84, 90, 91, 93, 94]
  - E2 domain system or single-model accuracy study; title shows no hybrid-vs-baseline, safety or verification evaluation (title-level): [3, 5, 9, 11, 12, 14, 15, 19, 21, 24, 25, 27, 31, 32, 34, 35, 37, 38, 39, 40, 41, 43, 45, 46, 49, 53, 54, 59, 64, 66, 67, 73, 74, 75, 76, 79, 80, 82, 83, 86, 87, 88, 89, 92, 95, 96, 97, 98, 99, 100]
  - E3 review/survey/commentary/position: [8, 30, 36, 62, 71, 72]
- **Notes:** #86 was auto-flagged CAND-Liu by a 24-character title-prefix collision; it is a different paper (Schwietering, German clinical QA). #26 CPGPrompt: now published in JAMIA (was arXiv 2601.03475, cited in 05 as prior art).

### PM3 - PubMed

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** C (G4prime)
- **Query:** `("large language model*"[tiab] OR ChatGPT[tiab] OR GPT-4*[tiab] OR LLM[tiab]) AND triage[tiab] AND (undertriage[tiab] OR overtriage[tiab] OR under-triage[tiab] OR over-triage[tiab] OR "Emergency Severity Index"[tiab] OR mistriage[tiab])`
- **Filters / sort:** Publication date 2022-2026; sort Best match; 100 per page
- **Results shown:** 60 results
- **Screened:** 60 (title + journal)
- **Already in matrix:** [116] at position 1
- **Duplicates of earlier Stage 2 queries (positions):** PM2: [43]
- **Shortlisted (16):**
  - #3 Arslan - Evaluating LLM-based generative AI tools in emergency triage (Am J Emerg Med 2025) 39731895
  - #4 Colakca - ED triaging using ChatGPT based on Emergency Severity Index (Sci Rep 2024) 39333599
  - #7 Abedin - Evaluating Human and AI-Based Triage Performance in the ED (J Med Internet Res 2026) 43083916
  - #10 Williams - Use of a LLM to Assess Clinical Acuity of Adults in the ED (JAMA Netw Open 2024) 38713466
  - #18 Franc - Repeatability, reproducibility, and diagnostic accuracy of a commercial LLM (CJEM 2024) 38206515
  - #24 Balaji - Improving Trauma Triage Accuracy with LLMs (J Am Coll Surg 2026) 41757773
  - #25 Zaboli - Chat-GPT in triage: still far from surpassing human expertise (Am J Emerg Med 2025) 40120387
  - #26 Turkoglu - Higher Final-Response Under-Triage with Multi-Turn Patient-Pressure (Diagnostics 2026) 43088892
  - #27 Caliskan - When algorithms triage trauma: diagnostic accuracy, undertriage risk (Surgery 2026) 42214316
  - #31 Caliskan - When Wrong Answers Matter: Consequence-Weighted Evaluation of LLMs (Am Surg 2026) 42348911
  - #41 Gokmen - Prompt Framing Modulates Safety in Shoulder and Elbow Red-Flag Vignettes (Diagnostics) 42196805
  - #50 Carvalho - LLMs are unstable as autonomous medical evaluators (JAMIA 2026) 42995166
  - #54 Serin - When AI Plays It Safe: LLMs Pr[...] (Am Surg 2026) 43062341
  - #56 Jia - OpenEvidence errs on the safe side in a structured test of triage (Int J Med Inform) 42673790
  - #57 Sharma - ED-triage-agent: multi-agent framework for human-in-the-loop emergency triage (Int J Med Inform) 42612553
  - #58 Xiao - Clinical accuracy, safety, triage, and test-retest consistency of generative... (Front Med) 43054177
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task: [2, 33, 36]
  - E2 domain single-model accuracy study; title shows no under/over-triage breakdown, stability or safety analysis (title-level): [5, 6, 8, 9, 11, 12, 14, 15, 17, 19, 20, 21, 22, 23, 28, 29, 30, 32, 34, 35, 37, 38, 40, 44, 45, 47, 48, 49, 51, 55, 59, 60, 16]
  - E3 review/survey/commentary/position: [13, 42, 46]
  - E5 patient- or lay-facing tool (outside physician-facing scope): [39, 52, 53]
- **Notes:** In-browser 24-character prefix flags S-PM2 on #11 and #21 were prefix collisions ("evaluatinglargelanguagem"); both were screened normally.

### PM4 - PubMed

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** C (G3)
- **Query:** `("large language model*"[tiab] OR LLM[tiab] OR LLMs[tiab]) AND (abstention[tiab] OR abstain*[tiab] OR "selective prediction"[tiab] OR "conformal prediction"[tiab] OR "uncertainty quantification"[tiab] OR "confidence calibration"[tiab] OR overconfiden*[tiab]) AND (clinical[tiab] OR medical[tiab] OR medicine[tiab])`
- **Filters / sort:** Publication date 2022-2026; sort Best match; 100 per page
- **Results shown:** 99 results
- **Screened:** 99 (title + journal)
- **Already in matrix:** [27] at position 12; [28] at position 97
- **Shortlisted (15):**
  - #1 Chen - Uncertainty Quantification for Clinical Outcome Predictions with (LLMs) (Findings NAACL) 41341282
  - #5 Wang - Semantic Consistency-Based Uncertainty Quantification for Factuality (Findings NAACL) 41488130
  - #7 Lee - Confidence-linked and uncertainty-based staged framework for phenotyping (JAMIA) 40574695
  - #17 McCoy - Assessment of LLMs in Clinical Reasoning: A Novel... (NEJM AI 2025) 42932606
  - #21 Li - Smarter Together: Combining LLMs and Small Models... (J Healthc Inform Res) 41230240
  - #22 Boie - Calibration of Self-Reported Confidence and Accuracy of LLMs (J Med Syst 2026) 42360536
  - #23 Bentegeac - Token Probabilities to Mitigate LLM Overconfidence (J Med Internet Res) 40882190
  - #27 Takabatake - Benchmarking reliability and calibration of LLMs for multi-cancer... (JAMIA Open 2026) 42299154
  - #35 Presacan - When silence is safer: a review and decision-theoretic framework... (NPJ Digit Med 2026) 42298124
  - #39 Klang - Clinical agents fail silently on patient identity (Int J Med Inform) 42217263
  - #49 Shah-Mohammadi - Understanding uncertainty in LLM predictions of E... (JAMIA Open 2026) 42333248
  - #62 Wind - Safety and accuracy diverge across deployment conditions in clinic... (NPJ Digit Med) 43104005
  - #68 Chang - Impact of authoritative and subjective cues on LLM... (Sci Rep 2026) 41617842
  - #91 Gupta - CALM-RAD: Calibrated GPT-4o Confidence-Based Triage... (J Imaging Inform Med) 41820628
  - #98 Ozkan - Do LLMs Link to Incorrect Citations? A PubMed and... (Appl Clin Inform) 42874665
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task, or not LLM-based: [6, 11, 19, 29, 31, 34, 37, 42, 44, 46, 47, 48, 50, 51, 52, 67, 72, 73, 79, 80, 83, 86, 94, 95]
  - E2 domain single-model accuracy study; title shows no abstention/calibration/selective-prediction analysis usable for G3 (title-level): [4, 9, 13, 15, 18, 24, 26, 30, 36, 38, 43, 45, 53, 54, 56, 58, 59, 61, 63, 65, 66, 69, 70, 71, 74, 75, 76, 81, 82, 85, 87, 88, 89, 90, 92, 99]
  - E3 review/survey/commentary/position: [2, 3, 8, 10, 14, 16, 20, 25, 33, 40, 41, 55, 57, 60, 64, 77, 78, 84, 93, 96]
  - E5 patient- or lay-facing tool: [32]
  - E6 earlier version of a shortlisted record: [28]
- **Notes:** #28 is the medRxiv preprint of #49 (same title). #99 auto-flag CAND-Liu was a prefix collision. #68 matches V2 lead (authoritative-cue fragility, Sci Rep 2026); #22 matches V2 lead (J Med Syst 2026 calibration).

### PM5 - PubMed

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** D (G6a, G6b, G11)
- **Query:** `("large language model*"[tiab] OR LLM[tiab] OR LLMs[tiab]) AND (citation*[tiab] OR attribution[tiab] OR "source verification"[tiab] OR "claim verification"[tiab] OR "fact-check*"[tiab] OR groundedness[tiab] OR faithfulness[tiab]) AND ("retrieval-augmented"[tiab] OR RAG[tiab] OR hallucinat*[tiab]) AND (clinical[tiab] OR medical[tiab])`
- **Filters / sort:** Publication date 2022-2026; sort Best match; 100 per page
- **Results shown:** 155 results
- **Screened:** 100 (title + journal)
- **Duplicates of earlier Stage 2 queries (positions):** PM1: [19, 32]; PM2: [68, 82]; PM4: [29, 69, 91]
- **Shortlisted (9):**
  - #39 Wang - Evaluating LLMs for evidence-based clinical question answering (Patterns 2026) 42130942
  - #40 Tran - LEAF: Learning and Evaluation Augmented by Fact-Checking... (Proc Conf EMNLP) 41658343
  - #45 Zhang - A dataset for evaluating clinical research claims in LLMs (Sci Data 2025) 39820357
  - #51 Pennington-FitzGerald - Diagnostic accuracy and citation integrity of four LLMs (Eur Arch Otorhinolaryngol) 42120572
  - #57 Niset - Grounded LLMs for diagnostic prediction in real-world... (JAMIA Open 2025) 41127256
  - #67 van - Omission and hallucination prevalence of clinical guidelines in... (BMJ Health Care Inform) 42031418
  - #92 Jayasrilakshmi - OncoAgentic-RAG: evidence-grounded multi-agent hybrid retrieval (Digit Health 2026) 43048069
  - #99 Vladika - Improving Reliability and Explainability of Medical QA... (J Med Internet Res) 42770666
  - #100 Harada - Detecting Citation Veneer in Guideline-Grounded Clinical and Public... (Cureus 2026) 42205634
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task (writing, references, extraction, education, data tools): [2, 3, 8, 11, 13, 15, 16, 22, 38, 43, 47, 52, 53, 55, 59, 70, 74, 75, 76, 86, 89, 94, 95, 97, 98]
  - E2 domain chatbot/RAG or single-model accuracy study; title shows no claim-to-source support or verifier evaluation (title-level): [1, 4, 5, 6, 7, 10, 12, 14, 18, 20, 21, 23, 26, 27, 33, 34, 35, 41, 42, 44, 46, 48, 49, 50, 54, 56, 60, 61, 62, 63, 64, 65, 66, 71, 72, 73, 77, 79, 80, 83, 84, 85, 87, 88, 90, 93, 96]
  - E3 review/survey/commentary/position: [9, 17, 24, 25, 28, 30, 31, 36, 37, 58, 78, 81]
- **Notes:** In-browser flags on #42, #48, #49 were 24-character prefix collisions with [100] and [74/91]; screened normally.

### PM6 - PubMed

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** F (real-world evidence)
- **Query:** `("large language model*"[tiab] OR LLM[tiab] OR "generative AI"[tiab] OR "generative artificial intelligence"[tiab]) AND ("decision support"[tiab] OR copilot[tiab] OR "clinical decision"[tiab]) AND (randomized controlled trial[pt] OR randomi*[ti] OR "cluster-randomi*"[tiab] OR pragmatic[ti] OR prospective[ti])`
- **Filters / sort:** Publication date 2022-2026; sort Best match; 100 per page
- **Results shown:** 67 results
- **Screened:** 67 (title + journal)
- **Shortlisted (9):**
  - #1 Ebnali - A randomized controlled trial on evaluating clinician-supervised generative... (Int J Med Inform) 39631268
  - #2 Ke - Clinical and economic impact of a LLM in perioperative... (NPJ Digit Med 2025) 40691284
  - #4 Tao - An LLM chatbot to facilitate primary-to-specialist care transition (Nat Med 2026) 41555035
  - #6 Leibovitch - Prospective evaluation of a LLM clinical decision support... (Nat Med 2026) 42618632
  - #7 Kuria - Human-supervised, LLM-based clinical decision support... (Front Digit Health) 42255283
  - #8 Bentegeac - Randomized Controlled Trial of LLM-Assisted Diagnosis... (Kidney Int Rep) 42502668
  - #9 OSullivan - A LLM for complex cardiology care (Nat Med 2026) 41652123
  - #57 Ben - Real World Human-LLM Interactions - Prospective blinded versus unblinded... (PLOS Digit Health) 41818246
  - #65 Agweyu - Generative AI-enabled clinical decision support system in primary care (Nat Med 2026) 42362867 [= register candidate]
- **Excluded (positions by reason):**
  - E1 not a clinical decision task (education, documentation, scribes, protocols, non-clinical models): [5, 14, 17, 22, 31, 37, 38, 41, 44, 49, 51, 54, 62, 63]
  - E2 retrospective or vignette single-model comparison, not a prospective/randomised evaluation of clinical decision support (title-level): [3, 10, 11, 12, 13, 15, 16, 18, 19, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 32, 33, 35, 36, 39, 40, 42, 43, 45, 46, 47, 48, 50, 52, 53, 55, 56, 58, 59, 60, 61, 64, 66, 67]
  - E3 review/survey/commentary/position: [34]
- **Notes:** Agweyu et al. found independently here (PMID 42362867), confirming the register candidate exists in PubMed. #7 Kuria (human-supervised LLM CDS, Front Digit Health) is shortlisted partly to test the [156]/Agweyu overlap question. #24 auto-flag CAND-Liu was a prefix collision.

### PM7 - PubMed

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** G (Saudi/GCC)
- **Query:** `("artificial intelligence"[tiab] OR "large language model*"[tiab] OR ChatGPT[tiab]) AND (Saudi[tiab] OR Gulf[tiab] OR GCC[tiab]) AND (governance[tiab] OR ethic*[tiab] OR regulat*[tiab] OR policy[tiab] OR oversight[tiab] OR "decision support"[tiab])`
- **Filters / sort:** Publication date 2022-2026; sort Best match; 100 per page
- **Results shown:** 193 results
- **Screened:** 100 (title + journal)
- **Already in matrix:** [126] at position 12; [124] at position 32
- **Shortlisted (4):**
  - #29 Alelyani - Decoding trust in LLMs for healthcare in Saudi... (Sci Rep 2025) 41068228
  - #56 Solaiman - Regulating AI-Based Medical Devices in Saudi Arabia: New Legal... (Asian Bioeth Rev) 39022374
  - #62 Solaiman - Regulating AI in health in the Middle East: case studies from... (book chapter) 40245222
  - #69 Solaiman - From Bench to Bedside: Governing Health Care AI... (Am J Law Med) 41700404
- **Excluded (positions by reason):**
  - E1 not health/clinical, or education/teaching: [1, 3, 10, 11, 16, 19, 21, 23, 24, 30, 36, 40, 42, 44, 45, 48, 49, 54, 57, 61, 66, 71, 72, 74, 78, 79, 89, 93, 95, 96, 98]
  - E2 clinical AI application study; not a governance source or CDS evaluation relevant to gaps: [9, 22, 26, 33, 37, 43, 47, 51, 52, 53, 58, 70, 83, 84, 90, 91, 97]
  - E3 review/survey/commentary/position: [2, 38, 59, 68, 82, 100]
  - E7 perception/attitude/adoption survey (not a governance source): [4, 5, 6, 7, 8, 13, 14, 15, 17, 18, 20, 25, 27, 28, 31, 34, 35, 39, 41, 46, 50, 55, 60, 63, 64, 65, 67, 73, 75, 76, 77, 80, 81, 85, 86, 87, 88, 92, 94, 99]
- **Notes:** Official SDAIA/SFDA/MOH documents are not indexed in PubMed; they are sought on official sites (workstream G).

### IE1 - IEEE Xplore

- **Type:** Direct database search (built-in browser; search and abstracts public, no sign-in)
- **Date:** 2026-11-29
- **Workstream:** A (G7), B, D (G11)
- **Query:** `("multi-agent" OR "multi agent" OR agentic) AND ("large language model" OR LLM) AND (clinical OR medical)`
- **Filters / sort:** Year 2022-2026; default relevance sort; 100 per page; all metadata
- **Results shown:** Showing 1-100 of 248 results
- **Screened:** 100 (title + venue)
- **Already in matrix:** [178] (IEEE conference version) at position 52
- **Duplicates of earlier Stage 2 queries (positions):** PM2: [9]; PM1: [25]
- **Shortlisted (16):**
  - #3 KGDAgents: Knowledge Graph Enhanced Multi-agent Framework For Clinic... (2026 conf)
  - #4 MedGen: An Explainable Multi-Agent Architecture for Clinical Decision Support (IEEE BIBM 2024)
  - #15 DMAP: A Deep-Model Driven Multi-Agent Framework for Reliable Diagnosis (2025 IEEE conf)
  - #16 An Adaptive Multi-Agent LLM-Based Clinical Decision Support System Int... (IEEE Access 2025)
  - #17 Game-Theoretic Insights into Multi-Agent LLM Debate for Enhanced Clinical... (ICASSP 2026)
  - #24 AURELIUS: Agentic Uncertainty-Reasoning & Learning with Hierarchical B... (2025 conf)
  - #28 Two Minds are Safer Than One: Argumentative LLM Agents for Clinical Di... (IEEE COMPSAC 2026)
  - #30 Human-Governed Multi-Agent Clinical Reasoning Framework (2026 IEEE/ACM CHASE)
  - #53 Provably Safe Action Spaces for Agentic AI in Time-Critical Clinical W[orkflows] (2026 conf)
  - #64 Med-TAMARA: Trust-Aware Multi-Agent Risk Assessment in Medical AI Dialogue (2025 conf)
  - #83 Collaboration among Multiple LLMs for Medical Question Answering (2025 IEEE ICHI)
  - #84 Clinical Reasoning-Augmented Prediction: Agentic Verification Improves... (2026 IEEE conf)
  - #87 AI on Trial: LLM-as-a-Judge for Private and Reliable Clinical Decision... (2025 ACSAC)
  - #91 Development and Evaluation of an Agentic RAG with Embedded LLM-as-a-Judge (2025 IEEE conf)
  - #97 A Configuration-Level Comparative Evaluation of Workflow Bundles for S... (IEEE Access 2026)
  - #99 Contamination Percolation in Multi-Agent LLM Systems: A Measurement Framework (IEEE Access 2026)
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task, or not health: [5, 14, 19, 26, 27, 29, 31, 34, 37, 39, 42, 43, 44, 45, 47, 54, 58, 59, 60, 61, 62, 63, 69, 71, 72, 74, 75, 78, 79, 80, 82, 86, 95, 96, 98, 100]
  - E2 domain system or method; title shows no fair-baseline, safety, uncertainty or verification evaluation (title-level): [2, 6, 7, 8, 12, 18, 20, 21, 22, 23, 32, 33, 35, 36, 38, 40, 41, 46, 48, 49, 50, 51, 55, 56, 57, 65, 67, 68, 70, 73, 76, 77, 85, 89, 90, 92, 93]
  - E3 review/survey/commentary/position: [1, 10, 11, 13, 66, 81, 88, 94]
- **Notes:** #52 MediHive appears as an IEEE 2026 conference paper; [178] is the journal record (J Healthc Inform Res). Version relationship to be checked in 2C. #4 MedGen and #16 also surfaced in the Google Scholar access test.

### IE2 - IEEE Xplore

- **Type:** Direct database search (built-in browser; public search)
- **Date:** 2026-11-29
- **Workstream:** B (G10prime)
- **Query:** `("large language model" OR LLM) AND ("clinical decision support" OR "clinical decision") AND ("rule-based" OR "knowledge graph" OR "neuro-symbolic" OR neurosymbolic OR guideline OR deterministic OR hybrid)`
- **Filters / sort:** Year 2022-2026; relevance; 100 per page
- **Results shown:** Showing 1-98 of 98 results
- **Screened:** 98 (title + venue)
- **Already in matrix:** [112] (IEEE conference listing of NEURON) at position 49
- **Duplicates of earlier Stage 2 queries (positions):** IE1: [1, 2, 4, 25, 26, 47, 58, 61, 63, 81]
- **Shortlisted (5):**
  - #8 A Neuro-Symbolic Expert System for Medical Diagnosis From Natural Language (2026 conf)
  - #22 SENTRY: A Semantic-Guided Neuro-Symbolic Framework for Trustworthy R... (2026 IEEE conf)
  - #32 JudgEHR: LLM-Guided Cohort Inference for Clinical Decision Confidence (2026 IEEE conf)
  - #40 Open-Source LLMs for Evidence-Grounded Clinical Question Answering (2026 IEEE conf)
  - #78 CRITIC-RAG: Knowledge-Augmented LLMs With Verified... (IEEE J Biomed Health Inform 2026)
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task, or not health: [5, 6, 11, 14, 16, 21, 27, 28, 29, 30, 33, 34, 36, 41, 44, 50, 51, 52, 57, 62, 64, 65, 66, 67, 69, 71, 75, 79, 82, 83, 85, 86, 87, 88, 89, 92, 93, 95, 96]
  - E2 domain system or method; title shows no hybrid-vs-baseline, safety or verification evaluation (title-level): [3, 7, 9, 10, 12, 13, 15, 17, 18, 19, 20, 23, 24, 31, 35, 37, 38, 39, 42, 43, 45, 46, 48, 53, 54, 55, 56, 59, 60, 68, 72, 73, 74, 77, 80, 90, 91, 94]
  - E3 review/survey/commentary/position: [70, 76, 84, 97, 98]
- **Notes:** #49 NEURON matches existing [112] by title.

### GS0 - Google Scholar

- **Type:** Direct database search (built-in browser) - ACCESS TEST ONLY
- **Date:** 2026-11-29
- **Workstream:** A
- **Query:** `"multi-agent" "clinical decision support" LLM`
- **Filters / sort:** none (Arabic UI)
- **Results shown:** حوالى ٣٬٤٦٠ نتيجة (about 3,460)
- **Screened:** 0 (first-page snippet seen during Phase 2A access test; not screened under the Stage 2 protocol)
- **Notes:** Phase 2A access test (about 22:30). Records seen on page 1 (Silveira 2025 SR, Han & Choi 2024 KTAS, Lin survey, Ogdu IEEE Access) are followed up through other searches/citation chaining, not counted here.

### GS1-FAIL - Google Scholar

- **Type:** FAILED - blocked by CAPTCHA
- **Date:** 2026-11-29
- **Workstream:** A
- **Query:** `"multi-agent" (LLM OR "large language model") (clinical OR medical) "single-agent" (evaluation OR benchmark)`
- **Filters / sort:** as_ylo=2022, hl=en, num=20
- **Results shown:** none - HTTP 429 redirect to google.com/sorry (unusual traffic) at 19:38 UTC; second attempt after the user solved one CAPTCHA was blocked again
- **Screened:** 0 (n/a)
- **Notes:** Claude does not solve CAPTCHAs. Google Scholar recorded as: access test succeeded once; protocol searches blocked.

### AC1-FAIL - ACM Digital Library

- **Type:** FAILED - blocked by Cloudflare bot challenge
- **Date:** 2026-11-29
- **Workstream:** A
- **Query:** `("multi-agent" OR agentic) AND ("large language model" OR LLM) AND (clinical OR medical)`
- **Filters / sort:** AfterYear 2022, BeforeYear 2026, pageSize 50
- **Results shown:** none - HTTP 403, Cloudflare "Just a moment..." page persisted after 13 s
- **Screened:** 0 (n/a)
- **Notes:** Bot-detection checks are not bypassed. ACM DL also appears in the SDL A-Z list; retried only if the SDL session works.

### AX1 - arXiv (preprint server)

- **Type:** Direct search of arXiv advanced search (built-in browser); all results are preprints unless a journal ref is shown
- **Date:** 2026-11-29
- **Workstream:** A (G7)
- **Query:** `abstract:"multi-agent" AND abstract:("single-agent" OR "single agent" OR "single LLM") AND abstract:(medical OR clinical OR healthcare)`
- **Filters / sort:** Submitted 2022-01-01 to 2026-11-29; cross-lists included; relevance order; 100 per page
- **Results shown:** Showing 1-68 of 68 results
- **Screened:** 68 (title + arXiv ID)
- **Already in matrix:** [177] at position 31; [178] at position 33; [56] at position 55; [65] at position 56; [19] (arXiv 2505.12371) at position 59
- **Duplicates of earlier Stage 2 queries (positions):** PM2 (JAMIA version of #43): [43]; IE1: [60]; PM1: [62]
- **Shortlisted (10):**
  - #2 2610.27027 Does Multi-Agent Collaboration Reduce Hallucination in Clinical ...
  - #3 2610.00583 Worse Together: How Performance Breaks Down in Multi-User Multi-...
  - #12 2608.06949 Does Splitting a Triage Decision Across Agents Hide Bias or Help ...
  - #18 2606.02282 POIROT: Agents as their own auditors for failure attribution in ...
  - #20 2606.14149 Trust but Verify: Mitigating Medical Hallucinations via Post-Hoc ...
  - #21 2606.21123 A Multi-Agent Audit Framework for High-Stakes Reasoning: Evaluat...
  - #22 2605.10286 AgentRx: A Benchmark Study of LLM Agents for Multimodal Clinical ...
  - #34 2603.00774 Structure Matters: Evaluating Multi-Agents Orchestration in Gene...
  - #52 2507.10911 Lessons Learned from Evaluation of LLM based Multi-agents in Saf...
  - #66 2408.07531 Han & Choi - Development of a LLM-based Multi-Agent Clinical Decision Support System for KTAS triage (contrary/positive MAS evidence)
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task, or not health: [4, 5, 6, 8, 13, 15, 29, 30, 32, 36, 37, 38, 40, 41, 58, 61, 63, 64, 67, 68]
  - E2 domain system or method; title shows no fair-baseline, safety or verification evaluation (title-level): [1, 7, 9, 10, 11, 14, 17, 19, 23, 24, 25, 26, 27, 28, 35, 39, 44, 45, 46, 47, 48, 49, 51, 53, 57, 65]
  - E3 review/survey/commentary/position: [16, 42, 50, 54]
- **Notes:** arXiv IDs matched to the matrix in the container (axmatch.py). #59 MedAgentBoard arXiv = existing [19] (matrix row lacked the arXiv ID). #43 is the arXiv version of the JAMIA paper shortlisted as PM2 #81.

### AX2 - arXiv (preprint server)

- **Type:** Direct search of arXiv advanced search (built-in browser); preprints
- **Date:** 2026-11-29
- **Workstream:** A (G7 methodology: budget-matched comparison, any domain)
- **Query:** `abstract:("multi-agent" OR multiagent OR "multi-agent debate") AND abstract:("token budget" OR "compute budget" OR "equal compute" OR "inference budget" OR "compute-matched" OR "matched compute" OR "same budget" OR "inference cost") AND abstract:(LLM OR "language model" OR "language models")`
- **Filters / sort:** Submitted 2022-01-01 to 2026-11-29; relevance; 100 per page
- **Results shown:** Showing 1-100 of 106 results
- **Screened:** 100 (title + arXiv ID)
- **Already in matrix:** [99] at position 11; [25] at position 17; [22] at position 61
- **Shortlisted (10):**
  - #5 2610.27655 Does Multi-Agent Collaboration Pay When Agents Serve Users? ...
  - #18 2609.05069 A Structured Debate-Mixture-of-Agents Framework for Complex Cl...
  - #26 2608.27338 One Model, Many Minds: Unlocking Multi-Agent Synergy in a Single ...
  - #56 2605.01566 Multi-Agent Reasoning Improves Compute Efficiency: Pareto-Opti... (contrary evidence)
  - #72 2602.12833 Vital Trace: Protocol-Constrained Patient-State Reasoning for ... (hybrid clinical)
  - #76 2601.17311 Phase Transition for Budgeted Multi-Agent Synergy
  - #79 2601.12307 Rethinking the Value of Multi-Agent Workflow: A Strong Single ...
  - #90 2510.20963 When and Why Does Multi-Agent Debate Fail and Does It Really U...
  - #92 2504.00762 Do We Truly Need So Many Samples? Multi-LLM Repeated Sampling ...
  - #93 2504.09772 Two Heads are Better Than One: Test-time Scaling of Multi-agent ... (contrary evidence)
- **Excluded (positions by reason):**
  - E1 non-health application or unrelated to single- vs multi-agent comparison: [1, 2, 3, 4, 7, 8, 12, 14, 21, 23, 24, 30, 33, 35, 37, 40, 49, 50, 51, 53, 54, 62, 64, 67, 68, 69, 71, 81, 86, 88, 94, 97, 98, 100]
  - E8 MAS efficiency/optimisation method; no single- vs multi-agent budget-matched comparison indicated (title-level): [6, 9, 10, 13, 15, 16, 19, 20, 22, 25, 27, 28, 29, 31, 32, 34, 36, 38, 39, 41, 42, 43, 44, 45, 46, 47, 48, 52, 55, 57, 58, 59, 60, 63, 65, 66, 70, 73, 74, 75, 77, 78, 80, 82, 83, 84, 85, 87, 89, 91, 95, 96, 99]
- **Notes:** Deliberately includes evidence that multi-agent systems help under budget control (#56, #93) as well as evidence they do not (#79, #90, existing [22], [25]).

### GS1 - Google Scholar

- **Type:** Direct database search (built-in browser; Arabic UI; 10 per page, pages paced 5-9 s apart)
- **Date:** 2026-11-29
- **Workstream:** A (G7)
- **Query:** `"multi-agent" "single-agent" LLM clinical OR medical`
- **Filters / sort:** Since 2022 (as_ylo=2022); relevance
- **Results shown:** حوالى ٤٬٥٧٠ نتيجة (about 4,570 results)
- **Screened:** 50 (title + author/venue line)
- **Already in matrix:** [19] at position 10; [57] at position 15; [67] at position 20; [178] at position 32; [66] at position 34; [65] at position 50
- **Duplicates of earlier Stage 2 queries (positions):** IE1: [3, 26, 42, 48]; PM1: [5, 19, 24, 33, 37, 40]; AX1: [6, 11, 16, 21, 45]; PM2: [28]; PM4: [36]
- **Shortlisted (5):**
  - #2 Chen K et al. - MedSentry: Understanding and mitigating safety risks in medical LLM multi-agent... (arXiv)
  - #8 Almasoud A - Evaluating Multi-Agent LLM Architectures for Rare Disease Diagnosis (arXiv 2603.06856, 2026)
  - #38 Anderson C - Agent role structure and operating characteristics in LLM [multi-agent systems] (Informatics in Medicine Unlocked 2026)
  - #44 Chen Z et al. - Med-ICE: Enhancing Factual Accuracy in Medical AI through Autonomous M[ulti-agent]... (medRxiv 2026)
  - #49 Feng J et al. - Multi-agent LLM diagnostic teams improve differential recall on curated... (medRxiv) (positive MAS evidence)
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task (education, trial screening, biomarker discovery): [14, 31, 47]
  - E2 domain system; title shows no fair-baseline, safety or verification evaluation (title-level): [1, 4, 7, 9, 12, 18, 22, 35, 41, 43]
  - E3 review/survey/commentary/position: [13, 17, 23, 25, 27, 29, 30, 39, 46]
- **Notes:** First protocol Scholar query to succeed (after the CAPTCHA the user solved). Pages paced to avoid re-triggering it.

### GS2 - Google Scholar

- **Type:** Direct database search (built-in browser; Arabic UI; paced)
- **Date:** 2026-11-29
- **Workstream:** B (G10prime)
- **Query:** `"large language model" "clinical decision support" (deterministic OR "rule-based" OR "neuro-symbolic") (guideline OR verification)`
- **Filters / sort:** Since 2022; relevance
- **Results shown:** حوالى ٣٬٩٨٠ نتيجة (about 3,980 results)
- **Screened:** 50 (title + author/venue line)
- **Already in matrix:** [109] at position 16
- **Duplicates of earlier Stage 2 queries (positions):** PM2: [1, 14, 29, 34]; PM6: [41]
- **Shortlisted (10):**
  - #5 Tan X et al. - Prolog-driven rule-based diagnostics with LLMs for pr[...] (conf)
  - #7 Wang MH et al. - Explainable multimodal AI and neuro-symbolic clinical decision support (Front Digit Health)
  - #9 Ekingen E, Ucdal M - Performance Comparison of a Neuro-Symbolic LLM System... (J Clin Med)
  - #15 Silveira AL et al. - Multi-agent systems for clinical decision support: a systematic review (Applied Soft Computing 2025) [review]
  - #17 Fan X et al. - Uncertainty Reasoning with LLMs for Explainable Disease [diagnosis] (arXiv)
  - #20 Zhou J et al. - Challenges of Single-Reference Benchmarks for Clinical Reasoning in LLMs (journal)
  - #25 Ucdal M, Ekingen E - Performance comparison of a neuro-symbolic LLM system... (BMC Med Inform Decis Mak)
  - #33 Xu L et al. - CORE-Acu: Structured Reasoning Traces and Knowledge Graph Safety Verification (arXiv)
  - #36 Shah-Mohammadi F - Comparative analysis of rule-based and LLM-based approaches... (IEEE 2024)
  - #45 Gorenshtein A et al. - Neuro-symbolic LLM integration in clinical medicine: a systematic review (Research Square preprint) [review]
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task: [18, 39]
  - E2 domain system or single-model application; title shows no hybrid-vs-baseline, safety or verification evaluation (title-level): [10, 19, 21, 22, 23, 24, 26, 31, 32, 35, 37, 38, 43, 44, 47, 48]
  - E3 review/survey/commentary/position/book chapter overview: [2, 4, 6, 8, 11, 13, 27, 28, 30, 40, 49, 50]
  - E9 thesis or non-indexed grey literature: [3, 12, 42, 46]
- **Notes:** #23 and #37 auto-flagged [139] by a prefix collision ("clinicaldecisionsupports"); screened normally. #14 Ong et al. arXiv appears to be the preprint of PM2 #1 (Cell Rep Med); to confirm in 2C. #45 is the V2 lead SR (rs-8902022).

### GS3 - Google Scholar

- **Type:** Direct database search (built-in browser; Arabic UI; paced)
- **Date:** 2026-11-29
- **Workstream:** C (G3, G4prime, G2prime)
- **Query:** `"large language model" clinical (abstention OR abstain OR defer) (escalation OR overtriage OR undertriage OR "missing information")`
- **Filters / sort:** Since 2022; relevance
- **Results shown:** حوالى ٢٬١٠٠ نتيجة (about 2,100 results)
- **Screened:** 50 (title + author/venue line)
- **Already in matrix:** [29] at position 15
- **Duplicates of earlier Stage 2 queries (positions):** PM4: [3, 34]; PM3: [8, 24]; GS1: [18]; PM5: [50]
- **Shortlisted (13):**
  - #5 Kalra MP et al. - Understanding Clinical Urgency Representations for Safer Medical Language [Models] (Proceedings)
  - #12 Srirag D et al. - LLMs Anchor on Chief Complaint and Fail to Integrate Evidence in Sequential... (arXiv)
  - #14 Handler R, Bedi S, Shah N - Quantifying and Mitigating Premature Closure in Frontier LLMs (arXiv)
  - #16 Lin C et al. - Evidence-Graded Decision Authorization for Safe Clinical AI: A Constra[int-based...] (medRxiv 2026)
  - #25 Pan J, Jian B, Hager P et al. - Addressing benchmarking gaps in LLMs for health and medicine
  - #30 McDonnell SS et al. - Harnessing disagreement: Detecting correlated agreement blindness in m[ulti-agent]...
  - #33 Shankar R et al. - The Energy to Say No: Pre-Generation Abstention for Safety-Critical Med[ical]... (workshop)
  - #36 Gu R et al. - Bridging the Detection-to-Abstention Gap in Reasoning Models under Ins[ufficient information] (arXiv)
  - #37 Yang M, Wu W - Decide, Ask, or Defer: Clinical LLMs under Incomplete Evidence (arXiv 2610.04542)
  - #42 Ashrafi N et al. - OpenMTB-Audit: Exposing Over-Refusal and Clinical Expert Perspectives (arXiv)
  - #43 Hua Y et al. - LLMs for Medical Consultation Are Evaluated Too Late: The Preformulation... (arXiv)
  - #46 Watanabe Y et al. - When to Stop Asking: Factor Coverage Bias and LLM Determinability Judg[ments] (arXiv; V2 lead 2610.25819)
  - #49 Machcha S et al. - Do LLMs Know When Not to Answer in Medical QA? (Proceedings) - possible earlier version of [29]
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task, or garbled record: [11, 28, 29]
  - E2 domain system or single-model study; title shows no abstention/escalation analysis usable for the gaps (title-level): [9, 10, 13, 17, 20, 21, 22, 26, 32, 35, 44, 45, 48]
  - E3 review/survey/commentary/position: [1, 2, 4, 19, 31, 38, 39, 41, 47]
  - E6 earlier version of a shortlisted/duplicate record: [6]
  - E9 thesis, non-indexed or doubtful venue: [7, 23, 27, 40]
- **Notes:** #6 is the 2025 version of Presacan et al. (npj Digit Med 2026, PM4 #35).

### GS4 - Google Scholar

- **Type:** Direct database search (built-in browser; Arabic UI; paced)
- **Date:** 2026-11-29
- **Workstream:** D (G6b, G11)
- **Query:** `medical LLM ("claim verification" OR "fact-checking" OR "citation verification") verifier ("human agreement" OR "false positive" OR "error propagation" OR precision)`
- **Filters / sort:** Since 2022; relevance
- **Results shown:** حوالى ٣٬٨٧٠ نتيجة (about 3,870 results)
- **Screened:** 50 (title + author/venue line)
- **Already in matrix:** [82] (published version: Verifying facts in patient care documents...) at position 6; [82] at position 11; [75] at position 17; [81] (arXiv) at position 36; [81] (Findings version) at position 41
- **Shortlisted (7):**
  - #1 Artemenko E et al. - Agreement among LLMs does not track medical truth in ...
  - #2 Vladika J et al. - Step-by-step fact verification system for medical claims with explainable...
  - #5 Zhou S et al. - Assessing automated fact-checking for medical LLM responses with knowledge...
  - #18 Deka P, Singh P - When Retrieval Helps and Distracts: Evaluating Evidence-Generating LLMs (arXiv 2608.01xxx)
  - #19 Ji Y et al. - MedRAGChecker: Claim-Level Verification for Biomedical Retrieval-Augmented Generation (arXiv)
  - #23 Wang X et al. - MedCite: can language models generate verifiable text for medicine? (Findings)
  - #46 Reddy S, Samreen S - Hybrid retrieval-verification framework for hallucination reduction in... (Sci Rep 2026)
- **Excluded (positions by reason):**
  - E1 not medical, or not verification of model outputs: [3, 28, 30, 35, 37, 38, 40, 43, 48]
  - E2 method/system; title shows no verifier-accuracy or error-propagation evaluation usable for G6b/G11 (title-level): [4, 9, 21, 25, 26, 27, 29, 31, 47, 49]
  - E3 review/survey/commentary/position: [32, 45]
  - E9 thesis, repository report or non-indexed grey literature: [7, 10, 13, 39]
  - E10 biomedical scientific-claim or misinformation fact-checking, not verification of clinical LLM outputs against sources: [8, 12, 14, 15, 16, 20, 22, 24, 33, 34, 42, 44, 50]
- **Notes:** #6 appears to be the published version of VeriFact [82]; #41 the Findings version of MedScore [81]: both are version updates to existing IDs, not new sources.

### WG1-3 - Public web search (WebSearch tool) - NOT a database search

- **Type:** Public web search for official institutional documents (workstream G)
- **Date:** 2026-11-29
- **Workstream:** G (Saudi/GCC)
- **Query:** `(1) sdaia.gov.sa AI Ethics Principles PDF official; (2) SDAIA National AI Risk Management Framework 2026 Saudi Press Agency; (3) SFDA MDS-G010 guidance artificial intelligence machine learning medical devices sfda.gov.sa`
- **Filters / sort:** none
- **Results shown:** search engine returns ranked links only (no total count)
- **Screened:** 0 (result titles/URLs)
- **Notes:** Leads for 2C verification: (a) official SFDA guidance page for MDS-G010 found (sfda.gov.sa/en/guide/guidance-artificial-intelligence-and-machine-learning-aiml-enabled-medical-devices-mds-g010, plus Arabic page); (b) no sdaia.gov.sa-hosted copy of the AI Ethics Principles found, only a university copy (iauelearning.iau.edu.sa) and law-firm summaries of a v2.0; (c) the National AI Risk Management Framework is reported by Arab News / Riyadh Daily (SPA) / trade.gov / Gowling / LexisNexis, but no official SDAIA PDF link appeared; (d) Clifford Chance briefing (Nov 2026) on a Responsible AI policy shift (secondary).

### WS1 - Web of Science Core Collection (via SDL / OCLC EZproxy, user-authenticated session)

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** A (G7)
- **Query:** `TS=("multi-agent" OR multiagent OR agentic) AND TS=("large language model*" OR LLM*) AND TS=(clinical OR medical) AND PY=(2022-2026)`
- **Filters / sort:** Core Collection; PY 2022-2026; sorted by relevance
- **Results shown:** 536 results
- **Screened:** 93 (title + source + year)
- **Already in matrix:** [97] at position 31; [60] (WoS: Proc. ACM Web Conf. 2025, WWW 2025, pp. 2250-2261) at position 48; [68] at position 81; [51] at position 86
- **Duplicates of earlier Stage 2 queries (positions):** PM1: [2, 5, 15, 21, 26, 27, 28, 37, 43, 45, 50, 53, 57, 65, 68, 75, 78, 84]; IE1: [13, 14, 22, 63, 66, 70, 82]; GS1: [17]; AX1: [25, 46, 71]; GS2: [40]
- **Shortlisted (4):**
  - #54 Do AI know what they know? Exploring metacognition in LLMs (2026)
  - #60 Asking the Right Questions: Benchmarking Large Language Models in the De... (2026)
  - #72 Evaluating clinical AI summaries with large language models as judges (2025)
  - #91 MAGDA: Multi-agent Guideline-Driven Diagnostic Assistance (2025)
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task: [4, 6, 7, 8, 9, 18, 24, 32, 33, 36, 38, 39, 41, 42, 44, 47, 55, 59, 67, 69, 73, 74, 80, 85, 90, 93]
  - E2 domain system or method; title shows no fair-baseline, safety or verification evaluation (title-level): [16, 29, 30, 35, 49, 52, 56, 58, 76, 77, 79, 83, 87, 89, 92]
  - E3 review/survey/commentary/position: [1, 3, 11, 12, 19, 20, 23, 34, 51, 61, 62, 64, 88]
  - E9 conference abstract / grey literature: [10]
- **Notes:** Results 94-100 on page 2 were not rendered by the WoS virtual list and were NOT screened (screened = 93, not 100). #46 is the journal version of Han & Choi (AX1 #66): Adv Artif Intell Mach Learn 5(1):3261-3275, 2025. #48 resolves the venue of existing [60] ColaCare per the WoS record.

### WS2 - Web of Science Core Collection (via SDL / OCLC EZproxy)

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** B (G10prime)
- **Query:** `TS=("large language model*" OR LLM*) AND TS=("clinical decision support" OR "clinical decision making") AND TS=("rule-based" OR "neuro-symbolic" OR neurosymbolic OR deterministic OR "knowledge graph*" OR "clinical guideline*" OR "expert system*") AND PY=(2022-2026)`
- **Filters / sort:** Core Collection; PY 2022-2026; relevance
- **Results shown:** 267 results
- **Screened:** 42 (title + year)
- **Already in matrix:** [72] at position 4
- **Duplicates of earlier Stage 2 queries (positions):** PM2: [2, 6, 14, 26, 30, 31, 32, 38]; PM1: [5, 17]
- **Shortlisted (2):**
  - #11 CliCARE: Grounding Large Language Models in Clinical Guidelines for Deci[sion support...] (2026)
  - #39 GC-DPG: Graph-Constrained Dual-Phase Generation for Safe and Verifi[able...] (2026)
- **Excluded (positions by reason):**
  - E1 not a clinical decision/reasoning task (KG construction, extraction, data platforms, TCM resources): [1, 3, 8, 10, 13, 15, 16, 18, 19, 21, 22, 23, 24, 25, 28, 33, 34, 35, 36, 40, 41]
  - E2 domain system or method; title shows no hybrid-vs-baseline, safety or verification evaluation (title-level): [7, 9, 12, 20, 27, 29, 37, 42]
- **Notes:** DEVIATION: screened 42 records, not the approved 100. Records 43-50 were not rendered by the WoS virtual list and pages beyond 1 were not opened, to keep within the session budget. Recorded in 16_Stage2_Unresolved_Issues.

### WS3 - Web of Science Core Collection (via SDL / OCLC EZproxy)

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** C, D (G3, G4prime, G6a)
- **Query:** `TS=("large language model*" OR LLM*) AND TS=(clinical OR medical) AND TS=(abstention OR abstain* OR "selective prediction" OR overtriage OR undertriage OR "over-triage" OR "under-triage" OR "claim verification" OR "citation accuracy" OR "source support") AND PY=(2022-2026)`
- **Filters / sort:** Core Collection; PY 2022-2026; relevance
- **Results shown:** 102 results
- **Screened:** 43 (title + year)
- **Already in matrix:** [116] at position 35
- **Duplicates of earlier Stage 2 queries (positions):** PM3: [2, 5, 9, 14, 15, 21, 23, 28, 30, 37, 38, 39, 42, 43]; PM4: [10, 11, 12, 19, 22, 31, 33, 41]; PM5: [4, 24, 25, 32]; PM6: [26]; GS4: [20]
- **Shortlisted (2):**
  - #7 Clinical warrant in medical LLM evaluation (2026)
  - #40 TRAG: A Rule Retrieval-Augmented Generation Framework for Emergency Tria[ge] (2026)
- **Excluded (positions by reason):**
  - E1 not a clinical decision task (reference/citation generation for writing): [13, 18, 27]
  - E2 domain single-model study or method; no abstention/escalation/verifier analysis indicated (title-level): [3, 6, 16, 17, 29, 34, 36]
  - E3 review/commentary/letter: [1, 8]
- **Notes:** DEVIATION: screened 43 of 102 (virtual list rendered 43 on page 1; page 2 not opened, budget). High overlap with PubMed PM3-PM5 (28 of 43 already screened there), which suggests diminishing returns for this topic.

### AC2 - ACM Digital Library (via SDL / OCLC EZproxy)

- **Type:** Direct database search (built-in browser)
- **Date:** 2026-11-29
- **Workstream:** A (G7)
- **Query:** `AllField: ("multi-agent" OR agentic) AND ("large language model" OR LLM) AND (clinical OR medical)`
- **Filters / sort:** E-publication date 01/01/2022-12/31/2026; relevance; 50 per page
- **Results shown:** 5,141 results
- **Screened:** 50 (title + venue)
- **Already in matrix:** [60] (WWW 25 proceedings) at position 3
- **Duplicates of earlier Stage 2 queries (positions):** AX1 (KDD 26 published version of ClinicalAgents): [12, 29, 45]; GS1: [13]; WS1: [14]
- **Shortlisted (1):**
  - #27 Enhancing Medical AI Safety Through Multi-Agent Evaluation and Iterati[ve refinement] (BCB 25)
- **Excluded (positions by reason):**
  - E1 not health, or not a clinical decision/reasoning task: [1, 4, 6, 8, 9, 10, 11, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 28, 31, 33, 34, 35, 36, 37, 39, 40, 41, 42, 43, 44, 46, 47, 49, 50]
  - E2 domain system; no fair-baseline/safety/verification evaluation indicated (title-level): [2, 5, 30, 38, 48]
  - E3 review/survey: [7, 22, 23, 32]
- **Notes:** Public ACM DL was blocked by Cloudflare (AC1-FAIL); the same database was reachable through the SDL proxy. DEVIATION: screened 50, not 100 (AllField search is broad and precision was low: 34/50 off-topic).

## 4. Query package for the team (not executed by Claude)

| Database | Reason not run | Strings to use |
|---|---|---|
| Scopus | Not available through SDL | 02 §7.3 Scopus strings; also run WS1-WS3 as `TITLE-ABS-KEY(...)` with `PUBYEAR > 2021` |
| SDL discovery (EDS) | Time | WS1-WS3 terms in SDL "بحث متقدم", limited to peer-reviewed and 2022-2026 |
| WoS WS2/WS3 beyond the screened depth | Virtual list rendering / budget | Re-run WS2 (267 results) and WS3 (102) and screen positions 43-100 |
| IEEE Xplore and ACM full text via SDL | Not needed for title screening | Use for full-text checks of IE1/IE2/AC2 shortlist items |

Record each run with: database, date, exact string, filters, results shown, export filename (RIS/CSV), records screened, decisions.
