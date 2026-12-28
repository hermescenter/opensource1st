# Cyprus (CY) — adversarial verification, 2026-12-28

Task verify-CY (issue #24). Verifier: Claude (Opus 5.5). File checked: `countries/CY.json` as rewritten on 2026-12-27 (report `CY-research.md`). Status: complete. Every instrument and source has a verdict.

Method: every URL was requested again on 2026-12-28 with a browser User-Agent (6 s spacing). The documents' text was then checked against the copies the research agent downloaded on 2026-12-27 (same byte sizes as served today), under `scratchpad/ultra/legal-CY/dl/`, to avoid downloading them again. cylaw.org still returns HTTP 403, so the two CyLaw consolidations could only be checked in the Internet Archive copies. `categories` and `confidence` (medium) were left unchanged: the corrections are minor and confidence is already limited by the unofficial consolidations and the missing Council of Ministers decision.

## Instruments

| id | URL opened | Verdict | Note |
|---|---|---|---|
| CY-73-2016 | yes (Treasury page live 200; text read from the archived CyLaw consolidation and Gazette scan already downloaded on 27/12) | confirmed | Title, Gazette Suppl. I(I) No. 4565 of 28.4.2016, amendments 205(I)/2020, 74(I)/2022, 113(I)/2025 (CyLaw history list) confirmed. Art. 2 (Γενικό Λογιστήριο = Competent Authority), 29(2)(β)(ii)-(iii) with proviso, 37(1)-(2) optional 'δύνανται', 38(4) report under art. 84, 39(1)(α) second proviso on IP transfer, 39(2), 40 labels, 41 test reports, 67, 68, 72(1)(β) 50 % cap, 84(1), 95(1) all match the text. |
| CY-CLOUD-POLICY-2026 | yes (page and PDF live; PDF text read from the 27/12 download, same size) | confirmed | Version table: 0.3 'Final Version' 2026-02-10; page dated 03/04/2026, PDF titled 'Παράρτημα Ι'. Sections 1.2 (Cloud First, TDC exemption, Openness, Design for Openness, multi-cloud, Design for Portability), 2.3 ('binding rules'), 3.1-3.2, 5.1 (TCO, 'without proprietary restrictions'), 5.2 (G-Cloud first, justifications retained for audit, Data Act MCTs/SCCs 'where feasible'), 5.3 ('sufficient rationale', DMRID approval), 5.4 (exit plan, non-proprietary formats, penalties), 11.2 checked. Zero hits for 'open source'. in_force_from left null is correct. |
| CY-EGIF-2 | yes (page and PDF live; text read from the 27/12 download) | confirmed | v2.0 dated 13 July 2017, DITS; page dated 20/08/2025. Principle 8 (reuse 'examined by priority', OSS experience sharing, data portability 'of paramount importance'), principle 10 (OSS 'reasonable alternative', no 'monopoly' dependence), section 6.7 Recommendation 15, 10.1 (interoperability study in contractor obligations), 11.1 ('mandatory for all government organisations' and 'suggested that the eGIF becomes mandatory after a short trial period'), 11.2 (checks at design, implementation, final acceptance; no go-live without conformance) all match. Soft-law classification is a cautious reading, stated as such. |
| CY-14-2020 | no (live cylaw.org 403 on 28/12); archived consolidation of 23.5.2024 read from the 27/12 download | confirmed | Arts. 3(α),(γ), 4(2) (transfer of DITS and Department of Electronic Communications 'from 1 March 2020'), 6(3)(δ) (circulars and instructions), 12 (regulations), 14 (in force 1 March 2020) and the 95(I)/2023 amendment all match the archived text. Official Gazette not opened (stated in the provision). |
| CY-CM-78837-2015 | yes (cited through the 2020 audit report; the decision itself not published) | confirmed | Report: decision 78.837 of 13.5.2015 set up the Board; projects of EUR 300,000 and above submitted for approval on a three-year action plan (pp. 15, 31, Annex 2.1); abolished by Council of Ministers decision of 10.6.2020, competences to the Deputy Ministry (pp. 15, 31-32). STD-902 diagram with bands ≥5M and ≥50M, EU co-financing and social value in Annex 2.1. The provision already says the decision is known only second-hand; status 'repealed' is reasonable. |
| CY-AUDIT-TYP-01-2020 | yes (206 PDF live; text read from the 27/12 download) | confirmed | Title, number ΤΥΠ/01/2020 and date 24 July 2020 confirmed; audit period June 2018-January 2020; 'dependence on the contractor'; ~78 % by number and EUR 115 million / 94 % by value; negotiated procedure 'τυγχάνει κατάχρησης'; no adequate market research, cost-benefit study or analysis of alternatives in any sampled case; Board approved projects without prior comparative evaluation and prioritisation (p. 15); recommendations on open technologies/protocols, comparison of all scenarios, whole-life cost thresholds, contract duration on expected life; acting head of DITS replied that open technologies are in some cases not appropriate (e.g. security). Art. 29(2)(β)(ii) reference confirmed. |
| CY-AUDIT-EE-EY-07-2026 | yes (206 PDF live; text read from the 27/12 download) | corrected | Number, title, date 24 February 2026, audited body confirmed; 1.1.5 (interoperability as reason for exemption, could be a tender term), 1.2/1.2.1 (no cost estimate), 1.6 (dependence on same third parties; source-code delivery clause as positive point), section 4 recommendations 1-3 confirmed. Corrected: Annex III holds the audited body's verbatim reply letters, not a 'disagreement'; contract amount clarified (EUR 1.7 million total, up to EUR 1.5 million from Cyprus). |

## new_sources

| id | URL opened | Verdict | Note |
|---|---|---|---|
| CY1 | no (live cylaw.org 403 on 28/12); archived copy read | confirmed | Title honestly says unofficial consolidation read via Internet Archive; content matches. |
| CY2 | yes (206 PDF) | corrected | Secondary, labelled as such. It says 'many of the Cypriot digital strategy reports do not explicitly address the use of OSS' and lists some that do (e.g. space strategy); the analysis overstated this as 'no explicit reference ... in the national digital strategies' and was corrected. |
| CY3 | yes (200) | confirmed | Treasury legislative framework page lists N.73(I)/2016 with a 'consolidated edition' file (documents/97). |
| CY4 | yes (206 PDF via web.archive.org) | confirmed | First page reads 'N. 73(I)/2016, Ε.Ε. Παρ. Ι(Ι), Αρ. 4565, 28.4.2016'. |
| CY5 | yes (200) | confirmed | Page dated 03/04/2026 with PDF and the two supplementary Word files. |
| CY6 | yes (206 PDF) | confirmed | As above. |
| CY7 | yes (206 docx) | confirmed | Contains CCoE, Architecture Board, FS903 Feasibility Study, templates 'derived from the GOV IT Project Lifecycle (DITS, STD-105)'. |
| CY8 | yes (206 docx) | confirmed | Openness and vendor lock-in principles present (keyword check only, as the research report says). |
| CY9 | yes (206 PDF) | confirmed | As above. |
| CY10 | no (403 live); archived copy read | confirmed | Title honestly states it was read via the Internet Archive. |
| CY11 | yes (206 PDF) | confirmed | As CY-AUDIT-TYP-01-2020. |
| CY12 | yes (206 PDF) | confirmed | As CY-AUDIT-EE-EY-07-2026. |
| CY13 | yes (200) | confirmed | Lists ΓΛ/ΑΑΔΣ 053-119 (24 items) and ΚΕΑΑ 01-21; no title on software or ICT. |
| CY14 | yes (200) | corrected | Page dated 29/06/2026 (not cited before); attached file named 'Στρατηγικό Σχέδιο 2026 2028_25062026'. National Cloud Policy, G-Cloud and Enterprise Architecture Office (ΕΑΟ) confirmed; no hit for 'ανοικτ'. Title made precise. |
| CY15 | yes (200) | confirmed | Index of award decisions of the Deputy Ministry, DITS and the Department of Electronic Communications, years 2019-2026; individual files not opened (as stated). |
| CY16 | yes (200) | confirmed | Secondary (press). States the Cloud Policy was 'approved by the Council of Ministers in March 2026'; correctly labelled secondary in the file. |

## Analysis claims corrected

1. `practice_and_evidence`: the OSOR 2024 report (secondary) was cited as finding "no explicit reference to open source in the national digital strategies". It actually says "many of the Cypriot digital strategy reports do not explicitly address the use of OSS" and lists some that do (e.g. the space strategy). Reworded.
2. `scope_and_addressees`: "the Department of Information Technology Services plans, procures and manages most government systems on behalf of the line departments" went beyond the source. Reworded to what the 2020 audit report says (sections 1-2): it is the government body responsible for ICT in the public sector, runs the tenders for ICT projects intended for government departments and manages the contracts.
3. `oversight_and_enforcement`: the Cloud Technical Design Committee and the Cloud Centre of Excellence were both attributed to Cloud Policy 2.2. Section 2.2 names only the Deputy Ministry, the Committee appears in 1.2, and the Centre of Excellence and Architecture Board appear only in 'Cloud Controls and Governance'. Citations fixed.
4. `oversight_and_enforcement`: "Review of award decisions lies with the Tender Review Authority and the Administrative Court" had no source in the file. It is now tied to the review-procedures law 104(I)/2010, which is listed on the Treasury page, and the text says this law was not opened. "Administrative Court" became "the courts".
5. Instrument `CY-AUDIT-EE-EY-07-2026`: "the audited body's disagreement is annexed" became "reply letters reproduced verbatim in Annex III". The amount is now given as EUR 1.7 million in total, of which up to EUR 1.5 million is paid by Cyprus.
6. Source `CY14`: the title now gives the page date (29.6.2026) and the real file name ("2026 2028").

## Claims checked and kept

- All articles of Law 73(I)/2016 quoted (2, 29, 37-41, 67, 68, 72, 84, 95) and the comparison table with Directive 2014/24/EU in `interplay_with_procurement_law`.
- Law 14(I)/2020, arts. 3, 4(2), 6(3)(δ), 12 and 14 (in force 1.3.2020).
- Cloud Policy, every section quoted (1.2, 2.3, 3.1-3.2, 5.1-5.4, 11.2). The claims that it does not mention open source and gives no publication duty are confirmed: no hit for "open source", and justifications are "retained for audit and governance purposes".
- eGIF v2.0, principles 8 and 10, Recommendation 15 (section 6.7), sections 10.1, 11.1 and 11.2. The internal tension in 11.1 ("mandatory" yet "suggested ... after a short trial period") is quoted correctly.
- Audit report ΤΥΠ/01/2020: all figures, findings, recommendations and the reply on open technologies. The Board decision 78.837 (13.5.2015, EUR 300,000, abolished on 10.6.2020) is known only from this report, as the file says.
- Absences are worded as research gaps (sub-national level, case law, approval procedure after 2020). No vendor or product is promoted. Cloudflare and Azure appear only as technical notes on access failures. The schema enums are valid.

## Not verified (already in open_questions, unchanged)

The Council of Ministers decision approving the Cloud Policy (the press report is confirmed only as secondary), the Official Gazette texts and the amending laws, the Digital Strategy PDF (image-only), the Tender Review Authority decisions, and municipal sources. No new research was done, in line with the session rules.
