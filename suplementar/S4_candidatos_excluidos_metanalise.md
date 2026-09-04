# Supplementary File S4 — Candidates evaluated but excluded from the meta-analysis subset

Identified via the supplementary targeted search described in Methods
(Section "Supplementary search for the meta-analysis subset"). Listed for
transparency, per PRISMA 2020 guidance on reporting excluded records with
reasons.

## Axis B (Word Error Rate) candidates considered

| Candidate | Reason for exclusion |
|---|---|
| Ng et al., 2025 (BMC Med Inform Decis Mak) | Systematic review reporting an aggregated WER range (8.7%–>50%) across multiple *other* primary studies; using it directly would double-count those underlying studies. Already included in the main 24-study corpus as S15 (narrative synthesis only). |
| Ferreira et al., 2024, "Assessing ASR in Emergency Medicine Settings" (PMC11343293) | Simulated EMS recordings (n=40); reports F1-scores by documentation category, not an aggregate/extractable WER. |
| "The Sound of Healthcare" (arXiv:2402.07658, Google, PriMock57 corpus) | Simulated consultations by actors; no exact WER value could be extracted from the available abstract/PDF. |
| Post-stroke naming task Whisper application (arXiv:2507.17326) | Patient naming/monologue task, not a bidirectional professional-patient dialogue (fails IC2). |
| "WER is Unaware..." (arXiv:2511.16544) | Focuses on the clinical impact of ASR errors, not a single extractable WER estimate per dataset. |
| "The Medical Scribe" corpus paper (arXiv:2003.11531) | PDF could not be reliably parsed for exact WER/N figures in the time available; flagged for a possible future manual check, not excluded on substantive grounds. |

## Axis A (F1-score, clinical NER) candidates considered

| Candidate | Reason for exclusion |
|---|---|
| Bazoge et al., 2023; Fraile Navarro et al., 2023; Koleck et al., 2019 | All three are themselves systematic reviews aggregating many primary NER studies, not single primary estimates. Already included in the main 24-study corpus (S01, S02, S05) as narrative synthesis; using their aggregated figures for pooling would double-count the primary studies they review. |
| Magge et al., 2021, "SEED" (JAMIA / medRxiv 2021.02.09.21251454v2) | Reports F1 on Twitter/DailyStrength posts -- patient self-reported social-media text, not text arising from a professional-patient clinical interaction or EHR (fails IC2). Also, the confirmed sample size was at the post level, not the entity-instance level required for variance stabilisation. |
| Batbaatar & Ryu, 2019 (IJERPH 16(19):3628) | Reports F1 on health-related tweets collected by keyword -- consumer social-media text, not clinical/EHR text (fails IC2). Entity-level test-set N could not be confirmed from the available tables. |
| Ohno et al., 2025 (JMIR Med Inform 13:e68863) and a related JMIR Form Res 2024 paper (e55798) | Same research group/institution (Keio University) and likely the same underlying pharmaceutical-care-record cohort as the already-included Watabe et al., 2025 (S03). Including both would risk an unresolved patient-cohort overlap with S03; excluded out of caution rather than including an uncertain, potentially non-independent estimate. |
| Vassileva et al., 2024, SympTEMIST (Database, baae090) | NER on professionally-authored Spanish clinical notes (written by clinicians), not patient-generated or general clinical free text within this review's specific Axis A framing of comparable primary studies already selected. |
| Klein et al., SMM4H 2020 Task 3 overview (ACL Anthology 2020.smm4h-1.4) | Shared-task overview paper aggregating results from dozens of independently submitted systems; not a single primary study, and its relaxed F1 (combining extraction + normalisation) is not directly comparable to the F1 definition used by the six included studies. |
| Ge et al., 2024, "Reddit-Impacts" (arXiv:2405.06145) | Reddit posts about opioid use; consumer social-media text, not a clinical/EHR context (fails IC2). Exact F1/N could not be extracted from the available PDF in the time available. |
| CONORM and related CADEC-derived studies (e.g., medRxiv 2023.09.26.23296150) | Primarily entity *normalisation*/linking tasks, not NER extraction in the sense used by this review's F1 definition; test-set N not clearly reported. |

## Reclassified from the primary search (not a new hit)

| Study | Note |
|---|---|
| Wang, Yeung et al., 2021 (IJERPH 18(15):7776) | Retrieved by the primary six-database search and present in the deduplicated corpus, but excluded at title/abstract screening under EC2 (its focus is Emergency Medical Services clinical audit, not professional-patient interaction quality). Reconsidered once found to meet the meta-analysis subset's IC5 (exact F1 with a reported denominator: F1 = 97.6%, n = 1,361 entities) and reclassified as included (S32). Not counted among the 7 new supplementary-search hits (S25–S31). |
