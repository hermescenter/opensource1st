# Norway (NO): first legal analysis, staging report

Task `newj-NO`, 27 December 2026 (issue #24, roadmap item 11). Status: agent-draft, confidence **medium**. Data file: `research/staging/2026-12-27/jurisdictions/NO.json`. Nothing was written outside the two staging files.

## Proposed matrix row (for the human reviewer, via REVIEW-QUEUE)

| Field | Proposed text |
|---|---|
| name | Norway |
| force | Administrative governance (central government) + open-standards regulation |
| req | Digitalisation Circular D-2/25 (central government): cloud assessed on a par with other solutions, common components, sourcing strategy, architecture principles (justify deviations); KS1/KS2 with alternatives analysis for digitalisation projects above NOK 300m. IT standards regulation § 14: assess open standards. Open source and market consultation (FOA §§ 8-1, 12-1) are optional. |
| evidence | Documented deviations from architecture principles; sourcing strategy; KVU with zero alternative + KS1/KS2 reports (above NOK 300m) |

Proposed categories: **B, C, D** (no category A: no software-specific comparative assessment or reuse-first duty was found; the reuse items of architecture principle 5 are worded as recommendations).

## Bottom line

- No statute or regulation requires a comparative software assessment or gives open source priority. In a letter of 6 March 2026 (annexed to Innst. 225 S (2025-2026)) the Minister of Digitalisation and Public Governance told the Storting that the Government sees no need for further rules on public purchasing of IT solutions now.
- Binding only on central government: Digitalisation Circular D-2/25 (points 1.9, 1.11, 1.14, 1.15, 3), Utredningsinstruksen (identify alternatives, zero alternative), Circular R-108/2025 (KVU with zero alternative and at least two other concepts, KS1/KS2, threshold NOK 300m for digitalisation projects).
- Binding on every state and municipal body: IT standards regulation § 14 (assess whether relevant open standards exist when procuring, developing, setting up, operating and using IT solutions). No sanction or supervisor found.
- Procurement law (EEA implementation of Directive 2014/24/EU): Art. 40 = FOA § 12-1 (optional, "kan"), Art. 41 = § 12-2, Art. 42 = § 15-1; the same market-consultation rules are repeated below the EEA thresholds (§§ 8-1, 8-2). Act amended from 1 July 2026 (§ 5d security and preparedness, § 5o innovation).
- Soft law: Digitaliseringsdirektoratet guide on open source (pages created 28 October 2026, input round until 8 December): publicly funded code should as a main rule be open; consider open source first, not regardless. Skate report "Skiftende skydekke" (18 August 2026): every public body must have a cloud exit strategy. SSA-S 2026 contract template: customer owns bespoke code, source-code handover, free-software chapter; SSA data-return clauses revised March 2026.
- Sub-national: unitary state, no regional instrument identified; municipalities are outside the circular and the project model.

## Sources opened (all on 2026-12-27)

| ID | Source | URL | How read |
|---|---|---|---|
| NO1 | Anskaffelsesforskriften (FOR-2016-08-12-974), §§ 5-1, 5-3, 7-1, 8-1, 8-2, 12-1, 12-2, 13-4, 15-1 | https://lovdata.no/dokument/SF/forskrift/2016-08-12-974 | Lovdata HTML, article text |
| NO2 | Anskaffelsesloven (LOV-2016-06-17-73), §§ 1-5a, 5d, 5o, header | https://lovdata.no/dokument/NL/lov/2016-06-17-73 | Lovdata HTML |
| NO3 | Forskrift om IT-standarder i offentlig forvaltning (FOR-2013-04-05-959), §§ 1-10, 14 | https://lovdata.no/dokument/SF/forskrift/2013-04-05-959 | Lovdata HTML |
| NO4 | Utredningsinstruksen (FOR-2016-02-19-184), ch. 1-3 | https://lovdata.no/dokument/INS/forskrift/2016-02-19-184 | Lovdata HTML |
| NO5 | Digitaliseringsrundskrivet D-2/25, 27 May 2025 | https://www.regjeringen.no/no/dokumenter/digitaliseringsrundskrivet/id3103320/ | **Official page gave HTTP 403**; read via Internet Archive capture of 14 May 2026 (https://web.archive.org/web/20260514140159/https://www.regjeringen.no/no/dokumenter/digitaliseringsrundskrivet/id3103320/) |
| NO6 | Digdir, architecture principles overview and principle 5 | https://www.digdir.no/digital-samhandling/prinsipp-5-del-og-gjenbruk-losninger/1062 | HTML |
| NO7 | Finansdepartementet, Rundskriv R-108/2025 | https://www.regjeringen.no/globalassets/upload/fin/vedlegg/okstyring/rundskriv/faste/r-108_2025.pdf | PDF, pdftotext |
| NO8 | Digdir, Veileder om åpen kildekode i offentlig sektor (+ subpages 8495, 8497) | https://www.digdir.no/digitalisering-og-samordning/veileder-om-apen-kildekode-i-offentlig-sektor/8461 | HTML |
| NO9 | Innst. 225 S (2025-2026) with minister's letter of 6 March 2026 | https://stortinget.no/globalassets/pdf/innstillinger/stortinget/2025-2026/inns-202526-225s.pdf | PDF, pdftotext |
| NO10 | Digdir / Skate, "Skiftende skydekke" summary | https://www.digdir.no/digitalisering-og-samordning/skiftende-skydekke/8337 | HTML (summary page only) |
| NO11 | DFØ, Statens standardavtaler overview and history pages | https://www.anskaffelser.no/anskaffelsesregelverk/statens-standardavtaler-ssa | HTML |
| NO12 | DFØ, SSA-S 2026 general contract text, ch. 10 | https://www.anskaffelser.no/sites/default/files/2026-03/ssa-s_generell_avtaletekst_2026-bok.docx | DOCX text extraction |
| NO13 | Riksrevisjonen, Dokument 3:18 (2025-2026) | https://www.riksrevisjonen.no/globalassets/rapporter/no-2025-2026/program-felles-ikt-tjenester-for-departementsfellesskapet.pdf | PDF, conclusions + keyword search (not read in full) |
| NO14 | FAD interpretive statement on Microsoft licences, 6 July 2012 (old regulation) | https://www.regjeringen.no/globalassets/upload/FAD/Vedlegg/Konkurransepolitikk/Anskaffelser/Fortolkningsuttalelse_MS_lisenser.pdf | PDF |
| NO15 | DFØ news, revised SSA data rights, 19 March 2026 | https://www.anskaffelser.no/nyhetsarkiv/styrkede-datarettigheter-i-statens-standardavtaler | HTML |

Also opened, not used as a source: Digdir 2026 allocation letter (PDF on regjeringen.no; no mention of open source found by keyword), guide to digitalisation projects in the State Project Model v1.0 (keyword search only, no hits on open source, reuse or lock-in).

## What could not be read

- **regjeringen.no HTML pages**: HTTP 403 to curl and WebFetch (PDF assets work). Affected: the official Digitalisation Circular page (read via Wayback instead; currency after May 2026 unconfirmed) and the press release "Digitaliseringsministeren vil styrke Norges digitale handlingsrom" (id3157046), which according to search snippets announces a state open-source strategy and a tightening of the IT standards regulation. Wayback returned 503 "temporarily offline" for the press release. Not used in the analysis.
- **Storting plenary decision** on Dokument 8:119 S: case page loads the decision by script; only the committee recommendation (28 April 2026) is verified.
- **EEA Joint Committee Decision** incorporating Directive 2014/24/EU: efta.int returned 403; incorporation taken from the Lovdata header (Annex XVI no. 2).
- **Amending regulation of 6 December 2026 no. 2703** (FOA § 13-4 from 1 January 2027) and the pending second stage of the 2026 procurement Act reform: not read.
- **KOFA / court case law** on software lock-in: not searched on kofa.no.
- Full "Skiftende skydekke" report, SSA-L / SSA-T / cloud agreements, DFØ Skyreisen, national cloud strategy 2016, National Digitalisation Strategy 2024-2030, Meld. St. 9 (2022-2023): not read.
- Sector rules (health, defence, education) and individual municipalities' policies: not researched.

## Method notes

curl with a browser User-Agent, pdftotext, at least 5 s between requests to the same host; no OCR, no headless browser, no logins. Model: Claude (Fable 5.2). The JSON passes the `check()` function of `scripts/check_countries.py` (imported read-only; the pipeline was not run).

## Verification

Task `newjv-NO`, adversarial verification of the 27/12 draft, 28 December 2026. Downloads reused from the earlier fetch of the official URLs (scratchpad `ultra/newjv-NO/dl`, `ultra/newj-NO`), re-fetched where missing.

| ID | Opened | Verdict | Note |
|---|---|---|---|
| NO-DIGRUNDSKRIV-D2-25 (NO5) | yes, via Internet Archive capture of 14 May 2026 (official page HTTP 403 again on 28/12) | confirmed (archived copy) | Date 27.05.2025, ref. 25/242-1, replaces D-1/24, addressees, points 1.9, 1.11, 1.14, 1.15, 3, 4.1 match the archived text; no mention of open source. Point 3 still refers to R-108/23 (the draft's link to R-108/2025 is an inference: R-108/2025 replaced R-108/23). Currency after May 2026 still unverified (kept in open_questions). |
| NO-ARKITEKTURPRINSIPPER (NO6) | yes | confirmed | Overview page: 'obligatoriske for statlig sektor og anbefalte for kommunesektoren'; principle 5 page created 09.01.2020, changed 21.08.2025; items 5.1-5.4, 5.6, 5.8 quoted correctly, all worded 'bør'; links the Digdir open-source guide. |
| NO-FOR-IT-STANDARDER (NO3) | yes (Lovdata) | confirmed | Royal Decree 5 April 2013 under forvaltningsloven § 15a, in force 05.04.2013, last amended FOR-2021-10-08-2953; § 1 'et hvert organ for stat eller kommune'; § 14 text quoted verbatim (added 16 Oct 2020 no. 2063, formerly § 13). Minor: the disproportionate-burden escape with notice to Digdir is in § 8 and also in a later section, not only § 8; no sanction or supervisor for § 14 in the text. |
| NO-FOA (NO1) | yes (Lovdata) | confirmed, one precision added | In force 01.01.2017, last amended FOR-2026-04-14-617 (from 01.07.2026) and FOR-2026-04-21-623; § 13-4 'endres ved forskrift 6 des 2026 nr. 2703 (i kraft 1 jan 2027)'. §§ 5-1, 5-3 (NOK 1.63m / 2.5m), 7-1, 8-1, 8-2, 12-1 ('kan'), 12-2 ('skal'), 13-4 b ('rimelige alternativer'), 15-1(4) match. Corrected: § 13-4 c is limited to supply contracts and normally three years. |
| NO-LOA (NO2) | yes (Lovdata) | confirmed | Header: EEA Annex XVI nos. 2, 4, 5, 6f; in force 01.01.2017; last amended LOV-2026-12-21-108. §§ 1, 2 (NOK 500,000), 4 ('oppheves ... fra den tid Kongen bestemmer'), 5a, 5d ('kan' / 'bør vurdere'), 5o added by Act of 6 March 2026 no. 8 in force 1 July 2026 (res. 6 March 2026 no. 358); complaints body and overtredelsesgebyr present. Nothing software-specific. |
| NO-UTREDNINGSINSTRUKSEN (NO4) | yes (Lovdata) | confirmed | Royal Decree 19.02.2016 under the power of instruction, in force 01.03.2016, reissued in full by decision 18.10.2024 no. 2492 (from 01.11.2024); Ministry of Finance responsible; 'identifisere alternative tiltak', six questions incl. 'Hvilke tiltak er relevante?', nullalternativ for substantial effects, written reasoned departure decision: all match. |
| NO-R-108-2025 (NO7) | yes (PDF, pdftotext) | confirmed, citation corrected | Nr. 108/2025, ref. 25/5903, 21 November 2025, in force immediately; thresholds NOK 300m digitalisation / NOK 1bn others; digitalisation-project definition; KS1 of KVU before concept choice, KS2 before investment decision; 5.5 mulighetsstudie, 5.6 nullalternativ + at least two conceptually different alternatives; extends to non-state projects with state financing or guarantee. No mention of open source. Corrected: 'replaces R-108/2023' is not stated in the text, removed. |
| NO-DIGDIR-VEILEDER-OSS-2026 (NO8) | yes (landing page + subpages 8495, 8497) | confirmed, status corrected | Quotes 'bør kildekoden som hovedregel gjøres åpent tilgjengelig under en åpen lisens', 'Undersøk om eksisterende åpen kildekode ...', checklist items and 'Målet er ikke å velge åpen kildekode uansett ...' (on page 8497) verified; input deadline 8 December stated. Dates 28/29 Oct 2026 are on the subpages, not the landing page (citation corrected). Status changed from in-force to pending: the guide was published for input and is not final. |
| NO-INNST-225-S (NO9) | yes (Stortinget PDF) | confirmed, wording refined | Committee date 28 April 2026; letter ref. 26/590-12 of 06.03.2026; proposal 6 text, 'ikke behov for å utarbeide ytterligere regler for offentlig innkjøp av IT-løsninger nå', 'gjerne europeisk baserte løsninger og gjerne basert på åpen kildekode', Digdir-led working group on endringsevne / exit costs, responsibility with each body, tilråding to map digital dependencies with first report by end 2026: all verified. Refined: the recommendation is not described as a 'majority' in the text; proposal 16 (open standards only) added. Plenary outcome still unverified. |
| NO-SKATE-SKIFTENDE-SKYDEKKE (NO10) | yes (summary page only) | confirmed, gloss removed | Date 18 August 2026; lock-in and foreign-jurisdiction finding, 'Offentlige virksomheter må ha en exit-strategi for skytjenester', exit costs not an argument for passivity, group set up by Skate in December 2025: verified. The gloss 'advisory council of agency heads' is not on the page and was removed. Full report not read. |
| NO-SSA (NO11, NO12, NO15) | yes (overview HTML, SSA-S DOCX, news item) | confirmed, citation corrected | SSA-S points 10.2.1, 10.2.2, 10.2.4, 10.2.5 (source code within 10 working days), 10.4.1-10.4.6 and 2.7.1 (exit before first acceptance test) match the DOCX. News item published 19 March 2026: revision on commission from the ministry, all agreements except SSA-K and SSA-R, four listed changes verified. Corrected: the overview page does not show '23 September 2026' (its metadata says 2025-12-04; the date belongs to another DFØ page), removed. No rule making SSA mandatory found (gap, kept in open_questions). |
| NO-RIKSREVISJONEN-3-18 (NO13) | yes (PDF, keyword search) | confirmed | Dokument 3:18 (2025-2026), adopted 17 June 2026, dated 23 June 2026; overall 'Kritikkverdig'; security, re-planning and delay since 2021, consensus-based slow decisions; programme follows the State Project Model; markedsdialog before the 2024 sourcing strategy. No hit on 'kildekode'. |
| NO14 (FAD 2012 statement) | yes (PDF) | confirmed | FAD ref. 11/630, 06.07.2012, to the defence logistics organisation, on the repealed regulation (FOA § 17-3, § 14-4 f): compatibility may justify a brand-specific tender under 'kontraktens gjenstand', interpreted narrowly; warns that continued purchases from one supplier can lead to poorer and dearer procurement. Analysis sentence citing it matches; the Innst. 225 S remark on lock-in is by the committee members from one party, verified. |
| Categories B, C, D | - | confirmed | B (FOA §§ 8-1, 12-1, 12-2, 15-1, 13-4 b), C (D-2/25 points 1.11, 1.15, 3, 4.1; R-108/2025 KS1/KS2), D (IT standards regulation § 14, binding on state and municipal bodies) fit i18n/en.json matrix.cat. No A: principle 5 reuse items are 'bør' recommendations and no software-specific comparative assessment was identified (research gap, not proof of absence). |

### Corrected claims (written into NO.json)

1. **NO-FOA**: § 13-4 c is limited to supply contracts (additional deliveries, normally max. three years); the draft read as general.
2. **NO-R-108-2025**: the citation said "replaces R-108/2023"; the circular text does not say so (D-2/25 point 3 still cites R-108/23). Reworded.
3. **NO-DIGDIR-VEILEDER-OSS-2026**: status changed from `in-force` to `pending` (published for input, deadline 8 December, not final); the 28/29 October dates belong to the subpages, not the landing page. Summary now says the guide is not final.
4. **NO-INNST-225-S**: the committee recommendation is not described as a "majority" in the text; it is put forward by the members from three parties. Proposal 16 (open standards only) added beside proposal 12.
5. **NO-SKATE-SKIFTENDE-SKYDEKKE**: the gloss "advisory council of agency heads" is not on the source page; removed.
6. **NO-SSA**: "SSA overview page updated 23 September 2026" not confirmed on that page (metadata 2025-12-04; the date belongs to another DFØ page); removed. "March 2026" for the SSA-S text rests only on the upload path and is now worded that way.
7. **analysis.justification_and_exceptions**: the IT standards regulation's disproportionate-burden exception exists in § 8 *and* § 13, not "only for character sets".
8. **analysis.practice_and_evidence**: "one committee member" corrected to "the committee members from one party".
9. **analysis.regional_and_local_level**: the KS involvement duty is now tied to D-2/25 point 2.1 with its actual wording (principles for coordination and involvement; co-governance bodies involved as early as possible).

Everything else in the instruments and analysis traced to the texts opened. Confidence stays **medium**: D-2/25 rests on an Internet Archive capture (official page still HTTP 403 on 28/12), the Storting plenary outcome, the amending regulation 2026 no. 2703, the EEA Joint Committee decision and KOFA case law remain unread (already in `open_questions`). Verifier: Claude Opus 5.5; no new research started; no git, pipeline or link checker run.
