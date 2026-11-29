# 06 Comparative Analysis

**Chapter 2 research foundation, version 2.** Prepared 27 November 2026. This file supports the eventual section 2.2 ("Compare existing research based on methods, datasets, evaluation metrics and reported results", Seminar.pdf). It is organised by research theme, not paper by paper. It is not a Chapter 2 draft.

**Conventions.**
- IDs are those of `04_Evidence_Matrix.xlsx`. **(pre)** marks a preprint; **(sec)** a secondary-only source, whose numbers are not used.
- Every number is given with the version it was verified in, where that matters (see `03_Verified_Source_Inventory.md`, §E).
- Statements are tagged **[E]** empirical, **[G]** guidance, **[M]** methodological recommendation from the literature, **[I]** this file's interpretation.
- **Numbers in different rows of a table are not comparable unless the task, dataset and metric are the same.** §11 gives the outcome taxonomy that governs comparisons.

---

## 1. Classical CDSS (knowledge-based and ML-based)

| Study | Status | Method / design | Data | Baseline | Metric | Main verified finding | Limitations / safety | Relevance |
|---|---|---|---|---|---|---|---|---|
| Kawamoto [1] | Journal (SR) | Systematic review with feature analysis | 70 studies | Usual care | % of trials improving practice | Improvement in 68% of trials; 30/32 (94%) systems with all four success features improved practice (abstract) | Process outcomes; pre-2005 systems | Design lessons: automatic, actionable, at the point of decision |
| Garg [147] | Journal (SR) | SR of 100 controlled trials | 97 trials on practitioner performance | Usual care | % of trials improving | Performance improved in 64% (62/97); patient outcomes in 13% (7/52); developer-run trials 74% vs 28% otherwise | Heterogeneous systems | Developer-evaluation bias → independent, matched evaluation (P4) |
| Kwan [148] | Journal (MA) | Meta-analysis of embedded CDSS | 108 studies / 122 trials (abstract; Results say 115 / 129) | Usual care | Absolute improvement in desired care | +5.8 pp (95% CI 4.0–7.6), I² = 76%; clinical targets median +0.3% | High heterogeneity; count inconsistency in the source | Process gains are small and variable |
| van der Sijs [2] | Journal (review) | Review of 17 papers | Drug-safety alerts | — | Override rate | 49–96% of alerts overridden (abstract) | Heterogeneous definitions | Alert fatigue → specificity of ESCALATE_NOW |
| Alsaidan [123] | Journal | Retrospective log analysis, two Saudi hospitals | 4,446,730 alerts from 5,114,310 orders | — | Override rate | 95.2% overridden; 37.7% of overrides with no reason | One medical city; no outcomes | Local evidence of alert fatigue |
| Wong [3] | Journal (cohort) | External validation of a proprietary sepsis model | 38,455 hospitalizations | Vendor-reported AUC | AUC, sensitivity, PPV | AUC 0.63 vs vendor 0.76–0.83; missed 67% of sepsis cases | Single site | Internal metrics overstate real performance |
| Goddard [4]; Lyell & Coiera [5] | Journal (SR) | Automation-bias reviews | — | — | — | [4]: automation bias consistent, with known mediators (abstract); [5]: **not read** | [5] must be read before use | Human-in-the-loop risk |

**Synthesis [E/I].** Controlled-trial evidence shows modest, heterogeneous process gains and rare outcome gains. Two failure modes recur: over-firing (overrides of 49–96%, and 95.2% locally) and evaluations that overstate benefit (developer-run trials; vendor metrics). Both translate directly into requirements for the project: few, specific outputs; independent, matched evaluation; and reporting unnecessary escalation as a cost.

## 2. LLM-based clinical reasoning (single model, static or note-based)

| Study | Status | Method | Task / data | Models | Baseline | Metric | Main verified finding | Limitations | Relevance |
|---|---|---|---|---|---|---|---|---|---|
| Singhal [150] | Journal | Instruction-prompt-tuned Flan-PaLM / Med-PaLM | MultiMedQA; 140 long-form questions | Flan-PaLM, Med-PaLM | Clinicians | Accuracy; human ratings | MedQA 67.6%; 18.7% of long-form answers incorrect or inappropriate vs 1.4% for clinicians | Exam-style | Knowledge ceiling ≠ decision quality |
| Nori, Medprompt [152] | **(pre)** | Dynamic few-shot + self-generated CoT + choice-shuffle ensemble | MedQA | GPT-4 | Med-PaLM 2 | Accuracy | 90.2% vs 86.5%; ensemble of 5–11 calls; choice-shuffle +2.2% | Contamination not excluded | Strong single-agent baseline; uses multiple calls |
| Savage [153] | Journal | Diagnostic-reasoning prompt styles | 518 free-response MedQA items; NEJM cases | GPT-3.5, GPT-4 | Plain CoT | Accuracy | No prompt style beat CoT significantly for GPT-4 (76% CoT) | Single dataset | Prompt style matters little |
| Hager [6] | Journal | Autonomous workup with tools | 2,400 real MIMIC-IV cases | Llama-2-era 70B models | Physicians | Accuracy; guideline adherence | Worse than physicians; non-adherent to guidelines; order effect up to 18 points | Older open models only | Anchor for P1 and RQ3 |
| Williams [115] | Journal | Zero-shot and CoT on real notes | 1,000 UCSF ED visits (unbalanced sample) | GPT-3.5, GPT-4-turbo | Resident | Accuracy, sensitivity, specificity | GPT-4-turbo 8% below resident on average; "overly cautious" | One resident; actual decisions as truth | Over-escalation (RQ1) |
| Tu, AMIE [154] | Journal | Fine-tuned model with self-play | 159 OSCE scenarios with patient actors | AMIE | PCPs | Specialist and actor ratings | Superior on 30/32 and 25/26 axes (journal; arXiv v1 differs) | Text-chat simulation | Strong single-model counter-example |
| McDuff [155] | Journal | LLM differential diagnosis | 302 NEJM CPC cases | AMIE | Unassisted and assisted clinicians | Top-10 accuracy | 59.1% alone vs 33.6% unassisted; 51.7% assisted | Curated cases | Human + AI < AI alone |
| Korom [156] | **(pre)** | Error-flagging copilot | 39,849 real visits, Kenya | Not stated in record | Clinicians without the tool | Physician-rated errors | 16% / 13% relative reductions in diagnostic / treatment errors | Unrandomised; industry authors | Only real-world deployment found |

**Synthesis [E/I].** Single models are strong on curated, complete cases and weaker on real notes, information gathering and action. The strongest single-model baselines use retrieval-selected demonstrations, CoT and sampling ensembles [152], which involve several calls — directly relevant to compute matching (§12).

## 3. Interactive and agentic clinical reasoning

| Study | Status | Architecture | Task / data | Models | Baseline | Metric | Main verified finding | Limitations / safety | Relevance |
|---|---|---|---|---|---|---|---|---|---|
| CRAFT-MD [8] | Journal | Patient-AI and grader-AI agents | 2,000 vignettes × 5 runs | GPT-4 and others | Vignette format | Accuracy; history completeness | GPT-4 0.820 → 0.627 (MCQ), 0.486 → 0.264 (free response); complete history in 71.11% | Simulated patients | Information-gathering drop (P1) |
| MediQ [12] | Conference | Patient and expert systems; abstention module | iMedQA (1,273 test), iCRAFT-MD (140) | GPT-4, Llama-3 and others | Initial, BASIC and Full settings | Accuracy | Naive asking −11.3% relative (average); best abstention +22.3% vs BASIC; closes 51.2% of the gap to Full | Simulated patient | Closest analogue to NEED_MORE_INFO |
| AgentClinic [9] | Journal (numbers mixed) | Patient, measurement and moderator agents; tools | MedQA, NEJM, MIMIC-IV variants | Multiple | Static MedQA | Accuracy | Drops "to below a tenth"; Llama-3 +92% relative with a notebook tool | Patient-agent choice affects scores | Simulation dependence |
| MedAgentBench [10] | Journal (numbers arXiv v2) | Single function-calling agent; FHIR server | 300 tasks, 100 patient profiles | 12 LLMs | — | Task success (pass@1) | Best 69.67%; action tasks 54%; mostly format or API errors | Single institution; no repeat-run reliability | Agentic baseline; interface errors |
| AI Hospital [64] | Conference | Doctor, patient and examiner agents | Multi-turn simulator | GPT-4 and others | Non-interactive | Diagnostic quality | "Significant performance gaps" in multi-turn settings | Abstract only | P1 |
| MAI-DxO [54] | **(pre)** | Orchestrator simulating a physician panel; gatekeeper reveals findings | 304 sequential NEJM CPC cases | o3 | Generalist physicians; o3 without orchestration | Accuracy, cost | 80% (85.5% maximum configuration); cost 70% below unorchestrated o3 | Not compute-matched; abstract only | Same-model orchestration comparison |
| Bean [119] | Journal (RCT) | Lay users with LLMs | 1,298 adults, 10 scenarios | GPT-4o, Llama 3, Command R+ | Control group | Condition and disposition accuracy | LLM alone: conditions 94.9%, disposition 56.3%; with users < 34.5% and < 44.2% | Lay users, not clinicians | Human–AI interaction degrades performance |

**Synthesis [E/I].** Making the model gather information or act lowers measured performance across independent groups and formats. Simulated-patient evaluations depend on the simulator [9], and simulated users overestimate real users [119]. The project's offline vignettes share this limitation.

## 4. RAG-based clinical decision support

| Study | Status | Architecture | Task / data | Models | Baseline | Metric | Main verified finding | Limitations | Relevance |
|---|---|---|---|---|---|---|---|---|---|
| MedRAG / MIRAGE [16] | Conference | Corpora × retrievers × LLMs | 7,663 MCQs from 5 datasets (abstract) | 6+ LLMs | CoT without retrieval | Accuracy | Up to +18% over CoT; combining corpora and retrievers best; "lost in the middle" | MCQ only; numbers to re-read | RAG design choices; accuracy ≠ support |
| Almanac [69] | Journal per index; numbers **(pre)** | Curated-domain retrieval; similarity threshold triggers "insufficient information" | 130 ClinicalQA questions | text-davinci-003 | ChatGPT | Physician ratings | Factuality +18% absolute; adversarial safety 95% vs 0%; physicians still preferred ChatGPT 57% of the time | Small; preprint numbers | Early threshold-based abstention |
| Clinfo.ai [70] | Conference | LLM query generation, relevance filter, summarisation | 146 of PubMedRS-200 | GPT-3.5/4 | No-retrieval LLMs, Elicit | Automated metrics only | No-retrieval GPT-3.5 beat most variants on UniEval; retrieval precision 0.162–0.224 | No human evaluation | Retrieval quality is low |
| Kresevic [71] | Journal | In-context guideline with stepwise reformatting | 20 questions × 5 runs, one guideline | GPT-4 Turbo | Baseline prompt | Expert-graded accuracy | 43% → 99%; image tables extracted at 16% | One guideline, one model | Guideline formatting matters for packs |
| KG-RAG [72] | Journal | Knowledge-graph RAG | 1,020 portal messages (41 emergencies) | GPT-4o | Prompt-only; naive RAG | F1 | 0.39 → 0.59 → 0.88 | n = 41 emergencies | Retrieval structure matters |
| ClashEval [77] | Conference | Perturbed retrieved documents | 1,294 questions (249 drug dosages) | 6 LLMs | Prior vs context | Context adoption | GPT-4o adopted wrong context 60.8% when its prior was right | Over-represents errors | Verifier must check against a trusted corpus |
| ConflictMedQA [79] | **(pre)** | Current vs outdated guideline pairs | 4,290 QA items | 7 models | — | Rejection of outdated advice | 27.8–39.5% rejection for large models | Synthetic | Versioned packs |
| Amugongo [74] | Journal (SR) | — | 70 studies | — | — | — | Evaluation not standardised; safety rarely assessed | — | P4 context |

**Synthesis [E/I].** RAG raises accuracy in a configuration-dependent way. Its gains are measured as accuracy, not support, and retrieved evidence is sometimes misused. A fair single-agent baseline must therefore share the project's retrieval stack; a naive-RAG baseline would flatter any pipeline (§12).

## 5. Evidence verification and attribution

| Method / study | Status | Approach | Data | Agreement with humans | Main verified finding | Limitations | Relevance |
|---|---|---|---|---|---|---|---|
| SourceCheckup [17] | Journal; key numbers **(pre)** | LLM judge of statement–source pairs | Journal: 800 questions, ~58,000 pairs, 7 LLMs | Preprint: 88.0% vs inter-doctor 85.2% (284 pairs); no κ | Journal: 50–90% of responses not fully supported | Measures support, not correctness | Template for RQ2 |
| VeriFact [82] | **(pre)** | Atomic claims verified against the EHR | 100 MIMIC-III patients; 13,290 propositions | 88.8–92.7% vs clinician 84.7–88.5% (LLM-written text) | Not Supported vs Not Addressed confused; omissions undetectable | Annotators were authors | Closest clinical verifier validation |
| MedScore [81] | Conference | Condition-aware decomposition + verification | AskDocsAI answers | κ 0.73 between annotators | Same answers 31.96% vs 84.32% factual depending on the verifier LLM (arXiv v2) | Omissions not measured | Fix and report the verifier configuration |
| FActScore [80] | Conference | Atomic-fact precision | Biographies | Estimator error < 2% (aggregate) | ChatGPT 58% on biographies | General domain | Method origin |
| ALCE [44] | Conference | NLI-based citation recall and precision | ELI5, others | κ 0.698 (recall), 0.525 (precision) | Best models lack full support ~50% of the time | General domain | Citation-precision definition |
| AttributionBench [84] | Conference (numbers arXiv v1) | Attribution classification | 7 datasets | Best fine-tuned macro-F1 78.5 (ID), 84.2 (OOD) | 66% of errors: fine-grained details | Not medical | Numbers and thresholds are the weak spot |
| AlignScore [93]; MiniCheck [85]; RAGTruth [94] | Conference | Small trained checkers; hallucination corpus | 22 datasets; LLM-AggreFact; ~18,000 responses | Reported to match GPT-4-based judges (abstracts) | — | Abstract-level; detector numbers not extracted (V2 figures unverified) | Cheap verifier options for cost matching |
| SciFact [86]; HealthVer [87] | Conference | Claim–evidence NLI datasets | 1.4K and 14,330 pairs | — | Domain-specific training helps | Abstract-level | Possible verifier training data |
| Self-correction [88]; survey [89]; CoVe [90] | Conference / journal | Intrinsic vs external-feedback correction | GSM8K, CSQA, HotpotQA | — | Intrinsic self-correction harms (CSQA 75.8 → 41.8); works with reliable external feedback | General domain | Supports external, source-based verification |

**Synthesis [E/I].** Medical LLM judges reach roughly inter-clinician agreement on small sets, but none reports κ or minority-class recall on guideline claims, and scores swing with the verifier and corpus. Verification evidence supports external, source-based checking; it does not show that verify-and-revise reduces unsupported claims in CDS (G11).

## 6. Uncertainty estimation and abstention

| Study | Status | Method | Data | Metric | Main verified finding | Limitations | Relevance |
|---|---|---|---|---|---|---|---|
| Savage [28] | Journal | Verbalized confidence vs token probability vs sample consistency | 3 datasets (diagnosis and treatment) | ROC AUC; calibration | SC AUC 0.68–0.79 (poorly calibrated) or 0.66–0.74 (well calibrated); verbalized confidence overestimates | ECE figure-only | Do not gate on self-report |
| Omar [27] | Journal | Confidence elicitation | 12 LLMs, 1,965 MCQs | Confidence gap; correlation | 0.6–5.4% gap; r = −0.40 across models | MCQ | Overconfidence |
| Griot, MetaMedQA [26] | Journal (abstract) | Missing-answer and unknown items | 1,373 items (dataset card) | Missing-answer and unknown recall | Confident answers when the correct option was missing | Per-model numbers not read | ABSTAIN motivation |
| MedAbstain [29] | Conference (numbers **pre**) | Conformal prediction + perturbation + abstain option | MedQA, AMBOSS | Abstention precision and recall | 71.43% precision, 13.16% recall (AP subset, arXiv v2) | MCQ only | Two-sided abstention metric |
| MedQAbstain [31] | Conference | Hidden question, abstain option | MedQA-derived | Abstention rate | Models "(almost) never abstain" | Abstract only | ABSTAIN motivation |
| Med-PaLM deferral [150] | Journal | Self-consistency deferral | MedQA | Accuracy at deferral | 82.5% at 45% deferral (preliminary) | MCQ | Accuracy-at-coverage precedent |
| Geifman & El-Yaniv [45] | Conference | Selective classification | ImageNet | Risk–coverage | Formal coverage and selective-risk definitions | Not clinical | Metric definitions |
| CoDoC [95] | Journal (abstract) | Learned deferral to clinicians | Breast screening; TB triage | False positives at fixed false-negative rate | 25% fewer false positives at equal FN rate; 66% less workload | Imaging, not LLM | "Fixed unsafe-error rate" comparison |

**Synthesis [E/I].** Self-reported confidence is unreliable; sample consistency is better but moderate; explicit abstention options help more than scale; under-abstention dominates in MCQ. Over-abstention is rarely measured, and no verified CDS study reports risk–coverage for a closed-option task.

## 7. Clinical escalation and human oversight

| Study | Status | Setting | Data | Comparison | Metric | Main verified finding | Error direction | Relevance |
|---|---|---|---|---|---|---|---|---|
| Williams [115] | Journal | Clinician-facing, real notes | UCSF ED | Resident | Sensitivity, specificity | GPT-3.5 admission sensitivity 1.00, specificity 0.07 | **Over** | Unnecessary escalation is a harm |
| Masanneck [116] | Journal | ED vignettes, Manchester Triage System | 124 vignettes | Professional raters; untrained doctors | Quadratic-weighted κ | GPT-4 κ 0.67; Red assigned 12.5–37.1% vs 4% consensus | **Over** (LLMs); under (untrained doctors) | Both directions |
| Bean [119] | Journal (RCT) | Lay users | 1,298 adults | Control | Disposition accuracy | < 44.2% with LLMs; no advantage over control | Under / mixed | Human–AI gap |
| Ramaswamy [117] | Journal **(sec)** | Consumer product | 960 interactions (press release) | Physician urgency | Under-triage | "More than half" of emergencies under-triaged (no figures citable) | **Under** | Context only |
| Fraile Navarro [118] | **(pre)** | Partial replication | 17 scenarios | Free text vs forced choice | Accuracy | 70.1% vs 63.6% | Format-dependent | Closed formats can hurt (RQ3) |
| Benning [43] | **(pre)** | Real-world ED triage | 16,107 encounters | Nurse ESI | κ_qw, ECE, rerun variation | κ_qw 0.18–0.75; ECE 0.099–0.355; 23% rerun variation | Both | Escalation and reproducibility |
| Goh [11]; Goh [121] | Journal (RCTs) | Physicians ± GPT-4 | 50 / 92 physicians | Conventional resources; LLM alone | Rubric scores | Diagnosis: no gain (P = .60); management: +6.5 points, but no better than the LLM alone | — | Physician-in-loop is not a safeguard by itself |
| Qazi [122] | **(pre)** RCT | Erroneous LLM suggestions | 44 AI-trained physicians | Correct suggestions | Reasoning score | −14.0 points (95% CI −18.9 to −9.1) | — | Errors propagate |
| TAO [56] | **(pre)** | Tiered escalation with human handoff | Safety benchmarks; 20 clinician cases | Unaided doctors | Accuracy; ICC | TAO alone 40% vs doctors 51.8%; 60% with doctor feedback; safety-confidence ICC −0.101 | — | Human-rated safety is noisy |

**Guidance [G], kept separate.**
- FDA [139]: HCPs must be able to independently review the basis; time-critical tasks fail Criterion 4; automation bias defined.
- SFDA [138]: human oversight as an operational risk control; evaluate trust and automation bias; intended use determines device status.
- WHO [140], [141]: human autonomy; independent auditing.
- These describe expectations; they are not evidence that any design works, and the prototype is not claimed to comply.

## 8. Multi-agent clinical systems

| System | Status | Architecture / control | Task / data | Baseline tier* | Compute reported? | Main verified finding | Limitations / safety | Relevance |
|---|---|---|---|---|---|---|---|---|
| MedAgents [39] | Conference (numbers arXiv v4) | Role-play discussion, decentralised | 9 QA datasets | (b) | ~$1.41 per 100 questions | GPT-4 average 86.7 vs 85.4 for few-shot CoT+SC; discussion adds 2 points in its own ablation | QA only | Near-tie with single-agent sampling |
| MDAgents [18] | Conference | LLM-routed solo / team / integrated care; moderator; MedRAG | 10 benchmarks | (c) | 9.3 calls at N = 3; latency 14.7–226 s | Best on 7/10, up to 4.2%; CoT-SC 83.9 beat every group baseline on MedQA | RAG and moderator only in the group arm | Unmatched baseline |
| Ke [51] | Journal | AutoGen with devil's advocate | 16 cases, 80 runs | (a) | No | 76% final accuracy (framework 4-C) vs 0% initial; 3 doctors 48% | 16 cases; possible contamination | Critic role |
| MAC [52] / preprint [53] | Journal / **(pre)** | Doctor agents + supervisor | 302 rare-disease cases (journal); 150 (preprint) | (b) | "More output tokens" | Beat CoT, Self-Refine and SC baselines (abstract) | Versions differ | Unmatched tokens |
| DeepRare [59] | Journal | Multi-agent system with 40+ tools | 9 datasets, 2,919 diseases | (d) | — | Recall@1 57.18%; expert agreement with 95.4% of reasoning chains | Authors missing in record | Traceability ≠ verified support |
| TAO [56] | **(pre)** | Hierarchical tiers; router; escalation | Safety benchmarks + 20 cases | (c), (d) | USD per method | Absorbs 16.9–24.3% of agent errors | Headline conflicts with its own table | Escalation flags, not scored statuses |
| ConfAgents [66] | **(pre)** | Conformal gate → multi-agent retrieval | MedQA | (c) | Tokens and latency | 80.21% at 9.11 s (Table 6 says 77.00%) | Internal inconsistency | Uncertainty-gated escalation |
| Kim MLHC [57] | Conference | Specialised-role MDT | Real cancer MDT data | Single agent | — | Multi-agent "better approximates" consensus | No numbers in abstract | Pro-multi-agent, real data |
| ColaCare [60] | Venue unverified | MetaAgent + DoctorAgents + EHR models | 3 EHR datasets | Not stated | — | — | Abstract only | Context |

\* Baseline tiers (clinical-MAS stream): (a) the model's own single pass; (b) prompting baselines (CoT, CoT-SC, few-shot, Self-Refine); (c) prompting plus other multi-agent frameworks; (d) humans or conventional systems. **No clinical system was compared with a single agent given the same tools, retrieval and token budget.**

**Safety mechanisms [E].** Critic roles were evaluated only through diagnostic accuracy [51]; escalation tiers through benchmark safety metrics and a 20-case clinician study [56]; uncertainty gating through accuracy and efficiency, not escalation calibration [66]; traceability through expert agreement [59]. No clinical multi-agent system scores NEED_MORE_INFO or ABSTAIN as outputs, and none measures unsupported-claim rates with and without a verifier.

## 9. Single-agent versus multi-agent architectures

| Study | Status | Domain | What was matched | Comparison | Main verified finding | Relevance |
|---|---|---|---|---|---|---|
| Huang [88] | Conference | General (GSM8K) | **Number of responses** | Debate vs self-consistency | 83.2 vs 85.3 (6 responses); 83.0 vs 88.2 (9) | The decisive baseline is sampling |
| Choi [169] | Conference | General + MMLU Professional Medicine | Agents and rounds | Debate vs majority vote | Majority vote ≥ debate; more rounds lower accuracy | Debate gains are mostly voting |
| Smit [163] | Conference | Medical QA + general | Reported costs | Debate protocols vs Medprompt and SC | Debate does not reliably beat SC or ensembling; strong hyperparameter sensitivity | Equal tuning effort |
| Wang [162] | Conference | General | Prompts and demonstrations | Single agent vs discussion | With demonstrations, the single agent has the highest average | Prompt quality confound |
| Li [166] | Journal (TMLR) | General | — | Sampling-and-voting ensemble size | Accuracy scales with samples; tokens scale proportionally | Extra compute alone helps |
| Chen [168] | Conference | General | Number of calls | Vote / Filter-Vote | Performance can rise and then fall with more calls | Sweep budgets |
| Tran & Kiela [22] | **(pre)** | General multi-hop | **Thinking tokens** | Single vs multi | Single agents match or beat; API budget artifacts inflate multi-agent gains | Token matching |
| Bertalanič [24] | **(pre)** | General | Agents and rounds (not tokens: debate used 2.1–3.4×) | Debate vs isolated self-correction | Debate never beat self-correction | Token mismatch persists even when calls match |
| Dylan [25] | **(pre)** | ALFWorld (n = 134) | **LLM calls** | Planner–executor–critic vs single agent | +0.015 (p = 0.80); the team still used 1.8× evaluation calls | Iso-call template |
| Kim [173] | **(pre)** | 6 agentic benchmarks | Prompts, tools, budgets (as stated) | 5 architectures | +80.8% (decomposable) to −70% (sequential); negative returns above ~45% single-agent accuracy | Task structure moderates |
| MedAgentBoard [19] | Conference | Medical, 4 task types | Backbone (some tasks only) | Multi-agent vs single LLM vs conventional | Multi-agent "does not consistently outperform advanced single LLMs" | Medical P4 anchor |
| MedChain [20] | Conference (Table 1 arXiv v2) | Clinical workflow | Backbone (InternVL2-8B) | CoT, SC, RAG, AutoGen, MDAgents | AutoGen 0.4084 < CoT 0.4189; RAG 0.4704 > MDAgent+RAG 0.4190 | Retrieval explains part of the gain |
| Optimization Paradox [65] | **(pre)** | Real MIMIC-CDM | — | 8 single vs 26 multi-agent systems | No significant diagnostic advantage (52.9% win rate); multi-agent wins on process metrics | Process vs outcome |
| MedAgentsBench [55]; TAGS [179] | **(pre)**; Conference | Medical HARD subsets | — | Agent frameworks vs CoT-SC, RAG, reasoning models | Frameworks below CoT-SC or plain RAG | Strong simple baselines |
| MediHive [178] | Status UNVERIFIED | Medical MCQ | Backbone | Multi-agent vs few-shot CoT + SC | +7.3 points average; compute not reported | Pro-multi-agent, unmatched |
| Yuan [177] | **(pre)** | Rare disease | — | Mixed- vs single-vendor teams | Mixed-vendor teams beat the best single LLM; single-vendor teams sometimes lost | Heterogeneity helps |
| MedDEx [99] | **(pre)** | Guideline execution | Calls reported | Single LLM vs MedAgents/MDAgents | MedAgents 56.09 and MDAgents 50.29 below single LLM 66.65; 20.7 vs 2.0 calls | Multi-agent loses at 10× calls |

## 10. Hybrid deterministic–LLM and neuro-symbolic systems

The full prior-art table is in `05_Research_Gaps_Reassessment.md`, G10.1. The comparative pattern **[E]**:

| Dimension | What the hybrid literature shows | Sources |
|---|---|---|
| Architecture | LLM extracts → deterministic code computes, traverses, checks or overrides | [96]–[100], [104], [106], [107], [109], [110] |
| Where gains are large | Tasks with an existing computable artefact (calculator, decision rule, guideline tree) | [96], [97], [98], [99], [104] |
| Where gains shrink | Real notes; realistic multiple-choice benchmarks | [98] (CDR-Bench), [99] (MedGUIDE) |
| Rules alone | Can beat LLM-centred pipelines on rule-defined tasks | [106] (0.800 vs 0.460), [99] (79.9% vs 59.5%) |
| Safety effect | Violations removed, accuracy not fixed | [106] (C-LVR 17.3% → 0.0%; accuracy 0.460 → 0.529) |
| Weak link | Extraction; defaulting missing values to "negative" | [98], [103], [109] |
| Validation | Often circular (labels from the same rules) | [110], [109], [106], [108] |
| Statuses | No hybrid system scores NEED_MORE_INFO, ESCALATE or ABSTAIN as outputs | [107] (unevaluated branch), [106] (simulated referral) |
| Baselines | Weak pure-LLM baselines; one rules-only arm; one study reports calls; none matches tools, retrieval and compute | [106], [99] |

---

## 11. Outcome taxonomy (governs every comparison)

| Outcome | Definition used here | Typical metrics in the literature | Example sources | Comparability warning | Project mapping |
|---|---|---|---|---|---|
| **Diagnostic accuracy** | Correct diagnosis (or top-k) against a reference | Accuracy, top-k, Recall@k | [6], [8], [12], [155], [59] | Depends on option count (MCQ vs free response), case source and difficulty filtering. CRAFT-MD's 0.627 and MedAgentBench's 69.67% measure different things. | Secondary (option choice within RQ1) |
| **Clinical decision quality** | Appropriateness of a management or disposition decision | Agreement with guideline or actual decision; rubric score; task success; harm rate | [115], [121], [10], [42], [13] | Reference standards differ (actual practice, guideline, rubric) | RQ1 option and status accuracy; unsafe RECOMMEND |
| **Evidence faithfulness** | Whether cited sources support the claims made | Statement- and response-level support; citation recall and precision; factual precision | [17], [44], [80], [81], [82] | Depends on the decomposer, verifier and corpus [81]; journal and preprint versions differ [17] | RQ2 unsupported-claim rate |
| **Verifier accuracy** | Agreement of an automated verifier with human labels | Raw agreement, macro-F1, κ, per-class precision and recall | [17], [82], [84], [44] | Raw agreement hides minority-class failure; no medical κ reported | RQ2 verifier precision, recall, κ |
| **Appropriate abstention / information request** | Abstaining or asking when, and only when, warranted | Abstention precision and recall; accuracy at coverage; risk–coverage; question count | [29], [12], [150], [45] | MCQ abstention ≠ clinical NEED_MORE_INFO | RQ1 NEED_MORE_INFO and ABSTAIN, both directions |
| **Escalation performance** | Escalating urgent cases and not escalating non-urgent ones | Sensitivity and specificity for urgent cases; under- and over-triage; weighted κ | [115], [116], [43], [119] | Direction depends on setting and format; no standard under-triage formula found | RQ1 missed vs unnecessary ESCALATE_NOW |
| **Robustness** | Output stability under meaning-preserving perturbation or repeated runs | Accuracy change; flip rate; treatment-shift rate; rerun agreement | [6], [158], [46], [43], [160] | Perturbation families differ; status-level flips unmeasured | RQ3 status-flip and ranking agreement |
| **Calibration** | Agreement of stated or estimated confidence with correctness | ECE, Brier, ROC AUC of confidence | [28], [27], [35], [43], [136] | Not applicable to categorical statuses (Chapter 1 §1.5.5) | Not evaluated; context for G3 |
| **Computational efficiency** | Resources per case | LLM calls, input and output tokens, latency, dollar cost; Pareto frontiers | [175], [176], [99], [18], [14] | Prices and hardware change; report raw tokens and calls, not only cost | RQ4 cost, latency, tokens |

**Rule [M/I].** A number may be compared with another only when outcome, task, dataset (and split), metric definition and version are all the same. Across rows, report directions and conditions, not differences between numbers.

## 12. Fair single- vs multi-agent comparison: requirements

### 12.1 What must be controlled, and why

| Factor | Why it matters (evidence) | How to control in the project | What to report |
|---|---|---|---|
| **Underlying model** | Mixing models is itself a treatment; heterogeneity alone can produce gains [162], [177], [170] | Same model and snapshot for every arm (Chapter 1 A4) | Model ID, version, date |
| **Prompting strategy** | Strong prompts and demonstrations erase multi-agent gains [162]; equal effort is needed for initial and corrected responses [88]; results are hyperparameter-sensitive [163] | Equal prompt-engineering effort and budget per arm; same demonstrations | Prompt texts; tuning log |
| **Available tools** | Tool access drives large gains [9], [96], [97]; tool coordination has costs [173] | Same calculators and rules for every tool-using arm (SO4) | Tool list per arm |
| **Retrieval sources** | Plain RAG beats multi-agent frameworks in some medical comparisons [179], [20]; RAG design changes results [16], [71] | Same corpus, retriever and k | Corpus version, retriever, k |
| **Context and token budgets** | Equal thinking-token budgets reverse multi-agent advantages [22]; API budget controls can mislead [22] | Fix the maximum input and output tokens per case, or match totals | Tokens per case (mean, p90) |
| **Inference-time compute** | Sampling and voting scale accuracy [166], [167]; more calls can hurt [168]; more reasoning effort reduced accuracy in most HAL runs [176] | Include a self-consistency arm with N matched to the framework's calls or tokens; sweep several budgets | Accuracy–cost curve (Pareto) |
| **Number of model calls** | Equal calls do not mean equal tokens [24], [25] | Match tokens as the primary rule and calls as the secondary rule (team decision) | Calls per case |
| **Evaluation dataset** | Holdouts are often inadequate; benchmark subsets get changed [175] | One fixed, held-out test set unseen during prompt development | Split definitions |
| **Evaluation criteria** | Process metrics can favour multi-agent systems while outcome metrics do not [65] | Pre-specify primary outcomes (status accuracy, unsafe RECOMMEND, missed and unnecessary escalation) | Pre-registered metric list |
| **Statistics** | Single runs and no significance tests are common [178], [177] | Paired tests on the same cases (McNemar or paired bootstrap); several seeds; per-case flip analysis | CIs; fixed vs broken cases |
| **Rules-only reference** | Rules alone beat LLM pipelines on rule-defined tasks [106], [99] | Add a deterministic-only arm | Its accuracy and unsafe rate |

### 12.2 How unmatched compute distorts claims of multi-agent superiority

Worked examples from the literature **[E]**, with this file's reading **[I]**:

1. **Extra samples presented as collaboration.** At 9 responses, self-consistency reached 88.2 where debate reached 83.0 [88]. A study comparing debate (9 responses) with a single greedy call (76.7) would have reported a large "multi-agent" gain that sampling alone exceeds.
2. **Extra tools or retrieval in one arm only.** MDAgents added MedRAG and moderator review to its group arm, contributing an 11.8% relative gain inside its own ablation [18]. Against single-agent baselines without retrieval, part of the reported advantage is retrieval. MedChain shows single-agent RAG (0.4704) beating MDAgents+RAG (0.4190) [20].
3. **More tokens.** MAC outperformed its baselines "with higher performance and more output tokens" [52]; debate used 2.1–3.4× the tokens of self-correction even with agents and rounds matched [24].
4. **Equal calls are not equal compute.** An iso-call team still used 1.8× the evaluation calls [25]; calls differ in length (Chapter 1 §1.4.3).
5. **Ensembles hidden in "single-agent" baselines.** Medprompt uses 5–11 calls [152]. A multi-agent system compared only with single-call CoT is compared against a weaker baseline than the best single-agent practice.
6. **Non-monotonic budgets.** Because accuracy can fall as calls increase [168], [176], one matched N can favour either arm by chance. A budget sweep is required **[M]**.
7. **Cost reversals.** MedDEx needed 2.0 calls against 20.7 for MedAgents and scored higher [99]; simple agents sit on the cost–accuracy Pareto frontier [175].

**Implication [I].** A multi-agent advantage is defensible only if it survives a single-agent arm with the same model, prompts effort, tools, retrieval and a comparable (reported) token budget, including a sampling-and-voting arm, and only on pre-specified outcomes.

## 13. Datasets and benchmarks compared

| Dataset | Intended task | Origin | Size (verified only) | Access / licence | Real, synthetic or benchmark-derived | Main limitation | Suitability for this project |
|---|---|---|---|---|---|---|---|
| MIMIC-IV-Ext-CDM [7] | Autonomous diagnostic workup | MIMIC-IV ED | 2,400 patients (957 / 648 / 538 / 257) | PhysioNet credentialed; Licence 1.5.0; DUA; CITI training; local LLMs "strongly recommended" [36] | Real | Abdominal pathologies only; access burden | Optional real-data arm only, with local models; outside current scope (Chapter 1 §1.5.4) |
| MedQA [38] | MCQ exam QA | USMLE-style | 12,723 English | No licence stated (README); BigBio "unknown" | Benchmark | Contamination risk; always answerable | Seed items only with supervisor clearance |
| MedMCQA [47] | MCQ | Indian entrance exams | > 194k | Apache-2.0 (HF card) | Benchmark | Exam style | Licensed seed source |
| PubMedQA [48] | Yes/no/maybe research QA | PubMed abstracts | 1k expert-labelled | MIT (BigBio card) | Benchmark | "Maybe" = evidence uncertainty, not abstention | Limited |
| MedCalc-Bench [15] | Calculations | Open-Patients notes | 1,047 test; 55 calculators (arXiv v4) | CC BY-SA 4.0 with "non-commercial" wording (ambiguous) | Benchmark-derived | Label-validity audit reported (V2 lead) | Component test for calculators |
| HealthBench [13] | Rubric-graded conversations | Mostly synthetic | 5,000 conversations; 48,562 criteria | Code MIT; data licence UNVERIFIED | Synthetic | Model-graded | External check on emergency referral and context seeking |
| MedHELM [14] | Holistic aggregator | Mixed | 121 tasks; 37 evaluations (journal) | 14 public / 7 gated / 14 private (arXiv v2) | Mixed | Gated components | Reference for metric families |
| CRAFT-MD [8] | Conversational diagnosis | Vignettes → dialogue | 2,000 vignettes | Code on GitHub; licence not checked | Benchmark-derived | Simulated patients | Information-gathering design reference |
| AgentClinic [9] | Sequential, tool-using diagnosis | MedQA, NEJM, MIMIC-IV | MedQA variant n = 215 (preprint) | MIMIC variant under PhysioNet terms | Benchmark-derived | Simulator dependence | Limited |
| MediQ [12] | Ask vs answer | iMedQA, iCRAFT-MD | 1,273 test; 140 | Both source datasets CC-BY 4.0 | Benchmark-derived | Simulated patient | Closest NEED_MORE_INFO template |
| MedAgentBench [10] | EHR agent tasks | Stanford STARR, de-identified | 300 tasks; 100 patients | Not stated | Real-derived | Requires FHIR actions | Out of scope (no ordering or prescribing) |
| MedAgentBoard [19] | Multi- vs single-agent | 4 task types | — | Not verified | Benchmark | Not compute-matched | Methodological reference |
| MetaMedQA / MedAbstain / MedQAbstain [26], [29], [31] | Abstention | MedQA-derived (AMBOSS proprietary in [29]) | 1,373 (MetaMedQA) | MetaMedQA CC BY 4.0 (HF) | Benchmark-derived | MCQ abstention ≠ clinical NEED_MORE_INFO | Design reference for ABSTAIN variants |
| NOHARM [42] **(pre)** | Harm of management options | Consultation cases | 1,100 cases; 4,249 options; 12,747 annotations | Licence UNVERIFIED | Real-derived | Severity scale not read | Unsafe-recommendation metric analogue |
| SourceCheckup [17] | Statement–source support | Medical questions | Journal: 800 questions | Code on GitHub | Benchmark | Support ≠ correctness | Verifier-labelling template |
| VeriFact-BHC [82] **(pre)** | EHR claim verification | MIMIC-III | 100 patients; 13,290 propositions | MIMIC terms apply | Real | Author annotators | Verifier-labelling template |
| ED triage cohort [43] **(pre)** | Triage | German tertiary ED | 16,107 encounters | Not public | Real | Not available | Metric reference only |
| MedAraBench [132] **(pre)** | Arabic MCQ | Regional exams | 24,883 (inconsistent within the paper) | Not verified | Benchmark | MSA only; low expert κ | Outside scope (English-only) |

**Conclusion [E/I].** None of the datasets examined labels all five statuses (G5). The project's constructed, guideline-anchored vignette set (Chapter 1 §1.5.4) is necessary. Public items may seed it only where licences allow (clear: MedMCQA, PubMedQA; unclear: MedQA, MedCalc-Bench, HealthBench data).

## 14. What this comparison implies for the project (interpretation)

1. The project's distinctive comparisons should be on **safety-oriented outcomes** (unsafe RECOMMEND, missed and unnecessary ESCALATE_NOW, unnecessary ABSTAIN or NEED_MORE_INFO, unsupported-claim rate, status stability), where the literature is thinnest — not on diagnostic accuracy, where it is crowded and the multi-agent evidence is mixed.
2. Its baselines must include a **rules-only** arm, a **single agent with the same tools and retrieval**, and a **sampling-and-voting** single agent at a matched token budget.
3. Its labels must be **independent of the packs** and reported with **κ**.
4. A **null** result on RQ4 is the outcome the literature makes most likely, and it would still be informative.
