# 02 Expanded Search Log

**Chapter 2 research foundation, version 2.** Prepared 27 November 2026. This file records every search the second-stage work actually executed, the databases it could not reach, and a ready-to-run protocol for the databases that still have to be searched. It is not a Chapter 2 draft.

## 1. Honest summary of what was and was not searched

All executed searches were run on **27 November 2026** with general web search (WebSearch) and page retrieval (WebFetch), plus a handful of shell or API attempts that failed. General web search returns a page of results, not a database hit count, so **no total hit counts exist for any executed search**, and none is reported here.

| Platform | Status in the second stage | Notes |
|---|---|---|
| **Scopus** | **NOT searched** | Institutional login required. Prepared queries in §7 (not executed). |
| **Web of Science** | **NOT searched** | Login required. Prepared queries in §7 (not executed). |
| **IEEE Xplore (full text)** | **NOT searched** | Login required for full text; no IEEE search was run. Prepared queries in §7. |
| **ACM Digital Library (full text)** | **NOT searched** | Login required for full text; one ACM FAccT proceedings page was opened as a publisher page ([158]). Prepared queries in §7. |
| **Saudi Digital Library (SDL)** | **NOT searched** | Login only. The S7 stream logged its intended query as "not run". Prepared queries in §7. |
| **PubMed / PMC** | **Attempted; often blocked** | 62 log entries targeted PubMed, PMC or NCBI pages; 25 of them record a reCAPTCHA, allowlist or proxy block. The V2 run's two PubMed E-utilities attempts also failed ("URL too long"; "robots disallowed"). PubMed was therefore **not searched systematically**; individual records were opened where a web search returned them. |
| **Crossref API** | **Unavailable** | Shell requests refused (proxy 403 / no network) and WebFetch refused unlisted URLs. Isolated Crossref records were read only when a web search happened to return the record URL (for example [28], [102]). No DOI batch check was possible. |
| **Semantic Scholar API** | **Unavailable** | Proxy 403 in every attempt. |
| **OpenAlex API** | **Unavailable** | Proxy 403, allowlist refusal or "URL over 250 characters". |
| **Scholar Sidekick** (citation resolution and retraction checking) | **Unavailable** | Both calls returned "You are not subscribed to this API" (S8, first entry). No retraction checks were run through it. |
| **Google Scholar** | **Not queried directly** | Reached only indirectly through general web search. The Seminar requirement for 2.2 names "Google scholar / SDL"; neither was searched directly (see §6). |
| ACL Anthology, NeurIPS/ICLR/ICML/PMLR proceedings, arXiv, medRxiv, publisher pages (Nature portfolio, JMIR, MDPI, Frontiers, BMJ, PLOS, Springer), PhysioNet, official guidance sites (SFDA, FDA, WHO, NIST) | **Reached page by page** | Pages were opened when a web search surfaced them. This supports verification of individual records; it is **not** a systematic search of those platforms. |
| ScienceDirect, SpringerLink (as search platforms) | **NOT searched** | Individual Springer article pages were opened, but no platform search was run. |

## 2. Executed searches: totals per stream

The structured second-stage work ran in eight streams. Each stream logged every search and fetch in its own `*_searchlog.jsonl`. The table summarises those logs; the complete entries are reproduced in the Appendix and in the "Search log" sheet of `04_Evidence_Matrix.xlsx`.

| Stream | Log entries | WebSearch | WebFetch | Other (shell, Read, ToolSearch, not run) | Records screened (sum of logged values)* | Entries recording a blocked or failed access | PubMed/PMC-targeted entries (of which blocked) | Study records retained |
|---|---|---|---|---|---|---|---|---|
| S1 Classical CDSS and single-LLM CDS | 56 | 21 | 33 | 2 | 240 | 6 | 9 (3) | 30 |
| S2 RAG, attribution and claim verification | 48 | 21 | 25 | 2 | 234 | 4 | 5 (1) | 29 |
| S3 Clinical multi-agent systems | 44 | 19 | 24 | 1 | 210 | 4 | 4 (2) | 22 |
| S4 Single- vs multi-agent evidence | 60 | 25 | 33 | 2 | 280 | 5 | 0 (0) | 28 |
| S5 Safety, abstention, escalation, hybrid CDS | 44 | 27 | 15 | 2 | 314 | 6 | 5 (1) | 34 |
| S6 Benchmarks, datasets, metrics | 48 | 18 | 28 | 2 | 204 | 6 | 3 (1) | 26 |
| S7 Saudi/GCC context and guidance | 81 | 29 | 50 | 2 | 387 | 14 | 11 (7) | 24 |
| S8 Source audit of [1]–[39] | 164 | 77 | 84 | 3 | 846 | 17 | 25 (10) | 39 |
| **Total (structured streams)** | **545** | **237** | **292** | **16** | **2715** | **62** | **62 (25)** | **232** study records → 141 new matrix IDs after de-duplication, plus 39 audited |

\* "Records screened" is the sum of the values the researchers logged in `results_screened` (typically about 10 for a page of web-search results and 1 for a fetched page). It counts records looked at, **not database hits**, and it double-counts records seen in more than one search. It must not be reported as a PRISMA "records identified" figure.

**Fields the protocol asks for that the executed logs do not contain.** The JSONL logs record date, tool, target, exact query, records screened, included and excluded-with-reason. They have **no separate date-range or filter field**: general web search offers no database filters, and where a date restriction was intended it was expressed only in the query wording. The logs also record no total result counts, because none exist for web search. Both gaps are stated rather than filled.

The 193 study records from the seven thematic streams reduce to **141 new matrix IDs ([40]–[180])** once records that matched a first-pass source or another stream's record are merged. Two further duplicates remain in the matrix ([40] = [157]; [50] = [175]); see `09_Unresolved_Issues_and_Team_Decisions.md`.

## 3. The V2 extended web-research run

The independent V2 run is documented only by its key-findings file (`inputs/extended_search_v2_key_findings.md`). What that file records:

| Item | Recorded by V2 |
|---|---|
| Executed searches | **18 general web queries, labelled W1–W18.** The exact query strings, dates of each query and screening counts are **not** reproduced in the key-findings file, so they cannot be listed here. They must be obtained from the V2 run's own log; they are not reconstructed. |
| Delegated sub-search | One sub-search verified FActScore, AlignScore, RAGTruth, ALCE, MedHal and MedScore via ACL Anthology and arXiv. |
| PubMed E-utilities | Two attempts, both failed ("URL too long"; "robots disallowed"). |
| Databases not queried | Scopus, Web of Science, IEEE Xplore, ACM DL, ScienceDirect/SDL, SpringerLink, Google Scholar, Semantic Scholar, OpenAlex and Crossref. |
| Hit counts | None (general web search). |

Because the V2 query strings are missing, the V2 run is **not reproducible from the files supplied**. Its findings are treated as leads; where they conflict with the structured streams, the version with the stronger verification is preferred (see `01_Critical_Audit.md`, §8).

## 4. The first-pass log (for completeness)

The first-pass foundation (`ch2/Chapter2_Research_Foundation_Extended_Search.md`, §2) logged 22 rows, of which row 1 was a Drive search that did not find Seminar.pdf, row 20 was abandoned at the tool budget and row 21 was a delegated sub-search. It reported "about 150 unique records" and 39 retained. Those counts are approximate and were not logged per query, so they cannot be audited (see `01_Critical_Audit.md`, §2).

## 5. Screening decisions and eligibility as applied

The streams applied the shared protocol (`research_notes/.../_protocol.md`):

- **Included:** primary empirical studies, benchmark and dataset papers, systematic reviews (traced to originals where possible), peer-reviewed conference papers, preprints (labelled as such) and institutional guidance (kept separate from empirical evidence). LLM work 2022–November 2026; seminal earlier work on classical CDSS, automation bias, selective prediction and RAG.
- **Excluded, with the reason logged per entry:** vendor marketing and news or aggregator pages used as sources of findings (for example the Wolters Kluwer Medi-Span piece and MOH Seha news in S7); studies outside the GCC in the regional stream (for example a German-hospital JMIR study); records off-topic for CDS; duplicates; records not opened for lack of budget (listed as "not read" in each stream's notes, never cited).
- **Verification levels** (FULL, PARTIAL, ABSTRACT, SECONDARY) were recorded per study; SECONDARY records may not supply numbers.
- **Screening was done by one researcher per stream.** There was no second screener and no agreement statistic. This is a limitation for any claim of systematic coverage.
- **Stopping rule:** each stream stopped at its tool budget (and S7 at a WebFetch usage limit, which also interrupted S8 from 20:24 to 21:30 Riyadh time), **not at saturation**. Consequently, no "absence of studies" in these logs is a finding; it is at most a lead to be tested with the prepared searches.

## 6. Consequence for the Seminar requirement

`Seminar.pdf` (Research Track, Chapter 2, row 2.2) asks for a comparison of existing research "based on methods, datasets, evaluation metrics and reported results" and names "(Google scholar / SDL)". Neither Google Scholar nor SDL was searched directly in either pass. Before Chapter 2 is submitted, the team should run at least the SDL and Google Scholar strings in §7 and record them with the template in §7.4. Until then, Chapter 2 should describe its search as "targeted web-based searches of publisher, proceedings and preprint pages, supplemented by citation tracing", which is what was done.

## 7. Prepared-query protocol for the inaccessible databases

> **Every string in this section is PREPARED, NOT EXECUTED.** None of these searches has been run. No result counts exist for them. Do not cite them as searches performed until a team member has run them and recorded the outcome with the template in §7.4.

### 7.1 Concept blocks

Each query combines one topic block (the gap being tested) AND an LLM/agent block AND a clinical block. Terms inside a block are joined with OR.

- **LLM/agent block:** "large language model*", LLM*, GPT*, "generative AI", "foundation model*", "LLM agent*", "language agent*", agentic, "multi-agent", multiagent.
- **Clinical block (narrow, for Q1):** "clinical decision support", CDSS, "clinical decision*", diagnos*, triage, "clinical reasoning", "treatment recommendation*" (PubMed adds the MeSH heading "Decision Support Systems, Clinical").
- **Clinical block (broad, for Q2–Q7):** clinical, medical, medicine, "health care", healthcare.
- **Topic blocks** are listed in the strings below (Q1 hybrid CDS; Q2 verification; Q3 uncertainty; Q4 escalation and oversight; Q5 single vs multi-agent; Q6 benchmark governance; Q7 Saudi/GCC; Q8 seminal CDSS; Q9 general-domain single vs multi; Q10 Google Scholar).

### 7.2 Date range and filters

2022 to November 2026 for Q1–Q7 and Q10; 2023–2026 for Q9; no date limit for Q8. English only. Record any additional filter actually applied.

### 7.3 Database-specific strings

#### Q1 Hybrid deterministic–LLM and neuro-symbolic CDS (G10)

- **PubMed/MEDLINE** — PREPARED, NOT EXECUTED. Date and language are inside the string.
  ```
  ("neuro-symbolic"[tiab] OR neurosymbolic[tiab] OR "rule-based"[tiab] OR "knowledge graph*"[tiab] OR "clinical practice guideline*"[tiab] OR "executable guideline*"[tiab] OR "decision tree*"[tiab] OR "clinical decision rule*"[tiab] OR "clinical calculator*"[tiab] OR "constraint satisfaction"[tiab] OR "SMT solver"[tiab] OR "formal verification"[tiab] OR guardrail*[tiab] OR deterministic[tiab] OR "symbolic reasoning"[tiab]) AND ("large language model*"[tiab] OR LLM*[tiab] OR GPT*[tiab] OR "generative AI"[tiab] OR "foundation model*"[tiab] OR "LLM agent*"[tiab] OR "language agent*"[tiab] OR agentic[tiab] OR "multi-agent"[tiab] OR multiagent[tiab]) AND ("Decision Support Systems, Clinical"[MeSH] OR "clinical decision support"[tiab] OR CDSS[tiab] OR "clinical decision*"[tiab] OR diagnos*[tiab] OR triage[tiab] OR "clinical reasoning"[tiab] OR "treatment recommendation*"[tiab]) AND 2022:2026[dp] AND english[la]
  ```
- **Scopus** — PREPARED, NOT EXECUTED. Document types: article, conference paper, review; add `AND DOCTYPE(ar OR cp OR re)` if the interface allows.
  ```
  TITLE-ABS-KEY(("neuro-symbolic" OR neurosymbolic OR "rule-based" OR "knowledge graph*" OR "clinical practice guideline*" OR "executable guideline*" OR "decision tree*" OR "clinical decision rule*" OR "clinical calculator*" OR "constraint satisfaction" OR "SMT solver" OR "formal verification" OR guardrail* OR deterministic OR "symbolic reasoning") AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND ("clinical decision support" OR CDSS OR "clinical decision*" OR diagnos* OR triage OR "clinical reasoning" OR "treatment recommendation*")) AND PUBYEAR > 2021 AND PUBYEAR < 2027 AND LANGUAGE(english)
  ```
- **Web of Science Core Collection** — PREPARED, NOT EXECUTED. Run in Advanced Search; set the index to all Core Collection editions.
  ```
  TS=(("neuro-symbolic" OR neurosymbolic OR "rule-based" OR "knowledge graph*" OR "clinical practice guideline*" OR "executable guideline*" OR "decision tree*" OR "clinical decision rule*" OR "clinical calculator*" OR "constraint satisfaction" OR "SMT solver" OR "formal verification" OR guardrail* OR deterministic OR "symbolic reasoning") AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND ("clinical decision support" OR CDSS OR "clinical decision*" OR diagnos* OR triage OR "clinical reasoning" OR "treatment recommendation*")) AND PY=(2022-2026)
  ```
- **IEEE Xplore (command search)** — PREPARED, NOT EXECUTED. Set Year 2022–2026 in the filters. Wildcards inside quoted phrases were removed for this interface. If the string exceeds the interface's term or wildcard limits, split it at the first AND-block and record each part.
  ```
  ("All Metadata":"neuro-symbolic" OR "All Metadata":neurosymbolic OR "All Metadata":"rule-based" OR "All Metadata":"knowledge graph" OR "All Metadata":"clinical practice guideline" OR "All Metadata":"executable guideline" OR "All Metadata":"decision tree" OR "All Metadata":"clinical decision rule" OR "All Metadata":"clinical calculator" OR "All Metadata":"constraint satisfaction" OR "All Metadata":"SMT solver" OR "All Metadata":"formal verification" OR "All Metadata":guardrail* OR "All Metadata":deterministic OR "All Metadata":"symbolic reasoning") AND ("All Metadata":"large language model" OR "All Metadata":LLM* OR "All Metadata":GPT* OR "All Metadata":"generative AI" OR "All Metadata":"foundation model" OR "All Metadata":"LLM agent" OR "All Metadata":"language agent" OR "All Metadata":agentic OR "All Metadata":"multi-agent" OR "All Metadata":multiagent) AND ("All Metadata":"clinical decision support" OR "All Metadata":CDSS OR "All Metadata":"clinical decision" OR "All Metadata":diagnos* OR "All Metadata":triage OR "All Metadata":"clinical reasoning" OR "All Metadata":"treatment recommendation")
  ```
- **ACM Digital Library** — PREPARED, NOT EXECUTED. Set Publication Date 2022–2026 in Advanced Search; if the field syntax is rejected, rebuild it in the Advanced Search form (Abstract field) and record the string the interface displays.
  ```
  Abstract:("neuro-symbolic" OR neurosymbolic OR "rule-based" OR "knowledge graph*" OR "clinical practice guideline*" OR "executable guideline*" OR "decision tree*" OR "clinical decision rule*" OR "clinical calculator*" OR "constraint satisfaction" OR "SMT solver" OR "formal verification" OR guardrail* OR deterministic OR "symbolic reasoning") AND Abstract:("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND Abstract:("clinical decision support" OR CDSS OR "clinical decision*" OR diagnos* OR triage OR "clinical reasoning" OR "treatment recommendation*")
  ```
- **Saudi Digital Library (federated search)** — PREPARED, NOT EXECUTED. Use Advanced Search, Title/Abstract fields where offered (otherwise all fields), date 2022–2026, English. Record which underlying databases SDL federated for the run.
  ```
  ("neuro-symbolic" OR neurosymbolic OR "rule-based" OR "knowledge graph*" OR "clinical practice guideline*" OR "executable guideline*" OR "decision tree*" OR "clinical decision rule*" OR "clinical calculator*" OR "constraint satisfaction" OR "SMT solver" OR "formal verification" OR guardrail* OR deterministic OR "symbolic reasoning") AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND ("clinical decision support" OR CDSS OR "clinical decision*" OR diagnos* OR triage OR "clinical reasoning" OR "treatment recommendation*")
  ```

#### Q2 Claim verification, attribution and evidence faithfulness (G6, G11)

- **PubMed/MEDLINE** — PREPARED, NOT EXECUTED. Date and language are inside the string.
  ```
  ("claim verification"[tiab] OR "fact verification"[tiab] OR "fact-check*"[tiab] OR attribution[tiab] OR "citation support"[tiab] OR "citation accuracy"[tiab] OR faithfulness[tiab] OR "factual consistency"[tiab] OR "natural language inference"[tiab] OR "hallucination detection"[tiab] OR FActScore[tiab] OR AlignScore[tiab] OR RAGTruth[tiab] OR "source verification"[tiab]) AND ("large language model*"[tiab] OR LLM*[tiab] OR GPT*[tiab] OR "generative AI"[tiab] OR "foundation model*"[tiab] OR "LLM agent*"[tiab] OR "language agent*"[tiab] OR agentic[tiab] OR "multi-agent"[tiab] OR multiagent[tiab]) AND (clinical[tiab] OR medical[tiab] OR medicine[tiab] OR "health care"[tiab] OR healthcare[tiab]) AND 2022:2026[dp] AND english[la]
  ```
- **Scopus** — PREPARED, NOT EXECUTED. Document types: article, conference paper, review; add `AND DOCTYPE(ar OR cp OR re)` if the interface allows.
  ```
  TITLE-ABS-KEY(("claim verification" OR "fact verification" OR "fact-check*" OR attribution OR "citation support" OR "citation accuracy" OR faithfulness OR "factual consistency" OR "natural language inference" OR "hallucination detection" OR FActScore OR AlignScore OR RAGTruth OR "source verification") AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PUBYEAR > 2021 AND PUBYEAR < 2027 AND LANGUAGE(english)
  ```
- **Web of Science Core Collection** — PREPARED, NOT EXECUTED. Run in Advanced Search; set the index to all Core Collection editions.
  ```
  TS=(("claim verification" OR "fact verification" OR "fact-check*" OR attribution OR "citation support" OR "citation accuracy" OR faithfulness OR "factual consistency" OR "natural language inference" OR "hallucination detection" OR FActScore OR AlignScore OR RAGTruth OR "source verification") AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PY=(2022-2026)
  ```
- **IEEE Xplore (command search)** — PREPARED, NOT EXECUTED. Set Year 2022–2026 in the filters. Wildcards inside quoted phrases were removed for this interface. If the string exceeds the interface's term or wildcard limits, split it at the first AND-block and record each part.
  ```
  ("All Metadata":"claim verification" OR "All Metadata":"fact verification" OR "All Metadata":"fact-check" OR "All Metadata":attribution OR "All Metadata":"citation support" OR "All Metadata":"citation accuracy" OR "All Metadata":faithfulness OR "All Metadata":"factual consistency" OR "All Metadata":"natural language inference" OR "All Metadata":"hallucination detection" OR "All Metadata":FActScore OR "All Metadata":AlignScore OR "All Metadata":RAGTruth OR "All Metadata":"source verification") AND ("All Metadata":"large language model" OR "All Metadata":LLM* OR "All Metadata":GPT* OR "All Metadata":"generative AI" OR "All Metadata":"foundation model" OR "All Metadata":"LLM agent" OR "All Metadata":"language agent" OR "All Metadata":agentic OR "All Metadata":"multi-agent" OR "All Metadata":multiagent) AND ("All Metadata":clinical OR "All Metadata":medical OR "All Metadata":medicine OR "All Metadata":"health care" OR "All Metadata":healthcare)
  ```
- **ACM Digital Library** — PREPARED, NOT EXECUTED. Set Publication Date 2022–2026 in Advanced Search; if the field syntax is rejected, rebuild it in the Advanced Search form (Abstract field) and record the string the interface displays.
  ```
  Abstract:("claim verification" OR "fact verification" OR "fact-check*" OR attribution OR "citation support" OR "citation accuracy" OR faithfulness OR "factual consistency" OR "natural language inference" OR "hallucination detection" OR FActScore OR AlignScore OR RAGTruth OR "source verification") AND Abstract:("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND Abstract:(clinical OR medical OR medicine OR "health care" OR healthcare)
  ```
- **Saudi Digital Library (federated search)** — PREPARED, NOT EXECUTED. Use Advanced Search, Title/Abstract fields where offered (otherwise all fields), date 2022–2026, English. Record which underlying databases SDL federated for the run.
  ```
  ("claim verification" OR "fact verification" OR "fact-check*" OR attribution OR "citation support" OR "citation accuracy" OR faithfulness OR "factual consistency" OR "natural language inference" OR "hallucination detection" OR FActScore OR AlignScore OR RAGTruth OR "source verification") AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (clinical OR medical OR medicine OR "health care" OR healthcare)
  ```

#### Q3 Uncertainty, abstention and information seeking (G3)

- **PubMed/MEDLINE** — PREPARED, NOT EXECUTED. Date and language are inside the string.
  ```
  (abstain*[tiab] OR abstention[tiab] OR "selective prediction"[tiab] OR "selective classification"[tiab] OR "conformal prediction"[tiab] OR calibrat*[tiab] OR "self-consistency"[tiab] OR "uncertainty estimation"[tiab] OR "uncertainty quantification"[tiab] OR overconfiden*[tiab] OR "information seeking"[tiab] OR "follow-up question*"[tiab] OR "clarifying question*"[tiab] OR answerab*[tiab]) AND ("large language model*"[tiab] OR LLM*[tiab] OR GPT*[tiab] OR "generative AI"[tiab] OR "foundation model*"[tiab] OR "LLM agent*"[tiab] OR "language agent*"[tiab] OR agentic[tiab] OR "multi-agent"[tiab] OR multiagent[tiab]) AND (clinical[tiab] OR medical[tiab] OR medicine[tiab] OR "health care"[tiab] OR healthcare[tiab]) AND 2022:2026[dp] AND english[la]
  ```
- **Scopus** — PREPARED, NOT EXECUTED. Document types: article, conference paper, review; add `AND DOCTYPE(ar OR cp OR re)` if the interface allows.
  ```
  TITLE-ABS-KEY((abstain* OR abstention OR "selective prediction" OR "selective classification" OR "conformal prediction" OR calibrat* OR "self-consistency" OR "uncertainty estimation" OR "uncertainty quantification" OR overconfiden* OR "information seeking" OR "follow-up question*" OR "clarifying question*" OR answerab*) AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PUBYEAR > 2021 AND PUBYEAR < 2027 AND LANGUAGE(english)
  ```
- **Web of Science Core Collection** — PREPARED, NOT EXECUTED. Run in Advanced Search; set the index to all Core Collection editions.
  ```
  TS=((abstain* OR abstention OR "selective prediction" OR "selective classification" OR "conformal prediction" OR calibrat* OR "self-consistency" OR "uncertainty estimation" OR "uncertainty quantification" OR overconfiden* OR "information seeking" OR "follow-up question*" OR "clarifying question*" OR answerab*) AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PY=(2022-2026)
  ```
- **IEEE Xplore (command search)** — PREPARED, NOT EXECUTED. Set Year 2022–2026 in the filters. Wildcards inside quoted phrases were removed for this interface. If the string exceeds the interface's term or wildcard limits, split it at the first AND-block and record each part.
  ```
  ("All Metadata":abstain* OR "All Metadata":abstention OR "All Metadata":"selective prediction" OR "All Metadata":"selective classification" OR "All Metadata":"conformal prediction" OR "All Metadata":calibrat* OR "All Metadata":"self-consistency" OR "All Metadata":"uncertainty estimation" OR "All Metadata":"uncertainty quantification" OR "All Metadata":overconfiden* OR "All Metadata":"information seeking" OR "All Metadata":"follow-up question" OR "All Metadata":"clarifying question" OR "All Metadata":answerab*) AND ("All Metadata":"large language model" OR "All Metadata":LLM* OR "All Metadata":GPT* OR "All Metadata":"generative AI" OR "All Metadata":"foundation model" OR "All Metadata":"LLM agent" OR "All Metadata":"language agent" OR "All Metadata":agentic OR "All Metadata":"multi-agent" OR "All Metadata":multiagent) AND ("All Metadata":clinical OR "All Metadata":medical OR "All Metadata":medicine OR "All Metadata":"health care" OR "All Metadata":healthcare)
  ```
- **ACM Digital Library** — PREPARED, NOT EXECUTED. Set Publication Date 2022–2026 in Advanced Search; if the field syntax is rejected, rebuild it in the Advanced Search form (Abstract field) and record the string the interface displays.
  ```
  Abstract:(abstain* OR abstention OR "selective prediction" OR "selective classification" OR "conformal prediction" OR calibrat* OR "self-consistency" OR "uncertainty estimation" OR "uncertainty quantification" OR overconfiden* OR "information seeking" OR "follow-up question*" OR "clarifying question*" OR answerab*) AND Abstract:("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND Abstract:(clinical OR medical OR medicine OR "health care" OR healthcare)
  ```
- **Saudi Digital Library (federated search)** — PREPARED, NOT EXECUTED. Use Advanced Search, Title/Abstract fields where offered (otherwise all fields), date 2022–2026, English. Record which underlying databases SDL federated for the run.
  ```
  (abstain* OR abstention OR "selective prediction" OR "selective classification" OR "conformal prediction" OR calibrat* OR "self-consistency" OR "uncertainty estimation" OR "uncertainty quantification" OR overconfiden* OR "information seeking" OR "follow-up question*" OR "clarifying question*" OR answerab*) AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (clinical OR medical OR medicine OR "health care" OR healthcare)
  ```

#### Q4 Escalation, triage safety and human oversight (G4, G9)

- **PubMed/MEDLINE** — PREPARED, NOT EXECUTED. Date and language are inside the string.
  ```
  (triage[tiab] OR undertriage[tiab] OR "under-triage"[tiab] OR overtriage[tiab] OR "over-triage"[tiab] OR escalat*[tiab] OR "red flag*"[tiab] OR "automation bias"[tiab] OR "human-in-the-loop"[tiab] OR "human oversight"[tiab] OR "clinician-AI"[tiab] OR "physician-AI"[tiab] OR "human-AI collaboration"[tiab] OR deferral[tiab]) AND ("large language model*"[tiab] OR LLM*[tiab] OR GPT*[tiab] OR "generative AI"[tiab] OR "foundation model*"[tiab] OR "LLM agent*"[tiab] OR "language agent*"[tiab] OR agentic[tiab] OR "multi-agent"[tiab] OR multiagent[tiab]) AND (clinical[tiab] OR medical[tiab] OR medicine[tiab] OR "health care"[tiab] OR healthcare[tiab]) AND 2022:2026[dp] AND english[la]
  ```
- **Scopus** — PREPARED, NOT EXECUTED. Document types: article, conference paper, review; add `AND DOCTYPE(ar OR cp OR re)` if the interface allows.
  ```
  TITLE-ABS-KEY((triage OR undertriage OR "under-triage" OR overtriage OR "over-triage" OR escalat* OR "red flag*" OR "automation bias" OR "human-in-the-loop" OR "human oversight" OR "clinician-AI" OR "physician-AI" OR "human-AI collaboration" OR deferral) AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PUBYEAR > 2021 AND PUBYEAR < 2027 AND LANGUAGE(english)
  ```
- **Web of Science Core Collection** — PREPARED, NOT EXECUTED. Run in Advanced Search; set the index to all Core Collection editions.
  ```
  TS=((triage OR undertriage OR "under-triage" OR overtriage OR "over-triage" OR escalat* OR "red flag*" OR "automation bias" OR "human-in-the-loop" OR "human oversight" OR "clinician-AI" OR "physician-AI" OR "human-AI collaboration" OR deferral) AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PY=(2022-2026)
  ```
- **IEEE Xplore (command search)** — PREPARED, NOT EXECUTED. Set Year 2022–2026 in the filters. Wildcards inside quoted phrases were removed for this interface. If the string exceeds the interface's term or wildcard limits, split it at the first AND-block and record each part.
  ```
  ("All Metadata":triage OR "All Metadata":undertriage OR "All Metadata":"under-triage" OR "All Metadata":overtriage OR "All Metadata":"over-triage" OR "All Metadata":escalat* OR "All Metadata":"red flag" OR "All Metadata":"automation bias" OR "All Metadata":"human-in-the-loop" OR "All Metadata":"human oversight" OR "All Metadata":"clinician-AI" OR "All Metadata":"physician-AI" OR "All Metadata":"human-AI collaboration" OR "All Metadata":deferral) AND ("All Metadata":"large language model" OR "All Metadata":LLM* OR "All Metadata":GPT* OR "All Metadata":"generative AI" OR "All Metadata":"foundation model" OR "All Metadata":"LLM agent" OR "All Metadata":"language agent" OR "All Metadata":agentic OR "All Metadata":"multi-agent" OR "All Metadata":multiagent) AND ("All Metadata":clinical OR "All Metadata":medical OR "All Metadata":medicine OR "All Metadata":"health care" OR "All Metadata":healthcare)
  ```
- **ACM Digital Library** — PREPARED, NOT EXECUTED. Set Publication Date 2022–2026 in Advanced Search; if the field syntax is rejected, rebuild it in the Advanced Search form (Abstract field) and record the string the interface displays.
  ```
  Abstract:(triage OR undertriage OR "under-triage" OR overtriage OR "over-triage" OR escalat* OR "red flag*" OR "automation bias" OR "human-in-the-loop" OR "human oversight" OR "clinician-AI" OR "physician-AI" OR "human-AI collaboration" OR deferral) AND Abstract:("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND Abstract:(clinical OR medical OR medicine OR "health care" OR healthcare)
  ```
- **Saudi Digital Library (federated search)** — PREPARED, NOT EXECUTED. Use Advanced Search, Title/Abstract fields where offered (otherwise all fields), date 2022–2026, English. Record which underlying databases SDL federated for the run.
  ```
  (triage OR undertriage OR "under-triage" OR overtriage OR "over-triage" OR escalat* OR "red flag*" OR "automation bias" OR "human-in-the-loop" OR "human oversight" OR "clinician-AI" OR "physician-AI" OR "human-AI collaboration" OR deferral) AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (clinical OR medical OR medicine OR "health care" OR healthcare)
  ```

#### Q5 Single- vs multi-agent comparisons and compute confounds, medical arm (G7)

- **PubMed/MEDLINE** — PREPARED, NOT EXECUTED. Date and language are inside the string.
  ```
  ("single-agent"[tiab] OR "single agent"[tiab] OR "single LLM"[tiab] OR "self-consistency"[tiab] OR "majority vot*"[tiab] OR "compute-matched"[tiab] OR "token budget"[tiab] OR "test-time compute"[tiab] OR "inference cost"[tiab] OR ablation[tiab]) AND ("multi-agent"[tiab] OR multiagent[tiab] OR "agent collaboration"[tiab] OR "multi-agent debate"[tiab] OR "agent system*"[tiab]) AND (clinical[tiab] OR medical[tiab] OR medicine[tiab] OR "health care"[tiab] OR healthcare[tiab]) AND 2022:2026[dp] AND english[la]
  ```
- **Scopus** — PREPARED, NOT EXECUTED. Document types: article, conference paper, review; add `AND DOCTYPE(ar OR cp OR re)` if the interface allows.
  ```
  TITLE-ABS-KEY(("single-agent" OR "single agent" OR "single LLM" OR "self-consistency" OR "majority vot*" OR "compute-matched" OR "token budget" OR "test-time compute" OR "inference cost" OR ablation) AND ("multi-agent" OR multiagent OR "agent collaboration" OR "multi-agent debate" OR "agent system*") AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PUBYEAR > 2021 AND PUBYEAR < 2027 AND LANGUAGE(english)
  ```
- **Web of Science Core Collection** — PREPARED, NOT EXECUTED. Run in Advanced Search; set the index to all Core Collection editions.
  ```
  TS=(("single-agent" OR "single agent" OR "single LLM" OR "self-consistency" OR "majority vot*" OR "compute-matched" OR "token budget" OR "test-time compute" OR "inference cost" OR ablation) AND ("multi-agent" OR multiagent OR "agent collaboration" OR "multi-agent debate" OR "agent system*") AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PY=(2022-2026)
  ```
- **IEEE Xplore (command search)** — PREPARED, NOT EXECUTED. Set Year 2022–2026 in the filters. Wildcards inside quoted phrases were removed for this interface. If the string exceeds the interface's term or wildcard limits, split it at the first AND-block and record each part.
  ```
  ("All Metadata":"single-agent" OR "All Metadata":"single agent" OR "All Metadata":"single LLM" OR "All Metadata":"self-consistency" OR "All Metadata":"majority vot" OR "All Metadata":"compute-matched" OR "All Metadata":"token budget" OR "All Metadata":"test-time compute" OR "All Metadata":"inference cost" OR "All Metadata":ablation) AND ("All Metadata":"multi-agent" OR "All Metadata":multiagent OR "All Metadata":"agent collaboration" OR "All Metadata":"multi-agent debate" OR "All Metadata":"agent system") AND ("All Metadata":clinical OR "All Metadata":medical OR "All Metadata":medicine OR "All Metadata":"health care" OR "All Metadata":healthcare)
  ```
- **ACM Digital Library** — PREPARED, NOT EXECUTED. Set Publication Date 2022–2026 in Advanced Search; if the field syntax is rejected, rebuild it in the Advanced Search form (Abstract field) and record the string the interface displays.
  ```
  Abstract:("single-agent" OR "single agent" OR "single LLM" OR "self-consistency" OR "majority vot*" OR "compute-matched" OR "token budget" OR "test-time compute" OR "inference cost" OR ablation) AND Abstract:("multi-agent" OR multiagent OR "agent collaboration" OR "multi-agent debate" OR "agent system*") AND Abstract:(clinical OR medical OR medicine OR "health care" OR healthcare)
  ```
- **Saudi Digital Library (federated search)** — PREPARED, NOT EXECUTED. Use Advanced Search, Title/Abstract fields where offered (otherwise all fields), date 2022–2026, English. Record which underlying databases SDL federated for the run.
  ```
  ("single-agent" OR "single agent" OR "single LLM" OR "self-consistency" OR "majority vot*" OR "compute-matched" OR "token budget" OR "test-time compute" OR "inference cost" OR ablation) AND ("multi-agent" OR multiagent OR "agent collaboration" OR "multi-agent debate" OR "agent system*") AND (clinical OR medical OR medicine OR "health care" OR healthcare)
  ```

#### Q6 Benchmark governance and label validity (G5, G12)

- **PubMed/MEDLINE** — PREPARED, NOT EXECUTED. Date and language are inside the string.
  ```
  (licen*[tiab] OR "data use agreement"[tiab] OR "credentialed access"[tiab] OR contamination[tiab] OR "label error*"[tiab] OR "label noise"[tiab] OR "inter-rater"[tiab] OR "annotation quality"[tiab] OR "reference standard"[tiab]) AND ("large language model*"[tiab] OR LLM*[tiab] OR GPT*[tiab] OR "generative AI"[tiab] OR "foundation model*"[tiab] OR "LLM agent*"[tiab] OR "language agent*"[tiab] OR agentic[tiab] OR "multi-agent"[tiab] OR multiagent[tiab]) AND (MIMIC-IV[tiab] OR "MIMIC-IV-Ext-CDM"[tiab] OR MedQA[tiab] OR MedMCQA[tiab] OR PubMedQA[tiab] OR "MedCalc-Bench"[tiab] OR HealthBench[tiab] OR MedHELM[tiab] OR "CRAFT-MD"[tiab] OR AgentClinic[tiab] OR MedAgentBench[tiab] OR MedAgentBoard[tiab] OR "medical benchmark*"[tiab] OR "clinical benchmark*"[tiab]) AND 2022:2026[dp] AND english[la]
  ```
- **Scopus** — PREPARED, NOT EXECUTED. Document types: article, conference paper, review; add `AND DOCTYPE(ar OR cp OR re)` if the interface allows.
  ```
  TITLE-ABS-KEY((licen* OR "data use agreement" OR "credentialed access" OR contamination OR "label error*" OR "label noise" OR "inter-rater" OR "annotation quality" OR "reference standard") AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (MIMIC-IV OR "MIMIC-IV-Ext-CDM" OR MedQA OR MedMCQA OR PubMedQA OR "MedCalc-Bench" OR HealthBench OR MedHELM OR "CRAFT-MD" OR AgentClinic OR MedAgentBench OR MedAgentBoard OR "medical benchmark*" OR "clinical benchmark*")) AND PUBYEAR > 2021 AND PUBYEAR < 2027 AND LANGUAGE(english)
  ```
- **Web of Science Core Collection** — PREPARED, NOT EXECUTED. Run in Advanced Search; set the index to all Core Collection editions.
  ```
  TS=((licen* OR "data use agreement" OR "credentialed access" OR contamination OR "label error*" OR "label noise" OR "inter-rater" OR "annotation quality" OR "reference standard") AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (MIMIC-IV OR "MIMIC-IV-Ext-CDM" OR MedQA OR MedMCQA OR PubMedQA OR "MedCalc-Bench" OR HealthBench OR MedHELM OR "CRAFT-MD" OR AgentClinic OR MedAgentBench OR MedAgentBoard OR "medical benchmark*" OR "clinical benchmark*")) AND PY=(2022-2026)
  ```
- **IEEE Xplore (command search)** — PREPARED, NOT EXECUTED. Set Year 2022–2026 in the filters. Wildcards inside quoted phrases were removed for this interface. If the string exceeds the interface's term or wildcard limits, split it at the first AND-block and record each part.
  ```
  ("All Metadata":licen* OR "All Metadata":"data use agreement" OR "All Metadata":"credentialed access" OR "All Metadata":contamination OR "All Metadata":"label error" OR "All Metadata":"label noise" OR "All Metadata":"inter-rater" OR "All Metadata":"annotation quality" OR "All Metadata":"reference standard") AND ("All Metadata":"large language model" OR "All Metadata":LLM* OR "All Metadata":GPT* OR "All Metadata":"generative AI" OR "All Metadata":"foundation model" OR "All Metadata":"LLM agent" OR "All Metadata":"language agent" OR "All Metadata":agentic OR "All Metadata":"multi-agent" OR "All Metadata":multiagent) AND ("All Metadata":MIMIC-IV OR "All Metadata":"MIMIC-IV-Ext-CDM" OR "All Metadata":MedQA OR "All Metadata":MedMCQA OR "All Metadata":PubMedQA OR "All Metadata":"MedCalc-Bench" OR "All Metadata":HealthBench OR "All Metadata":MedHELM OR "All Metadata":"CRAFT-MD" OR "All Metadata":AgentClinic OR "All Metadata":MedAgentBench OR "All Metadata":MedAgentBoard OR "All Metadata":"medical benchmark" OR "All Metadata":"clinical benchmark")
  ```
- **ACM Digital Library** — PREPARED, NOT EXECUTED. Set Publication Date 2022–2026 in Advanced Search; if the field syntax is rejected, rebuild it in the Advanced Search form (Abstract field) and record the string the interface displays.
  ```
  Abstract:(licen* OR "data use agreement" OR "credentialed access" OR contamination OR "label error*" OR "label noise" OR "inter-rater" OR "annotation quality" OR "reference standard") AND Abstract:("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND Abstract:(MIMIC-IV OR "MIMIC-IV-Ext-CDM" OR MedQA OR MedMCQA OR PubMedQA OR "MedCalc-Bench" OR HealthBench OR MedHELM OR "CRAFT-MD" OR AgentClinic OR MedAgentBench OR MedAgentBoard OR "medical benchmark*" OR "clinical benchmark*")
  ```
- **Saudi Digital Library (federated search)** — PREPARED, NOT EXECUTED. Use Advanced Search, Title/Abstract fields where offered (otherwise all fields), date 2022–2026, English. Record which underlying databases SDL federated for the run.
  ```
  (licen* OR "data use agreement" OR "credentialed access" OR contamination OR "label error*" OR "label noise" OR "inter-rater" OR "annotation quality" OR "reference standard") AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent) AND (MIMIC-IV OR "MIMIC-IV-Ext-CDM" OR MedQA OR MedMCQA OR PubMedQA OR "MedCalc-Bench" OR HealthBench OR MedHELM OR "CRAFT-MD" OR AgentClinic OR MedAgentBench OR MedAgentBoard OR "medical benchmark*" OR "clinical benchmark*")
  ```

#### Q7 Saudi Arabia and GCC (G13)

- **PubMed/MEDLINE** — PREPARED, NOT EXECUTED. Date and language are inside the string.
  ```
  (Saudi[tiab] OR KSA[tiab] OR Riyadh[tiab] OR Jeddah[tiab] OR Dammam[tiab] OR GCC[tiab] OR Gulf[tiab] OR Qatar[tiab] OR UAE[tiab] OR "United Arab Emirates"[tiab] OR Kuwait[tiab] OR Oman[tiab] OR Bahrain[tiab] OR Arabic[tiab]) AND ("large language model*"[tiab] OR LLM*[tiab] OR GPT*[tiab] OR "generative AI"[tiab] OR "foundation model*"[tiab] OR "LLM agent*"[tiab] OR "language agent*"[tiab] OR agentic[tiab] OR "multi-agent"[tiab] OR multiagent[tiab] OR "artificial intelligence"[tiab] OR "clinical decision support"[tiab] OR CDSS[tiab]) AND (clinical[tiab] OR medical[tiab] OR medicine[tiab] OR "health care"[tiab] OR healthcare[tiab]) AND 2022:2026[dp] AND english[la]
  ```
- **Scopus** — PREPARED, NOT EXECUTED. Document types: article, conference paper, review; add `AND DOCTYPE(ar OR cp OR re)` if the interface allows.
  ```
  TITLE-ABS-KEY((Saudi OR KSA OR Riyadh OR Jeddah OR Dammam OR GCC OR Gulf OR Qatar OR UAE OR "United Arab Emirates" OR Kuwait OR Oman OR Bahrain OR Arabic) AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent OR "artificial intelligence" OR "clinical decision support" OR CDSS) AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PUBYEAR > 2021 AND PUBYEAR < 2027 AND LANGUAGE(english)
  ```
- **Web of Science Core Collection** — PREPARED, NOT EXECUTED. Run in Advanced Search; set the index to all Core Collection editions.
  ```
  TS=((Saudi OR KSA OR Riyadh OR Jeddah OR Dammam OR GCC OR Gulf OR Qatar OR UAE OR "United Arab Emirates" OR Kuwait OR Oman OR Bahrain OR Arabic) AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent OR "artificial intelligence" OR "clinical decision support" OR CDSS) AND (clinical OR medical OR medicine OR "health care" OR healthcare)) AND PY=(2022-2026)
  ```
- **IEEE Xplore (command search)** — PREPARED, NOT EXECUTED. Set Year 2022–2026 in the filters. Wildcards inside quoted phrases were removed for this interface. If the string exceeds the interface's term or wildcard limits, split it at the first AND-block and record each part.
  ```
  ("All Metadata":Saudi OR "All Metadata":KSA OR "All Metadata":Riyadh OR "All Metadata":Jeddah OR "All Metadata":Dammam OR "All Metadata":GCC OR "All Metadata":Gulf OR "All Metadata":Qatar OR "All Metadata":UAE OR "All Metadata":"United Arab Emirates" OR "All Metadata":Kuwait OR "All Metadata":Oman OR "All Metadata":Bahrain OR "All Metadata":Arabic) AND ("All Metadata":"large language model" OR "All Metadata":LLM* OR "All Metadata":GPT* OR "All Metadata":"generative AI" OR "All Metadata":"foundation model" OR "All Metadata":"LLM agent" OR "All Metadata":"language agent" OR "All Metadata":agentic OR "All Metadata":"multi-agent" OR "All Metadata":multiagent OR "All Metadata":"artificial intelligence" OR "All Metadata":"clinical decision support" OR "All Metadata":CDSS) AND ("All Metadata":clinical OR "All Metadata":medical OR "All Metadata":medicine OR "All Metadata":"health care" OR "All Metadata":healthcare)
  ```
- **ACM Digital Library** — PREPARED, NOT EXECUTED. Set Publication Date 2022–2026 in Advanced Search; if the field syntax is rejected, rebuild it in the Advanced Search form (Abstract field) and record the string the interface displays.
  ```
  Abstract:(Saudi OR KSA OR Riyadh OR Jeddah OR Dammam OR GCC OR Gulf OR Qatar OR UAE OR "United Arab Emirates" OR Kuwait OR Oman OR Bahrain OR Arabic) AND Abstract:("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent OR "artificial intelligence" OR "clinical decision support" OR CDSS) AND Abstract:(clinical OR medical OR medicine OR "health care" OR healthcare)
  ```
- **Saudi Digital Library (federated search)** — PREPARED, NOT EXECUTED. Use Advanced Search, Title/Abstract fields where offered (otherwise all fields), date 2022–2026, English. Record which underlying databases SDL federated for the run.
  ```
  (Saudi OR KSA OR Riyadh OR Jeddah OR Dammam OR GCC OR Gulf OR Qatar OR UAE OR "United Arab Emirates" OR Kuwait OR Oman OR Bahrain OR Arabic) AND ("large language model*" OR LLM* OR GPT* OR "generative AI" OR "foundation model*" OR "LLM agent*" OR "language agent*" OR agentic OR "multi-agent" OR multiagent OR "artificial intelligence" OR "clinical decision support" OR CDSS) AND (clinical OR medical OR medicine OR "health care" OR healthcare)
  ```

#### Q8 Seminal classical-CDSS arm (no date limit)

- **PubMed/MEDLINE** — PREPARED, NOT EXECUTED.
  ```
  ("Decision Support Systems, Clinical"[MeSH] OR "clinical decision support"[tiab] OR CDSS[tiab] OR "computerized decision support"[tiab] OR "computerised decision support"[tiab]) AND ("alert fatigue"[tiab] OR override*[tiab] OR "automation bias"[tiab] OR "external validation"[tiab]) AND english[la]
  ```
- **Scopus** — PREPARED, NOT EXECUTED.
  ```
  TITLE-ABS-KEY(("clinical decision support" OR CDSS OR "computerized decision support" OR "computerised decision support") AND ("alert fatigue" OR override* OR "automation bias" OR "external validation")) AND LANGUAGE(english)
  ```
- **Web of Science** — PREPARED, NOT EXECUTED.
  ```
  TS=(("clinical decision support" OR CDSS OR "computerized decision support" OR "computerised decision support") AND ("alert fatigue" OR override* OR "automation bias" OR "external validation"))
  ```

#### Q9 General-domain single- vs multi-agent arm (no clinical block; 2023–2026)

- **Scopus** — PREPARED, NOT EXECUTED.
  ```
  TITLE-ABS-KEY(("single-agent" OR "single agent" OR "single LLM" OR "self-consistency" OR "majority vot*" OR "compute-matched" OR "token budget" OR "test-time compute" OR "inference cost" OR ablation) AND ("multi-agent" OR multiagent OR "agent collaboration" OR "multi-agent debate" OR "agent system*") AND ("large language model*" OR LLM*)) AND PUBYEAR > 2022 AND PUBYEAR < 2027
  ```
- **IEEE Xplore** — PREPARED, NOT EXECUTED.
  ```
  ("All Metadata":"single-agent" OR "All Metadata":"single agent" OR "All Metadata":"single LLM" OR "All Metadata":"self-consistency" OR "All Metadata":"majority vot" OR "All Metadata":"compute-matched" OR "All Metadata":"token budget" OR "All Metadata":"test-time compute" OR "All Metadata":"inference cost" OR "All Metadata":ablation) AND ("All Metadata":"multi-agent" OR "All Metadata":multiagent OR "All Metadata":"agent collaboration" OR "All Metadata":"multi-agent debate" OR "All Metadata":"agent system") AND ("All Metadata":"large language model" OR "All Metadata":LLM)
  ```
- **ACM Digital Library** — PREPARED, NOT EXECUTED.
  ```
  Abstract:("single-agent" OR "single agent" OR "single LLM" OR "self-consistency" OR "majority vot*" OR "compute-matched" OR "token budget" OR "test-time compute" OR "inference cost" OR ablation) AND Abstract:("multi-agent" OR multiagent OR "agent collaboration" OR "multi-agent debate" OR "agent system*") AND Abstract:("large language model*" OR LLM*)
  ```

#### Q10 Google Scholar (discovery only; each string is kept short because Scholar truncates long queries)

- PREPARED, NOT EXECUTED: `"multi-agent" "large language model" clinical "single-agent" baseline` — record the first 100 results and the date.
- PREPARED, NOT EXECUTED: `"compute-matched" OR "token budget" "multi-agent" LLM medical` — record the first 100 results and the date.
- PREPARED, NOT EXECUTED: `"neuro-symbolic" OR "rule-based" "large language model" "clinical decision support"` — record the first 100 results and the date.
- PREPARED, NOT EXECUTED: `"claim verification" OR "citation support" "large language model" clinical` — record the first 100 results and the date.
- PREPARED, NOT EXECUTED: `abstention OR "selective prediction" "large language model" clinical` — record the first 100 results and the date.
- PREPARED, NOT EXECUTED: `"large language model" "clinical decision support" Saudi` — record the first 100 results and the date.

### 7.4 Recording template (fill in when a prepared search is actually run)

Record one row per executed string. Counts come from the database interface; never estimate them.

| Field | Entry |
|---|---|
| Query ID and database | e.g., Q1-Scopus |
| Exact string as submitted (copy from the interface after submission) | |
| Date and time run; person | |
| Date range and filters actually applied | |
| Records identified (interface count) | |
| Records after de-duplication against the matrix (DOI, then title) | |
| Title/abstract screened; excluded (with reasons) | |
| Full texts sought; full texts not retrievable | |
| Full texts assessed; excluded (with reasons) | |
| Included; new matrix IDs assigned ([181]+) | |
| Access problems | |

Recommended procedure: two team members screen titles and abstracts independently for at least Q1, Q5 and Q7 (the queries that test novelty or absence claims), resolve disagreements, and report Cohen's κ for the screening decisions. Merge counts across databases in a PRISMA 2020-style flow diagram. Re-run the Crossref/retraction check for every retained DOI from a network that allows `api.crossref.org`.

### 7.5 Verification protocol for the unavailable APIs (not searches)

Crossref, OpenAlex and Semantic Scholar were intended for metadata verification, not discovery. When they are reachable, run, for every DOI in `03_Verified_Source_Inventory.md`:

- `https://api.crossref.org/works/<DOI>` — title, authors, venue, volume, pages, and `update-to` / `relation` fields for corrections and retractions;
- `https://api.openalex.org/works/doi:<DOI>` — publication type and any preprint–publication link;
- `https://api.semanticscholar.org/graph/v1/paper/DOI:<DOI>?fields=title,venue,year,authors,externalIds,publicationTypes`.

For arXiv-only entries, check the arXiv abstract page for a journal reference. Record which service confirmed each field. These are **prepared checks, not executed**.

## Appendix. Complete log of executed searches and fetches (second stage)

Every entry below was executed on 27 November 2026 by the stream named in the heading. "Screened" is the value the researcher logged, not a database hit count. Long "included" and "excluded" fields are truncated here (marked […]); the full text is in the JSONL files and in the "Search log" sheet of the matrix.

### S1 Classical CDSS and single-LLM CDS (`single_llm_cds_searchlog.jsonl`, 56 entries; all dated 2026-11-27)

| # | Tool | Source targeted | Exact query or URL (as logged) | Screened | Included | Excluded / reason (truncated) |
|---|---|---|---|---|---|---|
| 1 | Read | Local prior notes | cdss_foundations_and_guidance.md; llm_clinical_reasoning_limits.md (2026-11-23) | 2 files | sutton2020, singhal2023, singhal2025, hager2024, johri2025, li2024mediq, mcduff2025, goh2024 (re-checked), omiye2023, griot2025 | Guidance documents (FDA, WHO, NIST, SFDA, SDAIA) out of theme scope; Med-HALT, Bhattacharyya references belong to RAG/hallucination theme |
| 2 | Bash/curl | Crossref API | 24 DOIs batch lookup | 0 |  | Sandbox has no network; all lookups failed (HTTP 000) |
| 3 | WebSearch | Google-style web search (BMJ, PubMed, PMC) | Kwan 2020 BMJ computerised clinical decision support systems process of care adherence meta-analysis | 10 | kwan2020 | Roshanov 2013 meta-regression (bmj.f657) not read for budget; PMC captcha |
| 4 | WebSearch | Web search (arXiv, Stanford HAI) | MedAgentBench NEJM AI virtual EHR environment benchmark LLM agents | 10 | jiang2025medagentbench |  |
| 5 | WebSearch | Web search (ACM FAccT, MIT) | "The Medium is the Message" non-clinical information LLM clinical decisions perturbation | 10 | gourabathina2025 | MedPerturb dataset (arXiv 2506.17163) not read; MIT news secondary |
| 6 | WebSearch | Web search (Nature Medicine, institutional) | Goh 2025 Nature Medicine GPT-4 assistance management reasoning randomized controlled trial | 10 | goh2025 | News/press pages secondary |
| 7 | WebSearch | Web search (Nature Communications, eScholarship) | Williams 2024 Nature Communications GPT-4 clinical recommendations emergency department real notes admission antibiotics | 10 | williams2024 | News pages secondary |
| 8 | WebSearch | Web search (arXiv, OpenAI) | Penda Health AI Consult LLM clinical decision support real-world study diagnostic errors | 10 | korom2025 | OpenAI blog and news coverage secondary |
| 9 | WebFetch | BMJ publisher page | https://www.bmj.com/content/370/bmj.m3216 | 1 | kwan2020 |  |
| 10 | WebFetch | arXiv | https://arxiv.org/abs/2501.14654v2 | 1 | jiang2025medagentbench | Abstract lacked per-model results; followed by HTML fetch |
| 11 | WebFetch | ACM FAccT proceedings HTML | facct25-120.html | 1 | gourabathina2025 |  |
| 12 | WebFetch | Author-hosted Nature Medicine PDF | https://www.erichorvitz.com/GPT-4-management_reasoning_Nature_Med.pdf | 1 | goh2025 |  |
| 13 | WebFetch | eScholarship | https://escholarship.org/content/qt67p669r1/qt67p669r1.pdf | 1 | williams2024 |  |
| 14 | WebFetch | arXiv | https://arxiv.org/abs/2507.16947 | 1 | korom2025 |  |
| 15 | WebSearch | Web search (BMJ, PMC, PSNet) | Kawamoto 2005 BMJ improving clinical practice using clinical decision support systems features critical to success | 10 | kawamoto2005 |  |
| 16 | WebSearch | Web search (JAMIA, repositories) | Goddard Roudsari Wyatt 2012 automation bias systematic review JAMIA frequency effect mediators | 10 | goddard2012 |  |
| 17 | WebSearch | Web search (PMC, PubMed) | Wong 2021 JAMA Internal Medicine external validation Epic Sepsis Model AUC 0.63 | 10 | wong2021 | Editorial (PMID 34152360) excluded as commentary |
| 18 | WebSearch | Web search (PMC, medRxiv, NSF PAR) | Bedi 2025 JAMA systematic review testing evaluation LLMs health care real patient care data 5% | 10 | bedi2025 |  |
| 19 | WebSearch | Web search (PMC, arXiv, medRxiv) | LLM clinical decision consistency repeated runs test-retest reproducibility same prompt diagnosis variability study | 10 | shyr2025 | arXiv 2601.11567 (paediatric endocrinology small models) and arXiv 2503.10647 not read for budget; preprints with narrow scope |
| 20 | WebSearch | Web search (arXiv, NeurIPS) | MedAgentBoard multi-agent collaboration versus single LLM conventional methods medical tasks benchmark | 10 | zhu2025medagentboard | arXiv 2510.10185 (false consensus audit) belongs to multi-agent theme |
| 21 | WebFetch | PMC | https://pmc.ncbi.nlm.nih.gov/articles/PMC555881 | 1 |  | reCAPTCHA wall |
| 22 | WebFetch | City Univ. repository | Goddard PDF | 1 |  | Anubis access-denied |
| 23 | WebFetch | PMC | https://pmc.ncbi.nlm.nih.gov/articles/PMC8218233 | 1 | wong2021 |  |
| 24 | WebFetch | medRxiv | https://medrxiv.org/content/10.1101/2024.04.15.24305869v2.full.pdf | 1 | bedi2025 |  |
| 25 | WebFetch | medRxiv | https://www.medrxiv.org/content/10.1101/2025.08.06.25333170.full.pdf | 1 | shyr2025 |  |
| 26 | WebFetch | arXiv | https://arxiv.org/abs/2505.12371v2 | 1 | zhu2025medagentboard |  |
| 27 | WebFetch | NSF PAR | https://par.nsf.gov/biblio/10616638 | 1 | bedi2025 (journal metadata) |  |
| 28 | WebFetch | arXiv | https://arxiv.org/abs/2405.07960 | 1 | schmidgall2024 |  |
| 29 | WebFetch | arXiv | https://arxiv.org/abs/2311.16452 | 0 |  | Rejected: URL not on allowlist; later fetched via search result |
| 30 | WebFetch | arXiv HTML | https://arxiv.org/html/2501.14654v2 | 1 | jiang2025medagentbench |  |
| 31 | WebFetch | AHRQ PSNet | Kawamoto 2005 record | 1 | kawamoto2005 |  |
| 32 | WebFetch | Oxford Academic (JAMIA) | https://academic.oup.com/jamia/article/19/1/121/732254 | 0 |  | Server error |
| 33 | WebFetch | OpenAlex API | Batched DOI filter (12 DOIs) | 0 |  | Rejected by proxy: URL over 250 characters |
| 34 | WebSearch | Web search (Nature, arXiv) | Tu 2025 Nature "Towards conversational diagnostic artificial intelligence" AMIE OSCE 149 scenarios | 10 | tu2025amie |  |
| 35 | WebSearch | Web search (Nature Medicine, press) | Omar 2025 Nature Medicine sociodemographic biases medical decision making large language models 1.7 million outputs | 10 | omar2025 | Only press releases and medRxiv returned; paper not opened |
| 36 | WebSearch | Web search (arXiv, Microsoft Research) | Medprompt "Can generalist foundation models outcompete special-purpose tuning" MedQA 90.2 | 10 | nori2023 | Medprompt-to-o1 follow-up not read |
| 37 | WebSearch | Web search (Nature, PMC) | Savage 2024 npj Digital Medicine diagnostic reasoning prompts reveal potential for large language model interpretability | 10 | savage2024 |  |
| 38 | WebFetch | arXiv HTML | https://arxiv.org/html/2401.05654v1 | 1 | tu2025amie (methods, limitations) |  |
| 39 | WebFetch | Mount Sinai press release | Is AI in medicine playing fair | 1 | omar2025 (SECONDARY) |  |
| 40 | WebFetch | arXiv HTML | https://arxiv.org/html/2311.16452v1 | 1 | nori2023 |  |
| 41 | WebFetch | Nature publisher PDF | https://www.nature.com/articles/s41746-024-01010-1.pdf | 1 | savage2024 |  |
| 42 | WebFetch | PMC | https://pmc.ncbi.nlm.nih.gov/articles/12158756/ | 1 |  | reCAPTCHA wall |
| 43 | WebSearch | Web search (Nature, RePEc) | nature.com s41586-025-08866-7 Towards conversational diagnostic artificial intelligence Tu Nature 642 | 10 | tu2025amie (metadata) |  |
| 44 | WebSearch | Web search (TUM, PSNet) | Hager "Evaluation and mitigation of the limitations of large language models in clinical decision-making" Nature Medicine 30 2613 | 10 | hager2024 (metadata) |  |
| 45 | WebSearch | Web search (EUR repository) | van der Sijs 2006 overriding drug safety alerts 49% to 96% of alerts overridden | 10 | vandersijs2006 | Isaac 2009 ambulatory overrides not read for budget |
| 46 | WebSearch | Web search (arXiv, Microsoft Research) | MedFuzz robustness large language models medical question answering perturbation patient characteristics | 10 | ness2024medfuzz |  |
| 47 | WebSearch | Web search (PSNet, repositories) | Garg 2005 JAMA effects of computerized clinical decision support systems practitioner performance patient outcomes 100 studies | 10 | garg2005 | Jaspers 2011 review-of-reviews (PMC7448176?) not read |
| 48 | WebFetch | RePEc/IDEAS | Tu 2025 Nature record | 1 | tu2025amie |  |
| 49 | WebFetch | TUM research portal | Hager 2024 record | 1 | hager2024 |  |
| 50 | WebFetch | Erasmus University repository | https://repub.eur.nl/pub/60465 | 1 | vandersijs2006 |  |
| 51 | WebFetch | arXiv HTML | https://arxiv.org/html/2406.06573v2 | 1 | ness2024medfuzz |  |
| 52 | WebFetch | AHRQ PSNet | Garg 2005 record | 1 | garg2005 (metadata) |  |
| 53 | WebFetch | Univ. Alberta hosted PDF | Garg 2005 JAMA PDF | 1 | garg2005 |  |
| 54 | WebFetch | WUSTL journal club | https://journalclub.wustl.edu/?p=11051 | 1 | goddard2012 |  |
| 55 | WebFetch | University of Minnesota experts | Goh 2024 record | 1 | goh2024 |  |
| 56 | WebFetch | Stanford HAI news | MedAgentBench news page | 1 | jiang2025medagentbench (NEJM AI DOI) |  |

### S2 RAG, attribution and claim verification (`rag_verification_searchlog.jsonl`, 48 entries; all dated 2026-11-27)

| # | Tool | Source targeted | Exact query or URL (as logged) | Screened | Included | Excluded / reason (truncated) |
|---|---|---|---|---|---|---|
| 1 | Bash (python urllib) | OpenAlex API | works/doi:<18 DOIs> and title searches for 9 papers | 0 |  | All requests blocked by agent proxy (403 no rule for host) |
| 2 | Bash (curl) | Semantic Scholar, Crossref, ACL Anthology, arXiv, NCBI E-utilities, Europe PMC, OpenReview […] | Reachability test | 0 |  | All hosts unreachable from shell |
| 3 | WebFetch | OpenAlex API | works?filter=doi:<18 DOIs> | 0 |  | Rejected by WebFetch proxy (URL over 250 characters / not allowlisted) |
| 4 | WebSearch | Google Scholar-style web search | Almanac retrieval-augmented language models clinical medicine NEJM AI ClinicalQA factuality | 10 | zakka2024almanac | Duplicate versions (arXiv v1/v2, PMC preprint record) |
| 5 | WebSearch | web search (ACL Anthology, arXiv) | MedScore factuality free-form medical answers claim decomposition verification | 10 | huang2026medscore | alphaxiv/duplicate links |
| 6 | WebFetch | PMC | PMC10857783 (Almanac NEJM AI) | 1 |  | reCAPTCHA page; no content |
| 7 | WebFetch | ACL Anthology | 2026.findings-acl.693 (MedScore) | 1 | huang2026medscore |  |
| 8 | WebSearch | web search (ACL Anthology) | AttributionBench automatic attribution evaluation ACL Findings 2024 | 10 | li2024attributionbench | Duplicates |
| 9 | WebSearch | web search (ICLR/arXiv) | "Large Language Models Cannot Self-Correct Reasoning Yet" ICLR 2024 openreview | 10 | huang2024selfcorrect | Blog/notes duplicates |
| 10 | WebSearch | web search (PSB/arXiv) | Clinfo.ai retrieval-augmented LLM medical questions scientific literature PubMedRS-200 | 10 | lozano2024clinfo | PSB 2025 Xiong paper not in scope of this query; mirrors |
| 11 | WebSearch | web search (Nature Communications/PMC/arXiv) | SourceCheckup Nature Communications 2025 LLMs cite relevant medical references statement support | 10 | wu2025sourcecheckup | Stanford Law mirror pages |
| 12 | WebFetch | arXiv (ar5iv) | ar5iv 2303.01229 (Almanac preprint full text) | 1 | zakka2024almanac |  |
| 13 | WebFetch | arXiv | arxiv.org/html/2402.02008v1 (SourceCheckup preprint full text) | 1 | wu2025sourcecheckup |  |
| 14 | WebFetch | arXiv | arxiv.org/html/2402.15089v1 (AttributionBench) | 1 | li2024attributionbench |  |
| 15 | WebFetch | arXiv | arxiv.org/abs/2310.01798v2 (Huang et al.) | 1 | huang2024selfcorrect | No numbers on abs page |
| 16 | WebFetch | PSB proceedings | psb24/lozano.pdf (Clinfo.ai) | 1 | lozano2024clinfo |  |
| 17 | WebFetch | arXiv | arxiv.org/html/2505.18452v2 (MedScore) | 1 | huang2026medscore |  |
| 18 | WebSearch | web search (npj Digital Medicine) | Kresevic hepatological clinical guidelines RAG framework npj Digital Medicine accuracy | 10 | kresevic2024guidelines | PhenoRAG (out of scope); review duplicates |
| 19 | WebSearch | web search (NeurIPS) | ClashEval LLM internal prior external evidence drug dosage NeurIPS | 10 | wu2024clasheval | Duplicates |
| 20 | WebSearch | web search (arXiv/PhysioNet) | VeriFact verifying facts LLM-generated clinical text electronic health records clinician agreement | 10 | chung2025verifact | News item (hlth.com) not used; dataset page |
| 21 | WebSearch | web search (arXiv) | medical RAG conflicting evidence outdated guidelines benchmark LLM knowledge conflict | 10 | javadi2025contradictions; wu2025conflictmedqa | Multimorbidity neuro-symbolic and ARCagent preprints not screened in depth (time budget) |
| 22 | WebSearch | web search (JAMIA/PubMed) | Liu McCoy Wright JAMIA 2025 retrieval-augmented generation systematic review meta-analysis clinical development guidelines | 10 |  | Primary JAMIA ocaf008 page not returned; JMIR/arXiv items off-target |
| 23 | WebSearch | web search (ACL Anthology) | HealthVer evidence-based fact-checking health claims Findings EMNLP 2021 Sarrouti | 10 | sarrouti2021healthver | Later claim-verification preprints not in scope |
| 24 | WebFetch | Institutional repository (published npj DM PDF) | s41746-024-01091-y.pdf (Kresevic) | 1 | kresevic2024guidelines |  |
| 25 | WebFetch | NeurIPS proceedings | ClashEval D&B track PDF | 1 | wu2024clasheval |  |
| 26 | WebFetch | arXiv | arxiv.org/html/2501.16672v1 (VeriFact) | 1 | chung2025verifact |  |
| 27 | WebFetch | arXiv | arxiv.org/pdf/2511.06668 (Contradictions in Context) | 1 | javadi2025contradictions |  |
| 28 | WebFetch | arXiv | arxiv.org/html/2505.07968v3 (ConflictMedQA) | 1 | wu2025conflictmedqa |  |
| 29 | WebFetch | ACL Anthology | 2021.findings-emnlp.297 (HealthVer) | 1 | sarrouti2021healthver |  |
| 30 | WebSearch | web search (ACL Anthology) | Enabling Large Language Models to Generate Text with Citations ALCE EMNLP 2023 aclanthology | 10 | gao2023alce | Duplicates |
| 31 | WebSearch | web search (ACL Anthology) | RAGAS automated evaluation retrieval augmented generation EACL 2024 demo faithfulness human agreement | 10 | es2024ragas | ARES (NAACL 2024) seen but not extracted (time budget) |
| 32 | WebSearch | web search (ACL Anthology) | Chain-of-Verification reduces hallucination Findings ACL 2024 aclanthology | 10 | dhuliawala2024cove | Unrelated papers |
| 33 | WebSearch | web search (ACL Anthology/TACL) | "When Can LLMs Actually Correct Their Own Mistakes" critical survey self-correction TACL | 10 | kamoi2024selfcorrection | Duplicates |
| 34 | WebSearch | web search (ACL Anthology) | MiniCheck efficient fact-checking LLMs grounding documents LLM-AggreFact EMNLP 2024 | 10 | tang2024minicheck | Duplicates |
| 35 | WebSearch | web search (ACL Anthology) | Fact or Fiction: Verifying Scientific Claims SciFact EMNLP 2020 Wadden | 10 | wadden2020scifact | Duplicates |
| 36 | WebFetch | ACL Anthology | 2023.emnlp-main.398 (ALCE) | 1 | gao2023alce |  |
| 37 | WebFetch | arXiv (ar5iv) | ar5iv 2309.15217 (RAGAS) | 1 | es2024ragas |  |
| 38 | WebFetch | ACL Anthology | 2024.findings-acl.212 (CoVe) | 1 | dhuliawala2024cove |  |
| 39 | WebFetch | ACL Anthology | 2024.tacl-1.78 (Kamoi et al.) | 1 | kamoi2024selfcorrection |  |
| 40 | WebFetch | ACL Anthology | 2024.emnlp-main.499 (MiniCheck) | 1 | tang2024minicheck |  |
| 41 | WebFetch | ACL Anthology | 2020.emnlp-main.609 (SciFact) | 1 | wadden2020scifact |  |
| 42 | WebFetch | ACL Anthology | 2024.findings-acl.372 (MedRAG/MIRAGE) | 1 | xiong2024medrag |  |
| 43 | WebFetch | arXiv (ar5iv) | ar5iv 2310.01798 (Huang et al. full text) | 1 | huang2024selfcorrect |  |
| 44 | WebSearch | web search (arXiv/PMC) | Li Zhan Zhang "Benchmarking Retrieval-Augmented Large Language Models in Biomedical NLP" robustness self-awareness journal | 10 | li2024biorab | Self-BioRAG (PMC11211826) seen but not opened or verified |
| 45 | WebSearch | web search (ACL Anthology) | AlignScore evaluating factual consistency unified alignment function ACL 2023 aclanthology | 10 | zha2023alignscore | Duplicates/author pages |
| 46 | WebSearch | web search (ACL Anthology) | RAGTruth hallucination corpus trustworthy retrieval-augmented language models ACL 2024 aclanthology | 10 | niu2024ragtruth | Duplicates |
| 47 | WebFetch | ACL Anthology | 2023.acl-long.634 (AlignScore) | 1 | zha2023alignscore |  |
| 48 | WebFetch | arXiv | arxiv.org/abs/2401.00396v2 (RAGTruth) | 1 | niu2024ragtruth | No detector numbers on abstract page |

### S3 Clinical multi-agent systems (`clinical_mas_searchlog.jsonl`, 44 entries; all dated 2026-11-27)

| # | Tool | Source targeted | Exact query or URL (as logged) | Screened | Included | Excluded / reason (truncated) |
|---|---|---|---|---|---|---|
| 1 | Read | local notes | /home/claude/research_notes/Agentic clinical decision support evidence/multi_agent_clinical_systems.md | 1 file | MedAgents, MDAgents, Ke JMIR, Chen npj, AgentClinic, MedAgentBoard, Gorenshtein (reused, re-checked where possible) | MedAgentBench (single-agent EHR benchmark; other theme), MAST and scaling preprints (general-domain; other researcher) |
| 2 | WebSearch | Google-like web search | MAI-DxO sequential diagnosis orchestrator virtual panel physicians | 10 | nori2025maidxo (arXiv) | Microsoft blog and Towards Data Science (secondary) |
| 3 | WebSearch | web search | MedAgentsBench thinking models agent frameworks cost medical | 10 | shao2025medagentsbench | alphaxiv, liner, aitopics (aggregators) |
| 4 | WebSearch | web search | Tiered Agentic Oversight medical multi-agent safety | 10 | kim2025tao | aggregators; Horizon Gap survey (off-topic) |
| 5 | WebSearch | web search | multi-agent LLM tumor board oncology decision support evaluation | 10 | kim2025mlhc_mdt, elliscaleo_thoracic | CoMMa (2602.09159), GI oncology MAS (2512.08674), gynecologic oncology medRxiv, breast cancer agentic (2607.12051), 2511.20490, 2602.13793 - not opened (budget); listed as unverified |
| 6 | WebFetch | arXiv | https://arxiv.org/abs/2506.22405v2 | 1 | nori2025maidxo |  |
| 7 | WebFetch | arXiv | https://arxiv.org/abs/2503.07459v2 | 1 | shao2025medagentsbench |  |
| 8 | WebFetch | arXiv HTML | https://arxiv.org/html/2506.12482v2 | 1 | kim2025tao (partial full text) |  |
| 9 | WebFetch | PMLR | https://proceedings.mlr.press/v298/kim25a.html | 1 | kim2025mlhc_mdt |  |
| 10 | WebFetch | Microsoft Research | https://www.microsoft.com/en-us/research/?p=1169017 | 1 | elliscaleo_thoracic |  |
| 11 | WebSearch | web search | DeepRare agentic system rare disease diagnosis Nature | 10 | deeprare2026 | news coverage (secondary) |
| 12 | WebSearch | web search | ColaCare multi-agent EHR retrieval-augmented WWW 2025 | 10 | wang2025colacare | Agentic AI in medicine survey 2607.25489 (not opened) |
| 13 | WebSearch | web search | "AI agents in clinical medicine" systematic review Gorenshtein journal 2026 | 10 | njei2026scoping; Gorenshtein status check | F1000 article 15-1653 (not opened; topic unclear) |
| 14 | WebSearch | web search / ACL Anthology | survey LLM-based agents in medicine Baymax ACL Findings 2025 | 10 |  | Wang et al. Findings ACL 2025.findings-acl.539 identified but not read - listed as unverified |
| 15 | WebSearch | web search | MedAgentBoard NeurIPS 2025 Datasets and Benchmarks Track | 10 | zhu2025medagentboard venue check |  |
| 16 | WebFetch | PubMed | https://pubmed.ncbi.nlm.nih.gov/41708847/ | 1 | deeprare2026 |  |
| 17 | WebFetch | NeurIPS virtual site | https://neurips.cc/virtual/2025/poster/121792 | 1 | zhu2025medagentboard |  |
| 18 | WebFetch | arXiv | https://arxiv.org/abs/2410.02551v2 | 1 | wang2025colacare |  |
| 19 | WebFetch | nature.com | https://www.nature.com/articles/s41746-025-01550-0 | 0 |  | blocked (URL not on allowlist) |
| 20 | WebFetch | arXiv HTML | https://arxiv.org/html/2311.10537 | 0 |  | blocked (URL not on allowlist); retried after search |
| 21 | WebSearch | web search | "Enhancing diagnostic capability with multi-agents conversational large language models" npj Digital Medicine | 10 | chen2025mac locations | AI Hospital arXiv (handled separately) |
| 22 | WebSearch | web search | MedAgents large language models collaborators zero-shot medical reasoning arxiv 2311.10537 | 10 | tang2024medagents full text | ICLR 2024 virtual page seen (not opened; possibly workshop) |
| 23 | WebSearch | web search | knowledge graph multi-agent LLM diagnosis KG4Diagnosis hierarchical | 10 | zuo2025kg4diagnosis | HEAL-KGGen bioRxiv (not opened) |
| 24 | WebSearch | web search | AgentClinic multimodal agent benchmark simulated clinical environments accepted publication | 10 | schmidgall2024agentclinic status |  |
| 25 | WebFetch | arXiv HTML | https://arxiv.org/html/2311.10537v4 | 1 | tang2024medagents (results, ablation, cost) |  |
| 26 | WebFetch | PubMed | https://pubmed.ncbi.nlm.nih.gov/40082662/ | 0 |  | reCAPTCHA wall |
| 27 | WebFetch | PMLR | https://proceedings.mlr.press/v281/zuo25a.html | 1 | zuo2025kg4diagnosis |  |
| 28 | WebFetch | arXiv | https://arxiv.org/abs/2405.07960 | 1 | schmidgall2024agentclinic |  |
| 29 | WebFetch | PMC | https://pmc.ncbi.nlm.nih.gov/articles/PMC12890167 | 1 | njei2026scoping |  |
| 30 | WebSearch | web search | multi-agent conversation MAC rare disease 302 cases GPT-4 PMC full text accuracy | 10 | li2023mac_preprint (Research Square) | MeDxAgent 2606.03416, 2603.04421, 2603.06856 (not opened) |
| 31 | WebSearch | web search | medical multi-agent collaboration failure modes audit consensus suppression minority | 10 | zhu2025medagentaudit | Governed Reasoning 2604.10658; 2606.08457 (not opened) |
| 32 | WebSearch | web search | ClinicalAgent clinical trial multi-agent system LLM-based reasoning ACM BCB | 10 | yue2024clinicalagent | ClinicalAgents dual-memory 2603.26182 (not opened) |
| 33 | WebSearch | web search | MDAgents adaptive collaboration arxiv 2404.15155 html baselines Reconcile AutoGen | 10 | kim2024mdagents full text |  |
| 34 | WebFetch | arXiv HTML | https://arxiv.org/html/2404.15155v3 | 1 | kim2024mdagents (baselines, numbers) |  |
| 35 | WebFetch | arXiv | https://arxiv.org/abs/2510.10185v1 | 1 | zhu2025medagentaudit |  |
| 36 | WebFetch | arXiv | https://arxiv.org/abs/2404.14777v2 | 1 | yue2024clinicalagent |  |
| 37 | WebFetch | paper aggregator | https://ai-paper-delta.vercel.app/en/papers/f53f31b8ecc6d0eeba19cf21a40c0f205ff532ca | 1 |  | aggregator; abstract paraphrase only; its '8-12% Top-1' claim not traceable to source - not used |
| 38 | WebFetch | Research Square | https://researchsquare.com/article/rs-3757148/v1 | 1 | li2023mac_preprint |  |
| 39 | WebSearch | web search | single-agent versus multi-agent medical diagnosis compute-matched token budget comparison 2025 | 10 | bedi2025optimization, zhao2025confagents | VentureBeat (press); JMIR preprint 92925 and Research Square rs-10586813, arXiv 2604.02460 (not opened) |
| 40 | WebSearch | web search / ACL Anthology | AI Hospital benchmarking large language models multi-view medical evaluation COLING 2025 MVME | 10 | fan2025aihospital |  |
| 41 | WebFetch | PMC | https://pmc.ncbi.nlm.nih.gov/articles/PMC12407621/ | 0 |  | reCAPTCHA wall |
| 42 | WebFetch | arXiv | https://arxiv.org/abs/2506.06574v2 | 1 | bedi2025optimization |  |
| 43 | WebFetch | ACL Anthology | https://aclanthology.org/2025.coling-main.680 | 1 | fan2025aihospital |  |
| 44 | WebFetch | arXiv PDF | https://arxiv.org/pdf/2508.04915 | 1 | zhao2025confagents |  |

### S4 Single- vs multi-agent evidence (`single_vs_multi_searchlog.jsonl`, 60 entries; all dated 2026-11-27)

| # | Tool | Source targeted | Exact query or URL (as logged) | Screened | Included | Excluded / reason (truncated) |
|---|---|---|---|---|---|---|
| 1 | WebSearch | Google-style web search (arXiv/NeurIPS) | "Debate or Vote" multi-agent LLM majority voting martingale | 10 | choi2025debatevote |  |
| 2 | WebSearch | web search (arXiv) | single agent with skills replace multi-agent systems arXiv 2026 | 10 | li2026skills | survey of agentic skills - out of scope |
| 3 | WebSearch | web search (arXiv) | "Stop Overvaluing Multi-Agent Debate" evaluation | 10 | zhang2025stopovervaluing |  |
| 4 | WebSearch | web search (arXiv) | multi-agent debate conformity sycophancy agents flip correct answers "Talk isn't always cheap" | 10 | wynn2025talk; yao2025peacemaker; bertalanic2026consensus |  |
| 5 | WebFetch | arXiv HTML | https://arxiv.org/html/2508.17536v2 | 1 | choi2025debatevote |  |
| 6 | WebFetch | arXiv HTML | https://arxiv.org/html/2601.04748v2 | 1 | li2026skills |  |
| 7 | WebFetch | arXiv HTML | https://arxiv.org/html/2502.08788v3 | 1 | zhang2025stopovervaluing | abstract only visible |
| 8 | WebFetch | arXiv HTML | https://arxiv.org/html/2509.05396v2 | 1 | wynn2025talk |  |
| 9 | Bash curl | Semantic Scholar batch API | POST paper/batch (23 IDs) | 0 |  | proxy HTTP 403 - host not allowed |
| 10 | Bash curl | arXiv API, OpenAlex, DBLP, Crossref | reachability test | 0 |  | all connections refused (no network from Bash) |
| 11 | WebFetch | OpenAlex API | works?filter=doi:... (17 arXiv DOIs) | 0 |  | rejected - URL over 250 characters |
| 12 | WebSearch | web search (PMLR) | "Improving Factuality and Reasoning in Language Models through Multiagent Debate" proceedings.mlr.press | 10 | du2024debate |  |
| 13 | WebSearch | web search (ACL Anthology) | "Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate" aclanthology EMNLP 2024 | 10 | liang2024mad |  |
| 14 | WebSearch | web search (TMLR/OpenReview) | "More Agents Is All You Need" Transactions on Machine Learning Research openreview | 10 | li2024moreagents |  |
| 15 | WebSearch | web search (TMLR/OpenReview) | "AI Agents That Matter" TMLR openreview Kapoor | 10 | kapoor2025agentsmatter |  |
| 16 | WebSearch | web search (NeurIPS) | "Why Do Multi-Agent LLM Systems Fail" NeurIPS 2025 Datasets and Benchmarks openreview | 10 | cemri2025mast |  |
| 17 | WebSearch | web search (ICLR) | Holistic Agent Leaderboard HAL Kapoor 2025 arXiv cost accuracy 21,730 rollouts | 10 | kapoor2026hal | 2611.04399 Silent Instrument Errors - not reviewed (time) |
| 18 | WebFetch | PMLR | https://proceedings.mlr.press/v235/du24e.html | 1 | du2024debate |  |
| 19 | WebFetch | NeurIPS virtual | https://neurips.cc/virtual/2025/poster/121528 | 1 | cemri2025mast |  |
| 20 | WebFetch | ICLR proceedings | https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0928f924a344aaebbb7f6cd8d56e34c-Abstract-Conference.html | 1 | kapoor2026hal |  |
| 21 | WebFetch | mlanthology TMLR | https://mlanthology.org/tmlr/2024/li2024tmlr-more/ | 1 | li2024moreagents |  |
| 22 | WebFetch | mlanthology TMLR | https://mlanthology.org/tmlr/2025/kapoor2025tmlr-ai/ | 1 | kapoor2025agentsmatter |  |
| 23 | WebFetch | ACL Anthology | https://aclanthology.org/2024.emnlp-main.992 | 1 | liang2024mad |  |
| 24 | WebFetch | arXiv HTML | https://arxiv.org/html/2402.18272 ; 2310.01798 ; abs/2512.08296 ; html/2311.17371 | 0 |  | not on allowlist until found via search; retried after search |
| 25 | WebSearch | web search (arXiv/ACL) | Rethinking the Bounds of LLM Reasoning multi-agent discussions arXiv 2402.18272 | 10 | wang2024rethinking |  |
| 26 | WebSearch | web search (ICLR) | "Large Language Models Cannot Self-Correct Reasoning Yet" ICLR 2024 multi-agent debate self-consistency | 10 | huang2024cannotselfcorrect |  |
| 27 | WebSearch | web search (arXiv) | "Towards a Science of Scaling Agent Systems" arXiv 2512.08296 | 10 | kim2025scaling |  |
| 28 | WebSearch | web search (arXiv/PMLR) | "Should we be going MAD" multi-agent debate strategies arXiv 2311.17371 | 10 | smit2024mad | 2607.26212 MAD survey - review, not original |
| 29 | WebFetch | arXiv HTML | https://arxiv.org/html/2402.18272v1 | 1 | wang2024rethinking |  |
| 30 | WebFetch | arXiv HTML | https://arxiv.org/html/2310.01798v2 | 1 | huang2024cannotselfcorrect |  |
| 31 | WebFetch | arXiv abs | https://arxiv.org/abs/2512.08296 | 1 | kim2025scaling |  |
| 32 | WebFetch | arXiv HTML | https://arxiv.org/html/2311.17371v3 | 1 | smit2024mad |  |
| 33 | WebSearch | web search (arXiv) | MedAgentsBench thinking models cost performance multi-agent medical reasoning | 10 | tang2025medagentsbench |  |
| 34 | WebSearch | web search (arXiv/ICML) | medical multi-agent systems collaborative failure modes audit "MedAgentAudit" | 10 | gu2025medagentaudit; aljorf2026teamwork |  |
| 35 | WebSearch | web search extended (arXiv, medical) | single-agent versus multi-agent LLM clinical diagnosis matched comparison 2025 study self-consistency baseline | 9 | bedi2025optimization; yuan2026mixedvendor | ConfAgents, MACD, MedChain, counterfactual, case-adaptive, AI Consilium: system papers covered by clinical-MAS researcher or no matched single-agent comparison |
| 36 | WebFetch | arXiv HTML | https://arxiv.org/html/2503.07459v2 | 1 | tang2025medagentsbench |  |
| 37 | WebFetch | arXiv HTML | https://arxiv.org/html/2510.10185v1 | 1 | gu2025medagentaudit |  |
| 38 | WebFetch | arXiv PDF | https://arxiv.org/pdf/2506.06574 | 1 | bedi2025optimization |  |
| 39 | WebFetch | arXiv HTML | https://arxiv.org/html/2603.04421v1 | 1 | yuan2026mixedvendor |  |
| 40 | WebFetch | ICML virtual | https://icml.cc/virtual/2026/77963 | 1 | aljorf2026teamwork |  |
| 41 | WebFetch | arXiv HTML | https://arxiv.org/html/2512.08296 | 1 | kim2025scaling | Appendix E not reached |
| 42 | WebSearch | web search (NeurIPS) | "Are More LLM Calls All You Need" scaling laws compound inference systems NeurIPS 2024 voting non-monotonic | 10 | chen2024morecalls |  |
| 43 | WebSearch | web search (ICLR/arXiv) | "Self-Consistency Improves Chain of Thought Reasoning in Language Models" ICLR 2023 openreview GSM8K +17.9% | 10 | wang2023selfconsistency |  |
| 44 | WebFetch | NeurIPS virtual | https://neurips.cc/virtual/2024/poster/93777 | 1 | chen2024morecalls |  |
| 45 | WebFetch | arXiv abs | https://arxiv.org/abs/2203.11171v4 | 1 | wang2023selfconsistency |  |
| 46 | WebFetch | arXiv HTML | https://arxiv.org/html/2402.05120v2 | 1 | li2024moreagents |  |
| 47 | WebFetch | arXiv HTML | https://arxiv.org/html/2407.01502v1 | 1 | kapoor2025agentsmatter |  |
| 48 | WebFetch | arXiv PDF | https://arxiv.org/pdf/2509.23055 | 1 | yao2025peacemaker |  |
| 49 | WebFetch | arXiv PDF | https://arxiv.org/pdf/2605.00914 | 1 | bertalanic2026consensus |  |
| 50 | WebFetch | NeurIPS virtual | https://neurips.cc/virtual/2025/poster/116557 | 1 | choi2025debatevote (venue) |  |
| 51 | WebFetch | NeurIPS virtual | https://neurips.cc/virtual/2025/poster/121792 | 1 | zhu2025medagentboard |  |
| 52 | WebSearch | web search (arXiv, medical) | medical question answering multi-agent equal token budget single agent self-consistency outperforms 2026 | 10 | wang2026medihive; wu2026tags | other results (2603.24481, MMedAgent-RL, 2603.03292, 2603.09909) not screened in depth - time |
| 53 | WebFetch | arXiv HTML | https://arxiv.org/html/2603.27150 | 1 | wang2026medihive |  |
| 54 | WebFetch | ACL Anthology PDF | https://aclanthology.org/2026.findings-acl.757.pdf | 1 | wu2026tags |  |
| 55 | WebSearch | web search (arXiv) | arXiv 2604.02460 Tran Kiela multi-agent | 10 | tran2026equaltokens | blog/news aggregators excluded (secondary) |
| 56 | WebSearch | web search (arXiv) | arXiv 2611.17610 PACE multi-agent compute-matched | 10 |  | no result matched ID 2611.17610; PACE hits unrelated (AMD, proving agent 2610.33690, proxy eval) |
| 57 | WebSearch | web search (arXiv) | arXiv 2609.04217 | 10 |  | no result matched the ID |
| 58 | WebFetch | arXiv abs | https://arxiv.org/abs/2604.02460 | 1 | tran2026equaltokens |  |
| 59 | WebSearch | web search (arXiv) | "2611.17610" arxiv | 10 |  | ID not found |
| 60 | WebSearch | web search (arXiv) | "2609.04217" arxiv multi-agent single-agent | 10 |  | ID not found; 2505.18286 and 2601.12307 surfaced but not reviewed |

### S5 Safety, abstention, escalation, hybrid CDS (`safety_hybrid_searchlog.jsonl`, 44 entries; all dated 2026-11-27)

| # | Tool | Source targeted | Exact query or URL (as logged) | Screened | Included | Excluded / reason (truncated) |
|---|---|---|---|---|---|---|
| 1 | Read | Prior verified notes | evaluation_datasets_safety.md; cdss_foundations_and_guidance.md | 2 files | savage2025, wen2025knowyourlimits, hakim2025 (reused) | Regulatory items already covered; not duplicated |
| 2 | Bash (curl) | Crossref/OpenAlex/Semantic Scholar APIs | DOI metadata batch for 4 DOIs | 0 |  | Shell had no network; all requests failed |
| 3 | WebSearch | Google Scholar via web search | MediQ question-asking LLMs reliable interactive clinical reasoning NeurIPS 2024 | 10 | li2024mediq |  |
| 4 | WebSearch | Web search | conformal prediction medical question answering LLM abstention | 10 | machcha2026medabstain | UncertaiNLP 2025 paper and others not opened (time) |
| 5 | WebSearch | Web search | large language models lack metacognition medical reasoning MetaMedQA Nature Communications | 10 | griot2025 | Unrelated arXiv benchmarks |
| 6 | WebSearch | Web search | CoDoC complementarity-driven deferral to clinicians Nature Medicine | 10 | dvijotham2023codoc |  |
| 7 | WebFetch | arXiv | 2406.00922v3 abs + PDF | 2 | li2024mediq |  |
| 8 | WebFetch | arXiv | 2601.12471v2 HTML | 1 | machcha2026medabstain |  |
| 9 | WebFetch | nature.com / Crossref | s41467-024-55628-6; s41591-023-02437-x | 4 |  | Blocked by fetch allowlist |
| 10 | WebFetch | PubMed | 37460754 (CoDoC) | 1 | dvijotham2023codoc |  |
| 11 | WebSearch | Web search | Griot MetaMedQA unanswerable questions confidence pmc | 10 |  | No accessible full text found |
| 12 | WebFetch | IDEAS/RePEc | MetaMedQA record | 1 | griot2025 |  |
| 13 | WebSearch | Web search | large language model emergency department triage undertriage overtriage study 2025 | 10 | masanneck2024, lee2025triage | JMIR 2026 items not opened |
| 14 | WebSearch | Web search | automation bias physicians erroneous LLM recommendations randomized trial | 10 | qazi2025 | Trial registry docs used only for context |
| 15 | WebFetch | medRxiv; NEJM Journal Watch; arXiv; PMC | Qazi PDF; Journal Watch review; 2504.16273; PMC11214027 | 4 | qazi2025, lee2025triage, masanneck2024 | Journal Watch is secondary review only |
| 16 | WebSearch | Web search | ChatGPT Health triage under-triage emergencies Nature Medicine 2026 | 10 | ramaswamy2026, fraile2026 | News articles excluded as secondary |
| 17 | WebSearch | Web search | Williams Nature Communications 2024 GPT-4 emergency department recommendations overly cautious | 10 | williams2024 |  |
| 18 | WebSearch | Web search | Bean Nature Medicine 2026 LLM medical assistants members of the public randomized | 10 | bean2026 |  |
| 19 | WebFetch | arXiv; PMC; Mount Sinai newsroom | 2603.11413; PMC11461960; PMC12920132; press release | 4 | fraile2026, williams2024, bean2026, ramaswamy2026 | Ramaswamy paper itself not reachable |
| 20 | WebSearch | Web search | AgentMD clinical calculators language agents risk prediction Nature Communications | 10 | jin2025agentmd | RiskAgent not opened |
| 21 | WebSearch | Web search | Goodell LLM agents tools clinical calculations npj Digital Medicine | 10 | goodell2025 |  |
| 22 | WebSearch | Web search | Oniani enhancing LLMs clinical decision support clinical practice guidelines | 10 | oniani2024, xu2025ceur |  |
| 23 | WebFetch | eScholarship; arXiv; CEUR-WS; IDEAS | Goodell; 2401.11120v2; CEUR Vol-4001 paper3; AgentMD record | 5 | goodell2025, oniani2024, xu2025ceur, jin2025agentmd | PMC AgentMD blocked |
| 24 | WebSearch | Web search | Goh GPT-4 management reasoning RCT Nature Medicine 2025 | 10 | goh2025natmed |  |
| 25 | WebSearch | Web search | knowledge graph LLM diagnosis prediction DR.KNOWS | 10 | gao2025drknows |  |
| 26 | WebFetch | Author PDF; PMC | Goh Nat Med PDF; PMC11326321; PMC11894347 | 3 | goh2025natmed, gao2025drknows |  |
| 27 | WebSearch | Web search | Goh JAMA Network Open 2024 LLM diagnostic reasoning RCT | 10 | goh2024jno | PMC full text behind captcha |
| 28 | WebSearch | Web search | neuro-symbolic LLM clinical decision support rules ontology evaluation versus LLM baseline | 10 | prenosil2025, sivasothy2026; later xie2026z3, chandrasekaran2026neuron | Structured decomposition paper (general) excluded |
| 29 | WebFetch | PMC; UMN experts; PSNet; Crossref | PMC12638795; Goh JNO record; Savage Crossref; HISS Crossref | 5 | prenosil2025, goh2024jno, savage2025, sivasothy2026 |  |
| 30 | WebSearch | Web search | Savage uncertainty proxies JAMIA sample consistency | 10 | savage2025 (metadata re-check) |  |
| 31 | WebSearch | Web search | LLM multi-criteria decision analysis treatment option ranking clinical deterministic scoring hybrid | 10 |  | No verified clinical decision-analytic LLM study; general MCDA and operations papers not opened |
| 32 | WebSearch | Web search | Large language models and conditional rules in clinical decision support systems | 10 | sivasothy2026, lu2026meddex, xiang2025cdragent |  |
| 33 | WebFetch | arXiv | 2610.15912 PDF; 2505.23055v1 HTML | 2 | lu2026meddex, xiang2025cdragent |  |
| 34 | WebFetch | NeurIPS virtual site; Sciety | MediQ poster; Qazi preprint record | 2 | li2024mediq (venue), qazi2025 (status) |  |
| 35 | WebSearch | Web search | NEJM AI 2026 automation bias physician LLM randomized trial | 10 |  | NEJM AI version not found |
| 36 | WebFetch | arXiv | 2604.17340; 2605.26567; 2605.01189 | 3 | xie2026z3, shen2026medguidex, chandrasekaran2026neuron |  |
| 37 | WebSearch | Web search | MedDM LLM-executable clinical guidance tree | 10 | li2023meddm |  |
| 38 | WebSearch | Web search | MedCheckLLM Schubert 2025 guideline-based checking | 10 |  | JMIR page returned empty; not included |
| 39 | WebSearch | Web search | KARE knowledge graph community retrieval ICLR 2025 | 10 | jiang2025kare |  |
| 40 | WebSearch | Web search | LLM agent deterministic rule engine clinical decision support hard constraints safety layer 2025 | 10 | dai2026endogov, quadri2026medigemma | AgentSpec (general agents) and scoring-system papers not opened |
| 41 | WebFetch | arXiv; ICLR proceedings; JMIR | 2312.02441; 2604.23802; 2607.04907; KARE abstract; MedCheckLLM | 5 | li2023meddm, dai2026endogov, quadri2026medigemma, jiang2025kare | MedCheckLLM content empty |
| 42 | WebSearch | Web search | Polaris safety-focused LLM constellation architecture healthcare | 10 | mukherjee2024polaris |  |
| 43 | WebSearch | Web search | knowledge graph constrained LLM medication safety drug interaction contraindication hybrid | 10 | su2025medrulekg | RxSafeBench and contraindication RAG not opened (time) |
| 44 | WebFetch | arXiv | 2403.13313v1; 2510.16309v1 | 2 | mukherjee2024polaris, su2025medrulekg |  |

### S6 Benchmarks, datasets, metrics (`benchmarks_metrics_searchlog.jsonl`, 48 entries; all dated 2026-11-27)

| # | Tool | Source targeted | Exact query or URL (as logged) | Screened | Included | Excluded / reason (truncated) |
|---|---|---|---|---|---|---|
| 1 | Bash(curl) | Semantic Scholar batch API | 21 IDs (MedMCQA, PubMedQA, MedAgentBench, MedCalc, HealthBench, MedHELM, AgentClinic, SourceCheckup, MedFuzz, Med-HALT, MediQ, MedSafetyBench, MIRAGE, ALCE, Geifman, Bedi, QUEST, MedHELM-NM, CRAFT-MD, Hager, MedQA) | 0 |  | Proxy refused api.semanticscholar.org (HTTP 403) |
| 2 | Bash(curl) | Crossref, arXiv export, Hugging Face API, OpenAlex, GitHub API reachability test | connectivity test | 0 |  | All unreachable from shell |
| 3 | WebFetch | OpenAlex works filter (12 DOIs) | doi filter list | 0 |  | Refused: URL over 250 characters |
| 4 | WebFetch | OpenAlex works filter (4 DOIs) | doi filter Bedi/MedHELM/CRAFT-MD/QUEST | 0 |  | Refused: URL not on session allowlist |
| 5 | WebSearch | Google-style web search (arXiv, HAI) | MedAgentBench NEJM AI virtual EHR benchmark FHIR | 10 | arXiv 2501.14654 v2 | Duplicates/versions; later FHIR agent paper out of scope |
| 6 | WebSearch | web search (NeurIPS proceedings, arXiv) | MedCalc-Bench NeurIPS 2024 datasets benchmarks medical calculation | 10 | NeurIPS proceedings page; arXiv HTML v4 | Duplicates; unrelated 2603.02222 |
| 7 | WebSearch | web search (arXiv, NeurIPS) | MediQ question-asking LLMs abstain clinical reasoning benchmark NeurIPS | 10 | arXiv 2406.00922 | ALFA (2502.14860) out of scope for datasets; slides duplicate |
| 8 | WebFetch | arXiv HTML | https://arxiv.org/html/2501.14654v2 | 1 | MedAgentBench (PARTIAL) |  |
| 9 | WebFetch | NeurIPS proceedings | MedCalc-Bench abstract page | 1 | MedCalc-Bench metadata |  |
| 10 | WebFetch | arXiv abstract | https://arxiv.org/abs/2406.00922 | 1 | MediQ (ABSTRACT) |  |
| 11 | WebSearch | web search (PMC, arXiv, Stanford) | SourceCheckup Nature Communications LLM medical references citation support evaluation | 10 | SourceCheckup arXiv 2402.02008; PMC12003634 | HAI news pages secondary |
| 12 | WebSearch | web search (arXiv, ACL Anthology) | medical LLM benchmark unanswerable questions abstention none of the above MedQA | 10 | MedAbstain arXiv 2601.12471 | 2605.01011, 2602.22771, premature-closure paper not opened (budget); EACL 2026.eacl-long.291 not opened |
| 13 | WebSearch | web search (medRxiv, arXiv, institutional) | LLM emergency triage benchmark under-triage over-triage MIMIC-IV-ED ESI | 10 | Benning et al. 16-LLM ED triage (BIFOLD record) | Other triage preprints not opened (budget); bias-focused 2504.16273 out of focus |
| 14 | WebSearch | web search (arXiv) | NOHARM benchmark clinical harm LLM recommendations physicians | 10 | NOHARM arXiv 2512.01241 | Triage-sensitivity paper 2609.38600 not opened (budget); review sites secondary |
| 15 | WebFetch | PMC | https://pmc.ncbi.nlm.nih.gov/articles/PMC12003634/ | 0 |  | Blocked by reCAPTCHA |
| 16 | WebFetch | arXiv abstract | https://arxiv.org/abs/2601.12471v2 | 1 | MedAbstain (ABSTRACT) |  |
| 17 | WebFetch | arXiv abstract | https://arxiv.org/abs/2512.01241 | 1 | NOHARM (ABSTRACT) |  |
| 18 | WebFetch | BIFOLD institutional publication record | Benning et al. ED triage record | 1 | Benning 2026 (ABSTRACT) |  |
| 19 | WebFetch | arXiv HTML | https://arxiv.org/html/2402.02008v1 | 1 | SourceCheckup (PARTIAL) |  |
| 20 | WebSearch | web search (PMLR, HF, GitHub) | MedMCQA large-scale multi-subject multi-choice dataset medical domain question answering CHIL 2022 | 10 | PMLR page; HF card | Duplicates |
| 21 | WebSearch | web search (ACL Anthology, HF) | PubMedQA dataset biomedical research question answering EMNLP 2019 yes/no/maybe | 10 | ACL Anthology D19-1259; BigBio card | Duplicates/previews |
| 22 | WebSearch | web search (GitHub, OpenAI) | openai simple-evals healthbench github license | 10 | github.com/openai/simple-evals | Localized OpenAI pages and third-party HF mirror not used |
| 23 | WebFetch | Hugging Face dataset card | openlifescienceai/medmcqa | 1 | MedMCQA licence Apache-2.0, splits |  |
| 24 | WebFetch | ACL Anthology | D19-1259 | 1 | PubMedQA metadata/abstract |  |
| 25 | WebFetch | GitHub | openai/simple-evals | 1 | HealthBench code licence MIT; deprecation notice |  |
| 26 | WebFetch | PMLR | v174/pal22a | 1 | MedMCQA metadata/abstract |  |
| 27 | WebSearch | web search (arXiv, Microsoft Research) | MedFuzz exploring robustness of large language models in medical question answering | 10 | arXiv 2406.06573 | Blog pages secondary |
| 28 | WebSearch | web search (ACL Anthology, arXiv) | ALCE enabling large language models to generate text with citations citation recall precision | 10 | ACL Anthology 2023.emnlp-main.398; ar5iv | Duplicates |
| 29 | WebSearch | web search (NeurIPS, arXiv) | Geifman El-Yaniv selective classification deep neural networks risk-coverage NeurIPS 2017 | 10 | NeurIPS 2017 PDF; arXiv 1705.08500 | SelectiveNet (ICML 2019) not needed |
| 30 | WebSearch | web search (ACL Anthology) | MIRAGE benchmark retrieval-augmented generation medicine MedRAG Xiong Findings ACL 2024 | 10 | ACL Anthology 2024.findings-acl.372 | Duplicates |
| 31 | WebFetch | arXiv abstract | https://arxiv.org/abs/2406.06573v2 | 1 | MedFuzz (ABSTRACT) |  |
| 32 | WebFetch | ACL Anthology | 2023.emnlp-main.398 | 1 | ALCE metadata |  |
| 33 | WebFetch | arXiv abstract | https://arxiv.org/abs/1705.08500 | 1 | Geifman abstract |  |
| 34 | WebFetch | ACL Anthology | 2024.findings-acl.372 | 1 | MIRAGE (ABSTRACT) |  |
| 35 | WebFetch | ar5iv full text | https://ar5iv.labs.arxiv.org/html/2305.14627 | 1 | ALCE metric definitions (PARTIAL) |  |
| 36 | WebFetch | NeurIPS proceedings PDF | Geifman & El-Yaniv 2017 paper PDF | 1 | Formal coverage/selective risk definitions (PARTIAL) |  |
| 37 | WebSearch | web search (Stanford HAI, arXiv) | MedAgentBench NEJM AI 2025 Jiang Black Chen published | 10 | Stanford HAI news page | Journal-club aggregator not used |
| 38 | WebSearch | web search (HF, GitHub) | jind11 MedQA github repository license data | 10 | BigBio med_qa card; MedQA README | Third-party mirrors not used |
| 39 | WebFetch | Hugging Face dataset card | bigbio/med_qa README | 1 | MedQA licence: unknown |  |
| 40 | WebFetch | Stanford HAI news | stanford-develops-real-world-benchmarks-for-healthcare-ai-agents | 1 | MedAgentBench NEJM AI publication (SECONDARY) |  |
| 41 | WebSearch | web search (arXiv, Stanford) | MedHELM Nature Medicine 2026 holistic evaluation medical tasks Bedi | 10 | Stanford Health Care publication record | arXiv duplicates; GSB page duplicate |
| 42 | WebSearch | web search (PMC, NSF PAR, library catalogues) | Bedi testing and evaluation of health care applications of large language models systematic review JAMA 2025 | 10 | PMC11480901 (not opened); NSF PAR (reused) | Aggregators/news secondary |
| 43 | WebFetch | Library catalogue (CAS) | katalog.lib.cas.cz record for PMID 39405325 | 0 |  | Blocked by bot protection (Anubis) |
| 44 | WebFetch | Stanford Health Care publication record | publications/969/969084 | 1 | MedHELM journal citation (ABSTRACT) |  |
| 45 | WebFetch | arXiv HTML | https://arxiv.org/html/2406.12036v4 | 1 | MedCalc-Bench details (PARTIAL) |  |
| 46 | WebFetch | arXiv abstract | https://arxiv.org/abs/2405.07960 | 1 | AgentClinic venue re-check (ABSTRACT) |  |
| 47 | WebFetch | GitHub raw README | jind11/MedQA README.md | 1 | MedQA: no licence stated |  |
| 48 | WebFetch | Hugging Face dataset card | bigbio/pubmed_qa README | 1 | PubMedQA licence MIT |  |

### S7 Saudi/GCC context and guidance (`saudi_gcc_context_searchlog.jsonl`, 81 entries; all dated 2026-11-27)

| # | Tool | Source targeted | Exact query or URL (as logged) | Screened | Included | Excluded / reason (truncated) |
|---|---|---|---|---|---|---|
| 1 | WebSearch | Web (SFDA) | SFDA MDS-G010 artificial intelligence machine learning medical devices guidance | 10 | SFDA G010 page | Springer/HBKU analyses (secondary, not read); MDS-G027 (subject unverified) |
| 2 | WebSearch | Web (PubMed/PMC, Frontiers, JMIR) | Saudi physicians ChatGPT clinical decision survey readiness | 10 | Temsah 2023; AlGoraini 2025 | duplicates |
| 3 | WebSearch | Web (arXiv, ICLR) | Arabic medical LLM evaluation benchmark Saudi | 10 | MedAraBench; AlDahoul 2025; Saadi 2025 | 2505.03427, 2507.10216 not read (limit); survey 2510.13430 not clinical |
| 4 | WebFetch | sfda.gov.sa | SFDA MDS-G010 EN page | 1 | sfda_mdsg010 |  |
| 5 | WebFetch | PMC | PMC12343484 | 0 |  | Redirect to pmc.ncbi.nlm.nih.gov not allowlisted |
| 6 | WebFetch | Frontiers | 10.3389/fpubh.2025.1634638 full text | 1 | algoraini2025 |  |
| 7 | WebFetch | arXiv | 2602.01714v1 MedAraBench | 1 | abudaoud2026medarabench |  |
| 8 | WebSearch | Web (SDAIA) | SDAIA AI risk management framework 2026 | 18 | sdaia_nairmf2026 (secondary sources) | News/aggregator duplicates |
| 9 | WebSearch | Web (SDAIA) | SDAIA responsible AI policy draft public consultation Istitlaa | 14 | sdaia_rai_draft2026 | DPA event pages (metadata only) |
| 10 | WebSearch | Web (FDA) | FDA clinical decision support software guidance January 2026 revised | 17 | fda_cds2026 | Law-firm commentaries used only as secondary pointers |
| 11 | WebSearch | Web (Cureus/PubMed) | ChatGPT Saudi Medical Licensing Exam performance study | 10 | aljindan2023 | Non-Saudi USMLE studies and meta-analyses |
| 12 | WebFetch | fda.gov | FDA CDS guidance page | 1 | fda_cds2026 |  |
| 13 | WebFetch | trade.gov | ITA Saudi NAIRMF released | 1 | sdaia_nairmf2026 (date evidence) |  |
| 14 | WebFetch | Clifford Chance | RAI policy briefing PDF Nov 2026 | 1 | sdaia_rai_draft2026 |  |
| 15 | WebFetch | PMC | PMC10566535 | 0 |  | Not allowlisted |
| 16 | WebFetch | fda.gov | FDA CDS guidance PDF media/109618 | 1 | fda_cds2026 |  |
| 17 | WebSearch | Web (SDAIA) | sdaia.gov.sa National Framework Artificial Intelligence Risk Management | 20 | DPA adoption event | No official sdaia.gov.sa result |
| 18 | WebSearch | Web (SDAIA) | SDAIA AI Ethics Principles version 2.0 September 2023 pdf | 10 | sdaia_ethics2023 (secondary) | No official sdaia.gov.sa result |
| 19 | WebFetch | sdaia.gov.sa | AI ethics principles PDF (guessed path) | 0 |  | Not allowlisted |
| 20 | WebFetch | Digital Policy Alert | Event 41793 NAIRMF adoption | 1 | sdaia_nairmf2026 (14 Jul 2026) |  |
| 21 | WebFetch | Arab News | Unified risk framework article 29 Sep 2026 | 1 | sdaia_nairmf2026 |  |
| 22 | WebFetch | Arab News | Kingdom launches framework for responsible AI adoption (14 Jul 2026) | 1 | sdaia_nairmf2026 |  |
| 23 | WebFetch | Gowling WLG | NAIRMF article 22 Jul 2026 | 1 | sdaia_nairmf2026 (secondary) |  |
| 24 | WebSearch | Web (BMC/PMC) | clinical decision support system Saudi Arabia hospital alert override study | 10 | alsaidan2022 | PMC10484150 not read |
| 25 | WebSearch | Web (arXiv/ACL) | large language model Arabic versus English medical questions accuracy comparison GCC | 10 | abouzahir2026; mariya2026 |  |
| 26 | WebSearch | Web (JMIR/PMC) | Saudi Arabia generative AI clinical practice physicians cross-sectional JMIR 2025 | 10 | alhazmi2025 | PMC12767741, PMC12472769, PMC11057398 not readable |
| 27 | WebSearch | Web | Saudi hospital large language model evaluation clinical cases physicians comparison 2025 | 10 | 0 | Non-Saudi studies |
| 28 | WebFetch | PMC | PMC9012024 | 0 |  | Redirect not allowlisted |
| 29 | WebFetch | JMIR | formative 2025 e79730 | 1 | alhazmi2025 |  |
| 30 | WebFetch | PMC | PMC12685282 | 0 |  | Redirect not allowlisted |
| 31 | WebFetch | arXiv | 2508.15797v1 | 1 | aldahoul2025 |  |
| 32 | WebFetch | arXiv | 2602.05374v1 | 1 | abouzahir2026 |  |
| 33 | WebFetch | PMC | PMC9012024, PMC12685282, PMC10340744 (pmc host) | 0 |  | Not allowlisted / reCAPTCHA |
| 34 | Bash (curl) | Europe PMC REST API | PMCID abstracts for 8 Saudi studies | 0 |  | Agent proxy 403 for www.ebi.ac.uk |
| 35 | WebFetch | Europe PMC REST API | PMCID search | 0 |  | Not allowlisted |
| 36 | WebFetch | UCL Discovery | s12911-022-01838-1.pdf | 1 | alsaidan2022 |  |
| 37 | WebFetch | Cureus | SMLE article PDF | 0 |  | Redirect to assets.cureus.com not allowlisted |
| 38 | WebFetch | IUPUI ScholarWorks | Temsah 2023 record | 0 |  | Bot protection |
| 39 | WebSearch | Web | Temsah ChatGPT future digital health healthcare workers perceptions Saudi Arabia 2023 Healthcare | 10 | temsah2023 (MDPI link) |  |
| 40 | WebSearch | Web (WHO) | WHO guidance ethics governance large multi-modal models 2025 update | 10 | who2024lmm | News coverage (secondary) |
| 41 | WebFetch | who.int | Publication 9789240084759 | 1 | who2024lmm |  |
| 42 | WebFetch | MDPI | Healthcare 11(13):1812 | 1 | temsah2023 |  |
| 43 | WebSearch | Web (WHO) | WHO 2021 Ethics and governance of artificial intelligence for health six principles 9789240029200 | 10 | who2021ethics |  |
| 44 | WebFetch | who.int | WHO news 18-01-2024 LMM guidance | 1 | who2024lmm |  |
| 45 | WebFetch | who.int | WHO news 28-06-2021 six principles | 1 | who2021ethics |  |
| 46 | WebSearch | Web (NIST) | NIST AI 600-1 Generative Artificial Intelligence Profile July 2024 confabulation | 10 | nist_ai600_1 | Law-firm summaries |
| 47 | WebFetch | nist.gov | NIST AI 600-1 publication page | 1 | nist_ai600_1 |  |
| 48 | WebSearch | Web (NIST) | NIST AI RMF 1.0 NIST AI 100-1 January 2023 revision 2026 | 15 |  | Official pages not fetched (usage limit) |
| 49 | WebSearch | Web (SFDA) | SFDA MDS-G010 AI medical device guidance revision 2025 2026 new version | 10 | SFDA AR page | No revised version found |
| 50 | WebFetch | sfda.gov.sa | MDS-G010ML.pdf | 1 | sfda_mdsg010 |  |
| 51 | WebFetch | sfda.gov.sa | MDS-G010 Arabic page | 1 | sfda_mdsg010 |  |
| 52 | WebSearch | Web (SHC/NHIC) | Saudi Health Council National Health Information Center artificial intelligence guidelines healthcare | 17 |  | Reviews, Zenodo review (not peer-reviewed), PwC report; no SHC/NHIC AI guidance found |
| 53 | WebSearch | Web (SDAIA) | SDAIA Generative AI Guidelines government public January 2024 | 15 | Generative AI Guidelines noted (secondary) | Not read |
| 54 | WebSearch | Web (MOH) | Ministry of Health Saudi Arabia artificial intelligence policy healthcare moh.gov.sa | 19 | MOH AI page; Kuwait MOH news | MOH Digital Health Strategy Update and Open Data Policy not read |
| 55 | WebFetch | moh.gov.sa | Knowledge management artificial-intelligence page | 1 |  | No AI governance content |
| 56 | WebFetch | Kuwait Times | MOH guide regulating AI use in healthcare | 1 | kuwait_moh2026 |  |
| 57 | WebFetch | Al Tamimi & Co. | AI in Healthcare - KSA (Jan 2025) | 1 | sdaia_ethics2023 (secondary) |  |
| 58 | WebSearch | Web | Qatar OR UAE physicians large language models clinical decision-making study 2024 2025 | 10 | qunaibi2026 | Hakam 2026 (Germany) excluded |
| 59 | WebSearch | Web | ChatGPT Arabic responses health questions accuracy evaluation Saudi physicians rated | 10 | mohammad2024; alqahtani2025 | PMC12513007 oral health (not read) |
| 60 | WebFetch | JMIR AI | 2025 e69209 PDF | 0 |  | Empty page |
| 61 | WebFetch | JMIR | mededu 2026 e75534 | 1 | qunaibi2026 |  |
| 62 | WebFetch | MDPI | BDCC 8(11):157 | 1 | mohammad2024 |  |
| 63 | WebFetch | DOAJ | PLoS ONE MASLD Arabic ChatGPT record | 1 | alqahtani2025 |  |
| 64 | WebFetch | JMIR | 2026 e91095 | 1 |  | Excluded: German hospitals, not GCC |
| 65 | WebFetch | arXiv | 2501.09825 | 1 | saadi2025 |  |
| 66 | WebFetch | arXiv | 2611.16821 | 1 | mariya2026 (non-GCC, flagged) |  |
| 67 | WebFetch | ACL Anthology | 2026.healing-1.13 | 1 | abouzahir2026 published version |  |
| 68 | WebFetch | ICLR virtual | MedAraBench poster 10011856 | 1 | abudaoud2026medarabench venue |  |
| 69 | WebSearch | Web | Saudi tertiary hospital implementation artificial intelligence clinical decision support evaluation outcomes | 10 |  | Vendor piece (Wolters Kluwer) excluded; PMC12309619 not read |
| 70 | WebSearch | Web | ChatGPT GPT-4 compared with Saudi clinical guidelines accuracy study Saudi authors 2024 | 10 | kutbi2025; abanmy2025 |  |
| 71 | WebFetch | JMIR | medinform 2025 e68044 | 0 |  | Empty page |
| 72 | WebFetch | Frontiers | fdgth.2026.1672941 | 1 | kutbi2025 (duplicate version) | Flagged possible duplicate publication |
| 73 | WebFetch | JMIR | formative 2025 e84251 | 1 | kutbi2025 |  |
| 74 | WebFetch | Frontiers | frai.2025.1550591 | 1 | abanmy2025 |  |
| 75 | WebFetch | OpenAlex API | search SMLE title | 0 |  | Not allowlisted |
| 76 | WebFetch | BVS/MEDLINE | mdl-37829968 | 1 | aljindan2023 |  |
| 77 | WebSearch | Web | Perceptions and Attitudes of Emergency Physicians in Saudi Arabia Regarding Medical Use of Artificial Intelligence | 10 |  | Only PMC link (blocked) |
| 78 | WebSearch | Web | Ethical and Practical Considerations of Physicians and Nurses on Integrating AI in Clinical Practices in Saudi Arabia | 10 |  | MDPI link found; fetch failed on usage limit |
| 79 | WebFetch | MDPI / arXiv / nist.gov | Nursing Reports 15(9):309; arXiv 2507.10216v2; NIST AI RMF page | 0 |  | WebFetch usage limit reached |
| 80 | WebSearch | Web (SDAIA) | sdaia.gov.sa AI Ethics Principles document English | 15 |  | No official sdaia.gov.sa link; IAU-hosted copy noted |
| 81 | not run | Saudi Digital Library (login-only) | ("large language model*" OR ChatGPT OR "generative AI" OR "clinical decision support*" OR CDSS) AND (Saudi OR KSA OR GCC OR Gulf OR Qatar OR UAE OR Kuwait OR Oman OR Bahrain) AND (physician* OR clinician* OR hospital* OR clinical), 2020-2026 | 0 |  | Inaccessible: login required |

### S8 Source audit of [1]–[39] (`source_audit_searchlog.jsonl`, 164 entries; all dated 2026-11-27)

| # | Tool | Source targeted | Exact query or URL (as logged) | Screened | Included | Excluded / reason (truncated) |
|---|---|---|---|---|---|---|
| 1 | ToolSearch | Scholar_Sidekick MCP | select:Scholar_Sidekick resolveIdentifier,verifyCitation,checkRetraction,auditBibliography | 4 tools loaded | auditBibliography; resolveIdentifier attempted | Both calls returned 'You are not subscribed to this API'; Scholar_Sidekick unusable this session |
| 2 | Bash curl | Crossref API (api.crossref.org) for 19 DOIs | https://api.crossref.org/works/<DOI> x19 | 0 |  | Egress proxy 403; Crossref, PubMed eutils, OpenAlex, Semantic Scholar, arXiv, doi.org, ACL Anthology, NeurIPS all unreachable from container |
| 3 | WebFetch | Crossref API | https://api.crossref.org/works/10.1136/bmj.38398.500764.8F | 0 |  | URL not on session allowlist |
| 4 | device_bash curl | Crossref / PubMed / arXiv from user device | curl crossref, pubmed, arxiv | 0 |  | Proxy 403 on device too |
| 5 | WebSearch | PubMed/PMC [1] | Kawamoto Houlihan Balas Lobach 2005 BMJ Improving clinical practice ... pubmed | 10 | PubMed 15767266; PMC555881 | AHRQ, Emerald, ODU secondary listings |
| 6 | WebSearch | PubMed/PMC [2] | van der Sijs ... Overriding of drug safety alerts ... JAMIA 2006 pubmed | 10 | PMC1447540; PubMed 16357358 | repository/thesis copies, other papers |
| 7 | WebSearch | PubMed/PMC [3] | Wong Otles Donnelly External Validation ... Sepsis ... 2021 | 10 | PMC8218233; PMC8329740 (correction) | news releases |
| 8 | WebSearch | JAMIA/indices [5] | Lyell Coiera Automation bias and verification complexity JAMIA 2017 | 10 | researchr bibtex; PMC5356416 candidate | bohrium aggregator, other papers |
| 9 | WebSearch | PubMed/PMC [4] | Goddard Roudsari Wyatt Automation bias ... 21685142 | 10 | PMC3240751; OUP 19/1/121; dblp | aggregators, blogs |
| 10 | WebFetch | PubMed [1] | https://pubmed.ncbi.nlm.nih.gov/15767266/ | 1 |  | reCAPTCHA page; no content |
| 11 | WebFetch | PubMed [2] | https://pubmed.ncbi.nlm.nih.gov/16357358/ | 1 |  | empty shell page; no content |
| 12 | WebFetch | PMC [3] | https://pmc.ncbi.nlm.nih.gov/articles/PMC8218233 | 1 | full text: metadata, abstract, results, correction notice |  |
| 13 | WebFetch | PMC [4] | https://pmc.ncbi.nlm.nih.gov/articles/PMC3240751 | 1 |  | reCAPTCHA page |
| 14 | WebFetch | researchr (index) [5] | https://researchr.org/publication/LyellC17/bibtex | 1 | BibTeX: JAMIA 24(2):423-431, 2017, doi 10.1093/jamia/ocw105 |  |
| 15 | WebFetch | PMC [1] | https://pmc.ncbi.nlm.nih.gov/articles/PMC555881 | 1 |  | reCAPTCHA |
| 16 | WebFetch | PMC [2] | https://pmc.ncbi.nlm.nih.gov/articles/PMC1447540 | 1 |  | reCAPTCHA |
| 17 | WebFetch | OUP publisher [4] | https://academic.oup.com/jamia/article/19/1/121/732254 | 1 |  | server error |
| 18 | WebFetch | PMC [5] | https://pmc.ncbi.nlm.nih.gov/articles/PMC5356416 | 1 |  | reCAPTCHA |
| 19 | WebSearch | Europe PMC REST docs | Europe PMC RESTful web service search API | 10 |  | Attempted REST URL rejected: not on allowlist (only exact search-result URLs fetchable) |
| 20 | WebFetch | Duke Scholars repository [1] | https://scholars.duke.edu/publication/703065 | 1 | Metadata + abstract: BMJ 330(7494):765, 2005, DOI 10.1136/bmj.38398.500764.8F, PMID 15767266; 70 studies, 68% of trials, 30/32 (94%) |  |
| 21 | WebFetch | Erasmus repository [2] | https://repub.eur.nl/pub/60465 | 1 | Metadata + abstract: JAMIA 13(2):138-147, 2006; 17 papers; 49%-96% |  |
| 22 | WebFetch | dblp [4] | https://dblp.org/rec/journals/jamia/GoddardRW12 | 1 |  | Anubis bot block |
| 23 | WebFetch | Warwick WRAP [4] | https://wrap.warwick.ac.uk/id/eprint/47808 | 1 |  | Different item (2011 Stud Health Technol Inform conference paper by same authors); excluded |
| 24 | WebSearch | PMC/BMJ full text [1] | Kawamoto 2005 BMJ ... of 71 systems 68% 95% confidence interval | 10 | PMC555881 table link | secondary listings |
| 25 | WebSearch | JAMIA record [4] | Automation bias systematic review ... 19(1):121-127 doi 10.1136/amiajnl-2011-000089 | 10 | FH Zwickau library catalog record (DOI-keyed); WUSTL journal club | aggregators |
| 26 | WebSearch | PubMed/JAMIA [5] | Automation bias and verification complexity Lyell Coiera 10.1093/jamia/ocw105 | 10 | researchr; PMC5356416 candidate | other papers |
| 27 | WebFetch | Crossref [5] | https://api.crossref.org/works/10.1093/jamia/ocw105 | 0 |  | Not on allowlist |
| 28 | WebFetch | PMC table [1] | https://pmc.ncbi.nlm.nih.gov/articles/PMC555881/table/tbl5 | 1 |  | reCAPTCHA |
| 29 | WebSearch | Crossref via search [4] | api.crossref.org/works/10.1136/amiajnl-2011-000089 | 10 |  | Only other DOIs' Crossref records returned |
| 30 | WebFetch | Library catalog (index) [4] | katalog.fh-zwickau.de Record ai-49 (DOI 10.1136/amiajnl-2011-000089) | 1 | JAMIA 19(1):121-127, 2012, OUP | no authors/abstract on record |
| 31 | WebFetch | WUSTL journal club [4] | https://journalclub.wustl.edu/?p=11051 | 1 | Goddard K, Roudsari A, Wyatt JC; PMID 21685142; epub 16 Jun 2011 |  |
| 32 | WebSearch | Nature/Springer, PMC [6] | Hager Mayer Khader Evaluation and mitigation ... Nature Medicine 30 2613 | 10 | Springer link page; TUM portal; PMC11405275 | news/journal club pages |
| 33 | WebSearch | PhysioNet [7] | PhysioNet MIMIC-IV-Ext Clinical Decision Making Hager Jungmann Rueckert 1.1 | 10 | physionet.org/content/mimic-iv-ext-cdm/ | metrics pages, other datasets |
| 34 | WebSearch | Nature/repository [8] | Johri CRAFT-MD ... Nature Medicine 31 77-86 vignettes | 10 | Nature Index record; gwern PDF copy of published article; GitHub | news releases, blogs |
| 35 | WebSearch | npj Digit Med [9] | AgentClinic npj Digital Medicine 2026 Schmidgall s41746-026-02674-7 | 10 | agentclinic.github.io (project page with npj BibTeX) | unrelated papers |
| 36 | WebSearch | NEJM AI / arXiv [10] | MedAgentBench NEJM AI 2025 AIdbp2500144 Jiang ... | 10 | arXiv 2501.14654 v1/v2; Stanford HAI | journal club |
| 37 | WebSearch | PMC/JAMA [11] | Goh Large Language Model Influence on Diagnostic Reasoning ... e2440969 | 10 | PMC11519755; UMN experts record | news |
| 38 | WebFetch | Springer publisher page [6] | https://link.springer.com/10.1038/s41591-024-03097-1 | 1 | Full text: 2,400 cases, 4 pathologies, models (Llama 2 Chat, OASST, WizardLM, Clinical Camel, Meditron; only first 3 in simulated environment), guideline/lab/in […] | full author list not on page |
| 39 | WebFetch | PhysioNet [7] | https://www.physionet.org/content/mimic-iv-ext-cdm/ | 1 | v1.1, 2024-07-08, DOI 10.13026/ztyg-ah64, credentialed, CITI, PhysioNet Credentialed Health Data License 1.5.0, 2,400 patients with per-pathology counts |  |
| 40 | WebFetch | Nature Index [8] | https://www.nature.com/nature-index/article/10.1038/s41591-024-03328-5 | 0 |  | client error |
| 41 | WebFetch | AgentClinic project page [9] | https://agentclinic.github.io/ | 1 | npj title, 7 authors, DOI 10.1038/s41746-026-02674-7, abstract quotes | volume/article number absent |
| 42 | WebFetch | PMC [11] | https://pmc.ncbi.nlm.nih.gov/articles/PMC11519755/ | 1 |  | reCAPTCHA |
| 43 | WebFetch | TUM research portal [6] | portal.fis.tum.de publication page | 1 | Full 11-author list; Nat Med 30(9):2613-2622; online 2024-07-13 |  |
| 44 | WebFetch | nature.com [9] | https://www.nature.com/articles/s41746-026-02674-7 | 0 |  | Not on allowlist (URL came from page text, not search) |
| 45 | WebFetch | Published-article PDF copy (gwern.net) [8] | 2025-johri.pdf | 1 (first 100k chars) | 12 authors; 2,000 vignettes (1,800 MedQA-USMLE, 100 Derm-Public, 100 Derm-Private); 12 specialties; GPT-4 0.820->0.627 | vol/pages not on PDF |
| 46 | WebFetch | UMN experts repository [11] | experts.umn.edu Goh record | 1 | 16 authors, JAMA Netw Open 7(10):e2440969, PMID 39466245, NCT06157944; 50 physicians; 76% vs 74%, 2 pp (-4 to 8), P=.60; LLM alone +16 pp (2-30), P=.03 |  |
| 47 | WebSearch | npj Digit Med / arXiv [9] | AgentClinic: a multimodal benchmark for tool-using clinical AI agents npj Digital Medicine | 10 | arXiv 2405.07960 v1-v5 html/abs | nature.com article page not returned by search |
| 48 | WebSearch | PubMed/Harvard DBMI [8] | Johri patient interaction tasks Nat Med 2025 31(1) 77-86 pubmed | 10 | DBMI HMS publication record | news |
| 49 | WebSearch | NEJM AI [10] | MedAgentBench NEJM AI 2025 vol 2 no 9 Claude 3.5 Sonnet 69.67% | 10 | Stanford ML group project page | news |
| 50 | WebFetch | arXiv HTML v5 [9] | https://arxiv.org/html/2405.07960v5 | 2 passes (first 100k of 140k chars) | Section 3.1 'only weakly predictive'; Section 3.2 GPT-4 bias: max absolute reduction 4%, average 1.5%; AgentClinic-MedQA 215 cases | MIMIC-IV n not in fetched portion |
| 51 | WebFetch | Harvard DBMI record [8] | dbmi.hms.harvard.edu publication page | 1 | Nat Med 31(1):77-86, 2025, PMID 39747685, 12 authors |  |
| 52 | WebFetch | Stanford ML group page [10] | stanfordmlgroup.github.io/projects/medagentbench | 1 | 300 tasks, 10 categories, 100 patients, 785,207 records, 69.67% Claude 3.5 Sonnet v2; GitHub | no licence stated |
| 53 | WebSearch | NEJM AI [10] | ai.nejm.org MedAgentBench Virtual EHR Environment NEJM AI AIdbp2500144 | 10 | Stanford HAI, ctisus journal club | marktechpost news |
| 54 | WebFetch | ctisus journal club [10] | https://ctisus.com/learning/journalclub/345275 | 1 | Published title and authors with degrees | no venue details |
| 55 | WebFetch | Stanford HAI news [10] | hai.stanford.edu MedAgentBench news | 1 | States published in NEJM AI; link ai.nejm.org/doi/full/10.1056/AIdbp2500144; published title | secondary (institutional news), vol/issue absent |
| 56 | WebSearch | NEJM AI [10] | MedAgentBench: A Virtual EHR Environment ... NEJM AI 2025;2(9) | 10 |  | no NEJM AI or PubMed record returned; vol/issue unverified |
| 57 | WebFetch | arXiv HTML v2 [10] | https://arxiv.org/html/2501.14654v2 | 1 | 300 tasks/10 categories/100 patients/785,207 records/12 LLMs (Sec 2.5 says 11)/69.67%/max 8 rounds; v2 12 Feb 2025 |  |
| 58 | WebSearch | NeurIPS proceedings / arXiv [12] | MediQ Question-Asking LLMs and a Benchmark ... NeurIPS 2024 proceedings paper | 10 | neurips.cc poster 94856; arXiv 2406.00922; NSF PAR 10594905 | slides, MSR page |
| 59 | WebSearch | arXiv / GitHub [13] | HealthBench openai simple-evals license MIT healthbench Arora 2505.08775 | 10 | arXiv HTML v1; openai.com/index/healthbench | HF mirrors (third-party re-uploads), HealthBench Professional (different paper) |
| 60 | WebSearch | Nature Medicine / arXiv [14] | Holistic evaluation of large language models for medical tasks with MedHELM Nature Medicine 2026 | 10 | arXiv 2505.23802; Stanford Health Care record 969084; Stanford GSB record |  |
| 61 | WebSearch | NeurIPS proceedings [15] | MedCalc-Bench NeurIPS 2024 Datasets and Benchmarks proceedings Khandekar | 10 | proceedings.neurips.cc hash 99e81750...; neurips.cc oral 98021; arXiv v1-v4; PMC12478433 |  |
| 62 | WebFetch | NSF PAR author manuscript [12] | https://par.nsf.gov//servlets/purl/10594905 | 0 |  | robots.txt unreachable |
| 63 | WebFetch | NeurIPS proceedings [15]; Stanford HC [14]; arXiv HTML [13] | 3 fetches | 0 |  | WebFetch 5-hour usage limit hit at 20:24 (Riyadh); resets 21:30 |
| 64 | WebSearch | arXiv / NSF PAR [12] | MediQ NeurIPS 2024 11.3% accuracy drop asking questions abstention 22.3% | 10 | arXiv v1/v3 PDF/HTML; ar5iv; NSF PAR 10562128 and 10594905 |  |
| 65 | WebSearch | Nat Commun / PMC [17] | An automated framework for assessing how well LLMs cite relevant medical references Nature Communications 16 3615 | 10 | PMC12003634; Stanford Law listing; arXiv 2402.02008 v1 | paperswithcode mirror |
| 66 | WebSearch | NeurIPS proceedings [18] | MDAgents Adaptive Collaboration ... proceedings.neurips.cc 2024 | 10 | proceedings hash 90d1fc07...; Paper-Conference.pdf; neurips.cc oral 97988; arXiv v1-v3 | HF mirror |
| 67 | WebSearch | NeurIPS [19] | MedAgentBoard NeurIPS 2025 Datasets and Benchmarks Track proceedings | 10 | neurips.cc poster 121792; arXiv 2505.12371v2; proceedings.com listing | aitopics |
| 68 | WebSearch | arXiv / NeurIPS [20] | MedChain bridging the gap ... arXiv 2412.01605 authors | 10 | proceedings.neurips.cc 2025 hash 6bc02900... Datasets_and_Benchmarks_Track; neurips.cc poster 121580; arXiv v1/v2 |  |
| 69 | WebSearch | NeurIPS [21] | Why Do Multi-Agent LLM Systems Fail? NeurIPS 2025 Datasets and Benchmarks Cemri | 10 | neurips.cc poster 121528; neurips.cc 122442; arXiv 2503.13657v3 |  |
| 70 | WebSearch | NeurIPS proceedings [19] | proceedings.neurips.cc 2025 Datasets_and_Benchmarks_Track MedAgentBoard | 10 | papernotes NeurIPS2025 listing; proceedings.com | no proceedings.neurips.cc hash page returned |
| 71 | WebSearch | NeurIPS proceedings [21] | proceedings.neurips.cc 2025 Why Do Multi-Agent LLM Systems Fail Abstract Datasets_and_Benchmarks_Track | 10 |  | no proceedings.neurips.cc page returned |
| 72 | WebSearch | arXiv [23] | arXiv 2611.17610 More agents, more samples, or more thinking multi-agent LLMs PACE | 10 |  | none match; different PACE paper (2402.01750) excluded |
| 73 | WebSearch | arXiv [25] | arXiv 2609.04217 At equal inference cost multi-agent structure single frozen agent | 10 | arxiv.org/pdf/2609.04217 | VentureBeat news excluded |
| 74 | WebSearch | arXiv [22] | arXiv 2604.02460 Tran Kiela single-agent multi-agent equal thinking token budgets | 10 | arXiv html v1, pdf, abs | news/blogs excluded |
| 75 | WebSearch | arXiv [23] | Untangling coordination, ensembling, and test-time compute in multi-agent LLMs | 10 |  | no match |
| 76 | WebSearch | arXiv [24] | arXiv 2605.00914 The Cost of Consensus ... | 10 | arXiv html + pdf; CAIS 2026 program page | chatpaper/emergentmind aggregators |
| 77 | WebSearch | Nat Commun / repository [26] | Griot Hemptinne Vanderdonckt Yuksel lack essential metacognition Nature Communications 2025 642 | 10 | UCLouvain DIAL record + PDF bitstream; IDEAS/RePEc; DOAJ catalog | news |
| 78 | WebSearch | JMIR [27] | Omar Agbareia ... Benchmarking the Confidence ... JMIR Medical Informatics e66917 | 10 | medinform.jmir.org/2025/1/e66917 (+/PDF, /XML, /authors) | catalog mirrors |
| 79 | WebSearch | JAMIA / medRxiv [28] | Savage Large language model uncertainty proxies ... AUC ECE sample consistency | 10 | api.crossref.org/works/10.1093%2FJAMIA%2FOCAE254; medRxiv 2024.06.06.24308399v2 full text | unrelated arXiv 2506.10769 |
| 80 | WebSearch | ACL Anthology [29] | Machcha Knowing When to Abstain ... EACL 2026 aclanthology | 10 | aclanthology 2026.eacl-long.291 (+.bib); arXiv 2601.12471v2 |  |
| 81 | WebSearch | arXiv [30] | arXiv 2611.08780 biomedical fine-tuning abstention medical LLMs audit MedAbstain | 10 |  | no match for 2611.08780 |
| 82 | WebSearch | ACL Anthology [31] | aclanthology 2026.acl-long.1365 LLMs (almost) never abstain medical uncertainty | 10 | aclanthology 2026.acl-long.1365 (+.bib) |  |
| 83 | WebSearch | PMC [32] | PMC13795786 emergency department triage physicians LLM undertriage GPT-4.1 36.39% | 10 |  | only older/different triage studies (JMIR 2024, arXiv 2504.16273) |
| 84 | WebSearch | MDPI [33] | J Clin Med 2026 15(4) 1512 LLM ESI 39,375 encounters weighted kappa | 10 |  | different studies (JMIR Med Inform 2026 e82026, BIFOLD 16-LLM study) |
| 85 | WebSearch | arXiv [34] | EQUITRIAGE gender bias LLM triage MIMIC-IV-ED arXiv 2605.03998 | 10 | arxiv.org/pdf/2605.03998 | review aggregators; different paper 2511.17124 |
| 86 | WebSearch | Nature portfolio [35] | calibration 48 LLMs ACG 2022 gastroenterology ... s44355-026-00053-3 | 10 | arXiv 2503.18562 (possible preprint: Self-Reported Confidence of LLMs in Gastroenterology); Research Square rs-6725427 |  |
| 87 | WebSearch | PhysioNet [36][37] | PhysioNet news Use of MIMIC data with LLMs ... Responsible use ... GPT | 10 | physionet.org/news/post/gpt-responsible-use; /llm-responsible-use/ |  |
| 88 | WebSearch | MDPI [38] | Jin Pan Oufattole Weng Fang Szolovits What Disease ... Applied Sciences 2021 6421 | 10 |  | no direct record; teaching/thesis PDFs |
| 89 | WebSearch | ACL Anthology [39] | aclanthology 2024.findings-acl.33 MedAgents | 10 | aclanthology 2024.findings-acl.33 (+.bib, .xml, .pdf) | ICLR virtual listing (unclear) |
| 90 | WebSearch | MDPI / DSpace [38] | MDPI applsci 11 14 6421 MedQA | 10 | mdpi.com/2076-3417/11/14/6421; MIT DSpace; DOAJ |  |
| 91 | WebSearch | ACL Anthology [16] | aclanthology 2024.findings-acl.372 ... bib | 10 | aclanthology .bib; dblp |  |
| 92 | WebSearch | MDPI/JMIR [33] | medinform.jmir.org 2026 LLM triage ... jcm15041512 | 10 |  | no J Clin Med record |
| 93 | WebSearch | general [32] | real-world ED cohort physicians versus LLMs triage undertriage overtriage specialty assignment 2026 | 10 |  | no record matching PMC13795786 figures; Research Square rs-9727564 and Weill Cornell news noted but unverified relation |
| 94 | WebSearch | arXiv [30] | abstention arXiv November 2026 biomedical fine-tuned models abstain less than base | 10 |  | no match |
| 95 | WebSearch | DOI [35] | "s44355-026-00053-3" | 13 |  | no match |
| 96 | WebSearch | PMC [32] | "PMC13795786" | 10 |  | no match |
| 97 | WebSearch | MDPI [33] | mdpi.com 2077-0383 15 4 1512 LLM triage ESI | 10 |  | no match |
| 98 | WebSearch | arXiv [30] | "2611.08780" arXiv abstention medical | 10 |  | no match |
| 99 | WebSearch | arXiv [23] | "2611.17610" arXiv multi-agent | 10 |  | no match |
| 100 | WebFetch | arXiv HTML v1 [17] | https://arxiv.org/html/2402.02008v1 | 1 | Table 4: GPT-4(RAG) statement 0.694 (0.685,0.703), response 0.543 (0.519,0.569); Sec 4.1.2: 88.0% vs 85.2%, 284 pairs, p=0.21; 1,200 questions, >40K pairs; 5 LL […] | SourceCleanup 34.7% (52/150) NOT in v1 |
| 101 | WebFetch | Stanford Law listing [17] | law.stanford.edu publication page | 1 | Nat Commun 16:3615, 2025 (16 Apr 2025); 10 authors; abstract: 7 LLMs, 800 questions, 58,000 pairs, 50-90% not fully supported, GPT-4o Web Search ~30% statements […] | DOI not on page |
| 102 | WebFetch | PMC [17] | https://pmc.ncbi.nlm.nih.gov/articles/PMC12003634/ | 1 |  | reCAPTCHA |
| 103 | WebSearch | Nat Commun [17] | SourceCheckup SourceCleanup Nature Communications 2025 88.7% verifier agreement | 10 | IDEAS/RePEc record | PR news, unrelated |
| 104 | WebFetch | arXiv PDF v3 (NeurIPS camera-ready) [12] | https://arxiv.org/pdf/2406.00922v3 | 1 | 11.3% (Intro, 4.2, 5.1: BASIC vs non-interactive Initial, relative, avg across LLMs); 22.3% vs BASIC and 12.1% vs Initial (4.3); 51.2% of Initial-Full gap; Scal […] |  |
| 105 | WebFetch | NeurIPS proceedings [15] | proceedings.neurips.cc 2024 hash 99e81750... | 1 | 17 authors; NeurIPS 37 D&B Track; pp. 84730-84745; DOI 10.52202/079017-2690; >1000 instances, 55 tasks |  |
| 106 | WebSearch | nature.com [17] | nature.com/articles/s41467-025-58551-6 | 10 |  | no matching page returned |
| 107 | WebFetch | arXiv HTML v4 [15] | https://arxiv.org/html/2406.12036v4 (2 passes) | 1 | 1,047 instances (Sec 2.2); 10,053 training (App A.5); 19 rule + 36 equation; Open-Patients incl. PMC-Patients; 'CC-BY-SA 4.0 ... non-commercial purposes' (App B […] |  |
| 108 | WebFetch | arXiv HTML v1 [13] | https://arxiv.org/html/2505.08775v1 | 1 (first 100k chars) | 5,000/48,562/262/60/26; Consensus 3,671; Hard 1,000; Table 2 themes: emergency referrals 482, context seeking 594, responding under uncertainty 1,071; mostly sy […] | licence not in paper |
| 109 | WebFetch | IDEAS/RePEc [17] | ideas.repec.org natcom v16 58551-6 | 1 | Nat Commun 16(1), 2025, DOI 10.1038/s41467-025-58551-6; abstract | verifier agreement not in abstract |
| 110 | WebSearch | GitHub [13] | github openai simple-evals LICENSE healthbench MIT | 10 | github.com/openai/simple-evals | third-party forks/mirrors |
| 111 | WebFetch | GitHub [13] | https://github.com/openai/simple-evals | 1 | MIT licence; July 2025 no longer updated; not actively maintained | data hosting location not stated |
| 112 | WebFetch | arXiv HTML v2 [14] | https://arxiv.org/html/2505.23802v2 | 1 | 5/22/121; 35 benchmarks (17 existing, 5 reformulated, 13 new); access 14 public/7 gated/14 private; 9 LLMs; code github stanford-crfm/helm; v2 2 Jun 2025 |  |
| 113 | WebFetch | Stanford Health Care record [14] | stanfordhealthcare.org/publications/969/969084.html | 1 | Nat Med 2026, DOI 10.1038/s41591-025-04151-2, PMID 41559415, full author list; abstract: 37 evaluations, 9 LLMs, reasoning models 66% win rate, Claude 3.5 Sonne […] | vol/pages absent |
| 114 | WebSearch | Nat Med [14] | Bedi MedHELM Nature Medicine 2026 32 943-951 | 10 | Stanford GSB record; author PDF keyes-timothy.github.io |  |
| 115 | WebFetch | Stanford GSB record [14] | gsb.stanford.edu MedHELM publication page | 1 | Nat Med vol 32, pp. 943-951, 2026; link nature.com/articles/s41591-025-04151-2 | issue not listed |
| 116 | WebFetch | NeurIPS proceedings [18] | proceedings.neurips.cc 2024 hash 90d1fc07... | 1 | 10 authors; NeurIPS 37 Main Conference Track; pp. 79410-79452; DOI 10.52202/079017-2522; abstract has BOTH 'up to 4.2%' and 'average accuracy improvement of 11. […] |  |
| 117 | WebFetch | NeurIPS proceedings [20] | proceedings.neurips.cc 2025 hash 6bc02900... D&B | 1 | MedChain: 10 authors; NeurIPS 38 D&B Track; DOI 10.52202/085713-2498; 12,163 cases, 5 stages | pages not listed |
| 118 | WebFetch | NeurIPS virtual [19] | https://neurips.cc/virtual/2025/poster/121792 | 1 | NeurIPS 2025 poster; abstract quote | track not stated |
| 119 | WebFetch | NeurIPS virtual [21] | https://neurips.cc/virtual/2025/poster/121528 | 1 | 13 authors; spotlight poster; 1600+ traces, 7 frameworks, 14 modes, 3 categories, kappa 0.88 | track not stated |
| 120 | WebFetch | arXiv HTML v3 [18] | https://arxiv.org/html/2404.15155v3 (2 passes) | 1 | both 4.2% and 11.8% in abstract; 11.8% = 71.8%->80.3% (Sec 4.3 ablation, relative); 45.0 vs 39.0 sequential (App D.4 Table 8, high-complexity image+text); 9.3 A […] | baseline RAG status not stated |
| 121 | WebFetch | arXiv HTML v3 [21] | https://arxiv.org/html/2503.13657v3 | 1 | 150 traces (Sec 3.1), kappa 0.88; FM-3.1 6.20%, FM-3.2 8.20%, FM-3.3 9.10% over 1642 traces (Fig 1); ChatDev +9.4% (GPT-4o, same prompt); 7 frameworks; o1 LLM-a […] |  |
| 122 | WebFetch | arXiv abs [19] | https://arxiv.org/abs/2505.12371v2 | 1 | 9 full author names; v1 18 May 2025, v2 30 Oct 2025 | no comments/journal-ref |
| 123 | WebFetch | arXiv HTML v2 [20] | https://arxiv.org/html/2412.01605v2 | 1 | Table 1: MedChain-Agent 0.5200, AutoGen 0.4084, CoT 0.4189, SC 0.3910, RAG 0.4704, MDAgent 0.3426, MDAgent+RAG 0.4190; all on InternVL2-8b |  |
| 124 | WebFetch | arXiv HTML v3 [18] offset | https://arxiv.org/html/2404.15155v3 offset 100000 | 1 | see above |  |
| 125 | WebFetch | papernotes [19] | en.papernotes.org MedAgentBoard | 1 |  | redirect only |
| 126 | WebFetch | arXiv PDF v2 [19] | https://arxiv.org/pdf/2505.12371v2 | 1 | 'NeurIPS 2025 Track on Datasets and Benchmarks' venue line; DeepSeek-V3-0324 backbone; same backbone for tasks 2 and 4, differs for task 3; no compute matching |  |
| 127 | WebFetch | arXiv PDF [21] | https://arxiv.org/pdf/2503.13657.pdf | 1 | 'NeurIPS 2025 Track on Datasets and Benchmarks' venue line |  |
| 128 | WebFetch | arXiv abs [22] | https://arxiv.org/abs/2604.02460 | 1 | Tran D, Kiela D; v1 2 Apr 2026, v2 11 Apr 2026; abstract; Qwen3, DeepSeek-R1-Distill-Llama, Gemini 2.5 | no journal-ref |
| 129 | WebFetch | arXiv HTML [24] | https://arxiv.org/html/2605.00914 | 1 | Bertalanic B, Fortuna C; 29 Apr 2026; Qwen2.5-7B MMLU-Hard: self-correction 66.7% (6,170 tokens) vs debate 60.7% (17,401); zero-shot single agent 57.3% | foundation's '619 tokens' and 'single agent 66.7%' wrong |
| 130 | WebFetch | arXiv PDF [25] | https://arxiv.org/pdf/2609.04217 | 1 | 6 authors; v1 25 Jun 2026; ALFWorld 0.769 vs 0.754, delta +0.015, p=0.80 (McNemar 9-7); iso-call; Qwen2.5-7B; WebShop secondary | TPAMI-style header with no acceptance statement |
| 131 | WebFetch | arXiv PDF [34] | https://arxiv.org/pdf/2605.03998 | 1 | Young RJ, Matthews AM; 5 models; 374,275 evaluations; 18,714 vignettes (9,368+9,346) MIMIC-IV-ED; 2.03:1 for Gemini-3-Flash baseline at ESI-1 (75 vs 37 flips) | date not in text |
| 132 | WebFetch | UCLouvain DIAL [26] | research.dial.uclouvain.be handle 2078.5/239048 | 1 | Nat Commun 16(1), 2025, DOI 10.1038/s41467-024-55628-6; 4 authors; abstract: twelve models | size not in abstract |
| 133 | WebFetch | JMIR publisher [27] | https://medinform.jmir.org/2025/1/e66917 | 1 | 5 authors; JMIR Med Inform 13:e66917, 16 May 2025, DOI 10.2196/66917; 12 LLMs, 1,965 MCQs (655x3?) 5 specialties; 0.6-5.4%; r=-0.40 P=.001 (abstract + Results C […] |  |
| 134 | WebFetch | Crossref (URL from search result) [28] | https://api.crossref.org/works/10.1093%2FJAMIA%2FOCAE254 | 1 | 8 authors; JAMIA 32(1):139-149; online 2024-10-12, print 2025-01-01; no update-to/updated-by (no retraction/correction); abstract AUC 0.68-0.79 (SC sentence emb […] | no ECE in abstract |
| 135 | WebSearch | OUP JAMIA [28] | academic.oup.com jamia uncertainty proxies Savage ... AUC ECE | 10 | medRxiv v1 PDF | other papers |
| 136 | WebFetch | medRxiv v2 full text [28] | medrxiv.org/content/10.1101/2024.06.06.24308399v2.full | 1 | preprint: GPT-3.5/GPT-4/Llama2-70B/Llama3-70B; MedQA, NEJM case reports, Stanford dataset; per-model SC AUC diagnosis/treatment; diagnosis > treatment | ECE only in Fig 9 (values not extractable) |
| 137 | WebFetch | ACL Anthology [31] | https://aclanthology.org/2026.acl-long.1365/ | 1 | Cocchieri A, Ragazzi L, Tagliavini G, Moro G; Proc. ACL 2026 Vol 1, pp. 29573-29613; DOI 10.18653/v1/2026.acl-long.1365; MedQAbstain | abstract has no numbers |
| 138 | WebFetch | ACL Anthology [29] | https://aclanthology.org/2026.eacl-long.291 | 1 | Published: Proc. EACL 2026 Vol 1, pp. 6153-6182; DOI 10.18653/v1/2026.eacl-long.291; 7 authors |  |
| 139 | WebFetch | ACL Anthology [39] | https://aclanthology.org/2024.findings-acl.33.bib | 1 | 8 authors; Findings ACL 2024 pp. 599-621; DOI 10.18653/v1/2024.findings-acl.33 |  |
| 140 | WebFetch | ACL Anthology [16] | https://aclanthology.org/2024.findings-acl.372.bib | 1 | 4 authors; pp. 6233-6251; DOI 10.18653/v1/2024.findings-acl.372 |  |
| 141 | WebFetch | MDPI publisher [38] | https://mdpi.com/2076-3417/11/14/6421 | 1 | 6 authors; Appl Sci 11(14):6421, 12 Jul 2021; DOI 10.3390/app11146421; CC BY 3.0; 12,723/34,251/14,123; best 36.7/42.0/70.1% |  |
| 142 | WebFetch | PhysioNet [36] | https://physionet.org/news/post/llm-responsible-use/ | 1 | 24 Sep 2025; rules quoted | no rule on publishing individual notes |
| 143 | WebFetch | PhysioNet [37] | https://physionet.org/news/post/gpt-responsible-use | 1 | 18 Apr 2023; rules quoted |  |
| 144 | WebSearch | NeurIPS proceedings [12] | proceedings.neurips.cc 2024 MediQ ... Abstract-Conference | 10 | NSF PAR 10562128; neurips.cc poster | no proceedings page returned |
| 145 | WebFetch | UCLouvain thesis PDF [26] | research.dial.uclouvain.be bitstream c76a2d03... | 1 (first 100k) | thesis lists Nat Commun publication date 14 Jan 2025 | MetaMedQA numbers not in fetched part |
| 146 | WebFetch | Nature Index [26] | nature-index article 10.1038/s41467-024-55628-6 | 0 |  | client error |
| 147 | WebFetch | DOAJ catalogue [26] | library.kab.ac.ug DOAJ record | 1 | authors, journal, DOI, ISSN 2041-1723 | no article number |
| 148 | WebFetch | NeurIPS virtual [12] | https://neurips.cc/virtual/2024/poster/94856 | 1 | poster; 7 authors; link to proceedings hash 32b80425... | proceedings link not fetchable (not from search) |
| 149 | WebSearch | NeurIPS proceedings [12] | 32b80425554e081204e5988ab1c97e9a MediQ NeurIPS proceedings | 10 |  | proceedings page not returned |
| 150 | WebSearch | HF / Nat Commun [26] | MetaMedQA 1373 questions Griot Nature Communications 2025 article 642 | 10 | HF dataset card maximegmd/MetaMedQA | news |
| 151 | WebFetch | Hugging Face dataset card (author-hosted) [26] | huggingface.co/datasets/maximegmd/MetaMedQA README | 1 | Size 1373; CC BY 4.0; citation Nat Commun 16(1):642 |  |
| 152 | WebFetch | NSF PAR [12] | https://par.nsf.gov/biblio/10562128 | 1 | authors; publisher NeurIPS | no DOI/pages |
| 153 | WebSearch | arXiv [23] | arxiv.org/abs/2611.17610 | 10 |  | no match |
| 154 | WebSearch | arXiv [30] | arxiv.org/abs/2611.08780 | 10 |  | no match |
| 155 | WebSearch | MDPI [33] | Journal of Clinical Medicine 2026 LLM ESI triage agreement physicians kappa 0.467 | 10 | Research Square rs-9727564 (screened for [32]) | other triage studies |
| 156 | WebSearch | Nature portfolio [35] | gastroenterology ACG 2022 300 questions 48 LLMs calibration Brier AUROC npj 2026 | 10 | arXiv 2503.18562; Sciety rs-6725427 |  |
| 157 | WebFetch | Sciety / Research Square [35] | sciety.org rs-6725427 v1 | 1 | title, 8 authors, 4 Jun 2025; 48 LLMs, 300 questions, Brier 0.15-0.2, AUROC ~0.6 | no published link |
| 158 | WebFetch | arXiv abs [35] | https://arxiv.org/abs/2503.18562 | 1 | arXiv v1 2025-03-24; published DOI link 10.1038/s44355-026-00053-3 | journal name absent |
| 159 | WebSearch | Nature portfolio [35] | s44355 npj journal Nature portfolio gastroenterology | 10 |  | no journal-to-prefix mapping found |
| 160 | WebSearch | journal [35] | Naderi Safavi-Naini Soroush Poorly Report Self-Confidence in Gastroenterology 2026 journal | 10 | synapsesocial index | aggregator reviews |
| 161 | WebFetch | synapsesocial index [35] | synapsesocial.com/papers/69a767febadf0bb9e87e3309 | 1 | published 5 Feb 2026, DOI 10.1038/s44355-026-00053-3 | journal name given as 'SHILAP Revista de lepidopterologia' - implausible, rejected |
| 162 | WebFetch | Research Square [32] | https://www.researchsquare.com/article/rs-9727564 | 1 |  | Benning et al. 16-LLM ED triage preprint vs nurses; no physician/GPT-4.1 figures; excluded as not [32] |
| 163 | WebSearch | PMC [32] | pmc.ncbi.nlm.nih.gov/articles/PMC13795786 | 10 |  | no match |
| 164 | WebSearch | MDPI [33] | mdpi.com/2077-0383/15/4/1512 | 10 |  | no match |
