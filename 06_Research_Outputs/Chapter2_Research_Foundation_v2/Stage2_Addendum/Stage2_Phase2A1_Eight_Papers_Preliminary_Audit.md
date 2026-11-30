# Stage 2 addendum: Phase 2A-1, preliminary audit of eight uploaded papers

**Date:** 30 Nov 2026
**Status:** awaiting approval. Phase 2B has not started. No ID has been assigned. Files 10–17 have not been changed.
**Verification level:** full text of the uploaded PDFs was read for headers, methods and results. Only the N2 arXiv record was checked outside the PDFs. Every other external fact (DOI resolution, indexing, peer review, versions) is still **unverified** and belongs to Phase 2C.

---

## 0. Where this sits in the protocol

- Stage 2 (Phases 2A–2D, files 10–17) was **already completed on 29–30 Nov 2026** and is still awaiting approval. The new master prompt describes Stage 2 as if it were starting at Phase 2A.
- This audit treats the eight papers as a **Stage 2 addendum** (Phases 2A-1 → 2B → 2C → 2D). Approved IDs [1]–[206] stay frozen.
- If the user approves the addendum, Phase 2D will update 10–17 with new rows, and no ID will be renumbered.

## 1. File availability

| # | Uploaded file | Pages | Text extractable | sha256 unique |
|---|---|---|---|---|
| N1 | medinform-2026-1-e92584.pdf | 10 | Yes | Yes |
| N2 | 2504.03699v2.pdf | 7 | Yes | Yes |
| N3 | Agentic-AI-system-…Clinical-eHe.pdf | 23 | Yes | Yes |
| N4 | ssrn-6185219.pdf | 8 | Yes (diagonal watermark breaks some lines) | Yes |
| N5 | Agentic_AI_Framework_For_Explainable_Clinical_Deci.pdf | 14 | Yes | Yes |
| N6 | IJSRSET251265.pdf | 6 | Yes (two-column text is interleaved) | Yes |
| N7 | 2454-4Paper.pdf | 11 | Yes | Yes |
| N8 | IJRPR72352.pdf | 12 | Yes | Yes |

Project files used for checks:
- the Stage 2 workbook (12) with [1]–[206];
- `pool.json` (167 shortlisted records: 24 mapped to IDs, 143 pending);
- `searches.jsonl` (23 search entries);
- the external register (11 works);
- files 10–17.

All are present.

## 2. Identity, duplicate check and decision

The duplicate check used four methods:
- DOI and arXiv-ID matching;
- normalised-title matching;
- matching on first-author surname and year;
- a manual review of every hit.

It was run against [1]–[206], the candidate pool, the search log and the external register. Substring hits were false positives: "Ardic" matched inside "cardiac", and "PARM" matched inside other words.

| # | Identity (as printed in the PDF) | Type / peer review | Prior encounter | **Decision** |
|---|---|---|---|---|
| N1 | Dinc R, Ardic N. "Medical AI Agents for Clinical Decision Support: Viewpoint Using the Planning, Action, Reflection, and Memory (PARM) Analytical Lens." *JMIR Med Inform* 2026;14:e92584. doi:10.2196/92584 | Viewpoint, conceptual, no data. JMIR is a peer-reviewed journal; whether this Viewpoint was peer-reviewed is unverified | None | **NEW_SOURCE_CANDIDATE**: conceptual/supporting role only (governance; evaluation of escalation behaviour and end-to-end reliability). Not empirical evidence |
| N2 | Chen Y-J, Chen C-S, Albarqawi A. "Reinforcing Clinical Decision Support through Multi-Agent Systems and Ethical AI Governance." arXiv:2504.03699**v2** (10 Apr 2025) | Preprint. The arXiv record now has **v1–v4**. v3 and v4 carry a new title, "Enhancing Clinical Decision-Making: Integrating Multi-Agent Systems with Ethical AI Governance", and a new author order (Chen, Albarqawi, Chen); v4 is dated 22 Sep 2025. An IEEE 2025 conference record with the v3/v4 title appeared in search IE1 | Screened and **excluded at title level** in Phase 2B: AX1 #60 and IE1 #21. Not in the matrix or the pool | **VERSION_RELATIONSHIP_UNRESOLVED**: the IEEE published version and how its numbers differ from v2 are not yet checked |
| N3 | Hawashin D, Salah K, Jayaraman R, Ellahham S. Agentic AI system for evidence-based second medical opinions. *Clinical eHealth* 9 (2026) 5–27. doi:10.1016/j.ceh.2026.04.001. Received 31 Aug 2025, accepted 2 Apr 2026, online 16 Apr 2026. CC BY (KeAi/Elsevier) | Journal article. Peer review is claimed by the dates; not externally verified | None. The matrix and pool have no second-opinion or multi-LLM-controller study | **NEW_SOURCE_CANDIDATE**: **high priority** (G10′, G7) |
| N4 | Raposo H. "Agentic AI for Clinical Decision Orchestration in Healthcare Systems." SSRN 6185219. PDF created 6 Feb 2026 | Preprint. The watermark reads "This preprint research paper has not been peer reviewed". Conceptual: sections I–IX contain no data, cases or results | None | **REJECTED_FROM_CORE_EVIDENCE**: not peer-reviewed and has no empirical content. Could at most be optional background on orchestration and escalation framing |
| N5 | Balakrishnan et al. (7 authors). HAEMR-Net, "Agentic AI Framework for Explainable Clinical Decision…". Printed as *Adolescência e Saúde* v.21 n.2s, pp. 59–72. No DOI found in the PDF | Venue unverified. A multimodal deep-learning paper in an adolescent-health journal supplement is a **venue–topic mismatch** to verify | None | **REJECTED_FROM_CORE_EVIDENCE**: see §4. The data source is unnamed ("public healthcare repositories", 15,240 records with paired images). Baselines are CNN/ResNet/ViT, not LLM or single-agent. No compute matching. The agents are deep-learning modules, not LLM agents |
| N6 | Thamma SR. *IJSRSET* 12(3):428–433, May–June 2025. doi:10.32628/IJSRSET251265 | Journal; peer review unverified. Single author | None | **REJECTED_FROM_CORE_EVIDENCE**: see §4. Uses 150 synthetic cases; the comparator "rules-based CDSS" is not specified; the number of physician raters is not stated; there is no ethics statement and no data release |
| N7 | Saisanthiya D, Ranjani …, et al. (7 authors). "Agentic Explainable AI (AXAI) Framework…". *J. Intelligent Decision Making and Information Science* 3(2) 2026, pp. 1887–1897. DOI 10.17762/jidmis.v3.2454. Received 22 Apr, accepted 15 Jun 2026 | Journal; peer review unverified. Two co-authors are affiliated with the publisher group (Melange) | None | **REJECTED_FROM_CORE_EVIDENCE**: see §4. Claims MIMIC-IV/CXR, CheXpert and eICU but reports **no numeric results in the text** (figures only). Baselines are CNN-LSTM, XGBoost and RF |
| N8 | Jaswanth …, Vasudha Rani … *IJRPR* 7(11), Nov 2026, pp. 2856–2867 | Student project report ("Under the guidance of", registration number) | None | **REJECTED_FROM_CORE_EVIDENCE**: results are **projected, not measured** ("is expected to attain approximately 95%") |

## 3. Duplicate mappings

| New paper | Maps to | Relationship |
|---|---|---|
| N2 | Phase 2B search AX1 #60 (arXiv) and IE1 #21 (IEEE Xplore) | The same work in later versions (v3/v4 title, IEEE 2025), excluded at title level. No ID, no pool entry. **The exclusion should be re-opened** because the full text holds a direct MAS-vs-single-agent comparison (G7) |
| N3 cited works | ClinicalAgent (Hawashin ref 27) = **[63]** | Hawashin gives the venue as ACM BCB '24. [63] currently says "venue not confirmed". This is a lead for Phase 2C, not a verification |
| N3 cited works | MedGen (Hawashin ref 28, IEEE BIBM 2024) = candidate pool **IE1 #4** | Already shortlisted (pending) |
| N1, N3–N8 | — | No match in [1]–[206], the pool or the register. No duplicates among the eight papers |

## 4. Evidence-quality notes on the rejected papers

These are reasons for keeping the papers out of the core evidence. They are **not** claims of misconduct, and venue credibility is unverified.

| # | Concern |
|---|---|
| N5 | Unnamed public dataset with 15,240 patients and paired MRI/CT/X-ray images across 5 disease groups. Disease-wise accuracy of 96.9–97.8% is reported with no data access. The venue and topic do not match. No ablation removing the "agents" |
| N6 | Agentic vs "traditional CDSS": accuracy 0.924 vs 0.841, triage precision 0.952 vs 0.876, latency 3.7 vs 6.2 s, physician satisfaction 4.6 vs 3.8 (from the results table, as extracted). 150 synthetic cases. The comparator is not described, and the rater count and blinding procedure are only partly reported. The comparison does not involve an LLM single agent |
| N7 | No numbers in the text. "Superior performance" is claimed against classical ML. The paper is 7 weeks from receipt to acceptance |
| N8 | Projected performance only. No experiment |

**Relevance kept from the rejected set:** N6 is one more example of the evaluation pattern flagged in 05/13: an agentic system compared with a weak, unspecified rules-based comparator on synthetic data. If the team wishes, it can be cited as an *example of a weak evaluation* in the comparative analysis, but not as evidence of effect.

## 5. High-priority findings

### F1. N3 (Hawashin et al., 2026) is the closest peer-reviewed prior art found so far for the project's architecture. It narrows G10′ further.

What it has:
- a controller agent (GPT-4o) that routes a case to one to three expert LLM tools (GPT-4o, Claude Opus 4.6, Gemini 2.5 Flash);
- runtime RAG over WHO and MSF respiratory guidelines (310 chunks, top-k 3);
- synthesis into a structured four-part second opinion;
- handling of new and follow-up visits;
- a clinician-facing UI;
- reported cost (USD 0.0473 per case), latency (44.66 s) and 30-run repeatability (§7.2).

What it does **not** have (keyword and section check; confirm in 2C):
- no deterministic rule or calculator layer ("rule-based", "deterministic" and "calculator" do not occur);
- no claim-level verifier;
- no abstention or NEED_MORE_INFO output ("abstain" and "abstention" do not occur);
- no budget-matched baselines;
- no perturbation testing.

**Effect on G10′:**
- "Controller-orchestrated multi-LLM + guideline RAG + structured clinician-facing output" is now occupied by a peer-reviewed study.
- What may remain open for the project:
  1. combining deterministic pre-LLM checks with LLM agents;
  2. claim-level verification;
  3. five-status outputs including NEED_MORE_INFO / ABSTAIN / ESCALATE_NOW;
  4. **matched-budget** comparison with single-agent, self-consistency and rules-only baselines;
  5. stability under perturbation.
- These remain *provisional* until searches 2B-S1 and 2B-S2 (below) are done.

### F2. N3 is neutral evidence for G7, not evidence for MAS superiority.

- On G-Eval, the agentic pipeline **ties** its strongest member, Claude Opus 4.6:
  - mean positive-pair score 0.925 for both;
  - P 1.00 / R 0.75 / Spec 1.00 / F1 0.86 for both (Tables 6–7).
- Gemini 2.5 Flash scored higher on one case (mild asthma: 0.95 vs 0.85).
- The agentic pipeline makes up to **four calls** per case (three tools plus the controller), while each single-model configuration makes one. The comparison is **not** compute-matched.
- The evaluation is small and potentially biased:
  - **n = 4 cases**;
  - classification metrics come from thresholding G-Eval scores over positive and near- or far-negative pairs;
  - GPT-4o is **both the controller and the G-Eval judge**, a self-preference risk.
- The authors' own wording claims more than their tables show. §7.4 concludes that the pipeline "can provide more reliable second-opinion support than the evaluated single-model configurations", although it only *matched* Claude Opus 4.6.

### F3. N2 (Chen et al.) is a direct MAS-vs-single-agent comparison that the Phase 2B title screening missed.

- Setup: same base model (GPT-4o); eICU v2.0; 150 patients (76 died, 74 survived); 8 runs.
- Results (Table I, v2):
  - mortality accuracy 59.00% vs 56.00%;
  - LOS mean error 4.37 vs 5.82 days.
- No statistical test. Compute is not matched (7 agents vs 1).
- Accuracy is close to chance on a near-balanced sample.
- The text is internally inconsistent: "consistently outperforms" in one place, "comparable… do not strongly favor one over the other" in another (Fig. 2 caption and following text).
- The v4 abstract (arXiv, accessed 30 Nov 2026, abstract level) keeps the 59%/56% and 4.37/5.82 figures and adds a transparency score where the **single agent is slightly higher** (86.21 vs 85.5).
- **Weak and mixed evidence for G7.** It fits the "gains without matched budgets" pattern already noted for [22]/[25].

### F4. Title-level screening can miss G7 evidence.

- N2's v3/v4 title ("Enhancing Clinical Decision-Making…") does not reveal that the paper compares MAS with a single agent.
- The search log stores only the *positions* of excluded records, not their titles. Excluded records cannot be re-screened without re-running the searches.

### F5. N3 adds GCC context (G13).

- The authors are at Khalifa University and Cleveland Clinic Abu Dhabi (UAE), and the work is funded by KU-STSL.
- It is regional evidence of agentic CDS research.
- It is not Saudi, and it was evaluated on WHO/MSF guidelines, not local protocols. The authors list local adaptation as a limitation (§6.1, §7.5).

### F6. Evaluation-protocol signals from N3 (to be classified in 2D: REQUIRED / RECOMMENDED / OPTIONAL / NOT_JUSTIFIED)

- **Separate the judge model from all system models.** N3 shows the risk.
- **Use near-negative references** (same disease family, wrong patient context) to detect "same-family overgeneralisation" (N3 §7.1.3, Table 8). This fits the project's perturbation and claim-support metrics.
- **Report per-case cost, latency and repeatability.** These are already in P-RQ4/SO3, and N3 is a peer-reviewed precedent.

### F7. Five of the eight papers should not enter the core evidence (N4–N8).

The reasons are in §2 and §4.

## 6. Changes required to the Stage 2 plan (addendum)

| # | Change | Reason |
|---|---|---|
| C1 | Run this as a **Stage 2 addendum** on top of the completed 2B–2D, not a restart. Approved IDs stay frozen; any new IDs start at **[207]** | Stage 2 is already complete; preserve IDs |
| C2 | **Re-open the N2 title-level exclusion** and do a 2C full-text check of the IEEE version | F3 |
| C3 | Add a **"multi-LLM / controller / second-opinion"** search block (2B-S1) and a **citation-chaining** block from N3 and N2 (2B-S2) | F1. Neither term family was in the Phase 2B strings |
| C4 | **Targeted abstract-level re-screen** of the multi-agent records excluded in AX1 and IE1 (re-run the same queries; screen only titles containing "multi-agent", "agent" or "multi-LLM" at abstract level). Log it as a re-screen, not a new search | F4 |
| C5 | Phase 2C: the mandatory **Hawashin-vs-project structured comparison** (component by component: controller, tools, RAG, rules, verifier, status set, baselines, budget, judge, n, perturbation) and the **G10′ reassessment** | F1, F2 |
| C6 | Phase 2C: **venue and peer-review checks** for N1, N3, N5, N6 and N7 (publisher page, DOI resolution through doi.org, journal homepage, ISSN portal). They only confirm or overturn the REJECTED labels; they do not upgrade weak studies | §4 |
| C7 | Phase 2D: write the audit report as file **18** (as requested) **only after the numbering conflict is resolved** (Q1) | Decision B assigned 18–20 to Stage 3 |
| C8 | Update 13 (G7 evidence table), 14 (G10′, G7, G13), 15 (judge separation, near-negative references) and 16 (new open items) **only through change-logged edits** | Stage 2 change control |

## 7. Proposed search strategy (Phase 2B addendum; awaiting approval)

Screening depth follows decision C: the first 50 Google Scholar results and the first 100 elsewhere. Visible counts and screened counts will be logged exactly.

| ID | Database | Exact string (draft) | Target gap |
|---|---|---|---|
| S1-PM | PubMed | `("second opinion"[tiab] OR "multi-LLM"[tiab] OR "multiple large language models"[tiab] OR "LLM ensemble"[tiab] OR "ensemble of large language models"[tiab] OR orchestrat*[tiab]) AND ("clinical decision support"[tiab] OR guideline*[tiab]) AND ("large language model*"[tiab] OR LLM*[tiab]) AND 2024:2026[dp]` | G10′, G7 |
| S1-WS | WoS (SDL) | `TS=(("multi-LLM" OR "multiple large language models" OR "LLM ensemble" OR orchestrat* OR "second opinion") AND ("clinical decision support" OR "clinical decision-making") AND ("retrieval-augmented" OR guideline*))` (2024–2026) | G10′ |
| S1-AX | arXiv | `abs:("multi-LLM" OR "LLM ensemble" OR "mixture of LLMs" OR "model routing") AND abs:(clinical OR medical) AND abs:(guideline OR "decision support" OR "second opinion")` | G10′, G7 |
| S1-IE | IEEE Xplore | `("multi-LLM" OR "LLM ensemble" OR orchestrat*) AND ("clinical decision support")` | G10′ |
| S2-CC | Scholar "cited by" + WoS citing articles | Forward chaining from N3, N2 (all versions) and N1. Backward chaining from N3's 26 references (§2.3–2.4, Table 11) | G10′, G7 |
| S3-GCC | WoS + PubMed | `("large language model*" OR agentic OR "AI agent*") AND ("clinical decision support") AND (Saudi OR "United Arab Emirates" OR UAE OR Gulf OR GCC OR Qatar OR Oman OR Kuwait OR Bahrain)` | G13 |
| S4-RS | arXiv AX1, IEEE IE1 (re-run) | Original Phase 2B strings, unchanged. Abstract-level re-screen of multi-agent titles only | G7 (F4) |
| S5-NEG | PubMed + arXiv | `("multi-agent" OR "multi-LLM") AND ("single agent" OR "single model" OR "single-model") AND (clinical OR medical) AND ("no significant" OR "comparable" OR "did not outperform" OR "matched" OR "equal compute" OR "same budget")` | G7 (null and contrary evidence, given equal weight) |

Access notes:
- Scopus remains unavailable (A1).
- Google Scholar may show a CAPTCHA; only the user may solve it.
- WoS and ACM go through the SDL proxy after the user logs in.
- **Crossref is not needed for 2B.** For 2C, doi.org resolution through the browser is enough for N1, N3, N6 and N7. Crossref would only be needed for batch retraction checks (unchanged from D-S2-4). Per decision E, this is stated here before any request.

## 8. Unresolved questions (for the user)

| # | Question | Recommendation |
|---|---|---|
| Q1 | **File number 18 conflict.** Decision B gave 18–20 to Stage 3, and the new prompt asks for `18_New_Eight_Papers_Audit_Report.md` | (a) Use 18 for the audit and renumber Stage 3 to **19, 20, 21**, updating 16 and the progress log. Or (b) keep Stage 3 at 18–20 and name the audit **17A** |
| Q2 | **Stage 2 status.** Is the completed Stage 2 (10–17) approved, with the eight papers as an addendum? Or should the addendum be merged before Stage 2 approval? | Treat it as an addendum and approve Stage 2 after the addendum's 2D |
| Q3 | Accept the five REJECTED_FROM_CORE_EVIDENCE decisions (N4–N8)? Should N6 be cited as an example of a weak evaluation in 13? | Accept. N6 as an example is optional |
| Q4 | Approve searches S1–S5 as drafted, and the re-screen S4? | Approve S1, S2, S5 (priority G10′/G7). S3 and S4 if time permits |
| Q5 | N1 is a Viewpoint (no data). Give it an ID as a supporting conceptual source, or log it only in the audit? | Give it an ID with the role "conceptual/supporting" |
| Q6 | Is Hawashin's Table 11 lead on [63] (ACM BCB '24) enough to start the [63] venue check in this addendum, or should it wait for Stage 3? | Stage 3 (core-source verification) |

---
*Sources consulted outside the PDFs: the arXiv record for 2504.03699 (v4 abstract page, accessed 30 Nov 2026, abstract level). Everything else comes from the uploaded PDFs and the project files.*
