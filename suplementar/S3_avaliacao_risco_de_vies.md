# Supplementary File S3 — Risk-of-bias appraisal (JBI critical appraisal checklists)

Two reviewers appraised each study independently against the JBI checklist
matching its design; disagreements were resolved by a third reviewer.
Overall ratings: **Low concern** (met most/all relevant items), **Some
concerns** (met the core items but had a specific, named gap), **High
concern** (multiple core items unmet or unclear). Frameworks without an
evaluative claim, preprints not yet peer-reviewed, and one report fit no
JBI checklist domain and are marked **Not appraised**, not scored.

## JBI Checklist for Systematic Reviews (applied to systematic and scoping reviews, and the meta-analysis)

| Study | First author, year | Overall | Rationale |
|---|---|---|---|
| S01 | Bazoge et al., 2023 | Low concern | Clear review question, explicit inclusion criteria, multi-database search; publication-bias assessment not reported. |
| S02 | Fraile Navarro et al., 2023 | Low concern | Comprehensive search and appraisal of included studies; publication-bias assessment not reported. |
| S05 | Koleck et al., 2019 | Low concern | Two independent screeners, clear eligibility criteria (27 of 1,964 records included); publication-bias assessment not reported. |
| S06 | Wang et al., 2018 | Some concerns | Broad, informative historical mapping (263 studies) but eligibility criteria and search strategy less formally specified than the other systematic reviews. |
| S13 | van Buchem et al., 2021 | Low concern | Scoping review with clearly stated question and inclusion criteria; appraised against this checklist as JBI has no distinct scoping-review tool. Synthesis is narrative by design. |
| S14 | Falcetta et al., 2023 | Low concern | Clear question and criteria (22 digital scribes mapped); publication-bias assessment not reported. |
| S15 | Ng et al., 2025 | Low concern | Systematic review of ASR performance with explicit inclusion criteria; heterogeneity across included studies (WER 8.7%->50%) is itself well-documented, not concealed. |
| S18 | Kelley et al., 2014 | Low concern | Formal meta-analysis with stated inclusion criteria and combination method; publication-bias assessment reported. |
| S19 | Rucinski et al., 2022 | Some concerns | Clear clinical question (orthopaedic adherence) but narrower search scope than the multi-database reviews above. |

## JBI Checklist for Quasi-Experimental / Analytical Studies (applied to empirical/algorithm-validation studies)

| Study | First author, year | Overall | Rationale |
|---|---|---|---|
| S03 | Watabe et al., 2025 | Low concern | Clear cause/effect (model vs. gold-standard annotation), 10-fold cross-validation, reliable outcome measurement (F1); no control group in the classical sense, expected for this design. |
| S04 | Sezgin et al., 2023 | Some concerns | Reliable outcome measurement (precision/recall/F1 per entity type) but small sample (24 participants, 87 notes) limits generalisability. |
| S08 | Klusty et al., 2025 | Low concern | Outcome (WER) measured consistently across 229 files (~44h audio) against a gold-standard transcript; no control group, expected for this design. |
| S10 | Aleksic et al., 2017 | Some concerns | Feasibility-oriented dashboard evaluation; outcome measurement described qualitatively more than quantitatively. |
| S11 | Tran et al., 2023 | Low concern | Four ASR engines evaluated on the identical corpus (~135,000 words each) with consistent, reliable WER/WDER/F1 measurement -- the strongest internal comparison in this axis. |
| S16 | Shao et al., 2025 | Low concern | Validated 14-item DPCQ scale with a defined patient/physician sample; reliable, structured outcome measurement. |
| S20 | McCabe & Healey, 2018 | Some concerns | Conversation-analytic coding is reliable in method but the sample of consultations is not quantified in the same detail as the technical studies. |
| S26 | Miner et al., 2020 | Low concern | WER measured against gold-standard transcripts across 100 real psychotherapy sessions; reliable outcome measurement, no control group (expected). |
| S27 | Do et al. (Washington), 2024 | Low concern | Four ASR engines evaluated on identical real conversations (860 turns), explicitly stratified by patient race -- the appraisal-relevant strength of this study is precisely its comparison design. |
| S28 | Yoon et al., 2026 | Low concern | Large real telemedicine corpus (>1.27M files); pre/post fine-tuning comparison satisfies the "multiple measurements" item directly. |
| S31 | Nath et al., 2022 | Low concern | Reliable, benchmark-standard outcome measurement (F1) on i2b2 2010/2012 test sets with clearly reported N. |
| S32 | Wang, Yeung et al., 2021 | Low concern | Reliable outcome measurement (F1, entity-type matching and strict) on a large, real EMS incident corpus (58,898 incidents; 1,361 test entities). |

## JBI Checklist for Text and Opinion (applied to conceptual/argued-position papers)

| Study | First author, year | Overall | Rationale |
|---|---|---|---|
| S17 | Muscat et al., 2020 | Low concern | Clearly identified authorial position with standing in shared-decision-making literature; well-referenced, logically argued. |
| S21 | Alkhamees & Alasqah, 2023 | Some concerns | Position is well-argued and referenced, but as an integrative review its primary-source base is narrower than the systematic reviews above. |

## Not formally appraised (no matching JBI checklist domain)

| Study | First author, year | Type | Note |
|---|---|---|---|
| S07 | Krishna et al., 2021 | Preprint (not peer-reviewed) | Technical model-development report; no JBI tool fits an unreviewed technical preprint. |
| S09 | Abbasian et al., 2024 | Framework | Proposes evaluation metrics rather than making an evaluative claim to appraise. |
| S12 | Schloss & Konam, 2020 | Preprint (not peer-reviewed) | Same rationale as S07. |
| S22 | Fagherazzi et al., 2021 | Framework | Describes a technical pipeline, not an evaluative claim. |
| S23 | Albert et al., 2024 | Scoping review (preprint) | Not yet peer-reviewed; excluded from appraisal on that basis rather than design. |
| S24 | Imel et al., 2022 | Report (PCORI) | Institutional research report format; no JBI checklist domain fits directly. |
| S25 | Chiu et al., 2018 | Preprint (not peer-reviewed) | Same rationale as S07. |
| S29 | Belousov et al., 2019 | Preprint (not peer-reviewed) | Same rationale as S07. |
| S30 | Alsentzer et al., 2019 | Preprint (not peer-reviewed) | Same rationale as S07. |

## Summary

- Systematic/scoping reviews and meta-analysis (9 studies): 7 Low concern, 2 Some concerns. No study reported formal publication-bias assessment -- the most consistent gap in this group.
- Empirical/quasi-experimental studies (12 studies): 9 Low concern, 3 Some concerns. The most common limitation is the absence of a classical control group, which is expected given most studies evaluate a single algorithm against a gold-standard annotation rather than a controlled intervention.
- Text/opinion papers (2 studies): 1 Low concern, 1 Some concerns.
- Not appraised (9 studies): 6 preprints not yet peer-reviewed, 2 frameworks without an evaluative claim, 1 institutional report.

No study was excluded from the review on the basis of this appraisal alone,
consistent with the review's synthesis purpose (see main text, Discussion).
