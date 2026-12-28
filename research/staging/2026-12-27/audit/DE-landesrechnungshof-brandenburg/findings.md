# Landesrechnungshof Brandenburg (DE) — audit-observatory research, 2026-12-27

Issue #23 (follow-up of #21), gap "regional audit bodies". Agent research run (Claude subagent), not reviewed by a person. Read-only, at least 5 seconds between requests to the same host, no OCR, no browser automation, no logins.

## The body and how its publications can be searched

- Landesrechnungshof Brandenburg, Potsdam. Website: https://www.lrh-brandenburg.de/lrh/de/ (already in the dataset as `inst-6cf06ceb9b27`, with `contact_url` null).
- Mandate, from its own page (https://www.lrh-brandenburg.de/lrh/de/ueber-uns/aufgaben/): it audits the budget account and the regularity and economy of the whole budgetary and economic management of the Land, including special funds and Land enterprises.
- **No municipal audit.** The page for reports from the public (https://www.lrh-brandenburg.de/lrh/de/service/buergeranliegen/) states that, unlike in almost all other Länder, the Landesrechnungshof Brandenburg is not competent for municipal audit; the economy of districts and district-free towns is examined by the municipal audit office (Kommunales Prüfungsamt) in the interior ministry. Software purchases of Brandenburg municipalities are therefore outside this body's reports.
- Citizen channel: the same page (Bürgeranliegen) takes hints from the public through a form; hints are recorded centrally and passed to the competent audit department; the sender gets no information on the outcome.
- Publications: https://www.lrh-brandenburg.de/lrh/de/veroeffentlichungen/ with four lists: annual reports (Jahresberichte, 2001-2026, one PDF per year), advisory reports to the Landtag (Beratungsberichte, six PDFs 2013-2020), broadcasting reports (Rundfunkberichte) and joint publications with other audit institutions.
- **There is no publication search.** The pages carry no search form (only a script reference to an autocomplete service of the Land portal, without a form on these pages). Individual audit communications (Prüfungsmitteilungen) are not published; only the annual-report contributions and the advisory reports are. The search was therefore done on the full text of the PDFs.

## What was read

Downloaded from the official site and converted with pdftotext (all have a text layer, none needs OCR; the largest is 24 MB):

- Annual reports 2012 to 2026 (15 PDFs, 191 to about 270 pages each).
- Advisory report of 24 June 2020 on the steering of digitalisation.
- Joint publication "IT-Mindestanforderungen 2025" of the audit institutions of the Federation and the Länder (May 2025), as published on this site.
- Five broadcasting reports opened to check authorship (see "What was not found").

Queries (regular expressions, case-insensitive, per PDF page) over all 16 report texts:

`open[- ]source|freie software|quelloffen` · `lizenz` · `herstellerabh|anbieterabh|lock-in|digitale[rn]? souver|abhängigkeit` · `wirtschaftlichkeitsuntersuchung` · `ZIT-BB|Brandenburgische[rn]? IT-Dienstleister|Dataport` · `cloud` · `Nachnutzung|Einer für Alle|EfA` · `Software` · `Inhouse|In-House`

and a pass over each table of contents for `IT|Digital|E-Akte|Software|Lizenz|Fachverfahren|E-Government|Online|Dienstleister|Beschaffung|Vergabe`. Every section that matched was then read in full before a record was written.

## What was found

15 candidates in `new_case_candidates.jsonl`, all read on the primary PDF, page locators as PDF page with the printed page in brackets where they differ.

Missing or defective economic, comparative or options assessment before buying or building software:

- 2016, Nr. 12, forumSTAR (courts): market survey limited to systems maintained by a group of Länder, one option left; appraisal of about EUR 10.5m over ten years without staff costs, never updated; at least EUR 9.62m spent; proof of economy under § 7 LHO not provided.
- 2016, Nr. 11, social services of the justice system: three products compared, appraisal done externally without weighing its two results, 135 licences for EUR 152,617.50 for 102 users, no data migration; the court doubts the lawfulness of the purchase.
- 2015, Nr. 20, MaViS (road agency): appraisal after the start of the award procedure and for a single option; expected benefit EUR 271,427, the court calculates a disadvantage of EUR 1,184,766 after eight years without operational use.
- 2017, Nr. 13, ordnance disposal service: specialist system developed by a public university through repeated orders without competition, no appraisal, EUR 548,792.30.
- 2017, Nr. 19, EL.DOK (follow-up): the Land's document-management system "not economical at its present stage", half of the planned users.
- 2018, Nr. 12, data centre of the Land's IT provider: years of planning a new building without appraisal, later found less economical than renting; tender ended with a single bidder (infrastructure, not software).
- 2020, advisory report: the digital agency was founded without the appraisal required by § 7 LHO.

Dependence on one supplier:

- 2021, Nr. 15, prison e-learning platform: one operator for nearly 20 years, full financing by grant, maintenance contract without procurement file on the argument that only the operator could do it; the court suggests a market survey.
- 2013, Nr. 22 (follow-up of the 2011 report): "high dependence on private companies" in police IT projects, project leadership of one procedure for years with a freelance worker.
- 2014, Nr. 8, fire and civil-protection school: application programmed and supported by a retired former employee without contract; recommendation to do largely without in-house developments.

In-house IT providers and public digital companies:

- 2026, Nr. 17, digital agency: EUR 15.4m in 2020-2024, no lasting digital product.
- 2026 and 2025, Tz. 6.5.2, Land IT provider (ZIT-BB): surpluses of EUR 7.1m to 14.3m a year against plans near zero; departmental budget lines for its services under-spent by EUR 8.1m to 12.9m a year; the court suggests reviewing the calculation of its charges.
- 2020, Nr. 12, separate IT provider for the justice system next to the Land's central one, under-staffed, decentralised and partly non-compliant IT purchases.

Reuse between administrations:

- 2022, Nr. 12, Online Access Act: late decision to oblige ministries to reuse "one for all" solutions, no core team for reuse, recommendation that ministries write reuse concepts with cost-calculation bases.

Context, not recorded as cases:

- The joint "IT-Mindestanforderungen 2025" (https://www.lrh-brandenburg.de/sixcms/media.php/land_bb_test_02.a.189.de/IT-Mindestanforderungen%202025_Ver%C3%B6ffentlichung.pdf) are a common audit standard, not an audit. PDF p. 6: IT strategies must address "technical and economic dependencies (digital sovereignty)". PDF p. 12: in the requirements analysis "product and supplier dependencies (lock-in effects) are to be avoided" and reuse considered; in detailed planning the alternatives to compare are taking over products existing in other administrations, joining or starting an IT group, market products, development by external firms and development by own staff, assessed in an economic appraisal. PDF p. 13: check in-house awards, use central procurement, avoid dependence on external staff. The document does not contain the words open source. The 2016 and 2017 Brandenburg audits above cite the earlier edition of these requirements as their yardstick.
- Annual reports 2012 and 2013, chapter 3 (accounts): continuing faults after the introduction of new accounting software, with EUR 355.2 thousand of additional consultancy from April 2009 to June 2011 (JB 2012, PDF p. 41). A software-introduction problem, with nothing on the purchase decision; not recorded.
- Annual report 2019, Nr. 11 (procurement management): duplicate procurement structures between the central procurement office and the Land IT provider for IT purchases (PDF p. 132). Not specific to software; not recorded.
- Annual reports 2021 (Nr. 13 and Nr. 17) and 2023 (Nr. 26): information security in the Land administration and at universities. Outside the topics of this run.

## What was not found

- **No text of this body in 2012-2026 mentions open-source or free software.** The search terms `open source`, `freie Software`, `quelloffen` return nothing in the 15 annual reports and the 2020 advisory report. There is no audit of an open-source adoption, of a return to proprietary software, or any comparison of open-source and proprietary options; all 15 records carry `oss_comparison_in_text: none`.
- No finding on unused licences or licence management, and no finding on cloud services (`cloud` returns nothing). "Digital sovereignty" appears only in the joint 2025 standard, not in an audit of this body.
- Annual reports 2019, 2023 and 2024 contain no contribution on software procurement.
- Broadcasting reports: of the five opened, four (ARD/ZDF Beitragsservice 2019, Zentrale Dispositionsstelle 2019, ARD.de 2020, bbp 2022) were issued by other audit institutions and only republished here; the fifth (rbb, consultancy and loans, 2023) is a joint audit with the Rechnungshof von Berlin, published by the Berlin court. None is on the topics of this run. The remaining broadcasting reports (mostly rbb governance, pay, holdings and pensions, by their titles) were not opened.

## What could not be read, and why

- The individual audit communications behind the annual-report contributions are not published (for example the communication of 3 June 2016 on e-government measures, file II 4 - 3650 - 02/14, cited in the 2018 report and the 2020 advisory report). Only the published summaries were read.
- Annual report 2011 (contributions Nr. 10, police IT projects, and Nr. 11, EL.DOK) is outside the 2012-2026 window and was not read; the 2013 and 2017 follow-up reports summarise them. It is the place to look for the original wording on dependence on private companies and for the EL.DOK appraisal.
- Press releases were listed but not read one by one; they repeat the annual reports.
- Landtag documents (committee treatment of the reports) were not searched; they are on another host and outside this task.
- No source was blocked, none needed OCR, no Wayback copy was needed.

## Open item of #23 (regional audit bodies) — answer for Brandenburg

Answered for this body. The Landesrechnungshof Brandenburg publishes only annual reports and a few advisory reports, has no search function, and its mandate stops at the Land level. Its ICT findings in 2012-2026 are about missing or defective economic appraisals, single-option decisions, repeated direct orders to one developer, and the governance and charging of the Land's own IT providers. It has published nothing on open-source software, licence costs, cloud or digital sovereignty. What stays open: municipal software spending in Brandenburg is audited by the municipal audit office in the interior ministry, whose reports were not part of this run; and the 2011 annual report has not been read.

## Proposed data updates (for the coordinator; nothing outside this directory was edited)

- `audit/data/institutions.jsonl`, `inst-6cf06ceb9b27`: `contact_url` could be set to https://www.lrh-brandenburg.de/lrh/de/service/buergeranliegen/ ; `mandate_note` ("competenze comunali variabili") can be made precise: no municipal audit competence in Brandenburg, stated on the body's own page.

## Verification

Adversarial check 2026-12-28 (Claude subagent, task auditv-DE-landesrechnungshof-brandenburg). Text of the PDFs reused from the earlier pdftotext conversion; amounts checked mechanically against the locator page, then claims read against the text. Record order = order in new_case_candidates.jsonl.

- [0] cand-c78a8395faa9 Jahresbericht 2026, Nr. 17 – DigitalAgentur Brande — **confirmed**: All five amounts found on the stated PDF pages (printed page = PDF page - 4); narrative, alternative of project grants (PDF p. 132) and ministry rebuttal match the text; no open-source mention in the report (0 hits). Not a software-choice audit, kept as context on digital-agency economy.
- [1] cand-ef0be1237cbc Jahresbericht 2026, Tz. 6.5.2 – Brandenburgischer  — **corrected**: Amounts all match PDF pp. 50-51 (table 19: deficits 8.4/8.7/12.9/11.2/8.1m). Summary wording fixed: the 11.1m is the total planned investment of ZIT-BB (civil plus police IT), not the police part alone. No open-source mention.
- [2] cand-b152f3ffa67d Jahresbericht 2025, Tz. 6.5.2 – Jahresabschlüsse 2 — **confirmed**: Amounts and table 25 match PDF pp. 60-61 (12.3m, 6.0m/6.3m, reserve 21.4m, 3.7m carried forward, none of three measures finished). No open-source mention. Accounts review, not software choice.
- [3] cand-a8a565cf0406 Jahresbericht 2022, Nr. 12 – Umsetzung des Onlinez — **confirmed**: Checked against PDF pp. 119-132: 4-year delay to cabinet decision, 2.58/2.2 FTE, no Kernteam Nachnutzung, almost 16% of 6,077 services unclear, 1.5m OZG budget reduced during audit, recommendations (central solutions, reuse concepts, cost calculation bases, legal basis for municipal funding) and MIK rejection all in text. EfA reuse is between administrations, no licence comparison; oss none correct.
- [4] cand-f1e43f62cad4 Jahresbericht 2021, Nr. 15 – Elektronisches Lernen — **corrected**: Amounts, table 21, 46,146.85 (nine days in 2017-2019), 65 calls a day, 400 programs/fewer than 30, 11 years without success control, market survey recommendation all match PDF pp. 156-165 (printed = PDF - 2). Wording fixed: text says the ministry stated there was no award procedure (keinen Vergabevorgang) for the maintenance contract, not that a file was missing. No open-source mention (footnote 7 names offline learning portals of a vocational-school association, not licence models).
- [5] cand-2558bd0e68a1 Jahresbericht 2020, Nr. 12 – Zentraler Dienstleist — **confirmed**: Checked against PDF pp. 145-154: no compelling reason for separation, 100 target posts 2019 vs 73 budgeted and about half filled, none of 13 tasks fully done by end 2019, concepts unusable, decentral/incomplete procurement files, recommendations (compare plan/actual, closer ZIT-BB cooperation, framework contracts) and open question on ZenIT's future all in text. No amounts in record: correct for the summary (73/100 are posts).
- [6] cand-11e77db5bef8 Beratungsbericht an den Landtag (§ 88 Absatz 2 LHO — **corrected**: Claims on DigitalAgentur (25,000 share capital p. 29, no s. 7 LHO appraisal, abstract variant comparison, presentation by an external provider, s. 65 LHO doubt), five-person Staatskanzlei unit, 2003 e-government strategy, 2008 document-management decision all match. Summary wording fixed: the recommendation is to finalise and publish the e-government strategy (p. 42) and to set concrete targets and indicators for the digitalisation strategy, not a single 'binding strategy with indicators'. Title page lists the deciding college by name; not copied into the record.
- [7] cand-7c73f30d2f11 Jahresbericht 2018, Nr. 12 – Innenministerium nahm — **confirmed**: PDF pp. 128-137 read: single bid, 8-month delay, negotiated procedure with one bidder, 33m/38m/65m figures, s. 7 LHO appraisal avoidable delay, BSI non-conformity, recommendations (compare appraisal with actual costs before extension, project-management guide, centralisation) all match. Software not the subject (data-centre rental), correctly noted; no open-source mention.
- [8] cand-b452ef3e2d95 Jahresbericht 2017, Nr. 13 – Die Integration des K — **confirmed**: PDF pp. 149-153 (printed = PDF): FIS developed with a university of applied sciences, repeated awards without sufficient procurement compliance, 2013 three-offer rule ignored, EUR 72,352/128 days without written contract invoiced within two weeks, 548,792.30 spend, budget shortfalls four times in six years and one over twentyfold, missing requirements analysis/economic appraisal/success control, ministry checklist. Title and Tz. 13.2.3 confirmed in table of contents (printed p. 146). 'exceeded' in the budget sentence is a loose rendering of 'nicht auskömmlich' but acceptable.
- [9] cand-8a72263ff473 Jahresbericht 2017, Nr. 19 – Digitale Verwaltung ( — **confirmed**: PDF pp. 210-212: follow-up of 2011 report No. 11, 2016 re-audit, system not economical at current stage, about half of planned users since 2012, full productive use outside the interior ministry only in one other ministry, 2008 cabinet decision for 2011, no amounts - all as stated. No open-source mention.
- [10] cand-025d701cfe02 Jahresbericht 2016, Nr. 11 – Justiz muss den Sozia — **confirmed**: PDF pp. 111-116 (printed = PDF): three-option comparison (further development, second product of same supplier, third product known from a 2009 vendor presentation), external economic appraisal without ZIT-BB, 135 licences EUR 152,617.50 for 102 social workers in Dec 2014, manual re-entry of open cases, doubts on lawfulness, and the p. 116 statement that non-appraisal considerations are in principle inadmissible all in the text. 'none' correct: comparison is between commercial applications, no open-source mention.
- [11] cand-4dbd400b9ff7 Jahresbericht 2016, Nr. 12 – Einführung eines neue — **corrected**: All four amounts match PDF pp. 118-122 (printed = PDF). Wording fixed: the text says a detailed comparison of alternatives in an economic appraisal was planned and the working group then concluded only forumSTAR came into question; it does not say the comparison 'did not take place'. Rest (10.5m appraisal without staff costs, final version unknown, joined 16 Nov 2009 without adequate pre-study, no costs in project order, manual re-entry 5-6 FTE, end slipped to 2018-2019, s. 7 LHO proof missing) verified. No open-source mention.
- [12] cand-e3261d76f2db Jahresbericht 2015, Nr. 20 – Projektsteuerungsinst — **confirmed**: PDF pp. 203-210 (printed = PDF): 125,000 plan, 2007 target, Oct 2014 only program testing, no project order/leader/controller/milestones/cost overview/risk analysis/abort criteria, appraisal done in 2006 after award start and limited to one option (alternative: extending the SAP PS module), 271,427 benefit, 1,184,766 disadvantage at 31.12.2014, ministry rebuttal incl. 'calculatory, not budget-relevant' all as stated. oss none correct (comparison would be with another commercial module).
- [13] cand-5c70a694e6c1 Jahresbericht 2014, Nr. 8 – Organisation des Lehrb — **corrected**: Amounts (250,000 total, 28,480 declared but not incurred) and all findings match PDF pp. 145-149 (printed = PDF); Tz. 8.2.8/8.2.9 and chapter title confirmed in table of contents. URL page anchor corrected from page=147 to page=145 (start of Tz. 8.2.8; the Lehrgangsmanager part is on p. 147). No open-source mention.
- [14] cand-17a992dad360 Jahresbericht 2013, Nr. 22 – IT-Projekte zur Einsa — **confirmed**: PDF p. 183-184 (printed = PDF): Ergebnisbericht on Jahresbericht 2011 No. 10; high dependence on private firms, freelance project lead, no success controls, incomplete documentation and security concepts, ministry improvements and court's conclusion as stated; no amounts in the text, as the record says.

Checks common to all records (2026-12-28):
- All 13 PDF URLs and the 3 body.json URLs resolve (HTTP 206/200, application/pdf resp. text/html).
- No duplicate: no existing case or candidate in audit/data/audit_cases.jsonl or audit/review/new_case_candidates.jsonl comes from this body; no duplicates among the 15 records.
- No personal names in the records or in findings.md (the PDFs' imprint and the 2020 advisory report name officials; none copied).
- Open-source: zero hits for open source / freie Software / quelloffen in all 16 report texts; every `oss_comparison_in_text: none` is correct. Records 10, 11 and 12 contain comparisons of options, but only between commercial products or Länder-group procedures, so `none` still holds.
- Verdict totals: 10 confirmed, 5 corrected (records 1, 4, 6, 11 for summary wording, 13 for the URL page anchor), 0 rejected, 0 unverifiable. Relevance caveat: records 0, 1, 2, 3, 5, 7 are about organisation, accounts or infrastructure rather than a software purchase decision; they are accurate but weak as precedents for pre-market software evaluation.
