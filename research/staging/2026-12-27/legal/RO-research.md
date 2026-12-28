# Romania (RO) — legal research report, 2026-12-27

Task L-RO-national and L-RO-subnational (session of 27 December 2026, issue #24). Agent: Claude (Fable 5.2), subagent `legal-RO`. File changed: `countries/RO.json`. Not yet reviewed by a person.

## Result in short

- No rule in force in Romania orders a comparison with open-source or already-owned software, or gives them priority, before a software purchase. This now rests on the texts of HG 941/2013, Law 242/2022, Law 98/2016 and its implementing rules, OUG 41/2016, OUG 89/2022 and HG 112/2023, all read today.
- The pre-procurement gate is confirmed on the official text: binding opinion (*aviz conform*) of the CTE for ICT components above 5,000,000 lei excl. VAT (HG 941/2013 art. 4, as amended by HG 824/2023, M.Of. 832 of 15.9.2023). The earlier doubt ("HG 824/2023 known only from press") is closed.
- New: what the CTE file contains. A statement on whether a similar solution exists and why the project is needed, a comparison of technical-economic options in the feasibility study (HG 941/2013 Annex 1), an interoperability checklist, and a "technology neutrality matrix" naming two products for each requirement (CTE regulation of 29.9.2026, Annex 6). None of them asks about open source or reuse of existing code.
- New: **OUG 41/2016 art. 12** — contracts for software developed to order must transfer all economic copyright to the buyer; extended to local administration by Law 9/2023; the CTE checks it.
- New: **Law 119/2026** (M.Of. 550 of 3.7.2026) — register of public applications, licences, source code and projects at ADR; no financing of unregistered resources; redistribution of unused licences; reuse of publicly funded applications by other public bodies on request, with an ADR opinion. **Not yet in force: commencement 3 January 2027.**
- New: **bill b429/2026** in the Senate on open source code and reuse-first (publication of publicly funded code, national reuse catalogue, mandatory catalogue check before procuring software development, fines). It is a bill; its stage could not be established. The Economic and Social Council gave an unfavourable opinion on 29.7.2026.
- New: Senate Decision 162/2026 on the EU open source strategy ("open source first" to be applied proportionately); cloud-first rules (OUG 89/2022, HG 112/2023), including a prior ADR opinion for open-source products used in the government private cloud.
- Confidence raised from low to **medium** (not high: the scope for local authorities, the reference norms annex, three official sites and the bill's stage could not be read; one instrument was read only in excerpts).

## What changed in `countries/RO.json` and why

| Field | Change | Reason |
|---|---|---|
| `summary` | Rewritten | Primary texts read; new instruments |
| `existing_entry_check` | `uncertain` → `corrected`, with `proposed_text` | Row is accurate but incomplete; see "Proposed matrix change" |
| `RO-HG941-2013` | URL changed from the ADR page to the official legal portal; `in_force_from` null → 2013-12-04; M.Of. 751/4.12.2013; article numbers added (1, 2, 3, 4, 4^1, 5, 5^1, 9, Annexes 1-2); threshold history | Text read |
| `RO-L242-2022` | `in_force_from` null → 2022-07-30 (third day after publication, the law has no commencement clause); art. 5 corrected; art. 18 (API access duty of suppliers) added | Text re-read |
| `RO-ADR-CTE` | Updated to the page as it stands today | Page re-opened |
| `RO-CTE-ROF-2026` | New: CTE regulation of 29.9.2026 with annexes | Found on the ADR page |
| `RO-OUG41-2016`, `RO-L119-2026`, `RO-OUG89-2022`, `RO-HG112-2023`, `RO-L98-2016`, `RO-HG395-2016`, `RO-HG908-2017`, `RO-MCID-21286-2023`, `RO-B429-2026`, `RO-SENAT-H162-2026`, `RO-MJ-1554-2024` | New instruments (11) | Found and read today |
| `analysis.*` | All eight fields rewritten | Evidence changed |
| `open_questions` | 5 old items closed or rewritten; 12 items now, each with what was tried | Rule 8 |
| `sources` | RO2 added (opened today) | |
| `new_sources` | RO4-RO25 added | |
| `categories` | Not changed (C, D) | Human decision |
| `confidence` | low → medium | See above |

Instruments: 3 before, 15 now (12 added, counting the CTE regulation).

### Corrections to earlier claims

1. "The 2,000,000 to 5,000,000 lei change is attributed to HG 824/2023 only by press": confirmed on the official text (HG 824/2023 art. I pt. 6). The history is 2,500,000 lei (2013), 2,000,000 lei excl. VAT (HG 222/2020), 5,000,000 lei excl. VAT (HG 824/2023).
2. Law 242/2022 "Art. 15(3): the national interoperability framework binds central and local institutions": art. 15(3) concerns the reference norms (NRRI, Order 21286/2023), not the framework of HG 908/2017; and the art. 5 principles govern the use of those norms.
3. Scope "public institutions (central and local)" for the CTE opinion: the text says public institutions "as defined by Law 500/2002"; coverage of local authorities is not verified and is now an open question.
4. "The CTE opinion is binding according to the 2013 explanatory note (secondary)": now based on art. 1(2)-(3) of HG 941/2013.
5. "The neutrality matrix suggests a technology-neutrality check, content not read": read; it is a two-product conformity table, not a comparison of alternatives or of open-source options.
6. "OUG 89/2025: not verified": OUG 89/2025 exists but amends the Fiscal Code and has nothing to do with ADR or the CTE. The acts that matter are OUG 89/2022 (cloud) and the 2026 texts listed above.

### Earlier open questions

1. Read HG 941/2013 and HG 824/2023 — closed.
2. Read Law 98/2016 and check for open-source or reuse rules — closed (art. 139-140, 155-156; HG 395/2016 art. 9, 18-19; OUG 41/2016 art. 12; Law 119/2026; bill b429).
3. 2025-2026 act changing the ADR/CTE framework — closed: no change to HG 941/2013 after 2023 found; new CTE regulation of 29.9.2026; Law 119/2026; OUG 34/2026 (cloud licences).
4. Neutrality matrix and published CTE opinions — matrix closed; publication of opinions rewritten (none found; regulation keeps them in an internal register).
5. RO2 ADR press page — closed (opened; it confirms HG 824/2023 and the threshold change).

## Sources opened on 2026-12-27

| URL | What was confirmed |
|---|---|
| https://legislatie.just.ro/Public/DetaliiDocumentAfis/257856 and /DetaliiDocument/257856 | Law 242/2022, whole text: art. 1, 5, 10, 11, 15-18, 22-24; no amendment shown |
| https://www.adr.gov.ro/cte | CTE page: composition, threshold, documents, links to annexes; notice of the next sessions (January 2027) |
| https://cdn.prod.website-files.com/68f2a2ddb7cf02d41bca216b/68fd16702d47fcfeb98dfbac_cte-HG-941_2013_modif-si-compl.pdf | HG 941/2013 consolidated to 15.9.2023 (commercial consolidation published by ADR), all articles and Annexes 1-2 |
| Official legal portal web service (legislatie.just.ro/apiws/FreeWebService.svc), documents 153270, 274486, 224454 | HG 941/2013 as published (M.Of. 751/4.12.2013), HG 824/2023 (M.Of. 832/15.9.2023), HG 222/2020 (M.Of. 255/27.3.2020): thresholds and amended articles |
| https://cdn.prod.website-files.com/68f2a2ddb7cf02d41bca216b/6af5869d7e982d811a64c2bd_Regulament%20CTE_2026.pdf | CTE regulation, Annex 1 to Decision 531/29.09.2026: art. 7, 12, 22-28, Annexes 3-7 |
| ADR forms: Annex 3 (project sheet), Annex 5 (interoperability), Annex 6 (neutrality matrix) | Content of the forms |
| https://legislatie.just.ro/Public/DetaliiDocument/179586 | OUG 41/2016 consolidated: art. 12 (wording of Law 9/2023, in force 4.7.2023); 2016 wording through the web service |
| https://legislatie.just.ro/Public/DetaliiDocument/312019 (web service text) | Law 119/2026, whole text; M.Of. 550/3.7.2026; commencement 3.1.2027 |
| https://legislatie.just.ro/Public/DetaliiDocument/256832 | OUG 89/2022 consolidated (Law 180/2023, OUG 130/2023, OUG 34/2026): art. 1(7)-(8), 2(d), 4(5)-(6), 8, 10, 13(3)(c) |
| https://legislatie.just.ro/Public/DetaliiDocument/310253 (web service text) | OUG 34/2026: adds a paragraph to art. 10 of OUG 89/2022 (preamble and title read) |
| https://legislatie.just.ro/Public/DetaliiDocument/264731 (web service text) | HG 112/2023 as published: art. 1(3), 2, 38(10), 42, 43 |
| https://legislatie.just.ro/Public/DetaliiDocument/178667 | Law 98/2016 consolidated: art. 139, 140, 155, 156; M.Of. 390/23.5.2016; in force 26.5.2016 |
| https://legislatie.just.ro/Public/DetaliiDocument/179009 and /DetaliiDocumentAfis/307053 | HG 395/2016 and its norms, consolidated: art. 9, 18, 19 |
| https://legislatie.just.ro/Public/DetaliiDocument/196232 (web service text) | HG 908/2017 National Interoperability Framework: principles 10 and 11, section 5.2, glossary (keyword passages) |
| https://legislatie.just.ro/Public/DetaliiDocument/275976 (web service text) | Order 21286/2023: the order only; annex in M.Of. 1000 bis not included |
| https://www.senat.ro/PAGINI/OPINII/2026/7/1/74c7915b-54c6-4510-b564-db5973e33bec/propunere-lege-cod-sursa.PDF | Bill b429/2026, 30 articles (text layer of a scan, with recognition errors) |
| https://www.ces.ro/newlib/PDF/avize/2026/2.10-b429-Aviz-CES-29.07.2026.pdf | Economic and Social Council opinion 5155/29.07.2026: unfavourable, with reasons |
| https://legislatie.just.ro/Public/DetaliiDocument/316318 (web service text) | Senate Decision 162/2026, whole text; M.Of. 961/18.11.2026 |
| https://legislatie.just.ro/Public/DetaliiDocument/286525 (web service text) | Justice ministry norms of 2.7.2024 (Order 1554/C/2024): passages on open-source and share-and-reuse only |
| https://legislatie.just.ro/Public/DetaliiDocument/274553 (web service text) | Health ministry funding guide of 15.9.2023: passage on open-source solutions and reuse |
| https://www.adr.gov.ro/articole/solutiile-digitale-cu-o-valoare-de-peste-5-milioane-de-lei-... (RO2) | ADR press page: resolves; HG 824/2023, threshold from 2 to 5 million lei |
| https://www.adr.gov.ro/sitemap.xml | No page with CTE opinions or CTE activity reports among about 2,500 addresses |
| https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/osor-country-factsheet-romania-2025.pdf | Secondary: no explicit open-source policy; municipal participatory-budgeting platforms; open-data portal on open-source software |

Method note: the official legal portal has a public web service (`GetToken`, `Search` by year, number, title words or full text) that returns the text and the commencement date of each act. It was used to find document numbers and to search the whole database for "open source" and "sursă deschisă". It is a better tool than web search for Romanian instruments and could become a track rule.

## What could not be read

- **Senate bill file for b429/2026**: `https://www.senat.ro/legis/lista.aspx?nr_cls=b429&an_cls=2026` (and `B429`) returned the default list of recent bills, not the file; the search form needs a browser. Stage of the bill unknown.
- **anap.gov.ro** (procurement agency): connection timed out (curl 20 s and 40 s, WebFetch failed). The ANAP instructions required by OUG 41/2016 art. 12(2) were not found; the full-text search of the legal portal gave no result.
- **consiliulconcurentei.ro** (Competition Council): connection timed out (curl, WebFetch). The 2018 lock-in study and the 2024 licence inquiry are known only from press and are not cited as instruments.
- **curteadeconturi.ro** (Court of Accounts): HTTP 403, Cloudflare challenge. The 2025 audit of the health-insurance platform is held by the audit observatory (`audit/data/jurisdictions/RO.json`, read there with a browser and OCR on 2026-12-24); it is referred to, not copied, and not listed as an instrument here.
- **Annex to Order 21286/2023** (reference norms, M.Of. 1000 bis): not on the portal page.
- **Law 500/2002** (definition of public institution): not opened; scope question left open.
- **e-licitatie.ro** market-consultation section: script-driven application, not readable with curl; no example retrieved.
- **cms.law** article on Law 119/2026: HTTP 403; secondary and not needed once the law was read.
- Review-body (cnsc.ro) and court databases: not searched; one web search gave nothing relevant.
- legislatie.just.ro answered HTTP 429 once after a burst of requests; retried after a pause, then spaced further.

## Sub-national level

Romania is a unitary state; national law applies to counties and municipalities. No county or city rule, strategy or resolution on open source, reuse or pre-purchase software evaluation was identified (web searches for Bucharest, Cluj-Napoca, Iași, Timișoara, Oradea; the national legal portal does not hold local acts). Local gazettes were not searched one by one. No instrument with `level` region or city was added. Recorded as a research gap in `regional_and_local_level` and in `open_questions`.

## Proposed matrix change

Current `matrix.countries.RO.req`:

> Government Decision 941/2013 amended by 824/2023: technical-economic ICT review; Law 242/2022: interoperability platform obligations.

Proposed (`existing_entry_check.proposed_text`, 51 words):

> Government Decision 941/2013 (amended by 824/2023): binding CTE opinion before procurement for ICT components above 5 million lei, with options comparison and a neutrality matrix; GEO 41/2016 art. 12: copyright transfer for bespoke software; Law 242/2022: interoperability; Law 119/2026 (from 3 January 2027): register and reuse of public software via ADR.

Nothing in the current row is wrong; the proposal completes it. `force` ("Mandatory when in scope") and `evidence` ("CTE opinion and supporting technical file") stay accurate. Categories C and D are not changed. If bill b429/2026 is adopted, the categories and the row need a new review. A human lawyer decides; `i18n` was not edited.

## For the reviewer

- The entry for bill b429 has `status: pending` and `binding: binding` (the character it would have if adopted); the provision text opens with "A bill, not law". Change the coding if the project prefers another convention for bills.
- `RO-L119-2026` is `not-yet-in-force` until 3 January 2027: one week after this pass. Re-verify then.
- `data.json` lists RO2 as a source of the row; it is now in `sources`. New sources RO4-RO25 are in `new_sources` and still have to be carried into `data.json` by the maintainer.
- No pipeline, build or link check was run (session rule); only JSON syntax was validated.
