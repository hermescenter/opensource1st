# Kosovo (XK): first legal analysis, staging report

Task newj-XK, 27 December 2026 (issue #24). Status: agent-draft. Confidence: medium. Data file: `research/staging/2026-12-27/jurisdictions/XK.json`.

## Proposed matrix row (for human review; no row exists yet)

| Field | Proposed text |
|---|---|
| name | Kosovo |
| cats | C, B, D |
| force | Binding government regulations (central ICT consent) and procurement statute; interoperability framework is soft law |
| req | Prior consent of the Agency for Information Society for every ICT project idea (Regulations QRK 06/2018 Art. 6 and 02/2016 Art. 6) and prior approval of software purchases (Regulation MAP 02/2015 Art. 5). Procurement law requires a written needs assessment and a check that the object is not available from another public authority (Law 04/L-042 Art. 9). |
| evidence | Project conceptual plan (Annex 1) signed by the Agency; Statement of Needs and Determination of Availability of Funds (form B04) |

## Bottom line

- No statute requires a comparison of software alternatives, a documented software reuse check, or open-source priority.
- Binding layer = central ICT governance under Law 04/L-145:
  - all planned ICT investments are submitted to the Agency for Information Society (Art. 8(4));
  - every ICT project idea needs the Agency's prior consent (*pëlqim paraprak*), answer within 20 working days, on the Annex 1 template (Regulation QRK 06/2018 Art. 6(3)-(4)); the notification states purpose, description and cost-benefit (Regulation QRK 02/2016 Art. 6(2)-(3));
  - buying software or accepting software donations needs the Agency's prior approval, and licensed software is bought centrally by the Agency (Regulation MAP 02/2015 Art. 5(4)-(6)).
- What the consent checks: conformity with laws, the e-Government Strategy and IT standards. Annex 1 asks whether a similar project was implemented before; it has no heading for alternatives, open source, exit or total cost of ownership.
- Only consequence found: notification of the institution's top officer and possible disconnection from the state network (Regulation 02/2015 Art. 13). No sanction for starting a project without consent.
- Procurement law (Law 04/L-042, 2011, as amended to 2016):
  - Art. 9: written needs assessment before any procurement; public authorities must take reasonable measures to ensure the object is not available from another public authority; signed Statement of Needs;
  - Art. 28: technical specifications on the Directive 2004/18/EC model (functional terms, equivalence, no brand without "or equivalent");
  - no preliminary market consultation rule found (keyword search); Regulation 001/2022 Art. 13.3 only requires comparing market prices.
- Approximation to Directive 2014/24/EU: the Commission's 2026 report says the framework "remains partially aligned" and the revision of the procurement law "has stalled".
- Open specifications, reuse, technological neutrality: recommendations 10-12 and 33 of the Interoperability Framework (soft law), plus a one-line technological-neutrality principle in Regulation 06/2018 Art. 4(1.9). The e-Government Strategy 2023-2027 has no software purchasing rule.
- Unitary state; no regional level found. Coverage of municipalities by the Agency's consent is unclear.

## Sources opened (27 December 2026)

| Id | Source | How read |
|---|---|---|
| XK1 | Law 04/L-145 on Information Society Government Bodies (Official Gazette, gzk.rks-gov.net) | direct, HTML, full text (Albanian) |
| XK2 | Regulation QRK 06/2018, ICT project management (Official Gazette) | direct, HTML trilingual; articles and Annex 1 read in the English column, Art. 6(3) also in Albanian |
| XK3 | Regulation MAP 02/2015, software and hardware standards (Official Gazette) | direct, HTML trilingual, full text |
| XK4 | Regulation QRK 02/2016, coordination Agency / ICT officers (Official Gazette) | direct, HTML trilingual; Arts. 1-14 in English column, Arts. 6 and 10(3) also in Albanian |
| XK5 | Law 04/L-042 on Public Procurement, consolidated English version (regulator's site) | direct, pdftotext; Arts. 8, 9, 21/A, 27-28, 35, 63 read, rest by keyword |
| XK6 | Law 04/L-042, gazette act page | direct, HTML; amendment history only |
| XK7 | Regulation No. 001/2022 on Public Procurement (regulator's site, English) | direct, pdftotext; Arts. 8, 9, 13, 103 read, rest by keyword |
| XK8 | Interoperability Framework of the Republic of Kosovo | Internet Archive snapshot of the ministry URL (31.3.2024), pdftotext; sections 2, 3.9-3.11, Rec. 33 and 44 read |
| XK9 | e-Government Strategy 2023-2027 (mpb.rks-gov.net, English) | direct, pdftotext; principles and problem analysis read, rest by keyword |
| XK10 | Action Plan 2023-2025 for the strategy | direct, keyword search only |
| XK11 | European Commission, Kosovo 2026 Report (Council doc. 15404/26 ADD 10), Chapter 5 | direct, pdftotext; secondary |
| XK12 | OSOR country report Kosovo 2025 | direct, pdftotext; secondary |
| XK13 | NIFO 2024 supporting document Kosovo | direct, keyword search; secondary |

## What could not be read

- National Audit Office (zka-rks.org): the performance audit on IT investment management in public institutions (press reports: about EUR 49 million in 2015-2018, no needs identification, feasibility analysis or market-price research, 17 recommendations) was not retrievable. GET `/Search` returned HTTP 405; a form POST with the page token returned a results page with no items. No audit instrument is therefore in the file; the press report is only a lead.
- Digital Agenda of Kosovo 2030: the PDF link given by OSOR (arkep-rks.org) returned HTTP 404; `https://me.rks-gov.net/?p=22271` returned 404 and the ministry's ICT page did not answer. The "publicly funded software under an open-source licence" provision reported by OSOR is unverified.
- Law 08/L-276 (2024) amending Law 04/L-145: the gazette document page returned no text.
- Interoperability Framework at its ministry URL: HTTP 404 (read from the archive snapshot; adoption act and date not in the document).
- Internet Archive CDX search for audit-office PDFs: service temporarily offline.
- Albanian gazette text of the Public Procurement Law and the 2024 amendment to Regulation 001/2022: not read.
- The Agency's standards (licensed software, hardware, configuration), its Project Register and annual licensed-software report: not found.
- Not searched: Procurement Review Body decisions, court decisions, municipal acts, cybersecurity law, cloud or data-localisation rules.

## Points for the human reviewer

1. Category D rests on soft law (Interoperability Framework) and one principle line in Regulation 06/2018. If D requires an enforceable rule, the row should be C, B.
2. The English column of Regulation 06/2018 says "prior consent", the Serbian column says "approval"; the Albanian *pëlqim paraprak* is used in the file.
3. Entry-into-force dates of the three regulations and of Law 04/L-145 are computed from signature or publication dates plus the period stated in the final article, not read from a gazette note.
4. Law 04/L-042 Art. 9(4) is a general "available from another public authority" check, not a software reuse rule; the proposed row words it accordingly.
5. The Agency's current parent ministry is uncertain (the law says ministry responsible for public administration; later sources say Ministry of Internal Affairs; a 2026 reorganisation is an unverified lead).

## Verification

Task newjv-XK, adversarial verification, 28 December 2026. Method: each URL fetched again (curl, browser User-Agent, >=5 s per host); content checked against the copies downloaded on 27/12 and against the fresh fetch where it returned text.

| Id | Opened | Verdict | Note |
|---|---|---|---|
| XK-REG-QRK-06-2018 (XK2) | yes (HTTP 200, 28/12; same bytes as 27/12) | confirmed | Title, number, Government decision 04/39 of 4.4.2018, signature 19.4.2018, Arts. 2, 4(1.6), 4(1.9), 6(1)-(4), 7, 9, 13, 14 and Annex 1 (state of play, signatures incl. Agency evaluation group) checked in Albanian and English columns. Art. 15: in force 7 days after signature, so 26.4.2018 is correctly computed. No sanction clause. Gazette act page shows no amending or repealing act. |
| XK-REG-MAP-02-2015 (XK3) | yes (HTTP 200, 28/12; same bytes as 27/12) | confirmed | Arts. 2, 5(1), 5(4)-(6), 5(9)-(10), 6(4)-(5), 11(3), 12, 13, 14 checked in Albanian and English; signed 14.12.2015, Art. 15 seven days, so 21.12.2015 is correctly computed; gazette act page lists the repeal of AI 2007/02 and 03/2010 and no later amendment. Added detail: Art. 6(2) requires purchased hardware to be 'brand name' (not used in the analysis; noted only). |
| XK-REG-QRK-02-2016 (XK4) | yes (HTTP 200, 28/12; same bytes as 27/12) | confirmed, quote completed | Legal basis Art. 8(6) Law 04/L-145; Arts. 2, 4(1.3), 6(2)-(3), 8(4), 10(1), 10(3), 12, 13 checked in Albanian/English; signed 4.3.2016, Art. 14 seven days, 11.3.2016 correct. Art. 10(3) quote was truncated: full text adds 'or that serve officials of the institutions in performing their tasks'; JSON corrected. |
| XK-L04-145 (XK1) | yes (HTTP 200, 28/12; same bytes as 27/12) | confirmed | Albanian gazette text: Arts. 3 (no definition of 'institutions of the Republic of Kosovo'), 5, 6(1.3), 6(2.6), 8(1)-(6), 10(3), 11(3) say what the provision states; law of 18.4.2013, decree DL-021-2013 of 2.5.2013, OG 15/2013 of 15.5.2013, Art. 12 fifteen days, so 30.5.2013 is correctly computed. Act page confirms amendment by Law 08/L-276 published 27.12.2024 (text not available: still unread, kept in open_questions). Act page lists the three regulations as sub-legal acts of this Law. |
| XK-PPL-04-L-042 (XK5, XK6) | yes (both HTTP 200, 28/12; PDF identical to 27/12) | confirmed | Consolidated English text (amended by 04/L-237, 05/L-068, 05/L-092; original effective 5.10.2011) checked: Art. 9(1), 9(4), 9(5), 9(6) (CPA review applies to public authorities and public undertakings), 28(2)-(7), 35(1), 35(2.1)(ii), 35(3), 63(1) say what the provision states. Keyword search (market consultation, prior involvement, technical dialogue, market research) confirms no such rule in the consolidation. Gazette act page: OG 18/2011, published 19.9.2011, three amending laws, no repeal. Albanian gazette text still not read (kept in open_questions). |
| XK-PPRC-REG-001-2022 (XK7) | yes (HTTP 200, 28/12; identical to 27/12) | confirmed, wording narrowed | Arts. 8.1-8.3, 13.1, 13.3, 103 (in force 1.11.2022, signed 20.10.2022) confirmed. Art. 9.1(a) is limited to procurement activities 'included in the procurement forecast' (added). 'Software' does occur (Art. 3.13 e-procurement system; Art. 29 performance security for software development), so the keyword claim was narrowed. 2024 amendment still unread. |
| XK-IF (XK8) | partly: archive URL returned HTTP 503 twice on 28/12 ('Temporarily Offline'); content checked in the PDF fetched from the same snapshot URL on 27/12 (29 pages, Ministry of Public Administration header) | confirmed (from the 27/12 copy) | Section 2 bullets (procurement support, open standards, free competition), 'open source and innovation' basis, Recommendations 10, 11, 12, 33, 44 quoted correctly; based on EIF and e-Governance Strategy 2009-2015; no adoption date in the document; 'adopted in 2013' is from the NIFO 2024 document (line checked). 'in-force' status is uncertain (the 2023 Strategy calls the framework 'missing or outdated'); kept, with the caveat already in open_questions. |
| XK-EGOV-2023-2027 (XK9) | yes (HTTP 200, 28/12; identical to 27/12) | corrected | Final version 5.5.2023, Principle 9, EIF alignment sentence, Problem 4 quotes, keyword absence (open source, lock-in, reuse, source code: 0 hits) confirmed. Error: the government-cloud indicator (30%/50%) belongs to specific objective III.2, not III.1; JSON corrected. |
| XK10 Action Plan | yes (HTTP 200, 28/12; identical to 27/12) | confirmed | Activities III.1.2 (National Interoperability Framework, 2024), III.2.2 (strategic approach to cloud computing, 2024) and I.1.5 (updated Agency mandate in regulations, 2024) found; activity numbers added to the JSON. No 'open source' hit. |
| XK11 EC 2026 Report | yes (HTTP 200, 28/12; identical to 27/12) | confirmed (secondary) | Council doc. 15404/26 ADD 10 of 4.11.2026 (SWD(2026) 692 final), Chapter 5: 'remains partially aligned with the EU acquis', revision 'has stalled, pending approval by the Ministry of Finance', recommendation to 'adopt a new Law on Public Procurement' all verbatim. |
| XK12 OSOR 2025 | yes (HTTP 200, 28/12; identical to 27/12) | confirmed (secondary) | 'explicit policy support for open source remains limited' and 'not systematically prioritised' verbatim; the Digital Agenda 2030 open-source-licence aim for software developed with public money is reported there (primary text still unverified, kept in open_questions). |
| XK13 NIFO 2024 | yes (HTTP 200, 28/12; identical to 27/12) | confirmed (secondary) | July 2024 factsheet: Interoperability Framework 'adopted in 2013'; 31 central and 19 local government institutions connected to the Government Gateway (the analysis says 'interoperability platform', which matches the document's wording). |
| Categories C, B, D | - | kept | Checked against i18n/en.json matrix.cat: C (ICT governance / approval) = Agency consent and software approval; B (general procurement analysis / competition) = PPL Art. 9 needs assessment and Art. 28; D (open-source, standards or interoperability) rests on soft law only (Interoperability Framework) plus Regulation 06/2018 Art. 4(1.9); reviewer point 1 stands. Confidence stays medium (PPL read in the regulator's English consolidation; some claims secondary). |

### Corrected claims

1. **Regulation QRK 02/2016 Art. 10(3)**: the quoted duty was cut short. Full text: institutions must use the applications "of common interest or that serve officials of the institutions in performing their tasks"; the article does not say who designates them. Provision corrected.
2. **Regulation 001/2022**: Art. 9.1(a) covers procurement activities "included in the procurement forecast" (now stated); Art. 10(a) added (the requesting unit prepares the SNDAF). The claim that a keyword search found no rule on "software" was wrong: "software" appears in Art. 3.13 (e-procurement system) and Art. 29 (performance security for software development); the claim now covers only market consultation, source code and intellectual property. Entry into force (Art. 103, 1.11.2022) and signature (20.10.2022) added.
3. **e-Government Strategy 2023-2027**: the government-cloud indicator (30% then 50%) belongs to specific objective III.2, not III.1. Corrected; activity numbers from the Action Plan (III.1.2, III.2.2, I.1.5) added.
4. **Analysis, oversight_and_enforcement**: "the National Audit Office audits IT" had no source and the press figures of an audit nobody could retrieve were in the analysis text. Both removed; the press figures moved to open_questions as an unverified lead. The PRB/PPRC sentence now cites Law 04/L-042 Art. 4(1.40) and Title VIII.
5. **Analysis, interplay**: the statement that Art. 28 follows Directive 2004/18/EC is now marked as an interpretation from the wording (Art. 23 of that Directive), not a statement of the Law.
6. **Summary**: "reuse appears only as recommendations" was too strong. Regulation 02/2016 Art. 10(3) is a binding reuse-type rule (use of applications of common interest); the summary now says so.
7. **open_questions**: added the 28/12 failure of the Internet Archive (HTTP 503) for the Interoperability Framework.

Everything else checked holds: titles, numbers, dates, computed entry-into-force dates (26.4.2018, 21.12.2015, 11.3.2016, 30.5.2013) and the quoted articles match the texts. No source was found missing or dead except the archive snapshot. Confidence stays **medium**.
