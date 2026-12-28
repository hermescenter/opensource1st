# Montenegro (ME): first legal analysis, staging report

Task `newj-ME`, 27 December 2026 (issue #24, roadmap item 11). Status: agent-draft, confidence **medium**. Data file: `research/staging/2026-12-27/jurisdictions/ME.json`. Nothing was written outside the two staging files.

## Proposed matrix row (for the human reviewer, via REVIEW-QUEUE)

| Field | Proposed text |
|---|---|
| name | Montenegro |
| force | Statutory prior ICT consent (state administration) + general procurement rules |
| req | E-Government Act (Sl. list CG 72/2019) Art. 32: state administration bodies need the digital ministry's prior consent on the concept design and project documentation of any new or upgraded information system; no budget financing without it. Procurement Act Arts. 85, 87-88: optional market research, neutral specifications. Open source and reuse only as 2019 interoperability-framework recommendations. |
| evidence | Ministry consent (*saglasnost*) on the *idejno rješenje* / project documentation, forwarded to the finance ministry |

Proposed categories: **B, C, D**. No category A: no software-specific comparative assessment, reuse-first or open-source-priority duty was found in binding law. D rests on soft law only (interoperability framework recommendations 3, 4, 6, 8, 9); a reviewer may prefer B, C.

## Bottom line

- **Prior ICT approval (binding, central state administration only).** Zakon o elektronskoj upravi, Art. 32: before establishing or upgrading an information system a state administration body obtains the ministry's consent on the concept design and the project documentation (30 days). The finance ministry "will not approve financing" from the state budget without it (Art. 32(6)); fine of EUR 500 to 2,000 on the responsible person (Art. 35(24)-(25)). Art. 14: own systems for e-government services only for justified reasons and with prior consent; default is the centrally run single information system. Art. 31: ministry audit of state administration systems at least every two years.
- **What the consent does not cover.** The Act gives no criteria. The official request form asks for goals, scope, risks, data exchange, maintenance plan, resources and in-house or outsourced delivery; it does not ask for alternatives, reuse, open source, total cost or exit.
- **Procurement law (candidate-country approximation of Directive 2014/24/EU).** Art. 85 ZJN: market research is optional ("može"), opinions of experts, authorities or market participants usable if competition, non-discrimination and transparency are preserved (Art. 40 equivalent). Art. 42 ZJN: prior-involvement rule only for works and supervision (no general Art. 41 equivalent found). Arts. 87-88: functional or standards-based specifications, "ili ekvivalentno", brand ban; IP protection and transfer requirements expressly allowed. Art. 59(1)(2) and (5): single-operator negotiation for technical reasons or exclusive rights; additional deliveries up to 20% and three years. Arts. 117-119: MEAT, optional life-cycle cost. **Read in the January 2023 consolidated text only; the 2024 and 2026 amendments were not read.**
- **Soft law.** National Interoperability Framework (June 2019): equal conditions for open source and active consideration taking total cost of ownership into account (rec. 3), preference for open specifications (rec. 4), reuse and sharing of IT solutions (rec. 6), technology neutrality (rec. 8), data portability (rec. 9), use the digital ministry's guidelines when procuring and developing systems (rec. 23). Open-source strategy of 2011: aims at "equal participation" of open source in IT procurement and announces regulations that were not found.
- **Security.** Information Security Act 2024 (NIS 2 alignment), Art. 16: internal act on supply-chain security with suppliers; no rule on software choice, exit or cloud location found.
- **Sub-national.** Unitary state, no regional tier. Municipalities are outside Art. 32.
- **Practice.** No register of consents, software catalogue or published assessments found. One State Audit Institution IT audit (2024) records that the audited body owns the source code of a bespoke system that was largely unused.

## Sources opened (all on 2026-12-27)

| ID | Source | URL | How read |
|---|---|---|---|
| ME1 | Zakon o elektronskoj upravi, Sl. list CG 72/2019 | https://wapi.gov.me/download/0ee38c03-d492-462c-937b-f2a029bc58ad?version=1.0 | PDF from the gov.me document library, pdftotext; Arts. 1-14, 28-48 read |
| ME2 | Zakon o javnim nabavkama, consolidated 74/19, 3/23, 11/23 | https://www.gov.me/en/documents/32f9d520-cdfe-41d0-b75a-b28935ea4c24 | PDF (69 pages) posted by the Ministry of Finance, pdftotext; Arts. 2, 22-26, 42-43, 59-60, 84-91, 117-119, 218-219 read. It is a commercial legal-catalogue consolidation hosted on the government site, not the gazette |
| ME3 | Request form for the Art. 32 consent | https://www.gov.me/dokumenta/50f71798-fb07-4907-bce7-03876ed6ab11 | PDF, read in full |
| ME4 | Nacionalni okvir interoperabilnosti, June 2019 | https://www.gov.me/dokumenta/daee1e0d-3142-471b-968d-d36d97c45d77 | PDF, sections 1-3 and governance passages read |
| ME5 | Zakon o informacionoj bezbjednosti, Sl. list CG 113/2024 | https://www.gov.me/en/documents/23936380-482a-4784-bd94-be69413d7334 | PDF, Arts. 13-16 plus keyword search |
| ME6 | Pravilnik o načinu vršenja revizije informacionih sistema, Sl. list CG 15/2022 | https://www.gov.me/en/documents/da4f37d2-8528-4b9d-97ba-48e4a2fc325b | PDF, opening articles plus keyword search |
| ME7 | Strategija korišćenja Open Source tehnologija, August 2011 | https://www.gov.me/en/documents/8ad5bb33-4ef2-42c5-a846-c2b2f87b46e0 | PDF, sections 3.1, 3.3, 5 read |
| ME8 | Strategija digitalne transformacije 2022-2026, draft October 2021 | https://wapi.gov.me/download/d9bb2e11-a08f-430a-a786-041ba08c61fc?version=1.0 | PDF, keyword search and passages (draft, not the adopted text) |
| ME9 | State Audit Institution, IT audit of KuDIS, 15 January 2024 | https://www.dri.co.me/doc/Izvjestaj%20o%20reviziji%20Informacionog%20sistema%20kulturnih%20dobara%20KuDIS.pdf | PDF, keyword search and passages |
| ME10 | European Commission, Montenegro 2026 Report, SWD(2026) 694 (secondary) | https://data.consilium.europa.eu/doc/document/ST-15404-2026-ADD-3/en/pdf | PDF, Chapters 5 and 10 read |
| ME11 | European Commission, OSS Country Intelligence Report Montenegro, 2021 (secondary) | https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/OSS%20Country%20Intelligence%20Report_MO.pdf | PDF, policy section |

Also opened, not used as a source: Ministry of Public Administration annual report for 2022 (wapi.gov.me, downloaded, table of contents only); gov.me page of the 2021 public-consultation programme for the digital strategy; two unrelated gazette issues from sluzbenilist.me (showing that issue downloads work).

## What could not be read

- **Procurement Act amendments after 11/2023**: Sl. list CG 84/2024 and the July and September 2026 amendments (reported by the Commission's 2026 report). Article numbers and wording in the row above reflect the January 2023 consolidation and must be re-checked.
- **ujn.gov.me** (procurement authority): two timeouts (curl, 60 s and 120 s). Guidance on market research and the handbook chapter on technical specifications not read.
- **zakoni.skupstina.me** PDFs (e-government bill, report of the procurement review commission): HTTP 404 with curl and WebFetch.
- **sluzbenilist.me** search URL: HTTP 404; the gazette could not be searched, so the amendment history of the e-government Act and the rulebook under Art. 32(7) (reported as Sl. list CG 111/2020 by a private index) are unverified.
- **Godišnji izvještaj o javnim nabavkama za 2025** (gov.me, 28 May 2026): 44 MB scanned PDF with no text layer; no OCR used.
- Adopted text of the digital transformation strategy 2022-2026, any successor strategy, the procurement strategy 2026-2030, any cloud or data-location policy: not found.
- Review-commission decisions and court case law on software procurement; other State Audit Institution IT audits; rulebook on simple procurements; municipal rules: not researched at source.
- Status of the 2011 open-source strategy (the gov.me entry is titled "Predlog") and its 2016 action plan: unverified.

## Method notes

curl with a browser User-Agent, pdftotext, WebSearch for discovery, at least 5 s between requests to the same host; no OCR, no headless browser, no logins. Model: Claude (Fable 5.2). The JSON passes the `check()` function of `scripts/check_countries.py` (imported read-only; the pipeline was not run). Temporary downloads are in the session scratchpad under `ultra/newj-ME/`.

## Verification

Adversarial verification, task `newjv-ME`, 28 December 2026 (issue #24). All twelve items below have a verdict.

| id | opened | verdict | note |
|---|---|---|---|
| ME-ZEU-2019 (ME1) | yes | confirmed, one correction | Re-downloaded 28/12, identical to the 27/12 copy. Header, gazette 72/2019, in force 3.1.2020 and applied six months later (Art. 48), Arts. 1-2, 9-14, 29-30, 32-35 confirmed verbatim. Corrected: Art. 31 audit covers only the Art. 14 own e-service systems of state administration bodies, not all their systems; Art. 4 list completed. |
| ME-ZEU-FORM (ME3) | yes | confirmed, type corrected | gov.me page and PDF re-fetched 28/12 (PDF identical). Title, author Ministarstvo javne uprave, posted 30.11.2021 confirmed; every field listed in provision is on the form, and none on alternatives, reuse, open source, TCO or exit. Type changed from 'regulation' to 'other': it is a ministry posting, the underlying Pravilnik (111/2020) remains unread. |
| ME-ZJN-2019 (ME2) | yes | confirmed (consolidated text only) | gov.me page (Ministry of Finance, 27 Jan 2023) and PDF re-fetched 28/12, identical. Consolidation by a private legal publisher covering 74/19, 3/23, 11/23. Arts. 2, 23, 26, 41-42, 59(1)(2) and (5), 84, 85 ('može'), 87-88, 117-119, 219 confirmed; no 'no reasonable alternative' proviso in Art. 59. Added: price-only award is restricted (Art. 117), price at most 90% (Art. 118). Amendments 84/2024 and 2026 still unread; in_force_from 2020-01-07 consistent with Art. 219. |
| ME-NOI-2019 (ME4) | yes | confirmed, minor precision | gov.me page re-fetched 28/12 (published 12.07.2019, author Vlada Crne Gore); PDF text from 27/12 copy (same download link). Recs 3, 4, 6, 8, 9, 21-23, 'without imposing specific technological solutions', and 'Vlada ... će obavezivati' through annual plans confirmed verbatim. Rec 8 wording made precise (addresses citizens, businesses, other organisations); citation now notes Government adoption. |
| ME-ZIB-2024 (ME5) | yes | confirmed, scope corrected | gov.me page (11 Dec 2024) and PDF re-fetched 28/12, identical. Gazette 113/2024 of 27.11.2024, in force 5.12.2024, NIS 2 footnote, Arts. 13-16 confirmed. Corrected: Art. 18 limits the Art. 16 measures (supply-chain and development acts) to key and important entities; others apply Arts. 11-15 only. Keyword check: no software-choice, licensing or cloud-location rule; 'oblak' appears only in the list of entity types. |
| ME-PRAV-REVIZIJA-2022 (ME6) | yes | confirmed, provision expanded | gov.me page (posted 24 May 2023, Ministry of Public Administration) and PDF re-fetched 28/12, identical. Gazette 15/2022 of 11.2.2022, in force 19.2.2022, legal basis Art. 31(4) ZEU confirmed. All nine articles read; no criterion on procurement, licences, supplier dependence or source code. Provision rewritten from the full text. |
| ME-OSS-STRATEGY-2011 (ME7) | yes | confirmed; status uncertain | gov.me page re-fetched 28/12 (title 'Predlog strategije ...', posted 16 Sep 2011, author Government of Montenegro); PDF identical to 27/12 copy. Sections 3.1 ('ravnopravno učešće OSS i komercijalnih softvera u procesu javnih nabavki'), 3.3 ('nisu dovoljno obrađeni', 'minimalni set propisa', support by procurement rules) and 5 (training) confirmed. Status 'in-force' kept only because the schema has no 'unknown' value; adoption and currency remain unverified (already in provision and open_questions). |
| ME-SDT-2022-2026 (ME8) | yes | confirmed (draft only) | PDF re-fetched 28/12, identical to the 27/12 copy: 'NACRT', October 2021, Ministarstvo javne uprave, digitalnog društva i medija. Sources list (NOI 2019, OSS Country Intelligence Report 2021), SWOT threat 'Jačanje crnogorske zavisnosti od eksternog znanja', measure 1.2.1.5 (list of technical interoperability standards) confirmed; no open-source, reuse or lock-in measure found by keyword search. Adoption in December 2021 not verified at source; status 'in-force' refers to the adopted strategy, whose text was not read. |
| ME-DRI-KUDIS-2024 (ME9) | yes | confirmed, wording tightened | PDF re-fetched 28/12, identical. DRI broj 03-035/24-58/3, 15.01.2024, Konačni izvještaj; tenders by an international organisation (UNDP) with USD 42,469.13 software and 37,445.44 hardware; 'Uprava vlasnik izvornog koda'; Linux/Windows dispute and licence not obtained, all confirmed. 'Largely not in use' replaced by what the report states: data entry halted after 27.11.2019, budget funds requested not obtained. The 'član 32' hits refer to the cultural-heritage law, not ZEU. |
| ME-EC-REPORT-2026 (ME10) | yes | confirmed (secondary) | Council PDF re-fetched 28/12, identical. 15404/26 ADD 3, SWD(2026) 694 final, 4 November 2026. Chapter 5 quotes (aligned with the acquis; amended July and September 2026; anti-corruption amendments July 2026; Strategy 2026-2030 adopted December 2025; centralised procurement 27% in 2025) and Chapter 10 (accelerate Interoperable Europe Act alignment; Cybersecurity Agency; free-access law aligned with Open Data Directive) confirmed verbatim. |
| ME11 (OSS country report 2021) | yes | confirmed (secondary) | Interoperable Europe PDF re-fetched 28/12, identical. States the 2011 strategy, the 2016 action plan (awareness, schools, associations) and OSS use limited to servers and databases in 2012; it is a secondary source and is cited only as such in practice_and_evidence. It also says the report 'has not been adopted' by the Commission (disclaimer). |
| categories B, C, D | n/a | confirmed | Checked against i18n/en.json matrix.cat: B (Arts. 85, 87-88 ZJN, general procurement analysis and competition), C (Art. 32 ZEU prior ministerial consent and budget block, ICT governance/approval), D (NOI recommendations 3, 4, 6, 9: open source, open specifications, reuse, portability; soft law, which D does not exclude). No A: no software-specific comparative or reuse duty identified, stated as a research gap. Confidence stays 'medium'. |

### Corrected claims

1. **ZEU Art. 31 (audit).** The Ministry's two-yearly audit covers the information systems referred to in Art. 14 (own systems for e-government services) managed by state administration bodies, not every information system of those bodies. Fixed in the instrument and in `analysis.oversight_and_enforcement`.
2. **ZEU Art. 4 (exclusions).** List completed (international and temporary protection of foreigners, natural-disaster protection, international legal assistance), marked "among others".
3. **ZIB 2024 Arts. 16 and 18.** The supply-chain-security act and the acts on system development (Art. 16) bind only bodies designated as key or important entities (Art. 18(1)); other bodies apply Arts. 11-15. Fixed in the instrument (title now Arts. 13-18) and in `analysis.binding_force`. The "Security" bullet of the bottom line above should be read with this limit.
4. **Art. 32 request form.** Type changed from `regulation` to `other`: it is the Ministry's posting on gov.me (30 November 2021), not a gazette text; the underlying rulebook (reported as Sl. list CG 111/2020) is still unread.
5. **ZJN Arts. 117-118.** Added: price alone is allowed only in listed cases, and price may carry at most 90% of the points in the price-quality ratio.
6. **NOI 2019.** Recommendation 8 addresses the imposition of technology-specific solutions on citizens, businesses and other organisations; citation now records Government adoption (gov.me author: Vlada Crne Gore).
7. **KuDIS audit.** "Largely not in use" replaced by what the report states: data entry halted after 27 November 2019, and the body did not obtain the budget funds it requested; the server licence was neither obtained from the ministry nor bought from the body's own budget.
8. **Pravilnik 15/2022.** Read in full on verification (nine articles); provision rewritten; still no criterion on procurement, licences, supplier dependence or source code.
9. `last_verified` and every `consulted` date set to 2026-12-28.

Nothing was unverifiable: all eleven sources opened on 28 December 2026 (every download identical to the 27/12 copy). Open points that remain: the 2024 and 2026 procurement amendments, the gazette text of the procurement law, the Art. 32 rulebook, the adoption status of the 2011 open-source strategy and of the 2022-2026 digital strategy (already in `open_questions`). The statement that Montenegro has no regional tier is not tied to a cited instrument; it is uncontroversial but a reviewer may want the Constitution added. Verifier: Claude Opus 5.5; curl and pdftotext only, at least 5 s between requests to the same host.
