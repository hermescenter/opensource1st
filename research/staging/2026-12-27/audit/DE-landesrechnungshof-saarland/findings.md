# Rechnungshof des Saarlandes (DE) — audit-observatory research, issue #23

Agent research run 2026-12-27 (Claude subagent). Not reviewed by a person. Consulted 2026-12-27.

## The body and how its publications can be searched

- Official name: **Rechnungshof des Saarlandes** (Saarbrücken). Supreme, independent Land authority; audits the budget and financial management of the Land including special funds and enterprises, and recipients of Land grants (own description: https://www.rechnungshof.saarland.de/der-rechnungshof/auftrag-rechtsstellung-und-organisation). Already in `audit/data/institutions.jsonl` as `inst-b8d460189864`; no Saarland case or candidate was recorded before this run.
- Publications (all PDF, direct links, no login, no CAPTCHA):
  - Jahresberichte 2003-2025: https://www.rechnungshof.saarland.de/veroeffentlichungen/jahresberichte — stable pattern `…/fileadmin/user_upload/Veroeffentlichungen/Jahresberichte/Jahresbericht_<YYYY>.pdf`. One PDF per year (195-287 pages); all 14 files 2012-2025 have a text layer, no OCR needed.
  - Sonderberichte: https://www.rechnungshof.saarland.de/veroeffentlichungen/sonderberichte (8 PDFs)
  - Beratende Äußerungen: https://www.rechnungshof.saarland.de/veroeffentlichungen/beratende-aeusserungen (5 PDFs)
  - Sonstige Veröffentlichungen: https://www.rechnungshof.saarland.de/veroeffentlichungen/sonstige-veroeffentlichungen (joint papers of the federal and Land audit offices)
- Search: https://www.rechnungshof.saarland.de/suche (TYPO3 indexed search, POST form). **It indexes the web pages only, not the PDF texts**: "Open Source", "Lizenz", "Software", "Cloud" returned "Keine Ergebnisse gefunden"; "Wirtschaftlichkeitsuntersuchung" returned only the press-release list page. The search is of no use for this task; the workable method is to download the annual reports and search the text locally.
- The annual report is named after the budget-account year and published about 11 months later (Jahresbericht 2025 is dated 2 November 2026; 2023 → 6 November 2024; 2022 → 13 November 2023; 2019 → 17 September 2020). The `year` field of the candidates is the year of the report's date, except the 2012 licence audit (advisory statement dated 24 October 2012, report file created September 2013).
- Citizen channel: no dedicated page or form for reports from the public was found. The mandate page says the audit office may take up audit suggestions from private third parties; the only contact route is the general contact page (https://www.rechnungshof.saarland.de/kontakt). `citizen_channel_url` is therefore `null`.

## Method and queries

1. All 14 Jahresberichte 2012-2025 downloaded (6 s between requests), converted with `pdftotext`, searched page by page with the regular expressions:
   `Open.Source`, `Freie Software`, `quelloffen`, `Lizenz`, `Hersteller`, `Abhängigkeit`, `Lock-in`, `Wirtschaftlichkeitsuntersuchung`, `Wirtschaftlichkeitsbetrachtung`, `Software`, `IT-Dienstleistungszentrum|IT-DLZ`, `Cloud`, `Souveränität`, `eGo-Saar`, `Inhouse|In-House`, `Dataport`, `Nachnutzung`, `SAP`, `Microsoft`, `IT-Verfahren`, `Fachverfahren`, `E-Akte`.
2. Every chapter with an IT subject was then read in full on the primary PDF.
3. Lists of Sonderberichte and Beratende Äußerungen read by title (none on IT: pensions, school heads, parliamentary groups, real estate, transformation fund, teacher recruitment, cultural foundation, etc.); not downloaded.
4. Three joint papers under "Sonstige Veröffentlichungen" downloaded and searched (IT-Mindestanforderungen 2025, Handreichung IT-Verbünde 2020, Positionspapier E-Akte 2020).
5. Site search queried with five keywords (see above). One web search to locate the PDF path.

## What was found (5 candidates, all read on the primary PDF)

| id | Report | Subject | Why it matters |
|---|---|---|---|
| cand-261811bb558e | JB 2025, Tn. 26 (PDF p. 194-207) | E-invoicing project | Missing economic assessment before a custom interface (EUR 60,000 estimated, about EUR 300,000 spent, unused at audit time, target system to be replaced from 2027); options assessment incomplete; service contract from 2008 reused; reuse of another Land's portal |
| cand-b5869095987e | JB 2025, Tn. 27 (PDF p. 208-215) | Mobile devices, follow-up | Central device-management software abandoned undocumented, second attempt without strategy, requirements or economic assessment; seven parallel decentralised systems judged uneconomic |
| cand-789842a6c563 | JB 2023, Tn. 20 (PDF p. 145-149) | Police IT | Long-running cooperation with one public IT provider of another Land never re-assessed for economic viability; audit office: providers of other Länder could also be considered |
| cand-cec598228e61 | JB 2022, Tn. 22 (PDF p. 133-138) | Contact-tracing app 2021 | Software bought through a pooled award by a public IT provider for ten Länder without project method, economic assessment or involvement of the central IT procurement office; flat fee on an unrealistic user base |
| cand-ed69baf14cd5 | JB 2012, Tn. 33 (PDF p. 215-218) | Licence management | First cross-cutting licence audit: over EUR 36.6 million of software purchases, unused software not redistributed, no central inventory, recommendation of a licence pool for unused licences |

**Open source: none of the texts mentions it.** In the 14 annual reports 2012-2025 the strings "Open Source", "Freie Software" and "quelloffen" occur zero times; "Microsoft" zero times; "Cloud" once (2021, in a list of municipal wishes quoted from a parliamentary survey); "Souveränität" only in non-IT senses. All five candidates are `oss_comparison_in_text: none`.

Printed-text note for reviewers: in JB 2025 Tn. 26 the project-cost figure 523.425,41 € is given "bis zum 31. Dezember 2024" on printed p. 185 and "zum 31. Dezember 2026" on printed p. 186; the second date looks like a misprint in the source. The candidate uses the p. 185 wording.

The weakest candidates for a reviewer to consider dropping are the 2023 police IT orientation audit and the 2025 mobile-devices follow-up (no amounts, findings are about process).

## Read but not made a candidate (documented so nobody repeats it)

- JB 2024, Tn. 22 (PDF p. 150-154): orientation audit of the IT of the Landesamt für Soziales — no service-level agreement with the central IT service centre, incomplete IT asset register, no security concept, no updated schedules or cost estimates for the specialised-procedure projects, long-term use of external IT contractors judged uneconomic. No licence, lock-in or options finding, no amounts.
- JB 2019, Tn. 24 (PDF p. 134-152): first mobile-devices audit; folded into the 2025 follow-up candidate.
- JB 2016, Tn. 36 (PDF p. 188-193) and JB 2015, Tn. 34 (PDF p. 203-209): audit and advisory statement on ICT organisation of the Land administration (role of the CIO, central IT budget chapter, overlapping committees). Governance only, nothing on software choice.
- JB 2021, Tn. 29 (PDF p. 210-213): central procurement — e-tendering systems are not uniform across the Land; all procurement offices should be obliged to use one system "um Zusatzkosten für mehrere Lizenzen zu vermeiden" (PDF p. 212); catalogue and ordering software in use for more than 15 years without real development. One sentence on licences, no amounts.
- JB 2021, pandemic special fund chapter (PDF p. 172-177): digitalisation of municipalities financed from emergency credit; compatibility of software/licences between Land and municipalities described as an advantage. Budget-law reasoning, not a software audit.
- JB 2017, Tn. 30 (PDF p. 163-165): hospital flat-rate funding — one hospital operator breached economy principles when buying licences (one sentence in the ministry's reply, no detail).
- JB 2018 (university research-information software bought in 2013 still not fully programmed, PDF p. 201) and JB 2020 (casino slot-machine management software, PDF p. 161-163): single remarks inside non-IT audits.
- Joint papers of the federal and Land audit offices hosted on the site (not Saarland-specific): "IT-Mindestanforderungen 2025" (33 p., https://www.rechnungshof.saarland.de/fileadmin/user_upload/Veroeffentlichungen/RH/IT-Mindestanforderungen_2025.pdf) requires IT strategies to address "technische und wirtschaftliche Abhängigkeiten (digitale Souveränität)" (PDF p. 6) and procurement to avoid "Produkt- und Anbieterabhängigkeiten („Lock-In“-Effekte)" (PDF p. 12); it contains no occurrence of "Open Source". It is the common audit yardstick of all German audit offices; suggested as a source for the DE notes rather than as a case.

## What was not found

- No audit comparing open-source and proprietary solutions, no audit of an open-source adoption or of a return to proprietary software.
- No audit of cloud use or digital sovereignty.
- No audit of the central IT service centre (IT-Dienstleistungszentrum / Landesamt für IT-Dienstleistungen) as such, nor of direct awards to it; it appears only as the body that should centralise tasks, and in the balance-sheet tables.
- No audit of the municipal IT association (eGo-Saar); the audit office describes its mandate as the Land, not the municipalities.
- Nothing on reuse of software between administrations beyond the two cooperations with the Rheinland-Pfalz public IT provider (e-invoicing portal, police IT).
- The full texts of the 2012 advisory statement on licence management and of the 13 September 2016 advisory statement on ICT organisation are not on the "Beratende Äußerungen" page; only the annual-report summaries are public.

## What could not be read

- Nothing was blocked. Jahresberichte 2003-2011 are online but outside the 2012-2026 window and were not opened. The eight Sonderberichte and five Beratende Äußerungen were judged by title only (no IT subject) and not downloaded.

## Open item of #23 for this body

- "Regional audit bodies: is there a Saarland precedent on software licences, lock-in, missing options assessment or open source?" — **Answered in part.** Yes for licences (2012), for a missing economic assessment before building or buying software (2025 e-invoicing, 2025 mobile-device management, 2022 contact-tracing app) and for dependence on one public provider (2023 police IT). **No** for open source: the body has published nothing on it in 2012-2026. This is a result on the published reports, not proof that no unpublished audit letter exists.
- Stays open: the unpublished advisory statements of 2012 and 2016 (would need a request to the audit office; none was made).

## Verification

Verifier run 2026-12-28 (task auditv-DE-landesrechnungshof-saarland).

- cand-261811bb558e (JB 2025 Tn. 26 e-invoicing): corrected. Source, locators, six amounts confirmed; no OSS mention. Softened 'ministry accepted most points' (ministry disputed several).
- cand-b5869095987e (JB 2025 Tn. 27 mobile devices): corrected. All figures and pages confirmed; no OSS mention. Added the ministry's 'proof of concept' defence and the audit office's rejection of it.
- cand-789842a6c563 (JB 2023 Tn. 20 police IT): corrected. Source/content confirmed, no amounts, no OSS mention. Added the P20 reply (agreements to become obsolete). Weak as a lock-in case.
- cand-cec598228e61 (JB 2022 Tn. 22 Luca app): corrected. Source, date, amounts confirmed; no OSS mention. Reworded the double-payment point (ministry replied; audit office still unconvinced). Note: the text does not state what the 'over half a million' covers beyond system plus advertising.
- cand-ed69baf14cd5 (JB 2012 Tn. 33 licence management): corrected. Content, 51 replies, EUR 36.6m confirmed; no OSS mention. Removed unsupported advisory-statement date '24 October 2012'.
- body.json: confirmed. Website, publications_url, search_url, mandate page all return HTTP 200 (checked 2026-12-28); the search page indexes web pages only (agent's note taken from earlier download). No duplicates: none of the five documents is in audit/data/audit_cases.jsonl or audit/review/new_case_candidates.jsonl. No personal names in the records (organisation level only).
