# Bosnia and Herzegovina (BA): first legal analysis, staging report

Task newj-BA, 27 December 2026 (issue #24). Status: agent-draft. Confidence: medium. Data file: `research/staging/2026-12-27/jurisdictions/BA.json`.

## Proposed matrix row (for human review; no row exists yet)

| Field | Proposed text |
|---|---|
| name | Bosnia and Herzegovina |
| cats | B, D, C |
| force | Binding procurement law (general); government decision as policy; sub-state ICT approval |
| req | Public Procurement Act Art. 14a (since 2022): every contracting authority must check the market before starting a procedure and file a written note; no software-specific assessment. The 2018 Interoperability Framework (state institutions) sets reuse, openness and open-standards principles as policy. Prior ICT approval exists only at sub-state level (Sarajevo Canton, Republika Srpska). |
| evidence | Written note on the prior market check; procurement plan entry; prior consent of the e-government council (Sarajevo Canton) |

## Bottom line

- No rule requiring a comparative software assessment, a reuse check or open-source priority was identified at state, entity or cantonal level.
- Procurement law is one state-level act for the whole country (Zakon o javnim nabavkama, Sl. glasnik BiH 39/14, 59/22, 50/24). Art. 14a makes the prior market check a duty, with a written note in the file; the Act does not define its scope. Art. 54 = technical specifications (brand references only with "or equivalent"); Arts. 52, 68(2), 72(6), 116(2)(o) = prior involvement; Arts. 21(c) and 22(b) = the single-supplier exceptions used for software. The 2022 act states that it takes over Directive 2014/24/EU; the Commission still asks for further alignment.
- Interoperability Framework (Council of Ministers decision, Sl. glasnik BiH 53/18): applies to state institutions only; principles of openness, reuse of solutions, technological neutrality, preference for open standards, shared open-source libraries. No procedure, no sanction.
- Sector rule: the identity-documents agency's Standards for equipment and software (v8, 2024) require a prior opinion on technical specifications and recommend open-source software "wherever possible", while naming commercial products as standards for some components.
- Sub-state: Sarajevo Canton Act on electronic governance (2025), Art. 41(6): prior consent of the cantonal e-government council for digitalisation projects. Republika Srpska: the 2023 Act on the ICT Agency gives the Agency prior consent over ICT projects and procurement (Art. 5(1)(15)), read only from a non-official copy.
- Audit: the state audit office's annual report for 2025 finds unsystematic market research, brand-specific specifications in software and maintenance purchases with single bids, about 15% of contracts by negotiated procedure without notice.

## Sources opened (27 December 2026)

| Id | Source | How read |
|---|---|---|
| BA1 | Zakon o javnim nabavkama, unofficial consolidated text (39/14, 59/22, 50/24), parlament.ba | direct, pdftotext |
| BA2 | Odluka o usvajanju Okvira interoperabilnosti BiH, Sl. glasnik BiH 53/18, vijeceministara.gov.ba | Internet Archive capture of the official PDF (17 May 2023); live site refused connections |
| BA3 | Ured za reviziju institucija BiH, annual report on main findings and recommendations for 2025, revizija.gov.ba | direct, pdftotext |
| BA4 | Zakon o elektronskom upravljanju u Kantonu Sarajevo (11 Feb 2025), skupstina.ks.gov.ba | direct, .doc text extraction |
| BA5 | IDDEEA, Standardi za opremu i softver, v8 (30 Apr 2024), iddeea.gov.ba | direct, .docx text extraction |
| BA6 | Zakon o Agenciji za informaciono-komunikacione tehnologije Republike Srpske (28 Sep 2023) | non-official copy (RS Chamber of Commerce) via Internet Archive; lead only |
| BA7 | Stabilisation and Association Agreement, Art. 74, EUR-Lex | direct |
| BA8 | European Commission, BiH 2024 Report, SWD(2024) 691, Chapter 5 summary, eeas.europa.eu | direct, secondary |
| BA9 | Digital Public Administration factsheet 2024, supporting document BiH, joinup.ec.europa.eu | direct, secondary |
| BA10 | Open Source Observatory factsheet BiH, interoperable-europe.ec.europa.eu | direct, secondary |

Also opened, not used as a source: the Public Procurement Agency's August 2024 instruction on the 50/24 amendments (nothing on Art. 14a).

## Could not be read (recorded in open_questions)

- Official gazette issues of the Procurement Act (sluzbenilist.ba): not opened; dates of entry into force and application of Art. 14a not confirmed.
- www.javnenabavke.gov.ba: JavaScript application, legislation list empty for curl and the fetch tool. Agency guidance on Art. 14a, the direct-agreement rulebook, the 2024-2028 strategy and the drafts of a new procurement act were not read.
- vijeceministara.gov.ba: connection refused. E-government acts list, the form and rule on non-standard software, the Framework's implementation plans: not read.
- Republika Srpska: official gazette text of the ICT Agency Act and its implementing acts (komorars.ba copy 403, read via Internet Archive; narodnaskupstinars.net search returned the home page).
- Federation of BiH: budget-execution act 2025 is a scan without text layer (no OCR in this session); no entity ICT rule found.
- Brčko District, nine other cantons, municipalities: not researched. Sarajevo Canton implementing decree and council rules: not read.
- Case law of the Procurement Review Body and the Court of BiH on software exclusivity or brand-specific specifications: searched, not found.
- Full performance audit on competition in public procurement; entity audit offices; the 2014 telecommunications audit (seen only on a non-official host).
- Policy for Information Society Development 2017-2021 (Sl. glasnik BiH 42/17), PAR action plan, OGP action plan 2025-2027: secondary knowledge only.
- European Commission 2025 report (SWD(2025) 751): not located on an official host.

## Notes for the reviewer

- Categories: B for the mandatory market check, D for the Interoperability Framework and the open-source recommendation in the IDDEEA standards, C for the sub-state approval rules. If the Republika Srpska text is not confirmed and the cantonal rule is judged too local, C could be dropped.
- Art. 14a is worded as a duty ("provjerava"), stronger than Directive 2014/24/EU Art. 40; the audit office notes that the law does not set its scope or minimum content.
- The audit report's file name says 2024, its cover says 2025; cited as on the cover.
- Product and company names appearing in the IDDEEA standards and the audit report were left out on purpose (neutrality rule). No personal names recorded.

## Verification

Task newjv-BA, 28 December 2026. Adversarial check of every instrument and new source. Done. Method: each URL re-requested live (normal browser User-Agent); where the live file had the same byte size as the 27/12 download in the scratchpad, the earlier text extraction was re-read against every quoted article. No new research.

| Id | Opened | Verdict | Note |
|---|---|---|---|
| BA-ZJN-14A / BA1 | yes (live 200, same 1,037,855-byte PDF as the 27/12 download) | confirmed with corrections | Unofficial consolidated text (file says so, internal use only). Arts. 14a, 17, 21(c), 52(7), 54(9), 64, 68(2), 72(6), 116(2)(d)(o), 125 and 2022 Art. 56 checked word for word. Corrected: Art. 22(b) applies to goods only; 2022 entry-into-force rule is Art. 59, not Art. 56; Art. 72(6) bar is for at least six months; defence is a special regime by rulebook (Art. 8(3)) with exclusions (Art. 10d), not simply outside the Act. Insertion of Art. 14a by 59/22 not visible in plain text: kept as the drafter's attribution. |
| BA-OI-2018 / BA2 | yes (Internet Archive capture, live 200, same 606,593-byte PDF; official host vijeceministara.gov.ba not retried) | confirmed with corrections | Sl. glasnik BiH 53/18 of 31 July 2018, VM broj 114/18 of 18 June 2018, Arts. 1-3, 5, 12, 13 and Framework 3.9-3.11, the open-standards sentence and 6.10 match. Corrected: the procurement-documentation point (5.1) is listed as an institution's "interest", not a duty; Art. 5 wording made precise; Croatian version read. |
| BA-IDDEEA-STD-V8 / BA5 | yes (live 200, same 1,957,674-byte .docx) | confirmed with corrections | Number 15-04-50-2-663-4/2024, 30 Apr 2024, version 8, scope, 15-day opinion procedure, "legal software" and the open-source recommendation "gdje god je to moguće" all match. Corrected: no W3C reference found (XML/SOAP web services and OASIS WSS instead); the opinion procedure covers equipment, not software; basis is Art. 20 of the Act on the Agency as cited in the document (Act not opened). |
| BA-KS-ZEU-2025 / BA4 | yes (live 200, same 358,400-byte .doc; text from the 27/12 extraction) | confirmed, status caveat added | Broj 01-02-4869/25 of 11 Feb 2025; Arts. 1, 2(d), 4(b), 9, 11, 17(3), 41(6), 43, 50 match. Art. 44 read in full: no fine for missing Council consent. Gazette publication / entry into force not verified: noted in provision. |
| BA-RS-AIKT-2023 / BA6 | yes (Internet Archive capture 20240304203821, 340,700-byte PDF; the "web/2/" redirect URL returned 503 once, replaced with the timestamped capture) | confirmed as a non-official copy only (lead) | Number 02/1-021-1048/23, 28 Sep 2023; Art. 5(1)(14), (15), (16), 5(2), 25(1) quoted correctly. Not an official text; gazette issue and entry into force unverified (already in open_questions). |
| BA-AUDIT-2025 / BA3 | yes (live 200, same 1,436,284-byte PDF) | confirmed | Cover "za 2025. godinu", Sarajevo, September 2026; file name says 2024 (as the drafter noted). Sections 3.6.1 and 3.6.4 (incl. "nabavke softvera kao i usluga održavanja", single qualified bid), the recommendations, the 15% figure and the sentence on the prior market check ("različito primjenjuje i dokumentuje ... ne precizira opseg i minimalne uslove") and the office-software licence finding match. Added: the 15% performance-audit figure sits next to 2023 data. |
| BA-SAA-74 / BA7 | yes (27/12 EUR-Lex HTML download re-read; live request on 28/12 returned HTTP 202 bot challenge) | confirmed with correction | OJ L 164 and Art. 74(1)-(5) match. Corrected: approximation of legislation is Art. 70, not Art. 74. Entry-into-force date still unchecked (open question kept). |
| BA-EC-REPORT-2024 / BA8 | yes (live 200, same 1,315,047-byte PDF) | confirmed | SWD(2024) 691 final; Chapter 5 summary ("some level of preparation", some progress on the 2024-2028 strategy and the legal-protection amendment, "further align ... with the EU public procurement acquis") quoted correctly. Secondary source. |
| BA9 | yes (live 200, same 912,927-byte PDF) | corrected | NIFO 2024 supporting document (June 2024). "No particular initiatives" on cloud confirmed. The claim "no specific e-government strategy at state level" is not in the text: it says strategies were formulated, that the 2017-2021 Policy (42/17) exists and that a new Information Society Development Strategy is planned; analysis reworded. Secondary source. |
| BA10 | yes (live 200, same 158,498-byte PDF) | confirmed | OSOR factsheet: "no single government entity is solely responsible for digital affairs and open source" and "Open source mentions in the legal framework have decreased in recent years" quoted correctly. Secondary source, undated in text. |
| Categories | n/a | kept B, D, C | Checked against i18n/en.json: B (general procurement analysis / competition) = Art. 14a; D (open source, standards, interoperability) = 2018 Framework and IDDEEA recommendation, both policy-level; C (ICT governance / approval) rests on the Sarajevo Canton Act (adopted text, publication unverified), the RS Act (non-official copy) and the IDDEEA prior opinion (sector-specific). C is the weakest; the reviewer may drop it. No A: absence of a software-specific rule is stated as a research gap. |

Confidence kept at **medium** (unofficial consolidated procurement text, non-official RS copy, secondary EU sources). `last_verified` set to 2026-12-28.

### Corrected claims

1. Art. 22(b) of the Procurement Act applies to **goods** contracts only (added to provision and analysis).
2. The 2022 amending act's approximation clause is Art. 56; entry into force and application (three months) are in **Art. 59**, not Art. 56.
3. Art. 72(6): the bar on employing persons who prepared the tender documents runs for at least six months.
4. Defence and security: not simply "outside the general regime"; the Act sets a special regime by Council of Ministers rulebook (Art. 8(3)) and excludes certain contracts (Art. 10d). The reference to Sarajevo Canton Act Art. 4 was removed from that sentence (Art. 4 excludes procurement and classified acts from e-procedure, not defence procurement).
5. Interoperability Framework, section 5.1: preparing procurement documentation "according to the recommendations of the Framework" is listed as being in an institution's **interest**, not as a duty (provision and core_obligation reworded). Art. 5 wording made precise; Croatian-language gazette version read.
6. IDDEEA standards: no **W3C** reference found; the text sets XML/SOAP web services and OASIS WS-Security. The prior-opinion procedure covers **equipment**, not software. Legal basis cited by the document is Art. 20 of the Act on the Agency (56/08), not opened.
7. Sarajevo Canton Act: Art. 44 read in full, no fine for missing Council consent; gazette publication and entry into force not verified (status "in-force" is an assumption, now said in provision and open_questions).
8. RS ICT Agency Act: URL replaced by the timestamped Internet Archive capture (20240304203821); still a non-official copy, lead only.
9. SAA: the approximation duty is **Art. 70**; Art. 74 is market opening (plus annual reporting in 74(5)).
10. Audit report: the 15% negotiated-procedure figure appears alongside 2023 data (noted).
11. NIFO 2024 factsheet: "no specific e-government strategy at state level" is **not** in the source; replaced with what it says (planned Information Society Development Strategy awaiting political support; 2017-2021 Policy 42/17 the last adopted; no particular cloud initiative).
12. New open questions: attribution of Art. 14a to 59/22 (underline styles not visible in extracted text); publication/entry into force of the Sarajevo Canton and RS acts.

Unverifiable items: none at instrument level; all ten sources opened. Residual unverified details are in open_questions.
