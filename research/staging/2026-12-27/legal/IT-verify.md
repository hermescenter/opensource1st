# Italy (IT) — adversarial verification of countries/IT.json, 2026-12-28

Task verify-IT (issue #24). Verifier: Claude (Opus 5.5). Object: the rewrite of `countries/IT.json` of 2026-12-27 (report `IT-research.md`). Categories not touched.

Status: DONE (every instrument and source has a verdict). `last_verified` set to 2026-12-28; categories, status (agent-draft) and confidence (medium) unchanged.

Method: every URL in the file (23 instruments, data.json IT1-IT4, 37 new_sources; 41 unique URLs) re-opened with curl on 28/12 (all HTTP 200, at least 6 s between requests to the same host); text extracted with pdftotext or tag stripping and searched for each quoted article, figure and date. Two documents were checked partly in copies downloaded by the research task on 27/12 from the same official URLs: the Normattiva part 'commi 501-600' of L. 208/2015 Art. 1 (the URL shows commi 1-100 by default) and the ANAC Guidelines n. 8 PDF linked from the ANAC page.

## Instruments

| id | URL opened | verdict | note |
|---|---|---|---|
| IT-CAD-68 | yes | confirmed | Normattiva 28/12: 'Testo in vigore dal 27-1-2018'; paras 1 (a)-(f), 1-bis (a)-(c), 1-ter quoted correctly; paras 2, 2-bis, 4 repealed by D.Lgs. 179/2016 and para 3 by D.Lgs. 217/2017; para 1-bis still reads 'n. 50 del 2016'. |
| IT-CAD-69 | yes | confirmed | Normattiva 28/12: in force since 27-1-2018; paras 1, 2, 2-bis match. |
| IT-AGID-LG | yes | corrected | docs.italia page (2.3 Valutazione comparativa) and AgID PDF (IT16) re-opened 28/12. Phases, Fase 2.7 text ('documento (senza vincoli di forma) ... da conservare agli atti del procedimento'), TCO incl. migration cost, replacement of Circolare 63/2013 confirmed; Determinazione 115/2019 and the 115/2018 clerical-error note confirmed on IT14; GU notice confirmed on IT15; Consiglio di Stato opinion n. 2122/2017 confirmed only as reported in the A.G. 476 report (IT34). Corrected: addressees (section 1.4) also include port system authorities and independent authorities, not 'only' Art. 1(2) D.Lgs. 165/2001 bodies. |
| IT-AGID-ALL-E | yes | confirmed | docs.italia page re-opened 28/12; synoptic table matches, incl. 'No, ad eccezione del software creato per rendere possibile l'interoperabilità applicativa (ad esempio API)' for proprietary software. |
| IT-CAD-14BIS | yes | confirmed | Normattiva 28/12: in force since 17-7-2020; letters (a), (b), (f), (g) match (thresholds EUR 1,000,000 / 2,000,000 gross, 45 days, Arts. 16 and 17-bis L. 241/1990, copy to ANAC). No mention of Art. 68. |
| IT-AGID-CIRC-2-2022 | yes | corrected | AgID PDF re-opened 28/12. Title, date, update of CNIPA Circolare 55/2009, mandatory request, departure from non-binding opinions with reasons, 10-million strategic threshold from 1-1-2023 and Annex A point 3.2 confirmed (point 3.2 also asks why Consip instruments were not used). Corrected: 'adopted with Determinazione n. 302/2022' is not in the circular; the AgID page only lists that determination as a related document. 2023 figures (21 / 5) confirmed on IT18. |
| IT-CAD-71 | yes | confirmed | Normattiva 28/12: in force since 27-1-2018; para. 1 (30-day consultation, Garante, Conferenza unificata, effect on publication on the AgID site, notice in GU) and para. 1-ter match. |
| IT-CAD-17-18BIS | yes | corrected | Art. 18-bis in force since 30-6-2022 and Art. 17 since 2-3-2024 (both re-opened 28/12); Art. 17(1)(j-bis) and (1-quater) and Art. 18-bis(1)-(6) match. Precision added: the fine for failure to supply documents is the para. 5 fine reduced by half (para. 1), and para. 6 also covers Art. 13-bis(4). Arts. 68-69 indeed absent from the para. 5 list. |
| IT-CAD-2 | yes | confirmed | Normattiva 28/12: in force since 30-1-2025; paras 2(a)-(c) and 6 match. |
| IT-L208-2015-512 | yes | confirmed | URL returns 200 but shows Art. 1 commi 1-100 by default; paras 512, 513, 514-bis, 516, 517 read in the 'commi 501-600' part of the same Normattiva page (copy downloaded on 27/12 in the research task, re-read). All match. |
| IT-CCP-77 | yes | confirmed | Normattiva 28/12: Arts. 77 and 76 in force since 1-4-2023; Art. 77(1)-(2) optional (*possono*); Art. 76(1) reasons in first act and results of market consultations incl. European / extra-European markets; Art. 76(2)(b)(2)-(3) match. Art. 79 only refers to Annex II.5 (confirmed). |
| IT-CCP-19-30 | yes | confirmed | Normattiva 28/12: Art. 19 in force since 31-12-2024, Art. 30 since 1-4-2023; Art. 19(1), Art. 30(1), (2)(a)-(b), (5) match. |
| IT-CCP-226 | yes | corrected | Normattiva 28/12: paras 1 (repeal from 1 July 2023) and 5 match. Current wording of Art. 226 in force since 31-12-2024 (para. 3-bis added); citation updated. Para. 2 (D.Lgs. 50/2016 still applies to procedures under way) is cited in the citation but was not paraphrased; now paraphrased. |
| IT-DL179-33SEPTIES | yes | confirmed | Normattiva 28/12: in force since 1-1-2022; paras 1, 1-bis, 1-ter, 4 and 4-quinquies match (para. 1 scope: bodies of Art. 2(2)(a) and (c) CAD). |
| IT-ACN-CLOUD-2024 | yes | confirmed | ACN PDF re-opened 28/12: Art. 26 repeals AgID Determinazione 628/2021 and ACN determina 306/2022 and other acts; Art. 27(1) applies from 1 August 2024; annex IP.PO-01, IP.PO-02 and API backward compatibility (point 3_O) quoted correctly. Decree number 21007/24 of 27 June 2024 is not in the PDF; confirmed on the ACN page (IT28). |
| IT-L90-2024-14 | yes | confirmed | Normattiva 28/12: in force since 17-7-2024; paras 1 and 2(b)-(e) match (the 10 per cent cap applies under the most economically advantageous tender, para. 2(d)). |
| IT-L132-2025-5 | yes | confirmed | Normattiva 28/12: in force since 10-10-2025; Art. 5(1)(a) and (d) match. |
| IT-PT-2024-2026-AGG2026 | yes | corrected | DPCM PDF re-opened 28/12: issued under Art. 14-bis(2)(b) CAD, digitally signed by the delegated Under-Secretary on 04.09.2025; Art. 1(2) publication on DTD and AgID sites and GU notice confirmed. Plan text (IT37): 'sovranità digitale' sentence, CAD 'art. 7, 17, 23, 53, 54, 68, 69 e 71' among references, RA3.2.1 figures 135 / 8,045, targets 140 / 8,250 and 150 / 8,500 confirmed. Corrected: 'published by AgID on 22 October 2025' not found in any document; replaced by 'October 2025 (URL folder), day not verified'. |
| IT-ANAC-LG8 | yes | confirmed | ANAC page re-opened 28/12 (Delibera n. 950 of 13 September 2017; links to the guidelines PDF and the Consiglio di Stato opinion). PDF (downloaded 27/12, re-read): adopted under Art. 213(2) D.Lgs. 50/2016; 'Le stesse non hanno perciò carattere vincolante'; EC lock-in definition; sections 2.3 and 2.4; multi-sourcing, standards, cost of leaving vs medium-long-term benefits; security-based restrictions must be explained in detail. Only 'art. 68' hit is Art. 68(6) D.Lgs. 50/2016 (technical specifications), not the CAD: consistent with the file. |
| IT-AG476 | yes | corrected | Camera PDF re-opened 28/12 (arrival stamp 27 November 2026). Art. 6(1) (standard AgID model, publication under Art. 9 D.Lgs. 33/2013, letter (d) repealed, 'soluzioni', D.Lgs. 36/2023, cooperazione applicativa dropped, 'sicurezza informatica' and Art. 51-bis), Art. 6(2) new Art. 69(2-ter), Art. 1(17)(c) binding opinion above EUR 10 / 20 million, Art. 1(23) administrative-accounting liability and list changes, Art. 7 (15-day consultation, new para. 1-quater binding guidelines) all confirmed; report (IT34) confirms 2019 guidelines unchanged. Camera record (IT35) confirms assignment, deadlines 11 January 2027 / 20 December 2026 and sittings of 9, 15, 16, 22 December. Corrected: 'while the Government answers its questions on financial aspects' is not in the record and the bulletins were not read; removed. |
| IT-L167-2025-11 | yes | confirmed | Normattiva 28/12: Arts. 11 and 2 in force since 29-11-2025; Art. 11(1)-(3), Art. 2(2) (45 days, 60-day extension) and 2(3) match. Our reading on the extension is arithmetic: delegation expires 12 months after 29-11-2025, opinions due 45 days after 27-11-2026. |
| IT-CDC-REFERTO-2019 | yes | confirmed | Corte dei conti PDF re-opened 28/12 (20 MB): 'Referto in materia di informatica pubblica, Settembre - Ottobre 2019', approved on 3 October 2019. Confirmed: Circolare 63/2013 on the Art. 68 comparison and its replacement; local administrations 2009-2015: open source 54.1 per cent in 2015 ('about half'), 'per il software si attesta allo 0,8 per cento'; lock-in as effect of contractual rigidity. No Art. 68 compliance finding located (text search). |
| IT-AGID-DCD-260-2020 | yes | corrected | AgID PDF re-opened 28/12 (30 pages, text layer; same file as 27/12). Heading 'DETERMINAZIONE N. 260/2020', reports n. 9/2020 (5 Feb 2020) and n. 230/2021 (31 Jan 2021, protocol 1 Feb 2021), FUSS since 2005, announcement 29/11/19, CIG 8504117B58 awarded 14/12/2020, access replies with no comparison, Province's teaching-software argument (provincial laws 5/2008 and 11/2010), Centro di Competenza Riuso e Open Source view, 'fondate', thirty-day invitation and Arts. 21 and 55 D.Lgs. 165/2001 all confirmed. Corrected for neutrality (AGENTS.md rule 11): product and vendor names removed from the provision. |

## Sources (data.json IT1-IT4 and new_sources)

| id | URL opened | verdict | note |
|---|---|---|---|
| IT1 | yes | confirmed | data.json source; docs.italia CAD Art. 68 page opens (200), wording matches Normattiva (consolidated copy, not the official text). |
| IT2 | yes | confirmed | data.json source; English docs.italia version of guidelines section 2.3 opens (200), title 'Comparative assessment'. |
| IT3 | yes | confirmed | data.json source; same URL as IT-AGID-LG. |
| IT4 | yes | confirmed | data.json source; same URL as IT-AGID-ALL-E. |
| IT5 | yes | confirmed | Same URL as IT-CAD-68. |
| IT6 | yes | confirmed | docs.italia CAD Art. 69 consolidated copy opens (200), paras 1, 2, 2-bis match Normattiva; correctly labelled as a copy. |
| IT7 | yes | confirmed | Same URL as IT-AGID-DCD-260-2020. |
| IT8 | yes | confirmed | Same URL as IT-CAD-69. |
| IT9 | yes | confirmed | Same URL as IT-CAD-14BIS. |
| IT10 | yes | confirmed | Same URL as IT-CAD-71. |
| IT11 | yes | confirmed | Same URL as IT-CAD-17-18BIS. |
| IT12 | yes | confirmed | Normattiva CAD Art. 17, text in force since 2-3-2024; (1)(j-bis) and (1-quater) match. |
| IT13 | yes | confirmed | Same URL as IT-CAD-2. |
| IT14 | yes | confirmed | AgID transparency portal: 'Determinazione n. 115/2019 del 9 maggio 2019 - Adozione delle Linee Guida...', note on the clerical error 115/2018. |
| IT15 | yes | confirmed | Gazzetta Ufficiale: AgID communiqué 19A03233, GU Serie Generale n. 119 of 23-05-2019 (title and issue only, as stated). |
| IT16 | yes | confirmed | AgID PDF of the guidelines opens (200, 3.4 MB); sections 1.4, 2.5.7, 2.7 read. |
| IT17 | yes | confirmed | Same URL as IT-AGID-CIRC-2-2022. |
| IT18 | yes | confirmed | AgID page on opinions: 21 mandatory non-binding and 5 mandatory binding opinions in 2023; lists Circolare 2/2022 and Determinazione 302/2022. |
| IT19 | yes | confirmed | Same URL as IT-L208-2015-512. |
| IT20 | yes | confirmed | Same URL as IT-CCP-77. |
| IT21 | yes | confirmed | Normattiva D.Lgs. 36/2023 Art. 76, in force since 1-4-2023; para. 1 and 2(b) match. |
| IT22 | yes | confirmed | Normattiva D.Lgs. 36/2023 Art. 19, in force since 31-12-2024; para. 1 matches. |
| IT23 | yes | confirmed | Same URL as IT-CCP-19-30. |
| IT24 | yes | confirmed | Same URL as IT-CCP-226. |
| IT25 | yes | confirmed | Normattiva D.Lgs. 36/2023 Art. 79: 'Le specifiche tecniche sono definite e disciplinate dall'allegato II.5.' |
| IT26 | yes | confirmed | Same URL as IT-DL179-33SEPTIES. |
| IT27 | yes | confirmed | Same URL as IT-ACN-CLOUD-2024. |
| IT28 | yes | confirmed | ACN page: adopted by Decreto Direttoriale n. 21007/24 of 27 June 2024, applicable from 1 August 2024. |
| IT29 | yes | confirmed | Same URL as IT-L90-2024-14. |
| IT30 | yes | confirmed | Same URL as IT-L132-2025-5. |
| IT31 | yes | confirmed | Same URL as IT-L167-2025-11. |
| IT32 | yes | confirmed | Normattiva L. 167/2025 Art. 2, in force since 29-11-2025; para. 2 (45 days, 60-day extension) matches. |
| IT33 | yes | confirmed | Same URL as IT-AG476. |
| IT34 | yes | confirmed | Camera PDF of explanatory and technical reports opens (200); passages on Consiglio di Stato opinion n. 2122/2017 and on Determinazione 115/2019 read. |
| IT35 | yes | confirmed | Camera record opens (200), 'Aggiornata alle ore 06:30:17 del giorno 28/12/2026'; transmission 27 November 2026 under Arts. 2(2) and 11 L. 167/2025, announced 1 December 2026, assignments and sittings as stated. |
| IT36 | yes | confirmed | Same URL as IT-PT-2024-2026-AGG2026. |
| IT37 | yes | confirmed | docs.italia PDF of the plan, 2026 update, opens (200); passages above read. |
| IT38 | yes | confirmed | Same URL as IT-ANAC-LG8. |
| IT39 | yes | confirmed | Same URL as IT-CDC-REFERTO-2019. |
| IT40 | yes | confirmed | AgID page: 'Dati aggiornati al 6 novembre 2023'; thematic categories of the listed reports: Identità digitale, Comunicazione mediante le tecnologie dell'informazione, Pagamenti con modalità informatiche, Uso delle tecnologie, Altro, N/A; none for software acquisition. Yearly totals 2018-2020 also shown. |
| IT41 | yes | confirmed | AgID PDF: 'DETERMINA DG n. 0000292 - 27-11-2023'; recital that AgID carried out an Art. 68 technical-economic comparison 'fra soluzioni in riuso di software sviluppato per conto di altre pubbliche amministrazioni'. |

## Analysis claims corrected

1. `scope_and_addressees` (and IT-AGID-LG provision, open question on Art. 2(2)(b)-(c)): the guidelines do not name 'only' the administrations of Art. 1(2) D.Lgs. 165/2001; section 1.4 also names port system authorities and the independent administrative authorities. Public-service operators and controlled companies are indeed not named.
2. `summary`: 'the reasons are kept on file, not published' overstated the guidelines, which require keeping the document on file and simply impose no publication duty; now 'kept on file and need not be published'.
3. `interplay_with_procurement_law`: 'the usual route for single-supplier software' was an unsupported empirical claim; replaced by what Art. 76(2)(b) says, and Art. 76(3) (no reasonable alternative, no artificial narrowing) added from the Normattiva text (also added to IT-CCP-77).
4. `practice_and_evidence`: 'One enforcement case is published' changed to 'One published enforcement case was found', since the AgID page of invitations returned 403 and other cases cannot be excluded (research gap, not absence).
5. `practice_and_evidence`: the A.G. 476 report does not present publication as 'the answer' to missing data; it says the standard model and publication build on assessments already mandatory. Reworded.

Instrument-level corrections (details in the table): IT-CAD-17-18BIS (half fine for missing documents, Art. 13-bis(4) in para. 6), IT-CCP-226 (current wording since 31-12-2024, para. 2 paraphrased), IT-AGID-CIRC-2-2022 (adopting act not stated in the circular), IT-PT-2024-2026-AGG2026 (22 October 2025 publication date unsupported), IT-AG476 (unsupported reason for Budget Committee adjournment removed), IT-AGID-DCD-260-2020 (vendor and product names removed, AGENTS.md rule 11).

Checked and left as is: absence of case law, of published assessments and of a Senate check are all worded as research gaps; the binding qualification of the AgID guidelines is reasoned from Arts. 68(1-ter), 71 and 18-bis(1) CAD and the Consiglio di Stato opinion is reported only through the A.G. 476 report (opinion itself unread, already in open_questions); no other vendor or product named; schema fields all present and valid JSON.

Totals: 23 instruments (16 confirmed, 7 corrected, 0 unverifiable); 41 sources IT1-IT41 (41 confirmed); 5 analysis claims corrected.
