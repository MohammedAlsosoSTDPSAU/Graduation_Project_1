# 14 Stage 2 Research Gaps Update

This file updates 05 using the Stage 2 evidence. Definitions from 05 are kept unless a change is stated. Ratings use the 05 scale: Strongly supported, Moderately supported, Partially supported, Insufficiently investigated, Not supported.

**Search coverage behind every claim below:**
- PubMed (7 queries);
- Web of Science Core Collection (3 queries, two of them screened only partway);
- IEEE Xplore (2);
- ACM DL via SDL (1);
- arXiv (2);
- Google Scholar (4).

That is 1,420 records screened at title level. Scopus was not searched (not available through SDL). See 10.

## Summary

| Gap | 05 rating | Stage 2 rating | Change | Confidence |
|---|---|---|---|---|
| G7 | Question open: Strongly; no medical compute-matched study: Insufficiently investigated | Question open: **Strongly supported**. No medical study matched on tokens, tools and retrieval: **Moderately supported** ("not found in the studies examined") | Strengthened; evidence now runs both ways | Medium–high |
| G10′ | Partially supported | First sentence (prior art): **Moderately supported** (peer-reviewed examples added). Second sentence (absence of the specific combination): **not found in the studies examined**, rated **Partially supported** | Prior art strengthened; the absence claim is still provisional | Medium |
| G3 | Strongly supported | **Strongly supported** | Adds a precedent for separating ask from defer ([203]) | High |
| G4′ | Bidirectional error: Moderately | Bidirectional error: **Moderately supported** (now with direct examples in both directions) | Strengthened; still small or synthetic studies | Medium |
| G6a | Strongly supported | **Strongly supported** (journal figures of [17] now located) | Confirmed | High |
| G6b | Partially supported | **Partially supported** | Verifier–expert agreement is good in the [17] setting, but validity does not transfer across tasks ([193]) | Medium |
| G11 | Errors exist: Moderately; downstream effect in CDS: Insufficiently investigated | Errors exist: **Moderately supported**. Downstream effect: **Partially supported** (direct analogues [199], [181]) | Strengthened | Medium |
| G2′ | Phenomenon: Moderately; status-level stability: Insufficiently investigated | Phenomenon: **Strongly supported** ([191], [194] with [46], [118] and others in 05). Status-level stability under reordering: **Insufficiently investigated** | Phenomenon upgraded; the project-specific part unchanged | Medium |
| G5 | Absence of five-status labels: Insufficiently investigated; scarcity of real-data safety evaluations: Strongly | Five-status labels **not found in the studies examined**; real-data evaluations **exist but are few**, and the strongest are null ([182], [195]) | Nuanced | Medium |
| G12 | Moderately supported | **Moderately supported** | Adds LLM-judge instability ([193]) | Medium |

---

## G7. A multi-agent advantage is not established under matched baselines

- **Supporting evidence (that the advantage is not established):**
  - [181]: modest gains at more than 10× the tokens.
  - [198]: accuracy without lower hallucination.
  - [199]: no difference in biased outcomes.
  - Existing: [19], [22], [25].
  - Non-medical: [201] (a single agent matches homogeneous workflows) and [202] (why debate fails).
- **Contrary evidence (that multi-agent systems help):**
  - [187]: same backbone, higher red-flag F1, especially in small models.
  - [188]: +2.3 pp on licensure MCQs at higher cost.
  - [205]: weak design.
  - [65]: preprint.
  - **[200]**: debate and mixture-of-agents beat self-consistency by 1.3 and 2.7 pp at *equal compute* (non-medical, preprint).
  - [206]: preprint.
- **New in Stage 2:** the contrary evidence above is new and must be reported, not filtered out. The literature does not show that multi-agent systems are inferior.
- **Search coverage:** A (PM1, IE1, AX1, AX2, GS1, WS1, AC2). Budget-matched medical studies were looked for specifically (AX1, AX2, GS1); none was found.
- **Remaining uncertainty:**
  - All new evidence was read at abstract level.
  - Scopus was not searched.
  - The positive medical studies may report compute in their full texts.
- **Recommended wording:** "Multi-agent designs improved task accuracy in some medical studies with the same backbone ([187], [188]) and showed small gains at equal compute in non-medical reasoning ([200]). Other studies found no advantage, or gains only at much higher cost ([22], [25], [181], [199]). In the studies examined, no medical evaluation compared a multi-agent system with a single agent matched for tokens, tools and retrieval."
- **Confidence:** medium–high.

## G10′. Matched-baseline, safety-oriented evaluation of hybrid deterministic–LLM CDS

- **Supporting evidence (prior art exists):**
  - Peer-reviewed: [184] (knowledge-based DDSS vs LLMs), [185] (CPGPrompt), [186] (deterministic LLM framework, 32% → 100% protocol adherence), [187] (guideline-structured agents).
  - Preprint: [204], plus 05's [96]–[114].
- **Contrary or qualifying evidence:**
  - [184] shows that comparing a knowledge-based system with LLMs is established, so a rules-only baseline is not novel.
  - [185] uses vignettes generated from the guideline, so the label circularity G12 warns about is common practice.
- **New in Stage 2:**
  - The first sentence of G10′ no longer rests mainly on preprints.
  - Candidates still to verify: CliCARE, TRAG, MAGDA, evidence-graded authorisation, GC-DPG and Ucdal & Ekingen (11 §5). They could change the absence claim.
- **Search coverage:** B (PM2, IE2, GS2, WS2 partial).
- **Remaining uncertainty:**
  - The candidate pool is not verified.
  - WS2 was screened only to position 42 of 267.
- **Recommended wording:** keep the 05 G10′ text, and add after its first sentence: "Peer-reviewed examples include guideline-to-tree execution [185], deterministic protocol enforcement [186], guideline-structured multi-agent reasoning [187], and comparisons of a knowledge-based system with LLMs [184]."
  - The absence sentence stays phrased "In the studies examined, no hybrid system was evaluated on…".
  - **Never** "first", "novel architecture" or "no prior work".
- **Confidence:** medium.

## G3. Missing information, overconfidence and abstention

- **Supporting evidence:**
  - [192]: review; few realistic abstention benchmarks.
  - [194]: confidence stays high while accuracy collapses.
  - [203]: binary abstention hides behaviour.
  - Existing: [29], [31].
- **Contrary evidence:** [203] finds no uniformly better policy when "ask" and "defer" are separated. A richer status set is therefore not automatically safer.
- **New:** the distinction between NEED_MORE_INFO and ABSTAIN has a direct precedent ([203]). The project should present it as evaluated, not invented.
- **Remaining uncertainty:** [203] is a workshop paper on synthetic states.
- **Recommended wording:** "Models rarely abstain and stay confident when wrong ([29], [31], [194]). Separating information requests from deferral changes behaviour without uniformly improving it ([203])."
- **Confidence:** high.

## G4′. Bidirectional escalation error

- **Supporting evidence:**
  - Over-escalation: [190] (specificity 64–80%).
  - Under-escalation: [191] (9.3% → 23.1% under pressure) and [193] (ESI-1 under-triaged in 89.1% of judgements).
  - [189] reports accuracy without separating the two directions.
- **Contrary evidence:** none found that shows balanced errors.
- **New:** direct evidence in both directions, but from small or synthetic studies, and [191] is consumer-facing.
- **Remaining uncertainty:** no physician-facing study that reports both rates on real data was verified.
- **Recommended wording:** "LLM triage errs in both directions depending on the model and the framing: conservative over-triage [190] and pressure-induced or severity-specific under-triage ([191], [193])."
- **Confidence:** medium.

## G6a. A citation does not mean support

- **Supporting evidence:** [17], journal figures now verified with section locations (88.7%, 34.7% removed, 85.7% repaired, 95.8%).
- **New:** the 95.8% figure is doctors' agreement with the verifier's "unsupported" labels. It is not the same as 105/110 (95.5%), so the two must be reported separately.
- **Recommended wording:** unchanged from 05, now citable to the journal version.
- **Confidence:** high.

## G6b. Clinical claim verification

- **Supporting evidence:** [17]: verifier agreement with doctors (88.7%) is above inter-doctor agreement (86.1%), within the SourceCheckup setting.
- **Contrary or qualifying evidence:** [193]: LLM judges validated on one medical task are unstable on another. The [17] figure cannot be transferred to guideline-claim verification.
- **Remaining uncertainty:** no verifier was validated on guideline claims inside a CDS pipeline (none found).
- **Recommended wording:** "Automated source verifiers can match expert agreement in a citation-support task [17], but judge validity does not transfer across clinical tasks [193]. RQ2 therefore validates the verifier against human labels on the project's own claims."
- **Confidence:** medium.

## G11. Verifier error propagation

- **Supporting evidence:**
  - [181]: 89.9% filtered, hallucinations still prevalent.
  - [199]: an audit agent missed 30.0% of biased outcomes.
  - [202]: premature consensus.
  - [62]: existing.
- **New:** direct analogues of downstream verifier misses now exist.
- **Remaining uncertainty:** no study measured how verifier errors change a final clinical *status*.
- **Recommended wording:** "Verification layers reduce but do not remove errors ([181], [199]). How verifier misses propagate into the final decision status was not found in the studies examined."
- **Confidence:** medium.

## G2′. Status-level stability

- **Supporting evidence:**
  - [191]: pressure prompts more than double under-triage.
  - [194]: misinformation cues collapse accuracy.
  - Existing sources in 05.
- **Remaining uncertainty:** no study tests whether the final status changes when the same clinical facts are reordered or reworded.
- **Recommended wording:** "Framing and pressure change LLM recommendations substantially ([191], [194]). Stability of the decision status under reordering of identical facts was not found in the studies examined."
- **Confidence:** medium.

## G5. Reference standards and real-data safety evaluation

- **New:**
  - CSEDB [183] separates safety from effectiveness.
  - Two strong real-world evaluations exist ([182] RCT, [195] prospective), both null on their primary outcome or length of stay.
- **Recommended wording:** "Real-world evaluations of LLM decision support are emerging, and the strongest are null ([182], [195]). No benchmark examined labels the five project statuses."
- **Confidence:** medium.

## G12. Benchmark and reference-label validity

- **New:**
  - [193] (judge instability).
  - [185] (labels generated from the same guideline, a circularity example).
  - Candidates: Zhou "single-reference benchmarks", "Clinical warrant" (11 §5).
- **Recommended wording:** unchanged from 05; add [193] as evidence that LLM-generated labels need human validation.
- **Confidence:** medium.
