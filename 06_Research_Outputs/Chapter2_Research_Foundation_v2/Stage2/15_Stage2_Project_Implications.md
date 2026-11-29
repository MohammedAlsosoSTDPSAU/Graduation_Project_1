# 15 Stage 2 Project Implications

This file explains how the Stage 2 evidence affects the approved Chapter 1. **Chapter 1 has not been changed.** Each proposal below needs team and supervisor approval before Chapter 1 or Chapter 3 is edited. The scope is GP1 only.

## 1. Research questions

| RQ | Approved wording (summary) | Stage 2 evidence | Proposal | Rationale |
|---|---|---|---|---|
| RQ1 | Status accuracy and option ranking; unsafe recommendations; unnecessary abstention or escalation | [190], [191], [193]: errors in both directions. [203]: separating ask from defer changes behaviour, but not always for the better | **P-RQ1:** report under-escalation and over-escalation separately. Report NEED_MORE_INFO and ABSTAIN errors separately rather than as one "non-decision" class | Binary or merged reporting hides opposite failure modes ([203]) |
| RQ2 | Verifier accuracy against human labels; unsupported-claim rate with and without the verifier | [17] journal: 88.7% agreement; 34.7% removed vs 85.7% repaired. [193]: judge validity does not transfer. [181], [199]: residual misses | **P-RQ2:** report precision, recall and κ against human labels on the project's own claims. Report statements **removed** separately from statements **repaired**, and verifier false negatives separately from false positives | [17] shows that removal and repair differ. [193] forbids borrowing validity from another task |
| RQ3 | Stability of status and ranking under reordering and rewording | [191], [194]: framing and pressure shift outputs | **P-RQ3:** pre-specify the perturbation families (fact order, synonym rewording, irrelevant detail, and optionally an authority or pressure cue as a stress test). Report the status-flip rate | Makes RQ3 testable and tied to documented failure modes |
| RQ4 | Fair comparison with the same model, tools and retrieval at a comparable budget; ablation; latency and cost | [200] vs [22]/[25]: the result depends on the comparator at equal compute. [184]: a rules-only system is a credible comparator. [181]: cost explodes | **P-RQ4:** add two baselines (§3). Make **equal total tokens** the primary matching rule, with equal calls as a secondary report | Equal calls do not mean equal tokens. The strongest contrary evidence ([200]) was obtained against self-consistency at equal compute |

## 2. Specific objectives

- **SO1 (design).** No change. The design is not claimed as new (G10′).
- **SO2 (knowledge and test set).**
  - Keep the labels independent of the pack rules (G12; [185] is a circularity example).
  - Add a second clinician or κ target (decision D3).
- **SO3 (prototype).** No change. Log tokens per call so that equal-token matching is possible.
- **SO4 (baselines).** Proposals P-B1 and P-B2 below.
- **SO5 (evaluation).** Add the separate error-direction metrics (P-RQ1) and the removed-vs-repaired metrics (P-RQ2).
- **SO6 (reporting).** Commit explicitly to reporting null and contrary findings, following [182], [195], [200] and [187].

## 3. Baseline selection (change proposals for SO4)

The four approved baselines (Chapter 1, SO4) are:
1. single LLM without tools;
2. single agent with the same retrieval, rules and calculators;
3. that agent plus the verifier;
4. a budget-matched variant.

Proposed additions:

| ID | Baseline | Evidence | GP1 cost |
|---|---|---|---|
| **P-B1** | **Rules-only**: the deterministic pack (red flags, required fields, hard constraints, ranking) with no LLM. It outputs ESCALATE_NOW / NEED_MORE_INFO where the rules fire and ABSTAIN otherwise | [184] (a knowledge-based system was not clearly beaten); 05 G10′ | Low: reuses pack code |
| **P-B2** | **Self-consistency / majority vote** of the single agent at equal total tokens | [200] (MAS gains are measured against self-consistency at equal compute); [188] (voting strategies) | Medium: same agent, N samples |

Both baselines follow from the evidence. Neither assumes in advance whether the framework will win.

## 4. Evaluation metrics

| Metric | Source of the requirement |
|---|---|
| Status accuracy per class, with under- and over-escalation reported separately | G4′; [190], [191], [193] |
| Rate of correct "ask" (NEED_MORE_INFO) vs correct "defer" (ABSTAIN) | [203] |
| Claim support: precision, recall and κ against humans; removed vs repaired; residual unsupported rate | [17], [193], [181] |
| Status-flip rate under pre-specified perturbations | [191], [194] |
| Tokens, calls, latency and cost per case | [181], [200] |
| Safety and effectiveness reported as separate tracks | [183] |

## 5. Dataset strategy (input to decision D1)

- No benchmark examined labels all five statuses (G5). [203]'s DDXPlus-derived evidence states and [9] AgentClinic are the closest public analogues.
- Recommended for D1 (team or supervisor to decide):
  - a pack-specific test set with labels written independently of the rules;
  - optional external stress testing on DDXPlus-style matched evidence states.
- Any MIMIC-derived data falls under the 2025 PhysioNet LLM notice (Stage 1 finding, [37]). This bears on D2.

## 6. Fair-comparison requirements (consolidated)

1. Same base model and snapshot for all LLM-based systems.
2. The same retrieval corpus and the same tools (rules and calculators) for the framework and baselines 2–4 and P-B2.
3. The same decoding settings, apart from the documented sampling exception for P-B2.
4. **Equal total tokens** as the primary matching rule. Report calls, latency and cost as well.
5. Ablations: critic, verifier, pre-LLM checks, decision core.
6. Rules-only baseline (P-B1).
7. Self-consistency baseline (P-B2).

## 7. Scope and limitations (wording to keep)

- **Offline, physician-facing prototype.** It is not deployed and not clinically validated.
  - [182] and [195] show that even deployed LLM decision support has produced null outcomes.
  - Benchmark or vignette results must not be described as clinical benefit.
- **ESCALATE_NOW** is a physician-facing flag. It is not a treatment directive.
- **No claim of a new architecture** (G10′). The contribution is a controlled, matched-baseline evaluation.
- **A null or negative multi-agent result is a valid outcome** (G7, with evidence on both sides).

## 8. Change proposals for Chapter 1 (for approval; not applied)

| # | Location in Chapter 1 | Proposed change |
|---|---|---|
| CP1 | RQ1 | Add "reporting under- and over-escalation, and information-request vs abstention errors, separately" |
| CP2 | RQ2 | Add "distinguishing removed from repaired claims and reporting verifier false negatives" |
| CP3 | RQ3 | Name the pre-specified perturbation families |
| CP4 | RQ4 and SO4 | Add the rules-only and self-consistency baselines. State equal total tokens as the primary matching rule |
| CP5 | 1.5 scope | Cite [182] and [195] when stating that benchmark results are not clinical benefit |
