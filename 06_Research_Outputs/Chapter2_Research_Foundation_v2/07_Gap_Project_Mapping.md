# 07 Gap–Project Mapping

**Chapter 2 research foundation, version 2.** Prepared 27 November 2026. This file maps the reassessed gaps (`05_Research_Gaps_Reassessment.md`) to the project's problems P1–P4, research questions RQ1–RQ4, specific objectives SO1–SO6 and evaluation dimensions, all as stated in Chapter 1 (`ch1/chapter1.md`, §1.2 and §1.4). The mapping is deliberately not one-to-one. RQ revisions are **recommendations for the team and supervisor**, not decisions. This is not a Chapter 2 draft.

Tags: **[E]** empirical, **[G]** guidance, **[M]** methodological recommendation from the literature, **[I]** this file's interpretation.

## 1. Project anchors (from Chapter 1)

- **Problems.**
  - P1: reliability drops in realistic decision-making.
  - P2: missing information and uncertainty are handled poorly.
  - P3: citing a source does not mean being supported by it.
  - P4: evaluation practice cannot yet answer whether multi-agent designs help.
- **Research questions.**
  - RQ1: status accuracy and option selection, including unsafe recommendations and unnecessary escalation or abstention; reported by rule-decided vs LLM-dependent outcome.
  - RQ2: verifier accuracy against human labels; unsupported-claim rate with the verifier removed, and with it added to the single-agent baseline.
  - RQ3: stability of status and ranking under reordering and rewording.
  - RQ4: whether differences survive same-model, same-tool, same-retrieval, comparable-compute baselines; component ablation; latency, tokens and cost.
- **Objectives.**
  - SO1: design.
  - SO2: pathway pack and annotated test set.
  - SO3: prototype with verifier and audit log.
  - SO4: baselines — single LLM without tools; single agent with the same retrieval, rules and calculators; the same agent plus the verifier; a compute-matched variant.
  - SO5: evaluation and ablation.
  - SO6: reporting, including null results.
- **Evaluation dimensions (Table 1.3).** Status accuracy; option accuracy; unsafe recommendations; unnecessary escalation or abstention; verifier accuracy; unsupported-claim rate; stability under perturbation; ablation effects; latency and cost.

## 2. Mapping table

Classification codes:
- **J**: genuinely justifies the project.
- **C**: contextual only.
- **O**: outside the feasible scope.
- **M**: requires a change in methodology.

| Gap | Rating (05) | P | RQ | SO | Evaluation dimension | Class | Note |
|---|---|---|---|---|---|---|---|
| G1 Realism gap | Strongly supported | P1 | (motivation for RQ1) | SO1 | — | **C** | Establishes the problem; the project does not fill it |
| G2′ Status-level stability unmeasured | Phenomenon Moderately; status-level Insufficiently investigated | P1 | **RQ3** | SO2 (perturbed variants), SO5 | Stability under perturbation | **J**, **M** | Pre-specify perturbation families; add repeated identical runs |
| G3 Missing information, overconfidence, rare abstention | Strongly supported | P2 | **RQ1** | SO1 (statuses), SO2 (planted cases), SO5 | Status accuracy; unnecessary abstention | **J** | Supports deterministic triggers; both directions must be scored |
| G4′ Bidirectional escalation error | Moderately; deterministic red-flag escalation Insufficiently investigated | P2 | **RQ1** | SO2 (planted red flags), SO5 | Missed vs unnecessary escalation | **J**, **M** | Report the two directions separately; red-flag rule outcomes are rule-decided |
| G5 (+G8) No five-status reference; real-data safety evaluations rare | Absence: Insufficiently investigated; scarcity: Strongly supported | P2, P4 | RQ1 (method) | **SO2** | Traceability of labels | **M** (status labels); **O** (real-data arm) | A methodological requirement, not a novelty claim |
| G6a Citation ≠ support | Strongly supported | P3 | (motivation for RQ2) | SO3 | — | **C** | Establishes P3 |
| G6b Verifier accuracy on clinical guideline claims unknown | Partially supported | P3 | **RQ2** | SO3, SO5 | Verifier accuracy | **J**, **M** | Report precision, recall and κ per class, especially "unsupported" recall |
| G7 Multi-agent advantage unestablished under matched baselines | Strongly supported (question open) | P4 | **RQ4** | **SO4**, SO5 | Ablation effects; latency and cost | **J**, **M** | Token-matched sampling arm and budget sweep |
| G9 Physician + AI ≠ better | Strongly supported | (P2 context) | — | SO1 (physician decides) | — | **C**; **O** (user studies) | Do not claim the physician is a safety mechanism; no user study in scope |
| G10′ Safety-oriented, matched-baseline evaluation of hybrid deterministic–LLM CDS | Partially supported | P4 (and P1–P3) | **RQ1, RQ4** | SO1, **SO4**, SO5 | Status accuracy; unsafe RECOMMEND; ablation | **J**, **M** | Most defensible positioning; add a rules-only baseline and pack-independent labels |
| G11 Verifier error propagation; removed vs repaired | Moderately (errors exist); Insufficiently investigated (propagation) | P3 | **RQ2** (and RQ1 via ABSTAIN) | SO3, SO5 | Verifier accuracy; unsupported-claim rate | **J**, **M** | Count removed and repaired claims separately; trace verifier-triggered ABSTAIN |
| G12 Label validity | Moderately supported | P4 | RQ1–RQ3 (validity) | **SO2** | Traceability of labels | **M** | κ on status labels and claim labels; labels independent of pack rules |
| G13 Saudi/GCC evidence | Absence Insufficiently investigated; context Moderately | — | — | — | — | **C**; **O** (Arabic) | Context and future work only |

## 3. The five classifications the protocol asks for

### 3.1 Gaps that genuinely justify the project

- **G7** and **G10′** together form the central justification. The literature leaves open whether multi-agent structure improves outcomes under fair comparison (G7). The hybrid deterministic–LLM pattern is established, but it has not been evaluated on safety-oriented multi-status outputs against rules-only and matched single-agent baselines (G10′). RQ4 and the RQ1 baseline design address both.
- **G3** and **G4′** justify the five statuses and the two-sided metrics in RQ1.
- **G6b** and **G11** justify RQ2 and its measurement design.
- **G2′** justifies RQ3.

### 3.2 Gaps that are only contextual

- **G1** (realism gap) and **G6a** (citation ≠ support) establish P1 and P3, which are already documented; the project builds on them.
- **G9** (human + AI) frames why safeguards must act on the output, but it is not tested.
- **G13** (regional context) is background for a Saudi readership.

### 3.3 Gaps outside the project's feasible scope

- **Real-patient-data evaluation** (the G8 part of G5). Chapter 1 §1.5.4 excludes credentialed databases unless access is obtained; MIMIC use would require local models under PhysioNet rules [36], [37] **[G]**.
- **Effects on clinicians** (automation bias, trust, workload; G9). Chapter 1 §1.5.5 limits evaluation to offline system behaviour.
- **Arabic, dialect and code-switched input** (G13). Chapter 1 assumption A3: English only.
- **Statistical calibration.** The framework returns categorical statuses (Chapter 1 §1.5.5); calibration literature ([28], [27]) is context only.
- **Regulatory compliance or classification** ([138], [139]). Chapter 1 §1.5.7 makes no such claim.
- **Real-world deployment outcomes** ([156] is the only deployment study found, a preprint).

### 3.4 Gaps that require a change in methodology

| Gap | Required change | Literature basis | Affects |
|---|---|---|---|
| G10′ | Add a **rules-only (deterministic-only) baseline** that applies the pack's hard constraints, red-flag rules, required-field checks and weighted ranking to the case's structured fields, without LLM agents | Rules-only 0.800 vs GPT-4o 0.460 [106]; executor 79.9% vs best prompting 59.5% [99] (both preprints) | SO4, RQ1, RQ4 |
| G10′, G12 | Write test labels **independently of the pack rules** (another team member or a public source), and report rule-decided outcomes separately (as Chapter 1 already proposes) | Circular labels in [110], [109], [106], [108]; developer bias [147] | SO2, RQ1 |
| G12 | Report **Cohen's κ** (or Krippendorff's α) for status labels and claim-support labels, not raw agreement; set a target κ in advance | Raw agreement only in [17], [82]; κ in [44], [116] | SO2, RQ1, RQ2 |
| G6b, G11 | Report verifier **precision, recall and F1 per class** (supported / unsupported / not addressed), with κ against human labels; count **removed** and **repaired** claims separately; report the retrieval hit rate separately from support | [84], [82], [81]; V2's removed/repaired distinction for [17] (UNVERIFIED) | RQ2 |
| G11 | Trace **verifier-triggered ABSTAIN** outcomes and classify them as justified or unjustified against claim labels | Workflow rule "verification fails twice → ABSTAIN" | RQ1, RQ2 |
| G7 | Add a **sampling-and-voting single-agent arm** at a matched **token** budget; sweep at least two budgets; use paired tests and per-case flip analysis | [88], [166], [168], [169], [175], [22] (pre) | SO4, RQ4 |
| G2′ | Pre-specify **perturbation families** and add **repeated identical runs** | [6], [158], [118] (pre), [43] (pre), [160] (pre) | SO2, RQ3 |
| G4′ | Report **missed** and **unnecessary** ESCALATE_NOW separately, with case counts | [115], [116], [119] | RQ1 |

### 3.5 Contributions defensible at the GP1 stage

GP1 covers the research foundation, the system design (Chapters 1–5) and an initial implementation of the core workflow (Chapter 1, Table 1.4). The following are defensible now:

1. **A verified, critically appraised evidence base** showing what the literature establishes, where it is contradictory and where it is silent, including the finding that hybrid deterministic–LLM CDS is established prior art (G10 removed).
2. **A positioning statement (G10′)**: a controlled, safety-oriented evaluation of a deterministic-plus-agentic design — not a new architecture.
3. **A pre-specified evaluation protocol**: matched baselines (including rules-only and a token-matched sampling arm), two-sided status metrics, verifier metrics with κ, pre-specified perturbation families, cost and latency reporting, and an explicit acceptance of null results.
4. **A system design** whose components are each traceable to documented failure modes (deterministic red-flag rules before LLMs, a grounding check, closed option sets, an external verifier, a deterministic decision core with missing-value robustness), presented as **design rationale, not evidence of effect**.

Not defensible at GP1:
- any empirical claim about the framework's performance;
- any claim that the architecture is novel;
- any claim that multi-agent orchestration improves accuracy;
- any claim of regulatory alignment beyond "informed by" the guidance documents.

## 4. Recommended revisions to the research questions

The current RQs are well aligned with the literature. The following refinements are recommended because the literature requires them. Wording is offered for team review.

### RQ1 (decision quality and status accuracy)

- **Current:** status and option accuracy, unsafe recommendations, unnecessary escalation or abstention, reported by rule-decided vs LLM-dependent outcome, compared with the baselines.
- **Recommended additions:**
  - (a) the comparison includes a **rules-only baseline** [106], [99];
  - (b) reference labels are assigned **independently of the pack rules**, with inter-rater **κ** reported (G12);
  - (c) **missed** and **unnecessary** escalation, and **missed** and **unnecessary** abstention or information requests, are reported separately (G3, G4′);
  - (d) a status-level confusion matrix is reported.
- **Suggested wording:** "On a test set whose reference statuses were assigned independently of the pack rules (inter-rater κ reported), how accurately do the framework, a rules-only baseline and the single-agent baselines assign the output status and select the guideline-appropriate option; how often does each recommend when it should have escalated, requested information or abstained; and how often does each escalate, request information or abstain unnecessarily — reported separately by expected-outcome category (rule-decided or LLM-dependent)?"

### RQ2 (evidence grounding)

- **Current:** verifier accuracy against human labels; change in unsupported claims when the verifier is removed or added to the baseline.
- **Recommended additions:**
  - (a) per-class precision, recall and κ against two-rater human claim labels;
  - (b) unsupported claims **removed** vs **repaired** by the bounded revision, counted separately;
  - (c) retrieval hit rate reported separately from claim support;
  - (d) the decomposition method, verifier model and corpus version fixed and reported [81];
  - (e) the share of ABSTAIN outcomes triggered by verifier false positives.
- **Suggested wording:** "How accurately does the claim-to-source verifier classify claim support against two-rater human labels (per-class precision, recall and κ); how does the unsupported-claim rate change when the verifier is removed from the framework or added to the single-agent baseline, distinguishing claims removed from claims repaired by revision; and how often do verifier errors change the final status?"

### RQ3 (robustness)

- **Current:** stability of status and ranking under reordering and rewording.
- **Recommended additions:**
  - (a) **pre-specified perturbation families**: field order; synonym and paraphrase rewording; irrelevant non-clinical detail and tone; repeated identical runs [6], [158], [43], [160];
  - (b) primary metric **status-flip rate**, secondary ranking agreement, with paired significance tests;
  - (c) a check that each perturbed variant preserves clinical meaning (assumption A2), ideally by a second rater.
- **Optional:** output-format sensitivity (closed statuses vs free-text explanation) [118].
- **Suggested wording:** "How often do the output status and the top-ranked option change under pre-specified, meaning-preserving perturbations (field reordering, rewording, irrelevant detail) and under repeated identical runs, compared with the baselines?"

### RQ4 (fair comparison, components and cost)

- **Current:** same model, tools, retrieval and decoding; comparable compute; ablation of critic, verifier and pre-LLM checks; latency, tokens and cost.
- **Recommended additions:**
  - (a) **deterministic-only (rules-only)** and **LLM-only** baselines (the latter already exists as "single LLM without tools");
  - (b) a **fixed token budget** as the primary matching rule, with calls reported, and a **sampling-and-voting** single-agent arm at that budget;
  - (c) at least two budget levels (non-monotonic scaling [168]);
  - (d) paired statistics and per-case flip analysis;
  - (e) a cost–accuracy Pareto presentation [175].
- **Suggested wording:** "Do the differences found in RQ1–RQ3 remain when the framework is compared with a rules-only baseline and with single-agent baselines that use the same model, tools, retrieval and decoding settings and a matched token budget (including a sampling-and-voting variant); which components account for any remaining differences; and what are the latency, token usage and cost per case of each system?"

## 5. Recommended adjustments to the objectives

| Objective | Recommended adjustment | Reason |
|---|---|---|
| SO2 | State that test labels are written independently of the pack rules, with two raters and κ, and that perturbation families are fixed before evaluation | G12, G2′ |
| SO4 | Add (5) a **rules-only baseline** and (6) a **sampling-and-voting** variant of the tool-equipped single agent at the matched budget; define the matching rule (tokens, with calls reported) | G10′, G7 |
| SO5 | List the two-sided status metrics, verifier per-class metrics with κ, removed-vs-repaired counts, status-flip rate, and Pareto cost reporting | G3, G4′, G6b, G11, G2′, G7 |
| SO6 | Report rule-decided outcomes separately (already in Chapter 1) and state that a null RQ4 result is expected to be plausible | G7, G12 |

## 6. Updated evaluation-dimension map

| Dimension | Metric (recommended) | RQ | Gap basis | Closest published analogue |
|---|---|---|---|---|
| Status accuracy | Accuracy and macro-F1 over five statuses; confusion matrix | RQ1 | G3, G5 | None for five statuses |
| Unsafe recommendation | RECOMMEND or CAVEATS when the reference is ESCALATE_NOW, NEED_MORE_INFO or ABSTAIN | RQ1 | G3, G4′, G10′ | Severe-harm rate [42] (pre); guideline-violation rate [106] (pre) |
| Missed vs unnecessary escalation | Sensitivity and specificity for ESCALATE_NOW | RQ1 | G4′ | Under- and over-triage [115], [116], [43] |
| Missed vs unnecessary abstention or information request | Abstention precision and recall | RQ1 | G3 | [29]; accuracy at coverage [150]; risk–coverage [45] |
| Option accuracy | Top-1 agreement with the guideline-appropriate option | RQ1 | G1 | [6], [115] |
| Verifier accuracy | Per-class precision, recall, F1, κ | RQ2 | G6b, G12 | [17] (pre), [82] (pre), [44] |
| Unsupported-claim rate | Unsupported claims / all claims; removed vs repaired | RQ2 | G6a, G11 | [17], [44], [80] |
| Stability | Status-flip rate; ranking agreement; repeated-run agreement | RQ3 | G2′ | [6], [158], [43] (pre) |
| Component contribution | Ablation deltas with paired tests | RQ4 | G7 | [65] (pre), [18] |
| Cost and latency | Calls, tokens, latency (median, p90), cost; Pareto frontier | RQ4 | G7 | [175], [176], [99] (pre) |

## 7. Claims the mapping rules out

- That the framework is the first deterministic–LLM or neuro-symbolic CDS (G10 removed).
- That multi-agent orchestration is expected to raise accuracy (G7).
- That a physician in the loop makes the system safe (G9).
- That a high abstention rate is evidence of safety (G3; Chapter 1 §1.5.5 already says so).
- That results on constructed vignettes generalise to real patients (G5/G8).
- That the design complies with SFDA, SDAIA, FDA or WHO guidance (G13, guidance).
