# Bayerischer Oberster Rechnungshof (ORH), Bavaria, DE: audit-observatory research

Run: 2026-12-27, agent research (Claude subagent), issue #23 (follow-up of #21). Not reviewed by a person.

## The body and how to search it

- Official name: **Bayerischer Oberster Rechnungshof** (ORH). The task label "Landesrechnungshof Bayern" is not the official name.
- Mandate: audits the budget and financial management of the Free State of Bavaria, bodies that receive State funds and State shareholdings; reports yearly to the Landtag. It does **not** audit municipalities: the supra-local audit of municipalities belongs to the Bayerischer Kommunaler Prüfungsverband and the State audit units at the Landratsämter (stated on the ORH pages "Aufgaben" and "Information für Bürgereingaben").
- Website: https://www.orh.bayern.de/
- Publications: https://www.orh.bayern.de/berichte/index.html
  - Jahresberichte (annual reports, full PDF per year back to 1983): https://www.orh.bayern.de/berichte/jahresberichte/index.html. For 2024, 2025 and 2026 each contribution (TNr.) also has its own HTML page under `/berichte/jahresberichte/jahresberichtsbeitraege/<year>/<year>_<nn>`.
  - Beratende Äußerungen (advisory reports to the Landtag): https://www.orh.bayern.de/berichte/beratende_aeusserungen/index.html
  - Sonderberichte: https://www.orh.bayern.de/berichte/sonderberichte/index.html
  - Landtagsbehandlung (what the Landtag decided on a contribution and how the administration answered, one PDF per contribution, for example `/mam/berichte/jahresberichte/landtagsbehandlung/20-11.pdf`): https://www.orh.bayern.de/berichte/jahresberichte/landtagsbehandlung/index.html. A useful source for the follow-up of a finding.
- Search: full-text search over HTML pages and PDFs at https://www.orh.bayern.de/cgi-bin/fts_search_default.pl (form field `SEARCH`, POST from the site header; further result pages by GET with `?search=<term>&sp=<page>`). It returns whole annual-report PDFs, not the page inside them, so each hit still has to be located in the text.
- Channel for the public: https://www.orh.bayern.de/kontakt/kontakt/index.html ("Information für Bürgereingaben"). Hints can be sent by telephone, e-mail or post, are passed to the competent Kollegium and are treated as confidential on request; the ORH is not obliged to open an audit and normally does not report the result back to the sender.

## What was done

1. Downloaded from the ORH site the full annual reports 2012 to 2026 (16 PDFs, including the 2020 Ergänzungsband) and four advisory reports (KONSENS 2020, IT-Einsatz an Universitäten 2021, Amtliche Schuldaten/Amtliche Schulverwaltung 2021, IT-Fachkräfte 2026), converted them with `pdftotext -layout` and searched the text. All PDFs had a text layer; no OCR was needed.
2. Keywords searched in the full texts (case-insensitive): `open source`, `quelloffen`, `freie Software`, `Linux`, `LibreOffice`/`OpenOffice`, `Lizenz` (Softwarelizenz, Lizenzkosten, Lizenzgebühr, Lizenzmanagement), `ungenutzte`, `herstellerabhängig`, `anbieterabhängig`, `Lock-in`, `Abhängigkeit`, `digitale Souveränität`, `Cloud`, `Eigenentwicklung`, `Standardsoftware`, `Nachnutzung`, `Wirtschaftlichkeitsuntersuchung`, `Markterkundung`/`Marktanalyse`, `AKDB`, `Fachverfahren`, `IT-Verfahren`, `Rechenzentrum`, `Software`, and three large vendor names.
3. Site search queries (2026-12-27): "Open Source" (15 hits), "Lizenzmanagement" (11), "Softwarelizenzen" (3), "digitale Souveränität" (1).
4. Read the Landtag treatment sheets for 2020 TNr. 11 and 2022 TNr. 47 (both with status June 2025) for the follow-up.

## What was found (seven candidates, all read on the primary PDF)

| Year | Document | Theme |
|---|---|---|
| 2026 | Jahresbericht 2026 TNr. 41, Elektronische Rechnung in der Staatsverwaltung | an existing federal platform open to the Länder left unused for almost five years; saving potential EUR 3.5m a year (estimate) |
| 2026 | Jahresbericht 2026 TNr. 53, Tourismus in Bayern - fit für die Zukunft | dependency on an external provider for an application platform; same platform bought and adapted again; call for one cross-ministry platform |
| 2022 | Jahresbericht 2022 TNr. 47, Elektronische Zahlungsabwicklung | shared Federation/Länder software set aside for a purchased product without an economic study; two parallel systems paid for; follow-up 2025: move to the shared solution found more economical |
| 2022 | Jahresbericht 2022 TNr. 44, IT-Verbünde | 84 inter-administration IT cooperations (joint purchasing, development and operation of software), no overview of cost and reimbursement |
| 2021 | Beratende Äußerung ASD/ASV | in-house development of school-administration software, EUR 11.32m forecast to EUR 272m, no economic study, paid market products used alongside |
| 2020 | Jahresbericht 2020 Ergänzungsband TNr. 11, Softwarelizenzmanagement | software costs EUR 88.8m (2011) to 187.4m (2017), licence costs unknown, no central licence management 14 years after the cabinet decision; follow-up: central office set up 1 November 2024 |
| 2013 | Jahresbericht 2013 TNr. 31, Studenten- und Prüfungsverwaltung bei den Fachhochschulen | parallel IT systems, one chosen without public tender; economic studies must include market systems |

The strongest for pre-purchase evaluation are 2022 TNr. 47 (the audit office says that economic studies must include solutions that already exist, PDF p. 189) and 2020 TNr. 11 (licence costs, over-licensing and unused licences). 2022 TNr. 44 is the weakest: it is about cost transparency of shared software, not about a choice.

In the 2020 Ergänzungsband and in the 2026 report the PDF page equals the printed page; in the 2022 and 2013 reports the PDF page is the printed page plus two. Locators give both where they differ.

## Open source in the texts

- **No ORH text from 2012 to 2026 compares open-source and proprietary options, and none audits an open-source adoption or a return to proprietary software.** The terms "Open Source", "quelloffen" and "freie Software" do not occur in any annual report 2012-2026 or in the four advisory reports read. All seven candidates are therefore `oss_comparison_in_text: none`.
- Incidental mentions only: "Linux-Migration" as part of the tax administration's core-procedure replacement programme (Beratende Äußerung KONSENS 2020, PDF p. 23, administration's statement, no assessment); a free office suite named once among home-made spreadsheet tools (Jahresbericht 2016, PDF p. 113).
- The site search for "Open Source" leads to older reports outside the 2012-2026 window. The passages were read to locate them; they are not recorded as candidates:
  - Jahresbericht 2001, Beitrag 20 (Einsatz von Open Source Software): already in the imported dataset (`audit-fac049b1a7a5`).
  - Jahresbericht 2004, TNr. 24 (IuK-Einsatz in der Schulverwaltung), PDF p. 88: "Bei der Systemauswahl ist auch der Einsatz von Open Source Software zu prüfen", with the Bavarian Realschulnetz given as an example of successful and economic use and a footnote to the Landtag decision of 19 March 2002 (LT-Drs. 14/9009 Nr. 2 d). https://www.orh.bayern.de/mam/berichte/jahresberichte/archiv/orh-bericht_2004.pdf#page=88
  - Jahresbericht 2010, TNr. 13 (Unwirtschaftlicher Mehrfachbetrieb der E-Mail-Systeme), PDF pp. 50-54: three data centres each built the same proprietary mail system with no competitive selection and no economic comparison (EUR 3.4m material expenditure 2005 to mid-2009; saving potential estimated at more than EUR 1m a year); in the administration's reply one data centre is given responsibility for the proprietary mail systems and the other for the open-source mail systems. https://www.orh.bayern.de/mam/berichte/jahresberichte/archiv/orh-bericht_2010.pdf#page=50
  - Annual report 2005: no match for the term in the text layer. Annual reports 1986 and 1994 and the broadcaster reports returned by the query were not opened.
  The 2004 and 2010 passages are leads for a later run if the window is widened. With 2001 they show that the ORH dealt with open source explicitly between 2001 and 2010 and not since.

## Read and not recorded as candidates

- Beratende Äußerung KONSENS (2020): joint tax-software development of the Länder; recommends an economic study quantifying the benefit of each portfolio product (PDF p. 20). Governance of a shared development, no purchase decision.
- Beratende Äußerung IT-Einsatz an Universitäten (2021): consolidation of data centres and inter-university cooperation, giving up own solutions for shared ones where economic (PDF p. 20). No licence or supplier finding.
- Beratende Äußerung IT-Fachkräfte (2026): recruitment and pay of IT staff; keyword search only, nothing on software choice or external dependency.
- Jahresbericht 2018 TNr. 47 (IT an der Hochschule für den öffentlichen Dienst, PDF pp. 174-178) and TNr. 40 (Universität Würzburg: a commercial personnel system run in parallel to the State's own, double licence and staff costs, PDF pp. 137-138): duplication findings without a comparison of options; read in part.
- Jahresbericht 2023 TNr. 47 (Gerichtliches Mahnverfahren): rising cost of operating the nationwide uniform software; keyword contexts only.
- Jahresbericht 2025 TNr. 44 (Integrierte Leitstellen): delay of the new dispatch software; keyword contexts only.
- Jahresbericht 2026 TNr. 63 (Volldigitalisierung der Verwaltung): steering of digitalisation, no software-purchase finding.
- Joint document of the German audit offices "IT-Mindestanforderungen 2025" (on the ORH site under Präsidentenkonferenzen, gemeinsame Dokumente): asks IT strategies to cover technical and economic dependencies (digital sovereignty) and asks to avoid product and supplier dependencies ("Lock-In"-Effekte) and dependency on external parties (PDF pp. 6, 12, 13). Keyword contexts only. It is a common standard of the Rechnungshöfe, not a Bavarian audit; it may be worth one record at national level for DE. https://www.orh.bayern.de/mam/der_orh/zusammenarbeit/praesidentenkonferenzen/gemeinsame_dokumente/25-05-01_it-mindestanforderungen.pdf

## Not found

- No audit of cloud contracts or cloud exit and nothing on digital sovereignty in a Bavarian audit text ("Cloud" appears only in budget lines for the school cloud and for a tourism data platform).
- No finding on direct awards to the municipal IT institution or to an in-house IT company. The only passage is the closing remark of 2022 TNr. 47 (PDF p. 191): the government decided in November 2021 to set up own structures, possibly in cooperation with the municipal IT institution, to carry out IT projects without time-consuming award procedures to external parties; the ORH does not assess this.
- No finding on a named vendor's licence agreement. The closest is the administration's reply in 2020 TNr. 11 (PDF p. 54): four ministries justified their doubts about central licence management with the special contract terms of one software manufacturer, which is not named.

## Not read, limits

- Annual reports before 2012 were not searched systematically (only 2004, 2005 and 2010, because the site search pointed to them).
- Sonderberichte were not searched, except the 2026 one returned by the "Open Source" query: no relevant passage in its text layer.
- The search was by keyword. A contribution that treats software procurement without any of the keywords listed above would have been missed; the tables of contents were scanned only by pattern, not read line by line.
- The Landtag treatment sheets of the other five candidates were not opened, so their follow-up is not recorded.
- Municipal software spending in Bavaria is outside this body's mandate; the Bayerischer Kommunaler Prüfungsverband would be the place to look and was not part of this task.
- Nothing was blocked: no CAPTCHA, no login, all requests answered with HTTP 200. No PDF exceeded 30 MB.

## Open item of #23 (regional audit bodies, DE, Bavaria)

Answered for this body: the ORH has usable precedents on licence management, missing economic studies, reuse of an existing inter-administration solution and external-provider dependency (seven candidates), and no open-source versus proprietary comparison after 2010. Two points stay open: whether to widen the window to take in the 2004 and 2010 passages, and the municipal level (Bayerischer Kommunaler Prüfungsverband), which this body does not cover.

## Files

- `new_case_candidates.jsonl`: seven records, newest first.
- `body.json`: the body's details.

## Verification

Verifier run 2026-12-28 (Claude subagent).

- cand-3cd290ec825f (2026 TNr. 41): confirmed. Read in the PDF text (PDF page = printed page): 3.5m/yr (p.149,151), up to 14m over four years (p.151), under 3 % share (p.149), OZG-RE agreement Nov 2024 and pilot not available mid-2025 (p.151), FM/Digitalministerium positions (p.152-153) all match. No open-source term in the report. oss none correct.
- cand-4b860733aad1 (2026 TNr. 53): confirmed. Amounts 6.4m/15.1m (p.235,240), 5,613,317 / 4,108,320 / 595,000 / 200 T EUR (p.240), 11 and 15 weeks (p.240), dependency and 2022 TNr. 53 recommendation (p.242, a locator not listed for the finding but text matches) all match. No open-source term. oss none correct.
- cand-63f440403390 (2022 TNr. 47): corrected. Amounts and locators (PDF = printed + 2) all match the text, follow-up matches the Landtag sheet (June 2025), no open-source term in the 2022 report (oss none correct). Fixed summary: 'must include' changed to 'should also include' (text p.189 says 'sollten'), and the follow-up sentence made precise (ministry will focus on the move once missing ePayBL functions exist; ORH agrees it is more economical).
- cand-10027b4d09d2 (2022 TNr. 44): confirmed. Read PDF pp.161-167 (PDF = printed + 2): 84 cooperations, at least 14 more, tables 66-68 amounts, 27 led / 14 not reimbursed / 3 purchasing, 6m, 8 cases without Landtag information, digital ministry rejection all match. Open source not mentioned (0 hits in the 2022 report). Weak relevance for pre-purchase evaluation, as the agent already says.
- cand-5a638d01e8b4 (2021 ASD/ASV): confirmed. Amounts (272m, 11.32m external staff only, 119m 2004-2019, 17m/yr, 27.62m) match PDF pp.6,14,15; market-product and uneconomic statements match (the 'unwirtschaftlich' passage is on PDF p.19, not in the locators); recommendations match. No open-source term (0 hits). oss none correct; comparison is in-house versus purchased.
- cand-260d3e4f7713 (2020 TNr. 11): confirmed. PDF p.49-54 (PDF = printed page) match: 187.4/175.8/88.8m, 2.7m until April 2019, 15-35 %, 14 years, 2005 IuK strategy, module use counts, five ministries / four citing one manufacturer; follow-up matches Landtag sheet (central office at byte GmbH from 1.11.2024, committee took note 4.6.2025). Locator p.52 vs p.53 for figures fine. No open-source term (0 hits).
- cand-434dd320f38b (2013 TNr. 31): corrected. PDF pp.154-159 (PDF = printed + 2): all amounts, the 1.5m no-tender estimate, six parallel projects, 2000 Landtag decision, and the 'economic studies that also take account of market systems' requirement (printed p.156, 'muss') match. Fixed the 2m amount description: the text does not say the 1.7m staff cost and 226,000 support fees are components of the 2m. No open-source term (0 hits for the 2013 report).
- body.json URLs: confirmed. Website, publications, search and contact URLs all answered HTTP 200/206 on 2026-12-28; the five case PDF URLs also resolve (application/pdf). Mandate note (municipalities not audited) not re-checked beyond the agent's reading of the ORH pages.
- Duplicates: none. No ORH URL in audit/review/new_case_candidates.jsonl; audit/data/audit_cases.jsonl holds only the 2001 report (audit-fac049b1a7a5), not one of these seven. No personal names in the records. All seven keep oss_comparison_in_text none (no 'Open Source'/'quelloffen' hit in the 2013, 2020E, 2022, 2026 reports or the 2021 advisory report).
- Summary: 5 confirmed, 2 corrected (2022 TNr. 47 wording, 2013 TNr. 31 amount note), 0 rejected, 0 unverifiable.
