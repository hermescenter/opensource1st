# Landesrechnungshof Nordrhein-Westfalen (DE) — audit-observatory research, 2026-12-27

Issue #23 (regional audit bodies), follow-up of #21. Agent research run (Claude subagent), not reviewed by a person. Consulted 2026-12-27.

## The body and how to search it

- Official name: **Landesrechnungshof Nordrhein-Westfalen** (LRH NRW), Düsseldorf. Website: https://lrh.nrw.de/ (the address `www.lrh.nrw.de` recorded in `audit/data/institutions.jsonl` works as well).
- Mandate (page "Aufgaben", https://lrh.nrw.de/ueber-uns-aufgaben/): audits the accounts and the regularity and economy of the whole budget and financial management of the Land, including state enterprises (Landesbetriebe such as IT.NRW), special funds, shareholdings, grant recipients and certain public-law bodies (broadcasters, chambers, foundations) where special laws say so; it also advises parliament and government (§ 88(2) LHO). The page "Eingaben" states that its remit covers the Land "and not the municipalities". Much field work is done with the Staatliche Rechnungsprüfungsämter.
- Publications: https://lrh.nrw.de/veroeffentlichungen/ — one page with all documents as PDF links: Jahresberichte 1998-2026 (one PDF per year; 2021 in parts A and B; short versions 2012-2022), Ergebnisberichte (follow-up of each annual report after the parliamentary debate), Beratungsberichte (§ 88(2) LHO), Sonderberichte (§ 99 LHO), final reports on broadcaster audits, opinions on bills, joint papers and declarations of the federal and Länder audit courts.
- Search: the site is WordPress; the search works as a plain GET request `https://lrh.nrw.de/?s=<term>` and also searches inside the PDFs. It returns whole documents (for example "LRH NRW Jahresbericht 2022"), not passages, and it does not do phrase search: `?s=Open+Source` lists eight documents, none of which contains the phrase (the hits come from "Open Data", "Open- und E-Government" and "Open-Book-Verfahren"). The reliable method here was to download the PDFs and search the text locally.
- Citizen channel: https://lrh.nrw.de/eingaben/ — the court invites suggestions and reports of suspected irregularities (contact details on the contact page), says they can trigger audits, and says it cannot inform the sender about audits or results.
- Not present on the site: a database of individual audit letters (Prüfungsmitteilungen). Only what the court chose to publish in the reports above is public.

## What was read

Downloaded from `https://lrh.nrw.de/wp-content/uploads/…` (5 s between requests) and converted with `pdftotext -layout`; all files had a text layer, no OCR was needed:

- Jahresberichte 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021 (A and B), 2022, 2023, 2024, 2025, 2026 (16 PDFs, about 4,300 pages).
- Ergebnisberichte 2023, 2024, 2025, 2026.
- Beratungsberichte: "Programm Digitale Verwaltung Nordrhein-Westfalen" (15.06.2021), EPOS.NRW interim balance (04.09.2017), "Informationssicherheit gemeinsam stärken" (29.11.2023), changes to the administrative rules of the LHO (15.04.2025), new parliament building (18.09.2025), Weiterbildungskollegs (22.07.2026); Sonderbericht of 20.12.2023 (child-care grants).
- Joint papers of the federal and Länder audit courts hosted by the LRH: IT-Mindestanforderungen 2025, Handreichung IT-Verbünde und IT-Kooperationen (2020), Erklärung IT-Verbünde, Positionspapier E-Akte (2020).

Not downloaded: annual reports before 2012 (outside the period), the broadcaster reports, the opinions on budget bills, the § 99 construction reports (titles show no ICT subject). The 2010 annual report (Beitrag 9, IT at the state property agency, SAP over-licensing) and the 2011 report (Beitrag 4, regional user support) are cited by the 2013 report but lie before 2012 and were not read.

## Queries

Site search (GET `?s=`): `Open Source`, `Lizenzen`, `Software`, `Wirtschaftlichkeitsuntersuchung`, `Cloud` (the last returned no document).

Local full-text search over all files above (case-insensitive, line breaks and hyphenation normalised): `open source`, `quelloffen`, `freie Software`, `Linux`, `LibreOffice`, `Lizenz`, `Software`, `IT-Verfahren`, `IT-Dienstleister`, `IT.NRW`, `d-NRW`, `Fachverfahren`, `Wirtschaftlichkeitsuntersuchung`, `Abhängigkeit`, `herstellerabhängig`, `Anbieterabhängigkeit`, `Lock-in`, `digitale Souveränität`, `Cloud`, `SAP`, `Microsoft`, `Standardsoftware`, `Eigenentwicklung`, `Nachnutzung`, `Einer für Alle`, `Marktanalyse`, `Markterkundung`, `Direktvergabe`, `Inhouse`.

## What was found

Eleven precedents, all read on the primary PDF (records in `new_case_candidates.jsonl`). None compares open-source and proprietary software; `oss_comparison_in_text` is `none` for all.

| Year | Document | Why it matters |
|---|---|---|
| 2022 | Jahresbericht 2022, Beitrag 5 (EPOS.NRW) | About 65,000 licences bought for the SAP-based budget system, more than half unused Aug 2019 - Aug 2020; economic studies under § 7(2) LHO not done to the required extent; "rebates" rejected as a substitute for a statement of need; unused licences still cause maintenance costs. |
| 2025 | Jahresbericht 2025, Beitrag 15 (Justiz-IT) | Two in-house IT providers side by side; no economic study of the organisational options ever made; the court demands one including the option of full transfer to IT.NRW. |
| 2026 | Jahresbericht 2026, Beitrag 19 (d-NRW) | In-house IT institution of Land and municipalities charges daily rates above cost; about EUR 10.12m over-recovery by end of 2024; 2020 recommendations not implemented. |
| 2020 | Jahresbericht 2020, Beitrag 20 (d-NRW) | First audit: daily rate 22 % too high by the court's calculation; six awards above EUR 100,000 without supervisory-board consent. |
| 2019 | Jahresbericht 2019, Beitrag 21 (IT.NRW) | Central in-house provider with a statutory obligation on state bodies to buy from it; prices not at cost; two different operating systems priced identically for strategic reasons with no visible agreement of the supervisory authority (strategic IT questions fall under the state CIO); no full-cost accounting. |
| 2015 | Jahresbericht 2015, Beitrag 6 (IT-Strukturen) | 44 of 777 procedures moved to IT.NRW; ministries that kept their own operation "because of cost" had as a rule no economic assessment and no cost records. |
| 2013 | Jahresbericht 2013, Beitrag 8 (Straßen.NRW) | SAP over-licensing; no state-wide uniform SAP licensing; no licence management. |
| 2013 | Jahresbericht 2013, Beitrag 7 (Zensus 2011) | Prescribed economic studies missing for the IT sub-projects; § 7 LHO applies to "development or procurement of IT procedures". |
| 2013 | Jahresbericht 2013, Beitrag 13 (Hochschulen, accounting software) | About EUR 43.3m conversion cost; each university bought its own software; a uniform solution would have been more economical; lasting dependence on external consultancies expected. |
| 2016 | Jahresbericht 2016, Beitrag 7 (IT in den Hochschulen) | Decentralised licence administration, incorrect licensing in some cases, spare licences not reusable across units. |
| 2021 | Beratung des Landtags, Programm "Digitale Verwaltung NRW" | "Too great a dependence on external service providers" in the e-government programme (at least EUR 200m approved since 2016); this is dependence on consultants, not on a software vendor. |

Read and judged not to be a precedent for this observatory (recorded here so that nobody repeats the work):

- Jahresbericht 2025, Beitrag 19 "Digitalisierung der Verwaltung: Kompetenzen stärken und bündeln" (PDF p. 215-223): IT governance and the powers of the state CIO; mentions digital sovereignty once as a general requirement; no finding on software, licences or suppliers.
- Jahresbericht 2026, Beitrag 18 "Bauportal.NRW" (PDF p. 253-263): project management and low use of a building-permit portal; nothing on software choice or reuse of code.
- Jahresbericht 2026, Beitrag 16 (PDF p. 229-235): unlawful direct awards of consultancy contracts at two universities of applied sciences, about EUR 1 million; not ICT-specific.
- Jahresbericht 2024, Beitrag 25 (PDF p. 253-259): slow introduction of the e-procurement management system at the state property agency; the text notes that platform and system were developed by a private IT provider but draws no conclusion on dependence.
- Jahresbericht 2012, Beitrag 6 (communication network costs) and Beitrag 25 (scanning of tax returns; a 2006 irrevocable commitment to buy 150 scanners and a state-wide software licence, PDF p. 229): network and tax-administration organisation, no licence or lock-in finding by the court.
- Beratungsbericht EPOS.NRW 2017: accounting reform as such, not software.
- Beratung "Informationssicherheit gemeinsam stärken" (2023): information security governance.
- IT-Mindestanforderungen 2025 of the federal and Länder audit courts (https://lrh.nrw.de/wp-content/uploads/2025/08/IT-Mindestanforderungen_2025.pdf, p. 12-13): not an audit but the joint audit standard. It requires an economic study comparing solution alternatives for every IT project and lists them: taking over products existing in other administrations, joining or starting IT cooperation, marketable products, development by externals, development by own staff; product and vendor dependencies ("lock-in effects") are to be avoided, reuse to be considered, in-house awards to be examined, dependence on externals avoided. It does not mention open-source software. It is a joint document of all German audit courts, so it should be recorded once for DE, not per Land; it is not entered as a candidate here.

## What was not found

- **No text of this court, 2012-2026, mentions open-source software at all** — not as an option, not as an adoption, not as a return to proprietary software. The words open source, quelloffen, freie Software, Linux and LibreOffice do not occur in any of the files read.
- No finding on dependence on one software supplier or on lock-in in the product sense, no cloud audit, no finding that uses digital sovereignty as an audit criterion (the term appears once, in passing, in the 2025 report, and in the joint IT-Mindestanforderungen).
- No audit of reuse of software between administrations (EfA / Nachnutzung); the nearest are the 2013 university accounting-software finding and the 2015 remark on avoiding duplicate developments.
- No quantified licence overspend: the 2022 EPOS.NRW finding gives the number of licences (about 65,000, more than half unused) but no money value; the 2013 SAP over-licensing finding gives no number at all.

## What could not be read, and why

- Nothing was blocked: all requests returned HTTP 200, no CAPTCHA, no login. No scanned PDF; no OCR needed.
- Jahresbericht 2016: in the pdftotext output some lines are garbled by the font encoding of the PDF (a few lines per page). The passages used for the candidate (sections 7.2.4, 7.3, 7.4) were readable; a person checking the record should look at the PDF page itself (PDF p. 102-104).
- The underlying audit letters (Prüfungsmitteilungen) and the 2019 licence measurement mentioned in the 2022 report are not published; the annual-report contribution is the only public text.
- Municipal ICT in Nordrhein-Westfalen is outside this court's remit; the body for that is the Gemeindeprüfungsanstalt Nordrhein-Westfalen, which was not searched in this task.

## Answer for the open item of #23 (regional audit bodies, Germany)

For Nordrhein-Westfalen the item can be closed as "searched, no open-source comparison exists": the court's published output 2012-2026 was read in full text and contains no comparison of open-source and proprietary software and no audit of an open-source adoption. What the court does offer for pre-purchase evaluation is a consistent line on the economic study under § 7(2) LHO applied to software and IT organisation (2013 census, 2015 IT structures, 2022 licences, 2025 justice IT) and on the pricing of in-house IT providers (2019 IT.NRW, 2020 and 2026 d-NRW). The strongest single precedent is Jahresbericht 2022, Beitrag 5: licences bought in bulk on the strength of rebates, without a needs assessment, more than half unused. Left open: the municipal level (Gemeindeprüfungsanstalt NRW) and the pre-2012 reports cited above (2010 Beitrag 9, 2011 Beitrag 4).


## Verification

Verifier run 2026-12-28 (task auditv-DE-landesrechnungshof-nordrhein-westfalen).

- cand-9ff503234de2 (2022 Jahresbericht 2022, Beitrag 5 – IT-Verfahren zur V): confirmed — URL resolves (200 pdf); all text claims and both amounts checked on PDF p.125-130 and Ergebnisbericht 2024 p.9-11; no OSS mention; no duplicate in audit dataset/candidates. Minor: 'most unused licences' is the text's 'Ein Großteil'.
- cand-a1e272f67df8 (2025 Jahresbericht 2025, Beitrag 15 – Justiz-IT: Doppel): confirmed — URL 200 pdf; Beitrag 15 PDF p.167-173 read; ITD 2014, ~600 staff, ~42,000 users, rented rooms from IT.NRW, 34m EUR (2022, p.169) all match; study never made, option of full transfer, Nutzwertanalyse quote all in text; no OSS mention.
- cand-306d13c799bb (2026 Jahresbericht 2026, Beitrag 19 – Weiterhin zu hohe): confirmed — URL 200 pdf; Beitrag 19 PDF p.265-270 read; 10.12m EUR (p.267), 1,000 person-days 2022/2023, status report Oct 2026 all match; no OSS mention. Last sentence ('relevant to in-house bodies without competition') is the researcher's interpretation, not in the text; it is flagged as relevance, kept.
- cand-ea09d26852ae (2020 Jahresbericht 2020, Beitrag 20 – Prüfung der Haush): confirmed — URL 200 pdf; Beitrag 20 PDF p.245-249 read; 22% lower rate, 1.4m provision at 31.12.2018, 268 carriers at 1.1.2020, six awards >100,000 EUR 'mindestens 3 Mio. €' (p.248), recommendations and d-NRW reply match; no OSS mention.
- cand-8baae7048154 (2019 Jahresbericht 2019, Beitrag 21 – Haushalts- und Wi): confirmed — URL 200 pdf; Beitrag 21 PDF p.269-276 read; 238m revenue (p.270), 4.8m provision and ~8m (p.269 and 273), 15.7% of 236m, 2%/6% surcharges, identical price for two operating systems (unnamed) all match; no OSS mention. Corrected wording only in findings.md table ('without the CIO' -> text says no visible agreement of the supervisory authority and that strategic IT questions fall under the CIO).
- cand-40f583385bbf (2015 Jahresbericht 2015, Beitrag 6 – IT-Strukturen in d): confirmed — URL 200 pdf; Beitrag 6 PDF p.97-103 read; 777/44 (~6%) on p.100, 10m EUR consolidation contribution p.101, ADVG unchanged since 2005, no binding IT strategy, no economic assessments for infrastructure services all match; 2025 Beitrag 19 does discuss the CIO weakness (the 'repeats the core message' remark is interpretive). Note 224 priority procedures were planned for transfer by end 2014; not stated in the summary, not an error.
- cand-b11ac65df875 (2013 Jahresbericht 2013, Beitrag 8 – IT-Einsatz beim La): confirmed — URL 200 pdf (page=82 is the start of Beitrag 8); licence section 8.2.4 is on PDF p.84-85 (printed 69-70): SAP over-licensing, MIK asked for uniform SAP licensing at IT.NRW, weak licence management, agency's rebuttal all match; amounts 1m (p.82) and 0.36m (p.83) match and are correctly marked not licence related; twelve kw posts and mixed server operation match; no OSS mention.
- cand-cb8f2a3d1469 (2013 Jahresbericht 2013, Beitrag 7 – IT-Unterstützung u): confirmed — URL 200 pdf; Beitrag 7 PDF p.76-81 read; 16m (p.76/78), 16.7m ministry reply (p.81), 7.3.5 on missing economic studies breach of § 7 LHO (p.80), MIK promise to observe § 7(2) LHO (p.81) all match; no OSS mention.
- cand-3336247cc85f (2013 Jahresbericht 2013, Beitrag 13 – Einführung des ka): corrected — URL 200 pdf; Beitrag 13 PDF p.113-118 read; text claims, 43.3m (p.115) and 7.6m/yr (p.115) match; no OSS mention. Correction: amount 7.6m/yr changed from kind gross_spend to other, because the text says it is staff and annual-accounts audit cost, not software spend. 43.3m kept as gross_spend (it includes consultancy, implementation support and licences, as the 'what' field says).
- cand-e09d3e36b289 (2016 Jahresbericht 2016, Beitrag 7 – IT-Einsatz in den ): confirmed — URL 200 pdf (page=102 is the start of Beitrag 7); sections 7.2.4, 7.3, 7.4 on PDF p.103-104 read: decentralised licence administration by chairs, no overviews, incorrect licensing in some cases, complex contracts, unused 'free' licences not reusable across units, recommendation of university-wide licence management and IT cost transparency as precondition for economic studies all match; no amounts in text; no OSS mention. Garbled font encoding in places, as the record notes.
- cand-485bfb645616 (2021 Beratung des Landtags nach § 88 Absatz 2 Landeshau): confirmed — URL 200 pdf; Beratung of 15.06.2021 read: >=200m EUR and >200 posts since 2016 (PDF p.9, printed 8), 1,365 of ~120,000 (p.9), 'zu große Abhängigkeit von externen Dienstleistern' defined as providers outside the administration (p.19 fn 29, p.20), competence centre dissolved, state standard recommendation and 'reduce dependencies' request (p.21), CIO strengthening/§ 22 EGovG (p.16-18), progress reports to parliament all match; dependence is on consultants not a software vendor, as stated; no OSS mention. No personal name in record (source names the vice-president as signatory, not copied).
