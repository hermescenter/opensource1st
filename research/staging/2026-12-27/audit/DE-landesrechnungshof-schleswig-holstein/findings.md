# Landesrechnungshof Schleswig-Holstein (DE) - audit-observatory research, 2026-12-27

Task `audit-DE-landesrechnungshof-schleswig-holstein`, issue #23 (follow-up of #21). Agent run (Claude subagent), not reviewed by a person.

## The body and how to search it

- Official name: Landesrechnungshof Schleswig-Holstein (LRH), Kiel. Site: https://landesrechnungshof-sh.de/ (the address in the imported directory, `www.lrh.schleswig-holstein.de`, is the old host; round 2 of #21 already recorded that it fails the TLS handshake).
- Mandate (page `/de/aufgaben`, read 2026-12-27): the whole budget and financial management of the Land, its public-law bodies, holdings in private-law companies, recipients of Land grants, and the supra-local audit of counties, county-free cities and towns over 20,000 inhabitants; smaller municipalities through cross-cutting audits.
- Publications: https://landesrechnungshof-sh.de/de/veroeffentlichungen
  - Bemerkungen (annual report), 1999-2026: https://landesrechnungshof-sh.de/de/bemerkungen . Each year has a page (`/de/bemerkungen2026` ... `/de/bemerkungen2020`, `/de/bemerkungen-2019` ... `/de/bemerkungen-2005`) with the whole volume and one PDF per numbered contribution (`/file/bm2026_tz10.pdf`, `/file/bemerkungen_2020_tz25.pdf`, `/file/bemerkungen2013_tz13.pdf`; the file-name pattern changes between years).
  - Sonderberichte, Kommunalberichte, Stellungnahmen (budget opinions), Ergebnisberichte (only 2000 and 2002), "Allgemeine Informationen" (joint papers of the federal and Land audit courts).
- Search: https://landesrechnungshof-sh.de/de/suche . It is a POST form with one field (`gcqu`); results are paged with `?gcqu=...&gcsts=10`. It is a full-text search that also indexes the PDFs, but it returns file names only (no snippet, no page) and treats a two-word query as an OR of the words ("Open Source" returned volumes that do not contain the term). It is useful for single rare words, not for phrases.
- Citizen channel: there is no dedicated form. The contact page https://landesrechnungshof-sh.de/de/kontakt gives the postal address and central mailbox and refers to a data-protection notice "für Anregungen und Prüfungshinweise (Eingaben) von Bürgerinnen und Bürgern", so suggestions for audits from the public are received through the general contact. The whistleblower office described on the same page is open only to staff and to people in professional contact with the LRH.

## What was done

1. Read the index of every Bemerkungen year 2012-2026 (15 year pages) and listed all contribution titles.
2. Downloaded the 15 whole volumes 2012-2026 (1.3 to 3.8 MB each, all with a text layer, no OCR needed), converted them with `pdftotext -layout`, removed line-break hyphenation and searched every page for: `Open Source`, `quelloffen`, `Freie Software`, `Linux`, `LibreOffice`, `OpenOffice`, `Office`, `Microsoft`, `Lizenz`, `Herstellerabhängigkeit / herstellerunabhängig`, `Lock-in`, `Abhängigkeit von`, `Souveränität`, `Cloud`, `Markterkundung`, `Inhouse / In-House`, `Alternativen`, `Wirtschaftlichkeitsuntersuchung / Wirtschaftlichkeitsbetrachtung`, `Nachnutzung`.
3. Site search (POST) with: Open Source, Lizenzmanagement, Wirtschaftlichkeitsuntersuchung, Dataport, Software, LibreOffice, quelloffen, Souveränität, Cloud, Herstellerabhängigkeit, Softwarelizenzen, Linux.
4. Read the relevant contributions in the whole-volume PDFs. The candidate URLs point to the per-contribution PDFs, each checked with a HEAD request (HTTP 200, application/pdf); the text was read in the whole volume of the same year (`/file/bmYYYY.pdf`), where the printed page numbers are the same. Locators are printed page numbers.
5. Sonderberichte, Kommunalberichte and Stellungnahmen: titles read (lists on the three index pages). None concerns ICT or software in 2012-2026 (the only technical one is "Digitalfunk BOS 2016", radio network for the emergency services, not opened).

All requests went to one host with at least 5 seconds between them; no login, no CAPTCHA, no browser.

## What was found

Already in the observatory (not duplicated): Bemerkungen 2026 No. 10, "Programm Digitalisierungsbooster" (cand-29aca20c6e0b), the only LRH text 2012-2026 that discusses open-source software. Bemerkungen 2021 No. 17 was cited as evidence in a gap finding of #21 but was not a case; it is proposed here as a candidate.

Nine new candidates (`new_case_candidates.jsonl`), newest first:

| Year | Contribution | Why it matters |
|---|---|---|
| 2025 | No. 15, Landessportverband: Fehlschlag bei Vereinssoftware | Grant-funded software taken from a sister federation's subsidiary without needs analysis; price comparison with a market product only after the choice; fixed-cost licence model uneconomic at low take-up; tender held to be required despite the in-house argument. EUR 1.4m granted, just under EUR 1m repaid. |
| 2022 | No. 17, Schleswig-Holstein ist keine digitale Vorzeigeregion | All economic-efficiency studies of the digitalisation programme had a negative net present value and no consideration of alternatives (§ 7 LHO); two thirds of the programme work by one external provider without such a study; dependency risk. |
| 2021 | No. 17, Zentrale IT-Beschaffung | Central IT procurement run by the public IT provider: only about 14 % of purchases through the shop; award notes without market surveys or justification of direct awards. |
| 2021 | No. 18, Dataport: Kosten- und Leistungsrechnung und Preiskalkulation | In-house IT provider: prices not verifiably based on costs; EUR 22m to 32m a year not allocated to products. |
| 2020 | No. 25, Einführung der KiTa-Datenbank mangelhaft | No economic-efficiency study for a system with EUR 2.5m spent and a further EUR 8.8m fund. |
| 2018 | No. 20, Lizenzmanagement | More than ten years without central licence management; unused licences are uneconomic; over-licensing conceded by the ministry. No amounts in the text. |
| 2017 | No. 20, Schulverwaltungssoftware | The court pushes reuse of another Land's solution; study estimate EUR 23m, reduced by EUR 7m with the Brandenburg/Hamburg solution. |
| 2016 | No. 8, KoPers Teil 1 | Joint personnel system: negative net present value of EUR 23.1m; no direct contract between the Land and the software producer. |
| 2013 | No. 13, IT-Projekte im Bildungsministerium | Another administration's software adopted with no requirements, no alternatives examined and no economic-efficiency study, although one had been claimed. |

In all nine `oss_comparison_in_text` is `none`: none of these texts mentions open-source software.

Read but not proposed as candidates (same themes, weaker link to pre-purchase evaluation): 2012 No. 22 and 23 (IT organisation, "Was kostet IT?": the Land has no overall view of IT costs); 2015 No. 9 (external IT advice, more than EUR 430 thousand since 2008, use not proven) and No. 10 (billing of IT services by Dataport); 2016 No. 22 (Korruptionsregister: economic study of March 2013 estimated EUR 131 thousand of development, contract EUR 181 thousand) and No. 23 (IT use in the economics ministry, an unauthorised data cloud); 2017 No. 12 (IT workplace support); 2018 No. 21 and 24; 2019 No. 22, 23 and 26 (tax-administration IT cooperation: economic calculation unsuitable as a basis for success control); 2020 No. 8, 17 and 24; 2023 No. 14 (electronic files); 2026 No. 8 and 9. Only the summary box and keyword passages of these were read, so they are leads, not verified precedents.

## What was not found

- No LRH text 2012-2026 compares the costs of open-source and proprietary software. Apart from 2026 No. 10 the words "Open Source", "quelloffen", "Freie Software", "Linux", "LibreOffice" and "OpenOffice" do not occur in any of the 15 volumes.
- No audit of the Land's move of the office workplace to open-source software (the government's "digitally sovereign workplace"): nothing in the Bemerkungen 2020-2026, in the Sonderberichte or in the Stellungnahmen titles. "Digitale Souveränität" does not occur in the volumes; "Cloud" occurs once (2016 No. 23, an unauthorised cloud store). The 2026 text announces a follow-up on the actual use of the funded open-source software, so a later volume may contain it.
- "Microsoft" occurs three times in a relevant sense: the enterprise agreement in 2018 No. 20, a reporting tool in 2020 No. 8, an office subscription as a grant-funded item in 2025 No. 16. None is a licence-cost finding with amounts.
- No municipal (Kommunalbericht) text on software in the period.
- Earlier than the period and therefore not recorded: Bemerkungen 2006 No. 25 (management of software licences, the origin of 2018 No. 20) and Bemerkungen 2007 No. 14 and Kommunalbericht 2005 No. 17, which the site search returns for "Linux". They were not opened; they are leads for an extension before 2012.
- Joint papers published on the LRH site but issued by all federal and Land audit courts, so not LRH audits: "IT-Mindestanforderungen 2025" (https://landesrechnungshof-sh.de/file/it-mindestanforderungen-2025.pdf, read) asks, when IT is procured, to avoid product and supplier dependencies ("Lock-In"-Effekte), to consider life cycle and reuse (Nachnutzung), and lists digital sovereignty as a risk dimension; the 2020 edition is returned by the site search for "quelloffen" and was not opened; "Handreichung zu IT-Verbünden und IT-Kooperationen" (May 2020) was downloaded and contains none of the search terms above. These belong to a national-level record, not to this body.

## What could not be read

Nothing was blocked: all pages and PDFs returned HTTP 200 and all PDFs have a text layer. Not opened for lack of relevance in the title: the Sonderbericht "Digitalfunk BOS 2016", the Stellungnahmen on the draft budgets (2013-2027) and the press releases.

## Open item of #23 for this body

- "Does a regional audit body compare open-source and proprietary costs?" For Schleswig-Holstein the answer is no for 2012-2026: the only open-source text is 2026 No. 10 (already recorded), which questions grants for new open-source development where comparable software existed, and it gives no cost comparison. The item stays open until the LRH publishes the announced follow-up or audits the office-workplace migration.
- The institution record in the imported directory has the old website and no citizen route; `body.json` gives the current site, the search URL and the contact page.


## Verification

Checked 2026-12-28 (verifier agent). body.json URLs (home, publications, search, contact, mandate pages) all return HTTP 200. No candidate duplicates audit/data/audit_cases.jsonl or audit/review/new_case_candidates.jsonl (only bm2026_tz10 is there, not proposed here).

- cand-1e33d0b9cc32: corrected - URL ok (200 pdf), figures 1.4m/4.2m (p.133) and knapp 1 Mio (pp.136-137) match; summary clarified: the 2023 price comparison found roughly equal five-year costs, and the federation had first denied contracting-authority status. oss=none correct (no open-source in text).
- cand-309ff5035467: confirmed - URL ok; sections 17.1-17.8 and EUR 10m (pp.137-138) match; oss=none correct.
- cand-c28d40bc622d: confirmed - URL ok; 14 % (17.4, p.123), 2016-2018 waived charges, award-note gaps (17.7) all match; oss=none correct.
- cand-0d2b0ab8a7ad: confirmed - URL ok; EUR 750m (18.1, p.129), 22-32m / 4-6 % (18.2, pp.130-131), 3.6 % raise all match; oss=none correct.
- cand-a991cb7736b5: corrected - URL ok; EUR 2.5m, 245k, 8.8m (p.205, summary p.204) and 25.3 match; wording fixed: the text does not say Dataport operates the database, only that it develops, maintains and supports it. oss=none correct.
- cand-0c93994ce9a9: confirmed - URL ok; text 20.1-20.8 matches the summary (2004/05 audit, finance committee deadline 31.12.2006, tool awarded July 2016, no service description Nov 2017); no amounts in section, correct; oss=none correct (Microsoft enterprise agreement mentioned only as licence control).
- cand-cb349dd0da82: confirmed - URL ok; 23m/7m (20.5, p.144) and over 200 T EUR (20.6, p.146) match; 12 Laender and 2013 statement quoted in 20.2; oss=none correct.
- cand-89ef8f47ab1b: corrected - URL ok; EUR 23.1m (8.4, p.46), 9.2m (p.45), about 1m per month (p.45, summary p.41), 2003 call for market search (8.1), award April 2011, statement to 2028 (p.47) all match; only the date of the pensions module made precise (March 2014 introduction, April 2014 first payments). oss=none correct.
- cand-00a7224d016b: confirmed - URL ok; EUR 160k x 3 stages, almost 350k, almost 630k plus 93k (13.6, p.83), missing economic study (13.4, p.82), no alternatives examined (13.2) all match; oss=none correct.
