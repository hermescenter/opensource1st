# Niedersächsischer Landesrechnungshof (DE) — audit-observatory research, 2026-12-27

Task `audit-DE-landesrechnungshof-niedersachsen`, issue #23 (follow-up of #21). Agent run (Claude subagent), not reviewed by a person.

## The body and how its publications can be searched

- **Body:** Niedersächsischer Landesrechnungshof (LRH), Hildesheim. It audits the budget and financial management of the Land, its special funds and the public-law bodies under Land supervision, and advises Landtag and government (own description: <https://www.lrh.niedersachsen.de/startseite/der_rechnungshof/aufgaben/aufgaben-55727.html>). Its President also carries out the supra-local audit of municipalities (überörtliche Kommunalprüfung), published as a separate yearly Kommunalbericht.
- **Publications:** <https://www.lrh.niedersachsen.de/startseite/veroffentlichungen/>
  - Jahresberichte 2002-2022 on one archive page (<https://www.lrh.niedersachsen.de/startseite/veroffentlichungen/jahresberichte/jahresberichte_archiv/jahresbericht-archiv-55760.html>), 2023-2026 on their own pages. Each is one PDF with a text layer; there are no per-chapter PDFs, so a precedent is cited as annual-report PDF + `#page=`.
  - Sonderberichte, Beratende Äußerungen and position papers: <https://www.lrh.niedersachsen.de/startseite/veroffentlichungen/sonderberichte/sonderberichte-55732.html>
  - Kommunalberichte 2012-2022 in an archive page, 2023-2026 on their own pages.
  - Individual audit letters (Prüfungsmitteilungen) are not published; only what enters the annual report, the Kommunalbericht or an advisory statement is public.
- **Search:** <https://www.lrh.niedersachsen.de/live/search.php> — a POST form (`search=fulltext`, `q=<term>`), no stable result URL. It is the full-text search of the whole niedersachsen.de portal family with a facet per institution; it indexes PDF text. It worked from the datacenter address without CAPTCHA.
- **Citizen channel:** none found. The contact page gives only postal address, switchboard and the general mailbox; there is no page inviting reports from the public. `citizen_channel_url` is null.

## What was done

1. Site search, two test queries: `Open Source` (266 hits portal-wide, 1 in the LRH facet: the 2026 advisory statement) and `Lizenzmanagement` (19 hits, LRH facets: Jahresbericht 2019 no. 5). Because the search returns few LRH hits and the corpus is small, the full corpus was then read locally instead.
2. Downloaded from the official site (one request every 5 s) and converted with `pdftotext -layout`: Jahresberichte 2012-2026 (2020 in two parts), Kommunalberichte 2012-2026, Beratende Äußerung IT 2026, Beratende Äußerung IT 2023, and the two OZG project reports of the Kommunalprüfung listed under "Weitere Publikationen" (download ids 182453 and 190423). 36 PDFs, about 11.4 MB of text.
3. Keyword scan over all pages (case-insensitive): `open source`, `freie Software`, `quelloffen`, `Linux`, `LibreOffice`, `Herstellerabhängigkeit`, `Lock-in`, `Souveränität`, `Lizenz`, `Softwarelizenz`, `Cloud`, `Nachnutzung`, `Inhouse`/`In-House`, `Quellcode`, `Individualsoftware`, `Standardsoftware`, `Eigenentwicklung`, plus the tables of contents of every annual report filtered for IT/Software/Digital/OZG/Lizenz/Dataport/eAkte headings.
4. Every chapter recorded below was read on the primary PDF text; page locators are PDF pages (report page in brackets where it differs).

## What was found — 13 candidates (`new_case_candidates.jsonl`)

| Year | Document | Theme | OSS in the text |
|---|---|---|---|
| 2026 | Beratende Äußerung "IT der Niedersächsischen Landesverwaltung" (26.08.2026) | vendor lock-in, digital sovereignty; recommends exit strategies in every award and "open source as standard" for new specialised applications | adoption_only (recommendation, no comparison) |
| 2026 | Jahresbericht 2026 no. 24, "Gefährliche Abhängigkeit in der Informationstechnik" | 20-year dependence on one supplier of the form server; no market survey, no tender, no source-code ownership; payments 2017-2024 about 48 M€ | none (source-code ownership, open standards) |
| 2026 | Kommunalbericht 2026, "Digitale Transformation: Teuer, jedoch erforderlich!" | municipal IT costs +72 % 2019-2024; licence costs and lock-in effect | none |
| 2024 | Jahresbericht 2024 no. 14, "IT-Vergaben" | about 59 % of sampled IT procurements without adequate economic assessment; 41 % not product-neutral | none |
| 2024 | Jahresbericht 2024 no. 17, "übermäßiger Einsatz Externer in der IT" | dependence on external staff; software maintainable by one company for 32 years | none |
| 2024 | Jahresbericht 2024 no. 13, "IT-Dienstleister" | steering of the Land's own and shared public IT providers; multi-sourcing strategy without economic assessment | none |
| 2023 | Jahresbericht 2023 no. 19, LBEG | one-sided dependence on a public IT provider, no cost transparency, no licence management | none |
| 2022 | Jahresbericht 2022 no. 8, "Projekt Steuer-VIT" | economic assessment with Linux and Windows variants; decision finally justified by the ministry with the provider's offer of open-source products instead of the proprietary office software assumed in the assessment; assessment not updated | **explicit** |
| 2022 | Jahresbericht 2022 no. 4.4 | missing economic assessments for digitalisation projects; database Land licence extended without assessment | none |
| 2021 | Jahresbericht 2021 no. 6, eAkte | parallel operation of two e-file systems without economic assessment | none |
| 2021 | Kommunalbericht 2021 no. 5.7 | licence management in 15 municipalities; certificates for only 39 % of licensed programs | none |
| 2019 | Jahresbericht 2019 no. 5, "Lizenzmanagement" | unused licences in one ministry while another buys new ones; central "Land licences" recommended | none |
| 2016 | Jahresbericht 2016 no. 26 | about 85,000 unused licences, 403,750 € without benefit (still unused in 2023) | none |

The only text that sets open-source against proprietary software is Jahresbericht 2022 no. 8 (PDF pp. 126 and 129). Even there the Court does not compare costs by licence model and takes no side: it criticises that the open-source requirement which decided the matter was never represented in the economic assessment. The 2026 advisory statement is the only text in which the Court itself recommends open source (as default for new specialised applications and as a means to reduce supplier dependence).

## What was not found

- No audit of an open-source migration, and no audit of a return from open-source to proprietary software, in 2012-2026. `open source` occurs only in Jahresbericht 2022 (no. 8) and in the 2026 advisory statement; `Linux` only in a footnote of the same 2022 chapter; `freie Software`, `quelloffen`, `LibreOffice` nowhere.
- No quantified open-source/proprietary cost comparison.
- Annual reports 2012-2015, 2017, 2018 and 2020: no chapter on software licences, lock-in or software options (keyword hits were unrelated: bank licence, flight licences, patent licences).
- The Kommunalbericht 2026 quotes that the Land uses products of one manufacturer on 90 % of its IT workplaces and gives a spending figure for it, but the footnote attributes both to a press publication. They are therefore not recorded as audit amounts.

## Read but not recorded as candidates

- Jahresbericht 2022 no. 6 and Jahresbericht 2025 ("OZG-Umsetzung bleibt in weiter Ferne"), Kommunalberichte 2022/2023 and the two OZG project reports: reuse of online services between administrations under the "Einer für Alle" principle (reuse offers existed for only 5 % of services per Jahresbericht 2025, PDF p. 207). Relevant to "reuse between administrations", but only skimmed by keyword; left for a second pass.
- Jahresbericht 2025 no. 11 (Niedersächsische Bildungscloud), Jahresbericht 2022 no. 10 (TU Braunschweig, licence management not audit-proof, PDF p. 142), Jahresbericht 2021 (university ERP reference model, PDF pp. 120-125), Jahresbericht 2019 no. 6 (key figures at the shared public IT provider), Jahresbericht 2026 no. 26: seen in the keyword scan, not read in full.
- Beratende Äußerung "IT in Niedersachsen – Denn sie tun nicht, was sie wissen" (2023): see next section; keyword passages only (dependence on externals, central IT provider, digital sovereignty and administrative cloud at pp. 38-39 of the Landtag print).

## What could not be read and why

- **Beratende Äußerung IT 2023 on the LRH site** (<https://www.lrh.niedersachsen.de/download/195216/2023-05-10_Beratende_Aeusserung_IT_in_Nds.pdf>, 38 pages): the PDF is a "print to PDF" of page images with no text layer — **needs OCR**. The same text is available with a text layer as Landtag Drucksache 19/1315 (<https://www.landtag-niedersachsen.de/Drucksachen/Drucksachen_19_02500/01001-01500/19-01315.pdf>), which was used for the keyword scan.
- **Beratende Äußerung "Verwaltungsdigitalisierung" of 12.01.2021** (Landtag Drucksache 18/8635, cited in later reports): not listed on the LRH Sonderberichte page; not fetched in this run.
- Jahresberichte before 2012 (2002-2011 are online) are outside the requested period and were not opened.

## Answer for the open item of #23 (regional audit bodies, DE)

Niedersachsen is covered for 2012-2026 on primary texts: 13 precedents, one with an explicit open-source/proprietary element (2022, tax administration IT), one with an open-source recommendation (2026), three on unused or unmanaged licences (2016, 2019, 2021), and a strong lock-in case with typed amounts (2026). What stays open: (a) a full read of the two advisory statements of 2021 and 2023; (b) the reuse/EfA chapters as a separate theme; (c) the administration's follow-up to the 2022 Steuer-VIT finding (whether the economic assessment was redone) — no later annual report chapter on it was found by keyword, only the 2024 statement that the tax workplaces go to the multi-Land provider.


## Verification

Verifier run 2026-12-28 (task auditv-DE-landesrechnungshof-niedersachsen). One line per record.

- cand-b9c520bae5d1 (2026): **confirmed** — Read PDF pp. 8-10, 15-16: 71 % (p. 8), open-source sentence (p. 9), 30-year dependence and central IT provider (p. 10), recommendations (pp. 15-16) all match; date 26.08.2026 matches; adoption_only correct; URL resolves.
- cand-11963ffef3c6 (2026): **confirmed** — Read PDF pp. 170-175: all findings, amounts (245.000 EUR 2017, 1 Mio 2018, 11,7 Mio 2024, 48 Mio total; PDF p. 173) and ministry response match; no 'open source' string in the whole report, so 'none' is right.
- cand-4582bb240c4c (2026): **confirmed** — Read PDF pp. 22-28: 72 %, 16,2 and 27,9 Mio EUR (p. 25), lock-in passage (p. 27), 90 % claim with press footnote (pp. 27-28) match; no open-source mention. Chapter starts at PDF p. 22; #page=27 points to the lock-in passage.
- cand-fbd80f860c06 (2024): **confirmed** — Read PDF pp. 134-137: 128 bodies, ~45,000 procurements, 59 %, 29 %, 41 %, half-billion EUR (p. 134) and the closing recommendation (p. 137) match; no open-source mention in the report.
- cand-2731695ef136 (2024): **confirmed** — Read PDF pp. 149-154: 39.522 to 111.360 person-days, 124 Mio, 5.800 days/7,15 Mio vs 3,16 Mio, 32 years / 31.500 days / over 40 Mio (p. 152), recommendations and Landtag transparency (p. 154) match; no open-source mention.
- cand-5f50f39d3d6c (2024): **confirmed** — Read PDF pp. 129-133: 77.000 workplaces split 17.500/18.000/11.500, ~25 further providers, two stakes (Dataport, GovConnect), multi-sourcing 2023 without data basis or WiBe, expectations list match. 'multi-Land public-law IT institution' = Dataport AoeR named in text.
- cand-505cd332ccb8 (2023): **confirmed** — Read PDF pp. 141-144: VV-IT of 25.01.2022 with federal agency BGR, no service quality, unilateral termination, 2,1 Mio EUR annual reimbursement with undisclosed calculation (p. 142), no licence management (p. 143), ministry agreement match; no open-source mention.
- cand-f6eade502ca8 (2022): **corrected** — Read PDF pp. 124-130: amounts (124, 126, 127), variants (fn. 172), open-source passage (p. 129) all match. Corrected oss_comparison_in_text explicit -> adoption_only: the text reports a requirement conflict (WiBe assumed proprietary office software, ministry keeps open source; provider chosen for its open-source offer) but presents no comparison of the two options; Linux/Windows appear only as variant labels; variant 2 is own operation WITH the multi-Land provider (summary fixed).
- cand-d1bc4da1e1e4 (2022): **confirmed** — Read PDF pp. 86-90: 191 of 303 projects (p. 87), database Land licence ordered 09.12.2020 / extended 2022-2023 / ~740.000 EUR (p. 89), cloud platform without WiBe (p. 90) match; title sits under chapter 4 'Verwaltungsdigitalisierung und IT-Einsatz'; no open-source term in this chapter.
- cand-c439adc8cf4a (2021): **confirmed** — Read PDF pp. 93-100: 2.500 to 3.200 licences (p. 95), 3,25 Mio and ~500.000 EUR/year (34 vs 20 EUR; 3.200 x 14 x 12 = 537.600; pp. 96-97 + fn. 99), ministry argument on supplier position and Court's rejection (pp. 99-100) match; no open-source mention.
- cand-c46ef9f628cf (2021): **confirmed** — Read PDF pp. 101-105: 15 municipalities, 425/393 programs, 155 certificates = 39 %, one written process, eight named persons, five needs analyses, one-third inventory, manufacturer audit with higher service fee, recommendations all match; no amounts and no open-source mention.
- cand-c5b1bf8728a0 (2019): **confirmed** — Read PDF pp. 85-87: split responsibility (IT.N basic/standard vs ministries individual applications), no balancing between units, recommendations (sole responsibility, Landeslizenzen, centralised budget) match; no amounts, no open-source mention. Note: the chapter covers 'Lizenzmanagement' for workplaces/servers run by the central provider.
- cand-6830818657e1 (2016): **confirmed** — Read PDF pp. 127-129 (+ Jahresbericht 2023 PDF p. 75): 185.000 licences / 878.750 EUR, ~85.000 (46 %) teacher licences / 403.750 EUR unused (p. 128), 12 FTE savings, premature purchase, ministry statements match; 2023 follow-up 'none used to date' confirmed. No open-source mention.
- body.json URLs: **confirmed** — website, publications_url, search_url resolve (HTTP 200; the server answers HEAD with 400, GET works); all 10 PDF URLs in the records return 200 application/pdf.
- duplicates / personal names: **confirmed** — none of the 13 URLs or ids appears in audit/data/audit_cases.jsonl, audit/review/new_case_candidates.jsonl or other staging directories; no personal names in the records (only municipality and body names).

Summary of verification: 12 confirmed, 1 corrected (Steuer-VIT 2022: oss_comparison_in_text changed from explicit to adoption_only, so the table above and the sentence 'the only text that sets open-source against proprietary software' should be read with that change), 0 rejected, 0 unverifiable.
