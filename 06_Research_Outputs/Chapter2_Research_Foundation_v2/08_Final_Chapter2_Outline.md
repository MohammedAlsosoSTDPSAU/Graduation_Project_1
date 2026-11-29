# 08 Final Chapter 2 Outline (recommended)

**Chapter 2 research foundation, version 2.** Prepared 27 November 2026. This is a structure recommendation, not a draft. The four official headings from `Seminar.pdf` (Research Track) are preserved exactly; everything beneath them is a recommendation.

## The story the chapter should tell

1. Decision support has a long record of modest benefits and well-known failure modes.
2. LLMs raise the knowledge ceiling but do not transfer to realistic decision-making, and they handle uncertainty and evidence poorly.
3. Agentic and multi-agent designs, retrieval and verification have been proposed in response, and hybrid deterministic–LLM designs already exist.
4. The evidence for multi-agent benefit does not survive fair comparison, and no study found evaluates a hybrid design on safety-oriented, multi-status outputs against strong matched baselines.
5. That is what this project tests — with a null result as a legitimate outcome.

To keep fragmentation low, the outline uses **7 + 4 + 4 + 3 = 18 subsections**. Two of them (2.1.7 and 2.3.4) are short.

IDs refer to `04_Evidence_Matrix.xlsx`. "Check first" lists items that must be verified before the subsection is drafted (see 09).

---

## 2.1 Review of Existing Work

*Seminar: "Review published research papers, methods and algorithms related to the research problem."*

### 2.1.1 Clinical decision support systems: effectiveness and failure modes — Essential

- **Coverage.**
  - Knowledge-based vs ML-based CDSS.
  - Controlled-trial evidence of modest process gains and rare outcome gains.
  - Success features.
  - Failure modes: alert override, automation bias, poor external validity, developer-evaluation bias.
  - One Saudi data point on alert override.
- **Why it belongs.** It sets the benchmark any new CDS must be judged against, and it supplies two design lessons used later: few, specific outputs; independent evaluation.
- **Sources.** [149] (taxonomy); [1], [147], [148] (effectiveness); [2], [123] (override); [4] (automation bias; add [5] only after reading it); [3] (external validation).
- **Link to the project.** It justifies treating unnecessary escalation as a cost (RQ1) and an independent, matched evaluation (RQ4).
- **Check first.** [1]: quote "68% of trials", not 48/71. [5]: not read.

### 2.1.2 LLMs in clinical reasoning: from examinations to realistic decision-making — Essential

- **Coverage.**
  - Exam-level performance and its limits.
  - The drop under information gathering, real notes and action execution.
  - Sensitivity to order, wording and repeated runs.
  - Counter-examples where single models match clinicians.
- **Why it belongs.** It establishes P1 and motivates RQ3.
- **Sources.**
  - Exams: [150], [151], [152] (pre), [153].
  - Realistic: [6], [115], [8], [12], [9], [10], [64], [119].
  - Robustness: [6], [158], [161], [46] (pre), [160] (pre), [43] (pre).
  - Counter-examples: [154], [155], [11].
  - Evaluation practice: [40].
- **Link to the project.** P1; RQ3; the design rationale for structured extraction and a deterministic decision core.
- **Check first.** [10]: numbers are preprint-only. [9]: bias figures are preprint-only. [159]: SECONDARY, so no effect sizes.

### 2.1.3 Uncertainty, abstention, escalation and human oversight — Essential

- **Coverage.**
  - Unreliable self-reported confidence and rare abstention.
  - Question-asking and its pitfalls.
  - Selective prediction and deferral.
  - Escalation errors in both directions.
  - Physician-in-the-loop results.
- **Why it belongs.** It establishes P2 and motivates the five statuses and two-sided metrics (RQ1).
- **Sources.**
  - Uncertainty: [28], [27], [26], [29], [31], [12], [150], [45], [95], [49].
  - Escalation: [115], [116], [119], [118] (pre), [43] (pre); [117] context only, SECONDARY.
  - Human oversight: [11], [121], [155], [122] (pre), [116].
- **Link to the project.** NEED_MORE_INFO, ESCALATE_NOW, ABSTAIN; RQ1's missed vs unnecessary outcomes.
- **Check first.** [26]: per-model numbers not read. [29]: numbers from arXiv v2.

### 2.1.4 Retrieval-augmented generation, evidence grounding and claim verification — Essential

- **Coverage.**
  - Medical RAG gains and their dependence on configuration.
  - Citation and support failures; misuse of retrieved evidence.
  - Automated verification methods (atomic facts, NLI, LLM judges, small checkers) and their agreement with humans.
  - Intrinsic vs external self-correction.
- **Why it belongs.** It establishes P3 and motivates RQ2.
- **Sources.**
  - RAG: [91], [16], [69], [70], [71], [72], [74], [76] (pre), [77], [79] (pre), [78] (pre).
  - Support: [17], [44], [75].
  - Verification: [80], [81], [82] (pre), [83], [84], [85], [93], [94], [86], [87].
  - Correction: [88], [89], [90].
- **Link to the project.** The evidence retrieval agent, the verifier (V6 claim-to-source check) and the bounded revision.
- **Check first.** [17]: use journal numbers with the journal reference and preprint numbers only with the preprint; do **not** cite 34.7% or 88.7%. [16]: re-read the abstract numbers.

### 2.1.5 Agentic and multi-agent clinical systems, and the single- versus multi-agent evidence — Essential

- **Coverage.**
  - Architectures (decentralised discussion, LLM-centralised moderation, fixed pipelines).
  - Reported gains and the baselines behind them.
  - Safety mechanisms in clinical multi-agent systems.
  - Documented failure modes.
  - Controlled single- vs multi-agent comparisons in general and medical domains.
- **Why it belongs.** It establishes P4 and motivates RQ4. Placing systems and counter-evidence together avoids a promotional catalogue.
- **Sources.**
  - Clinical systems: [39], [18], [51], [52], [59], [56] (pre), [54] (pre), [66] (pre), [57], [64].
  - Reviews: [67] (pre), [68].
  - Failure modes: [21], [62] (pre; version conflict), [65] (pre), [171] (pre), [172] (pre).
  - Comparisons: [19], [20], [163], [162], [88], [169], [166], [167], [168], [22] (pre), [24] (pre), [25] (pre), [173] (pre), [55] (pre), [179], [178] (status UNVERIFIED), [177] (pre).
- **Link to the project.** The deterministic orchestrator, role-specialised agents without debate, and RQ4.
- **Check first.** [62] and [55]: resolve version and author conflicts. [178]: venue. Never cite [23].

### 2.1.6 Hybrid deterministic–LLM and neuro-symbolic designs, and guardrails — Essential

- **Coverage.**
  - Prior systems pairing LLMs with calculators, decision rules, guideline trees or graphs, solvers, validators and deterministic orchestration.
  - What they show: gains on computable tasks, shrinking gains on real notes, extraction as the weak link, rules-only strength, circular validation.
  - What they do not evaluate.
- **Why it belongs.** It is the closest prior art to the proposed design. Without it the chapter would imply novelty the evidence does not support (G10 removed).
- **Sources.** [99] (pre), [106] (pre), [98] (pre), [107] (pre), [111] (pre), [109] (pre), [110] (pre), [104], [96], [97], [100] (pre), [101], [108] (pre), [102], [103], [113], [61], [112] (pre), [114] (pre), [105].
- **Link to the project.** The deterministic Stage 1 and Stage 5, the closed option set and the grounding check; a rules-only baseline (RQ4); pack-independent labels.
- **Check first.** Most entries are 2025–2026 preprints. Label each one, and run the prepared Q1 searches (02, §7) to look for further prior art, including the V2 leads (03, §D).

### 2.1.7 Institutional guidance and regional context — Optional (short; keep separate from empirical evidence)

- **Coverage.**
  - What WHO, FDA, NIST, SFDA and SDAIA say about human oversight, transparency, intended use and automation bias.
  - The Saudi/GCC empirical picture.
  - The data-governance rules for candidate datasets.
- **Why it belongs.** It frames the boundaries of a physician-facing prototype for a Saudi university. It must be presented as **guidance and context, not evidence**, and never as compliance.
- **Sources.**
  - Guidance [G]: [140], [141], [139], [142], [138]; [143]–[145] secondary only; [36], [37] (PhysioNet).
  - Regional [E]: [123], [124], [125], [126], [128], [129], [130], [132]–[135].
- **Link to the project.** Intended use (physician-facing), the absence of dosing and prescribing, and ESCALATE_NOW as a signal rather than a directive.
- **Check first.** The SDAIA edition conflict ([143] vs Chapter 1 ref. 22); [128] possible duplicate publication.
- **Alternative placement.** If space is short, move these two paragraphs into 2.1.3 (guidance) and 2.4.3 (regional constraints).

---

## 2.2 Comparative Analysis

*Seminar: "Compare existing research based on methods, datasets, evaluation metrics and reported results (Google scholar / SDL)."*

### 2.2.1 Methods and architectures compared — Essential

- **Coverage.** One table of the most relevant approaches. Columns: architecture and control (LLM-controlled vs deterministic), tools and retrieval, safety mechanisms, baseline tier, and whether compute was matched or reported. Taken from 06, §1–§10.
- **Why it belongs.** It meets the "methods" requirement and makes the baseline problem visible at a glance.
- **Sources.** As in 2.1.2–2.1.6, at most about 15 rows.
- **Link to the project.** It places the proposed framework as one row, with its planned baselines.
- **Check first.** Ensure every row's numbers come from the version cited.

### 2.2.2 Datasets and benchmarks compared — Essential

- **Coverage.** Task, origin, verified size, access and licence, real vs synthetic, limitations, and which statuses each dataset can label (06, §13).
- **Why it belongs.** It meets the "datasets" requirement and justifies the constructed test set.
- **Sources.** [7], [38], [47], [48], [15], [13], [14], [8], [9], [12], [10], [19], [26], [29], [31], [42] (pre), [17], [82] (pre); access rules [36], [37].
- **Link to the project.** SO2; the test-set strategy awaiting supervisor approval.
- **Check first.** Licences: HealthBench data; MedCalc-Bench ambiguity; MedQA none stated.

### 2.2.3 Evaluation metrics compared — Essential

- **Coverage.** The outcome taxonomy (06, §11): diagnostic accuracy, decision quality, evidence faithfulness, verifier accuracy, appropriate abstention, escalation, robustness, calibration, efficiency. Which metrics each line of work uses, and the closest analogue for each project metric.
- **Why it belongs.** It meets the "evaluation metrics" requirement and prevents cross-task comparisons.
- **Sources.** [40], [41], [42] (pre), [45], [44], [17], [6], [158], [175], [176], [14].
- **Link to the project.** It justifies the project's metrics as adaptations of recognised families (Chapter 1 says some, such as the unsupported-claim rate, are defined for this study).

### 2.2.4 Reported results in context and critical appraisal — Essential

- **Coverage.**
  - Directions of results across studies, with conditions.
  - Simulation dependence, model obsolescence and preprint weight.
  - Version discrepancies.
  - The fair-comparison requirements and how unmatched compute distorts multi-agent claims (06, §12).
- **Why it belongs.** It meets the "reported results" requirement critically rather than descriptively.
- **Sources.** [88], [169], [162], [163], [166], [168], [18], [20], [52], [24] (pre), [25] (pre), [99] (pre), [152], [175]; version examples [17], [14], [9], [154].
- **Link to the project.** RQ4 design; SO4 baselines.

---

## 2.3 Identified Gaps

*Seminar: "Identify limitations of existing approaches."* Present gaps by **role**, not as ten parallel claims. Give each gap its rating from 05 and its contrary evidence.

### 2.3.1 Established limitations that motivate the work — Essential (brief)

- **Coverage.** G1 (realism gap), G3 (missing information and overconfidence), G6a (citation ≠ support), G9 (human + AI ≠ better). State them as established; do not present them as gaps the project fills.
- **Sources.** As in 05.
- **Link to the project.** P1–P3.

### 2.3.2 Open questions the project addresses — Essential (the core of the chapter)

- **Coverage.**
  - **G7**: the multi-agent advantage is unestablished under matched baselines.
  - **G10′**: the safety-oriented, matched-baseline evaluation of hybrid deterministic–LLM CDS.
  - **G4′**: bidirectional escalation error, with deterministic red-flag escalation unevaluated.
  - **G6b / G11**: verifier accuracy on clinical claims and verifier error propagation.
  - **G2′**: status-level stability.
  - Each is worded as "not found in the studies examined", never as "first".
- **Sources.** As in 05.
- **Link to the project.** RQ1–RQ4.

### 2.3.3 Methodological requirements imposed by the literature — Essential

- **Coverage.**
  - **G5**: no five-status reference standard, so one is constructed.
  - **G12**: label validity (κ, independence from pack rules).
  - The fair-comparison requirements (rules-only and token-matched sampling baselines; budget sweep; paired tests).
- **Why separate.** These are not research gaps in the novelty sense. They are conditions for a valid study, and presenting them separately prevents over-claiming.
- **Link to the project.** SO2, SO4, SO5.

### 2.3.4 Gaps outside the scope of this project — Essential (short)

- **Coverage.** Real-patient-data evaluation, effects on clinicians, Arabic and dialect input (G13), statistical calibration, deployment outcomes, regulatory assessment.
- **Why it belongs.** It shows the examiners the boundaries are deliberate, which matches Chapter 1 §1.5.

---

## 2.4 Summary and Justification

*Seminar: "Explain how the proposed research addresses the gap."*

### 2.4.1 What the literature establishes, and what it does not — Essential

- **Coverage.** A one-paragraph synthesis per problem (P1–P4) separating **[E]** findings, **[G]** guidance and the chapter's own interpretation; contradictory and null findings retained.

### 2.4.2 How RQ1–RQ4 follow from the gaps — Essential

- **Coverage.** A short gap → RQ → evaluation-dimension table (from 07, §2 and §6), including the recommended RQ refinements if the team adopts them.

### 2.4.3 Positioning, expected outcomes and limits of the contribution — Essential

- **Coverage.**
  - The contribution is a controlled, safety-oriented evaluation of an established design pattern extended with multi-status outputs, missing-value robustness and claim verification (G10′).
  - A null RQ4 result is plausible and informative.
  - Constraints: constructed vignettes, English only, offline evaluation, no regulatory claim; the target presentation and model choice are not yet fixed.
- **Sources.** Cite [106], [99] and [19] here to show the position is grounded in prior art.

---

## Readiness by subsection

| Subsection | Can be drafted now? | Blocking items |
|---|---|---|
| 2.1.1 | Yes | Do not use [5] until read |
| 2.1.2 | Yes | Version labels for [9], [10] |
| 2.1.3 | Yes | [26] numbers; [29] version |
| 2.1.4 | Yes, with care | [17] version split; [16] numbers |
| 2.1.5 | Mostly | [62], [55] conflicts; [178] status |
| 2.1.6 | **Provisionally** | Mostly preprints; prepared Q1 search not run; V2 leads unverified |
| 2.1.7 | Provisionally | SDAIA texts secondary; edition conflict |
| 2.2.1–2.2.4 | Yes | Seminar's "Google Scholar / SDL" not searched directly (02, §6) |
| 2.3.1–2.3.4 | Yes, for the wording in 05 | Absence claims must stay "not found in the searches performed" |
| 2.4.1–2.4.3 | After the team settles the RQ refinements and baselines (09) | Team decisions D1–D6 |
