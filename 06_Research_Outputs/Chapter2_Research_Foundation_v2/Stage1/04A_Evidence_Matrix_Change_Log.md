# 04A Evidence Matrix Change Log

**Stage 1 of the Research Closure Protocol.** Changes made to `04_Evidence_Matrix.xlsx` to produce `04_Evidence_Matrix_REVISED.xlsx` (29 November 2026). The original workbook is unchanged; its matrix is also frozen inside the revised workbook. The **Change log** sheet of the revised workbook lists every changed cell in full; this file explains the changes and gives the substantive ones.

## 1. Summary

| Item | Count |
|---|---|
| Records reviewed | 180 of 180 |
| Cell-level changes logged | 434 |
| Records with a substantive change (beyond label normalisation) | 35 |
| Records touched only by the label rules R1–R3 | 145 |
| Duplicates retired | 2 ([157] → [40]; [50] → [175]) |
| Records dropped (not located) | 4 ([23], [30], [32], [33]) |
| Records whose metadata was re-checked in Stage 1 | 11: against a primary page for 9 ([35], [55], [58], [59], [60], [62], [120], [178], [180]); [114] year from its arXiv identifier; [143] edition from the Chapter 1 audit |
| New sources added | 0 (new IDs [181]+ start in Stage 2) |

**Columns added** (the original 13 columns are kept): Record Status, Peer-review Status, Version Used, DOI / Stable URL, Numerical Traceability, Content Reading Level, Metadata Verification, Retraction / Correction Check, Original v2 Verification Status, Change IDs.

## 2. Global rules

These rules changed labels only. They add no facts.

**R1. Publication type normalised** (50 cells). Free-text labels such as "peer-reviewed journal (cross-sectional evaluation)" become a controlled label. Study-design words move to the Version Used or Limitations columns. Peer review is now a separate column. Its value comes from the venue record, so for journals and conferences it reads "Peer-reviewed (per venue record; not independently verified)". Venue claims that have not been confirmed read **UNVERIFIED**.

| Original label (examples) | Revised label |
|---|---|
| Institutional guidance (9×) | Institutional guidance / report |
| peer-reviewed conference (7×) | Peer-reviewed conference |
| peer-reviewed journal (5×) | Peer-reviewed journal |
| preprint (4×) | Preprint (not peer-reviewed) |
| peer-reviewed journal (systematic review) (3×) | Peer-reviewed journal |
| peer-reviewed journal (journal version); preprint (arXiv) (3×) | Peer-reviewed journal (a preprint version also exists) |
| UNVERIFIED (3×) | Not applicable — dropped |
| peer-reviewed conference (Findings) (2×) | Peer-reviewed conference |
| institutional report/guidance (2×) | Institutional guidance / report |
| peer-reviewed journal (review) (1×) | Peer-reviewed journal |
| peer-reviewed journal (retrospective cohort, external validation) (1×) | Peer-reviewed journal |
| other (dataset) (1×) | Dataset (data resource) |
| peer-reviewed journal (RCT) (1×) | Peer-reviewed journal |
| preprint (industry technical report) (1×) | Preprint (not peer-reviewed) |

**R2. Verification status mapped to the protocol labels** (180 cells: every row). The original text is kept in "Original v2 Verification Status". The mapping is deliberately conservative:

| Original status | Content read | Revised label |
|---|---|---|
| VERIFIED (source audit, [1]–[39]) | full or partial text | VERIFIED |
| VERIFIED (source audit) | abstract or record only | PARTIALLY VERIFIED (downgrade: only the abstract was read) |
| CORRECTED (source audit) | full text | VERIFIED |
| CORRECTED (source audit) | partial / abstract | PARTIALLY VERIFIED |
| PARTIALLY VERIFIED | any | PARTIALLY VERIFIED |
| UNVERIFIED (record not found) | none | DROPPED |
| "Full text read" ([40]+) | full | VERIFIED, unless peer-review status is UNVERIFIED (then PARTIALLY VERIFIED) |
| "Partly read" / "Abstract/record only" ([40]+) | partial / abstract | PARTIALLY VERIFIED |
| "SECONDARY ONLY" | secondary | SECONDARY ONLY (exception: [143], see §3) |
| Duplicate | | RETIRED (see kept record) |

Result: PARTIALLY VERIFIED 125; VERIFIED 42; SECONDARY ONLY 6; DROPPED 4; RETIRED (see kept record) 2; UNVERIFIED 1. No record moved up to VERIFIED unless the original status already supported it (checked in §5).

**R3. Empty fields replaced by explicit labels** (147 cells). Blank cells now read "Not verified (not extracted)", "Not applicable (institutional document)" or "Not applicable — dropped". Nothing was inferred. Fields affected: Baseline (71), Methodology (30), Dataset (28), Research Objective (12), Full Reference (4), Key Verified Findings (2).

**Derived columns** (filled from existing records, so not logged cell by cell):
- Version Used, Metadata Verification and Retraction / Correction Check come from the source-audit sheet for [1]–[39], and from the verification note for [40]+. For [40]+, Metadata Verification reads "PARTIALLY VERIFIED: record page checked at extraction; not re-verified in Stage 1".
- DOI / Stable URL comes from the reference (DOI, else arXiv ID, else the URL in the research notes).
- Numerical Traceability:
  - For [1]–[39] and [62], each number carries claim | location | version | status.
  - For 110 rows the page, table or section of the numbers was never recorded. These rows are flagged "Location NOT recorded … re-check before citing".

## 3. Substantive changes by record

Columns follow the protocol: source ID, original value, revised value, reason, supporting source, verification status and remaining uncertainty. Long values are shortened here; the full text is in the workbook's Change log sheet under the given Change ID.

| Change | ID | Field | Original | Revised | Reason | Supporting source | Status | Remaining uncertainty |
|---|---|---|---|---|---|---|---|---|
| C0007 | [1] | Research Theme | LLM clinical reasoning (single model) | Classical CDSS | Pre-LLM clinical decision support / alerting / automation-bias literature, mis-themed as LLM clinical reasoning (09 §3). | Full Reference (titles and years) | VERIFIED (theme from title/abstract) |  |
| C0026 | [1] | Limitations | Foundation's '68% of the systems tested across 70 RCTs' mixes units: abstract reports 68% of trials among 70 studies. The '48 of 71' and CI figures need the ful … | Foundation's '68% of the systems tested across 70 RCTs' mixes units: abstract reports 68% of trials among 70 studies. The '48 of 71' and CI figures need the full text. // Full text not read (PMC captcha); odds ratios not extracted | Internal contradiction: Key Verified Findings marks '30 of 32 systems (94%)' VERIFIED from the abstract, while this remark said NOT verified. The source audit read the abstract, so the remark is removed (09 §3). | BMJ 2005;330:765 abstract (source audit) | VERIFIED (abstract) | '48 of 71' and 95% CI 56–78% remain UNVERIFIED (full text not read). |
| C0008 | [2] | Research Theme | LLM clinical reasoning (single model) | Classical CDSS | Pre-LLM clinical decision support / alerting / automation-bias literature, mis-themed as LLM clinical reasoning (09 §3). | Full Reference (titles and years) | VERIFIED (theme from title/abstract) |  |
| C0009 | [3] | Research Theme | LLM clinical reasoning (single model) | Classical CDSS | Pre-LLM clinical decision support / alerting / automation-bias literature, mis-themed as LLM clinical reasoning (09 §3). | Full Reference (titles and years) | VERIFIED (theme from title/abstract) |  |
| C0010 | [4] | Research Theme | LLM clinical reasoning (single model) | Classical CDSS | Pre-LLM clinical decision support / alerting / automation-bias literature, mis-themed as LLM clinical reasoning (09 §3). | Full Reference (titles and years) | VERIFIED (theme from title/abstract) |  |
| C0014 | [5] | Research Theme | (empty) | Classical CDSS | Theme was empty. Systematic review of automation bias in clinical decision support (JAMIA 2017); grouped with [4] Goddard. | Full Reference; Relevance to Project | VERIFIED (theme from title/abstract) |  |
| C0027 | [17] | Key Verified Findings | GPT-4 (RAG) statement support 0.694 (95% CI 0.685-0.703) => 30.6% unsupported / Appendix Table 4 / PREPRINT v1 only / VERIFIED (preprint) ; response support 0.5 … | JOURNAL VERSION — Nat. Commun. 16:3615 (2025), doi 10.1038/s41467-025-58551-6; abstract read; full text (PMC12003634) NOT ACCESSIBLE (captcha, 29 Nov 2026): 7 LLMs, 800 questions, 58,000 statement–source pairs / abstract / journal / VERIFIED ; 50%–90% of respo … | Journal and preprint figures were mixed in one cell; 34.7% and 88.7% were not confirmed against the published full text (09 §3, §1.2). | Nat Commun abstract; arXiv 2402.02008 v1; V2 key-findings notes (inputs/extended_search_v2_key_findings.md) | PARTIALLY VERIFIED | Published Results section unread (PMC captcha). Stage 3 must read it before 34.7%, 85.7%, 88.7% or 95.8% are cited. |
| C0015 | [20] | Research Theme | (empty) | Datasets, benchmarks and metrics; Single- vs multi-agent evidence | Theme was empty. MedChain is a benchmark whose results compare multi-agent frameworks with single-agent CoT/RAG. | Full Reference; Relevance to Project | VERIFIED (theme from title/abstract) |  |
| C0003 | [23] | Record Status | ACTIVE | DROPPED — record not located | The identifier given in the first pass resolves to no record. The source audit, the V2 stream and a Stage 1 re-search (29 Nov 2026) found nothing. | source_audit.jsonl; 03 §C1; Stage 1 WebSearch on 29 Nov 2026 (arXiv 2611.17610 / 2611.08780 / PMC13795786 / J Clin Med 15(4):1512: no match) | DROPPED | Restore only if the team supplies the original record. No numbers from this row may be cited. |
| C0022 | [23] | Research Theme | (empty) | Dropped — record not located | Theme was empty; record cannot be located, so no theme is invented (protocol Stage 1 §2). |  | DROPPED |  |
| C0425 | [23] | Full Reference | Not applicable — dropped | [first-pass entry] “PACE: More agents, more samples, or more thinking? …”, arXiv:2611.17610 — record not located | Reference was empty; the identifier given in the first pass is recorded so the drop is traceable. | 03 §C1 (first-pass identifiers, as logged in source_audit.jsonl and the V2 arXiv/PMC/MDPI fetch attempts) | DROPPED |  |
| C0426 | [23] | Key Verified Findings | 0.042 lower accuracy; 74% of contrasts at/below baseline; 9 studies; 516 configurations / - / - / UNVERIFIED | DO NOT CITE. First-pass figures were: 0.042 lower accuracy; 74% of contrasts at/below baseline; 9 studies; 516 configurations / - / - / UNVERIFIED | Record dropped; figures kept for history only. |  | DROPPED |  |
| C0016 | [25] | Research Theme | (empty) | Single- vs multi-agent evidence | Theme was empty. Iso-call comparison of multi-agent vs single agent (non-medical). | Full Reference; Relevance to Project | VERIFIED (theme from title/abstract) |  |
| C0017 | [27] | Research Theme | (empty) | Safety, abstention, escalation and hybrid deterministic-LLM CDS | Theme was empty. Confidence/uncertainty of clinical LLM answers. | Full Reference; Relevance to Project | VERIFIED (theme from title/abstract) |  |
| C0028 | [29] | Limitations | Foundation labels it 'preprint' - CORRECTED to EACL 2026 (peer-reviewed). MedQA + AMBOSS detail from foundation not re-checked. // Abstract only; MCQ setting | Peer-reviewed: EACL 2026 long paper, pp. 6153–6182 (the first-pass foundation had called it a preprint; corrected). arXiv v2 figures (model abstention precision 71.43%, recall 13.16% against human judgment, AP subset) are NOT yet matched to the EACL version —  … | Text still described the paper via its old 'preprint' label; publication type is EACL 2026 (09 §3). | ACL Anthology record (source audit); arXiv v2 figures from safety_hybrid_studies.jsonl (research notes) and 09 §1.2 | VERIFIED (venue) | Whether arXiv v2 numbers match the EACL text (Stage 3). |
| C0004 | [30] | Record Status | ACTIVE | DROPPED — record not located | The identifier given in the first pass resolves to no record. The source audit, the V2 stream and a Stage 1 re-search (29 Nov 2026) found nothing. | source_audit.jsonl; 03 §C1; Stage 1 WebSearch on 29 Nov 2026 (arXiv 2611.17610 / 2611.08780 / PMC13795786 / J Clin Med 15(4):1512: no match) | DROPPED | Restore only if the team supplies the original record. No numbers from this row may be cited. |
| C0023 | [30] | Research Theme | (empty) | Dropped — record not located | Theme was empty; record cannot be located, so no theme is invented (protocol Stage 1 §2). |  | DROPPED |  |
| C0427 | [30] | Full Reference | Not applicable — dropped | [first-pass entry] audit of biomedical fine-tuning and abstention, arXiv:2611.08780 — record not located | Reference was empty; the identifier given in the first pass is recorded so the drop is traceable. | 03 §C1 (first-pass identifiers, as logged in source_audit.jsonl and the V2 arXiv/PMC/MDPI fetch attempts) | DROPPED |  |
| C0428 | [30] | Key Verified Findings | median appropriate abstention 8.3% (base) vs 4.2% (fine-tuned); 21 of 25 pairs / - / - / UNVERIFIED | DO NOT CITE. First-pass figures were: median appropriate abstention 8.3% (base) vs 4.2% (fine-tuned); 21 of 25 pairs / - / - / UNVERIFIED | Record dropped; figures kept for history only. |  | DROPPED |  |
| C0018 | [31] | Research Theme | (empty) | Safety, abstention, escalation and hybrid deterministic-LLM CDS | Theme was empty. Abstention under medical uncertainty. | Full Reference; Relevance to Project | VERIFIED (theme from title/abstract) |  |
| C0005 | [32] | Record Status | ACTIVE | DROPPED — record not located | The identifier given in the first pass resolves to no record. The source audit, the V2 stream and a Stage 1 re-search (29 Nov 2026) found nothing. | source_audit.jsonl; 03 §C1; Stage 1 WebSearch on 29 Nov 2026 (arXiv 2611.17610 / 2611.08780 / PMC13795786 / J Clin Med 15(4):1512: no match) | DROPPED | Restore only if the team supplies the original record. No numbers from this row may be cited. |
| C0024 | [32] | Research Theme | (empty) | Dropped — record not located | Theme was empty; record cannot be located, so no theme is invented (protocol Stage 1 §2). |  | DROPPED |  |
| C0429 | [32] | Full Reference | Not applicable — dropped | [first-pass entry] real-world ED triage cohort comparing physicians and LLMs, PMC13795786 — record not located | Reference was empty; the identifier given in the first pass is recorded so the drop is traceable. | 03 §C1 (first-pass identifiers, as logged in source_audit.jsonl and the V2 arXiv/PMC/MDPI fetch attempts) | DROPPED |  |
| C0430 | [32] | Key Verified Findings | undertriage 6.23% (physician) to 36.39% (GPT-4.1); overtriage 6-56%; specialty assignment 0.88-0.93 vs 0.62-0.80 / - / - / UNVERIFIED | DO NOT CITE. First-pass figures were: undertriage 6.23% (physician) to 36.39% (GPT-4.1); overtriage 6-56%; specialty assignment 0.88-0.93 vs 0.62-0.80 / - / - / UNVERIFIED | Record dropped; figures kept for history only. |  | DROPPED |  |
| C0006 | [33] | Record Status | ACTIVE | DROPPED — record not located | The identifier given in the first pass resolves to no record. The source audit, the V2 stream and a Stage 1 re-search (29 Nov 2026) found nothing. | source_audit.jsonl; 03 §C1; Stage 1 WebSearch on 29 Nov 2026 (arXiv 2611.17610 / 2611.08780 / PMC13795786 / J Clin Med 15(4):1512: no match) | DROPPED | Restore only if the team supplies the original record. No numbers from this row may be cited. |
| C0025 | [33] | Research Theme | (empty) | Dropped — record not located | Theme was empty; record cannot be located, so no theme is invented (protocol Stage 1 §2). |  | DROPPED |  |
| C0431 | [33] | Full Reference | Not applicable — dropped | [first-pass entry] LLM ESI triage agreement study, J. Clin. Med. 15(4):1512 — record not located | Reference was empty; the identifier given in the first pass is recorded so the drop is traceable. | 03 §C1 (first-pass identifiers, as logged in source_audit.jsonl and the V2 arXiv/PMC/MDPI fetch attempts) | DROPPED |  |
| C0432 | [33] | Key Verified Findings | 39,375 encounters; best weighted kappa ~0.467; accuracy 61.7%; no model kappa > 0.80 / - / - / UNVERIFIED | DO NOT CITE. First-pass figures were: 39,375 encounters; best weighted kappa ~0.467; accuracy 61.7%; no model kappa > 0.80 / - / - / UNVERIFIED | Record dropped; figures kept for history only. |  | DROPPED |  |
| C0019 | [34] | Research Theme | (empty) | Safety, abstention, escalation and hybrid deterministic-LLM CDS | Theme was empty. Under-triage/escalation fairness in LLM ED triage. | Full Reference; Relevance to Project | VERIFIED (theme from title/abstract) |  |
| C0020 | [35] | Research Theme | (empty) | Safety, abstention, escalation and hybrid deterministic-LLM CDS | Theme was empty. Self-reported confidence/calibration of LLMs. | Full Reference; Relevance to Project | VERIFIED (theme from title/abstract) |  |
| C0046 | [35] | Full Reference | N. Naderi et al., "Across generations, sizes, and types, large language models poorly report self-confidence in gastroenterology clinical reasoning tasks," 2026 … | N. Naderi, S. A. A. Safavi-Naini, T. Savage, Z. Atf, P. Lewis, G. Nadkarni, and A. Soroush, “Across generations, sizes, and types, large language models poorly report self-confidence in gastroenterology clinical reasoning tasks,” 2026, doi: 10.1038/s44355-026- … | Author list and preprint version were missing; journal name still unknown (09 §1.2). | arXiv 2503.18562 abstract page (fetched 29 Nov 2026) lists the related DOI | PARTIALLY VERIFIED | Journal name (DOI prefix s44355) not confirmed on a publisher page; preprint title differs from journal title. |
| C0021 | [37] | Research Theme | (empty) | Datasets, benchmarks and metrics | Theme was empty. Data-use rules for MIMIC with online LLM services (dataset governance). | Full Reference; Relevance to Project | VERIFIED (theme from title/abstract) |  |
| C0047 | [37] | Limitations | Page content appears updated since 2023 (mentions Gemini/Claude); cite with access date. | Page content appears updated since 2023 (mentions Gemini/Claude); cite with access date. // Stage 1 finding: PhysioNet posted a newer notice, “Use of MIMIC Data with Large Language Models and Online Services” (24 Sep. 2025), which strongly recommends local mod … | A newer PhysioNet notice on the same subject exists; the row could mislead decision D2. | physionet.org/news/post/llm-responsible-use/ (fetched 29 Nov 2026) | VERIFIED (page read) | Whether the 2025 notice formally replaces the 2023 one is not stated. Candidate new source for Stage 2 ([181]+). |
| C0433 | [40] | Limitations | Full text not read; review window ends Feb 2024 (before most agentic CDS work) | Consolidates retired duplicate [157]. Full text not read; review window ends Feb 2024 (before most agentic CDS work) | Duplicate history recorded on the kept record. | 09 §3 | VERIFIED (duplicate identity) |  |
| C0002 | [50] | Record Status | ACTIVE | RETIRED — duplicate of [175] | Duplicate: [50] is the arXiv 2407.01502 version of Kapoor et al.; [175] is the peer-reviewed TMLR 2025 version. Cite [175] (09 §3). | mlanthology TMLR record (via [175]); arXiv 2407.01502 | VERIFIED (duplicate identity) | Retired row kept for history. |
| C0029 | [55] | Full Reference | Shao Y, Tang X, Sohn J, Chen J, Liao Y, Zhang J, Xiang J, Wu F, Zhao Y, Wu C, Shi W, Cohan A, Gerstein M, “MedAgentsBench: Benchmarking Thinking Models and Agen … | Y. Shao, X. Tang, J. Sohn, J. Chen, Y. Liao, J. Zhang, J. Xiang, F. Wu, Y. Zhao, C. Wu, W. Shi, A. Cohan, and M. Gerstein, “MedicalAgentsBench for complex medical reasoning: comparing internalized reasoning models versus externalized agent-based frameworks,” a … | First-author conflict (Shao vs Tang) and title discrepancy (09 §3). arXiv record: Shao is first author, Tang second; the title changed in a later version. | arXiv abstract page 2503.07459 (fetched 29 Nov 2026): v1 10 Mar 2025; v3 16 Jun 2026; no journal-ref; no DOI | VERIFIED (metadata) | Headline '35.1% (o3-mini + MDAgents)' was taken from the abstract when v2 was current; not re-checked against v3. |
| C0030 | [55] | Year | 2025 | 2025 (v1); 2026 (v3) | Two versions with different titles; year now states both. | arXiv abstract page | VERIFIED |  |
| C0031 | [58] | Year | (empty) | Not verified | Year was empty. No date on the Microsoft Research listing; no arXiv record located. | Microsoft Research publication page (fetched 29 Nov 2026); WebSearch 29 Nov 2026 | UNVERIFIED | Cite only if the arXiv record is found. |
| C0032 | [58] | Full Reference | Ellis-Caleo T, Keyes T, Ambers N, Bekheet FN, [one author missing on page], Kotecha N, Shah NH, Neal J, “Development, Evaluation, and Deployment of a Multi-Agen … | T. Ellis-Caleo, T. Keyes, N. Ambers, F. N. Bekheet, [fifth author not shown on the listing], N. Kotecha, N. H. Shah, and J. Neal, “Development, evaluation, and deployment of a multi-agent system for thoracic tumor board,” listed as arXiv by Microsoft Research; … | Reference contained a dangling year and an unconfirmed ID; rewritten to state only what the listing shows. | Microsoft Research listing (fetched 29 Nov 2026); arXiv 2509.06602 checked and found to be a different paper (HAO demo) | UNVERIFIED |  |
| C0033 | [59] | Full Reference | , “An agentic system for rare disease diagnosis with traceable reasoning,” Nature (online ahead of print 2026-02-18), 2026, doi: 10.1038/s41586-025-10097-9. | W. Zhao, C. Wu, Y. Fan, X. Zhang, P. Qiu, Y. Sun, X. Zhou, Y. Wang, X. Sun, Y. Zhang, Y. Yu, K. Sun, and W. Xie, “An agentic system for rare disease diagnosis with traceable reasoning,” Nature, online ahead of print 18 Feb. 2026, doi: 10.1038/s41586-025-10097- … | Author list was empty (09 §3). | arXiv 2506.20430 abstract page (v1 25 Jun 2025, v2 26 Aug 2025, v3 16 Feb 2026); PubMed 41708847 (fetched 29 Nov 2026) | PARTIALLY VERIFIED | Journal author list and order may differ from arXiv v3; confirm on nature.com before citing. |
| C0043 | [60] | Publication Type | Peer-reviewed conference | Conference paper (ACM DOI) — peer-review status UNVERIFIED | Was 'Peer-reviewed conference'; the venue (likely The Web Conference 2025) is not confirmed on a publisher page (09 §3). | arXiv 2410.02551v2 abstract page (fetched 29 Nov 2026): DOI 10.1145/3696410.3714877 listed; no venue/journal-ref | UNVERIFIED (peer review) | Confirm venue on dl.acm.org. |
| C0034 | [62] | Full Reference | Zhu Y, Gu L, Wang Z, Sang H, Sui D, Tang W, Mi L, Wang Y, Gao J, Yao L, Fu T, Harrison E, Yu L, Ma L, “Auditing medical multi-agent AI reveals risks of false co … | Y. Zhu, L. Gu, Z. Wang, H. Sang, D. Sui, W. Tang, L. Mi, Y. Wang, J. Gao, L. Yao, T. Fu, E. Harrison, L. Yu, and L. Ma, “Auditing medical multi-agent AI reveals risks of false consensus,” arXiv:2510.10185v3, May 2026. [v1, Oct. 2025: L. Gu, Y. Zhu, et al. (10  … | Conflicting author lists, titles and numbers between streams (09 §3, §4). Cause established: the two streams read different arXiv versions. | arXiv PDF v3 (dated 27 May 2026) and arXiv HTML v1 (fetched 29 Nov 2026) | VERIFIED (metadata, both versions) |  |
| C0035 | [62] | Key Verified Findings | Unsupported observations 16.63% (propagate downstream); agents repeating initial views 98.42%; failure to activate specialist reasoning 42.73%; authority bias 2 … | VERSION v3 (May 2026; 14,400 audited MAS test cases across 144 combinations; 3,600 logs for taxonomy): unsupported observations 16.63% / abstract & results / v3 / VERIFIED ; repeating initial views 98.42% / abstract / v3 / VERIFIED ; failure to activate specia … | Numbers from two versions were reported as conflicting; now separated by version with locations. | arXiv 2510.10185 v1 HTML and v3 PDF (fetched 29 Nov 2026) | VERIFIED (per version) | Cite v3 (current). Use v1 figures only if explicitly labelled as v1. |
| C0036 | [62] | Year | 2025 | 2025 (v1); 2026 (v3) | Two versions. | arXiv | VERIFIED |  |
| C0037 | [114] | Year | (empty) | 2026 | Year was empty. arXiv identifier 2607.04907 encodes a July 2026 submission (arXiv YYMM scheme). | arXiv identifier 2607.04907 (arXiv PDF read at extraction) | VERIFIED (from identifier) |  |
| C0038 | [114] | Full Reference | Mohammed Saim Ahmed Quadri, Yunzhe Xue, Justin W. Ady, Usman Roshan, “Medi-Gemma: A Hybrid Clinical Decision Support System Integrating Deterministic EMR Analyt … | Mohammed Saim Ahmed Quadri, Yunzhe Xue, Justin W. Ady, Usman Roshan, “Medi-Gemma: A Hybrid Clinical Decision Support System Integrating Deterministic EMR Analytics and Retrieval-Augmented Generation,” arXiv:2607.04907, Jul. 2026. | Dangling year filled. | arXiv identifier | VERIFIED |  |
| C0044 | [120] | Publication Type | other | Book/proceedings chapter (World Scientific, open access) — peer-review status UNVERIFIED | Was 'other'. arXiv HTML v2 states 'Open Access chapter published by World Scientific Publishing Company' (CC BY-NC 4.0); the proceedings volume is not identified (09 §3). | arXiv 2504.16273v2 HTML (fetched 29 Nov 2026) | UNVERIFIED (peer review) | Identify the proceedings (possibly a symposium volume) before treating as peer-reviewed. |
| C0039 | [143] | Full Reference | Saudi Data and Artificial Intelligence Authority (SDAIA), “AI Ethics Principles (Principles and Controls of AI Ethics, reported as version 2.0),” SDAIA, Septemb … | Saudi Data and Artificial Intelligence Authority (SDAIA), AI Ethics Principles (in Arabic), 1st ed. Riyadh: SDAIA, Sept. 2023. [Edition read: Arabic first edition, full text, via a university-hosted copy (same document as Chapter 1 ref. [22], p. 20). The Engli … | Matrix said SECONDARY ONLY, which conflicted with Chapter 1 ref. [22], where the Arabic 1st edition was read in full (09 §3). The row now records the edition actually read. | Chapter 1 refs.py entry "sdaia" (verified 27 Nov 2026, p. 20) | PARTIALLY VERIFIED | Official SDAIA URL not located; the copy read is not hosted by SDAIA. The edition to cite is team decision D8. |
| C0040 | [143] | Key Verified Findings | Seven principles reported: fairness; privacy and security; humanity; social and environmental benefit; reliability and safety; transparency and explainability;  … | Seven principles (fairness; privacy and security; humanity; social and environmental benefits; reliability and safety; transparency and explainability; accountability and responsibility) / law-firm summaries / - / SECONDARY ONLY (list not re-checked against th … | Separates what was read in the primary text from what is only reported secondarily. | Chapter 1 audit; secondary sources listed in Verification Status | PARTIALLY VERIFIED |  |
| C0011 | [147] | Research Theme | LLM clinical reasoning (single model) | Classical CDSS | Pre-LLM clinical decision support / alerting / automation-bias literature, mis-themed as LLM clinical reasoning (09 §3). | Full Reference (titles and years) | VERIFIED (theme from title/abstract) |  |
| C0012 | [148] | Research Theme | LLM clinical reasoning (single model) | Classical CDSS | Pre-LLM clinical decision support / alerting / automation-bias literature, mis-themed as LLM clinical reasoning (09 §3). | Full Reference (titles and years) | VERIFIED (theme from title/abstract) |  |
| C0013 | [149] | Research Theme | LLM clinical reasoning (single model) | Classical CDSS | Pre-LLM clinical decision support / alerting / automation-bias literature, mis-themed as LLM clinical reasoning (09 §3). | Full Reference (titles and years) | VERIFIED (theme from title/abstract) |  |
| C0001 | [157] | Record Status | ACTIVE | RETIRED — duplicate of [40] | Duplicate: same paper (Bedi et al., JAMA 2025;333(4):319) entered by two streams. [40] carries the DOI, so it is kept (09 §3). | 09 §3; 03 §C; DOI 10.1001/jama.2024.21700 recorded on [40] | VERIFIED (duplicate identity) | Retired row kept for history. Its extra figures (patient education 17.7%, treatment 9.2%) were read in medRxiv v2, a preprint, not in JAMA. |
| C0434 | [175] | Limitations | Prices change over time; coding/QA focus | Consolidates retired duplicate [50] (arXiv version). Prices change over time; coding/QA focus | Duplicate history recorded on the kept record. | 09 §3 | VERIFIED (duplicate identity) |  |
| C0041 | [178] | Publication Type | Peer-reviewed journal | Journal article — peer-review status UNVERIFIED | Was 'Peer-reviewed journal' without publisher evidence (09 §3). | Drexel Research Discovery repository record (fetched 29 Nov 2026): J. Healthc. Inform. Res., vol. 10, pp. 731–748, 27 May 2026, doi 10.1007/s41666-026-00239-7,  … | UNVERIFIED (peer review) | An institutional repository is not the publisher. Confirm on link.springer.com in Stage 3. |
| C0042 | [178] | Full Reference | Xiaoyang Wang, Christopher C. Yang, “MediHive: A Decentralized Agent Collective for Medical Reasoning,” Journal of Healthcare Informatics Research (as stated in … | X. Wang and C. C. Yang, “MediHive: a decentralized agent collective for medical reasoning,” J. Healthc. Inform. Res., vol. 10, pp. 731–748, 2026, doi: 10.1007/s41666-026-00239-7. [Volume, pages and DOI from the authors' institutional repository; publisher page … | Volume, pages and DOI were missing. | Drexel repository record | PARTIALLY VERIFIED | Publisher confirmation pending. |
| C0045 | [180] | Publication Type | other | Workshop poster (ICML 2026 workshop) — peer-review status UNVERIFIED | Was 'other'. ICML page lists it as a poster at the workshop 'Failure Modes in Agentic AI: Reproducible Triggers, Trace Diagnostics, and Verified Fixes'; archival status not stated (09 §3). | icml.cc/virtual/2026/77963 (fetched 29 Nov 2026); OpenReview forum GYxEWKDVEq not opened | UNVERIFIED (peer review) | arXiv 2605.10286 by the same authors is a different paper (AgentRx), not this one. |

## 4. What could not be repaired in Stage 1

| ID / scope | Open issue | Why not repaired | Where it goes |
|---|---|---|---|
| [58] | arXiv ID, year and fifth author | Microsoft Research listing gives no ID or date; no arXiv record found (29 Nov 2026) | Stage 2 search; otherwise drop before citing |
| [59] | Nature author list | PubMed page shows no authors; list taken from arXiv v3 | Stage 3 (nature.com) |
| [35] | Journal name (DOI prefix s44355) | No publisher page reached | Stage 3 |
| [178] | Publisher confirmation of J. Healthc. Inform. Res. 10:731–748 | Only the authors' institutional repository was reached | Stage 3 (link.springer.com) |
| [60] | Venue for ACM DOI 10.1145/3696410.3714877 | No venue field on arXiv; ACM page not reached | Stage 3 |
| [120] | Which World Scientific proceedings | arXiv HTML names the publisher only | Stage 3 |
| [180] | Workshop archival / peer-review status | ICML page silent; OpenReview not opened | Stage 3 |
| [17] | Published-version figures 34.7%, 85.7%, 88.7%, 95.8% | PMC full text behind captcha; nature.com page not found by search | Stage 3 (core source) |
| [29] | Whether arXiv v2 precision/recall match the EACL text | EACL PDF not read in Stage 1 | Stage 3 (core source) |
| [55] | Whether "35.1%" holds in v3 | Abstract re-check of v3 not done | Stage 3 |
| [143] | Official SDAIA URL; edition to cite | Official page not located; edition choice is decision D8 | Stage 3 / team |
| [144]–[146] | Official texts of the Saudi and Kuwaiti guidance | Only law-firm or news reports reached | Stage 3 |
| [5] | Content not read | Theme assigned from title; abstract not opened | Stage 3, or read before citing |
| [37] | Newer PhysioNet notice (24 Sep 2025) may supersede the 2023 post | A new source needs an ID [181]+, which belongs to Stage 2 | Stage 2 (add); affects D2 |
| [40]+ (139 active rows) | Bibliographic metadata not re-verified one by one | Crossref API not on the network allowlist; Scholar Sidekick returns "not subscribed"; WebFetch accepts only URLs returned by a search | Stage 3, prioritised; or allow api.crossref.org |
| 110 rows | Page, table or section of numbers never recorded | Needs re-reading each source | Stage 3 for core sources; others before citing |
| All rows except [3], [28], [59] | Retraction / correction status | Same tool limits | Stage 3 |
| 09 §1.2 items | Figures for [1], [2], [9]–[13], [15], [16], [19], [21], [26]–[28] | Stage 3 core-source checklist | Stage 3 |

## 5. Independent review of the revised workbook

`review.py` re-reads both workbooks and `03_Verified_Source_Inventory.md` from disk, independently of the repair script. Results:

| Check | Result | Detail |
|---|---|---|
| 180 records present, IDs and order unchanged | PASS | 180 rows |
| Every record carries a change reference | PASS |  |
| Original matrix preserved in frozen sheet | PASS |  |
| Every changed cell in shared columns appears in the change log | PASS | [] |
| Change IDs on rows all exist in the log | PASS |  |
| Change-log entries all have a reason | PASS |  |
| [157] retired → [40]; [50] retired → [175] | PASS |  |
| Duplicate history on kept records | PASS |  |
| Retired rows keep their original data | PASS |  |
| Exactly [23],[30],[32],[33] dropped | PASS | ['[23]', '[30]', '[32]', '[33]'] |
| Dropped rows labelled DROPPED and DO NOT CITE | PASS |  |
| Every theme is non-empty and from the controlled list | PASS | [] |
| [1]–[4], [147]–[149] are Classical CDSS | PASS |  |
| No identifiers or figures introduced without a documented supporting source | PASS | [] |
| No empty cells in key fields | PASS |  |
| Verification Status uses protocol labels only | PASS | Counter({'PARTIALLY VERIFIED': 125, 'VERIFIED': 42, 'SECONDARY ONLY': 6, 'DROPPED': 4, 'RETIRED (see kept record)': 2, 'UNVERIFIED': 1}) |
| No silent upgrade to VERIFIED (only from VERIFIED / CORRECTED+full text / full text read) | PASS | [] |
| SECONDARY rows stay SECONDARY ONLY (except documented [143]) | PASS | ['[143]'] |
| Rows with percentages are not marked “no numerical claims” | PASS | [] |
| Rows whose number locations are unrecorded are flagged (count reported) | PASS | 110 rows flagged UNVERIFIED location |
| [17] journal and preprint figures separated; 34.7% and 88.7% UNVERIFIED | PASS |  |
| [62] figures separated by arXiv version | PASS |  |
| [178], [60], [120], [180] peer review UNVERIFIED | PASS |  |
| [29] typed as EACL conference, no residual preprint claim | PASS |  |
| [1] contradiction removed | PASS |  |
| Peer-review labels agree with 03 inventory (disagreements listed) | PASS | 180 inventory entries parsed; 0 disagreements: [] |

Two checks failed on the first run and were fixed before this log was written:
1. [29] and [30] cited figures and identifiers without naming their source. The source is now named.
2. One [17] entry was punctuated so that its UNVERIFIED label could not be tied to the 34.7% claim. Fixed.

## 6. Downstream files

- The retired IDs [50] and [157] are not cited in 05–08.
- The dropped IDs [23], [30], [32] and [33] appear in 05 and 08 only, where they are already marked as dropped or not to be cited.
- 03 already flags both duplicate pairs and all four drops.
- No downstream file needed changing in Stage 1. 03 is updated in Stage 2, as the protocol directs.
