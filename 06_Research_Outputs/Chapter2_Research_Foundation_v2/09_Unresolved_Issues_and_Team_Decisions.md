# 09 Unresolved Issues and Team Decisions

**Chapter 2 research foundation, version 2.** Prepared 27–29 November 2026. This file separates what is still uncertain, inaccessible or awaiting a decision from what the other files establish. It ends with the executive summary required by the protocol (§16) and the result of the final quality-control check. It is not a Chapter 2 draft.

IDs are those of `04_Evidence_Matrix.xlsx`; **(pre)** marks a preprint.

## 1. Items that remain UNVERIFIED (must not be used as fact)

### 1.1 Whole sources

| ID | Problem | Action |
|---|---|---|
| [23], [30], [32], [33] | Records not located | Drop unless the record is supplied (03, §C1) |
| [5] | Metadata index-level only; no content read | Read before citing anything |
| [58] | arXiv ID, year and one author missing | Fix or drop |
| [59] | Author list not captured | Fix before citing |
| [73], [117], [159] | SECONDARY only | Cite only as "reported"; no numbers |
| [143]–[146] | Saudi/Kuwaiti guidance seen only via law-firm or news reports | Cite as reported context; seek official texts |
| V2-L1 … V2-L18 | V2 leads, not in the matrix | Verify before assigning IDs [181]+ (03, §D) |

### 1.2 Specific numbers and fields

- **[17] SourceCheckup.** SourceCleanup 34.7% (52/150) and V2's 85.7% (84/98) repaired; 88.7% verifier agreement in the published version; 87.0% for Claude Sonnet 3.5. Published full text (PMC12003634) not read.
- **[28] Savage.** ECE values (figure-only; figure number differs between versions); PMID not re-checked; full author list (V2 lead).
- **[26] MetaMedQA.** All per-model numbers, including GPT-4o ≈ 73%; article number 642 seen only on a dataset card.
- **[1] Kawamoto.** 48/71 systems; 95% CI 56–78%.
- **[2] van der Sijs.** 27% overdose-alert override; 2.3/2.5/6% adverse events.
- **[9] AgentClinic.** Volume and article number (V2: 9:499); MIMIC-IV n = 200; whether preprint bias figures survive in the journal.
- **[10] MedAgentBench.** NEJM AI volume and issue; PMID 42932685; all numbers are from arXiv v2.
- **[11] Goh.** "6 cases".
- **[12] MediQ.** Proceedings DOI and pages.
- **[13] HealthBench.** Licence of the **data** (the code is MIT).
- **[15] MedCalc-Bench.** Licence ambiguity; train-set count (paper 10,053 vs README 10,543/1,100 per V2); numbers from arXiv v4, not the proceedings PDF.
- **[16] MIRAGE.** 7,663 / 41 / up to 18% not re-read in the audit.
- **[29] MedAbstain.** Whether the arXiv v2 figures (71.43% / 13.16%) match the EACL version.
- **[35].** Journal name.
- **[3].** Print page range.
- **[19], [21].** Proceedings pages and DOIs.
- **[27] Omar.** V2-only per-model figures.
- **Retraction status** of every source except [3] and [28].

## 2. Evidence that could not be accessed

| Resource | What was lost | Consequence |
|---|---|---|
| Scopus, Web of Science, IEEE Xplore, ACM DL full text, SDL | No systematic search | Every absence claim (G5, G7 medical arm, G10′ (i)–(v), G13) stays "not found in the searches performed" |
| PubMed/PMC | 25 of 62 targeted entries blocked; V2 E-utilities failed | Several full texts unread ([1], [4], [17] published, [26], [40], [52], PMC-hosted Saudi studies) |
| Crossref, OpenAlex, Semantic Scholar APIs; Scholar Sidekick | No DOI batch check; no retraction checks | DOIs rest on publisher or index pages |
| nature.com (several streams) | [26], [95], [96], [117] full texts | Abstract-level or secondary numbers only |
| Official SDAIA site | AI Ethics Principles, NAIRMF, draft RAI Policy texts | Secondary only; date conflict for NAIRMF unresolved |
| V2 query strings | W1–W18 not in the key-findings file | V2 run not reproducible from the inputs supplied |

## 3. Corrections needed in `04_Evidence_Matrix.xlsx`

The matrix was not rebuilt. These rows need correction before it is used for drafting.

| Row(s) | Correction |
|---|---|
| [40] / [157] | Duplicate (Bedi *et al.*, *JAMA* 2025). Keep [40]; mark [157] retired. |
| [50] / [175] | Duplicate (Kapoor *et al.*). Keep [175] (TMLR); mark [50] retired. |
| [1]–[4], [147]–[149] | Research Theme reads "LLM clinical reasoning (single model)"; change to "Classical CDSS". |
| [5], [20], [23], [25], [27], [30]–[35], [37] | Research Theme is empty; assign a theme (or "Dropped" for [23], [30], [32], [33]). |
| [1] | Internal contradiction: Key Verified Findings marks "30 of 32 (94%)" VERIFIED, while the appended extraction says "'94%' NOT verified". The source audit read the abstract; keep VERIFIED and delete the extraction remark. |
| [17] | Separate journal and preprint numbers explicitly in Key Verified Findings; mark 34.7% and 88.7% UNVERIFIED. |
| [29] | Some extraction text still calls it a preprint; the publication type (EACL 2026) is correct. |
| [55] | First-author conflict (Shao vs Tang); title differs in v2 PDF. |
| [58], [114] | Year empty; [59] authors empty. |
| [62] | Author list and headline numbers differ between streams (likely different arXiv versions). |
| [143] | "SECONDARY ONLY" conflicts with Chapter 1 ref. [22] (Arabic first edition read in full via a mirror copy). Record the edition actually read. |
| [178] | Publication type "Peer-reviewed journal" should be "status UNVERIFIED" until the publisher page is checked. |
| [60], [120], [180] | Peer-review status unverified; label accordingly. |
| [23], [30], [32], [33] | Mark "Dropped — record not located". |
| New rows | Add V2 leads only after verification, as [181]+. |

## 4. Unresolved conflicts between sources or streams

- [17]: published SourceCleanup and verifier figures (V2 vs structured audit) — read the published Results.
- [62] MedAgentAudit: two different sets of numbers and authors.
- [65] Optimization Paradox: "multi-agent generally better" (process metrics) vs no significant diagnostic advantage. Keep both, labelled by outcome.
- [145] NAIRMF: April 2026 vs 14 July 2026.
- [9]: 24 vs 23 biases (inside the preprint, or between versions).
- Chapter 1 §1.1.4 describes Ke *et al.* [51] as "top two candidates in up to 76% of 80 runs"; the clinical-MAS notes describe 61/80 (76%) as "final accuracy". Check against the JMIR full text.
- [128]: possible duplicate publication (JMIR 2025 and Frontiers 2026).

## 5. Decisions for the team and supervisor

| # | Decision | Options | What the literature implies |
|---|---|---|---|
| **D1** | Target clinical presentation and test-set source | Constructed guideline-anchored vignettes (Chapter 1 default); add an optional MIMIC-IV-Ext-CDM arm | Constructed set is necessary (G5). A MIMIC arm needs credentialing and local models [36], [37]. |
| **D2** | Model deployment | API vs local open-weight model | If any MIMIC data is used, local models are the low-risk default under PhysioNet rules. Otherwise API is acceptable, but the same snapshot must be fixed for all arms. |
| **D3** | Labelling protocol | Who writes status and claim labels; independence from pack rules; κ target; clinician review sample | G12: independent labels and κ are needed; circular labels inflate hybrid results [106], [110]. |
| **D4** | Compute-matching rule | Equal tokens (recommended primary) vs equal calls; budget levels | Equal calls ≠ equal tokens [24], [25]; sweep at least two budgets [168]; include a sampling-and-voting arm [88], [166]. |
| **D5** | Adopt the RQ refinements and extra baselines (07, §4–§5) | Rules-only baseline; sampling-and-voting arm; removed vs repaired; pre-specified perturbation families; two-sided status metrics | All are literature-driven; none changes the project's scope. |
| **D6** | Wording of the contribution and completion of the search | Adopt G10′; run the prepared Scopus/WoS/IEEE/ACM/SDL/Google Scholar searches (02, §7) and record PRISMA counts | G10 novelty is not supported. Seminar 2.2 names Google Scholar/SDL, neither searched directly. |
| D7 | Preprint policy for Chapter 2 | Allow labelled preprints as "emerging evidence" vs peer-reviewed only for key claims | G7 and G10′ rely partly on preprints; a policy avoids inconsistency. |
| D8 | SDAIA source | Which edition of the AI Ethics Principles is cited | Resolve [143] vs Chapter 1 ref. [22]. |
| D9 | Optional subsection 2.1.7 | Keep as a short subsection, or fold into 2.1.3 and 2.4.3 | Either is acceptable (08). |

---

## 6. Executive summary (protocol §16)

**1. Is the evidence base now sufficiently reliable to begin drafting Chapter 2?**
Partly. 2.1.1–2.1.5, 2.2 and 2.3 can be drafted now, using the version rules in 03, §E. Three things are not yet sufficient:
- 2.1.6 (hybrid designs) rests mostly on 2025–2026 preprints and an unsearched IEEE/ACM space.
- 2.1.7 depends on secondary SDAIA sources.
- The Seminar's "Google Scholar / SDL" comparison has not been done directly.

The search remains a targeted web-based search, not a systematic database search, and must be described that way.

**2. Which research gaps are strongest?**
- G7 (multi-agent advantage unestablished under matched baselines — strongly supported that the question is open).
- G3 (abstention and overconfidence — strongly supported).
- G6a (citation ≠ support — strongly supported).

The strongest gaps the project actually addresses are G7 and the narrowed G10′, supported by G4′, G6b, G11 and G2′.

**3. Which gaps should be removed or narrowed?**
- Removed: **G10** as a novelty claim (at least ten prior hybrid systems; replaced by G10′).
- Merged: **G8** into G5.
- Narrowed: **G2** (to status-level stability), **G4** (to bidirectional error; its first-pass sources were unlocatable), **G5** (to a methodological requirement) and **G6** (split; the 34.7% figure withdrawn).
- Contextual only: **G1** and **G9**.

**4. What is the most defensible research contribution?**
A controlled, safety-oriented evaluation of an established hybrid deterministic–LLM design, extended with multi-status outputs, missing-value robustness and claim-to-source verification. It is evaluated against rules-only and tool-, retrieval- and token-matched single-agent baselines, using labels independent of the rules, and a null multi-agent result is an acceptable outcome. At GP1 the contribution is the verified foundation, the positioning and a pre-specified evaluation protocol, not any empirical result.

**5. What methodological decisions must the team settle before drafting?**
D1–D6 above:
- presentation and test-set source;
- API vs local model;
- labelling protocol and κ target;
- token-based compute matching and budget levels;
- adoption of the rules-only and sampling baselines and the RQ refinements;
- G10′ wording and running the prepared database searches.

**6. What evidence remains inaccessible or unverified?**
- Scopus, WoS, IEEE Xplore, ACM full text and SDL were never searched.
- PubMed/PMC was often blocked; Crossref, OpenAlex, Semantic Scholar and Scholar Sidekick were unavailable; retraction status is unchecked for 37 of 39 first-pass sources and all new ones.
- Four first-pass sources were not located.
- The published SourceCheckup figures are unverified.
- Several per-model and ECE numbers are unverified.
- The official SDAIA texts were not reached.
- All V2-only leads and the V2 query strings are unavailable.

## 7. Final quality-control check (protocol §16)

| Check | Result | Note |
|---|---|---|
| Are all official Chapter 2 headings preserved? | **Yes** | 2.1–2.4 exactly as in Seminar.pdf (08) |
| Were the existing 39 sources audited? | **Yes** | All 39 (03, §A; 01, §2.3) |
| Are new sources genuinely relevant? | **Mostly** | 141 new IDs mapped to themes and gaps; two duplicates; a few marginal (e.g., [58], [146]) flagged |
| Are publication statuses verified? | **Partly** | Labelled for all 180; some index-level only; [60], [120], [178], [180] UNVERIFIED |
| Are important numerical claims traceable? | **Mostly** | Version and location recorded for key numbers (03, §E); some numbers unverified (§1.2) |
| Are preprints clearly labelled? | **Yes** | "Preprint — NOT peer-reviewed" in 03; "(pre)" in 05–08 |
| Are database access limitations honestly documented? | **Yes** | 02, §1; prepared queries labelled "PREPARED, NOT EXECUTED"; no hit counts invented |
| Were the missing research themes investigated? | **Yes, partly** | Hybrid, verification, uncertainty, escalation, Saudi/GCC, benchmarks — by web search only |
| Were all ten research gaps reassessed? | **Yes** | G1–G10, plus G11–G13 (05) |
| Were unsupported novelty claims removed? | **Yes** | G10 removed; absence claims worded as "not found" |
| Is the single- vs multi-agent comparison methodologically fair? | **Specified, not yet implemented** | Requirements and baselines in 06, §12 and 07; the matching rule awaits D4 |
| Does the evidence justify the research direction? | **Yes, for the narrowed direction** | It justifies a safety-oriented, matched-baseline evaluation; it does not justify expecting multi-agent superiority |
| Are unresolved decisions separated from established findings? | **Yes** | This file; findings tagged [E]/[G]/[M]/[I] in 01, 05–07 |
