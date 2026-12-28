# Sächsischer Rechnungshof (DE, Sachsen) — audit-observatory research, issue #23

Run: 2026-12-27, agent research (Claude subagent), not reviewed by a person. Read-only, at least 5 s between requests to `www.rechnungshof.sachsen.de`, no OCR, no browser, no logins.

## The body and how its publications can be searched

- Official name: **Sächsischer Rechnungshof** (SRH), seat in Döbeln. Already in `audit/data/institutions.jsonl` as `inst-3663d3e3e78b` (directory entry only; no case and no candidate was recorded for Saxony before this run).
- Mandate: audits the budget and economic management of the Free State of Saxony (ministries, State enterprises, holdings) and, through its regional audit offices (Staatliche Rechnungsprüfungsämter), carries out the supra-local audit of municipalities, districts and their companies.
- Publications: <https://www.rechnungshof.sachsen.de/berichte.html>
  - Jahresberichte (annual reports): <https://www.rechnungshof.sachsen.de/jahresberichte.html>, archive <https://www.rechnungshof.sachsen.de/jahresberichte-archiv.html>. Each year offers the full text as one PDF per volume and a PDF with the short versions of all contributions.
  - Sonderberichte (§ 99 SäHO): <https://www.rechnungshof.sachsen.de/sonderberichte.html>
  - Beratende Äußerungen (§ 88(2) SäHO): <https://www.rechnungshof.sachsen.de/beratende-aeusserungen.html>
  - Gutachten (§ 88(3) SäHO): <https://www.rechnungshof.sachsen.de/gutachten.html>
- Search: <https://www.rechnungshof.sachsen.de/suche.html?searchTerm=…> (the portal search of sachsen.de). **It could not be used in this run**: the result list is rendered by JavaScript, and a plain HTTP request returns the same 49,458-byte page shell for every query (tested with "Open Source", "Softwarelizenz", "digitale Souveränität"). A headless browser was not allowed, so the site search was replaced by a full-text search of the primary PDFs (below).
- Citizen channel: <https://www.rechnungshof.sachsen.de/buergereingaben.html> ("Bürgereingaben"). The page says the court regularly receives tips from citizens, associations, citizens' initiatives and companies on possible maladministration or waste, forwards them to the competent audit department and may open audits on that basis, but may not tell the sender what followed and has no duty to audit. Contact is by post or through the general mailbox given on that page.

## What was read

All 28 annual-report full-text PDFs 2012–2026 (two volumes per year, except the single volumes of 2019 and 2020) and the advisory report "Digitalisierung an sächsischen Schulen" (2024) were downloaded from the official site, converted with `pdftotext -layout` (all have a text layer; none needs OCR) and searched. The titles of all Sonderberichte (2001–2021), Beratende Äußerungen (1995–2024) and Gutachten were read on the list pages; apart from the school-digitalisation report none concerns ICT or software, so the others were not downloaded.

Queries on the full text (case-insensitive regular expressions):

| Query | Result |
|---|---|
| `Open[- ]Source`, `quelloffen`, `Freie Software` | **0 hits in all 29 documents** |
| `digitale Souveränität` | 0 hits |
| `Cloud` | 0 hits in the annual reports; 5 in the school report (bandwidth, school-run cloud portals) |
| `Lock-in`, `Herstellerabhängig`, `Abhängigkeit von … Anbieter/Hersteller` | only the school report (the ministry's argument, PDF p. 40) |
| `Lizenz`, `Softwarelizenz`, `Überlizenzierung` | JB 2018-I Nr. 6, JB 2023-II Nr. 23, JB 2017-I Nr. 7, JB 2013-I Nr. 8; the short version of the 2018 item is reprinted in JB 2019 |
| `Wirtschaftlichkeitsuntersuchung`, `Wirtschaftlichkeitsbetrachtung` | many; the ICT ones are JB 2012-I Nr. 16 and 20, JB 2013-I Nr. 8, JB 2016-I Nr. 7, JB 2022-I Nr. 6, JB 2025-I Nr. 9 and the school report |
| `Inhouse`, `In-House` | JB 2024-I Nr. 16 (municipal IT company); JB 2018-I Nr. 14 (State transport-engineering company, not ICT-specific) |
| `Staatsbetrieb Sächsische Informatik`, `SID` | context in JB 2012-I Nr. 15, JB 2015-I Nr. 14, JB 2017-I Nr. 7, JB 2021 Teil I Nr. 13, JB 2023-II Nr. 23 |
| `Nachnutzung`, `Einer für Alle`, `EfA` | JB 2017-I Nr. 7 (reusable standard configuration), JB 2024-I Nr. 16, JB 2026-I Nr. 11 (only in a quoted strategy goal) |
| table-of-contents scan for `IT`, `Software`, `E-Government`, `Digital`, `Fachverfahren`, `Online` | the contributions listed below |

## What was found: 11 candidates, each read in the primary PDF

Recorded in `new_case_candidates.jsonl`:

1. **JB 2023-II Nr. 23, working-time IT systems** — 16 parallel products; licences for 17,862 accounts for 9,931 staff ("Überlizenzierung von fast 80 %"); vendors sell packs of 50 or 500; central licence provision recommended. Licence cost and unused licences.
2. **JB 2018-I Nr. 6, Software-Lizenzmanagement** — 469,000 licences, at least 70.8 M€, over 41,000 not installed (5.3 M€ purchase value); missing inventories, no retirement, no licence audits; ISO/IEC 19770 and central licence management demanded. The strongest licence precedent of this body.
3. **JB 2024-I Nr. 16, Komm24 GmbH** — municipal in-house IT company; in-house awards as the business model; the shareholders never checked whether open tenders would be more economic; partly uneconomic results.
4. **Beratende Äußerung "Digitalisierung an sächsischen Schulen" (2024)** — fragmented school software; the ministry invokes vendor lock-in against a single State solution; the court asks for an economic assessment of central versus decentral solutions. Lists the central State services (Nextcloud with OnlyOffice, BigBlueButton, moodle, Etherpad and others) and their use, without calling them open source.
5. **JB 2025-I Nr. 9, Bewerbermanagementsoftware** — failed software project; no economic assessment before the start (§ 7(2) SäHO); contractor seated in the steering committee.
6. **JB 2023-I Nr. 5, IT ohne Plan und Steuerung** (follow-up: JB 2026-I Nr. 21) — more than 70 M€ a year of IT spending without central steering; planning instruments suspended since 2019 and still not restored in 2025.
7. **JB 2022-I Nr. 6, Onlinewache** — no economic assessment and no alternatives shown for introduction or development; the missing interface costs about 1.7 M€ a year in manual re-entry.
8. **JB 2017-I Nr. 7, NSM-Standardsoftware** — one framework contract with one vendor; State-wide licence and reusable standard configuration recommended; non-uniform software decisions forgo savings.
9. **JB 2016-I Nr. 7, Projektcontrolling** (follow-up: JB 2020 Nr. 27) — 21 large IT and organisation projects, 675 M€; 13 without any economic assessment.
10. **JB 2013-I Nr. 8, Fallbearbeitungssoftware der Polizei** — purchase without economic assessment and without knowing total cost; negotiated procedure without notice ("only one company"), no market research on file; the vendor's market position against Länder buying separately; joint purchasing saved two federal authorities about 1 M€ in licences. Supplier dependence and direct award.
11. **JB 2012-I Nr. 16, forumSTAR** — 27 M€ project; Saxony alone develops its own forms instead of using those of the 10-Länder developer consortium, without economic assessment. Reuse between administrations.

**None of the eleven texts compares open-source and proprietary options, and none uses the term open source** (`oss_comparison_in_text: none` throughout).

## Read but not recorded as candidates

- JB 2026-I Nr. 11 "Umsetzung des Onlinezugangsgesetzes" (PDF p. 81–86): Saxony second to last among the Länder (995 services online, December 2025), weak steering, no cross-ministry financing. About service delivery, not software buying.
- JB 2022-II Nr. 27 (over 22,000 printers), JB 2021 Teil I Nr. 13 (5,796 smartphones and tablets, purchases without needs assessment), JB 2019 Nr. 7 (budget-management system SaxMBS: information security, missing interfaces): hardware or security focus; only the summary boxes and key paragraphs were read.
- JB 2015-I Nr. 14 "IT-Organisation im SMWA" (PDF p. 138–141): a wholly State-owned company acts as IT service provider of the road administration with a service range overlapping the State IT enterprise ("redundante Strukturen"); decentral IT procurement with award-file defects; centralised IT awards recommended. A lead for the in-house theme, read only from section 2.2.2 onward, therefore not recorded.
- JB 2012-I Nr. 15 "Optimierung der IT-Organisation" (PDF p. 144–147): the IT consolidation project failed; at least 8.3 M€ spent without adequate benefit. Read only in the summary and key paragraphs.
- JB 2012-I Nr. 20 "Elektronische Beschaffung" (PDF p. 164–167): 440 awarding offices; no economic assessment for the e-procurement project after 7 years. Procurement organisation in general, not software.
- JB 2014-I Nr. 23 (IT organisation at two universities of applied sciences) and JB 2018-I Nr. 14 (State transport-engineering company as in-house contractor): summary boxes only.

## What was not found

- No audit by this body, 2012–2026, of an open-source adoption or of a return to proprietary software, and no text with an explicit open-source/proprietary comparison.
- No audit on cloud use or digital sovereignty; neither term occurs in the annual reports.
- No audit specifically of the State IT enterprise (Staatsbetrieb Sächsische Informatik Dienste) as an in-house provider; it appears only as context.

## What could not be read, and why

- The site's own search results (JavaScript-rendered, see above).
- Annual reports before 2012: outside the requested period, not downloaded. JB 2013 refers to JB 2008 Nr. 48 "Integrierte Vorgangsbearbeitung Landespolizei" (cooperation between police forces on software), a lead outside the period.
- Individual audit letters (Prüfungsmitteilungen) are not published; only what enters the annual reports is public.
- The Landtag papers with the government's formal replies to the annual reports were not consulted.

## Open item of #23 for this body

Question: does this regional court of audit have precedents on software licences, lock-in, missing economic assessment, in-house awards, reuse and open source? Answer for Saxony: **yes on licences and unused licences, missing economic assessment, in-house awards, single-supplier purchase and reuse; no on open source, cloud and digital sovereignty.** The item can be closed for this body as "searched in full text 2012–2026, 11 precedents, none with an open-source comparison". Two things stay open: reports before 2012, and a browser check of the site search to confirm that no stand-alone publication exists outside the four publication lists.

## Notes for the importer

- Candidate ids are derived from the full URL including `#page=`, because several candidates would otherwise share a volume URL pattern.
- `JB2016-Band_I.PDF` has an upper-case extension on the server; the lower-case form was not tested.
- Amounts are copied as printed, with PDF page and printed page. The 15,000 € settlement (JB 2025-I Nr. 9) comes from the audited body's reply, and the 1 M€ saving (JB 2013-I Nr. 8) is a federal comparison case, not a Saxon saving; both are flagged in `what`.
- Locators are PDF pages of the full-text volume (printed page = PDF page − 2, or − 1 in the 2012 and 2013 volumes).


## Verification

- cand-e4bde80f58f1 (2023): confirmed - Read PDF pp. 77-82 of JB_23_2_Gesamtdatei.pdf (Tz. 1-52): all figures, locators and the rejection of the ministry reply (Tz. 46, 49-50) match; zero open-source terms in text, 'none' correct. Not in existing audit data.
- cand-4e548ed69f46 (2018): corrected - Read PDF pp. 101-104: figures and locators match; zero open-source terms. Fixed summary: ministries did not simply raise no objections (education ministry reservation, Tz. 33).
- cand-150a4d45ce6a (2024): confirmed - Read PDF pp. 109-112 (Tz. 1-20): shareholders, 60/16/25 % figures, in-house award finding, 2025 funding end all match; no open-source term, 'none' correct.
- cand-6469acaf8e22 (2024): corrected - Read PDF pp. 35-41 (Tz. 155-196): content, locators, quotes match. Fixed date (report signed 29 Oct 2024; PDF created Nov 2024) and school count (1,174). 'none' correct: lock-in discussed, no OSS vs proprietary comparison.
- cand-cdf6966c40e4 (2025): confirmed - Read PDF pp. 71-74 (Tz. 1-34): all claims, 15.000 EUR settlement (Tz. 29, PDF p. 74) and locator match; no open-source term, 'none' correct.
- cand-d4610c967518 (2023): confirmed - Read JB2023 Band I PDF pp. 99-103 (Tz. 1-46) and follow-up JB2026 Band I PDF pp. 139-141: figures (80/70 M EUR, 13 T EUR, six ministries objecting, Landtag 12 Jun 2024, Nov 2023 strategy) match; no open-source term.
- cand-6dc41f62f591 (2022): confirmed - Read PDF pp. 111-114 (Tz. 1-39): 55,402 reports, 17.05 FTE, 1.7 M EUR (Tz. 7), interface planned 2011, missing security concept and data loss, SMI agreement all match; no open-source term.
- cand-432bfef5a76e (2017): confirmed - Read PDF pp. 107-111 (Tz. 1-34): framework agreement 09.10.2012 after tender, 5 of 6 positive, DZB termination March 2017, recommendations all match; no open-source term, no amounts claimed.
- cand-69e1787afe62 (2016): confirmed - Read JB2016 Band I PDF pp. 103-107 (Tz. 1-36) and follow-up JB2020 PDF pp. 257-258: 21 projects, 675 M EUR, 980 FTE, 73 M EUR/11 % (Tz. 18-19), 13 of 21 without assessment, Landtag accession 15.11.2017 all match; no open-source term.
- cand-bc384c6473f4 (2013): confirmed - Read PDF pp. 110-113 (Tz. 1-27): 4.6 M EUR, 3.5 M EUR gross negotiated award 06.11.2008, Thuringia open tender 2012, 1 M EUR federal licence saving (Tz. 16, PDF p. 111) and ministry reply all match; no open-source term.
- cand-b4eeb1783a7b (2012): corrected - Read PDF pp. 148-151 (Tz. 1-35): all figures and locators match; added the ministry's rebuttal and the court's reply omitted from the summary. No open-source term, 'none' correct.

Verification notes (2026-12-28): all 11 URLs and the 4 body.json URLs resolve (HTTP 200); no personal names found in the records; no duplicate in audit/data/audit_cases.jsonl or audit/review/new_case_candidates.jsonl (no sachsen.de rechnungshof entry there); zero open-source terms in all 29 downloaded PDFs, so "none" holds everywhere. Corrections: cand-4e548ed69f46 (ministries' reactions), cand-6469acaf8e22 (report date, school count), cand-b4eeb1783a7b (ministry rebuttal).
