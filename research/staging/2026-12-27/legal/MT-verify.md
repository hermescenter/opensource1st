# Malta (MT) — adversarial verification of countries/MT.json, 2026-12-28

Task verify-MT (issue #24). Verifier: Claude (Opus 5.5). Object: the rewrite of `countries/MT.json` of 2026-12-27 (report `MT-research.md`). Categories not touched.

Status: complete. Every instrument and source has a verdict.

Method: mita.gov.mt and nao.gov.mt answer HTTP 403 and web.archive.org answered 503 on 2026-12-28, so the copies of the same official files (Internet Archive captures) that the research run downloaded on 27/12 into the scratchpad were re-read in full with pdftotext; their type was checked (real PDFs vs error pages). Live hosts that answer (legislation.mt, mdia.gov.mt, maltadigitali.mt, itu.int, interoperable-europe.ec.europa.eu, faolex.fao.org) were re-requested once each. No new research.

Totals: instruments 9 (confirmed 3, corrected 5, unverifiable 1); sources 18 (confirmed 15, corrected 1, unverifiable 2). Confidence kept at medium. Categories untouched. No vendor or product named in the file. Schema fields and enumerations conform to research/COUNTRY-SCHEMA.md; JSON validated.

## Instruments

| id | URL opened | verdict | note |
|---|---|---|---|
| MT-GMICT-P0097 | yes (live 403 on 28/12; archive capture 20261212075509 returned 503 on 28/12, so the copy of that capture downloaded on 27/12 was re-read) | corrected | Title, reference, v3.0, publication and effective 18 July 2019, issuing authority MITA, 4 pages, statements 1-12 and deviation clause all match. One overstatement fixed: statement 2 does not say no-cost software 'must meet' the Free Software Definition; it says organisations 'shall consider such software that is in line with' it (excluding patches, updates and software under commercial agreements). |
| MT-GMICT-P0067 | yes (live 403 not retried; archive capture 20261219212116 returned 503 on 28/12, copy downloaded 27/12 re-read) | corrected | v4.0, published and effective 8 January 2026, issued by the Principal Permanent Secretary, 6 pages, 20 statements; statements 2-10 and 12 quoted correctly. Qualification added: statement 10 (architecture documentation) is limited to 'critical services'. The number GMICT R 0004 is not in the policy text (it names only the 'Deviation from GMICT Policy Procedure'); now said so. |
| MT-GMICT-P0121 | yes (archive capture 20250420185856, copy downloaded 27/12 re-read; v5.0/v6 files: only Wayback error pages and a Cloudflare 1016 error in the 27/12 downloads) | corrected | v4.0, 10 June 2020, MITA, 5 pages; statements 1-3 quoted correctly (preference for central services; contract considerations incl. interoperability, vendor lock-in, exit strategy; justification for systems on MITA infrastructure). Supersession by v5.0 (13 September 2024) confirmed on the MITA announcements capture. Corrected: citation and analysis now say that v4.0 is superseded and the current wording is unverified (the analysis had described v4.0 in the present tense). |
| MT-SL601.03 | yes (legislation.mt record page live on 28/12: HTTP 200, point in time 27/06/2025; consolidated PDF text downloaded 27/12 re-read) | corrected | Citation, L.N. 352 of 2016, amendment list up to L.N. 47 and 110 of 2025, date 28 October 2016 under the title, regs. 1(2), 21, 47, 53(3),(6)-(8), 59, 104, 105, 240 and Schedules 3-4 all confirmed; 'software' and 'open source' do not occur (0 hits). Corrected: reg. 153(b) covers supply contracts only; the same 'no reasonable alternative or substitute' proviso for services is reg. 154(b) (works 151(b)). The provision and the interplay text now cite the right regulations. |
| MT-CAP595 | yes (consolidated PDF text downloaded 27/12 from legislation.mt re-read; record page not re-fetched) | confirmed | Act III of 2019, amendments up to L.N. 35 and 146 of 2026 as printed; commencement 1 March 2019 (L.N. 40 of 2019; some provisions 27 September 2019, L.N. 245 of 2019). Art. 15(1),(2),(4) and art. 28 say what is claimed. No mention of software or information technology (0 hits). The entry correctly says the link between GMICT policies and art. 15 directives is not established. |
| MT-MITA-STRATEGY-2024 | yes (URL live 28/12: HTTP 206 application/pdf; text downloaded 27/12 re-read) | confirmed | 'Published December 2023', 56 pages. Quotes confirmed: 'Avoid vendor lock-in and enable flexibility to migrate between service providers', 'Adopt technology-agnostic and cloud-native architectures', 'share and re-use software, services and data' (qualified 'within legal parameters'), section 5.3 lock-in/dominant positions/vendor concentration, D 3.3.1 market research and consultation, innovation and pre-commercial procurement. 'open source' 0 hits. Host is a copy on another government authority's site, disclosed. |
| MT-MALTA-DIGITALI | yes (URL live 28/12: HTTP 206 application/pdf; text of the 60-page PDF, created 15 November 2022, re-read by keyword) | confirmed | Keyword counts confirmed: 0 for 'open source', 'open standard', 'lock-in', 'procure', 'sovereign'; measure 31 'Implement the Once-Only Principle (OOP)'. Foreword refers to 'the previous strategy'. Keyword search only, as the entry says. |
| MT-DM2014 | yes (ITU URL live 28/12: HTTP 206 application/pdf; 80-page text downloaded 27/12 re-read) | corrected | Quote 'Equal consideration will be given to open source and closed source software' and 'Government will adopt open standards' confirmed (Government action F). Copy on an international organisation's site, disclosed. Corrected: in_force_from 2014-01-01 (an assumed date) replaced by the publication date printed on the document, 24 March 2014, v1.0; citation updated. 'repealed' is used for an expired strategy replaced by Malta Diġitali; acceptable. |
| MT-NAO-ITLC-2020 | no (nao.gov.mt HTTP 403 on 28/12; the 27/12 downloads are Cloudflare error pages; archive 503) | unverifiable | Not re-opened by anyone in this cycle. The provision is consistent with the reading of 2026-12-24 recorded in audit/data/jurisdictions/MT.json (68 local and five regional councils; §2.6 printed pp.20-21; follow-up §2.6.1-2.6.3 'partially implemented'; majority of councils use the licences provided by MITA). Two analysis sentences that went beyond that record were toned down (see below). Needs a residential browser. |

## Sources (data.json MT1 and new_sources)

| id | URL opened | verdict | note |
|---|---|---|---|
| MT1 | live 403 on 28/12; content read via MT5 (same file) | confirmed | Official MITA URL of GMICT P 0097 v3.0 (data.json). Blocked to this client; the archived copy of this exact URL was read. |
| MT2 | yes (record page live, HTTP 200) | confirmed | S.L. 601.03, point in time 27/06/2025. |
| MT3 | yes (HTTP 206 application/pdf; 9-page text re-read) | confirmed | Secondary, labelled as such. Says the 2019 policy 'broadened the scope of the Digital Malta Strategy', as the analysis reports. |
| MT4 | yes (downloaded and read p.1-2) | confirmed | L.N. 196 of 2020, Various Provisions relating to Public Procurement (Amendment) Regulations, 2020, made under Cap. 601, amends S.L. 601.03. FAOLEX is a third-party copy (the title says so); not used for any claim in the analysis. |
| MT5 | archive 503 on 28/12; copy of this capture downloaded 27/12 re-read | confirmed | Is GMICT P 0097 v3.0 (see instrument row). |
| MT6 | archive 503 on 28/12; copy downloaded 27/12 re-read | confirmed | Is GMICT P 0067 v4.0 (see instrument row). |
| MT7 | copy of this capture downloaded 27/12 re-read | confirmed | Is GMICT P 0121 v4.0; superseded version, now said in the instrument. |
| MT8 | copy of this capture downloaded 27/12 re-read | confirmed | GMICT X 0003 v16.0, 6 August 2025, 29 pages. Definitions of Public Administration (by reference to the Public Administration Act), Entity ('Entities also comprise Foundations and Local Councils'), Agent (MITA), Assessor, and 'GMICT Compliance function: Refer to Assessor' all confirmed. |
| MT9 | copy of this capture downloaded 27/12 re-read | confirmed | 'MITA has been mandated to upkeep Government of Malta ICT policies ... The policies apply to all the Public Administration.' |
| MT10 | copy of this capture downloaded 27/12 re-read | confirmed | 13 September 2024: Cloud Services Policy v1.0 and Centralised Digital Enabling Services Policy v5.0; 9 December 2019: Enterprise Architecture Policy v3.0 replaced ICT Solutions, Enterprise Architecture, Interoperability and Open Specifications policies and removed the Solutions Architecture Assessment Procedure; SIRA form and Corporate Desktop Software List repealed with Information Security Policy v6.0 of the same date. |
| MT11 | yes (consolidated PDF text re-read) | confirmed | Cap. 595. |
| MT12 | yes (record page, copy downloaded 27/12; live URL redirects, HTTP 302) | confirmed | L.N. 110 of 2025, Public Procurement (Amendment of Schedules) Regulations, 2025, Government Gazette No. 21,460 of 27.06.2025. |
| MT13 | yes (HTTP 206) | confirmed | See instrument MT-MITA-STRATEGY-2024. |
| MT14 | yes (HTTP 206) | confirmed | See instrument MT-MALTA-DIGITALI. |
| MT15 | yes (HTTP 206) | confirmed | See instrument MT-DM2014. |
| MT16 | yes (old joinup URL 301 to interoperable-europe.ec.europa.eu, HTTP 206 application/pdf) | corrected | Digital Public Administration Factsheet 2024, July 2024; secondary; 'open source' 0 hits as reported. URL updated to the redirect target. |
| MT17 | no (HTTP 403 on 28/12) | unverifiable | Cited from the audit observatory reading of 2026-12-24, disclosed in the title and consulted date. |
| MT18 | no (HTTP 403; 27/12 download is a Cloudflare page) | unverifiable | Same as MT17. |

## Analysis claims corrected

1. `core_obligation`: statement 9 of P 0097 is not a "first consider" duty; it says organisations seek to reuse OSS through Joinup. Reworded so that "shall first consider reusing" applies only to statement 8.
2. `core_obligation`: P 0121 was described in the present tense from v4.0 (2020), which MITA superseded with v5.0 on 13 September 2024 (announcements page). Now past tense, with "whether v5.0 keeps this wording is not verified". Instrument citation updated likewise.
3. `justification_and_exceptions`: "General escape clause in every GMICT policy" overstated; verified only in the three policies read (P 0097, P 0067, P 0121 v4.0). Reworded.
4. `oversight_and_enforcement`: "none compares open-source alternatives or tests compliance with P 0097" went beyond the audit observatory record, which only reports a title search finding no vendor/open-alternative comparison. Reworded; testing of P 0097 compliance marked as not recorded.
5. `interplay_with_procurement_law` and instrument MT-SL601.03: reg. 153(b) covers supply contracts only; services are reg. 154(b), works reg. 151(b). Fixed.
6. `practice_and_evidence`: "general use of the proprietary office licences" overstated the 2023 follow-up as recorded ("the majority of councils"). Fixed.
7. `practice_and_evidence`: OSOR report "gives no application data" was too absolute (it lists awareness, training and university initiatives). Reworded to "no data on how the policy is applied in software purchasing".

Instrument-level fixes: P 0097 statement 2 ("must meet" the Free Software Definition -> "shall consider such software that is in line with" it); P 0067 statement 10 limited to critical services, and the number GMICT R 0004 attributed to MITA's list, not to the policy text; Digital Malta 2014 date set to the printed publication date 24 March 2014 (was an assumed 1 January 2014); NIFO source URL updated to its redirect target.

Checked and left as is: summary; existing_entry_check (matrix row confirmed by statements 1 and 8); scope (Vocabulary definitions); binding_force (Cap. 595 art. 15 link correctly marked as not established); regional level (absence worded as a gap: "absence of evidence from a limited search, not proof of absence"); open_questions (each lists what was tried).

Still unverifiable (needs a browser on a residential route): the two NAO local-council reports (MT17, MT18, instrument MT-NAO-ITLC-2020), which rest on the audit observatory reading of 2026-12-24.
