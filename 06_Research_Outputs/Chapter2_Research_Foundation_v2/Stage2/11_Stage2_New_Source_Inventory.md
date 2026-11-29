# 11 Stage 2 New Source Inventory

This inventory covers new sources [181]-[206] and Stage 2 updates to existing IDs. IDs [1]-[180] are unchanged.

**How the 26 new sources were checked.** Each one passed both of these checks before getting an ID:
- a duplicate check against all 180 records (DOI, arXiv ID, title);
- a check of its record on a primary page (PubMed, publisher, arXiv or WoS) on 29 Nov 2026.

**Reading level:** abstract only. That is why every new source is **PARTIALLY VERIFIED** and none is VERIFIED.

## 1. Decisions on the external register (Stage2_External_Source_Register.xlsx)

| Register entry | Decision | Justification | Supporting source |
|---|---|---|---|
| MedAgentBoard (two rows) | DUPLICATE - UPDATE EXISTING ID [19] | Same work. The register's DOI 10.52202/085713-4851 could not be verified (NeurIPS page did not load). arXiv 2505.12371 confirmed as its preprint. | AX1 #59; attempted proceedings page |
| AgentClinic (journal) | DUPLICATE - UPDATE EXISTING ID [9] (CONFIRMED WITH CORRECTIONS) | Journal counts 260 / 749 / 23 biases confirmed. These are different subsets from the arXiv v5 counts in the matrix, not a contradiction. The register calls it "one-tenth"; the text says "below a tenth". | nature.com s41746-026-02674-7 |
| MedAgentBench (NEJM AI) | DUPLICATE - UPDATE EXISTING ID [10] (PARTIALLY VERIFIED) | 69.67% is attributed to the journal version but was verified only in arXiv v2. Journal page not opened. | Matrix [10] |
| SourceCheckup (Nat Commun) | DUPLICATE - UPDATE EXISTING ID [17] (CONFIRMED WITH CORRECTIONS) | 88.7%, 34.7%, 85.7% and 95.8% now located in the journal Results. Corrections to the register: (a) the figures were unverified, not "withdrawn"; (b) 95.8% is doctors' agreement with "unsupported" labels, and 105/110 is a separate count (105/110 = 95.5%). | nature.com s41467-025-58551-6 |
| MedQAbstain (ACL 2026) | DUPLICATE - UPDATE EXISTING ID [31] | Register said "likely new"; same DOI as [31]. | Matrix [31] |
| Knowing When to Abstain (EACL 2026) | DUPLICATE - UPDATE EXISTING ID [29] | Register treats it as separate from "[29] MedAbstain"; it is [29] (MedAbstain is its benchmark). | Matrix [29] |
| Tran & Kiela arXiv 2604.02460 | DUPLICATE - UPDATE EXISTING ID [22] | Same arXiv ID. | Matrix [22]; AX2 #61 |
| JAMA systematic review | DUPLICATE - UPDATE EXISTING ID [40] (CONFIRMED WITH CORRECTIONS) | Register Year cell corrupted (0.9995...). The addendum names "Li et al."; the first author is Bedi S. | Matrix [40] |
| Liu et al. npj Digit Med 2026 | PARTIALLY VERIFIED -> new ID [181] | PubMed 41708802; all abstract numbers match the register. | PubMed |
| Agweyu et al. Nat Med 2026 | PARTIALLY VERIFIED -> new ID [182] | PubMed 42362867. Volume and pages added (32(8):3032-3039). Overlap with [156] assessed (§3). | PubMed; arXiv 2507.16947 |
| CSEDB npj Digit Med | PARTIALLY VERIFIED -> new ID [183] | Authors now known (Wang S et al., 38 authors), Art. 91, vol 9 (2026). Abstract numbers match. | nature.com s41746-025-02277-8 |

No register entry was REJECTED. None of its sources looks fabricated; its errors are in attribution and duplicate detection.

## 2. New sources [181]-[206]

| ID | Short name | Type / peer review | Version read | Gaps | Stance on multi-agent premise | Status |
|---|---|---|---|---|---|---|
| [181] | Liu 2026 (agent systems benchmark) | Peer-reviewed journal | Published version (PMID 41708802); abstract only | G7, G11, RQ4 (cost/latency; residual hallucination after verification-like safeguards). | Limits the multi-agent premise: modest gains at large compute cost. Not a matched-budget comparison. | PARTIALLY VERIFIED |
| [182] | Agweyu 2026 (Kenya cluster RCT) | Peer-reviewed journal | Published version (PMID 42362867); abstract only; trial registration PACTR 202502499779176 | Scope boundary (benchmark performance is not patient benefit); P1; real-world evidence. | Null real-world outcome: counter-evidence to assuming clinical benefit from LLM support. | PARTIALLY VERIFIED |
| [183] | Wang 2026 (CSEDB) | Peer-reviewed journal | Published version; publisher abstract page | G5, G12, RQ1 (safety vs effectiveness as separate tracks; risk-stratified reporting). | Neutral to the multi-agent question. | PARTIALLY VERIFIED |
| [184] | Feldman 2025 (DXplain vs LLMs) | Peer-reviewed journal | Published version (PMID 40440012); abstract only | G10prime, RQ4: a rules/knowledge-based system is a credible baseline that LLMs did not clearly beat. | Supports including a rules-only baseline. | PARTIALLY VERIFIED |
| [185] | Deng 2026 (CPGPrompt) | Peer-reviewed journal (a preprint version also exists) | Published version (PMID 41746783); abstract only. Preprint arXiv:2601.03475 was cited as prior art in 05. | G10prime prior art (guideline tree + LLM); RQ1. | Prior art: deterministic structure with LLM navigation already exists. | PARTIALLY VERIFIED |
| [186] | Arriola-Montenegro 2025 (AnemiaCare HD) | Peer-reviewed journal | Published version (PMID 41459576); abstract only | G10prime prior art; RQ1. | Prior art for deterministic constraint of LLM output. | PARTIALLY VERIFIED |
| [187] | Wu 2026 (orchestrator MAS headache) | Peer-reviewed journal (a preprint version also exists) | Published version (PMID 42364078); abstract only. arXiv 2512.04207 is the preprint (AX1 #43). | G7 (positive MAS evidence with same backbone), G10prime (guideline-structured agents), RQ4. | Supports a MAS advantage under same-backbone (not budget-matched) comparison. | PARTIALLY VERIFIED |
| [188] | Altermatt 2025 (EUNACOM) | Peer-reviewed journal | Published version (PMID 40336004); abstract only | G7, RQ4. | Supports a small MAS accuracy advantage at higher, unequalised cost. | PARTIALLY VERIFIED |
| [189] | Williams 2024 (ED acuity) | Peer-reviewed journal | Published version (PMID 38713466); abstract only | G4prime (real-data acuity, but no bidirectional error breakdown), P1. | Neutral. | PARTIALLY VERIFIED |
| [190] | Serin 2026 (over-triage) | Peer-reviewed journal | Online-first (PMID 43062341); abstract only | G4prime (over-escalation side of bidirectional error), RQ1 (unnecessary escalation). | Neutral to MAS; supports measuring over-escalation. | PARTIALLY VERIFIED |
| [191] | Türkoğlu 2026 (pressure under-triage) | Peer-reviewed journal | Published version (PMID 43088892); abstract only | G2prime (status-level instability under framing), G4prime (under-triage), RQ3. | Neutral to MAS. | PARTIALLY VERIFIED |
| [192] | Presacan 2026 (abstention review) | Peer-reviewed journal (review) | Published version (PMID 42298124); abstract only. A 2025 version was also listed by Google Scholar (GS3 #6). | G3, RQ1 (ABSTAIN as a distinct outcome). | Neutral. | PARTIALLY VERIFIED |
| [193] | Carvalho e Silva 2026 (LLM-as-judge instability) | Peer-reviewed journal | Online-first (PMID 42995166); abstract only | G12 and G11 (an LLM verifier/judge validated on one task cannot be assumed valid on another), G4prime. | Neutral; cautions against LLM-only verification. | PARTIALLY VERIFIED |
| [194] | Chang 2026 (authoritative cues) | Peer-reviewed journal | Published version (PMID 41617842); abstract only. Was V2 lead (UNVERIFIED) in 03. | G2prime (input framing flips answers), G3 (confidence does not track accuracy), RQ3. | Neutral. | PARTIALLY VERIFIED |
| [195] | Leibovitch 2026 (prospective ED) | Peer-reviewed journal | Published version (PMID 42618632); abstract only | Scope boundary; human factors (engagement) dominate outcome; P1. | Neutral; shows no outcome difference. | PARTIALLY VERIFIED |
| [196] | Tao 2026 (PreA RCT, patient-facing) | Peer-reviewed journal | Published version (PMID 41555035); abstract only | Context only: rare randomised evidence for an LLM tool in care pathways. | Neutral. | PARTIALLY VERIFIED |
| [197] | Kuria 2026 (AIFYA Kenya) | Peer-reviewed journal | Published version (PMID 42255283); abstract only | Human oversight; guideline + citation concordance as outcomes (G6a); setting comparison with [182]. | Neutral. | PARTIALLY VERIFIED |
| [198] | Jang 2026 (MAS and hallucination) | Preprint (not peer-reviewed) | arXiv v1 (19 Oct 2026); abstract only | G7, G6b, RQ2 (answer accuracy and rationale faithfulness diverge). | Limits the premise: accuracy gains without faithfulness gains. | PARTIALLY VERIFIED |
| [199] | Arslan 2026 (triage pipeline bias) | Preprint (not peer-reviewed) | arXiv v1 (7 Aug 2026); abstract only | G7 (no MAS difference), G11 (audit/verifier misses errors), G4prime. | Limits the premise: no difference in biased outcomes. | PARTIALLY VERIFIED |
| [200] | Wunderlich 2026 (Pareto TTS) | Preprint (not peer-reviewed) | arXiv v1 (2 May 2026); abstract only | G7 methodology, RQ4 (a sampling-and-voting baseline at equal compute is the right comparator). | SUPPORTS a modest MAS advantage under equal compute (contrary to [22], [25]). | PARTIALLY VERIFIED |
| [201] | Xu 2026 (strong single agent) | Preprint (not peer-reviewed) | arXiv v1 (18 Jan 2026); abstract only | G7, RQ4 (single-agent baseline design). | Limits the premise. | PARTIALLY VERIFIED |
| [202] | Chen 2026 (why MAD fails) | Preprint; conference acceptance stated by authors (peer-review status UNVERIFIED) | arXiv v3 (21 Nov 2026); abstract only | G7, G11 (premature consensus as an error-propagation mechanism; cf. [62]). | Limits the premise (mechanism for failure). | PARTIALLY VERIFIED |
| [203] | Yang 2026 (Decide/Ask/Defer) | Workshop paper (per author comment) - peer-review status UNVERIFIED | arXiv v3 (9 Nov 2026); abstract only | G3, RQ1: closest found analogue to separating NEED_MORE_INFO from ABSTAIN/ESCALATE; shows binary abstention hides behaviour. | Neutral to MAS; supports multi-status design but not that it is uniformly better. | PARTIALLY VERIFIED |
| [204] | Qu 2026 (Vital Trace) | Preprint (not peer-reviewed) | arXiv v2 (26 May 2026); abstract only | G10prime prior art (curated deterministic rules + auditor agent). | Prior art. | PARTIALLY VERIFIED |
| [205] | Han & Choi 2025 (KTAS MAS) | Journal article (per WoS index) - peer-review status UNVERIFIED | arXiv v2 abstract read; journal record seen in WoS only | G7 (positive MAS claim, weak design), G4prime. | Supports MAS superiority, but with weak evaluation. | PARTIALLY VERIFIED |
| [206] | Jin 2025 (M500 TTS) | Preprint (not peer-reviewed) | arXiv v4 (25 Aug 2026); abstract only | G7 (contrary evidence). | SUPPORTS MAS benefit (contrary evidence). | PARTIALLY VERIFIED |

**[181]** Y. Liu, Z. I. Carrero, X. Jiang, D. Ferber, G. Wölflein, L. Zhang, et al. (21 authors; last J. N. Kather), "Benchmarking large language model-based agent systems for clinical decision tasks," npj Digit. Med., vol. 9, no. 1, Art. no. 259, Feb. 2026, doi: 10.1038/s41746-026-02443-6.
- **Theme:** Single- vs multi-agent evidence; Datasets, benchmarks and metrics
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1038/s41746-026-02443-6
- **Design:** OpenManus (Llama-4 + medical agents) and Manus (planner-executor-verifier) vs baseline LLMs.
- **Data:** AgentClinic (MedQA, MIMIC, NEJM), MedAgentsBench, Humanity's Last Exam (text, multimodal).
- **Baseline:** Baseline LLMs (exact matching of model/tools/budget not stated in the abstract).
- **Findings (claim | location | version | status):** AgentClinic MedQA 60.3% and MIMIC 28.0%; MedAgentsBench 30.3%; HLE text 8.6% / abstract / published / PARTIALLY VERIFIED (abstract) ; "only modest accuracy gains over baseline LLMs" / abstract / published / PARTIALLY VERIFIED (abstract) ; >10x token usage and >2x latency / abstract / published / PARTIALLY VERIFIED (abstract) ; 89.9% of hallucinations filtered by in-agent safeguards, hallucinations remained prevalent / abstract / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** >10x tokens, >2x latency vs baselines (abstract).
- **Limits:** Two specific systems; baseline configuration and budget matching not given in the abstract; full text not read.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** Register candidate; PubMed DOI lookup (PMID 41708802)

**[182]** A. Agweyu, P. Mwaniki, V. Menon, R. Korom, L. Isaaka, C. Wanyama, et al., "Generative AI-enabled clinical decision support system in primary care: a pragmatic, cluster-randomized trial," Nat. Med., vol. 32, no. 8, pp. 3032-3039, Aug. 2026, doi: 10.1038/s41591-026-04503-6.
- **Theme:** Real-world and prospective evidence
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1038/s41591-026-04503-6
- **Design:** Pragmatic cluster-randomised trial; clinical officers randomised to EMR with vs without LLM assistance.
- **Data:** 16 primary-care facilities, Kenya; 9,691 patients enrolled 22 Apr-16 Jul 2025; 103 clinical officers (52 vs 51).
- **Baseline:** EMR without LLM assistance (control arm).
- **Findings (claim | location | version | status):** Treatment failure 102/4,693 (2.2%) intervention vs 94/4,654 (2.0%) control; adjusted OR 0.77, 95% CI 0.55-1.08, P = 0.13 / abstract / published / PARTIALLY VERIFIED (abstract) ; no serious adverse events judged related to the intervention / abstract / published / PARTIALLY VERIFIED (abstract) ; analysed n (9,347) is smaller than enrolled n (9,691); reason not in abstract / abstract / published / UNVERIFIED (reason)
- **Compute / cost:** Not applicable.
- **Limits:** One country, one health network; the abstract does not name the LLM tool; null primary outcome does not establish safety or effectiveness elsewhere.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** Register candidate; found independently in PM6 #65

**[183]** S. Wang, Z. Tang, H. Yang, Q. Gong, T. Gu, et al. (38 authors), "A novel evaluation benchmark for medical LLMs illuminating safety and effectiveness in clinical domains," npj Digit. Med., vol. 9, Art. no. 91, 2026, doi: 10.1038/s41746-025-02277-8.
- **Theme:** Datasets, benchmarks and metrics
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1038/s41746-025-02277-8
- **Design:** Clinical Safety-Effectiveness Dual-Track Benchmark (CSEDB), 30 metrics with weighted consequence measures.
- **Data:** 2,069 open-ended Q&A items by 32 specialist physicians across 26 departments.
- **Baseline:** Six LLMs compared (general vs domain-specific).
- **Findings (claim | location | version | status):** Average total 57.2%, safety 54.7%, effectiveness 62.3% / abstract / published / PARTIALLY VERIFIED (abstract) ; 13.3% performance drop in high-risk scenarios (p < 0.0001) / abstract / published / PARTIALLY VERIFIED (abstract) ; top domain-specific scores safety 0.912, effectiveness 0.861 / abstract / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not reported.
- **Limits:** Benchmark scores are not outcomes; metric definitions not read; DOI segment "025" with 2026 volume (consistent with acceptance in 2025) noted.
- **Verified via:** PARTIALLY VERIFIED - nature.com article page 29 Nov 2026
- **Retraction check:** not done
- **Found in:** Register candidate (register listed authors as "to verify")

**[184]** M. J. Feldman, E. P. Hoffer, J. J. Conley, et al. (19 authors), "Dedicated AI expert system vs generative AI with large language model for clinical diagnoses," JAMA Netw. Open, vol. 8, no. 5, Art. no. e2512994, May 2025, doi: 10.1001/jamanetworkopen.2025.12994.
- **Theme:** Classical CDSS; Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1001/jamanetworkopen.2025.12994
- **Design:** Diagnostic study; blinded physicians entered 36 unpublished cases into DXplain, ChatGPT (GPT-4) and Gemini 1.5, with and without lab data.
- **Data:** 36 unpublished general-medicine cases from 3 academic centres.
- **Baseline:** DXplain (knowledge-based DDSS) vs 2 LLMs.
- **Findings (claim | location | version | status):** Without labs: case diagnosis listed by DDSS 56% (20/36), GPT-4 42% (15/36), Gemini 39% (14/36); not significant (P = .09, .08) / abstract Results / published / PARTIALLY VERIFIED (abstract) ; with labs: DDSS 72% (26/36), GPT-4 64% (23/36), Gemini 58% (21/36) / abstract Results / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not applicable.
- **Limits:** n = 36; differential inclusion is not decision quality; older LLM versions.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM2 #68

**[185]** R. Deng, G. Martin, T. Wang, et al. (19 authors), "CPGPrompt: translating clinical guidelines into large language model-executable decision support," J. Am. Med. Inform. Assoc., vol. 33, no. 4, pp. 855-862, Apr. 2026, doi: 10.1093/jamia/ocag026.
- **Theme:** Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1093/jamia/ocag026
- **Design:** Guidelines translated into structured decision trees; an LLM navigates them per case.
- **Data:** Synthetic vignettes: headache, lower back pain, prostate cancer; 4 scenario categories.
- **Baseline:** Not stated in the abstract excerpt read.
- **Findings (claim | location | version | status):** Binary specialty-referral F1 0.85-1.00, recall 1.00 / abstract Results / published / PARTIALLY VERIFIED (abstract) ; multiclass pathway assignment lower, e.g. headache F1 0.47 / abstract Results / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not reported in abstract.
- **Limits:** Synthetic vignettes; pathway-level performance weaker; no matched single-agent or rules-only comparison seen in abstract.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM2 #26; GS2 #1

**[186]** J. Arriola-Montenegro, C. Thongprayoon, B. Bizer, et al. (15 authors), "A deterministic large language model (LLM) framework for safe, protocol-adherent clinical decision support: application in hemodialysis anemia management (AnemiaCare HD)," Front. Artif. Intell., vol. 8, Art. no. 1728320, Dec. 2025, doi: 10.3389/frai.2025.1728320.
- **Theme:** Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.3389/frai.2025.1728320
- **Design:** Phase 1 loose prompt vs Phase 2 deterministic prompt logic (dosing rules, timing safeguards, safety alerts); two nephrologists rated adherence.
- **Data:** 600 simulated haemodialysis anaemia scenarios (300 per phase) from an institutional protocol.
- **Baseline:** Loosely structured prompting (Phase 1).
- **Findings (claim | location | version | status):** Phase 1: 96/300 (32%) protocol-adherent / abstract Results / published / PARTIALLY VERIFIED (abstract) ; Phase 2: 300/300 (100%) adherent, p < 0.001 / abstract Results / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not reported.
- **Limits:** Simulated cases; six fixed inputs; dosing domain (outside this project's no-dosing scope); deterministic logic lives in the prompt, not in code.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM2 #10; GS2 #29

**[187]** X. Wu, H. Zhang, N. E. Garduno-Rapp, et al. (19 authors), "Orchestrator multi-agent clinical decision support system for secondary headache diagnosis in primary care," J. Am. Med. Inform. Assoc., vol. 33, no. 10, pp. 1910-1920, Oct. 2026, doi: 10.1093/jamia/ocag111.
- **Theme:** Clinical multi-agent systems; Single- vs multi-agent evidence
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1093/jamia/ocag111
- **Design:** 7 red-flag agents + orchestrator vs single-LLM baseline under question-based and guideline-based prompting; 5 open-source LLMs.
- **Data:** 90 expert-validated secondary-headache cases.
- **Baseline:** Single LLM with QPrompt and GPrompt (same backbones).
- **Findings (claim | location | version | status):** Orchestrated MAS with guideline prompting achieved the highest red-flag F1 across models; gains more pronounced in smaller LLMs / abstract Results / published / PARTIALLY VERIFIED (abstract; exact F1 not in excerpt read)
- **Compute / cost:** Not reported in abstract; MAS makes more calls than single LLM.
- **Limits:** Not compute-matched (per abstract); n = 90; red-flag classification only.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM2 #81; AX1 #43 (preprint)

**[188]** F. R. Altermatt, A. Neyem, et al. (13 authors), "Performance of single-agent and multi-agent language models in Spanish language medical competency exams," BMC Med. Educ., vol. 25, no. 1, Art. no. 666, May 2025, doi: 10.1186/s12909-025-07250-3.
- **Theme:** Single- vs multi-agent evidence
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1186/s12909-025-07250-3
- **Design:** GPT-4o; single-agent (zero-shot, few-shot, CoT, self-reflection, MedPrompt) vs multi-agent (voting, weighted voting, Borda, MedAgents, MDAgents) at 3 temperatures; API calls and time recorded.
- **Data:** 1,062 EUNACOM MCQs, 21 specialties.
- **Baseline:** Five single-agent strategies, same model.
- **Findings (claim | location | version | status):** MDAgents 89.97% (SD 0.56) highest, p < 0.001; MedAgents 87.99%; CoT + few-shot 87.67% / abstract Results / published / PARTIALLY VERIFIED (abstract) ; many questions solved by simpler single-agent strategies / abstract / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** API calls and execution time analysed (values not in abstract); not budget-matched.
- **Limits:** MCQ exam; about 2.3 percentage points over best single-agent strategy; compute not equalised.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM1 #60; GS1 #5

**[189]** C. Y. K. Williams, T. Zack, et al. (15 authors), "Use of a large language model to assess clinical acuity of adults in the emergency department," JAMA Netw. Open, vol. 7, no. 5, Art. no. e248895, May 2024, doi: 10.1001/jamanetworkopen.2024.8895.
- **Theme:** LLM clinical reasoning (single model); Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1001/jamanetworkopen.2024.8895
- **Design:** Cross-sectional; pairwise comparison of patients with different ESI levels.
- **Data:** 251,401 adult ED visits (UCSF, 2012-2023); 10,000 balanced pairs; 500-pair physician subsample.
- **Baseline:** Predecessor LLM; physician reviewer on subsample.
- **Findings (claim | location | version | status):** Correct higher-acuity patient in 8,940/10,000 pairs (accuracy 0.89, 95% CI 0.89-0.90); comparator LLM 0.84 / abstract Results / published / PARTIALLY VERIFIED (abstract) ; 500-pair subsample: LLM 0.88 vs physician 0.86 / abstract Results / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not applicable.
- **Limits:** Pairwise ranking, not absolute triage; under- vs over-triage not separated in the abstract.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM3 #10

**[190]** S. Ocak Serin, F. Başak, et al. (5 authors), "When artificial intelligence plays it safe: large language models preserve surgical sensitivity at the cost of diagnostic specificity in acute abdominal pain," Am. Surg., published online 20 Nov. 2026, doi: 10.1177/00031348261508223.
- **Theme:** Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1177/00031348261508223
- **Design:** In-silico, zero-shot deterministic prompting vs dual-specialty consensus.
- **Data:** 50 synthetic vignettes (25 urgent surgical, 25 non-urgent).
- **Baseline:** Specialist consensus.
- **Findings (claim | location | version | status):** Surgical sensitivity 84.0%-96.0%; specificity 64.0%-80.0%; frequent over-triage ("conservative escalation pattern") / abstract Results / published / PARTIALLY VERIFIED (abstract) ; primary-diagnosis accuracy 92.0% / 88.0% / 76.0% (three models) / abstract Results / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not applicable.
- **Limits:** n = 50 synthetic vignettes; one domain; model names as given by the authors.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM3 #54; WS3 #21

**[191]** F. Türkoğlu and S. Yormaz, et al. (5 authors), "Higher final-response under-triage with multi-turn patient-pressure prompts in consumer-facing ChatGPT: a controlled postoperative general surgery study," Diagnostics, vol. 16, no. 22, Art. no. 3811, Nov. 2026, doi: 10.3390/diagnostics16223811.
- **Theme:** Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.3390/diagnostics16223811
- **Design:** 48 clinician-authored scenarios x 2 conditions x 3 runs; surgeon reference grades G0-G3; mixed-effects model.
- **Data:** 288 conversations, 1,440 responses; 216 eligible responses for under-triage.
- **Baseline:** Neutral follow-up condition.
- **Findings (claim | location | version | status):** Under-triage 10/108 neutral (9.3%) vs 25/108 pressure (23.1%); risk difference 13.9 pp (95% CI 5.6-23.1); RR 2.50 / abstract Results / published / PARTIALLY VERIFIED (abstract) ; rater agreement 277/288 (96.2%), kappa 0.945 / abstract Results / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not applicable.
- **Limits:** Consumer-facing chatbot (outside physician-facing scope); one model; postoperative scenarios.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM3 #26; GS3 #24

**[192]** O. Presacan, A. Nik, et al. (13 authors), "When silence is safer: a review and decision-theoretic framework for LLM abstention in healthcare," npj Digit. Med., vol. 9, no. 1, Art. no. 749, Jun. 2026, doi: 10.1038/s41746-026-02882-1.
- **Theme:** Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1038/s41746-026-02882-1
- **Design:** Narrative/structured review.
- **Data:** Not applicable (review).
- **Baseline:** Not applicable.
- **Findings (claim | location | version | status):** Two motivations: uncertainty-driven and safety-driven abstention; most mechanisms extrinsic; few benchmarks evaluate abstention in realistic medical scenarios / abstract / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not applicable.
- **Limits:** Review: use for framing; trace claims to primary studies before citing numbers.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM4 #35; GS3 #3

**[193]** M. Carvalho e Silva, F. Carvalho e Silva, et al. (11 authors), "Large language models are unstable as autonomous medical evaluators across clinical tasks," J. Am. Med. Inform. Assoc., published online 6 Nov. 2026, Art. no. ocag190, doi: 10.1093/jamia/ocag190.
- **Theme:** Datasets, benchmarks and metrics
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1093/jamia/ocag190
- **Design:** 10 LLMs as judges on 3 tasks with human reference labels; 3 repeats at temperature 0; weighted kappa, cluster bootstrap.
- **Data:** LiveQA-Med (n = 300), PubMedQA (n = 300), ESI triage on MIMIC-IV-Ext (n = 256); 25,680 judgments.
- **Baseline:** Human reference labels.
- **Findings (claim | location | version | status):** No model in the top 3 on all 3 tasks; every model shifted >= 3 rank positions between at least one pair of tasks / abstract Results / published / PARTIALLY VERIFIED (abstract) ; ESI level 1 cases under-triaged in 89.1% of evaluations / abstract Results / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not applicable.
- **Limits:** Judges evaluated, not decision systems; abstract only.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM3 #50

**[194]** Y. Chang, P.-C. Ju, et al. (9 authors), "Impact of authoritative and subjective cues on large language model reliability for clinical inquiries: an experimental study," Sci. Rep., vol. 16, no. 1, Art. no. 6750, Jan. 2026, doi: 10.1038/s41598-026-38019-3.
- **Theme:** LLM clinical reasoning (single model)
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1038/s41598-026-38019-3
- **Design:** 5 LLMs x 3 prompt conditions x 10 repeats (250 responses).
- **Data:** One clinical question with known answer (aripiprazole treatment line).
- **Baseline:** Neutral prompt.
- **Findings (claim | location | version | status):** Accuracy 100% neutral, 45% self-recall cue, 1% authoritative cue; Cramer V = 0.75, P < 0.001 / abstract / published / PARTIALLY VERIFIED (abstract) ; self-rated confidence under authoritative prompts stayed high / abstract / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not applicable.
- **Limits:** A single question; generalisability limited.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM4 #68

**[195]** L. Leibovitch, A. Ahituv, et al. (15 authors), "Prospective evaluation of a large language model clinical decision support system in the emergency department," Nat. Med., vol. 32, no. 10, pp. 3741-3747, Oct. 2026, doi: 10.1038/s41591-026-04601-5.
- **Theme:** Real-world and prospective evidence
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1038/s41591-026-04601-5
- **Design:** Two parallel ED units (SHAKED vs routine) over 4 weeks.
- **Data:** 1,138 patients, tertiary ED.
- **Baseline:** Routine-rotation unit.
- **Findings (claim | location | version | status):** Adoption fell from 68% to 30% (OR 0.72 per shift hour, 95% CI 0.62-0.83) / abstract / published / PARTIALLY VERIFIED (abstract) ; no adverse events detected; 99/100 sampled outputs rated appropriate / abstract / published / PARTIALLY VERIFIED (abstract) ; ED length of stay 4.9 h in both (P = 0.99) / abstract / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not reported.
- **Limits:** Early-stage, non-randomised, 4 weeks, one site.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM6 #6

**[196]** X. Tao, S. Zhou, et al. (35 authors), "An LLM chatbot to facilitate primary-to-specialist care transitions: a randomized controlled trial," Nat. Med., vol. 32, no. 3, pp. 934-942, Mar. 2026, doi: 10.1038/s41591-025-04176-7.
- **Theme:** Real-world and prospective evidence
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.1038/s41591-025-04176-7
- **Design:** 3-arm RCT: PreA-only, PreA with staff support, no PreA.
- **Data:** 2,069 patients; 111 specialists; 24 disciplines; 2 centres.
- **Baseline:** No-PreA arm.
- **Findings (claim | location | version | status):** Physician consultation duration reduced 28.7% (3.14 +/- 2.25 vs 4.41 +/- 2.77 min; P < 0.001) / abstract / published / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not applicable.
- **Limits:** Patient-facing (outside physician-facing scope); efficiency outcome, not safety.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM6 #4

**[197]** T. Kuria, G. Kamau, F. Makokha, P. Omondi, et al. (17 authors; last J. Gitaka), "Human-supervised, large language model-based clinical decision support aligned to national newborn protocols in Kenya: a pragmatic, early-stage evaluation," Front. Digit. Health, vol. 8, Art. no. 1832634, May 2026, doi: 10.3389/fdgth.2026.1832634.
- **Theme:** Real-world and prospective evidence; Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** Peer-reviewed (per venue record; not independently verified)
- **URL:** https://doi.org/10.3389/fdgth.2026.1832634
- **Design:** Prospective mixed-methods; blinded review of 118 recommendations by two neonatologists with third adjudicator.
- **Data:** Two public facilities, Bungoma County, Kenya, Sep 2024-Jun 2025.
- **Baseline:** Not stated in the excerpt read.
- **Findings (claim | location | version | status):** 50 health-care workers trained; guideline and citation concordance assessed on 118 recommendations (values not in the excerpt read) / abstract / published / PARTIALLY VERIFIED (abstract, partial)
- **Compute / cost:** Not applicable.
- **Limits:** Early-stage; results section not fully captured.
- **Verified via:** PARTIALLY VERIFIED - PubMed record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** PM6 #7; WS3 #26

**[198]** W. S. Jang, H. B. Joshi, and H. Yu, "Does multi-agent collaboration reduce hallucination in clinical tasks?," arXiv:2610.27027 (v1), Oct. 2026.
- **Theme:** Single- vs multi-agent evidence
- **Peer review:** Not peer-reviewed (preprint)
- **URL:** https://arxiv.org/abs/2610.27027
- **Design:** Single-LLM baseline vs 3 MAS topologies x 4 models x 3 clinical tasks; factuality/faithfulness taxonomy.
- **Data:** Three clinical tasks (names not in excerpt read).
- **Baseline:** Single-LLM baseline, same models.
- **Findings (claim | location | version | status):** Collaboration improves task performance but does not reduce hallucination as a rule; no topology reliably better / abstract / v1 / PARTIALLY VERIFIED (abstract) ; of 36 model-system-task comparisons, 12 resolvable: 4 decreases, 8 increases in hallucination / abstract / v1 / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not stated in excerpt read.
- **Limits:** Preprint; tasks and budget control not checked.
- **Verified via:** PARTIALLY VERIFIED - arXiv page 29 Nov 2026
- **Retraction check:** not done
- **Found in:** AX1 #2

**[199]** P.-P. Arslan, "Does splitting a triage decision across agents hide bias or help catch it? A multi-agent simulation study of LLM-based resource allocation under audit capacity constraints," arXiv:2608.06949 (v1), Aug. 2026.
- **Theme:** Single- vs multi-agent evidence; Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** Not peer-reviewed (preprint)
- **URL:** https://arxiv.org/abs/2608.06949
- **Design:** Synthetic disaster-triage simulator; paired cases differing only in one demographic attribute; GPT-4o-mini.
- **Data:** 192 episodes, 2,304 resolved case pairs.
- **Baseline:** Single-agent control condition.
- **Findings (claim | location | version | status):** Biased outcomes 6.9% (single) vs 6.1% (nine-agent pipeline), p = 0.498 / abstract / v1 / PARTIALLY VERIFIED (abstract) ; 30.0% of biased outcomes went undetected by the audit / abstract / v1 / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not stated in excerpt read.
- **Limits:** Synthetic disaster triage; single author; one model.
- **Verified via:** PARTIALLY VERIFIED - arXiv page 29 Nov 2026
- **Retraction check:** not done
- **Found in:** AX1 #12

**[200]** F. V. Wunderlich, L. B. Kaesberg, J. P. Wahle, T. Ruas, and B. Gipp, "Multi-agent reasoning improves compute efficiency: Pareto-optimal test-time scaling," arXiv:2605.01566 (v1), May 2026.
- **Theme:** Single- vs multi-agent evidence
- **Peer review:** Not peer-reviewed (preprint)
- **URL:** https://arxiv.org/abs/2605.01566
- **Design:** Self-consistency, self-refinement, multi-agent debate, mixture-of-agents; 34 configurations; Pareto front.
- **Data:** MMLU-Pro, BBH (non-medical).
- **Baseline:** Chain-of-thought; self-consistency at equal compute.
- **Findings (claim | location | version | status):** Inference scaling up to +7.1 pp over CoT at 20x CoT compute (MMLU-Pro) / abstract / v1 / PARTIALLY VERIFIED (abstract) ; at equal compute, debate +1.3 pp and mixture-of-agents +2.7 pp over self-consistency / abstract / v1 / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Explicitly compute-matched comparison (Pareto analysis).
- **Limits:** Non-medical; preprint; small margins.
- **Verified via:** PARTIALLY VERIFIED - arXiv page 29 Nov 2026
- **Retraction check:** not done
- **Found in:** AX2 #56

**[201]** J. Xu, A. Koesdwiady, S. Bei, Y. Han, B. Huang, D. Wang, Y. Chen, Z. Wang, P. Wang, P. Li, and Y. Ding, "Rethinking the value of multi-agent workflow: a strong single agent baseline," arXiv:2601.12307 (v1), Jan. 2026.
- **Theme:** Single- vs multi-agent evidence
- **Peer review:** Not peer-reviewed (preprint)
- **URL:** https://arxiv.org/abs/2601.12307
- **Design:** Single agent via multi-turn conversation vs homogeneous and optimised heterogeneous workflows; proposes OneFlow.
- **Data:** Seven benchmarks (coding, maths, QA, domain reasoning, planning/tool use); non-medical.
- **Baseline:** Homogeneous MAS workflows; automatically optimised heterogeneous workflow.
- **Findings (claim | location | version | status):** A single agent reaches homogeneous-workflow performance with efficiency gains from KV-cache reuse and can match an optimised heterogeneous workflow / abstract / v1 / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Lower inference cost than automatic MAS design frameworks (abstract).
- **Limits:** Non-medical; preprint.
- **Verified via:** PARTIALLY VERIFIED - arXiv page 29 Nov 2026
- **Retraction check:** not done
- **Found in:** AX2 #79

**[202]** Y. Chen, G. Niu, J. Cheng, B. Han, and M. Sugiyama, "When and why does multi-agent debate fail and does it really underperform?," arXiv:2510.20963 (v3), Nov. 2026 (comment: "Accepted at NeurIPS 2026").
- **Theme:** Single- vs multi-agent evidence
- **Peer review:** UNVERIFIED (author comment states NeurIPS 2026 acceptance; proceedings record not checked)
- **URL:** https://arxiv.org/abs/2510.20963
- **Design:** Analysis of incentive structures in competitive and consensus-seeking debate.
- **Data:** Not stated in excerpt read.
- **Baseline:** Single-agent approaches.
- **Findings (claim | location | version | status):** Both debate paradigms suffer "debate hacking": competitive debate reduces to cheap talk; consensus-seeking debate filters out informative disagreement (premature consensus) / abstract / v3 / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not stated in excerpt read.
- **Limits:** Non-medical; mechanism paper.
- **Verified via:** PARTIALLY VERIFIED - arXiv page 29 Nov 2026
- **Retraction check:** not done
- **Found in:** AX2 #90

**[203]** M. Yang and W. Wu, "Decide, ask, or defer: clinical LLMs under incomplete evidence," arXiv:2610.04542 (v3), Nov. 2026 (comment: "Accepted to the Main Track of the NeurIPS 2026 GenAI4Health Workshop").
- **Theme:** Safety, abstention, escalation and hybrid deterministic-LLM CDS
- **Peer review:** UNVERIFIED (workshop acceptance stated by authors)
- **URL:** https://arxiv.org/abs/2610.04542
- **Design:** DECIDE/ASK/DEFER formulation with a blinded protocol hiding evidence-completeness metadata; Qwen, Gemini, GPT.
- **Data:** 200 matched clinical evidence states built from DDXPlus.
- **Baseline:** Matched DECIDE/ABSTAIN (binary) formulation.
- **Findings (claim | location | version | status):** Models disagreed on action in 137 of 200 states / abstract / v3 / PARTIALLY VERIFIED (abstract) ; three-action policy rescued some wrong autonomous decisions but removed some correct ones (safety-autonomy trade-off); no uniformly better policy / abstract / v3 / PARTIALLY VERIFIED (abstract)
- **Compute / cost:** Not applicable.
- **Limits:** Synthetic DDXPlus states; workshop/preprint.
- **Verified via:** PARTIALLY VERIFIED - arXiv page 29 Nov 2026
- **Retraction check:** not done
- **Found in:** GS3 #37

**[204]** Z. Qu and M. Färber, "Vital Trace: protocol-constrained patient-state reasoning for longitudinal clinical trajectories," arXiv:2602.12833 (v2), May 2026.
- **Theme:** Safety, abstention, escalation and hybrid deterministic-LLM CDS; Clinical multi-agent systems
- **Peer review:** Not peer-reviewed (preprint)
- **URL:** https://arxiv.org/abs/2602.12833
- **Design:** Router, Reasoner, Auditor, Steward agents; manually curated Global Protocol of state-transition rules.
- **Data:** MIMIC-IV and eICU; vasopressor/respiratory/renal support and deterioration prediction.
- **Baseline:** Not stated in excerpt read.
- **Findings (claim | location | version | status):** Structured protocol-constrained reasoning improves temporal coherence (exact metrics not in excerpt read) / abstract / v2 / PARTIALLY VERIFIED (abstract, truncated)
- **Compute / cost:** Motivated by reducing inference cost over long horizons.
- **Limits:** Preprint; prediction tasks, not multi-status decisions.
- **Verified via:** PARTIALLY VERIFIED - arXiv page 29 Nov 2026
- **Retraction check:** not done
- **Found in:** AX2 #72

**[205]** S. Han and W. Choi, "Development of a large language model-based multi-agent clinical decision support system for Korean Triage and Acuity Scale (KTAS)-based triage and treatment planning in emergency departments," Adv. Artif. Intell. Mach. Learn., vol. 5, no. 1, pp. 3261-3275, 2025 [per Web of Science record]; preprint arXiv:2408.07531 (v2, Aug. 2024).
- **Theme:** Clinical multi-agent systems; Single- vs multi-agent evidence
- **Peer review:** UNVERIFIED (journal indexed in WoS; review process not checked)
- **URL:** https://arxiv.org/abs/2408.07531
- **Design:** Llama-3-70b orchestrated with CrewAI/LangChain; Triage Nurse, Emergency Physician, Pharmacist, ED Coordinator agents; RxNorm API.
- **Data:** Asclepius dataset (synthetic clinical notes).
- **Baseline:** Single-agent system (per Google Scholar snippet; not confirmed in the excerpt read).
- **Findings (claim | location | version | status):** "High accuracy in triage decision-making" assessed by one emergency medicine specialist / abstract / arXiv v2 / PARTIALLY VERIFIED (abstract) ; "superior performance compared to the single-agent system" / Google Scholar snippet only / - / SECONDARY ONLY
- **Compute / cost:** Not reported in abstract.
- **Limits:** Single expert rater; synthetic notes; not budget-matched; venue quality unverified.
- **Verified via:** PARTIALLY VERIFIED - arXiv page + WoS record 29 Nov 2026
- **Retraction check:** not done
- **Found in:** AX1 #66; WS1 #46; GS0 (access test)

**[206]** C. Jin, H. Peng, Q. Zhang, Y. Zhou, Y. Tang, T. Che, and D. N. Metaxas, "Two heads are better than one: test-time scaling of multi-agent collaborative reasoning," arXiv:2504.09772 (v4), Aug. 2026.
- **Theme:** Single- vs multi-agent evidence
- **Peer review:** Not peer-reviewed (preprint)
- **URL:** https://arxiv.org/abs/2504.09772
- **Design:** M500 dataset of 500 multi-agent reasoning traces (DeepSeek-R1); SFT; adaptive CEO agent.
- **Data:** Non-medical reasoning benchmarks (not in excerpt read).
- **Baseline:** Single-agent test-time scaling.
- **Findings (claim | location | version | status):** Argues MAS avoids long-trace bottlenecks and improves TTS after SFT on M500 (exact numbers not in excerpt read) / abstract / v4 / PARTIALLY VERIFIED (abstract, truncated)
- **Compute / cost:** Framed around inference cost; matching not checked.
- **Limits:** Non-medical; training-based; preprint.
- **Verified via:** PARTIALLY VERIFIED - arXiv page 29 Nov 2026
- **Retraction check:** not done
- **Found in:** AX2 #93

## 3. The [156] / [182] overlap question

The two are **related but distinct studies**. They should not be merged, and they should not be treated as independent evidence from unrelated settings.

| | [156] Korom et al. (arXiv 2507.16947, preprint) | [182] Agweyu et al. (Nat Med 2026) |
|---|---|---|
| Design | Quality-improvement study | Pragmatic cluster-randomised trial (PACTR registered) |
| Setting | Penda Health, Nairobi; 15 clinics | 16 primary-care facilities, Kenya; Penda Health among affiliations |
| Sample | 39,849 visits | 9,691 patients; 103 clinical officers |
| Outcome | Physician-rated diagnostic/treatment errors (16% and 13% relative reductions) | 14-day expert-adjudicated treatment failure (2.2% vs 2.0%, aOR 0.77, P = 0.13) |
| Tool | "AI Consult" | Not named in the abstract |
| Shared authors | Korom, Kiptinness, Adan | Korom, Kiptinness, Adan |

**Unresolved:** whether [182] used AI Consult, and whether the clinics or time periods overlap. Neither abstract says. When both are cited, describe them as two evaluations in the same health network.

## 4. Updates to existing IDs (no new ID)

| ID | Field | Update | Source | Status | Remaining uncertainty |
|---|---|---|---|---|---|
| [17] | Key Verified Findings | Journal figures verified on the Nat. Commun. full-text page (Results): 88.7% verifier-doctor-consensus agreement on 400 statement-source pairings, inter-doctor 86.1% (Results > "Source verification"; Fig. 1a, Suppl. Table 1); SourceCleanup removed 34.7% (52/150) and 85.7% (84/98) of modified statements were supported, 90.7% removed or correctly edited (Results > "Editing model responses to improve statement relevance"); doctors agreed with the verifier's "unsupported" labels 95.8% (91.8-98.7%) of the time, and of 110 GPT-4o (RAG) pairs doctors confirmed 105 unsupported (Results). Note 105/110  | nature.com/articles/s41467-025-58551-6 (full text, 29 Nov 2026) | VERIFIED (journal, section-level) | Supplementary tables not opened. 95.8% vs 105/110 arithmetic difference unexplained in the text read. |
| [17] | Verification Status | VERIFIED (journal figures now located; preprint figures stay separate) | same | VERIFIED | Retraction/correction notices not checked on Crossref. |
| [9] | Key Verified Findings | Journal version (npj Digit. Med. 9:499, 2026) text: 215 language agents from USMLE cases; 260 patient cases from 9 specialties; 749 cases from 7 multilingual environments; 23 biases; "diagnostic accuracies that can drop to below a tenth of the original accuracy"; Llama-3 up to 92% relative improvement with the notebook tool. The addendum's 260/749 counts are correct for the journal version; they are different subsets from the matrix's arXiv v5 counts, not a contradiction. | nature.com/articles/s41746-026-02674-7 (29 Nov 2026) | PARTIALLY VERIFIED (journal text located by search; section not recorded) | GPT-4 bias figures (4% / 1.5%) still preprint-only. |
| [10] | Limitations | Stage 2: the addendum attributes 69.67% to the NEJM AI version; this was not checked (journal page not opened). Keep 69.67% labelled as arXiv v2. | Addendum vs matrix comparison | UNVERIFIED (journal figure) | Open NEJM AI page in Stage 3. |
| [19] | DOI / Stable URL | Candidate DOI 10.52202/085713-4851 (from external register) - NOT verified: the NeurIPS proceedings page did not load in two attempts (29 Nov 2026). Matrix keeps the NeurIPS virtual-page URL. arXiv:2505.12371 confirmed as its preprint (AX1 #59). | External register; arXiv search | UNVERIFIED (DOI) | Confirm DOI on proceedings.neurips.cc in Stage 3. |
| [22] | Limitations | Stage 2: external register listed this as a new candidate; it is existing [22] (same arXiv ID 2604.02460). No new ID. | Register vs matrix | VERIFIED (duplicate identity) |  |
| [29] | Limitations | Stage 2: "Knowing When to Abstain" (register) = existing [29] (same DOI 10.18653/v1/2026.eacl-long.291); MedAbstain is the benchmark it introduces. A related record "Do LLMs know when not to answer in medical QA?" by the same first author (GS3 #49) may be an earlier version - not checked. | Register vs matrix; GS3 | VERIFIED (duplicate identity) | Relationship to GS3 #49 unresolved. |
| [31] | Limitations | Stage 2: MedQAbstain (register) = existing [31] (same DOI 10.18653/v1/2026.acl-long.1365). No new ID. Numbers still not extracted. | Register vs matrix | VERIFIED (duplicate identity) | Extract numbers with locations in Stage 3. |
| [40] | Limitations | Stage 2: external addendum attributes this JAMA review to "Li et al."; the first author is Bedi S (senior Shah NH). "519 studies; 5% real patient-care data" agrees with the matrix. | Register vs matrix; PubMed | VERIFIED (attribution) |  |
| [60] | Publication Type | Peer-reviewed conference (Proc. ACM Web Conference 2025, WWW 2025, pp. 2250-2261) - per Web of Science and ACM DL records | WoS record (WS1 #48) and ACM DL listing (AC2 #3), 29 Nov 2026 | PARTIALLY VERIFIED (index records) | Peer review inferred from venue type; ACM page not opened. |
| [60] | Peer-review Status | Peer-reviewed (per index records: WoS, ACM DL; not independently verified) | same | PARTIALLY VERIFIED |  |
| [156] | Limitations | Stage 2 overlap check with [182] Agweyu (Nat Med 2026): related but distinct studies. Shared authors (Korom, Kiptinness, Adan) and Penda Health affiliation; but [156] is a quality-improvement study (15 clinics, 39,849 visits, physician-rated errors, tool "AI Consult") while [182] is a cluster RCT (16 facilities, 9,691 patients, enrolled 22 Apr-16 Jul 2025, 14-day treatment failure). Whether [182] used AI Consult and whether clinics or periods overlap is NOT stated in either abstract. | arXiv 2507.16947 abstract; PubMed 42362867 (29 Nov 2026) | PARTIALLY VERIFIED | Tool identity and site/period overlap unresolved without full texts. |
| [178] | Limitations | Stage 2: an IEEE 2026 conference paper with the same title appears in IEEE Xplore (IE1 #52); relation to the journal record not checked. | IEEE Xplore listing | UNVERIFIED | Check whether conference and journal versions differ. |
| [81] | Limitations | Stage 2: a Findings (ACL venue) version of MedScore was listed by Google Scholar (GS4 #41); not opened. | Google Scholar listing | UNVERIFIED | Verify venue and version. |
| [82] | Limitations | Stage 2: a published version titled "Verifying facts in patient care documents generated by large language models..." (Chung et al.) was listed by Google Scholar (GS4 #6); not opened. | Google Scholar listing | UNVERIFIED | Verify venue and whether results differ. |
| [138] | Version Used | Official SFDA guidance page confirmed (29 Nov 2026): listing date 2023-01-03, page last updated 01/07/2024, official PDF https://sfda.gov.sa/sites/default/files/2023-01/MDS-G010ML.pdf. | sfda.gov.sa guide page | VERIFIED (official listing) | PDF text not re-read in Stage 2. |
| [143] | DOI / Stable URL | Stage 2 search for an SDAIA-hosted copy found none; only a university copy (iauelearning.iau.edu.sa) and law-firm summaries (WG1-3). | Public web search 29 Nov 2026 | UNVERIFIED (official URL) | D8 remains open. |
| [145] | Limitations | Stage 2: launch reported by Arab News / Riyadh Daily (citing SPA), trade.gov and law firms; no SDAIA-hosted PDF found. | Public web search 29 Nov 2026 | SECONDARY ONLY | Official text still needed. |

## 5. Candidate pool (screened in, not verified, no ID)

There are 143 shortlisted records with no ID yet; they are listed in workbook 12, sheet "Stage 2 candidate pool". Those that matter most for the gaps:
- **G10prime prior art:**
  - Lin et al. "Evidence-graded decision authorization" (medRxiv)
  - CliCARE (WS2 #11)
  - GC-DPG (WS2 #39)
  - TRAG (WS3 #40)
  - MAGDA (WS1 #91)
  - Ucdal & Ekingen neuro-symbolic system vs physicians (BMC Med Inform Decis Mak; GS2 #25, WS1 #40)
  - Safranek HEART score (PM2 #22)
  - CORE-Acu (GS2 #33)
  - Provably safe action spaces (IE1 #53)
- **G7:**
  - MAP (PM1 #42)
  - Almasoud rare-disease MAS architectures (GS1 #8)
  - Feng diagnostic teams (GS1 #49)
  - "Structure matters" (AX1 #34)
  - ACM BCB 25 safety evaluation (AC2 #27)
- **G11 / G12:**
  - Artemenko "agreement does not track truth" (GS4 #1)
  - Zhou single-reference benchmarks (GS2 #20)
  - "Clinical warrant" (WS3 #7)
  - multi-agent audit (AX1 #21)
  - contamination percolation (IE1 #99)
- **G6a / G6b:**
  - Vladika atomic fact checking (PM5 #99)
  - MedCite (GS4 #23)
  - MedRAGChecker (GS4 #19)
  - Zhou automated fact-checking assessment (GS4 #5)
- **Reviews worth tracing (not for numbers):**
  - Silveira SR, Appl Soft Comput 2025 (GS2 #15)
  - Gorenshtein neuro-symbolic SR (GS2 #45)
