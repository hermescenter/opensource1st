# Rechnungshof Rheinland-Pfalz (DE) — audit-observatory research, 2026-12-27

Issue #23 (regional audit bodies), follow-up of #21. Agent research run (Claude subagent), not reviewed by a person. Consulted 2026-12-27.

## The body and how to search it

- Official name: **Rechnungshof Rheinland-Pfalz** (seat in Speyer). The task label "Landesrechnungshof Rheinland-Pfalz" is the generic term. Website: https://rechnungshof.rlp.de/
- Mandate (page "Aufgaben", https://rechnungshof.rlp.de/ueber-den-rechnungshof/aufgaben): budget and financial management of the Land with its special funds and enterprises, Land grants used by third parties, the Land's shareholdings, and also the municipalities and associations of municipalities. The municipal audit is the difference from most other German Land courts of audit and produces a second yearly report.
- Publications: https://rechnungshof.rlp.de/veroeffentlichungen
  - **Jahresbericht** (yearly report to the Landtag). One PDF per year back to 1996; from 2018 also one web page and one PDF per contribution, with links to the Landtag follow-up papers.
  - **Kommunalbericht** (yearly municipal report). One PDF per year back to 1997; from 2017 one web page per contribution.
  - "Weitere Berichte und Gutachten" (advisory opinions; none on IT) and the joint papers of the German courts of audit.
- Search: https://rechnungshof.rlp.de/suche (TYPO3 Solr, plain GET: `/suche?tx_solr[q]=<term>`). **It indexes the web pages only, not the PDFs**, so it finds only what is in the short page summaries of 2018-2026 and nothing for earlier years. "Open Source" gives 2 hits (the privacy notice and one unrelated page), "Cloud" none, "Lizenzen" 2, "Microsoft" 1, "LDI" 4, "Software" 28, "Wirtschaftlichkeitsuntersuchung" 37.
- Because the site search is that shallow, the method was: download the full yearly PDFs, convert with pdftotext and search the text locally. All 30 PDFs were text PDFs; nothing needed OCR. The site answered every request; 5 seconds or more were kept between requests. No PDF was larger than 30 MB.
- Channel for the public: https://rechnungshof.rlp.de/service/buergereingaben (hints on possible financially relevant irregularities in the Land or municipal administration, in writing, by e-mail or contact form; the court has no duty to act on them).

## Corpus and queries

Full text read by machine: Jahresbericht 2012 to 2026 (15 volumes) and Kommunalbericht 2012 to 2026 (15 volumes), plus the joint "IT-Mindestanforderungen 2025".

Keyword patterns (case-insensitive, counted per page): open source / Open-Source / quelloffen / freie Software / Linux / LibreOffice / OpenOffice · Lizenz* · Herstellerabhängig* / Anbieterabhängig* / Lock-in / digitale Souveränität · Cloud · Software / Fachverfahren / IT-Verfahren / Eigenentwicklung / Eigenprogrammierung · Landesbetrieb Daten und Information / LDI · Microsoft / SAP / Oracle · Nachnutz* / Einer für Alle / EfA · Wirtschaftlichkeitsuntersuchung · Inhouse / IT-Dienstleister / Dataport / KommWis / Zweckverband · Standardsoftware / Marktlösung / marktgängig / Markterkundung · Lernplattform / Schulcampus / Moodle.

Site search queries: Open Source, Software, Lizenzen, Lizenz, Wirtschaftlichkeitsuntersuchung, Cloud, LDI, Microsoft.

## Already recorded for this body

Nothing. The body is in `audit/data/institutions.jsonl` (inst-47c307f655fc) without cases, and no DE candidate in `audit/review/new_case_candidates.jsonl` comes from it.

## What was found: 9 candidates (each read on the primary PDF)

| Year | Document | Why it matters | Open source in the text |
|---|---|---|---|
| 2026 | Jahresbericht 2026, Nr. 6, Umsetzung des Onlinezugangsgesetzes | No economic-efficiency study meeting § 7(2) LHO at any time (estimates EUR 43m to 155m); dependence on external consultants; platform awarded to a municipal IT provider, more than EUR 12m, one Land service on it; reusable solutions first for municipalities | none |
| 2026 | Kommunalbericht 2026, Nr. 2, Verwaltungsdigitalisierung in Kommunen | Licences paid for software never used (EUR 32,000), EUR 120,000 for software not used to any benefit; compatibility must be checked in planning | none |
| 2021 | Jahresbericht 2021, Nr. 10, Einführung der E-Akte | Economic-efficiency studies (EUR 15.8m and EUR 103m) incomplete and unusable for cost control; consultant effort not verifiable | none |
| 2017 | Jahresbericht 2017, Nr. 24, Förderung von Kindertagesstätten, Tz. 2.7 | Programming contracts awarded directly, twice, to the same provider above the limits, no economic-efficiency study, no overall IT plan | none |
| 2015 | Jahresbericht 2015, Nr. 20, Dokumentenmanagementsysteme | Unused licences (1,800 workplaces planned, 80 in use); incomplete economic-efficiency study; EUR 224,000 to migrate files between two ministries' systems | none |
| 2015 | Kommunalbericht 2015, Nr. 4, Informationstechnik bei Landkreisen und Städten | In-house programming (EUR 152,000) with no comparison against market software; make-or-buy comparison required | none |
| 2014 | Jahresbericht 2014, Nr. 24, Landesforsten, Tz. 2.1 | No economic-efficiency study; estimate EUR 250,000, cost almost EUR 1.3m; EU tender avoided | none |
| 2014 | Jahresbericht 2014, Nr. 25, Programm PAUL, Tz. 2.2 | IT system and yearly maintenance (more than EUR 2.03m) awarded without EU tender or market exploration; a cheaper offer passed over | none |
| 2013 | Jahresbericht 2013, Nr. 12, Polizeiliche Bußgeldstellen | Services of the Land's own IT operator without a current contract; a district halved its cost by changing provider | none |

Candidate IDs are derived from the `url` field exactly as written (including `#page=`). Page locators are PDF page numbers of the file linked, with the printed page in brackets. For 2026 (annual report, Nr. 6) and 2021 the URL is the single-contribution PDF; for the others it is the full yearly volume.

## What was not found

- **No text of this court, 2012-2026, mentions open source, free software, Linux or a free office suite.** The pattern has zero hits in all 30 volumes. There is therefore no comparison of open-source and proprietary options, no audit of an open-source adoption and no audit of a return to proprietary software by this body in the period.
- No audit of cloud use, of digital sovereignty or of dependence on a software vendor as such ("Cloud" appears once in 15 annual reports, in passing; "Herstellerabhängigkeit", "Lock-in" and "digitale Souveränität" never). Dependence appears only as dependence on external consultants (OZG 2026).
- No audit of the Land's IT operator (Landesbetrieb Daten und Information) as an organisation, of its direct awards or of its prices; it appears only inside other audits (2013, 2021, 2022, 2026).
- No audit of the Land's licence management or of its framework agreements with large software vendors. Unused licences appear in the 2015 document-management audit and in the 2026 municipal report.

## Seen and not recorded

- Jahresbericht 2022, Nr. 8 (SAP systems of the Land property enterprise): IT security only (updates missing since 2015, authorisations, live data in the development system); nothing on cost, licences or choice of product.
- Jahresbericht 2021, Nr. 6 and Nr. 7 (personnel-management system authorisations, travel-expenses portal): security and staffing.
- Jahresbericht 2019, Nr. 10 (mobile devices): mainly security; one relevant line (201 device types from 16 manufacturers, no common product strategy based on an economic-efficiency study). Too thin for a software precedent.
- Jahresbericht 2014, Nr. 26 (servers in the Land administration): consolidation and virtualisation of hardware (more than 740 servers can be saved), not software choice.
- Jahresbericht 2012, audit of the Land surveying office: one sentence that there was neither an overall IT plan nor economic-efficiency studies for IT projects, inside a staffing audit.
- Jahresbericht 2023, Nr. 13 (university medical centre): recommendation to buy licences for tendering and billing software; Jahresbericht 2018 (state colleges): software bought and not used, one line, no amount.
- Joint paper of the German courts of audit "IT-Mindestanforderungen 2025" (hosted at https://rechnungshof.rlp.de/fileadmin/rechnungshof/Rechnungshoefe_Bund_und_Laender_sowie_EURORAI/2025-05_IT-Mindestanforderungen.pdf): asks to avoid product and vendor dependence ("Lock-In" effects) and dependence on externals, and treats digital sovereignty. It is a common audit standard of all the courts, not a finding of this body, so it is not a candidate here; the 2026 OZG audit cites its No. 8.2.

## What could not be read

Nothing was blocked. Not opened: annual reports before 2012 (outside the period), the Landtag follow-up papers linked from the contribution pages (dokumente.landtag.rlp.de), and audit letters to individual municipalities, which the court does not publish on its site.

## Open item of #23 for this body

Question: does this regional body have precedents on pre-purchase evaluation of software, and any that compare open source with proprietary software?

- Pre-purchase evaluation: **yes, answered.** Six of the nine candidates turn on a missing or deficient economic-efficiency study before an IT purchase or build (2014 Landesforsten, 2015 document management, 2015 municipal IT, 2017 day-care applications, 2021 e-file, 2026 OZG), always under § 7(2) of the Land budget code; the 2015 municipal report states the make-or-buy comparison in general terms.
- Open source against proprietary: **answered in the negative for 2012-2026** on the full text of both report series. It stays open only for what is not published: the individual audit letters, and the reports before 2012.


## Verification

Verifier run 2026-12-28 (adversarial, Claude). One line per record.

- cand-14eefd0e3368 (2026, Jahresbericht 2026, Nr. 6 – Umsetzung des Onlinezugangsgeset): confirmed - Read in the single-contribution PDF text: all five amounts, locators (PDF p.5/9/11/12/13 = printed 123/127/129/130/131), 7 of 8 management posts, 14 municipalities, 3 ministries, EfA/reusable-solutions recommendation match; zero open-source hits.
- cand-da51707cf007 (2026, Kommunalbericht 2026, Nr. 2 – Verwaltungsdigitalisierung in ): confirmed - Read in KB2026 text: EUR 32,000 licences (PDF p.68), EUR 120,000 building-management software (PDF p.73), 2019 updates, KGSt 2017, 'eklatant' breach of economy principle all match; no open-source hit.
- cand-783b5a78a909 (2021, Jahresbericht 2021, Nr. 10 – Einführung der E-Akte in der La): confirmed - Single-contribution PDF text: EUR 15.8m, 103m, 280,000, 6,500/7,300 person-days, 196 authorities, 20,500 workplaces and locators (PDF p.3/4/5 = printed 115/116/117) match; no open-source or product-choice discussion.
- cand-3f52410abe77 (2017, Jahresbericht 2017, Nr. 24 – Förderung von Kindertagesstätte): confirmed - Annual report 2017 text, Tz. 2.7 (PDF p.194-195, printed 192-193): EUR 332,000, 47,000, 102,000, oral direct awards 2007/2013, no overall IT plan, ministry undertakings match; no open-source mention.
- cand-fc2adb2ec074 (2015, Jahresbericht 2015, Nr. 20 – Einsatz von Dokumentenmanagemen): confirmed - JB2015 text (PDF p.171-175, printed 169-173): DOKMA study 2007, 1,800 vs 80 DOMEA workplaces, Hessen 50,000/4,300, Berlin 450/180, 90,000 objects EUR 224,000, 24,000 workplaces EUR 26m, locators match; no open-source mention.
- cand-5589a2d261d8 (2015, Kommunalbericht 2015, Nr. 4 – Einsatz der Informationstechni): confirmed - KB2015 text: Tz. 9 on PDF p.102 (printed 101): EUR 152,000, 31 programs, market-solution comparison; EUR 70m budgeted on PDF p.86 (printed 85); 11+4+4 bodies; helpdesk/inventory/virtualisation items present; no open-source mention.
- cand-a87fd8d09a29 (2014, Jahresbericht 2014, Nr. 24 – Liegenschaften des Landesbetrie): confirmed - JB2014 Nr. 24 Tz. 2.1 (PDF p.199-200, printed 198-199): EUR 250,000/150,000 estimate, 795,000 + 460,000, almost 1.3m (>400 %), restricted tender above EUR 200,000 threshold, Jan 2006 vs Feb 2009 match; no open-source mention. Findings table wording 'EU tender avoided' is an interpretation: text says restricted tender where an EU-wide one was required.
- cand-658487d6f78a (2014, Jahresbericht 2014, Nr. 25 – Umsetzung des Programms Agrarwi): confirmed - JB2014 Nr. 25 Tz. 2.2 (PDF p.206, printed 205): EUR 2,031,000, threshold 200,000 / 48 months maintenance, no award memo, offer at least EUR 80,000 cheaper, EUR 798,000 EAFRD repayment match; no open-source mention.
- cand-d74615a2c8de (2013, Jahresbericht 2013, Nr. 12 – Polizeiliche Bußgeldstellen): confirmed - JB2013 Nr. 12 (PDF p.114-115, printed 113-114): EUR 927,000 avoidable staff cost, about EUR 77,000 a year without current contract, about EUR 10,000 halved by a district changing provider, ministry tender statements match; no open-source mention.

All body.json URLs and the 9 PDF URLs return HTTP 200 (checked 2026-12-28). No duplicate of audit/data/audit_cases.jsonl or audit/review/new_case_candidates.jsonl (no rechnungshof.rlp.de URL in either). No personal names in the records.
