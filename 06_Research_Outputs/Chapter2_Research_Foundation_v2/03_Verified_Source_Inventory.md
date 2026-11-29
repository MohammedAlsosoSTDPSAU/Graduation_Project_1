# 03 Verified Source Inventory

**Chapter 2 research foundation, version 2 — "An Agentic Framework for Clinical Decision Support in Healthcare".**
Prepared 27 November 2026. This is a research-foundation document, not a Chapter 2 draft.

## How to read this inventory

- **IDs** are the stable IDs of `04_Evidence_Matrix.xlsx`. [1]–[39] are the first-pass sources with their original IDs; [40]–[180] are sources added by the seven second-stage thematic streams. Use these IDs everywhere.
- **Reference.** IEEE style, built only from fields recorded as verified in the source audit (`source_audit.jsonl`) or the thematic study records (`*_studies.jsonl`). Author names were converted mechanically from the recorded form to IEEE initials; nothing was reconstructed from memory. Where a field was not verified it is omitted or marked **[UNVERIFIED]**. Where the record abbreviated the author list, the entry ends in *et al.* and says so.
- **Peer-review status.** Preprints are labelled **"Preprint — NOT peer-reviewed"**. A source is labelled peer-reviewed only when a publisher, proceedings or index record was seen; "index-level" means the venue was seen in an index or listing, not on the publisher page.
- **Verification.** For [1]–[39], the source-audit verdict (VERIFIED / PARTIALLY VERIFIED / CORRECTED / UNVERIFIED). For [40]+, the extraction level recorded by the thematic researcher (FULL / PARTIAL / ABSTRACT / SECONDARY) and the route used to check metadata.
- **Full text inspected.** Whether the full text was actually read. "No" means the abstract or a record only; never read a "No" entry as full-text verified.
- **Numbers from.** The version (journal or preprint) that any number attributed to this source comes from. Quote a number only with the version it was verified in.
- **UNVERIFIED fields.** Fields or claims that must not be used as fact until checked.
- **Access limits that apply to every entry.** Crossref, OpenAlex and Semantic Scholar APIs, Scholar Sidekick and most PubMed/PMC pages were unreachable; retraction status was checked only for [3] (correction, numbers unaffected) and [28] (no notice). For every other entry, **retraction status is not checked**.


## Summary counts

| Group | Count |
|---|---|
| [1]–[39] CORRECTED | 9 |
| [1]–[39] PARTIALLY VERIFIED | 15 |
| [1]–[39] UNVERIFIED | 4 |
| [1]–[39] VERIFIED | 11 |
| [40]+ ABSTRACT | 50 |
| [40]+ FULL | 31 |
| [40]+ PARTIAL | 53 |
| [40]+ SECONDARY | 7 |

Peer-review status of [40]–[180] (after the label corrections in this file): Institutional guidance 9; Peer-review status UNVERIFIED / other 4; Peer-reviewed conference or workshop 34; Peer-reviewed journal 50; Preprint (not peer-reviewed) 44.

Two pairs of rows in the matrix are duplicates ([40] = [157]; [50] = [175]); see §C. After retiring the duplicates and the four unlocatable first-pass sources, the usable inventory is **174 IDs**.

## A. First-pass sources [1]–[39] (audited line by line)

**[1]** K. Kawamoto, C. A. Houlihan, E. A. Balas, and D. F. Lobach, "Improving clinical practice using clinical decision support systems: a systematic review of trials to identify features critical to success," BMJ, vol. 330, no. 7494, p. 765, 2005, doi: 10.1136/bmj.38398.500764.8F.
- Type / peer review: Peer-reviewed journal (systematic review)
- Verification: **PARTIALLY VERIFIED**; metadata via Duke Scholars repository record (metadata + abstract); PubMed/PMC pages blocked by reCAPTCHA
- Full text inspected: Abstract (Duke repository record)
- Numbers from: Journal abstract
- UNVERIFIED fields: 48/71 systems count; 95% CI 56–78%; odds ratios (full text not read); retraction status not checked

**[2]** I. H. van der Sijs, J. Aarts, A. Vulto, and M. Berg, "Overriding of drug safety alerts in computerized physician order entry," J. Am. Med. Inform. Assoc., vol. 13, no. 2, pp. 138-147, 2006, doi: 10.1197/jamia.M1809.
- Type / peer review: Peer-reviewed journal (review)
- Verification: **PARTIALLY VERIFIED**; metadata via Erasmus University repository (repub.eur.nl/pub/60465); PMC/PubMed blocked
- Full text inspected: Abstract (Erasmus repository record)
- Numbers from: Journal abstract
- UNVERIFIED fields: 27% overdose-alert override figure; 2.3/2.5/6% adverse-event figures; retraction status not checked

**[3]** A. Wong et al., "External validation of a widely implemented proprietary sepsis prediction model in hospitalized patients," JAMA Intern. Med., vol. 181, no. 8, 2021, doi: 10.1001/jamainternmed.2021.2626.
- Type / peer review: Peer-reviewed journal (retrospective cohort)
- Verification: **PARTIALLY VERIFIED**; metadata via PMC full text (PMC8218233); correction notice PMC8329740
- Full text inspected: Yes (PMC full text)
- Numbers from: Journal (PMC)
- UNVERIFIED fields: Print page range (PMC shows online pagination 1–6); cite the published correction (181(8):1144)

**[4]** K. Goddard, A. Roudsari, and J. C. Wyatt, "Automation bias: a systematic review of frequency, effect mediators, and mitigators," J. Am. Med. Inform. Assoc., vol. 19, no. 1, pp. 121-127, 2012, doi: 10.1136/amiajnl-2011-000089.
- Type / peer review: Peer-reviewed journal (systematic review)
- Verification: **PARTIALLY VERIFIED**; metadata via FH Zwickau library catalogue record keyed on the DOI (vol/issue/pages); WUSTL journal-club record (authors, PMID); PMC/OUP/dblp blocked or errored
- Full text inspected: No (catalogue records only)
- Numbers from: None attributed
- UNVERIFIED fields: Content claims not read in the audit (mediators/mitigators verified only at abstract level in the single-LLM stream); retraction status not checked

**[5]** D. Lyell and E. Coiera, "Automation bias and verification complexity: a systematic review," J. Am. Med. Inform. Assoc., vol. 24, no. 2, pp. 423-431, 2017, doi: 10.1093/jamia/ocw105.
- Type / peer review: Peer-reviewed journal (systematic review)
- Verification: **PARTIALLY VERIFIED**; metadata via researchr.org BibTeX record (index level only); PMC candidate PMC5356416 blocked by reCAPTCHA
- Full text inspected: No
- Numbers from: None — no content read
- UNVERIFIED fields: DOI and volume/pages are index-level only (researchr BibTeX); all content claims; V2 lead (PMID 27516495; 40 of 890 papers; 6 in health care) not confirmed by the structured audit

**[6]** P. Hager et al., "Evaluation and mitigation of the limitations of large language models in clinical decision-making," Nat. Med., vol. 30, no. 9, pp. 2613-2622, 2024, doi: 10.1038/s41591-024-03097-1.
- Type / peer review: Peer-reviewed journal
- Verification: **VERIFIED**; metadata via Springer publisher full text (link.springer.com); TUM research portal (author list, issue)
- Full text inspected: Yes (journal full text / accepted manuscript)
- Numbers from: Journal
- UNVERIFIED fields: PMID taken from first pass (not re-checked); per-pathology physician-vs-LLM values (Fig. 2) not extracted

**[7]** P. Hager, F. Jungmann, and D. Rueckert, "MIMIC-IV-Ext Clinical Decision Making: A MIMIC-IV derived dataset for evaluation of large language models on the task of clinical decision making for abdominal pathologies (version 1.1)," PhysioNet, 2024, doi: 10.13026/ztyg-ah64.
- Type / peer review: Dataset (PhysioNet; credentialed access)
- Verification: **CORRECTED**; metadata via PhysioNet project page
- Full text inspected: Yes (project page)
- Numbers from: PhysioNet project page v1.1
- UNVERIFIED fields: Full DUA 1.5.0 text not read

**[8]** S. Johri et al., "An evaluation framework for clinical use of large language models in patient interaction tasks," Nat. Med., vol. 31, no. 1, pp. 77-86, 2025, doi: 10.1038/s41591-024-03328-5.
- Type / peer review: Peer-reviewed journal
- Verification: **VERIFIED**; metadata via Harvard DBMI publication record (vol/issue/pages/PMID); copy of published article PDF (gwern.net) read in part; Nature Index page errored
- Full text inspected: Partial (published PDF)
- Numbers from: Journal
- UNVERIFIED fields: CRAFT-MD vignette release licence not checked

**[9]** S. Schmidgall, R. Ziaei, C. Harris, J. W. Kim, E. P. Reis, J. Jopling, and M. Moor, "AgentClinic: a multimodal benchmark for tool-using clinical AI agents," npj Digit. Med., 2026, doi: 10.1038/s41746-026-02674-7.
- Type / peer review: Peer-reviewed journal (npj Digit. Med. 2026); earlier arXiv preprint 2405.07960
- Verification: **PARTIALLY VERIFIED**; metadata via Authors' project page agentclinic.github.io (npj BibTeX + abstract); arXiv HTML v5 (first 100k of 140k chars)
- Full text inspected: Partial (arXiv v5 HTML; journal abstract on authors' page)
- Numbers from: Mixed: abstract-level claims from journal; bias-perturbation figures (4%/1.5%), n = 215 and "weakly predictive" from arXiv v5 PREPRINT only
- UNVERIFIED fields: Journal volume and article number (V2 lead "9:499, 27 Apr 2026" not confirmed by structured audit); MIMIC-IV n = 200; whether preprint bias figures survive in the journal version

**[10]** Y. Jiang, K. C. Black, G. Geng, D. Park, J. Zou, A. Y. Ng, and J. H. Chen, "MedAgentBench: a virtual EHR environment to benchmark medical LLM agents," NEJM AI, 2025, doi: 10.1056/AIdbp2500144.
- Type / peer review: Peer-reviewed journal (NEJM AI) per Stanford HAI; earlier arXiv preprint 2501.14654
- Verification: **PARTIALLY VERIFIED**; metadata via Stanford HAI news (journal + DOI); ctisus journal-club record (published title, authors); arXiv HTML v2 (numbers); Stanford ML group project page
- Full text inspected: Partial (arXiv v2 HTML)
- Numbers from: arXiv v2 PREPRINT only (all numbers)
- UNVERIFIED fields: Volume/issue (first-pass "vol. 2, no. 9") and PMID 42932685; NEJM AI page not opened

**[11]** E. Goh et al., "Large language model influence on diagnostic reasoning: a randomized clinical trial," JAMA Netw. Open, vol. 7, no. 10, Art. no. e2440969, 2024, doi: 10.1001/jamanetworkopen.2024.40969.
- Type / peer review: Peer-reviewed journal (RCT, NCT06157944)
- Verification: **VERIFIED**; metadata via University of Minnesota Experts repository record (metadata + abstract); PMC blocked
- Full text inspected: No (abstract/record only)
- Numbers from: Journal abstract
- UNVERIFIED fields: "6 cases" not in fetched abstract

**[12]** S. S. Li, V. Balachandran, S. Feng, J. S. Ilgen, E. Pierson, P. W. Koh, and Y. Tsvetkov, "MediQ: question-asking LLMs and a benchmark for reliable interactive clinical reasoning," in Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), vol. 37, 2024.
- Type / peer review: Peer-reviewed conference (NeurIPS 2024)
- Verification: **PARTIALLY VERIFIED**; metadata via arXiv PDF v3 (NeurIPS 2024 camera-ready); NeurIPS virtual poster page; NSF PAR record
- Full text inspected: Yes (arXiv v3 = NeurIPS camera-ready)
- Numbers from: arXiv v3 camera-ready
- UNVERIFIED fields: Proceedings DOI 10.52202/079017-0908 and pages

**[13]** R. K. Arora et al., "HealthBench: evaluating large language models towards improved human health," arXiv:2505.08775, 2025.
- Type / peer review: Preprint / industry technical report — NOT peer-reviewed
- Verification: **VERIFIED**; metadata via arXiv HTML v1 (first 100k of 218k chars); GitHub openai/simple-evals (licence)
- Full text inspected: Partial (arXiv v1 HTML)
- Numbers from: arXiv v1 PREPRINT
- UNVERIFIED fields: Licence of the data itself (code/reference implementation is MIT via openai/simple-evals; V2 also flags data coverage as UNVERIFIED); data download location

**[14]** S. Bedi et al., "Holistic evaluation of large language models for medical tasks with MedHELM," Nat. Med., vol. 32, pp. 943-951, 2026, doi: 10.1038/s41591-025-04151-2.
- Type / peer review: Peer-reviewed journal (Nat. Med. 2026); earlier arXiv preprint 2505.23802
- Verification: **CORRECTED**; metadata via Stanford Health Care publication record (authors, DOI, PMID, abstract); Stanford GSB record (vol 32, pp 943-951); arXiv HTML v2 (first 100k chars)
- Full text inspected: Partial (journal abstract via Stanford record; arXiv v2 HTML)
- Numbers from: Journal abstract for 37 evaluations, 66% win rate, 15% lower cost; arXiv v2 PREPRINT for access terms (14 public / 7 gated / 14 private)
- UNVERIFIED fields: Issue number; journal-level category scores; per-benchmark access terms in the journal version

**[15]** N. Khandekar et al., "MedCalc-Bench: evaluating large language models for medical calculations," in Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), Datasets and Benchmarks Track, vol. 37, 2024, pp. 84730-84745, doi: 10.52202/079017-2690.
- Type / peer review: Peer-reviewed conference (NeurIPS 2024 Datasets & Benchmarks)
- Verification: **CORRECTED**; metadata via NeurIPS proceedings page; arXiv HTML v4 (full, two passes)
- Full text inspected: Yes (arXiv v4, two passes); proceedings abstract
- Numbers from: arXiv v4 (counts, licence, 50.91%) — proceedings PDF not read
- UNVERIFIED fields: Dataset licence ambiguity (CC BY-SA 4.0 + "non-commercial" wording); train-set count conflict (paper 10,053 vs GitHub README 10,543/1,100 per V2); label-validity audit arXiv 2603.02222 (V2 lead) not read

**[16]** G. Xiong, Q. Jin, Z. Lu, and A. Zhang, "Benchmarking retrieval-augmented generation for medicine," in Findings Assoc. Comput. Linguist.: ACL 2024, Bangkok, Thailand, 2024, pp. 6233-6251, doi: 10.18653/v1/2024.findings-acl.372.
- Type / peer review: Peer-reviewed conference (Findings of ACL 2024)
- Verification: **PARTIALLY VERIFIED**; metadata via ACL Anthology BibTeX
- Full text inspected: No (ACL Anthology record)
- Numbers from: Numbers NOT re-read in the audit; abstract-level in the RAG stream
- UNVERIFIED fields: 7,663 questions / 41 combinations / up to 18% must be re-read before quoting (RAG stream read them at abstract level only)

**[17]** K. Wu et al., "An automated framework for assessing how well LLMs cite relevant medical references," Nat. Commun., vol. 16, Art. no. 3615, 2025, doi: 10.1038/s41467-025-58551-6.
- Type / peer review: Peer-reviewed journal (Nat. Commun. 2025); earlier arXiv preprint 2402.02008 with a different design
- Verification: **PARTIALLY VERIFIED**; metadata via Stanford Law publication record (vol 16, art 3615, date, authors, abstract); IDEAS/RePEc (DOI, abstract); arXiv HTML v1 full text; PMC/nature.com not reachable
- Full text inspected: Partial (published abstract; arXiv v1 full text)
- Numbers from: SPLIT: journal abstract (7 LLMs, 800 questions, ~58,000 pairs, 50–90% of responses not fully supported, ~30% of GPT-4o Web Search statements unsupported); arXiv v1 PREPRINT (0.694, 0.543, 88.0% vs 85.2%, 95.8% on 110 pairs)
- UNVERIFIED fields: Published full text not read: SourceCleanup 34.7% (52/150), V2's 85.7% (84/98) repaired, 88.7% verifier agreement, 87.0% Claude figure — all UNVERIFIED

**[18]** Y. Kim et al., "MDAgents: an adaptive collaboration of LLMs for medical decision-making," in Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), vol. 37, 2024, pp. 79410-79452, doi: 10.52202/079017-2522.
- Type / peer review: Peer-reviewed conference (NeurIPS 2024)
- Verification: **CORRECTED**; metadata via NeurIPS proceedings page (metadata + abstract); arXiv HTML v3 (first 200k of 386k chars)
- Full text inspected: Partial (arXiv v3)
- Numbers from: arXiv v3 and proceedings abstract (4.2%, 11.8%); App. D.4 and §4.4 from arXiv v3
- UNVERIFIED fields: Oral status (search listing only)

**[19]** Y. Zhu et al., "MedAgentBoard: benchmarking multi-agent collaboration with conventional methods for diverse medical tasks," in Proc. 39th Conf. Neural Inf. Process. Syst. (NeurIPS), Datasets and Benchmarks Track, 2025.
- Type / peer review: Peer-reviewed conference (NeurIPS 2025 Datasets & Benchmarks)
- Verification: **PARTIALLY VERIFIED**; metadata via arXiv abs v2 (authors, dates); arXiv PDF v2 (venue line, backbones); NeurIPS 2025 poster page
- Full text inspected: Partial (arXiv v2 PDF)
- Numbers from: Abstract-level claims only; no numbers extracted
- UNVERIFIED fields: Proceedings pages/DOI; per-task numbers

**[20]** J. Liu et al., "MedChain: bridging the gap between LLM agents and clinical practice with interactive sequence," in Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), Datasets and Benchmarks Track, vol. 38, 2025, doi: 10.52202/085713-2498.
- Type / peer review: Peer-reviewed conference (NeurIPS 2025 Datasets & Benchmarks)
- Verification: **CORRECTED**; metadata via NeurIPS proceedings page; arXiv HTML v2 (Table 1)
- Full text inspected: Partial (arXiv v2)
- Numbers from: Table 1 from arXiv v2 PREPRINT (published table not checked); 12,163 cases from proceedings abstract
- UNVERIFIED fields: Pages

**[21]** M. Cemri et al., "Why do multi-agent LLM systems fail?" in Proc. 39th Conf. Neural Inf. Process. Syst. (NeurIPS), Datasets and Benchmarks Track, 2025.
- Type / peer review: Peer-reviewed conference (NeurIPS 2025 Datasets & Benchmarks)
- Verification: **VERIFIED**; metadata via NeurIPS 2025 poster page; arXiv PDF (venue line); arXiv HTML v3 (first 100k chars)
- Full text inspected: Partial (arXiv v3 HTML)
- Numbers from: arXiv v3
- UNVERIFIED fields: Proceedings pages/DOI; failure-mode denominators inconsistent within the paper (1,642 vs 210 traces)

**[22]** D. Tran and D. Kiela, "Single-agent LLMs outperform multi-agent systems on multi-hop reasoning under equal thinking token budgets," arXiv:2604.02460, 2026.
- Type / peer review: Preprint — NOT peer-reviewed
- Verification: **VERIFIED**; metadata via arXiv abs page
- Full text inspected: No (abstract only)
- Numbers from: No numbers (qualitative claims from abstract v2)
- UNVERIFIED fields: Any published version

**[23]** "PACE: More agents, more samples, or more thinking? …", arXiv:2611.17610 (as given in the first pass) — **record not located; recommended for dropping.**
- Type / peer review: UNVERIFIED (record not located)
- Verification: **UNVERIFIED**; metadata via Not found: 4 WebSearch queries (title phrase, arXiv ID, abs URL) returned no matching record
- Full text inspected: No
- Numbers from: None
- UNVERIFIED fields: Title, authors, existence of arXiv 2611.17610 — DROP

**[24]** B. Bertalanič and C. Fortuna, "The cost of consensus: isolated self-correction prevails over unguided homogeneous multi-agent debate," arXiv:2605.00914, 2026.
- Type / peer review: Preprint — NOT peer-reviewed
- Verification: **CORRECTED**; metadata via arXiv HTML (first 100k of 250k chars)
- Full text inspected: Partial (arXiv v1)
- Numbers from: arXiv v1 (Tables 1 and 4)
- UNVERIFIED fields: Any published version (a related CAIS 2026 programme page seen, not opened)

**[25]** D. Dylan, A. Brennan, C. Murphy, N. O'Sullivan, C. Kelly, and S. Walsh, "At equal inference cost, multi-agent structure does not beat a single frozen agent," arXiv:2609.04217, 2026.
- Type / peer review: Preprint — NOT peer-reviewed (TPAMI-style header without acceptance statement)
- Verification: **VERIFIED**; metadata via arXiv PDF
- Full text inspected: Partial (arXiv PDF v1)
- Numbers from: arXiv v1
- UNVERIFIED fields: Venue; author affiliations. Note: the single-vs-multi stream could not locate this record, but the dedicated source audit did

**[26]** M. Griot, C. Hemptinne, J. Vanderdonckt, and D. Yuksel, "Large language models lack essential metacognition for reliable medical reasoning," Nat. Commun., vol. 16, Art. no. 642, 2025, doi: 10.1038/s41467-024-55628-6.
- Type / peer review: Peer-reviewed journal
- Verification: **PARTIALLY VERIFIED**; metadata via UCLouvain DIAL record; DOAJ catalogue record; authors' Hugging Face dataset card (size, licence, citation); Nature Index page errored
- Full text inspected: No (abstract/records only)
- Numbers from: Journal abstract (12 models); dataset card (1,373 items)
- UNVERIFIED fields: Article number 642 (from dataset-card citation only); all per-model numbers (GPT-4o ≈73% must not be cited)

**[27]** M. Omar, R. Agbareia, B. S. Glicksberg, G. N. Nadkarni, and E. Klang, "Benchmarking the confidence of large language models in answering clinical questions: cross-sectional evaluation study," JMIR Med. Inform., vol. 13, Art. no. e66917, 2025, doi: 10.2196/66917.
- Type / peer review: Peer-reviewed journal (cross-sectional evaluation)
- Verification: **VERIFIED**; metadata via JMIR publisher full-text page
- Full text inspected: Yes
- Numbers from: Journal
- UNVERIFIED fields: Which model had the 5.4% gap is inconsistent inside the paper (cite GPT-4o per abstract/table); V2-only figures (GPT-4o 74%/63%; Qwen2-7B 46%/76%) not in the structured audit record

**[28]** T. Savage et al., "Large language model uncertainty proxies: discrimination and calibration for medical diagnosis and treatment," J. Am. Med. Inform. Assoc., vol. 32, no. 1, pp. 139-149, 2025, doi: 10.1093/jamia/ocae254.
- Type / peer review: Peer-reviewed journal; medRxiv preprint precedes it
- Verification: **VERIFIED**; metadata via Crossref record (URL surfaced by WebSearch) with abstract; medRxiv v2 full text for model-level values
- Full text inspected: Partial (Crossref abstract; medRxiv v2 full text)
- Numbers from: Journal abstract for AUC ranges; medRxiv v2 PREPRINT for per-model AUCs
- UNVERIFIED fields: ECE values (figure-only; structured audit says Fig. 9 of medRxiv, V2 says Fig. 6 — version-dependent); PMID not re-checked; full author list (V2 lead) not recorded by the audit

**[29]** S. Machcha, S. Yerra, S. Gupta, A. Sahoo, S. Sultana, H. Yu, and Z. Yao, "Knowing when to abstain: medical LLMs under clinical uncertainty," in Proc. 19th Conf. Eur. Chapter Assoc. Comput. Linguist. (EACL), vol. 1, 2026, pp. 6153-6182, doi: 10.18653/v1/2026.eacl-long.291.
- Type / peer review: Peer-reviewed conference (EACL 2026)
- Verification: **CORRECTED**; metadata via ACL Anthology page
- Full text inspected: No (abstract)
- Numbers from: EACL abstract (qualitative); the 71.43%/13.16% precision/recall in the safety stream come from arXiv v2 PREPRINT
- UNVERIFIED fields: Whether arXiv v2 numbers match the EACL version. Note: two thematic streams still label it a preprint; the source audit verified the ACL Anthology record

**[30]** "Audit of biomedical fine-tuning and abstention", arXiv:2611.08780 (as given in the first pass) — **record not located; recommended for dropping.**
- Type / peer review: UNVERIFIED (record not located)
- Verification: **UNVERIFIED**; metadata via Not found: 3 WebSearch queries (topic, arXiv ID, abs URL)
- Full text inspected: No
- Numbers from: None
- UNVERIFIED fields: Title, authors, existence of arXiv 2611.08780 — DROP

**[31]** A. Cocchieri, L. Ragazzi, G. Tagliavini, and G. Moro, "LLMs (almost) never abstain under medical uncertainty," in Proc. 64th Annu. Meeting Assoc. Comput. Linguist. (ACL), vol. 1, 2026, pp. 29573-29613, doi: 10.18653/v1/2026.acl-long.1365.
- Type / peer review: Peer-reviewed conference (ACL 2026)
- Verification: **CORRECTED**; metadata via ACL Anthology page
- Full text inspected: No (abstract)
- Numbers from: No numbers attributed
- UNVERIFIED fields: None for metadata

**[32]** "Real-world ED triage cohort comparing physicians and LLMs", PMC13795786 (as given in the first pass) — **record not located; recommended for dropping.**
- Type / peer review: UNVERIFIED (record not located)
- Verification: **UNVERIFIED**; metadata via Not found: 4 WebSearch queries (PMC ID, PMC URL, figures, topic); one candidate (Research Square rs-9727564, Benning et al.) checked and EXCLUDED - compares LLMs with nurses, no physician or GPT-4.1 figures
- Full text inspected: No
- Numbers from: None
- UNVERIFIED fields: Journal, title, authors; PMC13795786 not resolvable — DROP

**[33]** "LLM ESI triage agreement study", J. Clin. Med., vol. 15, no. 4, 1512 (as given in the first pass) — **record not located; recommended for dropping.**
- Type / peer review: UNVERIFIED (record not located)
- Verification: **UNVERIFIED**; metadata via Not found: 4 WebSearch queries (MDPI URL, figures, journal + topic)
- Full text inspected: No
- Numbers from: None
- UNVERIFIED fields: Title, authors; J. Clin. Med. 15(4):1512 not found — DROP

**[34]** R. J. Young and A. M. Matthews, "EQUITRIAGE: a fairness audit of gender bias in LLM-based emergency department triage," arXiv:2605.03998.
- Type / peer review: Preprint — NOT peer-reviewed
- Verification: **PARTIALLY VERIFIED**; metadata via arXiv PDF (first 100k of 127k chars)
- Full text inspected: Partial (arXiv PDF)
- Numbers from: arXiv preprint
- UNVERIFIED fields: Submission date/year; small cell counts behind 2.03:1

**[35]** N. Naderi et al., "Across generations, sizes, and types, large language models poorly report self-confidence in gastroenterology clinical reasoning tasks," 2026, doi: 10.1038/s44355-026-00053-3. [journal name UNVERIFIED]
- Type / peer review: Published article per DOI link (journal name UNVERIFIED); numbers from preprints
- Verification: **PARTIALLY VERIFIED**; metadata via arXiv abs page (published DOI); Sciety/Research Square record (48 LLMs, 300 questions); synapsesocial index (date; gave an implausible journal name, rejected)
- Full text inspected: No (abstracts)
- Numbers from: arXiv/Research Square PREPRINT abstracts
- UNVERIFIED fields: Journal name, volume, pages; whether published numbers match preprint abstracts; "ACG 2022" question source

**[36]** PhysioNet, "Use of MIMIC data with large language models and online services," PhysioNet News, Sep. 24, 2025. [Online]. Available: https://physionet.org/news/post/llm-responsible-use/
- Type / peer review: Institutional guidance (PhysioNet news post)
- Verification: **VERIFIED**; metadata via PhysioNet page
- Full text inspected: Yes
- Numbers from: n/a
- UNVERIFIED fields: "No individual notes in publications" is NOT in this post — source from DUA or drop

**[37]** PhysioNet, "Responsible use of MIMIC data with online services like GPT," PhysioNet News, Apr. 18, 2023. [Online]. Available: https://physionet.org/news/post/gpt-responsible-use
- Type / peer review: Institutional guidance (PhysioNet news post; partly superseded by [36])
- Verification: **VERIFIED**; metadata via PhysioNet page
- Full text inspected: Yes
- Numbers from: n/a
- UNVERIFIED fields: Page appears to have been updated since 2023 — cite with access date

**[38]** D. Jin, E. Pan, N. Oufattole, W.-H. Weng, H. Fang, and P. Szolovits, "What disease does this patient have? A large-scale open domain question answering dataset from medical exams," Appl. Sci., vol. 11, no. 14, Art. no. 6421, 2021, doi: 10.3390/app11146421.
- Type / peer review: Peer-reviewed journal
- Verification: **CORRECTED**; metadata via MDPI publisher page
- Full text inspected: No (abstract)
- Numbers from: Journal abstract
- UNVERIFIED fields: Dataset licence (none stated in README; BigBio card "unknown")

**[39]** X. Tang et al., "MedAgents: large language models as collaborators for zero-shot medical reasoning," in Findings Assoc. Comput. Linguist.: ACL 2024, Bangkok, Thailand, 2024, pp. 599-621, doi: 10.18653/v1/2024.findings-acl.33.
- Type / peer review: Peer-reviewed conference (Findings of ACL 2024)
- Verification: **PARTIALLY VERIFIED**; metadata via ACL Anthology BibTeX
- Full text inspected: No in audit; clinical-MAS stream read arXiv v4 partially
- Numbers from: arXiv v4 PREPRINT for numbers used in the clinical-MAS stream
- UNVERIFIED fields: Whether arXiv v4 numbers match the Findings version

## B. Second-stage sources [40]–[180]

**[40]** S. Bedi *et al.*, "Testing and evaluation of health care applications of large language models: a systematic review," *JAMA*, vol. 333, no. 4, p. 319, 2025, doi: 10.1001/jama.2024.21700.
- Type / peer review: Peer-reviewed journal; study type: systematic review
- Verification: **ABSTRACT**; metadata via NSF PAR record + news page (reused 2026-11-23); PMC11480901 blocked by captcha 2026-11-27
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes (JAMA); medRxiv preprint 10.1101/2024.04.15.24305869 exists
- UNVERIFIED fields / flags: full author list not captured in the verified record; duplicate of [157] — retire [157]

**[41]** T. Y. C. Tam *et al.*, "A framework for human evaluation of large language models in healthcare derived from literature review," *npj Digital Medicine*, vol. 7, 2024, doi: 10.1038/s41746-024-01258-7.
- Type / peer review: Peer-reviewed journal; study type: systematic review
- Verification: **ABSTRACT**; metadata via DOAJ record (reused 2026-11-23)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes (npj Digit Med); arXiv 2405.02559
- UNVERIFIED fields / flags: full author list not captured in the verified record; volume/issue/pages

**[42]** D. Wu *et al.*, "First, do NOHARM: a medical safety benchmark and randomized study of physician and AI teaming on clinical consultations," arXiv:2512.01241, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: benchmark
- Verification: **ABSTRACT**; metadata via arXiv abstract page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no journal reference on arXiv page (2026-11-27)
- UNVERIFIED fields / flags: full author list not captured in the verified record; licence of benchmark UNVERIFIED; severity scale not read

**[43]** L. Benning, A. Hirsch, M. Groeschel, T. Roeschl, M. Spott, F. P. Hans, T. Urban, H. J. Busch, A. Meyer, and J. Madrid, "Performance evaluation and benchmarking across 16 large language models on a comprehensive real-world emergency department triage data set," [Preprint; server not identified in record], 2026, doi: 10.64898/2026.05.28.26353935.
- Type / peer review: Preprint — NOT peer-reviewed (posting server not identified in the record); study type: original empirical
- Verification: **ABSTRACT**; metadata via BIFOLD publication record
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no journal stated on BIFOLD record (2026-06-05)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[44]** T. Gao, H. Yen, J. Yu, and D. Chen, "Enabling Large Language Models to Generate Text with Citations," in *Proc. EMNLP 2023*, pp. 6465–6488, 2023, doi: 10.18653/v1/2023.emnlp-main.398.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **PARTIAL**; metadata via ACL Anthology; ar5iv full text (partial)
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes (EMNLP 2023); arXiv 2305.14627
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[45]** Y. Geifman and R. El-Yaniv, "Selective Classification for Deep Neural Networks," in *Proc. NIPS 2017*, 2017.
- Type / peer review: Peer-reviewed conference; study type: original empirical
- Verification: **PARTIAL**; metadata via NeurIPS proceedings PDF header; arXiv abstract
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes (NIPS 2017); arXiv 1705.08500
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[46]** R. O. Ness, K. Matton, H. Helm, S. Zhang, J. Bajwa, C. E. Priebe, and E. Horvitz, "MedFuzz: Exploring the Robustness of Large Language Models in Medical Question Answering," arXiv:2406.06573, 2024.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **ABSTRACT**; metadata via arXiv abstract page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no journal reference on arXiv page
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[47]** A. Pal, L. K. Umapathi, and M. Sankarasubbu, "MedMCQA: A Large-scale Multi-Subject Multi-Choice Dataset for Medical domain Question Answering," in *Proc. CHIL*, PMLR vol. 174, pp. 248–260, 2022.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **ABSTRACT**; metadata via PMLR page; Hugging Face dataset card
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes (PMLR 174); arXiv 2203.14371
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[48]** Q. Jin, B. Dhingra, Z. Liu, W. Cohen, and X. Lu, "PubMedQA: A Dataset for Biomedical Research Question Answering," in *Proc. EMNLP-IJCNLP 2019*, pp. 2567–2577, 2019, doi: 10.18653/v1/D19-1259.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **ABSTRACT**; metadata via ACL Anthology; BigBio HF card for licence
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes (EMNLP-IJCNLP 2019)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[49]** B. Wen, J. Yao, S. Feng, C. Xu, Y. Tsvetkov, B. Howe, and L. L. Wang, "Know Your Limits: A Survey of Abstention in Large Language Models," *TACL*, vol. 13, pp. 529–556, 2025, doi: 10.1162/tacl_a_00754.
- Type / peer review: Peer-reviewed journal; study type: survey
- Verification: **ABSTRACT**; metadata via ACL Anthology (reused 2026-11-23)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes (TACL)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[50]** S. Kapoor, B. Stroebl, Z. S. Siegel, N. Nadgir, and A. Narayanan, "AI Agents That Matter," arXiv:2407.01502, 2024.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **ABSTRACT**; metadata via arXiv abstract (reused 2026-11-23)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: not verified (possibly TMLR)
- UNVERIFIED fields / flags: publication status/venue: not verified (possibly TMLR); duplicate of [175] (arXiv version of the TMLR paper) — retire [50]

**[51]** Y. Ke, R. Yang, S. A. Lie, T. X. Y. Lim, Y. Ning, I. Li, H. R. Abdullah, D. S. W. Ting, and N. Liu, "Mitigating Cognitive Biases in Clinical Decision-Making Through Multi-Agent Conversations Using Large Language Models: Simulation Study," *Journal of Medical Internet Research*, vol. 26, Art. no. e59439, 2024, doi: 10.2196/59439.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via JMIR article page (earlier session, full text)
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes - JMIR 2024 (preprint arXiv 2401.14589)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[52]** X. Chen, H. Yi, M. You, W. Liu, L. Wang, H. Li, X. Zhang, Y. Guo, L. Fan, G. Chen, Q. Lao, W. Fu, K. Li, and J. Li, "Enhancing diagnostic capability with multi-agents conversational large language models," *npj Digital Medicine*, vol. 8, Art. no. 159, 2025, doi: 10.1038/s41746-025-01550-0.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **ABSTRACT**; metadata via OpenAlex (earlier session); dblp and PubMed listing seen in search results; nature.com and PubMed full text not reachable this session
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - npj Digit Med 2025; earlier preprint on Research Square (rs-3757148, 2023) differs in sample and configuration (see li2023mac_preprint)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[53]** J. Li, X. Chen, W. Liu, L. Wang, Y. Guo, M. You *et al.*, "One is Not Enough: Multi-Agent Conversation Framework Enhances Rare Disease Diagnostic Capabilities of Large Language Models," *Research Square* [Preprint], 2023, doi: 10.21203/rs.3.rs-3757148/v1.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **PARTIAL**; metadata via Research Square page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: likely the earlier version of chen2025mac (npj Digit Med 2025), but sample (150 diseases vs 302 cases), agent count (3 doctors + supervisor vs 4 + supervisor) and baselines differ; do not cite these numbers for the npj paper
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[54]** H. Nori, M. Daswani, C. Kelly, S. Lundberg, M. T. Ribeiro, M. Wilson, X. Liu, V. Sounderajah, J. Carlson, M. P. Lungren, B. Gross, P. Hames, M. Suleyman, D. King, and E. Horvitz, "Sequential Diagnosis with Language Models," arXiv:2506.22405, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **ABSTRACT**; metadata via arXiv abstract page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no - arXiv page lists no journal-ref (checked 2026-11-27)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[55]** Y. Shao, X. Tang, J. Sohn, J. Chen, Y. Liao, J. Zhang, J. Xiang, F. Wu, Y. Zhao, C. Wu, W. Shi, A. Cohan, and M. Gerstein, "MedAgentsBench: Benchmarking Thinking Models and Agent Frameworks for Complex Medical Reasoning," arXiv:2503.07459, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: benchmark
- Verification: **ABSTRACT**; metadata via arXiv abstract page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no - no journal-ref on arXiv page (checked 2026-11-27); later venue not searched
- UNVERIFIED fields / flags: v2 PDF carries a different title ("MedicalAgentsBench for Complex Medical Reasoning…"); first author recorded as Shao in the clinical-MAS stream and as Tang in the single-vs-multi stream — resolve

**[56]** Y. Kim, H. Jeong, C. Park, E. Park, H. Zhang, X. Liu, H. Lee, D. McDuff, M. Ghassemi, C. Breazeal, S. Tulebaev, and H. W. Park, "Tiered Agentic Oversight: A Hierarchical Multi-Agent System for Healthcare Safety," arXiv:2506.12482, 2025.
- Type / peer review: Preprint — NOT peer-reviewed (an ICML 2025 virtual page with a variant title seen in search, not opened; possibly workshop); study type: system paper
- Verification: **PARTIAL**; metadata via arXiv v2 HTML (first 100k of 217k chars)
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - ICML 2025 listing seen but not verified
- UNVERIFIED fields / flags: publication status/venue: no - ICML 2025 listing seen but not verified

**[57]** J. Kim, B. Lee, K. A. Sohn, D. Kim, and Y. C. Lee, "Evaluation of Multi-Agent LLMs in Multidisciplinary Team Decision-Making for Challenging Cancer Cases," in *Proc. 10th Machine Learning for Healthcare Conference*, PMLR vol. 298, 2025.
- Type / peer review: Peer-reviewed conference (MLHC 2025, PMLR 298); study type: original empirical
- Verification: **ABSTRACT**; metadata via PMLR page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - PMLR 298 (MLHC 2025)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[58]** T. Ellis-Caleo, T. Keyes, N. Ambers, F. N. Bekheet, [one author missing in record], N. Kotecha, N. H. Shah, and J. Neal, "Development, evaluation, and deployment of a multi-agent system for thoracic tumor board," arXiv preprint [ID and date UNVERIFIED; listed by Microsoft Research].
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **ABSTRACT**; metadata via Microsoft Research publication page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no - venue not confirmed
- UNVERIFIED fields / flags: year; venue: per Microsoft Research listing; ID and date not confirmed; publication status/venue: no - venue not confirmed

**[59]** [Authors UNVERIFIED — not captured], "An agentic system for rare disease diagnosis with traceable reasoning," *Nature*, 2026 (online ahead of print Feb. 18, 2026), doi: 10.1038/s41586-025-10097-9.
- Type / peer review: Peer-reviewed journal; study type: system paper
- Verification: **ABSTRACT**; metadata via PubMed abstract page (PMID 41708847); authors not captured
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - Nature 2026 (arXiv preprint 2506.20430)
- UNVERIFIED fields / flags: full author list not captured in the verified record; authors; volume/issue/pages

**[60]** Z. Wang, Y. Zhu, H. Zhao, X. Zheng, D. Sui, T. Wang, W. Tang, Y. Wang, E. Harrison, C. Pan, J. Gao, and L. Ma, "ColaCare: Enhancing electronic health record modeling through large language model-driven multi-agent collaboration," in *Proc. ACM conference [venue UNVERIFIED]*, 2025, doi: 10.1145/3696410.3714877.
- Type / peer review: Conference paper per ACM DOI; venue UNVERIFIED — treat peer-review status as UNVERIFIED; study type: system paper
- Verification: **ABSTRACT**; metadata via arXiv abstract page (v2, 2025-02-26)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: partly - DOI listed on arXiv page; venue name not confirmed
- UNVERIFIED fields / flags: venue: likely The Web Conference 2025 - not confirmed on a publisher page; publication status/venue: partly - DOI listed on arXiv page; venue name not confirmed

**[61]** K. Zuo, Y. Jiang, F. Mo, and P. Lio, "KG4Diagnosis: A Hierarchical Multi-Agent LLM Framework with Knowledge Graph Enhancement for Medical Diagnosis," in *Proc. First AAAI Bridge Program on AI for Medicine and Healthcare*, PMLR vol. 281, pp. 195–204, 2025.
- Type / peer review: Peer-reviewed workshop-level venue (AAAI Bridge Program, PMLR 281); study type: system paper
- Verification: **ABSTRACT**; metadata via PMLR page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - PMLR 281 (AAAI Bridge Program; workshop-level venue)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[62]** Y. Zhu, L. Gu, Z. Wang, H. Sang, D. Sui, W. Tang, L. Mi, Y. Wang, J. Gao, L. Yao, T. Fu, E. Harrison, L. Yu, and L. Ma, "Auditing medical multi-agent AI reveals risks of false consensus," arXiv:2510.10185, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **ABSTRACT**; metadata via arXiv abstract page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no - no journal-ref (checked 2026-11-27)
- UNVERIFIED fields / flags: title changed between versions (earlier HTML title "MedAgentAudit: Diagnosing and Quantifying Collaborative Failure Modes…"); author list and headline numbers differ between the clinical-MAS and single-vs-multi streams (likely different arXiv versions) — resolve before citing

**[63]** L. Yue, S. Xing, J. Chen, and T. Fu, "ClinicalAgent: Clinical Trial Multi-Agent System with Large Language Model-based Reasoning," arXiv:2404.14777, 2024.
- Type / peer review: Preprint — NOT peer-reviewed (ACM BCB 2024 venue UNVERIFIED); study type: system paper
- Verification: **ABSTRACT**; metadata via arXiv abstract page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no - venue not confirmed on arXiv page
- UNVERIFIED fields / flags: publication status/venue: no - venue not confirmed on arXiv page

**[64]** Z. Fan, L. Wei, J. Tang, W. Chen, S. Wang, Z. Wei, and F. Huang, "AI Hospital: Benchmarking Large Language Models in a Multi-agent Medical Interaction Simulator," in *Proc. COLING 2025*, pp. 10183–10213, 2025.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **ABSTRACT**; metadata via ACL Anthology
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - COLING 2025 (arXiv 2402.09742)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[65]** S. Bedi, I. Mlauzi, D. Shin, S. Koyejo, and N. H. Shah, "The Optimization Paradox in Clinical AI Multi-Agent Systems," arXiv:2506.06574, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **ABSTRACT**; metadata via arXiv abstract page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no - no journal-ref (checked 2026-11-27)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[66]** H. Zhao, Y. Zhu, Z. Wang, Y. Wang, J. Gao, and L. Ma, "ConfAgents: A Conformal-Guided Multi-Agent Framework for Cost-Efficient Medical Diagnosis," arXiv:2508.04915, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **PARTIAL**; metadata via arXiv PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - no venue stated in PDF read
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[67]** A. Gorenshtein, M. Omar, B. S. Glicksberg, G. N. Nadkarni, and E. Klang, "AI Agents in Clinical Medicine: A Systematic Review," *medRxiv* [Preprint], 2025, doi: 10.1101/2025.08.22.25334232.
- Type / peer review: Preprint — NOT peer-reviewed; study type: systematic review
- Verification: **FULL**; metadata via medRxiv PDF and Sciety (earlier session)
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no - Sciety showed no journal version (earlier session); PMC record PMC12407621 not reachable (reCAPTCHA) this session
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[68]** B. Njei, Y. A. Al-Ajlouni, U. S. Kanmounye, S. Boateng, G. L. Nguefang, N. Njei, S. Hamouri, and A. F. Al-Ajlouni, "Artificial intelligence agents in healthcare research: A scoping review," *PLoS One*, vol. 21, no. 2, Art. no. e0342182, 2026, doi: 10.1371/journal.pone.0342182.
- Type / peer review: Peer-reviewed journal; study type: systematic review
- Verification: **PARTIAL**; metadata via PMC full text (first 100k chars)
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - PLoS One 2026 (PMID 41666194)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[69]** C. Zakka, A. Chaurasia, R. Shad, A. R. Dalal, J. L. Kim, M. Moor, K. Alexander, E. Ashley, J. Boyd, K. Boyd, K. Hirsch, C. Langlotz, J. Nelson, and W. Hiesinger, "Almanac: Retrieval-Augmented Language Models for Clinical Medicine," *NEJM AI*, 2024.
- Type / peer review: Peer-reviewed journal per index (NEJM AI via PMC/PubMed search listing); numbers from arXiv PREPRINT; study type: system paper
- Verification: **FULL**; metadata via ar5iv (arXiv 2303.01229) full text; PMC search listing for venue
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes (NEJM AI 2024 per PMC listing; published full text not readable, DOI not verified)
- UNVERIFIED fields / flags: DOI; venue: per PMC10857783 / PMID 38343631 search listing; publication status/venue: yes (NEJM AI 2024 per PMC listing; published full text not readable, DOI not verified); volume/issue/pages

**[70]** A. Lozano, S. L. Fleming, C.-C. Chiang, and N. Shah, "Clinfo.ai: An Open-Source Retrieval-Augmented Large Language Model System for Answering Medical Questions using Scientific Literature," in *Proc. Pacific Symposium on Biocomputing 2024*, pp. 9–23, 2024.
- Type / peer review: Peer-reviewed conference; study type: system paper
- Verification: **FULL**; metadata via PSB proceedings PDF
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes (PSB 2024; arXiv 2310.16146)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[71]** S. Kresevic, M. Giuffrè, M. Ajcevic, A. Accardo, L. S. Crocè, and D. L. Shung, "Optimization of hepatological clinical guidelines interpretation by large language models: a retrieval augmented generation-based framework," *npj Digital Medicine*, vol. 7, Art. no. 102, 2024, doi: 10.1038/s41746-024-01091-y.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via Published article PDF (institutional repository copy)
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes (published article PDF)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[72]** S. Liu, A. P. Wright, A. B. McCoy, S. S. Huang, B. Steitz, and A. Wright, "Detecting emergencies in patient portal messages using large language models and knowledge graph-based retrieval-augmented generation," *JAMIA*, vol. 32, no. 6, pp. 1032–1039, 2025, doi: 10.1093/jamia/ocaf059.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via PMC (earlier session; reused, not re-opened this session)
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes (JAMIA)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[73]** S. Liu, A. B. McCoy, and A. Wright, "Improving large language model applications in biomedicine with retrieval-augmented generation: a systematic review, meta-analysis, and clinical development guidelines [title UNVERIFIED on primary page]," *JAMIA*, 2025, doi: 10.1093/jamia/ocaf008.
- Type / peer review: Peer-reviewed journal; study type: systematic review
- Verification: **SECONDARY**; metadata via Secondary blog; corroborated by citation in ocaf059 (earlier session)
- Full text inspected: No (seen only via a secondary source)
- Numbers from: the version named in the metadata route above; published-version check: no (primary page not reachable)
- UNVERIFIED fields / flags: volume/issue/pages; SECONDARY ONLY — do not cite numbers (pooled OR 1.35 seen only on a blog)

**[74]** L. M. Amugongo, P. Mascheroni, S. Brooks, S. Doering, and J. Seidel, "Retrieval augmented generation for large language models in healthcare: A systematic review," *PLOS Digital Health*, vol. 4, no. 6, Art. no. e0000877, 2025, doi: 10.1371/journal.pdig.0000877.
- Type / peer review: Peer-reviewed journal; study type: systematic review
- Verification: **PARTIAL**; metadata via PMC (earlier session; reused)
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[75]** Z. Liang, C. Sheffield, G. Butera, and S. Antani, "Retrieve-Then-Verify for Evaluating Evidence Support and Hallucination in Large Language Model-Generated Medical Information: Empirical Study," *JMIR AI*, vol. 5, Art. no. e93761, 2026, doi: 10.2196/93761.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **ABSTRACT**; metadata via JMIR Preprints page (earlier session; reused)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes (accepted 11 Aug 2026, JMIR AI; final version not opened)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[76]** M. Li, Z. Zhan, H. Yang, Y. Xiao, J. Huang, and R. Zhang, "Benchmarking Retrieval-Augmented Large Language Models in Biomedical NLP: Application, Robustness, and Self-Awareness," arXiv:2405.08151, 2024.
- Type / peer review: Preprint — NOT peer-reviewed (a PMC record suggests later journal publication; venue UNVERIFIED); study type: benchmark
- Verification: **FULL**; metadata via arXiv HTML v2 (earlier session); PMC listing via search
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no (PMC12637297 exists; venue not confirmed)
- UNVERIFIED fields / flags: venue: PMC12637297 record suggests journal publication; venue unconfirmed; publication status/venue: no (PMC12637297 exists; venue not confirmed)

**[77]** K. Wu, E. Wu, and J. Zou, "ClashEval: Quantifying the tug-of-war between an LLM's internal prior and external evidence," in *Proc. NeurIPS 2024 Datasets and Benchmarks Track*, 2024.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **FULL**; metadata via NeurIPS proceedings PDF
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes (NeurIPS 2024 D&B; arXiv 2404.10198)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[78]** S. Javadi, S. Mirabi, M. Gangar, and B. Ofoghi, "Contradictions in Context: Challenges for Retrieval-Augmented Generation in Healthcare," arXiv:2511.06668, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **PARTIAL**; metadata via arXiv PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no (venue not stated in text; not searched further)
- UNVERIFIED fields / flags: publication status/venue: no (venue not stated in text; not searched further)

**[79]** W. Wu, X. Xu, C. Gao, X. Diao, S. Li, L. A. Salas, and J. Gui, "Assessing and Mitigating Medical Knowledge Drift and Conflicts in Large Language Models," arXiv:2505.07968v3, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: benchmark
- Verification: **PARTIAL**; metadata via arXiv HTML v3
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no (no venue stated in v3)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[80]** S. Min, K. Krishna, X. Lyu, M. Lewis, W.-T. Yih, P. W. Koh, M. Iyyer, L. Zettlemoyer, and H. Hajishirzi, "FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation," in *Proc. EMNLP 2023*, pp. 12076–12100, 2023, doi: 10.18653/v1/2023.emnlp-main.741.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **ABSTRACT**; metadata via ACL Anthology (earlier session; reused)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[81]** H. Huang, A. DeLucia, V. M. Tiyyala, and M. Dredze, "MedScore: Generalizable Factuality Evaluation of Open-ended Long-form Medical Answers by Domain-adapted Claim Decomposition and Verification," in *Proc. Findings of the Association for Computational Linguistics: ACL 2026*, pp. 14149–14180, 2026, doi: 10.18653/v1/2026.findings-acl.693.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **PARTIAL**; metadata via ACL Anthology; arXiv HTML v2 for content
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes (Findings ACL 2026; arXiv 2505.18452 v2 numbers)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[82]** P. Chung *et al.*, "VeriFact: Verifying Facts in LLM-Generated Clinical Text with Electronic Health Records," arXiv:2501.16672v1, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: benchmark
- Verification: **PARTIAL**; metadata via arXiv HTML v1
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no (not confirmed this session)
- UNVERIFIED fields / flags: full author list not captured in the verified record; publication status/venue: no (not confirmed this session)

**[83]** S. Es, J. James, L. Espinosa-Anke, and S. Schockaert, "RAGAs: Automated Evaluation of Retrieval Augmented Generation," in *Proc. EACL 2024 System Demonstrations*, 2024.
- Type / peer review: Peer-reviewed conference demo track (EACL 2024 System Demonstrations; index-level); study type: benchmark
- Verification: **PARTIAL**; metadata via ACL Anthology search listing; ar5iv full text
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes (EACL 2024 demo per ACL Anthology listing; content from arXiv 2309.15217)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[84]** Y. Li, X. Yue, Z. Liao, and H. Sun, "AttributionBench: How Hard is Automatic Attribution Evaluation?," in *Proc. Findings of ACL 2024*, 2024.
- Type / peer review: Peer-reviewed conference (Findings of ACL 2024; index-level); numbers from arXiv v1; study type: benchmark
- Verification: **PARTIAL**; metadata via ACL Anthology search listing; arXiv HTML v1
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes (Findings ACL 2024 per ACL Anthology listing; numbers from arXiv 2402.15089v1)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[85]** L. Tang, P. Laban, and G. Durrett, "MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents," in *Proc. EMNLP 2024*, pp. 8818–8847, 2024, doi: 10.18653/v1/2024.emnlp-main.499.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **ABSTRACT**; metadata via ACL Anthology
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[86]** D. Wadden, S. Lin, K. Lo, L. L. Wang, M. van Zuylen, A. Cohan, and H. Hajishirzi, "Fact or Fiction: Verifying Scientific Claims," in *Proc. EMNLP 2020*, pp. 7534–7550, 2020, doi: 10.18653/v1/2020.emnlp-main.609.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **ABSTRACT**; metadata via ACL Anthology
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[87]** M. Sarrouti, A. Ben Abacha, Y. Mrabet, and D. Demner-Fushman, "Evidence-based Fact-Checking of Health-related Claims," in *Proc. Findings of EMNLP 2021*, pp. 3499–3512, 2021, doi: 10.18653/v1/2021.findings-emnlp.297.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **ABSTRACT**; metadata via ACL Anthology
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[88]** J. Huang, X. Chen, S. Mishra, H. S. Zheng, A. W. Yu, X. Song, and D. Zhou, "Large Language Models Cannot Self-Correct Reasoning Yet," in *Proc. ICLR 2024*, 2024.
- Type / peer review: Peer-reviewed conference (ICLR 2024 per iclr.cc listing seen in search; page not opened); study type: original empirical
- Verification: **PARTIAL**; metadata via arXiv abs v2; ar5iv; iclr.cc search listing
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes (ICLR 2024 via iclr.cc search listing only)
- UNVERIFIED fields / flags: venue: per iclr.cc poster listing; arXiv 2310.01798v2

**[89]** R. Kamoi, Y. Zhang, N. Zhang, J. Han, and R. Zhang, "When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs," *Transactions of the ACL*, vol. 12, pp. 1417–1440, 2024, doi: 10.1162/tacl_a_00713.
- Type / peer review: Peer-reviewed journal; study type: survey
- Verification: **ABSTRACT**; metadata via ACL Anthology
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[90]** S. Dhuliawala, M. Komeili, J. Xu, R. Raileanu, X. Li, A. Celikyilmaz, and J. Weston, "Chain-of-Verification Reduces Hallucination in Large Language Models," in *Proc. Findings of ACL 2024*, pp. 3563–3578, 2024, doi: 10.18653/v1/2024.findings-acl.212.
- Type / peer review: Peer-reviewed conference; study type: original empirical
- Verification: **ABSTRACT**; metadata via ACL Anthology
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[91]** P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W.-T. Yih, T. Rocktäschel, S. Riedel, and D. Kiela, "Retrieval-augmented generation for knowledge-intensive NLP tasks," in *Proc. Adv. Neural Inf. Process. Syst. (NeurIPS)*, vol. 33, 2020, pp. 9459–9474.
- Type / peer review: Peer-reviewed conference; study type: system paper
- Verification: **ABSTRACT**; metadata via NeurIPS proceedings (earlier session; reused)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[92]** O. K. Gargari and G. Habibi, "Enhancing medical AI with retrieval-augmented generation: A mini narrative review," *Digital Health*, vol. 11, Art. no. 20552076251337177, 2025, doi: 10.1177/20552076251337177.
- Type / peer review: Peer-reviewed journal; study type: survey
- Verification: **FULL**; metadata via PMC (earlier session; reused)
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: volume/issue/pages

**[93]** Y. Zha, Y. Yang, R. Li, and Z. Hu, "AlignScore: Evaluating Factual Consistency with A Unified Alignment Function," in *Proc. ACL 2023*, pp. 11328–11348, 2023, doi: 10.18653/v1/2023.acl-long.634.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **ABSTRACT**; metadata via ACL Anthology
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[94]** C. Niu, Y. Wu, J. Zhu, S. Xu, K. Shum, R. Zhong, J. Song, and T. Zhang, "RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models," in *Proc. ACL 2024 Long Papers*, 2024.
- Type / peer review: Peer-reviewed conference (ACL 2024 per ACL Anthology listing; index-level); content from arXiv v2 abstract; study type: benchmark
- Verification: **ABSTRACT**; metadata via arXiv abs v2; ACL Anthology search listing
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes (ACL 2024 per ACL Anthology search listing; abstract read on arXiv v2)
- UNVERIFIED fields / flags: venue: ACL Anthology 2024.acl-long.585, per listing

**[95]** K. Dvijotham, J. Winkens, M. Barsbey *et al.*, "Enhancing the reliability and accuracy of AI-enabled diagnosis via complementarity-driven deferral to clinicians," *Nature Medicine*, vol. 29, no. 7, pp. 1814–1820, 2023, doi: 10.1038/s41591-023-02437-x.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **ABSTRACT**; metadata via PubMed + DOI landing page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - Nature Medicine
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[96]** Q. Jin, Z. Wang, Y. Yang, Q. Zhu, D. Wright, T. Huang, N. Khandekar, N. Wan, X. Ai, W. J. Wilbur, Z. He, R. A. Taylor, Q. Chen, and Z. Lu, "AgentMD: Empowering language agents for risk prediction with large-scale clinical tool learning," *Nature Communications*, vol. 16, 2025, doi: 10.1038/s41467-025-64430-x.
- Type / peer review: Peer-reviewed journal; study type: system paper
- Verification: **ABSTRACT**; metadata via IDEAS/RePEc record (PMC blocked)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - Nature Communications (preprint arXiv 2402.13225)
- UNVERIFIED fields / flags: volume/issue/pages

**[97]** A. J. Goodell, S. N. Chu, D. Rouholiman, and L. F. Chu, "Large language model agents can use tools to perform clinical calculations," *npj Digital Medicine*, vol. 8, Art. no. 163, 2025, doi: 10.1038/s41746-025-01475-8.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **ABSTRACT**; metadata via eScholarship record
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - npj Digital Medicine (medRxiv 2023.12.13.23299881 earlier)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[98]** Z. Xiang, A. R. Hsu, A. V. Zane, A. E. Kornblith, M. J. Lin-Martore, J. C. Kaur, V. M. Dokiparthi, B. Li, and B. Yu, "CDR-Agent: Intelligent Selection and Execution of Clinical Decision Rules Using Large Language Model Agents," arXiv:2505.23055v1, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **FULL**; metadata via arXiv HTML
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no - not checked
- UNVERIFIED fields / flags: publication status/venue: no - not checked

**[99]** X. Lu, G. Guo, L. Cheng, and K. Liu, "More Reasoning Is Not Always Better: Executing Clinical Guidelines with LLMs and Rules," arXiv:2610.15912, 2026.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **PARTIAL**; metadata via arXiv PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - not checked
- UNVERIFIED fields / flags: publication status/venue: no - not checked; MedDEx; V2 lists the same arXiv ID as hybrid prior art — consistent

**[100]** D. Oniani, X. Wu, S. Visweswaran, S. Kapoor, S. Kooragayalu, K. Polanska, and Y. Wang, "Enhancing Large Language Models for Clinical Decision Support by Incorporating Clinical Practice Guidelines," arXiv:2401.11120v2, 2024.
- Type / peer review: Preprint — NOT peer-reviewed per verified record (IEEE ICHI 2024 publication cited elsewhere; UNVERIFIED); study type: original empirical
- Verification: **FULL**; metadata via arXiv HTML
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no - ICHI 2024 cited by Xu et al. CEUR 2025; IEEE record not opened
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[101]** X. Xu, M. Dumontier, and C. Sun, "Using Clinical Guidelines, Domain Ontology, and LLMs for Personalized Leukemia Treatment Recommendations," in *Proc. SeWebMeDa-2025 workshop, CEUR Workshop Proceedings Vol-4001*, 2025.
- Type / peer review: Peer-reviewed workshop (CEUR-WS Vol-4001); study type: original empirical
- Verification: **PARTIAL**; metadata via CEUR-WS PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - CEUR-WS workshop
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[102]** S. Sivasothy, A. Bingham, I. Logothetis, S. Barnett, M. Abdelrazek, C. Luckhoff, J. Mathew, R. Vasa, and K. Mouzakis, "Large language models and conditional rules in clinical decision support systems," *Health Information Science and Systems*, vol. 14, no. 1, Art. no. 32, 2026, doi: 10.1007/s13755-026-00428-z.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **ABSTRACT**; metadata via Crossref (WebFetch)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - Health Inf Sci Syst
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[103]** Y. Gao, R. Li, E. Croxford, J. Caskey, B. W. Patterson, M. Churpek, T. Miller, D. Dligach, and M. Afshar, "Leveraging Medical Knowledge Graphs Into Large Language Models for Diagnosis Prediction: Design and Application Study," *JMIR AI*, vol. 4, Art. no. e58670, 2025, doi: 10.2196/58670.
- Type / peer review: Peer-reviewed journal; study type: system paper
- Verification: **FULL**; metadata via PMC
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes - JMIR AI (arXiv 2308.14321 earlier)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[104]** G. A. Prenosil, T. K. Weitzel, S. C. Bello, C. Mingels, G. Manzini, L. P. Meier, K.-Y. Shi, A. Rominger, and A. Afshar-Oromieh, "Neuro-symbolic AI for auditable cognitive information extraction from medical reports," *Communications Medicine*, vol. 5, Art. no. 491, 2025, doi: 10.1038/s43856-025-01194-x.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via PMC
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes - Communications Medicine
- UNVERIFIED fields / flags: V2 described this paper (via a secondary review) as a privacy task of doubtful relevance; the safety-hybrid stream read the full text (PMC) and found a rule-checked GPT-4 extraction study — prefer the full-text reading

**[105]** J. B. Hakim, J. L. Painter, D. Ramcharran, V. Kara, G. Powell, P. Sobczak, C. Sato, A. Bate, and A. Beam, "The need for guardrails with large language models in pharmacovigilance and other medical safety critical settings," *Scientific Reports*, 2025, doi: 10.1038/s41598-025-09138-0.
- Type / peer review: Peer-reviewed journal; study type: system paper
- Verification: **ABSTRACT**; metadata via arXiv + library DOAJ record (reused from 2026-11-23 pass)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - Scientific Reports (via library DOAJ record, earlier pass)
- UNVERIFIED fields / flags: volume/issue/pages

**[106]** W. Dai, L. Shi, Z. He, Y. Ma, M. Lin, D. Sun, and L. Nie, "EndoGov: A knowledge-governed multi-agent expert system for endometrial cancer risk stratification," arXiv:2604.23802, 2026.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **PARTIAL**; metadata via arXiv PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - venue not found
- UNVERIFIED fields / flags: publication status/venue: no - venue not found

**[107]** B. Li, X. Shi, T. Meng, J. Zhai, and T. Ruan, "MedDM: LLM-Executable Clinical Guidance Tree for Clinical Decision-Making," arXiv:2312.02441, 2023.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **FULL**; metadata via arXiv HTML
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no - not checked
- UNVERIFIED fields / flags: publication status/venue: no - not checked

**[108]** Y. Shen, L. Cao, S. Du, Y. Wang, J. Zhou, H. Peng, and Y. Guo, "MedGuideX: Internalizing Decision Logic from Executable Guidelines into Large Language Models for Clinical Reasoning," arXiv:2605.26567, 2026.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **PARTIAL**; metadata via arXiv PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - not checked
- UNVERIFIED fields / flags: publication status/venue: no - not checked

**[109]** S. Xie and J. Du, "Neuro-Symbolic Resolution of Recommendation Conflicts in Multimorbidity Clinical Guidelines," arXiv:2604.17340, 2026.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **FULL**; metadata via arXiv PDF
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no - not checked
- UNVERIFIED fields / flags: publication status/venue: no - not checked

**[110]** C. Su, "MedRule-KG: A Knowledge-Graph-Steered Scaffold for Mathematical Reasoning with a Lightweight Verifier," arXiv:2510.16309, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **FULL**; metadata via arXiv HTML
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no - not checked
- UNVERIFIED fields / flags: publication status/venue: no - not checked

**[111]** S. Mukherjee *et al.*, "Polaris: A Safety-focused LLM Constellation Architecture for Healthcare," arXiv:2403.13313, 2024.
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **PARTIAL**; metadata via arXiv HTML
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - not checked
- UNVERIFIED fields / flags: full author list not captured in the verified record; publication status/venue: no - not checked

**[112]** A. Chandrasekaran, D. Zikos, M. Mete, A. Pang, B. D. Lund, and K. Sha, "NEURON: A Neuro-symbolic System for Grounded Clinical Explainability," arXiv:2605.01189v3, 2026.
- Type / peer review: Preprint — NOT peer-reviewed (authors state acceptance at IEEE CHASE 2026; UNVERIFIED); study type: system paper
- Verification: **FULL**; metadata via arXiv PDF
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no - IEEE CHASE 2026 proceedings not checked
- UNVERIFIED fields / flags: publication status/venue: no - IEEE CHASE 2026 proceedings not checked

**[113]** P. Jiang, C. Xiao, M. Jiang, P. Bhatia, T. Kass-Hout, J. Sun, and J. Han, "Reasoning-Enhanced Healthcare Predictions with Knowledge Graph Community Retrieval," in *Proc. ICLR 2025*, 2025.
- Type / peer review: Peer-reviewed conference; study type: system paper
- Verification: **ABSTRACT**; metadata via ICLR proceedings
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - ICLR 2025
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[114]** M. S. A. Quadri, Y. Xue, J. W. Ady, and U. Roshan, "Medi-Gemma: A Hybrid Clinical Decision Support System Integrating Deterministic EMR Analytics and Retrieval-Augmented Generation," arXiv:2607.04907, n.d. [year UNVERIFIED].
- Type / peer review: Preprint — NOT peer-reviewed; study type: system paper
- Verification: **FULL**; metadata via arXiv PDF
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no - not checked
- UNVERIFIED fields / flags: year; publication status/venue: no - not checked; year not recorded (the arXiv ID implies 2026 but this was not verified); no quantitative evaluation — cite only as an example of an unevaluated hybrid-safety claim

**[115]** C. Y. K. Williams, B. Y. Miao, A. E. Kornblith, and A. J. Butte, "Evaluating the use of large language models to provide clinical recommendations in the Emergency Department," *Nature Communications*, vol. 15, Art. no. 8236, 2024, doi: 10.1038/s41467-024-52415-1.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via PMC
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes - Nature Communications
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[116]** L. Masanneck, L. Schmidt, A. Seifert, T. Kolsche, N. Huntemann, R. Jansen, M. Mehsin, M. Bernhard, S. G. Meuth, L. Bohm, and M. Pawlitzki, "Triage Performance Across Large Language Models, ChatGPT, and Untrained Doctors in Emergency Medicine: Comparative Study," *Journal of Medical Internet Research*, vol. 26, Art. no. e53297, 2024, doi: 10.2196/53297.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via PMC
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes - JMIR
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[117]** A. Ramaswamy *et al.*, "ChatGPT Health performance in a structured test of triage recommendations," *Nature Medicine*, 2026, doi: 10.1038/s41591-026-04297-7.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **SECONDARY**; metadata via Institutional press release; reference in Fraile Navarro et al.
- Full text inspected: No (seen only via a secondary source)
- Numbers from: the version named in the metadata route above; published-version check: yes - Nature Medicine (per press release; article not opened)
- UNVERIFIED fields / flags: full author list not captured in the verified record; volume/issue/pages; SECONDARY ONLY — the paper was not opened; under-triage figure (51.6%) seen only in a critique ([118])

**[118]** D. Fraile Navarro, F. Magrabi, and E. Coiera, "Evaluation format, not model capability, drives triage failure in the assessment of consumer health AI," arXiv:2603.11413, 2026.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **PARTIAL**; metadata via arXiv HTML
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - not checked
- UNVERIFIED fields / flags: publication status/venue: no - not checked

**[119]** A. M. Bean, R. E. Payne, G. Parsons, H. R. Kirk, J. Ciro, R. Mosquera-Gomez, S. Hincapie M, A. S. Ekanayaka, L. Tarassenko, L. Rocher, and A. Mahdi, "Reliability of LLMs as medical assistants for the general public: a randomized preregistered study," *Nature Medicine*, vol. 32, no. 2, pp. 609–615, 2026, doi: 10.1038/s41591-025-04074-y.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via PMC
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes - Nature Medicine (correction 32(5):1937)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[120]** J. Lee, T. Shang, J. Y. Baik, D. Duong-Tran, S. Yang, L. Li, and L. Shen, "From Promising Capability to Pervasive Bias: Assessing Large Language Models for Emergency Department Triage," arXiv:2504.16273v2, 2025.
- Type / peer review: Book chapter per arXiv page (World Scientific open access; proceedings UNVERIFIED) — peer-review status UNVERIFIED; study type: original empirical
- Verification: **PARTIAL**; metadata via arXiv HTML
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - World Scientific chapter stated; specific proceedings not identified
- UNVERIFIED fields / flags: venue: World Scientific open-access chapter; proceedings not identified

**[121]** E. Goh *et al.*, "GPT-4 assistance for improvement of physician performance on patient care tasks: a randomized controlled trial," *Nature Medicine*, 2025, doi: 10.1038/s41591-024-03456-y.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via Author-hosted PDF + medRxiv/PMC
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes - Nature Medicine (medRxiv 2024.08.05.24311485 preprint)
- UNVERIFIED fields / flags: full author list not captured in the verified record; volume/issue/pages

**[122]** I. A. Qazi, A. Ali, A. U. Khawaja, M. J. Akhtar, A. Z. Sheikh, and M. H. Alizai, "Automation Bias in Large Language Model Assisted Diagnostic Reasoning Among AI-Trained Physicians," *medRxiv* [Preprint], 2025, doi: 10.1101/2025.08.23.25334280.
- Type / peer review: Preprint — NOT peer-reviewed (a matching NEJM AI trial described by NEJM Journal Watch; UNVERIFIED); study type: original empirical
- Verification: **FULL**; metadata via medRxiv PDF + Sciety
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no - Sciety links no journal version; NEJM Journal Watch (June 2026) describes a matching trial in NEJM AI, unverified
- UNVERIFIED fields / flags: publication status/venue: no - Sciety links no journal version; NEJM Journal Watch (June 2026) describes a matching trial in NEJM AI, unverified

**[123]** J. A. Alsaidan, J. Portlock, S. I. Ata, H. S. Aljadhey, and B. D. Franklin, "Retrospective descriptive assessment of clinical decision support medication-related alerts in two Saudi Arabian hospitals," *BMC Medical Informatics and Decision Making*, vol. 22, Art. no. 101, 2022, doi: 10.1186/s12911-022-01838-1.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via Full-text PDF (UCL Discovery repository); Springer link record
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[124]** M. H. Temsah, F. Aljamaan, K. H. Malki, K. Alhasan, I. Altamimi *et al.*, "ChatGPT and the Future of Digital Health: A Study on Healthcare Workers' Perceptions and Expectations," *Healthcare*, vol. 11, no. 13, Art. no. 1812, 2023, doi: 10.3390/healthcare11131812.
- Type / peer review: Peer-reviewed journal; study type: survey
- Verification: **PARTIAL**; metadata via MDPI publisher page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article)
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[125]** Y. AlGoraini, M. Alsayyali, O. Alotaibi, I. Almeshawi, F. Alaifan, and R. Alrashed, "Perceptions of large language models in medical education and clinical practice among pediatric emergency physicians in Saudi Arabia: a multiregional cross-sectional study," *Frontiers in Public Health*, vol. 13, 2025, doi: 10.3389/fpubh.2025.1634638.
- Type / peer review: Peer-reviewed journal; study type: survey
- Verification: **PARTIAL**; metadata via Frontiers publisher page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article); also in PMC (PMC12343484, not read due to captcha)
- UNVERIFIED fields / flags: volume/issue/pages

**[126]** F. Alhazmi, "Understanding Physician Attitudes Toward AI in Clinical Decision-Making: Cross-Sectional Study," *JMIR Formative Research*, vol. 9, Art. no. e79730, 2025, doi: 10.2196/79730.
- Type / peer review: Peer-reviewed journal; study type: survey
- Verification: **PARTIAL**; metadata via JMIR publisher page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article; JMIR preprint 79730 exists); PMC12685282
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[127]** F. K. Aljindan, A. A. Al Qurashi, I. A. S. Albalawi, A. M. M. Alanazi, H. A. M. Aljuhani, F. F. Almutairi, O. A. Aldamigh, I. R. Halawani, and S. M. K. Zino Alarki, "ChatGPT Conquers the Saudi Medical Licensing Exam: Exploring the Accuracy of Artificial Intelligence in Medical Knowledge Assessment and Implications for Modern Medical Education," *Cureus*, vol. 15, no. 9, Art. no. e45043, 2023.
- Type / peer review: Peer-reviewed journal (Cureus; expedited peer-review model — low assurance); study type: benchmark
- Verification: **ABSTRACT**; metadata via BVS/MEDLINE record (PMID 37829968)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: n/a; PMID 37829968; DOI not verified
- UNVERIFIED fields / flags: DOI; publication status/venue: n/a; PMID 37829968; DOI not verified

**[128]** D. Kutbi, E. Abou-Bakr, and H. M. Haidar, "Evaluating the Accuracy of Medical Information Generated by ChatGPT and Gemini and Its Alignment With International Clinical Guidelines From the Surviving Sepsis Campaign: Comparative Study," *JMIR Formative Research*, vol. 9, Art. no. e84251, 2025, doi: 10.2196/84251.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **PARTIAL**; metadata via JMIR publisher page; Frontiers publisher page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: Near-identical article also in Frontiers in Digital Health 2026 (doi per URL 10.3389/fdgth.2026.1672941, accepted 20 Jan 2026): possible duplicate publication
- UNVERIFIED fields / flags: possible duplicate publication (near-identical article in Frontiers in Digital Health 2026) — cite one version and note the overlap

**[129]** N. O. Abanmy, N. Al-Ghreimil, J. F. Alsabhan, H. Al-Baity, and R. Aljadeed, "Evaluating the accuracy of ChatGPT in delivering patient instructions for medications: an exploratory case study," *Frontiers in Artificial Intelligence*, vol. 8, 2025, doi: 10.3389/frai.2025.1550591.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **PARTIAL**; metadata via Frontiers publisher page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article)
- UNVERIFIED fields / flags: volume/issue/pages

**[130]** S. A. Alqahtani, R. S. AlAhmed, W. S. AlOmaim, S. Alghamdi, W. Al-Hamoudi, K. I. Bzeizi, A. Albenmousa, A. Aghemo, N. Pugliese, C. Hassan, and F. A. Abaalkhail, "Assessment of ChatGPT-generated medical Arabic responses for patients with metabolic dysfunction-associated steatotic liver disease," *PLoS ONE*, vol. 20, no. 2, Art. no. e0317929, 2025, doi: 10.1371/journal.pone.0317929.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **ABSTRACT**; metadata via DOAJ record
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article); PMC11790096 not read
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[131]** R. Mohammad, O. S. Alkhnbashi, M. Hammoudeh *et al.*, "Optimizing Large Language Models for Arabic Healthcare Communication: A Focus on Patient-Centered NLP Applications," *Big Data and Cognitive Computing*, vol. 8, no. 11, Art. no. 157, 2024, doi: 10.3390/bdcc8110157.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **PARTIAL**; metadata via MDPI publisher page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article)
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[132]** M. Abu-Daoud, L. Kharouf, O. El Hajj, D. El Samad, M. Al-Omari, J. Mallat, K. Saleh, N. Habash, and F. E. Shamout, "MedAraBench: Large-Scale Arabic Medical Question Answering Dataset and Benchmark," arXiv:2602.01714, 2026.
- Type / peer review: Preprint — NOT peer-reviewed as verified (ICLR 2026 poster page exists; main vs workshop track UNVERIFIED); study type: benchmark
- Verification: **PARTIAL**; metadata via arXiv HTML; ICLR virtual site
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - ICLR 2026 poster page exists (iclr.cc/virtual/2026/poster/10011856); main vs workshop not confirmed
- UNVERIFIED fields / flags: venue: track unconfirmed; publication status/venue: yes - ICLR 2026 poster page exists (iclr.cc/virtual/2026/poster/10011856); main vs workshop not confirmed

**[133]** C. Abouzahir, C. Ma, N. Habash, and F. E. Shamout, "Cross-Lingual Empirical Evaluation of Large Language Models for Arabic Medical Tasks," in *Proc. 1st Workshop on Linguistic Analysis for Health, ACL*, pp. 158–171, 2026, doi: 10.18653/v1/2026.healing-1.13.
- Type / peer review: Peer-reviewed workshop (HeaLing 2026, ACL Anthology); study type: benchmark
- Verification: **PARTIAL**; metadata via ACL Anthology; numbers from arXiv v1 HTML
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - HeaLing 2026 workshop (ACL Anthology); arXiv 2602.05374
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[134]** N. AlDahoul and Y. Zaki, "Benchmarking the Medical Understanding and Reasoning of Large Language Models in Arabic Healthcare Tasks," arXiv:2508.15797, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: benchmark
- Verification: **PARTIAL**; metadata via arXiv HTML
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - venue not found
- UNVERIFIED fields / flags: publication status/venue: no - venue not found

**[135]** N. Saadi, T. Raha, C. Christophe, M. A. Pimentel, R. Rajan, and P. K. Kanithi, "Bridging Language Barriers in Healthcare: A Study on Arabic LLMs," arXiv:2501.09825, 2025.
- Type / peer review: Preprint — NOT peer-reviewed (AAAI 2025 copyright line; venue UNVERIFIED); study type: benchmark
- Verification: **PARTIAL**; metadata via arXiv PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no - venue not confirmed
- UNVERIFIED fields / flags: venue: AAAI 2025 copyright line; venue not confirmed; publication status/venue: no - venue not confirmed

**[136]** Mariya, "Calibration and Conformal Prediction for Medical Question Answering in Arabic and English: Evidence from Two Non-Parallel Benchmarks," arXiv:2611.16821, 2026.
- Type / peer review: Preprint — NOT peer-reviewed; study type: benchmark
- Verification: **PARTIAL**; metadata via arXiv PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[137]** E. A. Qunaibi, A. M. Al-Qaaneh, B. F. Ismail, H. I. Muhidat, F. S. Rageh, N. A. Musallam, and A. K. Fawzy, "Effectiveness of Informed AI Use on Clinical Competence of General Practitioners and Internists: Pre-Post Intervention Study," *JMIR Medical Education*, vol. 12, Art. no. e75534, 2026, doi: 10.2196/75534.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **PARTIAL**; metadata via JMIR publisher page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[138]** Saudi Food and Drug Authority (SFDA), "Guidance on Artificial Intelligence (AI) and Machine Learning (ML) technologies based Medical Devices (MDS-G010)," MDS-G-010-V1/230103, ver. 1.0, Nov. 29, 2022 (listed Jan. 3, 2023). [Online]. Available: https://sfda.gov.sa/sites/default/files/2023-01/MDS-G010ML.pdf
- Type / peer review: Institutional guidance (not empirical research; not peer-reviewed); study type: guidance
- Verification: **FULL**; metadata via Official SFDA EN and AR pages and PDF
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: Checked EN and AR SFDA pages 2026-11-27: only v1.0 shown; page last update 01/07/2024 (page, not document)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[139]** U.S. Food and Drug Administration (CDRH, CBER, CDER), "Clinical Decision Support Software: Guidance for Industry and Food and Drug Administration Staff," Docket FDA-2017-D-6569, Jan. 29, 2026 (supersedes the version issued Jan. 6, 2026). [Online]. Available: https://www.fda.gov/media/109618/download
- Type / peer review: Institutional guidance (not empirical research; not peer-reviewed); study type: guidance
- Verification: **PARTIAL**; metadata via Official FDA guidance page and PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: Supersedes CDS guidance issued 6 January 2026 (per document)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[140]** World Health Organization, "Ethics and governance of artificial intelligence for health: WHO guidance," WHO, Geneva, Jun. 28, 2021, ISBN 9789240029200. [Online]. Available: https://who.int/publications/i/item/9789240029200
- Type / peer review: Institutional guidance (not empirical research; not peer-reviewed); study type: guidance
- Verification: **PARTIAL**; metadata via Official WHO news release and publication page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: n/a
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[141]** World Health Organization, "Ethics and governance of artificial intelligence for health: Guidance on large multi-modal models," WHO, Geneva, released Jan. 18, 2024 (catalogue date Mar. 25, 2025), ISBN 978-92-4-008475-9. [Online]. Available: https://www.who.int/publications-detail-redirect/9789240084759
- Type / peer review: Institutional guidance (not empirical research; not peer-reviewed); study type: guidance
- Verification: **PARTIAL**; metadata via Official WHO publication page and news release
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: Same ISBN for 2024 release and 2025 catalogue date; no newer edition shown
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[142]** National Institute of Standards and Technology, "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile," NIST AI 600-1, Jul. 26, 2024, doi: 10.6028/NIST.AI.600-1.
- Type / peer review: Institutional guidance (not empirical research; not peer-reviewed); study type: guidance
- Verification: **ABSTRACT**; metadata via Official NIST publication page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: Page last updated 8 Apr 2026; no revision noted
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[143]** Saudi Data and Artificial Intelligence Authority (SDAIA), "AI Ethics Principles" (reported as "Principles and Controls of AI Ethics", version 2.0), Sep. 2023 [metadata from secondary sources only; see note on Chapter 1 ref. 22].
- Type / peer review: Institutional guidance (not empirical research; not peer-reviewed); study type: guidance
- Verification: **SECONDARY**; metadata via Al Tamimi & Co. (law firm, Jan 2025); Baker McKenzie headline; Gowling; Clifford Chance
- Full text inspected: No (seen only via a secondary source)
- Numbers from: the version named in the metadata route above; published-version check: Official SDAIA text not reached; IAU-hosted copy found, not read
- UNVERIFIED fields / flags: venue: per secondary sources; SECONDARY ONLY in this stream; Chapter 1 ref. [22] reports reading the Arabic first edition in full via a mirror copy — edition/version conflict must be resolved

**[144]** Saudi Data and Artificial Intelligence Authority (SDAIA), "Responsible AI Policy," draft for public consultation, 2026 [described only in a law-firm briefing dated Nov. 4, 2026].
- Type / peer review: Institutional guidance (not empirical research; not peer-reviewed); study type: guidance
- Verification: **SECONDARY**; metadata via Clifford Chance briefing (law firm); Digital Policy Alert event listings
- Full text inspected: No (seen only via a secondary source)
- Numbers from: the version named in the metadata route above; published-version check: Draft; consultation open/close events logged by Digital Policy Alert (dates not extracted); official text not reached
- UNVERIFIED fields / flags: SECONDARY ONLY (law-firm briefing); draft status

**[145]** Saudi Data and Artificial Intelligence Authority (SDAIA), "National Artificial Intelligence Risk Management Framework," 2026 [official text not reached; dates conflict across secondary sources].
- Type / peer review: Institutional guidance (not empirical research; not peer-reviewed); study type: guidance
- Verification: **SECONDARY**; metadata via Gowling WLG (law firm); Arab News; trade.gov ITA; Digital Policy Alert
- Full text inspected: No (seen only via a secondary source)
- Numbers from: the version named in the metadata route above; published-version check: Official SDAIA text not reached; date conflict unresolved
- UNVERIFIED fields / flags: SECONDARY ONLY; launch date conflict (Apr. 2026 per Gowling vs 14 Jul. 2026 per Arab News/SPA and Digital Policy Alert; V2 reports an official SPA release dated 14 Jul. 2026, framework PDF not opened)

**[146]** Ministry of Health, Kuwait, practical guide regulating the use of AI language tools in healthcare (formal title not reported), ministerial decision reported Aug. 11, 2026 [news report only].
- Type / peer review: Institutional guidance (not empirical research; not peer-reviewed); study type: guidance
- Verification: **SECONDARY**; metadata via Kuwait Times news report (citing KUNA/MOH)
- Full text inspected: No (seen only via a secondary source)
- Numbers from: the version named in the metadata route above; published-version check: Official text not found
- UNVERIFIED fields / flags: publication status/venue: Official text not found; SECONDARY ONLY (news report)

**[147]** A. X. Garg, N. K. J. Adhikari, H. McDonald *et al.*, "Effects of Computerized Clinical Decision Support Systems on Practitioner Performance and Patient Outcomes: A Systematic Review," *JAMA*, vol. 293, no. 10, pp. 1223–1238, 2005, doi: 10.1001/jama.293.10.1223.
- Type / peer review: Peer-reviewed journal; study type: systematic review
- Verification: **PARTIAL**; metadata via Full-text PDF copy (Univ. Alberta) + AHRQ PSNet record
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article)
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[148]** J. L. Kwan, L. Lo, J. Ferguson, H. Goldberg, J. P. Diaz-Martinez, G. Tomlinson, J. M. Grimshaw, and K. G. Shojania, "Computerised clinical decision support systems and absolute improvements in care: meta-analysis of controlled clinical trials," *BMJ*, vol. 370, Art. no. m3216, 2020, doi: 10.1136/bmj.m3216.
- Type / peer review: Peer-reviewed journal; study type: systematic review
- Verification: **PARTIAL**; metadata via BMJ publisher page
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[149]** R. T. Sutton, D. Pincock, D. C. Baumgart, D. C. Sadowski, R. N. Fedorak, and K. I. Kroeker, "An overview of clinical decision support systems: benefits, risks, and strategies for success," *npj Digital Medicine*, vol. 3, Art. no. 17, 2020, doi: 10.1038/s41746-020-0221-y.
- Type / peer review: Peer-reviewed journal; study type: survey
- Verification: **FULL**; metadata via Springer PDF and PubMed (prior session 2026-11-23); not re-checked this session
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[150]** K. Singhal, S. Azizi, T. Tu *et al.*, "Large language models encode clinical knowledge," *Nature*, vol. 620, no. 7972, pp. 172–180, 2023, doi: 10.1038/s41586-023-06291-2.
- Type / peer review: Peer-reviewed journal; study type: benchmark
- Verification: **FULL**; metadata via PMC (prior session 2026-11-23); not re-checked this session
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes (arXiv 2212.13138 -> Nature 2023)
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[151]** K. Singhal *et al.*, "Toward expert-level medical question answering with large language models," *Nature Medicine*, 2025, doi: 10.1038/s41591-024-03423-7.
- Type / peer review: Peer-reviewed journal; study type: benchmark
- Verification: **ABSTRACT**; metadata via Nature Index record and arXiv abstract (prior session)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes (arXiv 2305.09617 -> Nature Medicine 2025; volume/pages not verified)
- UNVERIFIED fields / flags: full author list not captured in the verified record; publication status/venue: yes (arXiv 2305.09617 -> Nature Medicine 2025; volume/pages not verified); volume/issue/pages

**[152]** H. Nori, Y. T. Lee, S. Zhang *et al.*, "Can Generalist Foundation Models Outcompete Special-Purpose Tuning? Case Study in Medicine," arXiv:2311.16452, 2023.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **FULL**; metadata via arXiv HTML v1 and Microsoft Research publication page (search result)
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: no (no peer-reviewed version found in this session)
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[153]** T. Savage, A. Nayak, R. Gallo, E. Rangan, and J. H. Chen, "Diagnostic reasoning prompts reveal the potential for large language model interpretability in medicine," *npj Digital Medicine*, vol. 7, Art. no. 20, 2024, doi: 10.1038/s41746-024-01010-1.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via Nature publisher PDF
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: yes (arXiv 2308.06834 -> npj Digital Medicine 2024)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[154]** T. Tu, M. Schaekermann, A. Palepu *et al.*, "Towards conversational diagnostic artificial intelligence," *Nature*, vol. 642, no. 8067, pp. 442–450, 2025, doi: 10.1038/s41586-025-08866-7.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **PARTIAL**; metadata via RePEc/IDEAS record (Nature citation + abstract); arXiv v1 HTML (methods, limitations)
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes (arXiv 2401.05654 -> Nature 2025; numbers differ between versions)
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[155]** D. McDuff *et al.*, "Towards accurate differential diagnosis with large language models," *Nature*, vol. 642, no. 8067, pp. 451–457, 2025, doi: 10.1038/s41586-025-08869-4.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **ABSTRACT**; metadata via RePEc/IDEAS record (prior session)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes (arXiv 2312.00164 -> Nature 2025)
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[156]** R. Korom, S. Kiptinness, N. Adan *et al.*, "AI-based clinical decision support for primary care: a real-world study," arXiv:2507.16947, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **ABSTRACT**; metadata via arXiv abstract page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no (no journal version listed)
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[157]** S. Bedi, Y. Liu, L. Orr-Ewing *et al.*, "Testing and evaluation of health care applications of large language models: a systematic review," *JAMA*, vol. 333, no. 4, p. 319, 2025. [DUPLICATE of [40]]
- Type / peer review: Peer-reviewed journal; study type: systematic review
- Verification: **PARTIAL**; metadata via NSF PAR record (journal, vol, issue, start page); medRxiv v2 full text read
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes (medRxiv 10.1101/2024.04.15.24305869 -> JAMA 333(4); journal DOI not displayed on pages read)
- UNVERIFIED fields / flags: full author list not captured in the verified record; DOI

**[158]** A. Gourabathina, W. Gerych, E. Pan, and M. Ghassemi, "The Medium is the Message: How Non-Clinical Information Shapes Clinical Decisions in LLMs," in *Proc. ACM FAccT '25*, 2025, doi: 10.1145/3715275.3732121.
- Type / peer review: Peer-reviewed conference; study type: original empirical
- Verification: **FULL**; metadata via ACM FAccT proceedings HTML
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (conference paper)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[159]** M. Omar, S. Soffer, R. Agbareia, N. L. Bragazzi, D. U. Apakama, C. R. Horowitz, A. W. Charney, R. Freeman, B. Kummer, B. S. Glicksberg, G. N. Nadkarni, and E. Klang, "Sociodemographic biases in medical decision making by large language models," *Nature Medicine*, 2025, doi: 10.1038/s41591-025-03626-6.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **SECONDARY**; metadata via Mount Sinai press release (title wording there: 'Socio-Demographic Biases in Medical Decision-Making by Large Language Models: A Large-Scale Multi-Model Analysis'; final journal title not verified)
- Full text inspected: No (seen only via a secondary source)
- Numbers from: the version named in the metadata route above; published-version check: yes (medRxiv 10.1101/2024.10.29.24316368 -> Nature Medicine 2025, per press release)
- UNVERIFIED fields / flags: volume/issue/pages; SECONDARY ONLY (press release) — no effect sizes may be quoted; final journal title UNVERIFIED

**[160]** C. Shyr, B. Ren, C. Y. Hsu, C. Yan, R. J. Tinker, T. A. Cassini, R. Hamid, A. Wright, L. Bastarache, J. F. Peterson, B. A. Malin, and H. Xu, "A statistical framework for evaluating the repeatability and reproducibility of large language models," *medRxiv* [Preprint], 2025, doi: 10.1101/2025.08.06.25333170.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **PARTIAL**; metadata via medRxiv full-text PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: unclear (PMC12637745 appeared in search but was not opened; journal version not confirmed)
- UNVERIFIED fields / flags: publication status/venue: unclear (PMC12637745 appeared in search but was not opened; journal version not confirmed)

**[161]** J. A. Omiye, J. C. Lester, S. Spichak, V. Rotemberg, and R. Daneshjou, "Large language models propagate race-based medicine," *npj Digital Medicine*, vol. 6, Art. no. 195, 2023, doi: 10.1038/s41746-023-00939-z.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **FULL**; metadata via Nature PDF (prior session 2026-11-23)
- Full text inspected: Yes (full text read)
- Numbers from: the version named in the metadata route above; published-version check: n/a (journal article)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[162]** Q. Wang, Z. Wang, Y. Su, H. Tong, and Y. Song, "Rethinking the Bounds of LLM Reasoning: Are Multi-Agent Discussions the Key?," in *Proc. ACL 2024*, pp. 6106–6131, 2024, doi: 10.18653/v1/2024.acl-long.331.
- Type / peer review: Peer-reviewed conference; study type: original empirical
- Verification: **PARTIAL**; metadata via ACL Anthology (earlier verified note) + arXiv HTML v1
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - ACL 2024 (arXiv 2402.18272)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[163]** A. Smit, N. Grinsztajn, P. Duckworth, T. D. Barrett, and A. Pretorius, "Should we be going MAD? A Look at Multi-Agent Debate Strategies for LLMs," in *Proc. ICML 2024*, PMLR vol. 235, pp. 45883–45905, 2024.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **PARTIAL**; metadata via PMLR page (earlier verified note); arXiv HTML v3; ICML virtual page in search results
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - ICML 2024 (arXiv 2311.17371; v1 titled 'Are we going MAD? Benchmarking Multi-Agent Debate between Language Models for Medical Q&A')
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[164]** Y. Du, S. Li, A. Torralba, J. B. Tenenbaum, and I. Mordatch, "Improving Factuality and Reasoning in Language Models through Multiagent Debate," in *Proc. ICML 2024*, PMLR vol. 235, pp. 11733–11763, 2024.
- Type / peer review: Peer-reviewed conference; study type: original empirical
- Verification: **ABSTRACT**; metadata via PMLR page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - ICML 2024 (arXiv 2305.14325)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[165]** T. Liang, Z. He, W. Jiao, X. Wang, Y. Wang, R. Wang, Y. Yang, S. Shi, and Z. Tu, "Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate," in *Proc. EMNLP 2024*, pp. 17889–17904, 2024, doi: 10.18653/v1/2024.emnlp-main.992.
- Type / peer review: Peer-reviewed conference; study type: original empirical
- Verification: **ABSTRACT**; metadata via ACL Anthology
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - EMNLP 2024 (arXiv 2305.19118)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[166]** J. Li, Q. Zhang, Y. Yu, Q. Fu, and D. Ye, "More Agents Is All You Need," *Transactions on Machine Learning Research*, 2024.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **PARTIAL**; metadata via mlanthology TMLR record; arXiv HTML v2
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - TMLR 2024 (arXiv 2402.05120)
- UNVERIFIED fields / flags: DOI; volume/issue/pages

**[167]** X. Wang, J. Wei, D. Schuurmans, Q. Le, E. Chi, S. Narang, A. Chowdhery, and D. Zhou, "Self-Consistency Improves Chain of Thought Reasoning in Language Models," in *Proc. ICLR 2023*, 2023.
- Type / peer review: Peer-reviewed conference (ICLR 2023 per virtual-page listing in search; page not opened); study type: original empirical
- Verification: **ABSTRACT**; metadata via arXiv abs page; ICLR 2023 virtual listing (search result)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - ICLR 2023 (from ICLR virtual listing in search results; not opened)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[168]** L. Chen, J. Q. Davis, B. Hanin, P. Bailis, I. Stoica, M. Zaharia, and J. Zou, "Are More LLM Calls All You Need? Towards the Scaling Properties of Compound AI Systems," in *Proc. NeurIPS 2024*, 2024.
- Type / peer review: Peer-reviewed conference; study type: original empirical
- Verification: **ABSTRACT**; metadata via NeurIPS 2024 virtual page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - NeurIPS 2024 (arXiv 2403.02419)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[169]** H. K. Choi, X. Zhu, and S. Li, "Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?," in *Proc. NeurIPS 2025*, 2025.
- Type / peer review: Peer-reviewed conference (NeurIPS 2025 spotlight poster; track not stated); study type: original empirical
- Verification: **PARTIAL**; metadata via NeurIPS 2025 virtual page; arXiv HTML v2
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - NeurIPS 2025 (arXiv 2508.17536)
- UNVERIFIED fields / flags: venue: spotlight poster; track not stated

**[170]** H. Zhang, Z. Cui, J. Chen, X. Wang, Q. Zhang, Z. Wang, D. Wu, and S. Hu, "Stop Overvaluing Multi-Agent Debate -- We Must Rethink Evaluation and Embrace Model Heterogeneity," arXiv:2502.08788, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: benchmark
- Verification: **ABSTRACT**; metadata via arXiv HTML v3 (abstract only)
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: no venue found on arXiv page
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[171]** A. Wynn, H. Satija, and G. K. Hadfield, "Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate," arXiv:2509.05396, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **PARTIAL**; metadata via arXiv HTML v2
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no venue stated
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[172]** B. Yao, C. Shang, W. Du, J. He, R. Lian, Y. Zhang, H. Su, S. Swamy, and Y. Qi, "Peacemaker or Troublemaker: How Sycophancy Shapes Multi-Agent Debate," arXiv:2509.23055, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **PARTIAL**; metadata via arXiv PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no venue listed
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[173]** Y. Kim, K. Gu, C. Park, C. Park, S. Schmidgall, A. A. Heydari, Y. Yan, Z. Zhang, Y. Zhuang, Y. Liu, M. Malhotra, P. P. Liang, H. W. Park, Y. Yang, X. Xu, Y. Du, S. Patel, T. Althoff, D. McDuff, and X. Liu, "Towards a Science of Scaling Agent Systems," arXiv:2512.08296, 2025.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **PARTIAL**; metadata via arXiv abs page v3; arXiv HTML
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no venue listed on arXiv v3
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[174]** X. Li, "When Single-Agent with Skills Replace Multi-Agent Systems and When They Fail," arXiv:2601.04748, 2026.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **PARTIAL**; metadata via arXiv HTML v2
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no venue found
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[175]** S. Kapoor, B. Stroebl, Z. S. Siegel, N. Nadgir, and A. Narayanan, "AI Agents That Matter," *Transactions on Machine Learning Research*, 2025.
- Type / peer review: Peer-reviewed journal; study type: original empirical
- Verification: **PARTIAL**; metadata via mlanthology TMLR record; arXiv HTML v1
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - TMLR 2025 (arXiv 2407.01502)
- UNVERIFIED fields / flags: DOI; volume/issue/pages

**[176]** S. Kapoor, B. Stroebl, P. Kirgis *et al.*, "Holistic agent leaderboard: the missing infrastructure for AI agent evaluation," in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2026, pp. 98778–98849.
- Type / peer review: Peer-reviewed conference; study type: benchmark
- Verification: **ABSTRACT**; metadata via ICLR 2026 proceedings page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: yes - ICLR 2026 (arXiv 2510.11977)
- UNVERIFIED fields / flags: full author list not captured in the verified record

**[177]** G. C. Yuan, X. Zhang, S. E. Kim, and P. Rajpurkar, "Do Mixed-Vendor Multi-Agent LLMs Improve Clinical Diagnosis?," arXiv:2603.04421, 2026.
- Type / peer review: Preprint — NOT peer-reviewed; study type: original empirical
- Verification: **PARTIAL**; metadata via arXiv HTML v1
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: no venue stated
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[178]** X. Wang and C. C. Yang, "MediHive: A decentralized agent collective for medical reasoning," arXiv:2603.27150, 2026 [publication in *Journal of Healthcare Informatics Research* asserted in the arXiv HTML; UNVERIFIED].
- Type / peer review: Peer-review status UNVERIFIED (journal publication asserted only in the arXiv HTML; treat as preprint until checked); study type: system paper
- Verification: **PARTIAL**; metadata via arXiv HTML
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: partially - journal named in arXiv HTML competing-interests/received dates; publisher page and DOI not checked
- UNVERIFIED fields / flags: DOI; venue: as stated in arXiv HTML; not verified on publisher page; publication status/venue: partially - journal named in arXiv HTML competing-interests/received dates; publisher page and DOI not checked; volume/issue/pages; compute not reported; journal status UNVERIFIED

**[179]** J. Wu, F. Tang, Y. Li, M. Hu, H. Xue, S. Jameel, Z. Ge, Y. Xie, and I. Razzak, "TAGS: A Test-Time Generalist-Specialist Framework with Retrieval-Augmented Reasoning and Verification," in *Proc. Findings of ACL 2026*, pp. 15428–15445, 2026.
- Type / peer review: Peer-reviewed conference; study type: system paper
- Verification: **PARTIAL**; metadata via ACL Anthology PDF
- Full text inspected: Partial (substantial parts read)
- Numbers from: the version named in the metadata route above; published-version check: yes - Findings of ACL 2026 (arXiv 2505.18283)
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

**[180]** B. Al Jorf and F. E. Shamout, "When Teamwork Fails: A Structural Autopsy of Multi-Agent Failures in Multimodal Clinical Risk Prediction," in *Proc. ICML 2026 Workshop: Failure Modes in Agentic AI*, 2026.
- Type / peer review: Workshop poster (ICML 2026 workshop); peer review UNVERIFIED; study type: original empirical
- Verification: **ABSTRACT**; metadata via ICML 2026 virtual page
- Full text inspected: No (abstract/record only)
- Numbers from: the version named in the metadata route above; published-version check: workshop poster; OpenReview forum GYxEWKDVEq not opened
- UNVERIFIED fields / flags: none recorded beyond the global retraction caveat

## C. Sources recommended for dropping, retiring or qualifying

### C1. Drop (record not located; nothing may be cited)

| ID | First-pass description | Why it is dropped | What would reinstate it |
|---|---|---|---|
| [23] | "PACE", arXiv 2611.17610 (non-systematic synthesis of 9 studies, 516 configurations) | Title, authors and record not found by the source audit or the single-vs-multi stream; arXiv ID not indexed | The arXiv abstract page, read and logged |
| [30] | Abstention audit of biomedical fine-tuning, arXiv 2611.08780 | No title, authors or record found | The arXiv abstract page |
| [32] | Real-world ED triage cohort, PMC13795786 | PMC ID not resolvable; journal and title unknown | The PubMed/PMC record |
| [33] | ESI triage study, *J. Clin. Med.* 15(4):1512 | Record not found; DOI not resolved | The MDPI article page |

Consequences: the first pass's G4 (escalation) and G7 (compute confound) both cited these. G4 is re-based on [115], [116], [119] and the preprints [43], [118]; G7 no longer uses [23] (see `05_Research_Gaps_Reassessment.md`).

### C2. Retire duplicate IDs (matrix correction needed; see 09)

| Keep | Retire | Reason |
|---|---|---|
| [40] Bedi *et al.*, *JAMA* 2025 (DOI recorded) | [157] (same paper, no DOI recorded) | Duplicate entry created by two thematic streams |
| [175] Kapoor *et al.*, TMLR 2025 | [50] (arXiv version of the same paper) | Cite the peer-reviewed TMLR version |

### C3. Keep, but do not cite numbers (SECONDARY only, or no evaluation)

[73] (meta-analysis seen only on a blog), [117] (press release and a critique only), [159] (press release only), [143]–[146] (Saudi and Kuwaiti guidance seen only through law-firm or news reports in this stream), [114] (no quantitative evaluation), [5] (no content read).

### C4. Keep, with a qualification attached to every use

| ID | Qualification |
|---|---|
| [9] | Cite the npj version; bias-perturbation figures are preprint-only |
| [10] | All numbers come from arXiv v2; NEJM AI volume and issue unverified |
| [17] | Never attach preprint numbers (0.694, 0.543, 88.0%) to the *Nat. Commun.* reference; SourceCleanup figures UNVERIFIED |
| [25] | Preprint; n = 134; iso-call design, but the team used 1.8× the evaluation calls |
| [35] | Journal name unconfirmed; numbers from preprint abstracts |
| [58] | arXiv ID, year and one author missing — drop if not fixed |
| [59] | Author list missing — fix before citing |
| [60], [178] | Venue and peer-review status unverified |
| [62], [55] | Version conflicts (titles, authors, numbers) between streams — resolve before citing |
| [128] | Possible duplicate publication |
| [127] | Cureus (expedited review) — low assurance |

## D. Candidate additions from the V2 web run (NOT in the matrix; NOT verified)

The V2 key-findings file lists the leads below. None was checked by the structured streams, and the V2 file itself says to treat them "as leads to cross-check, not as verified fact". They have **no matrix ID**. The provisional labels V2-L1 … exist only so the team can track them; assign [181]+ only after a publisher or proceedings record has been read.

| Label | Lead as given by V2 | Why it may matter | Status |
|---|---|---|---|
| V2-L1 | C-Mind, neuro-symbolic KG + LLM for mental health (medRxiv/SSRN 7528492, 2026); "99.1% repeatable decisions; 100% auditable" | More hybrid prior art (G10) | Preprint; UNVERIFIED |
| V2-L2 | PainNS-Prove, chronic pain (ResearchGate; venue unverified) | Hybrid prior art (G10) | UNVERIFIED |
| V2-L3 | Systematic review of neuro-symbolic LLMs in clinical medicine, 21 studies (Research Square rs-8902022) | Would strengthen G10 positioning | Preprint; UNVERIFIED |
| V2-L4 | CPGPrompt (arXiv 2601.03475) | Guideline-as-prompt baseline; also cited inside [108] | Preprint; UNVERIFIED |
| V2-L5 | Guideline2Graph (CVPR 2026, pp. 6942–6951) | Guideline-to-graph conversion (pack construction) | UNVERIFIED |
| V2-L6 | ClinDet-Bench (arXiv 2602.22771) | Determinability, i.e. NEED_MORE_INFO (G3, G5) | Preprint; UNVERIFIED |
| V2-L7 | "When to stop asking" (arXiv 2610.25819) | Information sufficiency (G3) | Preprint; UNVERIFIED |
| V2-L8 | *npj Digit. Med.* 2026, doi 10.1038/s41746-026-02443-6: agent systems vs base LLMs, "only modest accuracy gains" | Medical G7 evidence | UNVERIFIED |
| V2-L9 | *Sci. Rep.* 2026, doi 10.1038/s41598-026-38019-3: authoritative-cue fragility; confidence unchanged (8.89 vs 8.84, P = .14) | G2/G3 | UNVERIFIED |
| V2-L10 | Gao *et al.*, *JAMIA Open* 8:ooae154, 2025: verbalized-confidence ECE 0.27–0.59 vs Raw+XGB 0.02–0.10 | G3 calibration | UNVERIFIED |
| V2-L11 | *J. Med. Syst.* 2026, doi 10.1007/s10916-026-02430-0: calibration of self-reported confidence | G3 | UNVERIFIED |
| V2-L12 | Conformal factuality control (arXiv 2609.38222): at a 95% target only 10.8% / 9.7% of responses non-empty | G3/G11: the coverage cost of guarantees | Preprint; UNVERIFIED |
| V2-L13 | UNDCS commentary, *npj Digit. Med.* 2026, doi 10.1038/s41746-026-02420-z | Context only (commentary) | UNVERIFIED |
| V2-L14 | MedHal (AACL-IJCNLP 2026) | Medical hallucination detection (G6b) | UNVERIFIED |
| V2-L15 | MedCalc-Bench label audit, arXiv 2603.02222 ("MedCalc-Bench Verified") | G12 label validity | Preprint; UNVERIFIED |
| V2-L16 | HealthBench commentary PMC12547120 (85.0% English) | Benchmark scope | Secondary; UNVERIFIED |
| V2-L17 | PMC11250741 (commentary calling the binding nature of SFDA MDS-G010 "unresolved") | Regulatory context | UNVERIFIED |
| V2-L18 | RAGTruth detector numbers (best response-level F1 78.7, fine-tuned Llama-2-13B; GPT-4-turbo prompt 63.4; span-level ≤ 52.7) | Would add numbers to [94] | V2 reports checking via ACL Anthology/arXiv; the RAG stream read only the abstract. UNVERIFIED until a table location is recorded |

## E. Version discipline: where each important number comes from

| ID | Number | Version it was verified in | May be attached to |
|---|---|---|---|
| [17] | ~30% of GPT-4o (Web Search) statements unsupported; 50–90% of responses not fully supported; 7 LLMs, 800 questions, ~58,000 pairs | *Nat. Commun.* abstract | the journal reference |
| [17] | GPT-4 (RAG) statement support 0.694 (30.6% unsupported); response support 0.543; verifier 88.0% vs inter-doctor 85.2% (284 pairs); 95.8% doctor agreement on 110 "unsupported" labels | arXiv 2402.02008 v1 (App. Table 4; §4.1.2) | the **preprint** only (5 LLMs, 1,200 questions) |
| [17] | SourceCleanup 34.7% (52/150) removed; 85.7% (84/98) repaired; 88.7%; 87.0% | Not verified (V2 report; published full text not read) | nothing yet |
| [6] | 2,400 cases; order effect up to 18 points; tools hallucinated "every two to five patients" (Results) or "up to once every two patients" (ED Fig. 6 caption) | Journal | the journal, quoting the location |
| [8] | 2,000 vignettes; GPT-4 0.820 → 0.627 | Journal | the journal |
| [9] | "below a tenth of the original accuracy"; Llama-3 +92% relative with a notebook tool | Journal abstract and arXiv | either |
| [9] | GPT-4 bias perturbations, max 4% / mean 1.5%; AgentClinic-MedQA n = 215 | arXiv v5 only | the preprint |
| [10] | 300 tasks; best 69.67% (query 85.33%, action 54.00%) | arXiv v2 only | the preprint (the journal is reported as "~70%" by Stanford HAI news) |
| [12] | 11.3% relative average drop (Initial → BASIC); +22.3% vs BASIC; +12.1% vs Initial; 51.2% of the gap closed | arXiv v3 = NeurIPS camera-ready | the NeurIPS reference |
| [14] | 37 evaluations; reasoning models 66% win rate; 15% lower cost | Journal abstract | the journal (arXiv v2 says 35 benchmarks and ~40% lower cost) |
| [15] | 1,047 test, 10,053 train, 55 calculators; GPT-4 one-shot CoT 50.91% | arXiv v4 | the NeurIPS reference only with "(arXiv v4)" stated; proceedings PDF not read |
| [18] | up to 4.2% (p < 0.05); 11.8% relative (71.8% → 80.3%) from moderator + MedRAG; 9.3 calls at N = 3 | arXiv v3 and proceedings abstract | the NeurIPS reference |
| [20] | MedChain-Agent 0.5200; AutoGen 0.4084; CoT 0.4189; single-agent RAG 0.4704; MDAgent+RAG 0.4190 | arXiv v2 Table 1 | the preprint |
| [24] | self-correction 66.7% at 6,170 tokens vs debate 60.7% at 17,401 tokens; zero-shot 57.3% | arXiv v1 | the preprint |
| [27] | confidence gap 0.6–5.4%; r = −0.40 (P = .001) **across models** | Journal full text | the journal |
| [28] | SC AUC 0.68–0.79 (embedding; poorly calibrated) and 0.66–0.74 (GPT annotation; well calibrated) | Journal abstract | the journal |
| [28] | per-model AUCs (e.g., GPT-4 0.79 / 0.71) | medRxiv v2 | the preprint |
| [29] | abstention precision 71.43%, recall 13.16% (AP subset) | arXiv v2 (partial read) | the preprint, until checked in the EACL version |
| [154] | 159 scenarios; 30/32 and 25/26 axes | Journal (RePEc record) | the journal (arXiv v1 says 149, 28/32, 24/26) |
| [53] vs [52] | MAC: 150 diseases, 3 doctor agents | Research Square preprint | the preprint only, never the npj paper |
| [99] | MedDEx 96.29 vs 83.17; 79.9% vs 59.5%; 2.0 vs 20.7 calls | arXiv 2610.15912 | the preprint |
| [106] | EndoGov accuracy 0.943; GPT-4o 0.460; GPT-4o + post-hoc rules 0.529 (C-LVR 0.0%); rules-only 0.800 | arXiv 2604.23802 | the preprint |
