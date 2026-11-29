# 17 Stage 2 Quality Control Report

**Method.** `qc_stage2.py` reads deliverables 10–16 and workbook 12 from disk, independently of the scripts that built them. It checks them against the approved Stage 1 workbook and the raw search log (`searches.jsonl`). A second check ran during the searches: `chk.py` confirmed that every screened position of every query was given exactly one decision.

**Limitation of this QC.** The checks were written and run by the same agent that produced the work. No separate human or agent reviewed it. A spot check by the team is recommended (§4).

## 1. Automated checks (final run)

| Check | Result | Detail |
|---|---|---|
| IDs [1]-[180] unchanged and in order | PASS |  |
| New IDs are [181]-[206], consecutive, unique | PASS | ['[181]', '[182]', '[183]']...['[206]'] |
| Frozen original sheet still present | PASS |  |
| No new source duplicates an identifier in [1]-[180] | PASS | [] |
| No new source duplicates a title in [1]-[180] | PASS | [] |
| Every change to an existing row is in the Stage 2 change log | PASS | [] |
| All rows use protocol verification labels | PASS | set() |
| No abstract-only new source labelled VERIFIED | PASS | [] |
| arXiv-only new sources are not labelled peer-reviewed | PASS | [] |
| Every new numeric finding carries location | version | status | PASS | [] |
| All IDs cited in 11, 13-16 exist and are not retired/dropped | PASS | {} |
| Every new ID is described in 11 | PASS | [] |
| Every decimal figure / ratio in 13-14 appears in 11 or the workbook | PASS | [] |
| Every search has date, exact query and the count shown | PASS | [] |
| Screened total in 10 matches the log | PASS | 1420 |
| Failed searches are logged as failures with reasons | PASS | ['GS1-FAIL', 'AC1-FAIL'] |
| Scopus recorded as not searched | PASS |  |
| No unsupported novelty, deployment or replacement claims | PASS | [] |
| No Chapter 2 prose (no 2.1-2.4 section drafting) | PASS |  |
| Contrary evidence retained in G7 (supports-MAS sources cited) | PASS |  |
| Stage 3 renumbering recorded (18/19/20) | PASS |  |

Result: **21/21 PASS**.

## 2. Errors found and corrected during Stage 2 (concrete examples)

1. **External register errors.** Four of the register's seven "likely new" candidates already existed:
   - MedQAbstain = [31];
   - Knowing When to Abstain = [29];
   - Tran & Kiela = [22];
   - the JAMA review = [40].
   The addendum also attributes the JAMA review to "Li et al." when the first author is Bedi, and the register's Year cell held 0.9995. Each became an update to the existing ID, not a new ID.
2. **[17] figures.** The addendum says the SourceCleanup figures were "withdrawn". They were unverified, not withdrawn, and are now located in the journal Results.
   The addendum also describes 95.8% as agreement on "a sample of 110 pairs". The text gives 95.8% as doctors' agreement with the verifier's "unsupported" labels, and 105 of 110 pairs as a separate count (95.5%). Both are now recorded, and they are not merged.
3. **False duplicate flags from the in-browser deduplication.**
   - A 24-character title-prefix match flagged unrelated papers as CAND-Liu (PM2 #86, PM4 #99, PM6 #24), as [139] (GS2 #23, #37), as [100] (PM5 #42, #49) and as [74/91] (PM5 #48).
   - Within-stage flags in PM3 (#11, #21) were also prefix collisions.
   - All of them were screened by hand and the collisions documented.
4. **Unaccounted positions.** The accounting check found PM1 #73 and PM3 #16 without a decision. Both were classified before logging was finalised.
5. **Empty first fetch.** The first Agweyu PubMed fetch returned empty fields because the page had not finished loading. It was re-fetched with a wait before any data were recorded.
6. **Formatting.** The final QC flagged "137/200" (written "137 of 200" in the source record) and a year range "2025/26" in 13. Both were corrected and QC re-run.
7. **Version mixing avoided.**
   - [9]: the journal counts (260 / 749 / 23 biases) were not merged with the arXiv v5 counts.
   - [187]: the JAMIA version and arXiv 2512.04207 are recorded as one source with a version note.
   - [205]: the WoS journal record and arXiv v2 are kept distinct within the record.

## 3. Protocol QC checklist (Stage 2 prompt §10)

| Requirement | Status |
|---|---|
| All new sources checked against existing IDs | Done (identifier and title checks; §1) |
| No duplicate sources added | Done |
| No existing IDs changed | Done |
| Preprints and published papers distinguished | Done (peer-review column; arXiv-only rows never labelled peer-reviewed; author-stated acceptances marked UNVERIFIED) |
| Every important number has a location or a warning | Done for [181]–[206] (abstract-level locations) and for [17] (section-level). Locations for the 110 Stage 1 rows are still pending (Stage 3) |
| Peer review not assumed | Venue-based labels read "per venue record; not independently verified" |
| Search counts genuine | Done: on-screen counts only. The check 1,420 = 46 + 128 + 1,079 + 167 holds |
| Database access limits documented | Done (10 §1; 16 §1) |
| Contradictory and negative evidence kept | Done: [187], [188], [200], [205], [206] (pro-MAS); [182], [195] (null outcomes) |
| Multi-agent comparison methodologically fair | Done (13 §1 columns: same backbone / budget matched) |
| Hybrid prior art investigated | Done (13 §2; candidate pool still to verify) |
| Novelty language defensible | Done (QC language check; G10′ wording) |
| Not represented as deployed or validated | Done (15 §7) |
| No Chapter 2 prose | Done |

## 4. Known weaknesses (not errors, but limits on how far QC can vouch)

- Screening was single-reviewer and at title level. Title-level exclusions (E2) could miss studies whose comparative design shows only in the abstract.
- Not all searches reached the planned depth: WoS WS2 and WS3, and ACM AC2 (16, A4–A5).
- New sources were verified at abstract level only.
- **Recommended team spot check:** re-screen 20 randomly chosen E2 exclusions from PM1, IE1 and WS1, and compare against 3 rows of workbook 12 using the URLs given.
