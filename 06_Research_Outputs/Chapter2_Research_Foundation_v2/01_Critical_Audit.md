# 01 Critical Audit of the First-Pass Research Foundation

**Chapter 2 research foundation, version 2 — "An Agentic Framework for Clinical Decision Support in Healthcare".** Prepared 27 November 2026. This audit precedes and conditions every other file in this folder. It is not a Chapter 2 draft.

Citations use the stable IDs of `04_Evidence_Matrix.xlsx` ([1]–[39] first pass; [40]–[180] added in the second stage). Statements are tagged where it matters: **[E]** empirical finding from a cited source, **[G]** institutional guidance, **[M]** methodological recommendation from the literature, **[I]** this audit's own interpretation.

## 0. What was inspected

| Document | Inspected | Note |
|---|---|---|
| First-pass foundation, `ch2/Chapter2_Research_Foundation_Extended_Search.md` (39 sources, G1–G10, outline) | Yes, in full | The protocol names a PDF ("Chapter2_Research_Foundation.pdf"); the Markdown file supplied is the same report and was audited instead. |
| Structured second-stage notes: seven theme files with studies and search logs, `source_audit.md/.jsonl` (line-by-line audit of [1]–[39]), `_protocol.md` | Yes, in full (theme narratives and audit); JSONL records read programmatically | — |
| V2 key findings, `ch2v2/inputs/extended_search_v2_key_findings.md` | Yes, in full | Condensed notes only; V2's query strings are not included (see `02_Expanded_Search_Log.md`, §3). |
| Evidence matrix, `ch2v2/04_Evidence_Matrix.xlsx` (180 rows; search-log and audit sheets) | Yes, all rows read with openpyxl | Not rebuilt; corrections listed in 09. |
| Chapter 1, `ch1/chapter1.md` | Problem statement, objectives SO1–SO6, RQ1–RQ4 and scope read in full | — |
| Approved workflow, `gp-repo/Decision workflow · English.pdf` | Text extracted with pdftotext | Six stages, deterministic Stage 1 and Stage 5, verifier rules V1–V6, five statuses. |
| `gp-repo/Seminar.pdf` | Chapter 2 rows extracted | Headings 2.1–2.4 confirmed; row 2.2 names "Google scholar / SDL". |

## 1. Overall verdict

The first pass is a competent and unusually self-critical starting point. Its central reading of the literature survives the audit: LLM reliability falls in realistic workflows (P1), uncertainty is handled poorly (P2), citations do not guarantee support (P3), and multi-agent superiority is not established under fair baselines (P4). Its explicit warning that G10 was "not adequately searched" was correct and is now resolved — against a novelty claim.

Its weaknesses are concentrated in four places:

1. **Version discipline.** Several numbers were attached to the wrong version of a paper (most importantly SourceCheckup [17]), and some figures were secondary-only.
2. **Source validity.** Four sources could not be located at all ([23], [30], [32], [33]); two gaps (G4, G7) leaned on them.
3. **Peer-review labels.** Four peer-reviewed sources were labelled preprints or "acceptance not verified" ([14], [15], [20], [29]), and three items were labelled peer-reviewed without verification ([32], [33], [35]).
4. **Coverage.** Hybrid deterministic–LLM CDS, verification methods, self-correction, human-factors trials, peer-reviewed escalation studies, fair-evaluation methodology, dataset governance, institutional guidance and the Saudi/GCC context were missing or thin.

None of these invalidates the direction of the project. They do change what Chapter 2 can claim: the defensible contribution is a **controlled, safety-oriented evaluation** of a deterministic-plus-agentic design against strong matched baselines, not a new architecture.

## 2. Component-by-component audit

### 2.1 Search strategy (first pass §1)

- **Retain [I]:** the concept-block design (LLM × clinical decision × P1–P4 facets) and the database-specific strings are sound and were reused in `02_Expanded_Search_Log.md`, §7.
- **Weak [I]:**
  - No block for neuro-symbolic, rule-based, guideline-as-code or guardrail designs, which is why G10 could not be assessed.
  - No block for claim-verification methods (FActScore, AlignScore, RAGTruth, ALCE, NLI) or self-correction.
  - No regional block beyond one SDL line; no guidance block.
  - Google Scholar strings were discovery-only and not logged.
- **Misleading if repeated [I]:** §1.2 presents strings for Scopus, WoS, IEEE, ACM and SDL in the same format as executed searches. The report does say they were not run, but Chapter 2 must never present them as searches performed.

### 2.2 Search log (first pass §2)

- 22 rows; row 1 reports that Seminar.pdf was "not available" (it is now available and was read for this audit); row 20 was abandoned at the budget.
- "About 150 unique records surfaced" and "about 10 more" are approximations with no per-query counts. They cannot be audited and should not appear in Chapter 2 or in a PRISMA diagram. **[I]**
- The stopping rule ("tool budget, not saturation") was stated honestly and still applies to the second stage (see 02, §5).

### 2.3 Source inventory and bibliographic metadata (first pass §3)

The source audit checked all 39 entries (`source_audit.jsonl`; summary in `03_Verified_Source_Inventory.md`, §A). Verdicts: **VERIFIED 11, PARTIALLY VERIFIED 15, CORRECTED 9, UNVERIFIED 4.**

| Problem | Entries | Correction |
|---|---|---|
| Record not locatable | [23] PACE, [30] abstention audit, [32] ED triage cohort, [33] *J. Clin. Med.* ESI study | Drop (03, §C1) |
| Missing or unverified DOI now found | [5] (index level only), [7], [18], [38], [39] | Added; [5] still needs a publisher check |
| Missing authors now found | [20] (10 authors), [24], [25], [31], [34] | Added |
| Wrong or unconfirmed detail | [2] first-author initials (I. H.); [3] print pages unconfirmed and a published correction exists; [10] vol./issue and PMID unconfirmed; [12] proceedings DOI unconfirmed; [7] incomplete title | Fixed or flagged |
| Still unresolved | [35] journal name; [9] volume and article number; [26] article number seen only on a dataset card | Flagged UNVERIFIED |

Retraction status was checked only for [3] and [28]; for all other sources it is **not checked** because Crossref and Scholar Sidekick were unavailable.

### 2.4 Peer-review classifications

| Entry | First-pass label | Verified status | Effect |
|---|---|---|---|
| [14] MedHELM | Preprint, "no peer-reviewed version verified" | *Nat. Med.* 32:943–951 (2026) | Cite the journal and **its** numbers (37 evaluations, not 35) |
| [15] MedCalc-Bench | Preprint, "D&B acceptance not verified" | NeurIPS 2024 Datasets & Benchmarks | Relabel; numbers from arXiv v4 |
| [20] MedChain | Preprint, authors and venue unverified | NeurIPS 2025 Datasets & Benchmarks | Relabel; Table 1 numbers are arXiv v2 |
| [29] MedAbstain | Preprint | EACL 2026, pp. 6153–6182 | Relabel (two thematic streams still say "preprint"; the source audit's ACL Anthology record is the stronger evidence) |
| [32], [33] | Peer-reviewed | Records not found | Drop |
| [35] | Peer-reviewed (journal not confirmed) | DOI known, journal unknown | Keep the label "journal UNVERIFIED" |
| [19], [21] | NeurIPS 2025 (track unstated) | NeurIPS 2025 Datasets & Benchmarks (venue line on arXiv PDFs) | Minor fix |
| [9], [10] | Preprint / journal | Journal versions exist (npj Digit. Med. 2026; NEJM AI 2025) | Cite journals; most numbers are still preprint-only |

### 2.5 Evidence matrix (first pass §4)

- **Retain [I]:** the theme structure, the "Findings (exact)" discipline and the Theme 7 benchmark table were good practice.
- **Problems:**
  - Theme 6 used three unlocatable sources ([30], [32], [33]) as quantitative evidence for abstention and triage.
  - Theme 3 (RAG) had two sources only; Theme 6 had no hybrid entries.
  - Several numbers are wrong or version-mixed (§3 below).
  - The matrix had no Verification Status column; the v2 matrix adds one.

### 2.6 Comparative analysis (first pass §5)

- **Sound [I]:** the refusal to compare numbers across tasks (§5.4) and the critical appraisal of simulation dependence, model obsolescence, preprint weight and version discrepancies.
- **Now incorrect [E]:** "Only [6] and [10] use real or realistically structured EHR data." The second stage found further real-data studies: real ED notes [115]; MIMIC-CDM multi-agent comparison [65] (preprint); a real-world triage cohort [43] (preprint); Saudi CPOE alert logs [123]; a real-world primary-care deployment [156] (preprint).
- **Overstated [I]:** "No study found reports all of the following in one system…" is framed correctly as a synthesis gap, but it rests on a limited search and must stay "not found in the searches performed", never "first".
- **Missing [I]:** an outcome taxonomy separating diagnostic accuracy, decision quality, evidence faithfulness, appropriate abstention, escalation, robustness, calibration and efficiency; and an explicit treatment of how unmatched compute distorts multi-agent claims. Both are now in `06_Comparative_Analysis.md`.

### 2.7 Research gaps G1–G10 (first pass §6)

Full reassessment in `05_Research_Gaps_Reassessment.md`. In brief:

| Gap | First-pass rating | Audit finding |
|---|---|---|
| G1 | Well supported | Holds; strengthened by [115], [119], [40]. Contextual (motivation), not a gap the project fills. |
| G2 | Partly supported | Phenomenon now better supported ([158], [6]); status-level stability under closed option sets remains unmeasured. Narrow. |
| G3 | Well supported | Holds; drop [30]; add [29] (EACL), [31], [40]. |
| G4 | Partly supported | Rested on [32], [33] (unlocatable) and [34] (preprint). Re-based on [115], [116], [119]; key nuance: errors run in **both** directions. |
| G5 | Partly supported | An absence claim from a limited search. Reframe as a methodological requirement. |
| G6 | Well supported (problem) | Holds for the problem; the "34.7% fixed by revision" figure is wrong or unverified. Split into G6a/G6b and add G11. |
| G7 | Well supported that the question is open | Holds and is strengthened by peer-reviewed equal-response studies ([88], [162], [163], [169]); drop [23]. |
| G8 | Partly supported | Merge (real-data scarcity is evaluation practice, not model behaviour). |
| G9 | Well supported | Holds; strengthened by [121], [122] (preprint), [155], [119]. Contextual. |
| G10 | Not supported (insufficient search) | Now searched. **Not supported as a novelty claim**: at least ten prior hybrid systems exist. Replace with a narrower positioning gap (G10′). |

### 2.8 Unresolved evidence (first pass §7)

Most items listed there have been resolved or sharpened by the source audit:

- **Resolved:** CRAFT-MD vignette count (2,000) [8]; MedHELM status [14]; MedCalc-Bench venue and counts [15]; HealthBench code licence (MIT) [13]; the Omar correlation (r = −0.40, a **model-level** correlation across 12 LLMs) [27]; MedChain authors and venue [20].
- **Still open:** the published SourceCheckup full text [17]; ECE values in [28] (figure-only); MetaMedQA per-model numbers [26]; the [35] journal; HealthBench **data** licence; per-benchmark MedHELM access in the journal version.
- Of the nine "identified, not verified" leads, only two entered the matrix: Chen *et al.*, *npj Digit. Med.* 8:159 = [52], and Almanac = [69]. Not verified in either pass: Bedi *et al.*, "Fidelity of medical reasoning…" (*JAMA Netw. Open* 2025 — a different paper from the Bedi *JAMA* systematic review [40]); Gaube *et al.* 2021; Everett *et al.* 2026; Gu *et al.* 2026; DECIDE-AI; arXiv 2507.10911; arXiv 2607.18086. They remain leads only.

### 2.9 Proposed Chapter 2 outline (first pass §8)

- **Retain:** the four official headings are preserved exactly.
- **Revise:**
  - 2.1 had eight subsections, one of them empty ("to be written after the §7 search"). Hybrid designs now have enough evidence for a subsection.
  - 2.3 mapped G1–G10 without merging, so the gap list would have read as ten parallel claims of equal weight.
  - 2.4.4 assumed MIMIC-IV-Ext-CDM with local models. Chapter 1 (§1.5.4) now makes a team-constructed vignette set the proposed primary test set and puts credentialed databases out of scope unless access is obtained, so the outline must follow Chapter 1.
- The revised outline is in `08_Final_Chapter2_Outline.md`.

## 3. Numerical claims that must be corrected

| ID | First-pass statement | Verified position | Basis |
|---|---|---|---|
| [17] | "30.6% of GPT-4 (RAG) statements unsupported" attached to the *Nat. Commun.* reference | 30.6% (support 0.694) is **arXiv v1 only** (GPT-4 RAG, 5 models, 1,200 questions). The journal abstract reports ~30% for **GPT-4o with Web Search** and 50–90% of responses not fully supported across 7 LLMs and 800 questions. Different model, different design. | Source audit; RAG stream version table |
| [17] | Verifier agreement 88.0% (preprint) and 88.7% (published, per a secondary source) | 88.0% vs 85.2% (284 pairs) is preprint-only. 88.7% is UNVERIFIED (V2 reports it from the published version but gives no location; the structured audit could not read the published text). | Source audit; V2 |
| [17] | "An automated revision step removed only 34.7%" (Key Findings) and "34.7% fixed by revision" (G6) | The first pass contradicts itself. V2 says SourceCleanup **removed** 34.7% (52/150) and that 85.7% (84/98) of **modified** statements were then judged supported. The structured audit found the figure in neither the preprint nor any readable published text. **UNVERIFIED either way; do not cite.** The robust lesson is methodological: removed and repaired statements must be counted separately. | Source audit; V2 |
| [24] | "Single agent 66.7% using 619 tokens vs debate 60.7% using 17,401 tokens" | 66.7% is **isolated self-correction** at **6,170** tokens; the zero-shot single agent scored 57.3% (arXiv v1, Tables 1 and 4). | Source audit |
| [18] | "Headline differs by version: 4.2% vs 11.8%" | Both figures appear in the same abstract. 4.2% = largest gain over the previous best baseline; 11.8% = relative gain (71.8% → 80.3%) inside MDAgents' own ablation from moderator review plus MedRAG. | Source audit |
| [12] | "Prompting LLMs to ask questions caused an 11.3% accuracy drop" | 11.3% is a **relative** drop from the non-interactive Initial setting to BASIC, **averaged** across models; for GPT-4 on iMedQA, BASIC (55.4) is above Initial (54.5). +22.3% is relative to BASIC; +12.1% relative to Initial. | Source audit (arXiv v3 camera-ready) |
| [1] | "68% of the systems tested across 70 RCTs"; "48 of 71 systems (95% CI 56–78%)" | Abstract: 70 studies; improvement in 68% of **trials**; 30/32 (94%) with all four features. 48/71 and the CI are not in the abstract and are UNVERIFIED. | Source audit |
| [6] | "Hallucinated tools up to once every 2 patients" | Results text: "every two to five patients"; "up to once every two patients" is the Extended Data Fig. 6 caption. Quote the location used. | Source audit |
| [21] | "150 traces; 7 frameworks" | Taxonomy from 150 traces across **5** frameworks; the 7-framework dataset has 1,600+ traces; failure-mode percentages are over 1,642 traces. | Source audit |
| [19] | "Same base LLM for both arms" | Same backbone only for lay summaries and workflow automation; not for EHR prediction; compute not matched. | Source audit |
| [11] | "The LLM alone outperformed both physician groups" | Quantified only against the conventional-resources group (+16 pp, 95% CI 2–30, P = .03). | Source audit |
| [14] | "35 benchmarks (17 existing, 18 new)" | Journal: 37 evaluations; arXiv v2: 35 = 17 existing + 5 reformulated + 13 new. | Source audit |
| [36] | "No individual notes in publications" | Not in the 2025 PhysioNet post; source it from the DUA or drop it. | Source audit |
| [26] | GPT-4o ≈ 73% (recalled) | Unconfirmed; do not cite. | Source audit |
| [28] | Exact AUC and ECE "not extracted" | AUC ranges verified in the journal abstract; per-model AUCs preprint-only; **ECE appears only in a figure** and cannot be quoted. | Source audit |
| [30], [32], [33] | Median abstention 8.3% vs 4.2%; undertriage 6.23–36.39%; κ ≈ 0.467 | Sources not located; all numbers unusable. | Source audit |

## 4. Six-way classification (protocol §4)

### 4.1 Reliable and should be retained

- **Core empirical anchors [E]:** [6] (real-data workflow evaluation), [8] (CRAFT-MD, now with verified counts), [11] (RCT), [12] (with corrected wording), [27], [28] (abstract-level ranges), [3] (external validation), [21] (with corrected counts), [16] (metadata; numbers to be re-read), [38] (MedQA).
- **Fair-comparison evidence:** [19] (peer-reviewed medical benchmark), [22] (preprint, cited as emerging).
- **Governance [G]:** [36], [37] (PhysioNet), cited as guidance.
- **Analytical stances [I]:** the integrity note in first-pass §6 (safety mechanisms may help regardless of agent count), the "null result is informative" framing and the warning against cross-task comparisons.

### 4.2 Partially supported; needs more evidence

- G2: the phenomenon is supported; status-level stability is unmeasured.
- G4: re-based on new sources; directionality nuance needed.
- G6b: verifier accuracy on clinical guideline claims rests on small validations ([17] preprint, [82] preprint).
- [9], [10]: journal versions exist, but most numbers are preprint-only.
- [26]: abstract only.
- [1], [2], [4]: abstract level; [5]: nothing read.

### 4.3 Unverified; must not be used as fact yet

- [23], [30], [32], [33] in full.
- [17]: 34.7%, 85.7%, 88.7%, 87.0%.
- [28]: ECE values. [26]: GPT-4o 73%. [1]: 48/71 and CI. [2]: 27% and 2.3/2.5/6%.
- [9]: MIMIC-IV n = 200. [11]: "6 cases".
- [35]: journal name. [10]: volume and issue.
- Secondary-only second-stage items: [73], [117], [159], [143]–[146].
- All V2-only leads (03, §D).

### 4.4 Incorrectly classified or potentially misleading

- Peer-review labels for [14], [15], [20], [29] (too low) and [32], [33] (too high); see §2.4.
- The [17] numbers attached to the wrong version; the [24] misattribution; the [18] "version" explanation; the [12] "11.3% drop" without its baseline.
- **Sample consistency [28] presented as "directly relevant to the robustness design (RQ3)".** Sample consistency is an *uncertainty* proxy (P2/RQ1). Its relevance to RQ3 is indirect at best, and Chapter 1 (§1.5.5) states that calibration is not evaluated because the framework returns categorical statuses. **[I]**
- **"Compute-matched studies, all non-peer-reviewed 2026 preprints".** This understates the evidence. Peer-reviewed equal-response comparisons exist: [88] (ICLR 2024), [169] (NeurIPS 2025), [163] (ICML 2024), [162] (ACL 2024). **[E]**
- **First-pass §6's integrity note**, "deterministic guards, explicit statuses and verification improve safety metrics whether or not multiple agents are used", reads as a finding but is a hypothesis. **[I]**

### 4.5 Missing from the literature coverage (now added in the second stage)

| Missing area | Now covered by | Strength of new coverage |
|---|---|---|
| Hybrid deterministic–LLM / neuro-symbolic CDS | [96]–[114], [61], [66], [95] | Many sources, mostly 2025–2026 preprints |
| Claim verification and attribution methods | [44], [80]–[87], [93], [94] | Peer-reviewed, mostly general-domain |
| Self-correction and verify-and-revise | [88]–[90] | Peer-reviewed, general-domain |
| Classical CDSS meta-analyses | [147], [148], [149] | Peer-reviewed |
| Human–AI trials beyond [11] | [121], [155], [119], [122] (preprint), [116] | Mixed, mostly peer-reviewed |
| Peer-reviewed escalation and triage evidence | [115], [116], [119]; preprints [43], [118], [120]; secondary [117] | Moderate |
| Robustness and perturbation | [158], [46] (preprint), [160] (preprint), [161] | Moderate |
| Fair agent-evaluation methodology | [175], [176], [168], [173] (preprint) | Peer-reviewed core |
| Multi-agent failure modes in medicine | [62], [65] (preprints), [180] (workshop) | Weak to moderate |
| Benchmark governance and licences | [40], [41], [42] (preprint), [45], [47]–[49] | Moderate |
| Institutional guidance | [138]–[142] official; [143]–[146] secondary | Official for SFDA, FDA, WHO, NIST; secondary for SDAIA and Kuwait |
| Saudi/GCC empirical context | [123]–[137] | Mostly surveys, small single-model studies and Arabic MCQ benchmarks |

Still missing after the second stage: a systematic search of Scopus, WoS, IEEE, ACM and SDL; decision-analytic (weighted multi-criteria) ranking with LLMs in clinical CDS; constrained decoding to closed option sets in medicine; a verified study of deterministic red-flag escalation versus LLM-only escalation.

### 4.6 Claims to narrow, revise or remove

| First-pass claim | Action | Replacement wording (for the eventual chapter) |
|---|---|---|
| G10 as an under-evaluated design space | **Remove as novelty; replace with G10′** | "Deterministic execution of computable clinical logic combined with LLM extraction is established; its effect on safety-oriented, multi-status outputs under matched baselines has not been evaluated in the studies found." |
| "Compute-matched studies… find single agents match or beat multi-agent systems" | Revise | "Equal-response and equal-budget comparisons, several of them peer-reviewed and all outside medicine, find that most reported multi-agent gains disappear against sampling-and-voting baselines; medical comparisons are not compute-matched." |
| "A verifier with one bounded revision should be expected to reduce unsupported claims, not eliminate them" | Narrow | Keep the direction; remove the 34.7% figure; add that no medical study has measured before/after unsupported-claim rates for a verify-and-revise loop. |
| "No benchmark labels all five statuses" | Keep as a stated limitation of the searches | "None of the benchmarks examined labels all five statuses." |
| MIMIC-IV-Ext-CDM as the place to build status labels | Revise to follow Chapter 1 | Constructed, guideline-anchored vignettes as the primary set; MIMIC only if access is obtained and local models are used ([36]). |
| "Physicians given GPT-4 did not improve… even though the LLM alone outperformed them" | Narrow | "…the LLM alone scored 16 points higher than the conventional-resources group (exploratory)." |
| G4's numeric undertriage range | Remove | Use [115], [116], [119] and label [43], [118] as preprints. |

## 5. Reconciliation of the V2 run with the structured notes

Where V2 and the structured notes disagree, the version with the stronger verification is preferred: a publisher or official page over a secondary source; a full-text read over an abstract or an undocumented claim. V2 records no page or table locations, so a V2 figure cannot be preferred over a figure whose location the structured audit recorded.

| Item | V2 says | Structured notes say | Preferred position |
|---|---|---|---|
| [17] SourceCleanup | Removed 34.7% (52/150); 85.7% (84/98) of modified statements now supported | Not in preprint v1; published text not read; UNVERIFIED | **UNVERIFIED.** V2's removed/repaired distinction is plausible and methodologically important, but has no recorded location. Read the published Results. |
| [17] Verifier agreement | Published version 88.7% (GPT-4o verifier, 3-doctor consensus); 88.0%/85.2% is the preprint | 88.0%/85.2% verified in preprint v1; 88.7% UNVERIFIED | Agree that 88.0% is preprint-only; **88.7% stays UNVERIFIED**. |
| [17] 95.8% | 105/110, attributed to the published version | 95.8% on 110 pairs, verified in preprint v1 | Verified for the **preprint**; publication status of the figure unconfirmed. |
| [17] 87.0% (Claude Sonnet 3.5) | Secondary only | Not recorded | UNVERIFIED; do not cite. |
| [17] ~30% vs 30.6% | ~30% in the published abstract; 30.6% not confirmed there | Same | Agree: ~30% is GPT-4o Web Search (journal); 30.6% is GPT-4 RAG (preprint). |
| [28] ECE | In Fig. 6; UNVERIFIED | Only in Fig. 9 of medRxiv v2; UNVERIFIED | Agree that ECE cannot be quoted; the figure number differs by version. |
| [28] Metadata | Full author list; PMC11648734; 723 questions; 24,941 graded responses | Abbreviated authors; not recorded | V2 lead; add after a publisher/PMC check. |
| [5] Lyell & Coiera | PMID 27516495; 40 of 890 papers; 6 in health care | Index-level metadata only; no content read | V2 lead; read before citing. |
| [9] AgentClinic | *npj Digit. Med.* 9:499 (27 Apr 2026); 24 vs 23 biases differ between versions | Volume and article number UNVERIFIED; 24 vs 23 is an inconsistency **inside** the preprint | V2 lead for volume and article; the 24/23 explanation is unresolved. |
| [15] MedCalc-Bench | 1,047 test; GitHub README 10,543 train / 1,100 test; supplement 10,053 train; licence internally inconsistent; audit preprint 2603.02222 reports label problems | 1,047 test, 10,053 train (arXiv v4); licence tension noted | Cite the paper's counts with "(arXiv v4)"; note the README discrepancy; label audit is a V2 lead (G12). |
| [14] MedHELM | Published 20 Jan 2026; 121 tasks, 5 categories, 22 subcategories | Same counts; 37 evaluations; vol./pages from Stanford GSB | Agree. |
| [13] HealthBench | MIT covers the simple-evals code; data coverage UNVERIFIED; m42 reimplementation CC BY-NC 4.0 | MIT via simple-evals; data location not confirmed | Agree: **code** MIT; **data** licence UNVERIFIED. |
| [27] Omar | r = −0.40 model-level; GPT-4o 74%/63%; Qwen2-7B 46%/76% | r = −0.40 model-level verified in full text; the per-model figures not recorded | Correlation agreed; per-model figures are V2-only. |
| [104] Prenosil | Seen via a secondary review; "reportedly a privacy task; relevance doubtful" | Full text read (PMC): GPT-4 extraction checked by a Prolog rule system on 206 PSMA PET/CT reports | **Prefer the structured full-text reading**: relevant hybrid prior art. |
| [99] arXiv 2610.15912 | Hybrid prior art; "deterministic execution only as good as LLM-extracted inputs" | MedDEx, read in part to full | Consistent. |
| [81] MedScore | arXiv 2505.18452 | Findings of ACL 2026 (ACL Anthology record) | Prefer the published record. |
| [138] SFDA MDS-G010 | v1.0, 29 Nov 2022; PMC11250741 calls binding nature "unresolved" | v1.0 confirmed on official EN and AR pages | Agree on version; the commentary is a V2 lead. |
| [145] SDAIA NAIRMF | Per an official SPA release, 14 Jul 2026; PDF not opened | Dates conflict: draft 2025 (ITA), "published April 2026" (Gowling), 14 Jul 2026 (Arab News/SPA, Digital Policy Alert) | The 14 Jul 2026 launch has the strongest support (official news, if V2 opened it); the April 2026 date stays unexplained. |
| [139] FDA CDS | Final 6 Jan 2026, reissued with correction 29 Jan 2026 | 29 Jan 2026 supersedes 6 Jan 2026 | Agree. |
| Gap ratings | G1, G3, G9 strongly; G2 moderately; G4 partially; G5 insufficiently investigated; G6 split; G7 open; G8 merge into G1/G4; G10 not supported; G11 insufficiently investigated; G12 moderately | (see 05) | Largely agreed. **Two differences:** G4 is rated higher here because three peer-reviewed studies replace the dropped ones; G8 is merged into the evaluation-practice gap (G5/G8), because its evidence ([40], [67], [68]) concerns evaluation practice rather than model behaviour. |
| RQ proposals | κ for labels; under- and over-escalation separately; precision/recall/κ for the verifier; removed vs repaired; retrieval hit rate separate from support; pre-specified perturbations and flip rate; deterministic-only and LLM-only baselines; fixed token budget | Same direction (safety stream: rules-only baseline; independent labels) | Agreed and adopted in 07. |

## 6. Disagreements inside the structured notes

| Topic | Disagreement | Resolution |
|---|---|---|
| Deterministic orchestration in clinical MAS | The clinical-MAS stream concludes that "a deterministic state-machine orchestrator with a deterministic decision core is not represented". The safety-hybrid stream documents Polaris [111] (deterministic, imperative control flow) and EndoGov [106] (deterministic hard-path rules and validator over multi-agent LLMs). | The clinical-MAS stream did not search hybrid systems. Its statement is a **search artefact** — a textbook case of why "not found" is not "does not exist". Prefer the safety-hybrid reading. |
| [29] MedAbstain status | Safety and benchmark streams: preprint, EACL unconfirmed | Source audit: EACL 2026 record verified | Peer-reviewed; numbers still from arXiv v2. |
| [12] MediQ venue | Benchmark stream: unconfirmed | Safety stream and audit: NeurIPS 2024 confirmed | Peer-reviewed. |
| [25] equal-inference-cost preprint | Single-vs-multi stream: record not located | Source audit: located and read in part | Keep as a preprint. |
| [62] MedAgentAudit | Clinical-MAS: 14,400 audited cases, 98.42% repeated initial views, authority bias 35.30% → 68.75%; first author Zhu | Single-vs-multi: 3,600 logs, κ = 0.82, flawed consensus 19.7%; first author Gu | Probably different arXiv versions. **Unresolved** — cite neither set of numbers until the version is fixed. |
| [55] MedAgentsBench first author | Shao (clinical-MAS) | Tang (single-vs-multi) | Unresolved; check the arXiv abstract page. |
| [65] Optimization Paradox | "Multi-agent systems generally did better" | No significant diagnostic-accuracy advantage (52.9% win rate); multi-agent wins on information gathering and interpretation | Both true for different outcomes. Keep the distinction: **process metrics vs final decision**. |
| [1] Kawamoto "94%" | Single-LLM stream: NOT verified (PSNet summary only) | Source audit: 30/32 (94%) in the abstract (Duke record) | Prefer the audit (abstract read). |
| [143] SDAIA AI Ethics Principles | Matrix: SECONDARY only, "version 2.0, Sept 2023" | Chapter 1 ref. [22]: Arabic first edition read in full via a mirror copy (p. 20) | Edition and verification conflict; a team decision (09). |

## 7. Consistency of the evidence with the approved project documents

These are items where the literature should change how Chapter 1 statements are carried into Chapter 2; they are not edits to Chapter 1.

1. **MediQ [12] in Chapter 1 P2:** "abstain when unsure improved diagnostic accuracy by 22.3%". Chapter 2 should name the comparator (BASIC interactive setup) and say that self-consistency alone degraded performance unless paired with rationale generation (safety stream, KQ1).
2. **SourceCheckup [17] in Chapter 1 P3:** correctly uses the journal figures (50–90%; ~30% for GPT-4o with web search). Chapter 2 must not add the preprint figures to the same citation.
3. **Ke et al. [51] in Chapter 1 §1.1.4:** Chapter 1 says the correct diagnosis was "among its top two candidates in up to 76% of its 80 runs"; the clinical-MAS notes describe 61/80 (76%) as "final accuracy" for framework 4-C. Check the wording against the JMIR full text before reuse.
4. **SDAIA [22] in Chapter 1** versus [143] in the matrix (see §6).
5. **Baselines (SO4):** Chapter 1 lists four baselines, none of them rules-only. The hybrid literature ([106] rules-only 0.800 vs GPT-4o 0.460; [99] executor 79.9% vs best prompting 59.5%) makes a rules-only baseline necessary (see 07).
6. **Test set (§1.5.4):** Chapter 1's plan to report rule-decided outcomes separately and to write labels independently of the pack rules is directly supported by the circularity problems documented in [106], [108], [110], [104] **[M]**.

## 8. Implications for the rest of this folder

- `03_Verified_Source_Inventory.md` applies §2.3–§2.4 and §3 entry by entry.
- `05_Research_Gaps_Reassessment.md` applies §2.7 and the reconciliations in §5–§6.
- `06_Comparative_Analysis.md` implements the outcome taxonomy and the fair-comparison requirements missing from the first pass.
- `07_Gap_Project_Mapping.md` turns §7 into RQ and objective recommendations.
- `09_Unresolved_Issues_and_Team_Decisions.md` lists everything this audit could not settle.
