# Landesrechnungshof Mecklenburg-Vorpommern (DE) — audit-observatory research, issue #23

Agent research run 2026-12-27 (Claude subagent). Not reviewed by a person. Consulted: 2026-12-27.

## The body and how its publications can be searched

- Independent supreme audit authority of the Land Mecklenburg-Vorpommern (seat: Schwerin). It audits the budget and financial management of the Land, its special funds and holdings, and (supra-local audit) the municipalities. It reports to the Landtag every year in two parts: the *Landesfinanzbericht* (Land administration) and the *Kommunalfinanzbericht* (municipalities), plus special reports under § 99 LHO and circulars (*Rundschreiben*) to the administration.
- Website: https://www.lrh-mv.de/
- Publication lists (plain HTML pages with direct PDF links, no login):
  - annual reports: https://www.lrh-mv.de/Ver%C3%B6ffentlichungen/Jahresberichte/
  - special reports: https://www.lrh-mv.de/Ver%C3%B6ffentlichungen/Sonderberichte/
  - circulars: https://www.lrh-mv.de/Ver%C3%B6ffentlichungen/Rundschreiben/
- **No publication search was found on the site.** The home page and the three list pages contain no search form. The only way to search is to download the PDFs and search their text. All PDFs read have a text layer (no OCR needed).
- No page for reports from the public was found: the site offers only a general contact page (https://www.lrh-mv.de/Service/Kontakt/). `citizen_channel_url` is therefore `null`.

## What was done

Downloaded from the official site (curl, browser User-Agent, 5 s or more between requests) and converted with `pdftotext -layout`:

- Landesfinanzbericht 2012, 2013, 2014, 2015, 2016, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 (14 files)
- Kommunalfinanzbericht 2012 to 2026 (15 files)
- Sonderbericht "Herausforderungen bei der Digitalisierung der Landesverwaltung" (2025)
- four circulars (2013 e-file, 2014 IT systems, 2/2016 information security management, 4/2025 "Ordnungsmäßigkeit des Einsatzes von Informationstechnik")

Queries run on the extracted text of every file (case-insensitive regular expressions):

`open[- ]source | quelloffen | freie software`, `lizenz`, `herstellerabh | anbieterabh | abhängigkeit von`, `digitale[rn]? souver`, `DVZ` (the Land-owned IT company), `cloud`, `wirtschaftlichkeitsuntersuchung | wirtschaftlichkeitsbetrachtung`, `nachnutz | einer.für.alle`, `inhouse | in-house`, `Preiskalkulation | Selbstkosten`, `Software | IT-Verfahren | Fachverfahren`.

Hits were then read page by page in the primary text. PDF page numbers in the records are the physical pages of the file (usable with `#page=`); printed page numbers are given next to them.

## What was found

17 candidate records in `new_case_candidates.jsonl`. None duplicates the six German records already in `audit/data/audit_cases.jsonl` and `audit/review/new_case_candidates.jsonl` (federal court, Baden-Württemberg, Bavaria, Hamburg, Schleswig-Holstein); this body had only a directory entry in `audit/data/institutions.jsonl`.

This court is unusually explicit on open source. From 2019 to 2025 it built one continuous line of findings:

| Year | Document | Core finding |
|---|---|---|
| 2020 | LFB 2020, III.3, Tzn. 127-151 | Move to the next proprietary operating-system and office versions without standards, without examining alternatives and without any economic assessment; open source never considered; court asks for open source as the default rule in the e-government act |
| 2022 | LFB 2022, Tzn. 773-784 | Follow-up of the Landtag resolution: report late and thin; court asks for a mandatory open-source check in procurement and for open source to be included in every economic assessment |
| 2023 | LFB 2023, VI.8, Tzn. 790-805 | Ministry report looks only at the risks of open source, not of proprietary software; ministry rules out open source for the standard workplace; resolution not fully implemented |
| 2023 | LFB 2023, V.9, Tzn. 553-596 | Managed workplace of the in-house company: assessment compared only variants of the same product; prices up to four times market prices; open-source based alternatives named |
| 2025 | Sonderbericht Digitalisierung, Tzn. 224-240 | High dependence on particular vendors; open-source workplace preferred over the US-based sovereign cloud on sovereignty grounds; reuse check before any new specialist application |

Label `explicit` (5 records at first writing; 4 after verification of 2026-12-28, see the Verification section: the managed-workplace record V.9 was downgraded to `none`; in the table above the final count is 4, not 5) is used only where the text itself sets open-source and proprietary options against each other. **None of these texts contains a cost comparison of an open-source and a proprietary solution made by the court itself.** The only cost statement in that direction is a citation of another Land's study (LFB 2022, Tz. 778), recorded as such. The label for the managed-workplace record (LFB 2023, V.9) is the weakest of the five: open source is named there as an available alternative, not analysed.

In-house IT company and direct awards (4 records): LFB 2022 Beitrag 14 (126 contracts, 75 % priced at own cost without showing that no market price exists), LFB 2023 V.8 (102 contracts, 93 % without prior economic assessment), LFB 2025 V.1 (69 contracts, rd. 21,7 Mio. Euro) with the parallel LFB 2024 V.10 finding folded into the same record, and the Sonderbericht 2025 (prices up to 10 % above own delivery).

Missing economic or options assessment (5 records): LFB 2020 Beitrag 15 (collaboration platform, flawed comparison of five alternatives steered to the incumbent product), LFB 2024 V.2 (standard-workplace programme, rd. 5,9 Mio. Euro likely lost), LFB 2026 V.10 (fixed hardware and software renewal cycle), LFB 2023 III.4 (805 specialist applications, no overview), LFB 2012 Beitrag 4 (economic assessments for 82 of 178 IT measures).

Open-source adoption assessed (1 record): LFB 2021, procurement office e-shop on an open-source content management system, welcomed, with a single-person knowledge dependency criticised.

Rule-setting and legal framing (3 records, `none`): LFB 2019 III.2 and LFB 2015 3.3 (open, vendor-neutral standards; assessments must include open source), LFB 2021 III.1 (third-country data transfers; switch to open source to be considered).

## What was not found

- No audit of a return from open source to proprietary software, and no audit of a completed open-source migration: the texts read describe no such migration in the Land administration.
- No finding on unused licences. Licence costs appear only twice: the avoided doubling of licence costs stated by the justice ministry (LFB 2020, Tz. 141) and the tender for 9,100 electronic-file licences (LFB 2022, Tz. 625).
- No keyword hit for open source or digital sovereignty in any of the 15 Kommunalfinanzberichte. Two leads there were seen only as keyword hits and **not read**: KFB 2020 pp. 75-83 (municipal online-services implementation, reusable solutions) and KFB 2019 p. 133 ff. (a district's software project with repeated contracts to the same contractor). They are not recorded as candidates.
- Circular 4/2025 on the proper use of information technology (85 pages, 19 September 2025) is guidance to the administration, not an audit finding; it mentions cloud and digital sovereignty often and open source once. Not recorded as a candidate; could be cited as context by a later run.

## What could not be read, and why

- **Landesfinanzbericht 2017**: no link on the annual-reports page (the list jumps from 2016 to 2018). Not searched for elsewhere. Open.
- Landesfinanzbericht 2010 and 2011 are outside the 2012-2026 range and were not read; LFB 2011 Tz. 120 ff. (pilot of a common IT base system) is cited by later reports.
- Several records rest on a partial reading of a longer contribution; each summary or this list names the pages read (LFB 2024 V.2: pp. 127-131; LFB 2026 V.10: pp. 172-173; LFB 2023 V.8: pp. 150-156; LFB 2023 III.4: pp. 58-62; LFB 2019 III.2: pp. 66-70; LFB 2015: pp. 72-79; LFB 2012: pp. 102-108; Sonderbericht: summary recommendations and sections 5.4, 6 and 7).
- The server answered HTTP 503 for many PDFs on the first pass and served them on a later retry; nothing stayed unreachable. No file exceeded 30 MB; nothing needed OCR.
- The ministry report to the Landtag on software dependence and open source (2022) and the market-price study on the managed workplace are known only through the court's description; neither was looked for.

## Open item of #23 (regional audit bodies)

Answer for this body: **answered, with results.** The Landesrechnungshof Mecklenburg-Vorpommern published, between 2019 and 2025, a series of findings that explicitly set open-source against proprietary software and that criticise purchases made without examining alternatives, together with a two-part audit of direct awards to the Land-owned IT company. What stays open: the missing 2017 report, the two unread municipal leads above, and a human reading of the 17 records before any of them is accepted.


## Verification

Verified 2026-12-28 (adversarial check against the downloaded PDFs; all 17 records read in the cited Tz. ranges). Result: 9 confirmed, 8 corrected, 0 rejected, 0 unverifiable. Corrections: one URL (LFB 2024 file name returned 404, correct name `LFB%202024.pdf`), one label (explicit -> none), one title (Tz. range), and wording in 6 summaries (legal basis of the in-house award is the Land law DVZG M-V, not the company's statute; 'mostly' -> 'many'; follow-up timing; DVC name). Body URLs (website, publications page) return HTTP 200. No personal names found; no duplicate of audit_cases.jsonl or review/new_case_candidates.jsonl (no Mecklenburg-Vorpommern case there).

- cand-801cb6d4dbf7 (2025): corrected - URL ok; Tz. 154 amounts, Tz. 229/236-240 and open-source comparison (explicit, no costs) confirmed. Wording fixed: the legal basis for the in-house award is the Land law DVZG M-V (not a company statute).
- cand-0f11595cbf2e (2020): confirmed - URL ok; Tz. 127-141 read in full; both amounts and locators match; explicit label correct (Tz. 131-137, no open-source cost figure).
- cand-f14bb6e580bd (2022): confirmed - URL ok; Tz. 773-784 read in full; 32 Mio federal funding context figure and locator match; explicit label correct (no own cost comparison).
- cand-8dd87d82f66f (2023): confirmed - URL ok; Tz. 790-805 read in full; summary accurate; no amounts; explicit label correct.
- cand-669013d9e7c2 (2023): corrected - URL ok; Tz. 553-596 read; all four amounts and locators match; summary accurate. Label downgraded explicit -> none: Tz. 558/596 only name open source as an available alternative/point to consider; no comparison of open-source and proprietary options (Tz. 574: only vITA variants were compared).
- cand-46710f4b7345 (2024): corrected - Content verified: Tz. 426-453 match summary, both amounts and locators correct; no open-source mention in the pages read (none label ok). URL fixed: LFB_2024.pdf returns 404, the site's real file is LFB%202024.pdf (HTTP 200).
- cand-e6b8dc18b039 (2022): corrected - URL ok; Tz. 574-632 read; 126 contracts, 28 %, 75 %, >100 missing, 22 years, both amounts and locators match; none label correct. Wording fixed: the no-tender basis is a Land law (DVZG M-V), not the company's own statute.
- cand-22546fcf4a40 (2023): corrected - URL ok; Tz. 510-552 checked: 102 contracts, 93 %, 77 %, 91 %, 23 staff-leasing contracts, DVZG review (Tz. 545-546) all match; no amounts; none label correct. Wording fixed: 'company's statute' and 'the statute' replaced by the Land law DVZG M-V.
- cand-3ee003715d11 (2025): corrected - URL (Landesfinanzbericht%202025.pdf) resolves; Tz. 237-241 and Tabelle 17: 69 cases, 21,7 Mio, 19/53/47/22/6, 18.024.330 and 2.107.081 match; LFB 2024 V.10 Tz. 764-768 cross-reference (32 cases, 2,1 Mio, 20) matches. Wording fixed: 'mostly time-and-materials' -> 'many' (text: Viele Verträge).
- cand-496533191735 (2020): confirmed - URL ok; Tz. 728-756 read in full; every figure (82 portals, 3,500 users, dates, five alternatives, flaws) and recommendations match; no amounts; none label correct (five alternatives not identified as open source).
- cand-c7705b3c2de1 (2021): corrected - URL ok; Tz. 63-88 read; summary content matches (Tz. 70, 72, 73, 76-81); no amounts; none label kept (open source recommended as way out, no comparison). Title fixed: section III.1 runs to Tz. 88, not 81.
- cand-e0c704bd7e8b (2021): confirmed - URL ok; Tz. 273-297 read (Tz. 295-296 eShop on open-source CMS, single-employee knowledge, Tz. 287 shop overlap); adoption_only label correct; no amounts (a 5 % procurement fee is mentioned in Tz. 286, not recorded, acceptable).
- cand-38df1c7187f3 (2023): corrected - URL ok; Tz. 151-183 read; all percentages, 805/135/72 and the three amounts with locators match; follow-up Tz. 666-678 in LFB 2025 confirmed (resolution not implemented by spring 2025). Wording fixed: 'a year later' -> in the 2025 report (two reports later); 'federal administrative cloud' -> German Administration Cloud (DVC). none label correct.
- cand-18a8095c25a6 (2026): confirmed - URL ok; V.10 Tz. 643-651 read; 4.2 years, five-year cycle, ministry argument and concession match; grep of the whole LFB 2026 finds no open-source mention in this text; none correct; no amounts recorded (note: the contribution also covers sale of old equipment, Tz. 652-663, not summarised).
- cand-d0b2f9552452 (2019): confirmed - URL ok; III.2 Tz. 90-103 and Tz. 146-147 (Tabelle 18: 12 -> 27) read; every statement matches; none label correct (open source only required to be included in the economic assessment); no amounts.
- cand-317424470d5f (2015): confirmed - URL ok; section 3.3 Tz. 139-158 and 3.2 Tz. 134 read; IT-SR 29.08.2005, IT-Richtlinien expired 22.07.2007, Tz. 153-157 goals and Tz. 154 open-source sentence match; none label correct; no amounts.
- cand-54519820647a (2012): confirmed - URL ok; Beitrag 4, Tz. 215-238 read; over 70 Mio per year (2010, 2011), 178 measures / 82 assessments, controlling absent since March 2009, no project releases all match; no open-source mention; none correct.
