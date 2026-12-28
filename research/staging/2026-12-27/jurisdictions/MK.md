# North Macedonia (MK): first legal analysis, staging report

Task newj-MK, 27 December 2026 (issue #24). Status: agent-draft. Confidence: medium. Data file: `research/staging/2026-12-27/jurisdictions/MK.json`.

## Proposed matrix row (for human review; no row exists yet)

| Field | Proposed text |
|---|---|
| name | North Macedonia |
| cats | B, D |
| force | Binding procurement law (optional market check); binding interoperability standards; reuse rules only planned (policy) |
| req | Public Procurement Act 2019: optional pre-notice market check as a technical dialogue on the draft tender documents (Art. 76), neutral technical specifications (Art. 82), no price-only award for software development (Art. 99(5)). Binding interoperability rules prefer open specifications and technology neutrality. No software-specific comparison or reuse duty identified; reuse rules and an open-source register are planned (SMART/MK 2030). |
| evidence | Minutes of the technical dialogue in the procedure file (when held); neutral technical specifications; no software-specific assessment document required |

## Bottom line

- No rule identified that requires a comparative assessment of software alternatives, a reuse check or open-source priority. Research gap, not proof of absence.
- Procurement: Закон за јавните набавки (Official Gazette 24/19, last amended 271/26), declared aligned with Directive 2014/24/EU.
  - Art. 76 *Претходна проверка на пазарот*: optional ("може"), after the procurement decision and before the notice, as a *технички дијалог*: draft tender documentation published in the e-procurement system, comments from operators, minutes with reasons for rejected comments, minutes in the procedure file (Arts. 79(2), 129(6)). Narrower than Directive Art. 40.
  - No equivalent of Directive Art. 41 (prior involvement) found by keyword search: to be confirmed by a reviewer.
  - Art. 82: technical specifications neutral, functional or standards-based, "или еквивалентно", no brand references (Directive Art. 42).
  - Art. 81(7): authority may require transfer of intellectual property rights. Art. 99(5): price cannot be the only award criterion for software development services.
  - Law 271/26 (in force late November 2026): new thresholds; Art. 99-a makes best price-quality ratio mandatory for at least three procurements above EUR 130,000 per year. Arts. 76 and 82 unchanged.
- Digital government: Закон за електронско управување и електронски услуги (98/19, amended 244/19 and 3/25): mandatory use of the interoperability platform МИМ (Art. 9), minimum technical standards (Art. 16), ministry checks of security and interoperability of connected systems (Art. 35). Covers state bodies and municipalities.
- Rulebook on МИМ interoperability standards (175/20), Art. 3: binding standards include not imposing specific technological solutions and *претпочитување на отворени спецификации* (preference for open specifications, subject to functional needs, maturity, market support). Worded as principles; no procedure, evidence or sanction; open-source software not mentioned.
- Security: Закон за безбедност на мрежни и информациски системи (135/25, applied from 1 January 2026), Art. 36: model technical specifications for network and information systems (ministry with the Public Procurement Bureau) and a register of high-risk ICT services, systems, products and manufacturers excluded from public procurement. Existence of the register not verified.
- Policy: SMART/MK 2030, measure M 3.1.7 "reuse of digital solutions": legal analysis (Q4 2025 - Q1 2026), legal amendments on reuse (2026), register of digital and open-source solutions (2026), online repository and catalogue (Q1 2027); indicator baseline 2025 = 0. Measure M 1.2.3: legal solution for "Cloud-first" (2026). The strategy states that the ministry's register of state ICT systems and equipment has not been established and that institutions and municipalities buy incompatible systems.
- No central body approving ICT projects or ICT spending before procurement was identified.
- Audit: State Audit Office annual report 2023, IT audits on the e-services portal (MKD 12,815 per delivered e-service) and on critical information systems. No finding on software acquisition choices seen in the summaries.
- Unitary state: no regional level; municipalities fall under the same Acts.

## Sources opened (27 December 2026)

| Id | Source | How read |
|---|---|---|
| MK1 | Закон за јавните набавки, editorially consolidated text with Law 271/26 (bjn.gov.mk PDF) | direct, pdftotext; Arts. 76, 79, 81, 82, 99, 129 read, rest by keyword |
| MK2 | Закон за јавните набавки, Official Gazette 24/19 (bjn.gov.mk PDF) | alignment footnote and final articles read |
| MK3 | Amending Act, Official Gazette 271/26 (bjn.gov.mk PDF) | direct, list of amended articles and Art. 99-a read |
| MK4 | Public Procurement Bureau page listing the Act and amendments | direct, HTML |
| MK5 | Закон за електронско управување и електронски услуги, Official Gazette 98/19 (portal.mdt.gov.mk PDF) | direct; Arts. 1, 9, 16, 31-35, 52 read, rest by keyword |
| MK6 | Amending Act, Official Gazette 3/25 (portal.mdt.gov.mk PDF) | list of amendments read |
| MK7 | Rulebook on МИМ interoperability standards, Official Gazette 175/20 (portal.mdt.gov.mk PDF) | Arts. 1-5 read, rest by keyword |
| MK8 | Rulebook on minimum technical requirements, Official Gazette 263/19 (portal.mdt.gov.mk PDF) | direct, pdftotext |
| MK9 | Закон за безбедност на мрежни и информациски системи, Official Gazette 135/25 (portal.mdt.gov.mk PDF) | Arts. 9(6), 36 and final provision read, rest by keyword |
| MK10 | Стратегија за развој на ИКТ: СМАРТ/МК 2030 (portal.mdt.gov.mk PDF, 119 pages) | section 2.3 passage, interoperability passage, measures M 1.2.3 and M 3.1.7 read; rest by keyword |
| MK11 | State Audit Office, annual report 2023 (dzr.mk PDF) | section 5.6 read; two-column layout partly garbled in extraction |
| MK12 | Public Procurement Bureau, model technical specifications page | list read; models not opened |
| MK13 | Ministry of Digital Transformation, list of laws and by-laws | direct, HTML |
| MK14 | Amending Act to the former procurement Act, Official Gazette 148/13 | keyword "технички дијалог" only |
| MK15 | OSOR country intelligence report 2025 (secondary source) | direct, full text |

## What could not be read

- Official gazette portal `https://www.slvesnik.com.mk/`: no connection (curl, 30 s, HTTP code 000). All texts come from gazette-layout PDFs republished by the Public Procurement Bureau and the Ministry of Digital Transformation.
- State Appeals Commission `https://dkzjn.gov.mk/`: 1.1 kB script shell to curl; no headless browser allowed. No decisions searched. No court case law searched.
- `https://www.bjn.gov.mk/category/zakon-za-avni-nabavki/`: HTTP 404 (guessed path); the Act was found under `/propisi/zakon-za-javni-nabavki/`.
- Act on the Organisation and Operation of State Administration Bodies (competences of the Ministry of Digital Transformation): not found on an official site; competence for the ICT register taken from the strategy text.
- Date of Government adoption of SMART/MK 2030: not found.
- Not read: defence and security procurement Act; procurement by-laws and Bureau manuals; amending Acts 14/25, 183/26 (Constitutional Court decision), 212/26 as separate texts; by-laws of the network-security Act; Bureau model specification for IT equipment; full State Audit Office IT audit reports; European Commission enlargement report; ENER drafts on reuse of digital solutions; the 2011 draft free-software policy mentioned by an older OSOR factsheet.

## Points for the human reviewer

1. Category D rests on one article of a ministerial rulebook written as principles for electronic services. If D requires a rule addressed to software purchasing, the row should be B only (or B with E).
2. Whether a prior opinion of the digital ministry on ICT procurement of other bodies exists (Government conclusion or organisation Act) was not confirmed either way: no source found.
3. The reuse measures of SMART/MK 2030 were due in 2026; check whether a draft law exists before the row is published.
4. `in_force_from` for the procurement Act is the date of application (1 April 2019); for the network-security Act, 1 January 2026 (date of application).

## Verification

Task newjv-MK, 28 December 2026 (issue #24). Adversarial check of the draft above. Method: each URL re-requested with curl (browser User-Agent, at least 5 s between requests to the same host) to confirm it still resolves and matches the copy downloaded on 27/12; the article texts were then re-read in the 27/12 downloads (pdftotext) rather than downloaded again.

| Id | Opened | Verdict | Note |
|---|---|---|---|
| MK-ZJN-2019 (MK1, MK2) | yes (MK1 HTTP 200, 742,060 bytes; MK2 HTTP 200, 712,936 bytes; both identical in size to the 27/12 copies; first attempts got HTTP 429 from bjn.gov.mk, retried after 30 s) | confirmed, one nuance | Gazette 24 of 1.2.2019, alignment footnote (2014/24/EU, 2014/25/EU, 2007/66/EC), Art. 192 (eighth day, applied from 1 April 2019), consolidated-text footnote (87/21, 14/25, U.br. 64/25 in 183/26, 212/26, 271/26), Arts. 40(1), 76(1)-(3), 79(2), 81(7), 82(1),(6)-(9), 99(5), 129(6) all read and match the provision. 'софтвер' occurs only in Art. 99(5) and in the electronic-means exceptions, as stated. Nuance: Art. 77(2) lets the procurement decision provide for engaging external experts (*ангажирање надворешни стручни лица*), so the analysis sentence 'no general provision allowing advice from independent experts' was qualified. Art. 41-type prior-involvement rule: not found by keyword search (only conflict-of-interest provisions), remains a reviewer item. |
| MK-ZJN-271-2026 (MK3) | yes (HTTP 200, 96,934 bytes, same as 27/12 copy) | confirmed, in_force_from filled | Gazette 271 of 19.11.2026, adopted 13.11.2026; Art. 1 replaces Art. 40(1); Arts. 4 and 8 delete 'за положен испит' in Arts. 46 and 80; Art. 9 amends Art. 81(3); Art. 10 inserts Art. 99-а (wording confirmed); Art. 19 (Arts. 4, 8, 16 from 1 January 2027); Art. 20 eighth day after publication. No article touches Art. 76 or 82. in_force_from set to 2026-11-27 (eighth day after 19.11.2026; computed, not read in the gazette). |
| MK-MIM-STANDARDS-2020 (MK7) | yes (HTTP 200, 580,279 bytes, same as 27/12 copy) | confirmed, in_force_from filled | Gazette 175 of 1.7.2020; legal basis Arts. 9(2) and 32(2)-(3) of the e-government Act (the rulebook cites 98/19 and 101/19). Art. 3 read in full: 'ненаметнување на конкретни технолошки решенија' and 'претпочитување на отворени спецификации ... имајќи ги предвид исполнувањето на функционалните потреби, развиеноста и поддршката од пазарот' confirmed. No mention of open-source software. The entry-into-force article, which the draft said it had not read, is Art. 18: in force on the day after publication, so in_force_from is set to 2020-07-02. |
| MK-ZEUEU-2019 (MK5, MK6) | yes (MK5 HTTP 200, 161,402 bytes; MK6 HTTP 200, 117,170 bytes; same as 27/12 copies) | corrected (omission) | Gazette 98 of 21.5.2019; Arts. 1, 9, 16, 31, 32, 34, 35, 43, 45-47, 52 match the provision. Art. 35: the ministry 'врши проверка' (carries out checks), not 'may check'; analysis wording fixed. Amendment 244/19 confirmed (Gazette 244 of 26.11.2019). Amendment 3/25 (Gazette 3 of 3.1.2025) confirmed for the ministry rename, Chapter 6 retitled 'НАДЗОР И ИНСПЕКЦИСКИ НАДЗОР' and new fines (Arts. 45-47, new 47-а), but the draft left out that it also inserts Chapter 5-б, Arts. 42-в and 42-г: a Government **Annual Digitalisation Programme** (bases to digitalise, bodies and Government-founded public enterprises to connect to МИМ, services to put online), for which state administration bodies and those enterprises report to the ministry by 31 August the status of their databases, services, information and communication systems and IT equipment, with yearly implementation reports and a list of institutions with unspent funded activities sent to the Government. Added to the provision and the analysis. It is planning and reporting, not prior approval of ICT purchases, so the 'no approval body identified' finding stands. |
| MK-MIN-TECH-2019 (MK8) | yes (HTTP 200, 81,651 bytes, same as 27/12 copy) | confirmed, in_force_from filled | Gazette 263 of 20.12.2019, adopted under Art. 16(1) of the e-government Act; Arts. 2-5 match the provision (Art. 5: PDF, XML or another format). Art. 6 repeals the 2010 rulebook (Gazette 83/10); Art. 7: in force on the day after publication, so in_force_from is set to 2019-12-21. Nothing on licensing, source code or reuse. |
| MK-ZBMIS-2025 (MK9) | yes (HTTP 200, 370,378 bytes, same as 27/12 copy) | confirmed | Gazette 135 of 4.7.2025; footnote aligns with Directive (EU) 2022/2555; final provision: eighth day after publication, applied from 1 January 2026 (in_force_from correct as date of application). Art. 36(1)-(3) quoted correctly, including the exclusion wording. Art. 9(6) confirmed; the Art. 9(1) entities are providers without a registered seat in the Republic (DNS, cloud, data-centre, managed services and similar), so 'foreign service providers' is accurate. Existence of the register and model specifications remains an open question. |
| MK-SMART-MK-2030 (MK10) | yes (HTTP 200, 3,120,994 bytes, same as 27/12 copy; PDF metadata title 'ФИНАЛНА', created 20.10.2025) | confirmed | Section 2.3 passages (parallel development, unclear specifications, incompatible systems, register of ICT systems and IT equipment under the organisation Act 'сé уште не е воспоставена') read verbatim. Action plan M 3.1.7 (A 3.1.7.1 IV/2025-I/2026; A 3.1.7.2 I-III/2026; A 3.1.7.3 III-IV/2026; A 3.1.7.4 I/2027; baseline 2025 = 0, interim 2026 = 0, target 2027 > 10, the last digit cut in the table extraction) and M 1.2.3 (A 1.2.3.1 II-IV/2026; A 1.2.3.2 feasibility study III/2026-II/2027) confirmed. Interoperability passage (upgrade or replacement towards open standards, alignment with EIF) confirmed. Government adoption date not in the text: stays an open question. |
| MK-DZR-2023 (MK11) | yes (HTTP 200, 17,097,169 bytes, same as 27/12 copy) | confirmed | Section 5.6.1 (partial commitment, 140 laws not aligned, lack of IT staff, MKD 829,167 thousand, 112,657 users, 64,700 e-services, MKD 12,815 per e-service) and 5.6.2 (no efficient and complete protection; last ICT strategy valid to 2017, last cybersecurity strategy to 2022) read in the text extraction; figures match. The 837 cases of the State Appeals Commission in 2022 (used in the oversight paragraph) also confirmed in the same report. Only the summaries were read, as the draft says. |
| MK-OSOR-2025 (MK15) | yes (HTTP 200, 336,415 bytes, same as 27/12 copy) | confirmed (secondary) | 'Updated in November 2025'; ministry formed June 2024; three reuse measures listed; 'upcoming legal framework for software reuse between public entities'; CKAN-based open data portal as 'the most relevant open source project at a national level'. Correctly labelled as a secondary lead. |
| MK4 (BJN list page) | yes (HTTP 200, 292,176 bytes, same as 27/12 copy) | confirmed | Page links the original 24/19 text, the 271/26 amendment and the December 2026 consolidated text (MK1). |
| MK12 (BJN model specifications) | no today (HTTP 429 on four attempts, 30-90 s apart); content read in the 27/12 copy of the same URL | confirmed from the 27/12 copy, URL not re-checked | List includes models for IT equipment and printing devices among goods and services models (fuel, vehicles, cleaning, insurance and others); no software model, as stated. |
| MK13 (MDT laws page) | yes (HTTP 200, 235,423 bytes, same as 27/12 copy) | confirmed | Page links MK5, MK6, MK7, MK8 and MK9. |
| MK14 (148/13) | no today (HTTP 429 on four attempts); content read in the 27/12 copy | confirmed from the 27/12 copy, URL not re-checked | Gazette 148 of 29.10.2013; procedure file to contain 'записник од спроведениот технички дијалог во случаите каде што неговото спроведување е задолжително согласно со овој закон', as the analysis says. The threshold of the mandatory dialogue was not read (open question kept). |
| Categories B, D | n/a | B confirmed; D kept, flagged | B (general procurement analysis / competition): Arts. 76, 82, 99 of the procurement Act. D (open-source, standards or interoperability): binding МИМ duty (e-government Act Art. 9) and the open-specification preference in rulebook Art. 3; it is a standards/interoperability rule for electronic services, not a software-purchasing rule, so the reviewer point on D stays. C (ICT governance / approval) not added: the Annual Digitalisation Programme (Arts. 42-в, 42-г) is Government planning and reporting, with no approval of purchases; a reviewer may still consider it. |

### Corrected claims

1. **Omission corrected (MK-ZEUEU-2019).** Law 3/25 does more than rename the ministry: it inserts Arts. 42-в and 42-г, a Government Annual Digitalisation Programme. State administration bodies and Government-founded public enterprises report each year by 31 August on their databases, services, information and communication systems and IT equipment, then report on implementation. Unrealised funded activities are reported to the Government with a list of the institutions concerned. Added to the instrument (title and provision) and to `oversight_and_enforcement`. It is planning, not prior approval, so the finding that no approval body was identified still holds.
2. **Wording corrected (MK-ZEUEU-2019, Art. 35).** The ministry *carries out* security and interoperability checks of connected systems ('врши проверка'). The draft said it 'may check'.
3. **Nuance added (MK-ZJN-2019, Art. 77(2)).** The procurement decision may provide for engaging external experts. `interplay_with_procurement_law` no longer says there is no provision for expert advice at all. It now says there is no provision for independent-expert advice in a market consultation and no Art. 41 equivalent.
4. **in_force_from filled.** MK-MIM-STANDARDS-2020: 2020-07-02 (Art. 18, the day after publication; the draft said this article was unread). MK-MIN-TECH-2019: 2019-12-21 (Art. 7). MK-ZJN-271-2026: 2026-11-27 (Art. 20, the eighth day after publication on 19.11.2026; computed from the text).
5. All other quotations, article numbers, gazette numbers and dates checked against the texts were correct. Confidence stays **medium**. Not changed: the gazette portal is still unread (texts come from official republications by the Bureau and the Ministry), as are the SMART/MK 2030 adoption date, the Appeals Commission decisions and the full audit reports.

Report rows for MK12 and MK14 rest on the 27/12 copies, because bjn.gov.mk rate-limited (HTTP 429) the re-check today.
