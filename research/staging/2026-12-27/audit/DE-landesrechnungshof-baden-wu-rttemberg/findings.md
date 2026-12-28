# Rechnungshof Baden-Württemberg (DE) — audit-observatory research, 2026-12-27

Issue #23 (regional audit bodies), follow-up of #21. Agent research run (Claude subagent), not reviewed by a person. Consulted 2026-12-27.

## The body and how to search it

- Official name: **Rechnungshof Baden-Württemberg** (the task label "Landesrechnungshof Baden-Württemberg" is the generic term; the body calls itself Rechnungshof). Website: https://rechnungshof.baden-wuerttemberg.de/
- Mandate (page "Aufgaben", https://rechnungshof.baden-wuerttemberg.de/ueber-uns/aufgaben/): audits the whole budget and financial management of the Land, including state enterprises, universities, shareholdings and the public broadcaster. The page "Prüfungshinweise" states that municipal bodies are audited by the municipal audit offices and the Gemeindeprüfungsanstalt, not by the Rechnungshof.
- Publications: https://rechnungshof.baden-wuerttemberg.de/veroeffentlichungen/ — yearly report to the Landtag ("Denkschrift" until 2024, "Jahresbericht" from 2025), published as one PDF per contribution ("Beitrag"), plus "Beratende Äußerungen / Sonderberichte" (advisory opinions, some hosted as Landtag printed papers on landtag-bw.de).
- Search: https://rechnungshof.baden-wuerttemberg.de/suche/ — a full-text search (TYPO3 ke_search) over contributions, advisory opinions, press releases and the parliamentary follow-up pages. It works with a plain GET request: `/suche/?tx_kesearch_pi1[sword]=<term>&tx_kesearch_pi1[page]=<n>`. It also searches inside the PDFs. Multi-word queries are OR-like and noisy ("Lock-in" gives 1,653 hits, "Freie Software" 238, none relevant), so single German compound words work best.
- Channel for the public: https://rechnungshof.baden-wuerttemberg.de/kontakt/pruefungshinweise-an-den-rechnungshof/ ("Hinweise von außen sind für uns wichtige Informationsquellen": hints on matters worth auditing can be sent by e-mail; the court decides at its own discretion and has no duty to audit). A separate page exists for the whistleblower-protection reporting office.
- All PDFs read were text PDFs (pdftotext); nothing needed OCR. The site answered every request; 5 seconds or more were kept between requests.

## Queries used (site search, 2026-12-27)

Open Source (18 hits) · Softwarelizenzen (9) · Lizenzen (17) · Lizenzmanagement (5) · Lizenzkosten (1) · Herstellerabhängigkeit (3) · Anbieterabhängigkeit (0) · Lock-in (noise) · Wirtschaftlichkeitsuntersuchung IT (70) · BITBW (70, pages 1-4) · Cloud (22, pages 1-2) · digitale Souveränität (110, page 1) · Fachverfahren (86, pages 1-2) · Software (127, pages 1-3) · Informationstechnik (45, pages 1-3) · Eigenentwicklung (11) · Nachnutzung (2) · Microsoft (13) · Linux (1) · Dataport (1) · Komm.ONE (4) · Bildungsplattform (8) · ella (6) · Freie Software (noise) · Quellcode (0) · SAP (0) · Digitalisierung Schulen (noise).

## Already recorded for this body (not duplicated)

- Denkschrift 2022, Beitrag Nr. 6 — Landes-IT zwischen Cloud und digitaler Souveränität (imported case).
- Jahresbericht 2025, Beitrag Nr. 10 — IT-Arbeitsplätze in der Steuerverwaltung (cand-800281f979fe).

## What was found: 11 candidates (all read on the primary PDF)

| Year | Document | Why it matters | Open source in the text |
|---|---|---|---|
| 2026 | Jahresbericht 2026, Nr. 5, Digitale Zugänge zur Verwaltung | Reuse between administrations ("Einer für Alle"): jointly financed online services not reused by all Länder, one ended by rising maintenance cost | none |
| 2025 | Jahresbericht 2025, Nr. 5, Rechenzentren und Netze | Outsourcing to external providers = risk of long-term product dependence; restrictive line, Land infrastructure first | none |
| 2024 | Denkschrift 2024, Nr. 9, Informationstechnik bei ForstBW | Cloud-only IT at one international provider chosen without market exploration in depth and without the required economic-efficiency study; dependence on licence-model and price changes | none by the court; only in the ministry's reply |
| 2023 | Denkschrift 2023, Nr. 10, Lernmanagementsysteme | An open-source and a commercial SaaS learning platform run in parallel; court asks to evaluate and possibly choose one, counting maintenance and operating costs | **explicit** (side by side, no cost comparison) |
| 2021 | Denkschrift 2021, Nr. 8, Management der IT-Lizenzen | No overview of licences and their use, no software metering, purchases outside framework contracts; licence pool and unused-software detection recommended | none (open source named once as a strategic direction) |
| 2020 | Denkschrift 2020, Nr. 13, IT des Landesamts für Besoldung und Versorgung | Over-licensing; self-built applications cost at least EUR 14.4m a year; open-outcome make-or-buy review including other Länder's solutions | none |
| 2019 | ASV-BW, Gutachtliche Äußerung (Landtagsdrucksache 16/6216) | Ministry chose new development against the feasibility study that preferred adapting an existing product (another Land's system named); efficiency calculation written after the award; EUR 47m against EUR 4m | none |
| 2017 | Denkschrift 2017, Nr. 6, Registraturverfahren und E-Akte | Follow-on orders worth several times the tendered EUR 360,000 awarded directly; flawed benefit side in the e-file efficiency calculation | none |
| 2016 | Denkschrift 2016, Nr. 14, Landeszentrum für Datenverarbeitung | Mix of Linux/Windows and Microsoft Office/Open Office treated as heterogeneity to consolidate; project notifications without comparative calculations | adoption only |
| 2012 | Denkschrift 2012, Nr. 7, Länderübergreifende IT-Programme | Rules for free reuse of public software between administrations outdated; vendor licence terms and retained marketing rights block reuse | none |
| 2012 | Denkschrift 2012, Nr. 15, Gemeinsame DV-Stelle der Justiz | Economic-efficiency studies only for isolated measures; replacement purchases are not exempt | none |

Candidate IDs are derived from the `url` field exactly as written (including `#page=`).

### Reading across the eleven

- **Open source versus proprietary.** Only one new text sets an open-source and a proprietary product side by side (2023, learning management systems), and it gives no cost comparison and does not say which to keep. Together with the two records already in the observatory (2022 Nr. 6, 2025 Nr. 10) and the 2021 licence audit, the court's line is: reduce vendor dependence, treat open source as one strategic direction, give no price comparison. The 2016 text on the tax data centre shows the earlier view, in which the open-source/proprietary mix was mainly a cost of heterogeneity.
- **Missing options or economic assessment.** This is the body's most frequent software finding: 2012 Nr. 15, 2016 Nr. 14, 2017 Nr. 6, 2019 ASV-BW, 2020 Nr. 13 (as a recommendation), 2024 Nr. 9. The ASV-BW opinion is the strongest: the option table of the feasibility study is printed and the choice against it is documented as unexplained.
- **Licences.** 2021 Nr. 8 is a Land-wide licence-management audit; it gives no total of licence spending and no count of unused licences, because the Land had no usage data. 2020 Nr. 13 reports over-licensing at one office, without a figure.
- **Reuse between administrations.** 2012 Nr. 7 and 2026 Nr. 5 frame the topic fourteen years apart; 2019 ASV-BW shows a reuse option that was available and not taken.

## Read and not proposed as candidates

Read on the primary PDF (lead paragraph plus all passages on licences, dependence, economic-efficiency studies, in-house development, reuse, sovereignty), nothing specific enough for the observatory:

- Jahresbericht 2026, Beitrag Nr. 14, Informationstechnik und Digitalisierung in der Justiz — positive overall; "Einer-für-alle" and a sovereign justice cloud mentioned, no finding on licences or dependence.
- Denkschrift 2024, Nr. 6, Informationstechnik bei Vermögen und Bau — own servers outside the central Land IT; no software-purchase finding.
- Denkschrift 2023, Nr. 7, IT der Regierungspräsidien (inventories should include licences) and Nr. 19, Landesarchiv.
- Denkschrift 2022, Nr. 5, Strategische Steuerung der Landes-IT — no Land IT strategy; the PDF carries Landtagsdrucksache 17/3005.
- Denkschrift 2021, Nr. 14, IT des Landesamts für Geoinformation und Landentwicklung (external providers, knowledge transfer to avoid lasting dependence) and Nr. 21, Digitale Zukunftskommune@bw.
- Denkschrift 2020, Nr. 24, IT bei Kunst- und Kultureinrichtungen.
- Denkschrift 2018, Nr. 7, Flüchtlingsmanagement/MigVIS (an economic-efficiency calculation is asked for the successor system) and Nr. 12, IT der Landesanstalt für Umwelt (no reliable overview of applications and licensing).
- Denkschrift 2017, Nr. 11, IT der Messnetze (licences managed by the units themselves; licence management is a statutory task of the Land IT authority since 1 July 2016).
- Denkschrift 2016, Nr. 6, Finanzierung von IT-Projekten, and Nr. 7, Outsourcing der Bürokommunikation (the court's cost comparison found the tendered external operation of about 12,500 workplaces cheaper than in-house operation; "make or buy" to be asked again by the Land IT authority).
- Denkschrift 2015, Nr. 11, IT-Neuordnung im Finanzressort; Denkschrift 2014, Nr. 7, Informatikzentrum Landesverwaltung; Denkschrift 2013, Nr. 12, Bürokommunikationssystem im Ministerium für Ländlichen Raum.

Of these, 2016 Nr. 7 (outsourced versus in-house office IT, with a cost comparison by the court) and 2021 Nr. 14 could be added later if the observatory wants in-house versus external operation as its own theme; they were read only in the passages named above, so they are not proposed now.

## What was not found

- No report that quantifies an open-source versus proprietary cost comparison, and none on a return from open source to proprietary software.
- No audit of direct awards to the in-house IT bodies (BITBW is a Land authority with a statutory duty of use; Komm.ONE, the municipal IT institution in which the Land holds a share, appears only as partner for a joint data centre in 2025 Nr. 5 and in 2026 Nr. 5). Municipal IT is outside this body's mandate.
- No separate report on the stopped education platform "ella" was returned by the site search (queries "ella", "Bildungsplattform"); only the successor project (2023 Nr. 10) and the ASV-BW opinion, whose Landtag mandate names both. A separate opinion may exist as a Landtag printed paper; not searched on landtag-bw.de.
- Pre-2012 contributions exist and were left out as outside the period (hits only, not read): Denkschrift 2001 (Bestandsmanagement, Softwarebeschaffung und -nutzung), 2002 Nr. 6 (Kosten der IuK in Ministerien: Eigenbesorgung oder Outsourcing), 2005 Nr. 4 (Externes oder internes IuK-Outsourcing), 2005 Nr. 19 (FISCUS), 2011 Nr. 4-6 (E-Government, IuK-Ausgaben für Dienstleistungen Dritter, Serverlandschaft), and the 2009 advisory opinion on reorganising the Land's IT.

## What could not be read, and limits

- Nothing was blocked and nothing needs OCR.
- The archive of advisory opinions (https://rechnungshof.baden-wuerttemberg.de/veroeffentlichungen/beratende-aeusserungen-sonderberichte/archiv/, 9 pages) was browsed on page 1 only; pages 2-9 were covered through the full-text search, not page by page.
- The parliamentary follow-up pages ("Parlamentarische Behandlung", which record what the Landtag decided on each contribution) were seen as search hits and not read; follow-up is therefore not recorded for any candidate.
- The bar charts in 2023 Nr. 10 (number of schools per system) are not reliably assignable from the extracted text, so the per-system counts are not quoted; the text statement that the open-source system is the most used is.

## Open items of #23 touched

- **Regional audit bodies, Germany, Baden-Württemberg:** covered; 11 candidates, body.json filled, search route documented. Stays open only for the human review of the candidates and for the parliamentary follow-up.
- **"To be checked" note in the existing record cand-800281f979fe** (2025 report cites the 2022 Denkschrift as Drucksache 17/3306 while the 2022 PDF shows 17/3006): partly answered. Jahresbericht 2025, Beitrag Nr. 5 (footnotes 1 and 3) cites Beitrag Nr. 5 as 17/3305 and Nr. 6 as 17/3306, while the 2022 PDF of Beitrag Nr. 5 itself shows 17/3005. The 2025 report therefore uses 33xx consistently and the 2022 PDFs 30xx; which is the correct Landtag number was not checked on landtag-bw.de.
- **Updated open-source versus proprietary cost comparison in a German audit text (gap from #21):** stays open for this body; none found in 2012-2026.


## Verification

- cand-3c78fba8d1aa (2026) — confirmed: PDF opened (200, application/pdf); Jahresbericht 2026 Nr. 5, sections 5.2.3 EfA, Universalprozess (not yet OZG-Hub compatible), FIT-Connect match the summary; no open-source mention; no amounts. Locator page=5 not individually checked.
- cand-49c72073b9b8 (2025) — confirmed: Section 5.2.2.4 and recommendations read in the PDF; sovereignty tension, restrictive line, priority of Land infrastructure over outsourcing, Kompetenzzentrum Cloud at BITBW, ministries broadly agree, all match; no open-source mention, no amounts.
- cand-bed7c24b2ba8 (2024) — confirmed: Sections 9.1, 9.2.2, 9.3.3, 9.4.2 read; claims on rapid exclusion of BITBW/own DC/housing, missing Wirtschaftlichkeitsuntersuchung, single-provider cloud, licence/price dependence, CIO not involved, and open source only in Interior Ministry reply all match; oss_comparison 'none' correct for the court's own text. 'Sovereignty target mismatch' paraphrases section 9.2.3 on Cloud-Strategie 2020 (own solutions in foreground); acceptable.
- cand-3f0b1f3a46cc (2023) — confirmed: Read Denkschrift 2023 Nr. 10 (Landtagsdrucksache 17/5110) sections 10.1-10.3.4; Moodle (free software) and itslearning (commercial, SaaS) described side by side, survey 3,138/3,043/1,568, parallel operation criticised, recommendation 10.3.4, amounts (knapp 30 Mio, 30 Mio p.a. 2023-2026, 4,2 Mio March 2023) and locator PDF p.3 / printed p.118 all match. 'explicit' kept: the text sets the open-source and the proprietary system against each other (parallel operation, choose one) though without cost comparison.
- cand-6ee0cc9b0fd3 (2021) — confirmed: Read Denkschrift 2021 Nr. 8 sections 2.1-2.3, 3.1-3.4; six vendors, up to ~800 person-days and >EUR 1m a year (PDF p.3, printed 105), no software metering, licence pool, usage-based charging, office suite patches until autumn 2025 and 'Cloud-Technologien, Open Source und digitaler Souveränität' all match; no open-source/proprietary comparison, 'none' correct.
- cand-dcb4c64356e2 (2020) — confirmed: Read Denkschrift 2020 Nr. 13; 48 of 88 FTE, 4.9m staff + 2.4m external = 7.3m, at least 14.4m a year, ~40,000 extra cost, recommendation make-or-buy incl. other Länder/cooperation/standard software, ministry reply, locators (PDF p.2/3/5, printed 134/135/137) all match; no open-source mention.
- cand-e6ef43b55c0c (2019) — confirmed: Read Landtag-Drucksache 16/6216 (Mitteilung des Rechnungshofs, 2 May 2019; opinion under section 88(3) LHO, 78 pp). Cooperation with Bayern 2006, 13 years, 47m minimum total, ~11m BW development vs ~1m share of 4m frame, WiBe ~4m after award and never updated, 'Wirtschaftlichkeit ... nicht belegt', 2004 feasibility study Table 1 (Mindestkosten in Mio. Euro 3.65/2.30/1.65/6.00/1.90, ranking, preferred LuSD from Hessen), 2015 vs 2008, E 1 mandatory use: all match; locators PDF p.11 and p.25 verified. No open-source mention (grep), 'none' correct.
- cand-5e947145da05 (2017) — confirmed: Read Denkschrift 2017 Nr. 6 (title confirmed); 360,000 award 2006, >24 vs 8 months, 100-120 vs 500 users, freihändig follow-ons, >1m since 2006, 500k vs 90k operation, E-Akte WiBe 55.3m / 236.0m / benefit 308.8m with the court's criticism, recommendations: all match; locators PDF p.3/5/6 (printed 68/70/71) verified. No open-source mention (grep), 'none' correct.
- cand-9565e2f62c8f (2016) — confirmed: Read Denkschrift 2016 Nr. 14 (LZfD): 465 FTE in 2014, missing KLR/full-cost pricing, project notifications without traceable economic calculations, know-how transfer, and the quoted sentence on UNIX/Linux/Windows, Microsoft Office and Open Office (PDF p.5) match; recommendation to consolidate; no amounts. 'adoption_only' is correct (OSS only recorded as in use). Cross-reference to Jahresbericht 2025 Nr. 10 (cand-800281f979fe) is consistent with that record.
- cand-ca2c81a72d59 (2012) — confirmed: Read Denkschrift 2012 Nr. 7: Kieler Beschlüsse (last updated 1979), standard products blocked by vendor licence terms, service-bw marketing rights left to the contractor, wrong Königsteiner-Schlüssel cost shares (these two are cited as examples from earlier Denkschriften 2004/2011, not new findings), recommendations incl. IT-Planungsrat: match; no open-source mention, no amounts, 'none' correct.
- cand-6bdffaef0d78 (2012) — corrected: Read Denkschrift 2012 Nr. 15 (Justiz DV-Stelle): section 2.5 (35 Vorhabensanzeigen ~600 vs 480 person-years, WiBe only for isolated measures, forumSTAR rolled out four years without staffing analysis), ministry reply (EU directive for regisStar) and court answer match. Correction: summary said 'no software amounts are given' and amounts was empty, but the text gives IT figures (2.2 IT budget 86.6m, 65m spent 2009-10; forumSTAR 23m accrued mid-2011, 31m by 2015); added to amounts and fixed the sentence. No open-source mention; 'none' correct.
