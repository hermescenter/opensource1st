# Albania (AL): first legal analysis, staging report

Task newj-AL, 27 December 2026 (issue #24). Status: agent-draft. Confidence: medium. Data file: `research/staging/2026-12-27/jurisdictions/AL.json`.

## Proposed matrix row (for human review; no row exists yet)

| Field | Proposed text |
|---|---|
| name | Albania |
| cats | C, D |
| force | Binding law and Council of Ministers decisions; central ICT approval (central administration) |
| req | AKSHI gives a binding opinion on ICT projects and approves terms of reference and technical specifications before procurement (Law 43/2023, VKM 673/2017, Instruction 2/2013: source-code ownership, technology neutrality). The 2025 National Interoperability Framework adds reuse analysis and a level playing field for open source on total cost of ownership. |
| evidence | AKSHI-approved terms of reference (Annex 1-3 templates); source-code rights clause; market study record (optional) |

## Bottom line

- No statute requires a comparative assessment of software alternatives, a reuse check with documented outcome, or open-source priority.
- Binding layer = central ICT governance. AKSHI (National Agency for Information Society) gives a mandatory opinion on public institutions' ICT projects (Law 43/2023 Art. 29(g)); central-administration bodies send terms of reference to AKSHI before procurement, AKSHI approves or refuses within 20 working days, approved specifications are binding (Instruction 2/2013 point 9; AKSHI service page "Miratimi i Projekteve TIK").
- What AKSHI checks: technology neutrality, "open system" as minimum requirement, migration costs inside total project cost, continuity, hosting in the Government Data Centre, interoperability platform, and transfer of source-code ownership to the institution at no extra cost (Instruction 2/2013 points 7-8; Annex 1 section 12). AKSHI administers the source code of every state system as representative of the State as owner (Law 43/2023 Art. 25(i)).
- National Interoperability Framework (VKM 216 of 17.4.2025, declared mandatory, worded as recommendations): level playing field and active, fair consideration of open source with total cost of ownership (Rec. 3), preference for open specifications (Rec. 4), reuse and sharing of solutions (Rec. 6), technology neutrality and data portability (Rec. 8-9), reuse analysis as first step (Rec. 36). No procedure, evidence format or sanction.
- Procurement law: Law 162/2020, "partially approximated" to Directive 2014/24/EU. Art. 35 = optional preliminary market study (Directive Arts. 40-41 merged), since Law 16/2024 run in the Electronic Procurement System and tied to the contract-value calculation; Art. 36 = technical specifications (Directive Art. 42), including the option to require transfer of intellectual property rights. ICT procurement above the small-value threshold goes through the state-owned central purchasing operator (VKM 531/2023 point 13/5).
- Sovereignty items: at least one copy of state data kept in Albania, fine ALL 5-10 million (Law 43/2023 Arts. 11(5), 55); primary node in the Government Data Centre (Art. 42(2)); "cloud first" in the Digital Agenda 2022-2026 (policy).
- Audit: KLSH 2016 (AKSHI approved specifications without international standards, procedure or records); KLSH 2023 (systems not transferred to AKSHI five years after the deadline, three because the source code was not handed over).
- Unitary state: no regional level found. Instruction 2/2013 is only recommended to local government units.

## Sources opened (27 December 2026)

| Id | Source | How read |
|---|---|---|
| AL1 | Ligj nr. 43/2023 "Për qeverisjen elektronike", consolidated to Law 25/2026 (akshi.gov.al PDF) | direct, pdftotext |
| AL2 | VKM nr. 673/2017 on the reorganisation of AKSHI, consolidated to 2019 (akshi.gov.al PDF) | direct, pdftotext |
| AL3 | Udhëzim nr. 2 of 2.9.2013, terms of reference for ICT projects (akshi.gov.al, scanned PDF, 6 pages) | page images read by the agent, no OCR |
| AL4 | Udhëzim nr. 1 of 12.3.2026 of the AKSHI director general (akshi.gov.al, scanned PDF, 2 pages) | page images read by the agent, no OCR |
| AL5 | AKSHI service page "Miratimi i Projekteve TIK" | direct, HTML |
| AL6 | Aneksi 1, terms-of-reference template (akshi.gov.al docx) | direct, docx text |
| AL7 | VKM nr. 216/2025, National Interoperability Framework (akshi.gov.al PDF) | direct, pdftotext; openness, reuse, neutrality sections read, rest by keyword |
| AL8 | Ligj nr. 162/2020 "Për prokurimin publik" (app.gov.al docx) | direct; Arts. 34-36, 53 read, rest by keyword |
| AL9 | Ligj nr. 16/2024 amending Law 162/2020 (app.gov.al docx) | direct; Arts. 11-12 read |
| AL10 | VKM nr. 285/2021, public procurement rules, consolidated (app.gov.al PDF) | direct; Art. 13 read |
| AL11 | VKM nr. 531/2023, central purchasing operator, consolidated to VKM 266/2026 (app.gov.al docx) | direct; points 1-5, 13/1-16 read |
| AL12 | VKM nr. 504/2025 amending VKM 531/2023 (app.gov.al PDF) | direct, pdftotext |
| AL13 | Udhëzim nr. 2 of 15.12.2026, ICT standard AKSHI-STD-2027-01 (akshi.gov.al, scanned PDF, 81 pages) | first 5 pages as images only |
| AL14 | VKM nr. 370/2022, Digital Agenda 2022-2026 (akshi.gov.al PDF) | keyword search only |
| AL15 | VKM nr. 710/2013, backup and business continuity, consolidated (akshi.gov.al PDF) | direct, point 1 read |
| AL16 | KLSH, notice on the audit of AKSHI 2014-2015 (klsh.org.al PDF) | finding 13 read, rest by keyword |
| AL17 | KLSH, performance audit "Performanca e ofrimit të shërbimeve online", 2023 (klsh.org.al PDF) | one passage read, rest by keyword |
| AL18 | AKSHI legislation list (47 documents) | direct, HTML |
| AL19 | Public Procurement Agency legislation pages | direct, HTML |

## What could not be read

- Official gazette portal qbz.gov.al: JavaScript application; curl on `https://qbz.gov.al/eli/ligj/2020/12/23/162` returns an empty shell (HTTP 200, 1.5 kB). No headless browser allowed in this session. All legal texts were read from copies published by AKSHI and the Public Procurement Agency (official bodies, not the gazette). Entry-into-force dates are therefore missing for most instruments.
- Law 25/2026 (amending text) and Law 100/2024: not read. The former wording of the repealed Art. 29 letters dh, e, ë of Law 43/2023 is unknown; the move of ICT procurement from AKSHI to the central purchasing operator is not dated.
- VKM 673/2017 after 2019: later amendments not checked.
- Threshold decision VKM 291/2024 (amended by VKM 331/2026): not read; the small-value threshold is not quantified.
- Instruction 2/2026: pages 6-81 (standard and annexes) not read. Annexes 2 and 3 of the terms-of-reference templates not read.
- Scanned instructions were read visually without OCR: quotations need a human re-check.
- `https://www.app.gov.al/legjislacioni/prokurimi-publik/rregullat-e-prokurimit-publik/` returned HTTP 404 (guessed path); the rules were found under the "vkm" page instead.
- Not searched: Public Procurement Commission decisions, court decisions, municipal acts, annual budget-implementation instructions, the cybersecurity law, Law 10325/2010 on state databases, the European Commission enlargement report, other KLSH IT audits.

## Points for the human reviewer

1. Category choice C + D: C rests on binding texts; D rests on a framework that is formally mandatory but written as recommendations. If D requires an enforceable rule, the row should be C only.
2. AKSHI's service page speaks of approval for projects "below the small-value procurement threshold", while Instruction 2/2013 has no threshold. The current scope of the pre-procurement approval needs confirmation.
3. Instruction 1/2026 does not say whether it replaces Instruction 2/2013; it refers only to the maintenance annex.
4. The register of certified software producers on AKSHI's site is shown as empty; no public catalogue of reusable government software was found (research gap, not a negative finding).

## Verification

Adversarial verification, task newjv-AL, 28 December 2026. Status: complete. Every URL in `new_sources` was re-opened on 28.12.2026 with curl (HTTP 200 for all 19; every file byte-identical to the 27.12 download, HTML pages identical or near-identical). Texts were then checked against the claims: text PDFs/docx through the extracted text, scanned PDFs (Instructions 2/2013, 1/2026, 2/2026) by viewing the page images, no OCR. The JSON was valid and complete; it did not look unfinished.

| Id | Opened | Verdict | Note |
|---|---|---|---|
| AL-L43-2023 | yes | confirmed | Re-downloaded 28.12 (same file as 27.12). Arts. 8(dh)/(e), 9(2), 11(5)-(6), 25(i) and closing paragraph, 26(c), 27(a)/(b)/(ë), 29(g)/(gj)/(j), 42(2), 54(1), 55-56 checked word by word: accurate. No 'burim të hapur' in text. Added to provision: Art. 27(c) (AKSHI procurement role for donor/foreign-funded ICT projects), Art. 58 (existing IT secondary acts survive if not conflicting), Art. 59 (in force 15 days after publication; date not read), Law 25/2026 transitional provision on procurement procedures. |
| AL-VKM673-2017 | yes | corrected | Re-downloaded, same file. Title page confirms consolidation to VKM 36/2018, 448/2018, 872/2019 and legal basis Law 9643/2006. Points 2, 5(i)/(j)/(k), 6(c)/(f)/(g)/(h)/(i)/(j), 18, 19 accurate. Corrected 6(z): approval of specifications applies to centralised procurement of ICT equipment below the small-value threshold, not to all procurement below it; 6(i) also gives AKSHI centralised procurement of ICT equipment above the threshold. |
| AL-UDH2-2013 | yes | confirmed | Re-downloaded, same file; all 5 pages plus cover viewed as images (no OCR). Title, number, date, points 3-6, 7(j), 8(a)-(e) with closing source-code paragraph, 9(a)-(f) match the provision. Added: in force on publication in the Official Gazette (date not verified); annexes are not in the PDF. Current status (in force vs replaced by Instruction 1/2026) remains open. |
| AL-UDH1-2026 | yes | confirmed | Re-downloaded, same file; both pages viewed. Number 1, date 12.3.2026, legal basis (Law 9000/2003 Art. 28(ç), Law 43/2023 Arts. 9(2), 27(a)), points 1-6 and publication on AKSHI's site match. No repeal clause for Instruction 2/2013; scope limited to the maintenance annex (Annex 2), which is not in the PDF. |
| AL-AKSHI-APPROVAL | yes | confirmed | Re-fetched 28.12 (HTML identical apart from 1 byte). Approval before procurement, 'below the small-value threshold' wording, items i-ii, legal basis VKM 673/2017 and Instruction 2/2013, 4 procedural steps, 1-20 working days, no fee, no validity limit: all accurate. The page now links Annex 1 at /2026/11/...-1.docx, not the /2026/12/...-3.docx copy cited as AL6. |
| AL-VKM216-2025 | yes | confirmed | Re-downloaded, same file. Number, date, legal basis Art. 27(ë) Law 43/2023, point 2 and 'hyn në fuqi menjëherë' confirmed (in_force_from 2025-04-17 correct). 'Mandatory for all who organise and implement ICT systems' (section 1.2), section 2.3 open-source sentence and Rec. 3 (quoted exactly), Rec. 4, Rec. 6, section 2.6 and Recs. 8-9, Rec. 19, Rec. 36 and the reuse-first-step text, section 4.3.5 catalogues: all accurate. |
| AL-L162-2020 | yes | confirmed | Re-downloaded, same docx. Footnote (docx footnotes part) 'përafruar pjesërisht' with Directives 2014/24, 2014/25, 89/665, 92/13 confirmed; Arts. 35(1)-(3) ('mund'), 36(1)-(4), 53, 87-88, Art. 132(1)(ç) fine ALL 50,000-200,000, entry into force 15 days after publication with effects from 31.3.2021 and repeal of Law 9643/2006: all accurate. Citation clarified: the URL is the original 2020 text, not a consolidation. |
| AL-VKM285-2021 | yes | confirmed | Re-downloaded, same PDF. Title page lists amendments VKM 710/2021, 498/2024, 545/2024; Art. 13(1)-(5) matches the provision; no 'software' occurrence in the extracted text. Note: the consolidated copy predates any amendment after 4.9.2024 (not checked). |
| AL-VKM531-2023 | yes | confirmed | Re-downloaded, same docx. Header lists the amendments (VKM 813 printed as '28.12.2013' in the source, evidently 2023); points 5, 13/3, 13/4, 13/5, 13/6 match the provision word for word. Date of insertion of 13/5 still unknown (open question kept). |
| AL-STD-2027 | yes | confirmed | Re-downloaded, same file; pages 1-5 viewed as images. Number, date, points 2(a)-(d), 3, 9 (application 1.1.2027-31.12.2028) and the Directive 2014/24 Art. 42 benchmark in standard section 2 confirmed. Added: entry into force on publication on AKSHI's site; section 1.3 exclusions (servers, data centres, classified, defence); EU references declared voluntary. Pages 6-81 not read. |
| AL-VKM370-2022 | yes | confirmed | Re-downloaded, same PDF. 'Modeli i Parë Cloud', cloud first in all forms, favour pre-approved mature large-scale public cloud providers confirmed; hybrid cloud for local government units is action-plan item 8 (AKSHI, 2024-2025, ALL 1 billion, foreign funds). No 'burim të hapur'/'open source'/source-code term found by keyword search: confirmed. Remains a keyword-level reading. |
| AL-VKM710-2013 | yes | confirmed | Re-downloaded, same PDF. Title, amendments (VKM 755/2016, 287/2021) and point 1 (business continuity and backup, primary node at Government Data Centre, secondary at Business Continuity Center) confirmed. Its legal basis Law 10273/2010 was repealed by Law 43/2023 Art. 58(1); it survives under Art. 58(2) only insofar as not in conflict (status 'in-force' therefore conditional). |
| AL-KLSH-2016 | yes | confirmed | Re-downloaded, same PDF. Programme 1134/1 (period 2014-2015), KLSH Chair decisions no. 84 of 30.6.2016 and no. 129 of 30.9.2016, finding 13 (78 objects, ALL 2,294,289 thousand, no reference to international standards, no procedure, no records, 'formalitet') and the recommendation for a written methodology: all accurate. Finding 13 also notes AKSHI had no procurement unit in 2014. |
| AL-KLSH-2023 | yes | confirmed | Re-downloaded, same PDF (48 pages, Tirana 2023). Passage confirmed: three systems of the General Directorate of Taxes (Nexus, digital map, BI) not taken over 'pasi nuk është dorëzuar kodi burim i tyre'; transfer still incomplete in October 2023, more than five years after 30.9.2018; finding raised in earlier audits. |
| AL6 (Annex 1 template) | yes | confirmed | docx re-downloaded (identical to 27.12 copy). Current-situation item on source-code availability, section 7 interoperability platform (ESB/Government Gateway), section 10 budget, section 12 source-code and documentation rights to the contracting authority: accurate. No occurrence of alternatives, reuse or open source: confirmed by keyword search. |
| AL9 (Law 16/2024) | yes | confirmed | Re-downloaded, same docx. Art. 11 (new Art. 34(11)-(12): automated contract value from INSTAT, customs/fiscalisation prices, past contracts, market study in the system as fallback) and Art. 12 (new Art. 35(4)) match. |
| AL12 (VKM 504/2025) | yes | confirmed | Re-downloaded, same PDF. Replaces point 5 as quoted; also repeals points 11, 12/2 and sets exceptions in 11/1 (security printing, State Intelligence Service); in force on publication in the Official Gazette. |
| AL18, AL19 (portals) | yes | confirmed | AL18 re-fetched: AKSHI 'Legjislacioni' page with 47 distinct document links (count confirmed). AL19 re-fetched: Public Procurement Agency legislation (VKM) page. AKSHI software-producer register page (cached 27.12) shows 'Regjistri është bosh'. Portals are finding aids, not legal sources. |

Summary: 18 rows; 17 confirmed, 1 corrected, 0 rejected, 0 unverifiable. No claim had to be moved to `open_questions`; confidence stays **medium**; categories C + D stay.

### Corrected or added claims (written into AL.json)

1. **VKM 673/2017 point 6(z)** (corrected): the draft said that below the small-value threshold AKSHI approval of technical specifications is required in general. The text limits it to *centralised procurement of ICT equipment* (*pajisjet TIK*) below that threshold. Point 6(i) also gives AKSHI centralised procurement of ICT equipment above the threshold (added).
2. **Law 43/2023** (added): Art. 27(c), still in force, makes AKSHI responsible for the procurement procedure and the contract in donor- or foreign-funded ICT projects. Art. 58(2) keeps existing IT secondary acts in force only where they do not conflict with the law, which is the condition for VKM 673/2017, VKM 710/2013 and Instruction 2/2013 to survive. Art. 59: in force 15 days after publication (publication date not read, so `in_force_from` stays null). Law 25/2026 has a transitional provision on procurement procedures already started. This suggests that the repealed Art. 29 letters dh, e and ë were procurement powers. That is an inference, and it was added to the open question.
3. **Law 162/2020** (citation clarified): the app.gov.al file is the original 2020 text, not a consolidation. The Law 16/2024 changes come from AL9. The fine for brand-specific specifications is in Art. 132(1)(ç), and appeal goes to the administrative court.
4. **Instruction 2/2013** (added): it enters into force on publication in the Official Gazette (date not verified). The annexes are not in the PDF.
5. **Instruction 2/2026** (added): it enters into force on publication on AKSHI's website. Section 1.3 of the standard excludes servers and data-centre infrastructure, classified systems and defence. Section 2 calls the EU references voluntary.
6. **VKM 710/2013** (note): its legal basis, Law 10273/2010, was repealed by Law 43/2023 Art. 58(1). Its status is therefore conditional on Art. 58(2).
7. **Analysis, interplay with procurement law** (rewritten): the draft said that a separate Art. 41-type rule was "located only in Art. 35". In fact no prior-involvement provision was found by keyword search. This is a research gap.
8. **Analysis, scope** (added): the Art. 58(2) survival condition for pre-2023 secondary acts.

### Checks on categories and analysis

- C (ICT governance / approval): supported by Law 43/2023 Art. 29(g), VKM 673/2017 point 6(h) and Instruction 2/2013 point 9 (binding AKSHI approval, approved specifications binding).
- D (open source, standards or interoperability): supported by VKM 216/2025, a decision declared mandatory but worded as recommendations (Recs. 3, 4, 6, 8, 9, 19, 36). The reviewer question in point 1 above still applies.
- B was not added. Law 162/2020 Art. 35 is an optional market study used for pricing. Comparable EU rows (for example IE, RO, SI) do not get B for the Art. 40-41 transposition alone.
- Every sentence of `analysis` traces to an instrument in the file or is worded as a gap ("not read", "not found", "research gap"). The claim that the software-producer register is empty was confirmed on the cached AKSHI page.

### Still open after verification (unchanged in open_questions)

Official gazette versions and entry-into-force dates (qbz.gov.al is JavaScript-only), the amending text of Law 25/2026, VKM 673/2017 after 2019, the threshold decision VKM 291/2024, Annexes 2-3 and pages 6-81 of Instruction 2/2026, and the full KLSH reports. These were not researched further because of the session budget.

