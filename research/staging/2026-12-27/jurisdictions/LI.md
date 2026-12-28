# Liechtenstein (LI) — first legal analysis, staging report

Task `newj-LI`, session of 27 December 2026 (issue #24). Status: agent-draft. Confidence: **medium**. Data file: `research/staging/2026-12-27/jurisdictions/LI.json`. New jurisdiction: there is no matrix row yet; the row below is a proposal for the human legal reviewer.

## Proposed matrix row

| Field | Proposed text |
|---|---|
| name | Liechtenstein |
| categories | B, C (changed to B, E in the Verification section below) |
| force | General procurement law (EEA) / central IT purchasing practice |
| req | Public Procurement Act (ÖAWG) Arts. 10 and 18: optional prior market consultation and neutral technical specifications (EEA transposition of Directive 2014/24/EU). No software-specific comparison, reuse or open-source duty identified; IT purchasing is centralised in the Office of Information Technology, whose standard ICT terms require exit assistance and source-code transfer for custom software. |
| evidence | General procurement preparation; contract under the AGB AI-LLV 2025 |

## Bottom line

- No statute, ordinance or published policy requires a comparative software assessment, a reuse check or an open-source priority. This is "not identified", a research gap, not proof of absence.
- Directive 2014/24/EU applies through the EEA. ÖAWG Art. 1a names it; Art. 10 (market consultation, "können" = may), Art. 10a (prior involvement), Art. 18 (technical specifications, "oder gleichwertig", no brand references, possible transfer of intellectual property rights), Art. 44 (life-cycle costing as one permitted approach).
- Thresholds for the State: direct award up to CHF 100,000; negotiated procedure below CHF 132,849; open or restricted procedure above (ÖAWV Arts. 25-26).
- Organisation, not law, is the lever: the Office of Information Technology (Amt für Informatik) states that all IT procurement of the national administration is made centrally by it. The legal basis of that role was not found.
- Exit and lock-in are handled by contract: AGB AI-LLV 2025 clause 24 (data return in a common format, paid migration assistance to a new supplier, handover of documentation), clause 27 (rights and source code of custom software pass to the administration), clause 27.5.7 (suppliers must disclose open-source components and licences), clause 7 (data location).
- Cloud and digital sovereignty: Government answer of 4 September 2026 to a parliamentary question: risk-based case-by-case assessment (security, data protection, availability, digital sovereignty, economy); award criteria on data sovereignty decided per project. No fixed rule.
- The AI strategy of the national administration (v1.0, April 2026, section 2.7) is the only official text found that names open-source environments and open standards as a way to avoid dependence on single providers; it covers AI only.
- Interoperable Europe Act (Regulation (EU) 2024/903): the administration's own page (updated 5 November 2026) says it will apply after incorporation into the EEA Agreement.
- Sub-national: unitary state, eleven municipalities bound by the ÖAWG; no municipal software rules searched or identified.
- Audit: the National Audit Office had eleven IT reviews done in 2025; the published summary has no finding on lock-in, reuse or open source.

## Sources opened (27 December 2026)

| Id | Source | URL |
|---|---|---|
| LI1 | ÖAWG, LGBl. 1998 Nr. 135, version of 1 February 2025 (Lilex, full HTML text read for Arts. 1-3, 10, 10a, 18, 44, 53, 65-67) | https://www.gesetze.li/konso/1998135000 |
| LI2 | ÖAWV, LGBl. 1998 Nr. 189, version of 21 March 2026 (keyword search, Arts. 25-26 read) | https://www.gesetze.li/konso/pdf/1998189000 |
| LI3 | AGB AI-LLV 2025, Stand 17.04.2025 | https://www.llv.li/serviceportal2/amtsstellen/amt-fuer-informatik/allgemeine-geschaeftsbedingungen-vom-amt-fuer-informatik-2025-agb-ai-llv-2025-.pdf |
| LI4 | Amt für Informatik, Vergabewesen | https://www.llv.li/de/landesverwaltung/amt-fuer-informatik/wissenswertes/vergabewesen |
| LI5 | Amt für Informatik, Strategie (IT strategy 2019-2023 overview) | https://www.llv.li/de/landesverwaltung/amt-fuer-informatik/ueber-uns/strategie |
| LI6 | Landtag, Kleine Anfrage on cyber-resilience, answer of 4 September 2026 | https://www.landtag.li/printkleineanfrage/30432 |
| LI7 | KI-Strategie der Liechtensteinischen Landesverwaltung, v1.0 | https://www.regierung.li/files/attachments/ki-strategie.pdf |
| LI8 | E-Government Strategie Liechtenstein, April 2019 | https://medienportal.regierung.li/files/attachments/ikr-egovernmentstrategie-a4-d-638354093413066255.pdf |
| LI9 | E-GovG, LGBl. 2011 Nr. 575, version of 1 May 2024 | https://www.gesetze.li/konso/pdf/2011575000 |
| LI10 | FHG, LGBl. 2010 Nr. 373 | https://www.gesetze.li/konso/pdf/2010373000 |
| LI11 | Finanzkontrolle, Tätigkeitsbericht 2025 | https://www.llv.li/serviceportal2/amtsstellen/finanzkontrolle/taetigkeitsbericht-fk-2025_website_signiert.pdf |
| LI12 | Stabsstelle für Digitale Innovation, Interoperable Europe Act | https://www.llv.li/de/landesverwaltung/stabsstelle-fuer-digitale-innovation/digitalisierung/interoperable-europe-act |
| LI13 | Fachstelle öffentliches Auftragswesen, Aufgabengebiet | https://www.llv.li/de/landesverwaltung/fachstelle-oeffentliches-auftragswesen/grundsaetzliche-bestimmungen/aufgabengebiet |
| LI14 | Fachstelle öffentliches Auftragswesen, Nationale Schwellenwerte (Land) | https://www.llv.li/de/landesverwaltung/fachstelle-oeffentliches-auftragswesen/bestimmungen-land/nationale-schwellenwerte |
| LI15 | Amt für Informatik, Aufgaben | https://www.llv.li/de/landesverwaltung/amt-fuer-informatik/ueber-uns/aufgaben |
| LI16 | Landtag, Interpellation on AI, cloud computing and technological infrastructure, 30 October 2025 | https://www.landtag.li/files/attachments/interpellation-betreffend-kuenstliche-intelligenz-ki-o-u-.pdf |
| LI17 | TED notice 245082-2026, process-management software | https://ted.europa.eu/de/notice/245082-2026/html |
| LI18 | AGB AI-LLV 2020 (previous edition) | https://www.llv.li/serviceportal2/amtsstellen/amt-fuer-informatik/03_agb_ai-llv_2020.pdf |
| LI19 | Commission (OSOR), OSS Country Intelligence Report Liechtenstein, 2021 — **secondary source** | https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/OSS%20Country%20Intelligence%20Report%20LI.pdf |
| LI20 | Court decisions portal, index for LR 172.051 — index only | https://www.gerichtsentscheidungen.li/dynamic_bridge.aspx?lrnr=172.051 |

Also opened, not used as a source: the school IT usage guideline of the Schulamt (1 August 2026), which is a user policy without acquisition rules.

## Not read or not found

- **IT-Strategie 2025-2028** of the Office of Information Technology: cited in the AI strategy, text not found (strategy pages in German and English still show 2019-2023; web search without result).
- **Government reply to the interpellation of 30 October 2025** (question on vendor dependence, exit plans, open standards and open source): not located.
- **Case law**: the portal index opened and lists decisions under ÖAWG Art. 18(2) and others, but no individual decision was opened (session-token navigation). No case law is claimed.
- **ÖAWV** not read article by article; **ÖAWG Art. 5** exclusions not analysed; **ÖAWSG** (sectors) not read.
- Ordinance designating the procurement office and any Government directive on IT procurement or IT project approval: not found.
- Legal basis of the central IT procurement role of the Office: not identified (only the strategy page asserts it).
- EEA Joint Committee status of Regulation (EU) 2024/903: not checked beyond the administration's page.
- Digitale Agenda 2019, cyber-security legislation, EFTA Surveillance Authority cases, municipal rules: not read.

## Method notes

curl with a browser User-Agent and pdftotext only; at least 5 seconds between requests to the same host; no OCR, no browser, no logins. Organisation level only. JSON checked with `json.load` and with the `check()` function of `scripts/check_countries.py` imported read-only (no errors); the pipeline was not run.

## Verification

Task `newjv-LI`, 27 December 2026 (issue #24): adversarial re-check of `LI.json` by a second agent. Every instrument and every new source was downloaded again (curl with a browser User-Agent, at least 5 seconds between requests to the same host, `pdftotext`; no OCR, no browser) and each quoted article or clause was read in the official text. Two web searches for missed instruments. Result: no invented instrument and no wrong quotation of substance; one wrong date, one missing article number, several statements worded more firmly than the source allows, and the category set changed from B + C to **B + E**. Confidence stays **medium**.

### Per-instrument table

| Id | Opened | Verdict | Note |
|---|---|---|---|
| LI-OEAWG | yes (Lilex PDF, version 1 February 2025, 99 pages) | confirmed, refined | Title, LGBl. 1998 Nr. 135, date 19 June 1998, entry into force 1 January 1999 (Art. 69) confirmed. Arts. 1a, 2, 10, 10a, 18, 44, 53, 65, 67(1a) say what was claimed. Added: Art. 1(2) (sector act), Art. 22(1), Directive 2009/33/EC in the Art. 1a list, amendment references (Art. 18(1a) by LGBl. 2017 Nr. 412, Art. 67(1a) by LGBl. 2012 Nr. 270). Art. 65 narrowed to what it says: withdrawal of the subsidy for State-subsidised contracts. The HTML address is a frame page of 17 kB, so the instrument URL now points to the PDF. The "no software provision" sentence is now worded as the result of a keyword search. |
| LI-OEAWV | yes (Lilex PDF, version 21 March 2026, 82 pages) | corrected | Direct award up to CHF 100,000 is **Art. 26**, not Art. 25; it also requires market-customary conditions. Art. 25(1)-(3) confirmed (CHF 132,849; prior approval of the Government under Art. 25(2)). Entry into force 1 January 1999 confirmed. The ordinance text does not name the competent procurement office. Still not read article by article. |
| LI-AGB-AI-LLV-2025 | yes (PDF, 8 pages, Stand 17.04.2025) | confirmed, refined | Clauses 1.1, 1.2, 7.1, 7.2, 24.1-24.4, the custom-software clause and 27.5.7 confirmed word for word. Clause 24.2 covers personal data and information of the Office, not data in general. The custom-software sub-clause is printed as a second "27.2" in the document. The claim that the 2020 edition had an "equivalent clause 19" on exit was not verified and is reduced to the three clauses checked (20.1, 24.2, 24.4.7). |
| LI-IT-STRATEGIE-AI | yes (HTML) | confirmed with caveat | All quotations found. Page last updated 19 December 2024 and still calls the 2019-2023 strategy "aktuelle"; the central-procurement sentence stands under "Financial Management" without a legal basis. Validity today is uncertain (successor 2025-2028 cited elsewhere, text not found). |
| LI-KA-CYBER-2026 | yes (the address returns a PDF, 3 pages) | confirmed, refined | Question of 2 September 2026, answer of 4 September 2026; both quotations confirmed. "No statistics are kept" refers only to the origin of the undertakings (answer 3). `in_force_from` set to null: a parliamentary answer is not a normative text. |
| LI-KI-STRATEGIE-2026 | yes (PDF, 33 pages) | confirmed | Version 1.0, last change 9 April 2026, sections 1.2, 2.7 and 4.4.1 as claimed. The document says it was adopted by the Government but gives no decision date (now an open question). |
| LI-EGOV-STRATEGIE-2019 | yes (PDF, 8 pages) | confirmed | April 2019; interoperability guideline quoted correctly; EIF principles and data-security requirement for external systems found. |
| LI-EGOVG | yes (Lilex PDF, version 1 May 2024) | confirmed, refined | LGBl. 2011 Nr. 575, date 21 September 2011, entry into force 1 January 2012 (Art. 30) confirmed. Arts. 6b and 6c (both inserted by LGBl. 2020 Nr. 359) and the transitional provision (interfaces by 31 December 2026) confirmed. Added Art. 3(1)(e), which is what makes the municipalities addressees. |
| LI-FHG | yes (Lilex PDF, version 1 March 2017) | confirmed | Arts. 2, 13, 28, 30, 32 as claimed. Art. 36 ties entry into force to the constitutional amendment of 20 October 2010; date not verified, `in_force_from` stays null. |
| LI-FK-TB-2025 | yes (PDF) | confirmed | Mandate, eleven reviews listed in section 3.6, "grundsätzlich positiv", the four recommendations: all found. No finding on lock-in, reuse or open source in the summary. |
| LI-IEA-INFO | yes (HTML) | confirmed | Last updated 5 November 2026; "nach Übernahme" wording and references to Arts. 3 and 4 found. EEA Joint Committee status not checked independently. |

### Other new sources

| Id | Opened | Verdict | Note |
|---|---|---|---|
| LI4 Vergabewesen | yes | confirmed | Links the AGB 2025 and the tender platform; last updated 22 April 2025. |
| LI13 Aufgabengebiet | yes | confirmed | Supervision and control of all public procurement, reporting to the Government on breaches, package meetings with the EFTA Surveillance Authority. |
| LI14 Nationale Schwellenwerte | yes | confirmed | Table matches ÖAWV Arts. 25(3) and 26; above the figures the open or restricted procedure applies "in der Regel". |
| LI15 Aufgaben | yes | confirmed | Central IT service provider for the administration, bodies close to it, the schools and some municipalities. |
| LI16 Interpellation | yes | **corrected** | The interpellation is dated Vaduz, **20 October 2025**; 30 October 2025 is the Landtag's receipt stamp. Question 1.d confirmed. Reply still not found. |
| LI17 TED 245082-2026 | yes | confirmed | Open procedure, OJ S 70/2026, term 120 months, justification as described. |
| LI18 AGB 2020 | yes | confirmed in part | Stand 02.04.2020; clauses 20.1, 24.2 and 24.4.7 found. |
| LI19 OSOR report 2021 | yes | confirmed (secondary) | "No formalised policy or legal framework"; no body "specifically responsible for OSS policies". |
| LI20 Case-law index | yes | confirmed | Index lists Art. 18(2) and Art. 44(2); no decision read. |

### Corrected claims

1. **Categories B + C changed to B + E.** B rests on the ÖAWG read in the official text. C (ICT governance / approval) rested only on one sentence of a strategy overview page for 2019-2023, without an identified legal basis and without any approval step. Comparable rows (general procurement law plus a central IT service provider, no software-specific rule verified) carry E or B + E. The human reviewer can restore C once the legal basis of the central IT purchasing role has been read.
2. **Direct award** is ÖAWV Art. 26, not Art. 25.
3. **Interpellation date**: 20 October 2025 (received 30 October 2025), in the analysis, the open questions and source LI16.
4. **ÖAWG Art. 65** applies to State-subsidised contracts; the analysis no longer presents it as a general sanction.
5. **Central IT procurement**: the summary, the proposed matrix text and the analysis now say that the Office states this and that the legal basis was not identified; the conclusion that the standard terms reach most State ICT contracts is marked as an inference.
6. **Core obligation**: the absence of a rule is worded as "not found in the texts read" and as a research gap.
7. **Practice**: the privacy notice for a proprietary cloud office suite was only seen in the site navigation and not opened; this is now stated and added to the open questions. "Ten-year term" replaced by the notice's wording (120 months). "Reviewed each year" reduced to what the 2025 report says.
8. **AGB 2020**: comparison limited to the three clauses actually checked.

### Proposed matrix row after verification

| Field | Proposed text |
|---|---|
| categories | B, E |
| force | General procurement law (EEA); open research question for software |
| req | Public Procurement Act (ÖAWG) Arts. 10 and 18: optional prior market consultation and neutral technical specifications (EEA transposition of Directive 2014/24/EU). No software-specific comparison, reuse or open-source duty identified; the Office of Information Technology states that IT purchasing is centralised with it (legal basis not identified); its standard ICT terms require exit assistance and source-code transfer for custom software. |

### Search for missed instruments

Two web searches (reply to the interpellation; IT-Strategie 2025-2028, Digitale Agenda, open source, organisational ordinance). Nothing new with an official text was found, so no instrument was added. Still open: the reply to the interpellation, the IT-Strategie 2025-2028, the ordinance designating the procurement office, the legal basis of the Office's purchasing role, the adoption date of the AI strategy (a non-official portal reports 14 April 2026).

JSON validated with `json.load` and with the `check()` function of `scripts/check_countries.py` imported read-only (no errors). The pipeline was not run.

## Verification (second pass, 28 December 2026)

Task `newjv-LI`, second adversarial pass on the data file as corrected by the first pass above. Status of each item is updated as it is checked.

| Id | Opened | Verdict | Note |
|---|---|---|---|
| LI-OEAWG | yes (Lilex PDF, Fassung 01.02.2025, copy fetched 27/12 from the instrument URL) | confirmed | Title, LGBl. 1998 Nr. 135, Art. 1a(1)(a)-(e), Art. 2(1), Art. 10 ('können'), Art. 10a, Art. 18(1), (1a) (inserted by LGBl. 2017 Nr. 412), (2), (3), Art. 22(1), Art. 44(1) (life-cycle costing), Art. 53, Art. 65, Art. 67(1a) (LGBl. 2012 Nr. 270), Art. 69 (1 January 1999) and last amendment LGBl. 2025 Nr. 45 all checked word for word. No hit for 'Software', 'Open Source', 'Wiederverwend'. Minor: Art. 2(1) also has letter (e), associations of contracting authorities (not material). Art. 22(5): below the thresholds the open or restricted procedure is also 'in der Regel' the rule. |
| LI-OEAWV | yes (Lilex PDF, Fassung 21.03.2026, earlier copy) | confirmed | Art. 25(1)-(3) (CHF 132,849; prior Government approval under 25(2)) and Art. 26 (direct award up to CHF 100,000, 'marktübliche Bedingungen') word for word; Art. 53: entry into force 1 January 1999. No hit for 'Software'. |
| LI-AGB-AI-LLV-2025 | yes (PDF, Stand 17.04.2025, earlier copy) | confirmed | Basis on the DVS (formerly SIK) terms of March 2025 and underlining of deviations; clauses 1.1, 1.2, 7.1, 7.2, 24.1-24.4, the duplicated '27.2 Rechte an Individualsoftware' (source code passes on creation, documentation handed over 'vor der Abnahme'), 27.5.1 and 27.5.7 all match. 24.4(b) concerns personal data and information processed for the Office, which the JSON wording ('return or transfer of data') slightly widens; tightened. |
| LI-IT-STRATEGIE-AI | yes (HTML, earlier copy of the instrument URL) | confirmed with caveat | 'aktuelle IT-Strategie 2019-2023', 'Alle IT-Beschaffungen werden im Amt für Informatik zentral getätigt' (under 'Financial Management'), EIF and 'marktkonformen Komponenten und Bibliotheken', Business Consultants from advice to handover into operation, client platform Windows 10 / Office 2019, date 19.12.2024 in the page: all found. No 'Open Source'. Policy overview, not the strategy document; present validity uncertain. |
| LI-KA-CYBER-2026 | yes (PDF served at the instrument URL, earlier copy) | confirmed | Question of 2 September 2026, answer of 4 September 2026; answers 3, 4 and 5 match the provision text, including 'risikobasierte Einzelfallbeurteilung' and 'digitale Souveränität'. Question 4 asks about weighted award criteria; the answer gives no weight and no rule. |
| LI-KI-STRATEGIE-2026 | yes (PDF, earlier copy) | confirmed | Version 1.0, 'Letzte Änderung 9. April 2026', type 'Konzept'; section 1.2 (adopted by the Government, IT-Strategie 2025-2028 cited), section 2.7 (open-source environments, model-agnostic implementation, interoperability and open standards 'um Abhängigkeiten von einzelnen Anbietern zu vermeiden'), section 4.4.1 (cloud-based infrastructure, on-premises for 'nicht-cloud-klassifizierbaren Inhalte') all found. |
| LI-EGOV-STRATEGIE-2019 | yes (PDF, earlier copy) | confirmed | April 2019; interoperability guideline ('wiederverwendbar und interoperabel'), EIF principles ('Once Only', 'Openness and Transparency', 'Interoperability by default'), data-security requirement for external IT systems: all found. No 'Open Source', no 'Beschaffung'. |
| LI-EGOVG | yes (Lilex PDF, Fassung 01.05.2024, earlier copy) | confirmed | LGBl. 2011 Nr. 575, 21 September 2011; Art. 3(1)(e), Art. 6b(1), Art. 6c(1)-(2) (both inserted by LGBl. 2020 Nr. 359), transitional provision II(2) of LGBl. 2020 Nr. 359 (interfaces by 31 December 2026), Art. 30 (1 January 2012), Office of Information Technology tasks for the eID system and security measures: all found. |
| LI-FHG | yes (Lilex PDF, Fassung 01.03.2017, earlier copy) | confirmed | LGBl. 2010 Nr. 373, 20 October 2010; Art. 2(1), 13(1)/(3) (special report with follow-up costs), 28, 30(1)(a) (CHF 250,000 / 100,000), 32 and 36 (entry into force tied to the constitutional amendment; date not stated, in_force_from null correct) all match. |
| LI-FK-TB-2025 | yes (PDF, earlier copy) | confirmed, refined | Mandate (procurement, IT systems for security, economy, functionality), external IT experts, section 3.6 list, 'grundsätzlich positiv', recommendations all found. Refined: the eleven items are ten IT reviews plus one expert consultation; added the recommended risk analysis of the external-provider partnership in the school administration project; report date 30 April 2026 added to the citation. |
| LI-IEA-INFO | yes (HTML, earlier copy) | confirmed | 'Letzte Aktualisierung: 05.11.2026'; 'Nach Übernahme des Rechtsakts in den EWR gelangen die vorgesehenen Massnahmen ... grundsätzlich auch in Liechtenstein zur Anwendung'; Art. 3 (assessments) and Art. 4 ('nach Möglichkeit unter offenen oder nicht restriktiven Lizenzbedingungen') found. No EEA date given; Joint Committee status still unchecked (open question kept). |
| LI4-LI20 (other new sources) | yes (earlier copies; LI1-LI3, LI5-LI12 covered above) | confirmed, one refined | LI4 links the AGB 2025 and vergaben.llv.li (updated 22.04.2025). LI13 lists supervision and control of all public procurement, reporting on breaches, 'Package Meetings mit der ESA'. LI14: table matches ÖAWV Arts. 25(3)/26, but the page cites **ÖAWG Art. 22(5)** (below the EEA thresholds), not Art. 22 generally: JSON refined (ÖAWV provision and scope_and_addressees). LI15: central IT service provider for the administration, bodies close to it, schools and some municipalities (updated 05.04.2023). LI16: dated Vaduz, 20 October 2025, receipt stamp '30. Okt. 2025' in the text layer, question 1.d confirmed. LI17: TED 245082-2026, OJ S 70/2026 (10/04/2026), open procedure, 120 months, justification (outdated, no BPMN 2.0). LI18: clauses 20.1, 24.2, 24.4.7 found. LI19 (secondary): both quotations found. LI20: index lists ÖAWG Art. 18 Abs. 2 and Art. 44 Abs. 2; no decision read. |
| categories / analysis | n/a (checked against i18n/en.json matrix.cat and the live matrix rows) | **corrected** | B + E changed to **E**. The first pass justified B + E by 'comparable rows' that 'carry E or B + E'; no live row combines B with E. B is used only where procurement law itself requires a consultation or needs analysis (HR, LV, LT, PL); ordinary EU-model law with an optional consultation is E alone (BE, CY, LU, SE). ÖAWG Art. 10 is optional. existing_entry_check notes and proposed_text rewritten; summary sentence on the OSOR report narrowed to what it says. Every analysis sentence traced to an instrument or new source above; absences are worded as research gaps. |

All 20 source URLs answered on 28 December 2026 (HTTP 200/206, a 2 kB range request each, at least 5 seconds between requests to the same host). The texts were re-read from the copies downloaded from the same URLs on 27 December 2026 (no new download, no OCR, no browser), so the `consulted` dates stay 2026-12-27; `last_verified` is now 2026-12-28.

### Corrected claims (second pass)

1. **Categories B + E changed to E.** The first pass said comparable rows "carry E or B + E"; no live row combines B with E. B is given where procurement law itself requires a consultation or needs analysis (Croatia, Latvia, Lithuania, Poland); ordinary EU-model procurement law with an optional consultation is E alone (Belgium, Cyprus, Luxembourg, Sweden). ÖAWG Art. 10 is optional ("können"). `existing_entry_check.notes` and `proposed_text` rewritten. C is still not proposed (legal basis of the central IT purchasing role not identified).
2. **ÖAWG Art. 22**: the procurement office page cites Art. 22(5) (below the EEA thresholds the open or restricted procedure is the rule "in der Regel"); Art. 22(1) governs above the EEA thresholds. ÖAWV provision and `scope_and_addressees` now say so.
3. **AGB AI-LLV 2025 clause 24.4(b)**: the exit assistance covers transfer of the personal data and information processed for the Office, not "data" in general. Wording tightened.
4. **Audit report 2025**: the eleven items in section 3.6 are ten IT reviews plus one expert consultation; added the recommended risk analysis of the partnership with an external service provider in the school administration project (the only point touching supplier dependence); report date 30 April 2026 added to the citation.
5. **Summary**: the 2021 OSOR report (secondary) is now quoted for what it says (no formalised policy or legal framework encouraging open-source uptake), not as reaching "the same conclusion".

Everything else in the data file was confirmed against the texts: no invented instrument, no wrong date or article number left. Open questions unchanged. Confidence stays **medium**.

### Proposed matrix row after the second pass

| Field | Proposed text |
|---|---|
| categories | E |
| force | Open research question |
| req | Public Procurement Act (ÖAWG) Art. 10: optional prior market consultation; Art. 18: neutral technical specifications (EEA transposition of Directive 2014/24/EU); ordinary procurement rules apply. No software-specific comparison, reuse or open-source duty identified. The Office of Information Technology states that IT purchasing is centralised with it (legal basis not identified); its standard ICT terms require exit assistance and source-code transfer for custom software. |
| evidence | General procurement preparation; contract under the AGB AI-LLV 2025 |

JSON validated with `json.load` and with the `check()` function of `scripts/check_countries.py` imported read-only (no errors). The pipeline was not run.
