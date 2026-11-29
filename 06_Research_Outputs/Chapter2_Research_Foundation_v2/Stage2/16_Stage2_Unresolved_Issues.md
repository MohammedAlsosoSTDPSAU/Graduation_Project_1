# 16 Stage 2 Unresolved Issues

## 1. Access limits and deviations from the approved plan

| # | Issue | Effect | Action needed |
|---|---|---|---|
| A1 | **Scopus is not available through SDL** (not among the 76 databases in the SDL A–Z list, checked 29 Nov 2026) | Logged as "Not searched — access unavailable" | Team: ask the PSAU library about Scopus access, or accept and report the limitation |
| A2 | **Google Scholar CAPTCHA.** One protocol search was blocked (HTTP 429). It worked after the user solved the check. Claude does not solve CAPTCHAs | 4 Scholar searches completed; Scholar results are personalised and not exactly reproducible | None. The limitation is recorded |
| A3 | **Public ACM DL blocked by Cloudflare** (HTTP 403) | Searched through the SDL proxy instead (AC2) | None |
| A4 | **WoS virtual list.** WS1 screened 93 of the planned 100; WS2 42 of 100 (267 results); WS3 43 of 100 (102 results) | **Deviation from decision C** (100 per database) | Re-run WS2 and WS3 and screen positions 43–100, or accept the shortfall (Stage 3 or the team) |
| A5 | **ACM AC2 screened 50, not 100** (broad AllField query; 34 of 50 off-topic) | Deviation from decision C | Optionally re-run with title/abstract fields |
| A6 | **SDL's own discovery search (EDS) not run** | SDL used only as the gateway to WoS and ACM | Optional: run the WS1–WS3 terms in SDL advanced search |
| A7 | **PubMed showed a reCAPTCHA once** during verification. It cleared later | One DOI lookup moved to the publisher page | None |
| A8 | **NeurIPS proceedings page did not load** (twice) | [19] DOI 10.52202/085713-4851 is UNVERIFIED | Stage 3 |
| A9 | **Crossref deferred** (decision E) | No retraction or correction checks for [181]–[206] or the updated IDs | Before Stage 3 closes, Crossref will probably be needed for batch retraction checks. Requesting it now, per decision E |

## 2. Missing evidence

| # | Item | Why it matters |
|---|---|---|
| M1 | **143 shortlisted records not yet verified** (candidate pool, workbook 12). Most important: CliCARE, TRAG, MAGDA, evidence-graded authorisation, GC-DPG, Ucdal & Ekingen, MAP, Almasoud, Artemenko, Zhou (single-reference benchmarks), Vladika | Several could weaken the G10′ absence claim or add G7 evidence |
| M2 | **All 26 new sources were read at abstract level** | Budget, model and compute details needed for G7 are often only in the full text |
| M3 | **No medical study matched on tokens, tools and retrieval was found** | Central to G7. Still provisional (A1, A4) |
| M4 | **Tool identity and site overlap between [156] and [182]** | Affects how independent the Kenyan evidence is |
| M5 | **[17]: 95.8% vs 105/110 (95.5%)** | Report both. Do not merge |
| M6 | **[10] journal figures; [29] and [31] numbers; [9] GPT-4 bias figures** | Core-source checks (Stage 3) |
| M7 | **Official texts: SDAIA AI Ethics Principles (official URL), National AI RMF (official PDF)** | G13 / D8. The SFDA MDS-G010 official page *was* confirmed ([138]) |
| M8 | **Han & Choi [205] journal**: venue quality and full text not checked | Weak positive MAS evidence |

## 3. Decisions needed

| # | Decision | Who | Recommendation |
|---|---|---|---|
| D-S2-1 | Accept change proposals CP1–CP5 (15 §8), including baselines P-B1 (rules-only) and P-B2 (self-consistency at equal tokens) | Team, then supervisor | Accept. Both follow from the evidence ([184], [200]) |
| D-S2-2 | Equal total tokens as the primary matching rule (Stage 1 D4) | Team / supervisor | Accept |
| D-S2-3 | Whether to close A4/A5 (WoS/ACM depth) before Stage 3 | User | Optional. Overlap with PubMed was high in WS3 (28 of 43), which suggests few new finds |
| D-S2-4 | Enable Crossref for Stage 3 retraction checks (A9) | User | Enable it before Stage 3 |
| D-S2-5 | Whether to verify the top 11 candidates from the pool in Stage 3 or in a Stage 2 follow-up | User | Stage 3 (they are core to G10′) |
| Existing D1–D9 | 09 §5 and the Stage 3 register (renumbered **19_Team_Decision_Register.md**) | Team / supervisor | Unchanged |

## 4. Stage 3 file numbering (decision B, applied)

The Stage 3 outputs are now:
- **18_Core_Source_Verification_Report.md**
- **19_Team_Decision_Register.md**
- **20_Final_Research_Closure_Report.md**

They replace the numbers 11, 12 and 13 given in the Research Closure Protocol. The progress log uses the new numbers.
