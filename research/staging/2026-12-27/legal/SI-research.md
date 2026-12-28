# SI — legal research report, 27 December 2026

Task: L-SI-national and L-SI-subnational (session issue #24). Agent: Claude (Claude Code subagent). File changed: `countries/SI.json`. Nothing else was touched; no checks or builds were run (JSON syntax validated only).

## Bottom line

The previous file presented the Svet IT prior opinion as a binding step resting on a 2022 Government decree. Two things changed on the primary texts:

1. **The legal basis is gone.** The Odlok o Svetu za razvoj informatike (Uradni list RS 26/22), whose Art. 4 obliged state administration bodies to obtain a prior opinion from EUR 40,000, was repealed by Art. 57 of ZDU-1O on 14 February 2023, together with the paragraph of Art. 74.a ZDU-1 it rested on. Today the duty is stated only on the ministry's web page and form, backed by an internal ministerial decision (February 2026, amended August 2026) and the general ICT competence of Art. 74.a(1) ZDU-1. No regulation in force imposing it was found.
2. **The form is more substantive than the file said.** The Identifikacijski karton asks whether a similar solution already exists in the state administration and requires concrete reasons why it is unsuitable ("not suitable" is expressly insufficient); it asks for long-term commitments, life-cycle costs, common building blocks, and whether open-source software is used. Proposers must comply with the ministry's guidelines or explain the departure. This is a reuse check with reasons, not a comparison of alternatives and not an open-source preference.

Still true: no statute requires a comparative assessment of software, a reuse check or open-source priority. Confidence goes from **low to medium**: every instrument was opened today, but statutes were read in PISRS unofficial consolidated texts, one guideline in an Internet Archive capture, and one municipal decision is a scan.

## What changed in `countries/SI.json` and why

| Field | Change | Why |
|---|---|---|
| `last_verified` | 2026-12-27 | all instruments reopened today |
| `summary` | rewritten | repeal of the decree, content of the form, register figures, review-body decision |
| `existing_entry_check` | still `corrected`; new notes and `proposed_text` (59 words) | adds the reuse question and the repeal; drops the 2030 strategy (its March 2026 action plan has no open-source measure) |
| `instruments` | 5 → 17 | list below |
| `analysis` | all eight fields rewritten | new evidence in each |
| `open_questions` | 6 old items: 3 closed, 3 rewritten; 9 current items | table below |
| `confidence` | low → medium | see above |
| `new_sources` | SI2-SI5 kept (titles tidied, consulted today), SI6-SI30 added | |
| `categories` | not changed (C, D) | human decision; a note asks the reviewer whether C still fits |

### Corrections to existing claims (5)

1. Svet IT described as "successor to the Svet za razvoj informatike (Odlok 26/22)" with binding force: the decree is repealed (PISRS: not valid from 14 February 2023). Binding force rewritten.
2. ZJN-3 citation said "ZJN-3D (88/23)": ZJN-3D is No. 28/23; No. 88/23 is ZOPNN-F. Citation now lists the full chain, including the Constitutional Court decision 74/22, ZNUZSZS 100/22, ZOUL 83/25 and ZJN-3E 2688/26.
3. ZJN-3 `in_force_from` was null: PISRS gives 1 April 2016. Art. 64(3) ceased to apply on 26 July 2022 (not mentioned before).
4. "The page does not state the criteria for the opinion": the form and its instructions show what is examined (existing solution, guidelines compliance, costs). Added as a separate instrument.
5. 2017 guidelines pointed to "Section 2.1.2" of the development guidelines for open source: in the July 2023 version the matter is in Section 3.2, and it is a set of checks before using open source, not a suitability preference. Svet IT membership and ministry were also updated (amendment of 10 August 2026).

Article numbers of ZJN-3 (21, 64, 65, 68) and the sections of the 2017 guidelines (2.4.4, 2.5, 2.7, 3.1) and the passage of the 2030 strategy were confirmed as cited.

### Instruments added (12)

ZJN-3E (2026); ZDU-1 Arts. 16 and 74.a (with ZDU-1O, ZDU-1P, ZDU-1R); Odlok o Svetu za razvoj informatike (repealed); Identifikacijski karton and instructions; investment-documentation decree (Uredba o enotni metodologiji, comparison of variants); Smernice za razvoj informacijskih rešitev (July 2023); Državna revizijska komisija 018-066/2026; Court of Audit reports of 2016 (hospital IT, rights on software), 2021 summary (state cloud) and 2025 (oncology institute); ministry opinion of 2023 on access to source code; Mestna občina Koper decision of June 2026 (`level: city`).

## 2026 instruments verified

| Instrument | Finding |
|---|---|
| ZJN-3E, Uradni list RS 2688/2026 of 24 December 2026 | In force 25 December 2026. Changes only Art. 27(1) point 16 (protocol gifts, decorations). Read in the official electronic gazette. The "mid-2026 amendment" lead of the earlier pass is not confirmed; this is the only 2026 amendment in the PISRS record. |
| ZDU-1P, No. 979/26 of 17 June 2026 | In force 18 June 2026; ICT tasks placed in the Ministry of the Interior and Public Administration. |
| ZDU-1R, No. 2675/26 of 24 December 2026 | In force 25 December 2026; adds to Art. 74.a(1) that network, messaging, directory, security operations centre and information security pass to the national information-security authority. Not yet in the consolidated text. |
| Svet IT founding decision, 2 February 2026 | Signed 6 February 2026, in force 7 February 2026. Confirmed. |
| Svet IT amendment, 10 August 2026 | Signed 10 August 2026, in force 11 August 2026; membership only. |
| Državna revizijska komisija 018-066/2026-8, 19 June 2026 | Read in full for the open-source and platform parts. |
| Koper council, 31st session, 18 June 2026 | Agenda and annex read; operative decision is a scan. |

## Old open questions

| Old item | Result |
|---|---|
| Official Uradni list text of ZJN-3; amendments after ZJN-3D | Rewritten. Amendment chain established from PISRS; ZJN-3E read in the official gazette. www.uradni-list.si still unreachable (connection failed); consolidated text remains unofficial. |
| Open the Svet IT register and the amending decision | Closed. 24 proposals, sessions 26 January to 13 April 2026: 11 positive, 6 positive with recommendation, 2 positive with guidance, 1 positive with condition, 4 no opinion issued; none negative. No content of opinions, nothing on open source or reuse. Amendment: membership only. |
| Legal basis and binding force of the prior opinion | Closed as to the facts (decree repealed, no successor found); a new question asks which act now makes it obligatory. |
| Read Smernice za razvoj informacijskih rešitev | Closed for the July 2023 version (archive capture); the 2025 revision and GTZ-LOP remain open (portal needs a browser). |
| Information-security act, Digitalna Slovenija 2030 | Rewritten: not read; web searches found no digital-sovereignty or cloud policy binding software purchasing. |
| Formal adoption of the 2030 strategy | Rewritten: not found; action plan (March 2026) read, no open-source measure. |

## Sources opened today

| URL | What was confirmed |
|---|---|
| https://pisrs.si/api/datoteke/integracije/388091116 | ZJN-3 consolidated text No. 8: Arts. 21, 64, 65, 68 |
| https://pisrs.si/pregledPredpisa?id=ZAKO7086 (read through the PISRS data interface `api/rezultat/zbirka/id/ZAKO7086`) | status valid, in force 1 April 2016, amendment chain to 2688/26 |
| https://pisrs.si/api/uradni-list/objava/u20262688.pdf | ZJN-3E official text |
| https://pisrs.si/api/datoteke/integracije/586965182 | ZDU-1 consolidated text No. 25: Art. 74.a; Arts. 74.b and 74.c deleted |
| PISRS records and texts for sop 2023-01-0348, 2026-01-1639, 2026-01-3335 | ZDU-1O Arts. 15 and 57; ZDU-1P; ZDU-1R Art. 3 |
| https://pisrs.si/api/datoteke/integracije/350958349 | Odlok o Svetu za razvoj informatike, full text; record: not valid from 14 February 2023 |
| https://pisrs.si/api/datoteke/integracije/383439084 | investment-documentation decree, Arts. 4, 5, 12; record: valid from 17 June 2006 |
| https://www.gov.si/zbirke/delovna-telesa/svet-za-razvoj-informatike/ | page text (last changed 10 September 2026), document links |
| https://www.gov.si/assets/ministrstva/MDP/DRDRPE/DI/Svet-IT/MDP-Nova-delovna-skupina/Sklep_DS_svetIT.pdf | founding decision |
| https://www.gov.si/assets/ministrstva/MNZJU/MDP/Dokumenti/Sklep-o-spremembi-sklepa-SVET-IT.pdf | amendment |
| .../MNZJU/MDP/DRDRPE/DI/Svet-IT/MDP-Nova-delovna-skupina/ID-karton-MNZJU.docx and Navodila-za-izpolnitve-ID-kartona-MNZJU.docx | form and instructions, full text |
| .../Preglednica-izdanih-mnenj-20260420.xlsx | table of opinions, 24 rows |
| https://www.gov.si/assets/ministrstva/MDP/DI/Smernice_JN_IT-v2.pdf.pdf | 2017 procurement guidelines |
| https://www.gov.si/assets/ministrstva/MDP/Dokumenti/Strategija_digitalnih_javnih_storitev_2030-1.pdf | strategy passage |
| https://www.gov.si/assets/ministrstva/MDP/DRDRPE/Akcijski-nacrt/ANSDJS_2026-marec2026.docx | action plan, searched for open source, reuse, lock-in |
| https://www.gov.si/teme/informatika-v-drzavni-upravi/ | links to guidelines, Portal NIO, state cloud |
| https://web.archive.org/web/20240216212533/https://nio.gov.si/nio/cms/download/document/686c607ca50c512700db45a271a7680686cf3da0-1688561284173 | development guidelines, July 2023 |
| https://dkom.si/mma/Sklep_st._018-066-2026_P.pdf/2026061910155600/1781856956 | review-body decision |
| https://www.rs-rs.si/revizije-in-revidiranje/arhiv-revizij/revizija/ucinkovitost-informacijske-podpore-delovanju-ukc-ljubljana-254/ and the report PDF | 2016 audit: rights on software, maintenance not tendered |
| https://www.rs-rs.si/fileadmin/user_upload/Datoteke/Letna_porocila/Porocilo_o_delu_2021-Racunsko_sodisce_RS.pdf | pp. 213-214, state cloud audit summary |
| https://www.rs-rs.si/fileadmin/user_upload/Datoteke/Revizije/2025/IS-OnkInst/ISOI-RSP-revizijsko-porocilo.pdf | 2025 audit: summary read, full text searched |
| https://www.gov.si/assets/ministrstva/MJU/STIPS/Transparentnost/Pravna-mnenja-MJU/2023/Zahteva-po-dostopu-do-izvornih-kod-dveh-aplikacij-po-ZDIJZ-23.-3.-2023.docx | 2023 opinion on source code |
| https://www.koper.si/council_meetings/31-redna-seja-obcinskega-sveta-mestne-obcine-koper-18-6-2026/ and the annex PDF | agenda item 5, licence terms |
| https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/osor-slovenia-factsheet-2025.pdf | OSOR factsheet 2025 (secondary) |

## What could not be read

| Source | What was tried | Needs |
|---|---|---|
| www.uradni-list.si (official gazette site) | curl twice, connection failed (HTTP 000) | retry; PISRS hosts the official PDFs |
| Portal NIO files (current development guidelines, GTZ, GTZ-LOP) | curl and WebFetch return the application shell; asset pages redirect to the same shell | browser |
| Koper draft and adopted decision (scanned PDFs, no text layer) | pdftotext returns nothing | OCR |
| Državna revizijska komisija 018-047/2024 | two web searches; decision database not queried | database search on dkom.si |
| Court of Audit report on the state cloud | two guessed archive addresses (404); the archive search page returned a 6 MB page without usable results | archive search in a browser |
| OECD Digital Government Scan of Slovenia (June 2026) | seen in search results only | open and cite as secondary |
| Internet Archive index query for other NIO files | one CDX query answered "temporarily offline" | retry |

## Practice and compliance

No published comparative assessments or non-reuse justifications were found. The only public trace of the mechanism is the table of opinions, which shows outcomes but not reasons. Searched: the Svet IT page and all its documents, the gov.si IT topic page, web searches for published forms or opinions, Court of Audit reports, review-body decisions. Not searched: the public procurement portal for Art. 64 market-check notices.

## Sub-national

Unitary state, municipalities only. One municipal act found (Koper, June 2026: release of the municipality's own code under reciprocal open terms). One municipal-company tender with an open-source requirement (Maribor, upheld by the review body). No municipal rule on pre-purchase evaluation found; searches for Ljubljana, Maribor, Kranj and Velenje returned nothing relevant. Municipal gazettes were not searched.

## Proposed matrix change (for the human reviewer)

Verdict `corrected`. Proposed `req` text (59 words):

> No statutory comparison or open-source priority duty identified. State administration bodies seek a prior opinion of the ministry's Svet IT working group on IT projects and purchases from the ZJN-3 Art. 21 threshold; the form asks whether a similar solution exists and why it is unsuitable. The 2022 decree behind it was repealed in 2023. Guidance is soft law.

Question for the reviewer: categories stay C and D in the file, but the prior-opinion mechanism has no published legal basis since 2023 and no negative opinion in the published table. Whether C still describes it is a legal judgement.

## Method notes

- The PISRS data interface (`https://pisrs.si/api/rezultat/zbirka/id/<ID>` or `/sop/<SOP>`) returns the register record of an act (status, dates, amendment chain, file identifiers) without a browser; texts are then at `https://pisrs.si/api/datoteke/integracije/<file id>` and official gazette issues at `https://pisrs.si/api/uradni-list/objava/u<year><number>.pdf`. This replaces the unreachable uradni-list.si for Slovenian texts and could be added to the legal track as the standard route.
- Neutrality: vendor, product and personal names that appear in the decisions and reports were left out of the country file.
- Requests were spaced by at least 5 seconds per host. One Court of Audit archive query returned a 6 MB page and was not repeated.
