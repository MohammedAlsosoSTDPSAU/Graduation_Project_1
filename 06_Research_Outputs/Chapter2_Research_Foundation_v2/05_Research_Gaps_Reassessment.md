# 05 Research Gaps Reassessment

**Chapter 2 research foundation, version 2.** Prepared 27 November 2026. This file reassesses the ten first-pass gaps (G1–G10) against the verified second-stage evidence and adds three gaps (G11–G13). It is not a Chapter 2 draft.

IDs are those of `04_Evidence_Matrix.xlsx`. Preprints are marked **(pre)**. Statements are tagged **[E]** empirical finding, **[G]** institutional guidance, **[M]** methodological recommendation from the literature, **[I]** this file's own interpretation.

## 0. Rating scale and how it is applied

The protocol (§8) defines six labels and nothing more. The labels are used exactly as named. Because the protocol gives no thresholds, the operational criteria below are this file's own interpretation **[I]**, applied consistently:

| Label | Applied when |
|---|---|
| **Strongly supported** | Consistent findings from at least two independent peer-reviewed primary studies with verified numbers, and no substantive contrary evidence on the claim as worded. |
| **Moderately supported** | Consistent direction across several independent sources, but some key evidence is preprint-only, partly read or task-limited, or minor contrary evidence exists. |
| **Partially supported** | Some components of the claim are supported and others are not; or support rests on one peer-reviewed study plus preprints. |
| **Weakly supported** | Support only from preprints, secondary sources or single small studies. |
| **Not supported** | The evidence contradicts the claim as worded, or the claim rests only on unlocatable sources. |
| **Insufficiently investigated** | The searches were too limited to judge, which applies in particular to every claim that something does **not** exist. |

A gap can have different ratings for different sub-claims; each is rated separately. Two further rules apply throughout. First, a lack of papers in this limited search never establishes a gap: Scopus, Web of Science, IEEE Xplore, ACM and SDL were not searched (`02_Expanded_Search_Log.md`). Second, combining technologies is not in itself a contribution.

## Summary table

| Gap | Short form | Verdict | Rating | Role for the project |
|---|---|---|---|---|
| G1 | LLM reliability drops in realistic clinical workflows | Retain | **Strongly supported** | Contextual motivation (P1) |
| G2 | Sensitivity to order, wording and repeated runs | Narrow to G2′ | Phenomenon **Moderately supported**; status-level stability **Insufficiently investigated** | Justifies RQ3 |
| G3 | Poor handling of missing information; overconfidence; rare abstention | Retain | **Strongly supported** | Justifies explicit statuses (RQ1) |
| G4 | Escalation and triage safety | Revise to G4′ | Bidirectional error **Moderately supported**; deterministic red-flag escalation **Insufficiently investigated** | Justifies two-sided escalation metrics (RQ1) |
| G5 (+G8) | No benchmark labels all five statuses; real-data and safety evaluations are rare | Reframe (absence) and merge | Absence claim **Insufficiently investigated**; scarcity of real-data, safety-focused evaluation **Strongly supported** | Methodological requirement (SO2) |
| G6 | Citation ≠ support; verifiers imperfect | Split into G6a/G6b | G6a **Strongly supported**; G6b **Partially supported** | Justifies RQ2 |
| G7 | Multi-agent advantage not established under matched baselines | Retain, keep the nuance | Question open: **Strongly supported**; no medical compute-matched study: **Insufficiently investigated** | Core justification (RQ4) |
| G8 | Few safety-focused evaluations on real data | Merge into G5 | — | — |
| G9 | Physician + AI does not automatically improve decisions | Retain as context | **Strongly supported** | Contextual; human-subject testing outside scope |
| G10 | Deterministic core + LLM agents under-evaluated | **Removed as a novelty claim** | Novelty: **Not supported** | Replaced by G10′ |
| G10′ | Safety-oriented, matched-baseline evaluation of hybrid deterministic–LLM CDS | New, narrower | **Partially supported** | Most defensible positioning |
| G11 | Verifier error propagation; removed vs repaired claims | New | Verifier errors exist: **Moderately supported**; downstream effect in CDS: **Insufficiently investigated** | Changes RQ2 method |
| G12 | Benchmark and reference-label validity | New | **Moderately supported** (methodological caution) | Changes labelling method (κ, independence) |
| G13 | Saudi/GCC evidence on LLM-based CDS | New, contextual | Absence claim **Insufficiently investigated** (SDL not searched); available evidence **Moderately supported** as context | Contextual; outside scope (English-only) |

---

## G1. LLM reliability falls in realistic, information-gathering clinical tasks

**Original statement.** LLM reliability falls in realistic, information-gathering clinical tasks (P1/RQ1; first pass: well supported).

**Relevant evidence.**
- Real-data, peer-reviewed **[E]**:
  - On 2,400 real MIMIC-IV abdominal-pain cases, Llama-2-era models were significantly worse than physicians, did not follow treatment guidelines, and lost accuracy when they had to gather information themselves (e.g., Llama 2 Chat 58.8% → 45.5%) [6].
  - On real UCSF ED notes, GPT-4-turbo averaged 8% below a resident across admission, imaging and antibiotic decisions, with admission accuracy 0.43–0.58 against 0.83 [115].
- Interactive simulation, peer-reviewed **[E]**:
  - In CRAFT-MD, GPT-4 4-option accuracy fell from 0.820 (vignette) to 0.627 (conversation) [8].
  - Accuracy fell when information was withheld in MediQ: GPT-4 iMedQA 79.7% → 54.5% [12].
  - AgentClinic reports drops "to below a tenth of the original accuracy" [9].
  - AI Hospital reports "significant performance gaps" in multi-turn settings [64].
- Agentic EHR tasks **[E]**: the best model reached 69.67% task success, 54% on action tasks (arXiv v2) [10].
- Real users **[E]**: LLMs alone named the relevant condition in 94.9% of cases, but users working with them did so in under 34.5%, and MedQA scores were largely uncorrelated with user performance [119].
- Evaluation practice **[E]**: only 5% of 519 studies used real patient-care data [40].

**Contradicting evidence.**
- A fine-tuned conversational model outperformed PCPs on 30 of 32 specialist-rated axes in a randomized remote OSCE [154].
- AMIE alone reached 59.1% top-10 differential accuracy against 33.6% for unassisted clinicians [155].
- In [11], GPT-4 alone scored 16 points higher than the conventional-resources arm (exploratory).

These show that well-built single systems can match or exceed clinicians in curated or simulated settings. They do not contradict the realism gap, but they forbid any blanket claim that "LLMs are worse than clinicians" **[I]**. Further caveats: [6] tested only Llama-2-era open models; no study read tests frontier or reasoning models on MIMIC-CDM itself; on MedAgentBench, o3-mini (51.67%) scored below GPT-4o (64.00%) [10].

**Strength.** **Strongly supported** — at least three independent peer-reviewed primary studies ([6], [8], [115]) plus [119].

**Still valid?** Yes, as motivation.

**Change.** Retain; drop the first pass's "LLMs worse than physicians" framing in favour of "performance measured on complete vignettes does not transfer".

**Relevance to the project.** Contextual. It justifies P1 and the design choice to structure fact extraction and decision logic. The project does not fill this gap and should not claim to.

**Defensible formulation.** *Across independent peer-reviewed evaluations, LLM performance measured on complete vignettes or examination items does not transfer to settings that require information gathering, interpretation of real clinical notes or execution of actions; the size of the drop depends on model, task and evaluation format.*

---

## G2. Sensitivity to order and wording; inconsistency between runs

**Original statement.** Sensitivity to order and wording, and inconsistency between runs (P1/RQ3; first pass: partly supported).

**Relevant evidence.**
- Order and wording, peer-reviewed **[E]**:
  - Reordering identical information changed MIMIC-CDM accuracy by up to 18 points (Fig. 6); small wording changes moved it by about 16 points (Extended Data Fig. 7); adding information sometimes lowered accuracy [6].
  - Non-clinical edits (typos, whitespace, tone, gender) shifted self-management recommendations (treatment shift rate 7.31 ± 2.38%). At temperature 0, about 24% of treatment recommendations flipped on average across perturbations. Outputs were annotated by Llama-3-8B, not humans [158].
- Repeated runs **[E]**:
  - Harmful outputs appeared in some but not all of five identical runs (qualitative) [161].
  - In a real-world triage cohort, outputs varied on rerun in 23% of cases (pre) [43].
  - Repeatability depended jointly on model, prompt and dataset, and was distinct from accuracy (pre) [160].
- Adversarial and format effects **[E]**:
  - MedFuzz attacks flipped MCQ answers, and chain-of-thought explanations often omitted the inserted cue (pre) [46].
  - Constraining output to A/B/C/D lowered triage accuracy compared with free text (70.1% vs 63.6%) (pre) [118].
- Demographic labels changed triage and testing decisions [159] — **SECONDARY only**; no effect sizes may be quoted.

**Contradicting evidence.**
- GPT-4's maximum absolute drop under AgentClinic bias perturbations was 4% (mean 1.5%) — arXiv v5 preprint figures [9].
- GPT-4 and Claude 3.5 stayed near human-comparable accuracy after MedFuzz attacks (pre) [46].

Robustness is therefore model- and perturbation-dependent **[I]**.

**Strength.**
- That clinically irrelevant changes alter LLM clinical outputs: **Moderately supported** (two peer-reviewed quantified studies, [6] and [158], plus preprints).
- That the **status and ranking** of a closed-option CDS output are unstable, and how often they flip: **Insufficiently investigated**. No verified study measures a status-level flip rate under reorder, reword and repeated runs [6], [158], [160]; none tests this for multi-agent systems; and no study tests closed status sets [118].

**Still valid?** Yes, narrowed.

**Change.** Narrow to G2′. V2 proposed narrowing to "framing sensitivity"; this file keeps order effects in, because [6] quantifies them.

**Relevance to the project.** Direct: RQ3. The pre-specified perturbation families should be the ones the literature shows to matter: field order [6]; synonym or wording changes [6]; irrelevant non-clinical detail and tone [158]; output-format constraints [118]; repeated identical runs [43], [160].

**Defensible formulation (G2′).** *Meaning-preserving changes to input order, wording and non-clinical detail alter LLM diagnostic accuracy and treatment recommendations, but the stability of categorical decision statuses and option rankings in closed-option clinical decision support has not been measured in the studies found.*

---

## G3. Poor handling of missing information; overconfidence; rare abstention

**Original statement.** Poor handling of missing information, overconfidence, and little abstention (P2/RQ1; first pass: well supported).

**Relevant evidence.**
- Self-reported confidence **[E]**:
  - Verbalized confidence "consistently overestimated" reliability; sample consistency was the best proxy tested, but only moderately discriminative (ROC AUC 0.66–0.79) [28].
  - Mean confidence differed by only 0.6–5.4% between correct and incorrect answers; across 12 models, better models were *less* confident (r = −0.40, a model-level correlation) [27].
- Recognising missing or unanswerable items **[E]**:
  - Twelve models showed metacognitive deficits and gave confident answers when the correct option was missing (abstract only) [26].
  - High-accuracy models often failed to abstain; an explicit abstention option helped more than scale or prompting [29]. In the AP subset, abstention precision was 71.43% and recall 13.16% against human judgement (arXiv v2 figures).
  - Models "(almost) never abstain", even when the question is hidden [31].
- Asking for information **[E]**: naive question-asking degraded accuracy; a deliberate abstention module recovered about half the gap to full information (51.2%); self-consistency alone degraded performance unless paired with rationale generation [12].
- Further evidence:
  - In real-world triage, ECE ranged 0.099–0.355, indicating overconfidence (pre) [43].
  - Gastroenterology study: Brier 0.15–0.2, AUROC ≈ 0.6 (preprint abstracts; journal UNVERIFIED) [35].
  - Arabic: raw ECE was higher, and conformal singleton sets fewer (pre, non-parallel benchmarks) [136].
- Evaluation practice **[E]**: only 1.2% of 519 studies measured calibration or uncertainty [40].
- Learning-to-defer precedent (imaging, not LLM) **[E]**: deferral judged at a fixed false-negative rate [95].

**Contradicting evidence.**
- Abstention precision was high in MedAbstain (few unnecessary abstentions) [29].
- Over-caution, the opposite failure, is documented in clinician-facing settings: GPT-3.5 admission sensitivity 1.00, specificity 0.07 [115].

The risk is therefore not "too little abstention" alone, but miscalibrated abstention in either direction **[I]**. The first pass's [30] is dropped (unlocatable).

**Strength.** **Strongly supported** — [26], [27], [28], [29], [31], [12], all peer-reviewed.

**Still valid?** Yes.

**Change.** Retain. Add explicitly that over-abstention is rarely measured: no verified medical study reports risk–coverage curves or AURC for a CDS task (safety stream, KQ1).

**Relevance to the project.** Direct justification for the five statuses and for deterministic, model-independent triggers for NEED_MORE_INFO and ABSTAIN. Whether these triggers beat sample-consistency gating is an empirical RQ1 question that nothing here answers **[I]**. Chapter 1 (§1.5.5) excludes statistical calibration because outputs are categorical; this evidence supports that choice only if both error directions of abstention are reported.

**Defensible formulation.** *LLMs rarely abstain or request information when they should, and their self-reported confidence is a weak signal of correctness; over-abstention is seldom measured. Decision-support designs therefore need abstention and information-request triggers that do not depend on model self-assessment, evaluated in both directions.*

---

## G4. Escalation and triage safety

**Original statement.** Escalation and triage safety (undertriage) (P2/RQ1; first pass: partly supported, resting on [32], [33] and [34]).

**Relevant evidence.**
- The first pass's quantitative anchors are gone: [32] and [33] are unlocatable, and [34] is a preprint (undertriage flips 2.03:1 female:male at ESI-1 for one model, small cell counts).
- New peer-reviewed evidence, over-escalation in clinician-facing, full-information settings **[E]**:
  - GPT-3.5 admission recommendation had sensitivity 1.00 and specificity 0.07, and the authors call the models "overly cautious" [115].
  - In ED triage, LLMs over-assigned the highest MTS category (Red in 4% of consensus cases vs 12.5% for GPT-4, 22.5% for Llama 3 70B and 37.1% for Mixtral), while untrained doctors tended to under-triage [116].
- Under-escalation in consumer-facing or forced-format settings **[E]**:
  - With real users, correct disposition was below 44.2%, no better than control [119].
  - "More than half" of physician-judged emergencies were under-triaged by a consumer product [117] — **SECONDARY only**.
  - A critique attributes part of that failure to the forced-choice format [118] (pre).
- Further evidence (preprints or chapter) **[E]**:
  - κ_qw 0.18–0.75 against nurse ESI; only a structured stepwise prompt reached 0.747 [43] (pre).
  - LLMs were "hesitant to assign Level 1" acuity [120] (book chapter; proceedings UNVERIFIED).
- Benchmarks **[E]**: HealthBench "emergency referrals" theme (482 conversations; technical report) [13]; NOHARM: severe-harm potential in up to 24.6% of cases, with omissions more than 80% of severe errors (pre) [42].
- Local context **[E]**: 95.2% of 4.45 million CPOE alerts were overridden in a Saudi medical city [123], which is evidence that over-firing decision support is ignored.

**Contradicting evidence.** The direction of error differs by setting, format and population. This contradicts the first pass's undertriage-only framing.

**Strength.**
- That LLM escalation errors occur in **both** directions and depend on setting and output format: **Moderately supported** — three peer-reviewed studies [115], [116], [119], with key consumer-setting figures SECONDARY or preprint.
- That deterministic red-flag rules running before an LLM improve escalation over LLM-only designs: **Insufficiently investigated** — no verified study (safety stream, KQ3).

**Still valid?** Yes, revised.

**Change.** Revise to G4′ (bidirectional). Merge the "real data" part of the old G8 into G5.

**Relevance to the project.** Direct for RQ1. ESCALATE_NOW must be scored for missed escalation **and** unnecessary escalation, separately, because the two failure modes have different literatures and different costs (alert fatigue: [2], [123]).

**Defensible formulation (G4′).** *LLM escalation and triage decisions are miscalibrated in both directions — over-escalating in clinician-facing, full-information settings and under-escalating in some consumer-facing and forced-choice settings — and no study found evaluates deterministic red-flag escalation against LLM-only escalation on a clinician-adjudicated reference.*

---

## G5 (with G8 merged). Status-level reference standards and safety-focused, real-data evaluation

**Original statements.** G5: no benchmark labels RECOMMEND, CAVEATS, NEED_MORE_INFO, ESCALATE and ABSTAIN together (P2, P4; partly supported, search not exhaustive). G8: few safety-focused evaluations on real data (P4; partly supported).

**Relevant evidence.**
- Absence across verified benchmarks **[E]**:
  - Exam MCQ: [38], [47], [48].
  - Interactive or sequential: [8], [9], [12], [64].
  - Real-EHR: [7], [10].
  - Rubric- or harm-annotated: [13], [42], [14].
  - Component benchmarks: [15], [16].
  - Abstention: [26], [29], [31].
- Partial analogues: MediQ ask-vs-answer [12]; HealthBench emergency, context-seeking and uncertainty themes [13]; triage ESI levels [43], [116]; NOHARM option-level harm (pre) [42].
- Evaluation practice **[E]**:
  - 5% real patient data, 95.4% accuracy-primary [40].
  - Agent studies: 65% synthetic data, 2 real-data studies, 1 RCT (pre) [67].
  - "Predominantly simulated", safety endpoints "rarely addressed" [68].
  - RAG reviews report non-standardised evaluation [74].

**Contradicting evidence.** None on scarcity. On the absence claim, Scopus, WoS, IEEE, ACM and SDL were not searched, so a benchmark could exist unseen **[I]**. V2 leads on determinability benchmarks (ClinDet-Bench, "When to stop asking"; 03 §D) are unverified and could partly fill the NEED_MORE_INFO component.

**Strength.**
- "No benchmark labels all five statuses": **Insufficiently investigated** (an absence claim from a limited search).
- "Real-data, safety-focused evaluations are rare": **Strongly supported** ([40] and [68], peer-reviewed; [67] preprint).

**Still valid?** As a **methodological requirement**, yes. As a claimed research gap ("we are the first to label five statuses"), no.

**Change.** Reframe and merge G8 into G5. V2 proposed merging G8 into G1/G4. This file differs because the G8 evidence concerns evaluation practice, not model behaviour **[I]**.

**Relevance to the project.**
- SO2 must construct and validate a status-labelled test set (Chapter 1 §1.5.4), and this is justified.
- Real-data evaluation is **outside the project's feasible scope**: Chapter 1 excludes credentialed databases unless access is obtained, and the PhysioNet rules [36], [37] would require local models.

**Defensible formulation.** *None of the clinical benchmarks examined provides reference labels for all five decision statuses, and evaluations of LLM decision support on real patient data with safety endpoints remain rare; the project therefore has to construct and validate its own status-level reference standard, and its results will not speak to real-data performance.*

---

## G6. A citation is not support; verifiers are imperfect; revision only partly fixes errors

**Original statement.** A citation is not support; verifiers are imperfect; revision only partly fixes errors (P3/RQ2; first pass: well supported for the problem, partly for clinical verifier accuracy). The first pass's "34.7% fixed by revision" is withdrawn (UNVERIFIED; see 01 §3).

### G6a. Retrieved or cited sources often do not support the claims made

**Evidence [E].**
- SourceCheckup:
  - Journal version: 50–90% of responses not fully supported; about 30% of GPT-4o (Web Search) statements unsupported [17].
  - Preprint v1: GPT-4 (RAG) statement support 0.694; response-level support ~80% on MayoClinic vs ~30% on r/AskDocs [17].
- Retrieve-then-verify on RoB 2 assessments: only 60–65% of claims supported despite 90–98% binary decision accuracy (abstract) [75].
- ALCE, general domain: even the best models lacked complete citation support about 50% of the time on ELI5 [44].
- Almanac, preprint numbers: ChatGPT supported statements with correct sources only 56% of the time [69].
- Clinfo.ai: retrieval precision 0.162–0.224 and recall 0.052–0.064 [70].
- Retrieved evidence is also misused:
  - GPT-4o adopted incorrect retrieved content 60.8% of the time when its own prior was right [77].
  - Models endorsed most outdated guideline recommendations (pre) [79].
  - Contradictory passages lowered answer quality (pre) [78].
  - Models almost never recognised unhelpful retrieved examples (0.00–1.07%) (pre) [76].

**Contradicting evidence.** RAG improves accuracy in many settings: up to +18% [16] (numbers to be re-read); 43% → 99% after guideline reformatting [71]; F1 0.39 → 0.88 with KG-RAG [72]. That is accuracy, not support. Accuracy gains and support failures coexist **[I]**.

**Strength.** **Strongly supported** ([17], [44], [77], peer-reviewed; [75] abstract-level).

### G6b. Automated verifiers are imperfect, and their accuracy on clinical guideline claims is unknown

**Evidence [E].**
- Medical LLM judges:
  - 88.0% agreement with doctor consensus vs 85.2% inter-doctor agreement, on 284 pairs (preprint) [17].
  - VeriFact: 92.7% (sentences) and 88.8% (atomic claims) against clinician labels on LLM-written text; lower agreement on human-written text; "Not Supported" and "Not Addressed" poorly separated (pre) [82].
- Neither medical validation reports κ [17], [82].
- General-domain attribution:
  - Best fine-tuned macro-F1 78.5 in-distribution; 66% of errors come from insensitivity to fine-grained details such as numbers, dates and names [84].
- Verifier dependence: the same answers scored 31.96% vs 84.32% factuality depending on the verifier LLM [81].
- Small checkers match GPT-4-level judges on general benchmarks ([85], [93], [94]; abstract-level).

**Contradicting evidence.** Medical LLM-judge agreement matches or exceeds inter-clinician agreement in the two validations found [17], [82]. Verifiers are therefore not useless, but their validation sets are small and single-snapshot **[I]**.

**Strength.** **Partially supported** — the problem is shown, but on small, mostly preprint medical validations and none on guideline claims.

**Still valid?** Yes, split.

**Relevance to the project.** Direct: RQ2. The fine-grained-number error mode [84] matters most where thresholds and cut-offs live, which supports pairing an LLM verifier with deterministic rule checks (V1–V5 in the approved workflow) **[I]**.

**Defensible formulations.**
- **G6a.** *Retrieval and citation do not guarantee that cited sources support the claims made; support rates vary widely by model, question source and corpus.*
- **G6b.** *Automated claim–source verifiers approach inter-clinician agreement on small medical validation sets, but their accuracy on guideline-grounded clinical claims, their chance-corrected agreement and their minority-class ("unsupported") recall are unreported.*

---

## G7. A multi-agent advantage is not established under matched baselines

**Original statement.** A multi-agent advantage is not established under matched baselines (P4/RQ4; first pass: well supported that the question is open; partly that medicine lacks compute-matched studies).

**Relevant evidence — general domain, peer-reviewed [E].**
- At equal response counts, self-consistency beat multi-agent debate on GSM8K: 85.3 vs 83.2 at 6 responses, 88.2 vs 83.0 at 9 [88].
- Majority voting explains most debate gains; debate among homogeneous agents is a martingale [169].
- A single agent with strong prompts and demonstrations nearly matches multi-agent discussion [162].
- Debate does not reliably beat self-consistency or ensembling, including on MedQA [163].
- Sampling and voting alone scale with ensemble size [166]; self-consistency is the canonical extra-samples baseline [167].
- More calls can first help and then hurt [168].
- Simple baselines match complex agents at lower cost [175]; higher reasoning effort reduced accuracy in most HAL runs [176].

**General domain, preprints [E].**
- Single agents match or beat multi-agent systems at equal thinking-token budgets [22].
- Isolated self-correction beats homogeneous debate [24].
- A team equal in LLM calls did not beat a single frozen agent (+0.015, p = 0.80) [25].
- Across 260 configurations: +80.8% on decomposable tasks but −39% to −70% on sequential planning, and negative returns above about 45% single-agent accuracy [173].
- Debate "often fails to outperform" CoT and self-consistency [170]; debate can lower accuracy [171]; sycophancy drives disagreement collapse [172].

**Medical [E].**
- MedAgentBoard: multi-agent collaboration "does not consistently outperform advanced single LLMs" [19].
- MedChain: AutoGen 0.4084 below single-agent CoT 0.4189, and single-agent RAG 0.4704 above MDAgent+RAG 0.4190 (arXiv v2 Table 1) [20].
- TAGS: plain RAG beat MedAgents with DeepSeek-R1 [179].
- Preprints:
  - Agent frameworks were below CoT-SC on HARD subsets [55].
  - MedAgents (56.09) and MDAgents (50.29) scored below a single LLM (66.65) at about ten times the calls [99].
  - On real MIMIC-CDM cases, no significant diagnostic-accuracy advantage for multi-agent systems (52.9% win rate), though they won on information gathering and interpretation [65].
  - Collaboration often "favors conformity, not correction" (version conflict, see 09) [62].
- Reviews: no study compared multi-agent with single-agent systems (pre) [67].

**Contradicting (pro-multi-agent) evidence [E].**
- MDAgents best on 7 of 10 benchmarks, up to 4.2%, against baselines not matched for compute or retrieval [18].
- MedAgents roughly tied few-shot CoT+SC (86.7 vs 85.4) [39].
- MAC beat single-model baselines "with higher performance and more output tokens" [52].
- DeepRare reached Recall@1 57.18% against other methods, not matched single agents [59].
- MediHive scored +7.3 points over a self-consistency single agent with compute not reported (status UNVERIFIED) [178].
- Mixed-vendor teams beat the best single LLM, but single-vendor teams sometimes lost (pre) [177].
- "Multi-agent AI teaming further improved generalist models" (pre, abstract) [42].
- MAI-DxO, same model with vs without orchestration (pre) [54].
- Real MDT data: multi-agent systems "better approximate" consensus [57].
- Gains appear mainly against weak baselines, with heterogeneous models, on decomposable tasks, or without compute matching [I].

**Nuance that must be preserved.** The evidence does **not** show that multi-agent systems are worse. It shows that their reported advantages are not established under fair comparison, that part of the advantage is plausibly extra computation, and that structure can help in specific conditions (decomposable tasks, heterogeneous models, centralised verification that limits error amplification [173]). The proposed framework is role-specialised, uses one backbone and has no debate, so any benefit would have to come from structure, verification and deterministic rules — a hypothesis, not an assumption **[I]**.

**Strength.**
- That the advantage is not established and the question is open: **Strongly supported** (multiple peer-reviewed sources in both domains).
- That no medical study uses tool-, retrieval- and token-matched arms: **Insufficiently investigated** (none found in any stream; an absence claim from a limited search).
- The dropped [23] is not needed.

**Still valid?** Yes.

**Change.** Retain, with the nuance above.

**Relevance to the project.** The core justification for RQ4. A null result would be consistent with the literature and informative (Chapter 1 §1.3).

**Defensible formulation.** *Whether a multi-agent architecture improves clinically relevant outcomes over a single agent given the same model, tools, retrieval and computational budget remains unresolved: general-domain evidence attributes much of the reported multi-agent gain to additional sampling, and the medical comparisons found do not match compute.*

---

## G8. Few safety-focused evaluations on real data

**Merged into G5** (see above). The real-data component is outside the project's feasible scope; the safety-focus component is reflected in the RQ1 metric design (07).

---

## G9. Physician + AI does not automatically improve decisions; automation bias

**Original statement.** Physician + AI does not automatically improve decisions; automation bias (first pass: well supported).

**Relevant evidence [E].**
- LLM access did not improve diagnostic reasoning (76% vs 74%, P = .60) [11].
- Management reasoning improved by 6.5 points, but physicians with GPT-4 (43.0%) were no better than GPT-4 alone (43.7%) [121].
- Clinicians assisted by AMIE (51.7%) stayed below AMIE alone (59.1%) [155].
- A GPT-4 second opinion did not improve untrained doctors' triage (κ 0.70 vs 0.68) [116].
- Lay users with LLMs did worse than the LLM alone [119].
- Deliberately erroneous suggestions lowered AI-trained physicians' reasoning scores by 14.0 points (pre) [122].
- Pre-LLM evidence:
  - Automation bias occurs consistently, with known mediators (abstract level) [4]; [5] has not been read.
  - Override rates of 49–96% [2] and 95.2% locally [123].

**Contradicting evidence [E].**
- Gains over physicians alone in [121].
- A 16% relative reduction in diagnostic errors in a real-world, unrandomised deployment (pre, industry authors) [156].
- AI assistance helped physicians in the NOHARM RCT (pre) [42].
- Score gains after an informed-AI-use course, without a control arm [137].

Human + AI can beat humans alone, but it rarely beats AI alone, and erroneous AI output passes through **[I]**.

**Guidance [G].** Human oversight and automation-bias awareness appear in [139] (automation bias defined; HCP must be able to independently review the basis), [140], [141] and [138] (evaluate trust and automation bias). This is guidance, not evidence of effect.

**Strength.** **Strongly supported.**

**Still valid?** Yes, as context.

**Change.** Retain as contextual; strip any implication that the "physician decides" design is itself a safety mechanism.

**Relevance to the project.** Contextual. It justifies acting on the output *before* it reaches the physician (statuses, caveats, verification). Testing user effects is **outside scope** (offline evaluation only; Chapter 1 §1.5.5).

**Defensible formulation.** *Placing a physician in the loop does not by itself neutralise LLM errors: assisted clinicians rarely outperform the model alone, and erroneous suggestions propagate into clinicians' decisions. Safeguards therefore have to act on the system's output before it reaches the clinician.*

---

## G10. A deterministic decision core combined with LLM agents is under-evaluated — given the most depth

**Original statement.** A deterministic decision core combined with LLM agents (neuro-symbolic CDS) is under-evaluated (P4/RQ4; first pass: "not supported (insufficient search)"; do not claim novelty).

### G10.1 What the second stage found: prior art

The safety-hybrid stream searched this area directly (KQ2 and the KQ2b depth pass). The table lists the systems that already pair deterministic logic with LLMs in clinical or medical decision tasks.

| ID | System | Status | Deterministic component | LLM role | Multi-status / abstain? | Baseline and evaluation | Key verified finding (version) | Main limitation |
|---|---|---|---|---|---|---|---|---|
| [99] | MedDEx | Preprint | Rule executor computing derived values (e.g., AJCC TNM) and traversing a guideline decision graph | Extracts condition values; answers **restricted to executor options** | No | Single LLM, MA-RAG, MedAgents, MDAgents; reports calls and latency | MEGA-CDP agreement 96.29 vs 83.17 (Qwen3-8B); scenario routing 79.9% vs 59.5% for best prompting; MedGUIDE gap < 0.5 points; 2.0 calls vs 20.7 for MedAgents (arXiv) | Rule packs drafted with coding assistants and author-checked; best TNM accuracy 30.30% |
| [106] | EndoGov | Preprint | Hard-path rules the LLM "does not have authority over"; post-hoc deterministic validator; 12 executable rules in a guideline KG | Tier-1 specialist agents; LLM chair below a confidence threshold | No formal abstain; referral simulated only | GPT-4o direct; GPT-4o + post-hoc rules; **rules only**; rules + logistic regression | Accuracy 0.943; GPT-4o 0.460 (C-LVR 17.3%); GPT-4o + rules 0.529 (C-LVR 0.0%); **rules only 0.800** (arXiv) | Guideline-derived external labels (partial circularity); hard/soft split reported inconsistently |
| [98] | CDR-Agent | Preprint | Rule selection without an LLM; deterministic Python executes 15 trauma CDRs | Extracts variables; **missing variables default to "negative"** | No | GPT-4o given all CDR text | Synthetic: exact match 0.983 vs 0.420. Real notes (CDR-Bench, 144): F1 0.592 vs **0.608 (baseline higher)**, sensitivity 0.683 vs **0.936** (arXiv) | Negative imputation of missing variables; GPT-4o-inferred labels |
| [107] | MedDM | Preprint | Deterministic traversal of 1,202 guideline trees | Answers each node Yes / No / "**Unable to determine**", which triggers a follow-up question | Has a NEED_MORE_INFO-like branch | **None** | No clinical evaluation (only flowchart-detection accuracy) | Unevaluated |
| [111] | Polaris | Industry preprint | **Deterministic, imperative orchestration**; code harness parses structured outputs | Primary LLM plus specialist safety agents, including Human Intervention escalation | Escalation agent | Nurses and physicians posing as patients; GPT-4 and LLaMA-2 on components | Developer reports parity with nurses; exact numbers not in the portion read (~40%) | Patient-facing, non-diagnostic; partial read |
| [109] | Xie & Du | Preprint | **Z3 SAT/SMT** checks formalised rules for conflicts | Formalises guideline recommendations into typed predicates | No | GPT-5, DeepSeek-V3.1 | Conflict-detection F1 0.861 vs 0.298 vs 0.148 (arXiv) | Formalisation 80.1% exact-match; gold partly from pipeline output |
| [110] | MedRule-KG | Preprint | Post-hoc symbolic verifier **overrides** the LLM label | Reasoning with a small KG | No | CoT; CoT + KG | Exact match 0.767 → 0.900 → 1.000 (90 examples) | **Circular by construction** (labels from the same rules) |
| [104] | Prenosil *et al.* | Peer-reviewed journal | Prolog rule system checks extracted facts against rules and study criteria | GPT-4 extracts facts | No | GPT-4 alone; physicians | Inclusion F1: GPT-4 0.63, neuro-symbolic 1.00, physicians 1.00 | Single centre; reference partly built from AI outputs |
| [96] | AgentMD | Peer-reviewed journal (abstract read) | 2,164 executable clinical calculators | Selects and applies calculators | No | GPT-4 | Risk-prediction accuracy 87.7% vs 40.9% | Full text not read |
| [97] | Goodell *et al.* | Peer-reviewed journal (abstract read) | Task-specific calculator tools (OpenMedCalc) | Calls tools | No | Unaided LLMs | Incorrect responses 64% → 4.8% (GPT-based), 88% → 16% (LLaMa-based) | Abstract only |
| [100] | Oniani *et al.* | Preprint (ICHI 2024 unverified) | Binary decision tree from a COVID-19 guideline | Traverses yes/no nodes | No | Zero-shot, CoT | GPT-4 decision tree best automatically, but ranked lowest by two physicians | 39 synthetic patients |
| [101] | Xu *et al.* | Peer-reviewed workshop | Guideline graph linked to HPO/Orphanet ontologies | Reasons over the graph | No | Baseline, RAG, markdown + CoT | Graph approach best (0.662–0.698) | 20 synthetic cases; preliminary |
| [108] | MedGuideX | Preprint | 2,793 executable guideline functions used as **training rewards** | Learns the logic (RL) | No | RAG, few-shot, CPGPrompt, fine-tuning | 58.77 vs 53.29 average (arXiv) | Logic trained in, not executed at inference |
| [102] | Sivasothy *et al.* | Peer-reviewed journal (abstract) | Clinical rule set (PiMS) as reference | LLMs **generate** rules | No | — | LLMs "limited in reproducing clinical rule sets" | Abstract only |
| [103], [113], [61] | DR.KNOWS; KARE; KG4Diagnosis | Peer-reviewed | Knowledge-graph paths or communities | Reasoning with KG context | No | Prompt-only; leading models | DR.KNOWS: CUI-F up, ROUGE-L down for zero-shot, omission difference n.s.; KARE gains up to 15.0%; KG4Diagnosis: no evaluation in abstract | KG ≠ deterministic decision core |
| [112], [114], [105] | NEURON; Medi-Gemma; Hakim *et al.* | Preprints / peer-reviewed (Hakim) | Threshold statuses; deterministic router and banned-phrase verifier; vocabulary-check guardrails | Explanations; RAG answers; fine-tuned extraction | No | NEURON: XGBoost; Medi-Gemma: **none**; Hakim: no numbers in abstract | NEURON AUC 0.73 → 0.77; LLM still hallucinated drug use | Medi-Gemma has no quantitative evaluation |
| [66], [56], [95] | ConfAgents; TAO; CoDoC | Preprints / peer-reviewed (CoDoC) | Conformal gate for escalation; tiered escalation with human handoff; learned deferral | Multi-agent collaboration; agents output risk levels | Escalation, not abstention status | MDAgents, MedAgents; safety benchmarks; double reading | ConfAgents 80.21% at 9.11 s (internally inconsistent with 77.00%); TAO alone 40% vs unaided doctors 51.8% on 20 cases; CoDoC 25% fewer false positives at equal false-negative rate | Escalation decisions not scored against a reference |

V2 lists further leads that were not verified: C-Mind, PainNS-Prove, a 21-study systematic review of neuro-symbolic LLMs in clinical medicine, CPGPrompt and Guideline2Graph (03, §D). A systematic review of 21 neuro-symbolic clinical LLM studies, if confirmed, would on its own refute any "under-explored" claim **[I]**.

### G10.2 Contradicting and qualifying evidence

1. **Rules alone can beat LLM-centred pipelines on rule-defined tasks [E].** EndoGov: rules only 0.800 vs GPT-4o 0.460 [106]. MedDEx: executor 79.9% vs best prompting 59.5% [99]. This challenges the LLM premise as well as the multi-agent premise for packs whose logic is fully encodable.
2. **Deterministic layers remove violations without fixing accuracy [E].** GPT-4o + post-hoc rules cut guideline violations from 17.3% to 0.0%, but accuracy rose only from 0.460 to 0.529 [106]. "Violation or unsafe rate" and "decision quality" are separate outcomes.
3. **The extraction step is the weak link [E].** CDR-Agent lost sensitivity on real notes because missing variables defaulted to negative [98]. DR.KNOWS models ignored correct paths [103]. Prenosil's gain came from rules catching extraction errors [104]. Formalisation accuracy was only 80.1% [109].
4. **Gains shrink on real notes and realistic benchmarks [E]**: [98] on CDR-Bench; [99] on MedGUIDE.
5. **Circular validation is common [E]**: labels derived from the same rules or pipeline in [110], [109], [106] (external set) and [108] (synthetic QA).
6. **A claim made in the structured notes is contradicted [I].** The clinical-MAS stream concluded that "a deterministic state-machine orchestrator with a deterministic decision core is not represented". That was a search artefact: the safety-hybrid stream found deterministic orchestration (Polaris [111]) and deterministic governance over multi-agent LLMs (EndoGov [106]).
7. **Search limits cut against novelty, not for it [I].** IEEE Xplore and ACM (where venues such as ICHI and CHASE publish, cf. [100], [112]) were not searched; more prior art is likely, not less.

### G10.3 Verdict on G10

- **As a novelty claim ("deterministic core + LLM agents is under-explored"): Not supported.** The pattern "LLM extracts; deterministic code computes, traverses, checks or overrides" recurs across at least ten independent groups ([96]–[100], [104], [106], [107], [109], [110], [111]).
- **Remove** G10 as worded. V2 reached the same conclusion.
- **What does not appear in any verified prior system** (safety stream, KQ2b), which defines what is left:
  - (i) multi-status safety outputs (NEED_MORE_INFO, ESCALATE_NOW, ABSTAIN) **evaluated as outputs** — MedDM has the branch but no evaluation [107]; EndoGov's referral is simulated [106];
  - (ii) a robustness test of the ranking across plausible ranges of missing values — none found; CDR-Agent's negative imputation is the opposite design [98];
  - (iii) claim-to-source verification combined with a deterministic core — none found;
  - (iv) comparison against **rules-only** *and* tool-, retrieval- and compute-matched single-LLM baselines **on safety metrics** — EndoGov has a rules-only arm and MedDEx reports calls, but neither matches tools, retrieval and compute, and neither reports unsafe-recommendation or escalation outcomes;
  - (v) reference labels independent of the rule packs — commonly violated.
- Each of (i)–(v) is an absence claim from a limited search. Each is therefore **Insufficiently investigated** on its own. They define a positioning, not a discovery.

### G10.4 Defensible narrower formulation (G10′)

**G10′.** *Prior work establishes that pairing LLM extraction with deterministic execution of computable clinical logic reduces rule violations and improves accuracy on rule-defined tasks, but these gains shrink on real notes, depend on the extraction step and are often measured against labels derived from the same rules. In the studies found, no hybrid deterministic–LLM system was evaluated on safety-oriented, multi-status outputs (including requests for information, escalation and abstention) against both a rules-only baseline and a single-LLM baseline matched for tools, retrieval and computational budget, using reference labels independent of the rules.*

**Rating of G10′:** **Partially supported.** The first sentence rests mostly on preprints plus [104], [96] and [97]. The second sentence is an absence claim (Insufficiently investigated).

**What Chapter 2 may claim.** That the project *positions* its contribution as a controlled, safety-oriented evaluation of an established design pattern, extended with multi-status outputs, missing-value robustness and claim verification.

**What it must not claim.** That the architecture is new; that it is the first neuro-symbolic or hybrid CDS; or that deterministic cores are under-explored.

**Relevance to the project.** This is the most defensible positioning for SO1 and SO5. It changes the methodology: add a rules-only baseline (SO4) and use pack-independent labels (SO2). See 07.

---

## G11 (new). Verifier error propagation; removed versus repaired claims

**Statement.** The verifier is itself an error source whose false positives and false negatives propagate into the decision status, and the effect of a verify-and-revise loop on unsupported claims has not been measured in clinical settings.

**Relevant evidence.**
- Verifiers err [E]:
  - error modes in [84] (66% fine-grained), [82] (Not Supported vs Not Addressed; omissions undetectable) and [81] (verifier-dependent scores, 31.96% vs 84.32%);
  - incorrect verification is 9.10% and no or incomplete verification 8.20% of multi-agent failure traces [21].
- Self-correction without external feedback fails or harms (CommonSenseQA 75.8 → 41.8) [88]; it works only with reliable external feedback [89].
- Error propagation:
  - Independent agents amplify errors 17.2× against 4.4× under centralised coordination (pre) [173].
  - Unsupported observations propagate downstream (pre; version conflict) [62].
  - TAO absorbs 16.9–24.3% of individual agent errors (pre) [56].
- Removed vs repaired:
  - V2 reports that SourceCleanup removed 34.7% of unsupported statements and that 85.7% of modified statements became supported [17]. UNVERIFIED; illustrative only.
  - No medical study reports unsupported-claim rates before and after a claim-to-source revise loop, and none reports whether a second round introduces new unsupported claims (RAG stream, Q4).

**Contradicting evidence.** External, source-based verification is the condition under which correction does work [89]; CoVe reduces hallucination in general-domain tasks [90].

**Strength.**
- That verifiers make consequential errors: **Moderately supported** (peer-reviewed general-domain evidence plus medical preprints).
- How those errors propagate in a CDS pipeline, and the removed/repaired split: **Insufficiently investigated** (V2 agrees).

**Relevance to the project.** Direct. In the approved workflow, verification "fails twice" → ABSTAIN. A verifier false positive therefore produces an unnecessary ABSTAIN; a false negative passes an unsupported claim to the physician. RQ2 must measure both and must distinguish claims removed from claims repaired.

**Defensible formulation.** *Because a claim-to-source verifier both filters and triggers decisions, its false-positive and false-negative errors propagate into the system's status; the size of this effect, and whether bounded revision repairs unsupported claims or merely removes them, has not been measured for clinical decision support.*

---

## G12 (new). Benchmark and reference-label validity

**Statement.** Reported performance depends on reference labels whose validity is often untested or circular.

**Relevant evidence [E].**
- Circular labels in hybrid studies: [110], [109], [106], [108].
- Expert agreement on Arabic MCQ labels was low (κ 0.152–0.555), and an LLM-as-judge aligned poorly with experts (pre) [132].
- LLM-jury agreement with clinicians was ICC 0.47, against 0.43 between clinicians (arXiv v2) [14].
- ALCE automatic–human agreement: κ 0.698 for citation recall, 0.525 for precision [44].
- Human-written text yielded lower clinician–clinician agreement (66.6%) (pre) [82].
- TAO's clinician raters disagreed on safety confidence (ICC −0.101) (pre) [56].
- Professional triage raters reached κ 0.91 [116], which shows high agreement is achievable on well-defined scales.
- Developer-run CDSS trials succeeded in 74% vs 28% otherwise [147].
- The MedCalc-Bench label audit (arXiv 2603.02222) is a V2 lead only.

**Contradicting evidence.** None against the caution itself.

**Strength.** **Moderately supported** (consistent across independent sources; several are preprints).

**Relevance to the project.** It changes the method. Chapter 1 already proposes pack-independent test labels and two-rater claim-support labels with reported agreement (§1.5.4). The literature makes those proposals necessary rather than optional, and adds: report κ, not raw agreement, and report rule-decided outcomes separately (as Chapter 1 does).

**Defensible formulation.** *Reference labels in LLM clinical evaluations are frequently derived from the same rules or models under test, or validated only by raw agreement on small samples; evaluation results are therefore only as credible as an independent, chance-corrected validation of their labels.*

---

## G13 (new, contextual). Saudi and GCC evidence on LLM-based CDS

**Statement.** There is little regional evidence on the performance of LLM-based decision support in Saudi or GCC clinical settings.

**Relevant evidence [E].**
- The local CDSS log study found 95.2% alert override [123].
- Clinician surveys report interest alongside concerns about accuracy and safety and an expectation of human oversight [124], [125], [126].
- Small single-model accuracy studies found omitted or incorrect dosing and guideline details [127] (Cureus, low assurance), [128] (possible duplicate publication), [129], [130].
- An Arabic–English performance gap is largest for small and medical-tuned open models: [133] (workshop), [135] (pre); MedAraBench [132] (pre); [134] (pre); [136] (pre, non-GCC).
- Dialect handling is unreliable [131].

**Guidance [G].**
- SFDA MDS-G010 v1.0 predates LLMs and does not address CDS carve-outs or generative AI [138].
- SDAIA texts were reached only through secondary sources [143]–[145]; Kuwait MOH guidance through news only [146].

**Contradicting evidence.** None. Note, however, that the "no regional LLM-CDS evaluation" claim was made **without searching SDL**.

**Strength.** As an absence claim: **Insufficiently investigated**. As context, the available evidence is **Moderately supported**: one strong local log study [123], and the rest surveys or small studies.

**Relevance to the project.** Contextual only. The prototype is English-only (Chapter 1 A3), so the Arabic and dialect evidence is **outside the project's scope**. It may justify a "future work" note and the specificity of ESCALATE_NOW (alert fatigue, [123]). Regulatory documents describe design expectations; they are not evidence of compliance.

**Defensible formulation.** *In the sources reached (SDL not searched), regional evidence consists mainly of a large rule-based CDSS alert-override study, clinician attitude surveys, small single-model accuracy studies and Arabic multiple-choice benchmarks; no evaluation of LLM-based decision support on Saudi clinical data was found.*

---

## Notes on the reconciliation with V2

V2's proposed ratings (key-findings table) agree with this file on G1, G3, G6 (split), G7, G9, G10 (not supported as novelty, replaced by G10′), G11 and G12. The differences:

- **G2:** V2 "Moderately supported; narrow to framing sensitivity". This file uses Moderately for the phenomenon but keeps order effects, because [6] quantifies them.
- **G4:** V2 "Partially supported; contextual until triage studies verified". This file rates the bidirectional-error claim Moderately, because three peer-reviewed studies ([115], [116], [119]) now replace the unlocatable [32] and [33].
- **G5:** V2 "Insufficiently investigated; methodology requirement". Agreed for the absence claim; the merged scarcity-of-real-data claim is Strongly supported.
- **G8:** V2 merges into G1/G4; this file merges into G5 (reason given above).
- **G9:** V2 "Strongly supported; contextual only". Agreed.
- **G13:** not in V2.
