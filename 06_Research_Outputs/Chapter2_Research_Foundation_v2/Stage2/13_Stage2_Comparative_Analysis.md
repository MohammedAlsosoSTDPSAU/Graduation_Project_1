# 13 Stage 2 Comparative Analysis

This file compares the Stage 2 sources ([181]–[206]) with the core existing sources they bear on. It is a research foundation, not Chapter 2 prose.

**How to read the numbers:**
- Every number is taken from the source's own abstract or full-text page, as recorded in 11 and in workbook 12.
- Figures from different datasets, tasks or metrics sit side by side for orientation only. **They are not comparable across rows.**
- "Abstract" means only the abstract was read.

## 1. Single- versus multi-agent evidence (G7, RQ4)

| ID | Domain | Architecture compared | Same backbone? | Budget matched? | Main result | Direction for the multi-agent premise |
|---|---|---|---|---|---|---|
| [187] Wu 2026 (JAMIA) | Secondary headache red flags; 90 cases | Orchestrator + 7 guideline agents vs single LLM (2 prompting styles) | Yes (5 open models) | Not stated | MAS + guideline prompting had the highest F1 across models; larger gains in small models (abstract) | **Supports** (same backbone, not budget-matched) |
| [188] Altermatt 2025 | Spanish licensure MCQs; 1,062 Qs | MDAgents/MedAgents/voting vs CoT, few-shot, self-reflection | Yes (GPT-4o) | No; calls and time were recorded | MDAgents 89.97% vs CoT+few-shot 87.67% (abstract) | **Supports, but small** (about 2.3 pp at higher cost) |
| [205] Han & Choi 2025 | KTAS triage; Asclepius notes | 4-role CrewAI MAS vs single agent | Llama-3-70b | No | "Superior" per snippet; one specialist rater (abstract) | Supports, **weak design** |
| [181] Liu 2026 (npj DM) | AgentClinic, MedAgentsBench, HLE | OpenManus, Manus vs base LLMs | Not stated | No; >10× tokens, >2× latency | "Only modest accuracy gains" (abstract) | **Limits** |
| [198] Jang 2026 (preprint) | 3 clinical tasks | 3 MAS topologies vs single LLM, 4 models | Yes | Not stated | Higher task scores, but hallucination not lower as a rule: 4 decreases, 8 increases out of 12 resolvable comparisons (abstract) | **Limits** (accuracy ≠ faithfulness) |
| [199] Arslan 2026 (preprint) | Synthetic disaster triage | 9-agent pipeline with audit vs single agent | Yes (GPT-4o-mini) | Not stated | Biased outcomes 6.9% vs 6.1%, p = 0.498; 30.0% of biased outcomes not caught by the audit (abstract) | **Limits** |
| [19] MedAgentBoard (existing) | QA, VQA, EHR, workflow | MAS vs single LLM vs conventional methods | Only in some tasks | No | No consistent MAS advantage; helps workflow completeness | Limits |
| [65] Optimization Paradox (existing, preprint) | Clinical diagnosis | Several MAS designs | – | – | MAS generally beat single agents; best-of-breed components did not compose (matrix) | **Supports**, with a caveat |
| [200] Wunderlich 2026 (preprint) | MMLU-Pro, BBH (non-medical) | Debate, mixture-of-agents vs self-consistency | Yes | **Yes** (Pareto, equal compute) | At equal compute, debate +1.3 pp and MoA +2.7 pp over self-consistency (abstract) | **Supports, modestly**, under matched compute |
| [22] Tran & Kiela (existing, preprint) | Multi-hop QA (non-medical) | MAS vs single agent | Yes | **Yes** (thinking tokens) | Single agent matches or beats MAS | Limits |
| [25] (existing, preprint) | Non-medical | MAS vs single agent at equal inference cost | Yes | **Yes** | MAS structure does not beat a strong single agent | Limits |
| [201] Xu 2026 (preprint) | 7 non-medical benchmarks | Single agent simulating a workflow vs homogeneous/heterogeneous MAS | Yes | Efficiency compared | Single agent reaches homogeneous-MAS performance more cheaply (abstract) | Limits |
| [202] Chen 2026 (preprint; NeurIPS 2026 acceptance stated) | Debate theory | Competitive vs consensus debate | – | – | "Debate hacking"; premature consensus removes informative disagreement (abstract) | Limits (mechanism) |
| [206] Jin 2025–2026 (preprint) | Non-medical reasoning | MAS test-time scaling after fine-tuning on M500 | – | Not checked | MAS framed as relieving single-agent long-trace bottlenecks (abstract) | Supports |

**Reading across the table.**

1. Medical studies that show a multi-agent advantage ([187], [188], [205]) do not report equal token or compute budgets. Studies that do equalise compute are non-medical, and they disagree with one another:
   - [200] finds a modest advantage over self-consistency;
   - [22] and [25] find no advantage.
2. No medical study in these searches compares a multi-agent system with a single agent matched on tokens, tools and retrieval. This is "not found in the studies examined", not a proof of absence.
3. Two failure patterns recur:
   - accuracy gains without better rationales or bias outcomes ([198], [199]);
   - high cost for modest gains ([181]).

## 2. Hybrid deterministic–LLM prior art (G10′)

The ten columns follow the Stage 2 prompt (Workstream B). "–" means the information is not in what was read.

| ID | What is deterministic | Delegated to the LLM | Missing values | Uncertainty / multiple statuses | Escalation evaluated | Claims checked against sources | Independent labels | Rules-only baseline | Matched single-agent baseline |
|---|---|---|---|---|---|---|---|---|---|
| [184] Feldman 2025 | DXplain knowledge base (the comparator itself) | Differential diagnosis (comparator LLMs) | With/without lab data | – | – | – | Known case diagnosis; blinded physicians entered the data | **Yes** (it is the comparison) | – |
| [185] CPGPrompt 2026 | Guideline → decision tree | Navigating the tree for each case | – | Referral vs pathway classes | Referral decision (binary) | – | Synthetic vignettes from the guideline (**circularity risk**) | Not seen | Not seen |
| [186] AnemiaCare HD 2025 | Dosing rules and safeguards, encoded in the prompt | Producing the recommendation | Six fixed inputs required | Safety alerts | – | – | Two nephrologists rated adherence | No (loose prompt was the comparator) | No |
| [187] Wu 2026 | Seven red-flag domains taken from guidelines | Per-domain reasoning; orchestration | – | – | Red-flag detection | "Evidence-grounded reasoning" (abstract wording) | 90 expert-validated cases | No | **Same-backbone single LLM** (budget not matched) |
| [204] Vital Trace 2026 | Curated protocol of state-transition rules | Router, Reasoner, Auditor, Steward | Compact patient state | – | Deterioration prediction | Auditor agent | MIMIC-IV / eICU outcomes | – | – |
| [99] (existing, preprint) | Guideline execution | Extracting inputs | – | – | – | – | – | – | – |
| [106] EndoGov, [107] MedDM, [98] CDR-Agent, [111] Polaris (existing) | Various rule engines | Various | See 05 §G10 | | | | | | |

**What this establishes.** Pairing deterministic structure with LLMs in clinical decision support is established practice, and Stage 2 adds peer-reviewed examples: [184], [185], [186] and [187], where 05 relied mainly on preprints.

**What was not found.** None of the hybrid systems examined combines all of the following:
- multi-status outputs that include requests for information, escalation and abstention;
- tests of robustness to missing values;
- evaluation of claims against sources;
- both a rules-only baseline and a budget-matched single-agent baseline;
- reference labels independent of the rules.

[184] shows that comparing a rules or knowledge-based system with LLMs is itself established (a knowledge-based DDSS was not clearly beaten). So a rules-only baseline is a reasonable requirement, not an innovation.

## 3. Uncertainty, abstention and escalation (G3, G4′, G2′)

| ID | Construct | Setting | Key result (source location) | Error direction |
|---|---|---|---|---|
| [203] Decide/Ask/Defer 2026 (workshop, per authors) | Decide vs ask vs defer, kept separate | 200 DDXPlus evidence states; 3 model families | Disagreement on 137 of 200 states; a three-action policy rescues some wrong decisions but removes some correct ones (abstract) | Both directions |
| [192] Presacan 2026 (review) | Uncertainty-driven vs safety-driven abstention | Review | Few benchmarks evaluate abstention in realistic medical scenarios (abstract) | – |
| [194] Chang 2026 | Prompt cues and self-rated confidence | 5 LLMs, 1 question, 250 responses | Accuracy 100% → 45% (self-recall cue) → 1% (authority cue); confidence stayed high (abstract) | Over-confidence |
| [190] Serin 2026 | Sensitivity vs specificity | 50 synthetic acute-abdomen vignettes | Sensitivity 84–96%, specificity 64–80%; frequent over-triage (abstract) | **Over-escalation** |
| [191] Türkoğlu 2026 | Under-triage under patient pressure | 48 scenarios, 288 conversations (consumer chatbot) | Under-triage 9.3% → 23.1% (RR 2.50) (abstract) | **Under-escalation** |
| [193] Carvalho e Silva 2026 | LLMs used as judges of triage | ESI on MIMIC-IV-Ext, n = 256 | ESI-1 cases under-triaged in 89.1% of evaluations (abstract) | Under-escalation |
| [189] Williams 2024 | Relative acuity on real ED notes | 10,000 pairs, UCSF | Accuracy 0.89; physicians 0.86 on a 500-pair subsample (abstract) | Direction not separated |
| [29], [31] (existing) | Abstention options in medical MCQs | ACL/EACL 2026 | Models rarely abstain (matrix) | Under-abstention |

## 4. Evidence grounding and verification (G6a, G6b, G11)

| ID | What is measured | Result (source location) | Construct (§ Workstream D) |
|---|---|---|---|
| [17] SourceCheckup (journal, now verified) | Whether a statement is supported by its cited source | 50–90% of responses not fully supported; ~30% of GPT-4o-with-search statements unsupported (abstract). Verifier vs doctor consensus 88.7% on 400 pairs, inter-doctor 86.1% (Results, "Source verification"). SourceCleanup removed 34.7% and correctly edited 85.7% of modified statements; 90.7% removed or correctly edited (Results, "Editing model responses…") | Claim-to-source **support**, not clinical correctness |
| [181] Liu 2026 | In-agent safeguards | 89.9% of hallucinations filtered, yet hallucinations remained prevalent (abstract) | Residual verifier misses (G11) |
| [199] Arslan 2026 | An audit agent catching biased outcomes | 30.0% of biased outcomes not detected (abstract) | Verifier false negatives (G11) |
| [193] Carvalho e Silva 2026 | LLM-as-judge stability across tasks | Model rank shifts of ≥ 3 positions across tasks (abstract) | Verifier **validity does not transfer** across tasks (G11, G12) |
| [198] Jang 2026 | Hallucination inside rationales | Collaboration did not reduce hallucination as a rule (abstract) | Faithfulness of reasoning, not only of the answer |

**Construct separation, as required.**
- URL validity and source relevance: [17] (preprint figures, see matrix).
- Claim-to-source support: [17] (journal).
- Clinical correctness: [182], [195] (outcomes) and [184] (diagnosis).

None of these sources treats support as proof of correctness. The project must not either.

## 5. Real-world and prospective evidence

| ID | Design | n | Outcome | Result | Scope note |
|---|---|---|---|---|---|
| [182] Agweyu 2026 | Pragmatic cluster RCT | 9,691 patients, 16 facilities | 14-day treatment failure | 2.2% vs 2.0%, aOR 0.77 (0.55–1.08), P = 0.13 (abstract) | **Null** primary outcome |
| [195] Leibovitch 2026 | DECIDE-AI stage 1, parallel units | 1,138 patients | Adoption; length of stay | Adoption fell from 68% to 30%; length of stay 4.9 h in both arms (abstract) | **Null** on length of stay |
| [196] Tao 2026 | 3-arm RCT | 2,069 patients | Consultation time | −28.7% (abstract) | Patient-facing; efficiency, not safety |
| [197] Kuria 2026 | DECIDE-AI early-stage | 2 facilities | Adoption; guideline and citation concordance | Values not captured | Human-supervised; protocol-aligned |
| [156] Korom 2025 (existing, preprint) | Quality-improvement study | 39,849 visits | Physician-rated errors | 16% / 13% relative reductions | Same network as [182] (see 11 §3) |

**Synthesis.**
- The two strongest designs, the RCT [182] and the prospective study [195], report no difference in their main clinical or operational outcome.
- The positive real-world result [156] comes from a weaker quality-improvement design.
- This supports the project's boundary: offline benchmark results must not be presented as clinical benefit.

## 6. Benchmarks and metrics (G5, G12)

| ID | Benchmark | Size and labels | Relevant feature | Fit for this project |
|---|---|---|---|---|
| [183] CSEDB 2026 | 2,069 open-ended Q&A; 32 specialists; 26 departments; 30 metrics | Clinician consensus with weighted consequences | Separate safety and effectiveness tracks; 13.3% drop in high-risk scenarios | Metric design model; no status labels |
| [203] | 200 DDXPlus evidence states | Matched states, blinded to completeness | Decide/ask/defer actions | Closest analogue to NEED_MORE_INFO vs ABSTAIN; synthetic |
| [9] AgentClinic (journal) | 215 USMLE-based cases, 260 cases from 9 specialties, 749 multilingual cases, 23 biases | Simulated patients | Sequential information gathering | P1 context; not status labels |
| [193] | LiveQA-Med, PubMedQA, MIMIC-IV-Ext ESI | Human reference labels | Shows judges are unstable across tasks | Cautions against LLM-only labelling |

None of the benchmarks examined labels all five project statuses. [203] comes closest, with three actions.

## 7. Limitations of this comparison

- Nearly all Stage 2 evidence was read at abstract level.
- Most budget-matched evidence is non-medical and preprint.
- The WS2 and WS3 searches were not screened to the planned depth, and Scopus was not searched (see 16).
- The stance column records each study's own direction, not its quality. Weak designs ([205]) are marked as such.
