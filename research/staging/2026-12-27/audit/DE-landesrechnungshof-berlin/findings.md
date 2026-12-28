# Rechnungshof von Berlin (DE) — audit-observatory research, 2026-12-27

Task `audit-DE-landesrechnungshof-berlin`, issue #23 (follow-up of #21). Agent research run (Claude subagent), not reviewed by a person.

## The body and how its publications can be searched

- Official name: **Rechnungshof von Berlin** (the task title says "Landesrechnungshof Berlin"; the body does not use "Landes-" in its name). Independent supreme Land authority under Art. 95 of the Berlin Constitution; tasks and powers in the Landeshaushaltsordnung (LHO). It audits the Land Berlin including the districts, public-law institutions (among them the in-house IT provider ITDZ and the universities) and, with the Brandenburg audit office, the regional broadcaster.
- Website: https://www.berlin.de/rechnungshof/
- Publications: https://www.berlin.de/rechnungshof/veroeffentlichungen/
  - Annual reports 2015-2026: https://www.berlin.de/rechnungshof/veroeffentlichungen/artikel.1338795.php
  - Older reports (2000-2018, in three-year pages): linked from https://www.berlin.de/rechnungshof/veroeffentlichungen/artikel.1342842.php
  - Other reports (advisory reports, opinions, broadcaster audits): https://www.berlin.de/rechnungshof/veroeffentlichungen/archiv/artikel.406252.php
  - Joint papers of the German audit offices (IT minimum requirements 2011/2016/2020/2025, guidance on IT cooperation 2020): https://www.berlin.de/rechnungshof/veroeffentlichungen/artikel.1342837.php
- Search: the only search is the generic site search, form action https://www.berlin.de/rechnungshof/suche.php (parameter `q`). **There is no publication database with full-text search.** From this datacenter address the search answered HTTP 403 ("Unerwünschter Zugriff / Forbidden access") on three queries (`Open Source`, `Softwarelizenzen`, `Wirtschaftlichkeitsuntersuchung IT-Verfahren`); not retried. The listing pages and the PDFs themselves were reachable with a normal browser User-Agent.
- Channel for the public: https://www.berlin.de/rechnungshof/service/ ("Service und Kontakt") states that the Court regularly receives tips and submissions ("Hinweise und Eingaben") from citizens, initiatives and companies, and links a contact form.
- Already in the dataset before this run: only the institution record `inst-8cb3dd44fc2d` and the website source check; no Berlin case and no Berlin candidate.

## Method

Because the search is not usable, the 16 annual-report PDFs 2012-2026 (2021 has two volumes) were downloaded from the official addresses (at least 6 s apart), converted with `pdftotext -layout` and searched locally. All are text PDFs; none needs OCR; the largest is 3.5 MB.

Keywords (regular expressions, case-insensitive): `Open.Source`, `quelloffen`, `Freie Software`, `proprietär`, `Lizenz`, `Herstellerabhängig|Herstellerbind|Lock-in|Abhängigkeit von (einem|dem) (Hersteller|Anbieter|Auftragnehmer|Dienstleister)`, `Wirtschaftlichkeitsuntersuchung`, `Markterkund`, `Eigenentwicklung`, `Standardsoftware`, `Softwarelösung`, `ITDZ`, `Cloud`, `Souveränität`, `Nachnutz|Einer für Alle|EfA`, `Fachverfahren`. Then the tables of contents were read for IT chapters and the relevant chapters were read (abstract, the passages with hits, statement of the administration, "Zusammenfassung und Erwartung").

## What was found (10 candidates, all from annual reports)

| Year | Chapter | Why it matters | OSS comparison |
|---|---|---|---|
| 2024 | Beitrag 5, OZG implementation, section 5.6 (PDF p. 136-138, 144-146) | Vendor-bound central application service (licences etc. 157,000 EUR in 2023; operating contract 1,210,900 EUR a year to 2028) set against the open-source OZG-HUB of two other Länder, offered for reuse without licence fees; contracts extended without examining the alternative, contrary to § 7 LHO; expectation to check reuse services before any vendor-bound procedure | **explicit** (qualitative; no cost figure for the alternative) |
| 2014 | Beitrag 6, SIDOK | 350 licences bought, 180 used, about 80,000 EUR a year avoidable; pilot reused a Bremen procedure; economic basis of the project abandoned | none |
| 2018 | Beitrag 23, Humboldt-Universität | 4,786 ERP licences bought in 2015 without requirements analysis or economic study, attracted by a year-end discount through the in-house provider's Land licence offer | none |
| 2015 | Beitrag 11, eGovernment@School | Licences and hardware bought too early, hardly used; up to 16 Mio. EUR disadvantage | none |
| 2012 | MODESTA (prosecution offices) | More than 1.5 Mio. EUR licence fees paid before use, never used; successor multi-Land system joined without economic study | none |
| 2021 Bd. 1 | Beitrag 5, ERDF monitoring system | Incumbent supplier re-commissioned without economic study or EU-wide tender; later switch to another Land's system again without weighing the alternatives found | none |
| 2021 Bd. 1 | Beitrag 2, migration to ITDZ | 380 Mio. EUR programme to move ICT operation to the in-house provider without planning documents, economic study or alternatives | none |
| 2013 | ISBJ youth welfare | No economic study; in-house provider as general contractor; "standard software" that could not be adapted; damage 3.8 Mio. EUR | none |
| 2022 | Beitrag 7, ITDZ financing | In-house provider must offer market prices but the service catalogue has no prices; market level not demonstrated | none |
| 2019 | Beitrag 10, ReLiV | No economic study; licence costs outside the budget (about 670,000 EUR plus 494,000 EUR maintenance) | none |

Notes on the records:

- Locators give the PDF page (usable in `#page=`) and, where it differs, the printed page; the T numbers are the report's margin numbers.
- In the 2018 chapter the abstract prints "rd. 873.000 €" and the body text "rd. 837.000 €" for the same licence purchase. Both are recorded as printed; which one is the misprint cannot be told from the report.
- For 2015, 2013, 2021 Beitrag 2 and 2022 only the abstract, the passages with hits and the summary were read, not every paragraph; each record says so.
- Company and product names of private vendors that appear in the reports are left out of the summaries (neutrality rule).

## What was not found

- **Open source**: in 16 reports the term occurs only in the 2024 report (three hits, all in Beitrag 5). No report audits an open-source adoption or a return to proprietary software; no quantified open-source/proprietary cost comparison. `quelloffen`, `Freie Software`, `proprietär`: no hits. (One incidental mention of an open-source office suite as a component in the 2012 MODESTA chapter.)
- **Lock-in / vendor dependency** as a named concept: no hits for `Lock-in` or `Herstellerabhängigkeit`; the nearest are "herstellergebundenes IT-Fachverfahren" (2024, T 150) and the incumbent-supplier finding of 2021 Beitrag 5.
- **Cloud and digital sovereignty**: `Souveränität` no hits; `Cloud` only as an item of the IT-emergency checklist (2018) and once in 2022, no audit finding.
- **Direct awards to the in-house IT provider as a procurement question**: not examined as such. The ITDZ chapters deal with financing, price transparency (2022, 2019), board pay (2022) and a separate collective agreement (2026, Beitrag 14, about 19 to 60 Mio. EUR extra staff cost; personnel matter, not recorded as a candidate).
- Chapters seen and not recorded because they add no new angle: 2016 Beitrag 9 (land-register procedure, no adequate economic study, § 7 LHO; only abstract and summary read), 2016 Beitrag 7 (IT steering, unrealised consolidation savings; abstract only), 2017 Beitrag 9 (consolidation of IT procedures; abstract only), 2022 Beitrag 13 (school digitalisation; abstract only), 2023 Beitrag 12 (aid-claim e-government, security concepts), the IT-security chapters of 2013, 2018, 2020, 2024, 2025, 2026.

## What could not be read, and why

- The site search (HTTP 403 from this address), see above. A person on a residential line could repeat the three queries; the local full-text search of all annual reports makes a miss unlikely for the annual reports, but not for the items below.
- Not downloaded and not read (time and politeness budget): the advisory reports listed under "Weitere Berichte", in particular `beratungsbericht-egovg-gpm.pdf` (E-Government Act, business-process management) — a plausible place for further findings; the press releases; annual reports before 2012 (2000-2011 are online, outside the task period).
- The joint papers of the audit offices of the Federation and the Länder hosted on this site (IT minimum requirements 2025, guidance on IT cooperations 2020, position on IT alliances) were not read: they are not audits by this body and belong to a separate item if #23 wants them.
- No scanned PDF met; nothing needs OCR.

## Answer for the open item of #23 (regional audit bodies, Berlin)

Narrowed, with one strong precedent. The Rechnungshof von Berlin has one text (Jahresbericht 2024, T 129-132, 145-146, 150) that explicitly sets an open-source solution reusable from other Länder against a vendor-bound product and criticises the missing economic examination before the contracts were renewed, plus nine precedents on unused or premature licences, missing economic or options studies and the in-house IT provider. It stays open on two points: the advisory reports were not read, and whether the 2024 expectation was followed (OZG-HUB examined before the next contract extension, due before 31 August 2028) can only be seen in later annual reports or in the parliament's follow-up; the 2025 and 2026 reports contain no hit for it.

## Verification

Verifier task `auditv-DE-landesrechnungshof-berlin`, 2026-12-28. Records are checked against the PDFs (pdftotext) one at a time.

- cand-3b76a7f8f102 (2024, OZG / BDA): confirmed - Text read (PDF pp. 123, 136-138, 144-146, T 129-132, 145-146, 150); URL resolves (200); explicit OSS vs vendor-bound comparison present (T 130, 132); amounts match; no duplicate in audit_cases or candidates.
- cand-0af8ac9146ff (2014, SIDOK): confirmed - Read PDF pp. 65-71 (T 88-96); title/year/body match; all amounts and locators match; no open-source mention in the text (grep), so 'none' is right; URL 200; no duplicates.
- cand-b47e85c7cbff (2018, HU Berlin ERP): corrected - Read PDF pp. 260, 272-277 (T 494-500): title, year, amounts (837k body / 873k abstract, 184k, 8-12.7 Mio) and locators match; no OSS mention. Only change: last sentence of summary_en reworded (the text does not say the preliminary study 'looked at one vendor's product', it describes a SAP-based approach).
- cand-a26abf031c38 (2015, eGovernment@School): confirmed - Read PDF pp. 110, 118, 119 (T 175-176); amounts and locators match; no OSS mention (grep). Minor: 'server boxes' is 'Datacenterboxen' in the text. URL 200.
- cand-686cc9a26f04 (2012, MODESTA): confirmed - Read PDF pp. 87-92 (T 140-149); amounts/locators match; OpenOffice only a technical instability mention, so 'none' is right. URL 200.
- cand-34c7efbb7a94 (2021 Bd 1, EFRE): confirmed - Read PDF pp. 63-67, 84-85 (T 91-97, 149); title/Beitrag 5, amounts and locators match; no OSS mention (grep); URL 200.
- cand-12b6a4749355 (2021 Bd 1, E-Government-Gesetz migration): confirmed - Read PDF p. 16 (abstract) and T 43-45 (printed pp. 40-41); 380 Mio and summary match; no OSS mention. URL 200.
- cand-438cd3660823 (2013, ISBJ): confirmed - Read PDF pp. 97-98, 103 and the passages on tender and acceptance (T 153-164); 3.8, 12.5, 1.9 Mio and locators match; no OSS mention (grep). URL 200.
- cand-0229e09f6b0e (2022, ITDZ financing): confirmed - Read PDF pp. 146-147, 151, 158-159, 162 (T 171-213); summary matches; no amounts (consistent); no OSS mention (grep). URL 200.
- cand-9e7dde223e2b (2019, ReLiV): confirmed - Read PDF pp. 140, 147 and T 211-213, 236; amounts (7.7 Mio, 670k, 494k, 60k) and locators match; no OSS mention (grep). URL 200.
