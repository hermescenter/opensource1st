# Switzerland (CH) — first legal analysis, staging report

Task `newj-CH`, 27 December 2026 (issue #24, roadmap item 11). Status: agent-draft. Confidence: **medium**. Categories proposed: **D, C, B**. Data file: `research/staging/2026-12-27/jurisdictions/CH.json`.

## Proposed matrix row (for the human reviewer; not applied)

| Field | Proposed text |
|---|---|
| name | Switzerland |
| force | Statutory open-source release duty; administrative ICT governance |
| req | EMBAG Art. 9: federal authorities must publish as open source the software they develop or commission; no preference when buying licences, OSS and proprietary evaluated equally. DigiV Art. 9: make-or-buy decided on market analyses; directive W012 requires a documented digital-sovereignty check in new federal ICT projects from 2026. |
| evidence | Market analysis; HERMES study with evaluated options; documented sovereignty assessment; direct-award justification (BöB Art. 21(4)) |

## Bottom line

- **No comparative-assessment, reuse-first or OSS-priority duty before purchase was identified at federal level.** The federal procurement competence centre states that the EMBAG has no rule on buying licences of pre-existing software and that buyers remain free to choose OSS or proprietary; the Chancellery guideline asks for equal treatment and equal evaluation.
- **Binding "public code" rule:** EMBAG Art. 9 (in force 1 January 2024) — source code of software developed by or for federal authorities is published under an open-source licence, free of charge, with two narrow exceptions (third-party rights, security). Every federal software tender must therefore provide for publication.
- **Governance:** DigiV Art. 9 (make-or-buy on market analyses; in force 1 May 2025, replaces the VDTI); directive W012 (binding on the central administration, new ICT projects from 1 January 2026: documented assessment of supplier and proprietary dependence, replaceability); HERMES study (options established and evaluated, documented). No central prior approval of software purchases.
- **Procurement law:** Switzerland does not transpose Directive 2014/24/EU (BöB implements the WTO GPA 2012). Functional equivalents: Art. 14(3) BöB/IVöB market survey (permitted; results must be disclosed in the tender documents), Art. 14(1)-(2) prior involvement, Art. 30 technical specifications, Art. 21(2)(c)/(e) direct award.
- **Case law:** BGE 137 II 313 (2011, OSS suppliers denied standing against a direct award of workplace software licences) was overruled on the burden of proof by BGE 150 II 105 (2023): the authority must prove that no adequate alternative exists.
- **Cantons:** IVöB 2019 mirrors the BöB. Bern DVG Art. 26: conditional release rule (substantial interest, proportionate effort). Zurich: two draft OSS provisions announced April 2026, wording and adoption not verified. 24 cantons not researched.

## Sources opened (all on 2026-12-27)

| Id | Source | Read |
|---|---|---|
| CH1 | EMBAG, SR 172.019, as of 1 May 2025 (Fedlex PDF) | full text |
| CH2 | EMBAG, version from 1 January 2027 (Fedlex PDF) | diff against CH1 (only Art. 17 repealed) |
| CH3 | DigiV, SR 172.019.1, as of 1 February 2026 (Fedlex PDF) | chapters 1-3, 7-10, annexes |
| CH4 | BöB, SR 172.056.1, as of 1 January 2026 (Fedlex PDF) | Arts. 2, 4, 10, 14, 21, 29, 30 |
| CH5 | VöB, SR 172.056.11, as of 1 September 2023 (Fedlex PDF) | Arts. 7, 10, 24, article list |
| CH6 | Directive W012 V1.0, Federal Chancellery (French version) | full text |
| CH7 | Em002 Strategic OSS guideline V2.0 | sections 1-5 |
| CH8 | Em002-1 Practice guideline V2.0 | headings and keyword passages only |
| CH9 | Em002-7 Procurement and OSS V2.0 | chapters 1-3, section 5.2 |
| CH10 | KBB leaflet on software procurement and Art. 9 EMBAG, 11 June 2025 | full text |
| CH11 | BGE 150 II 105 (bger.ch) | headnote, E. 5.5-5.9 |
| CH12 | BGE 137 II 313 (bger.ch) | headnote, facts |
| CH13 | HERMES Online, task "Prepare study" (English page) | full page |
| CH14 | Federal Council report on digital sovereignty, 26 November 2025 | passages on OSS, cloud, lock-in |
| CH15 | Federal Audit Office ICT synthesis report EFK-25790, 23 May 2025 | keyword search only (no relevant passage) |
| CH16 | IVöB 2019 (BPUK text) | Arts. 14, 21, 30 |
| CH17 | Canton of Bern, DVG, BSG 109.1 (BELEX JSON interface) | Arts. 1-4, 26 |
| CH18 | Canton of Zurich, RRB 439/2026 | full decision (draft provisions not included) |

Fedlex texts were located through the official SPARQL endpoint (`fedlex.data.admin.ch/sparqlendpoint`) and downloaded as PDF-A from the Fedlex filestore, which avoids the JavaScript-only `www.fedlex.admin.ch` pages. This may be worth adding to the country-agent prompt as the method for Swiss federal law.

## Could not be read

| Source | What was tried | Result |
|---|---|---|
| BBL «Wegleitung Open Source in der Beschaffung», «Checkliste Integral-Ausnahme Art. 9 EMBAG» | referenced only with federal intranet links | not accessible; perimap.admin.ch link not tried |
| Directive W007 (projects and portfolio); W012 German original; AR010 cloud principles; W010 architecture principles | curl, old `bk.admin.ch/dam/bk/de/...` paths from the search index | HTTP 404 (site migration); W012 read in French only |
| Federal Council report copy on parlament.ch | curl and WebFetch | HTTP 403 (read instead on cms.news.admin.ch) |
| admin.ch press releases (26 Nov and 12 Dec 2025) | curl | HTTP 403 "Access Denied"; first one read via WebFetch as summary only, second not opened |
| St. Gallen council motion document (ratsinfo.sg.ch) | curl, 60 s | timeout; claim kept out of the data |
| Zurich draft OSS provisions (VOG RR) | two VOG RR amendments of 21 October 2026 opened, no OSS content | wording and adoption not verified |
| Em002-2 release instructions, cloud strategy 2020, federal ICT general terms, EMBAG dispatch (BBl 2022 804), Bern DVV | not attempted in this pass | open questions |

No OCR, headless browser or login was used. No secondary copy is cited as an official text; press items appeared only in search results and are not used as sources.

## Verification

Task `newjv-CH`, adversarial verification, 28 December 2026. Each URL was requested again (curl, browser User-Agent, at least 5 s between requests to the same host); content was checked against the text of the file now served (or the earlier download of the same URL when byte size matched).

| Id | Opened | Verdict | Note |
|---|---|---|---|
| CH-EMBAG-9 | yes | confirmed | HTTP 200, PDF Stand 1 May 2025. Title, SR 172.019, AS 2023 682, in force 1 Jan 2024 (Art. 2(2) 1 May 2025, AS 2025 234) confirmed; Arts. 2, 9(1)-(6), 11, 12(3), 13 match the quotes and paraphrases. |
| CH-DIGIV | yes | confirmed (minor addition) | HTTP 200, Stand 1 Feb 2026, AS 2025 235, in force 1 May 2025 (Art. 49). Arts. 3, 5, 9(1), 11, 40 (incl. para. 3 deviations), 42, 43, 44, 46, Annex 1 (three units, Arts. 9-10 EMBAG) and Annex 2 (repeal of EMBAG ordinance 2023 and VDTI) match. Arts. 35-37 (key projects), used in the analysis, added to the provision. |
| CH-W012 | yes | confirmed (gloss qualified) | HTTP 200, French version; Annex A: original language German, decided 10 Dec 2025, in force 1 Jan 2026, new projects only; based on Art. 40 DigiV. Sections 3, 3.1, 3.3, Annex E and the guiding questions match. Body informed is named 'conseil TNI' in the French text; equation with the Digitalisation Council marked as unverified. |
| CH-EM002 | yes | confirmed | HTTP 200. Em002 V2.0, 'Verbindlichkeit: Empfehlung', released 9 Dec 2025 by the D-DTI under Art. 40 DigiV, replaces V1.1 of 25 Feb 2025. Section 1.2 (2005 equal-treatment principle), section 3 (equal treatment and evaluation; release mandatory; no central responsibility; no common platform; OSS without fees downloadable without tender) and section 5 (nine measures, measure 7 overview) match. |
| CH-EM002-1 | yes | corrected | HTTP 200. Em002-1 V2.0, recommendation, released 9 Dec 2025, replaces V1.1 of 25 Feb 2025. Chapter 6 references confirmed. Corrected: the market-analysis passage is in chapter 7 and says requirements and, where appropriate, a market analysis should be the starting point; it does not say the search data serve as a market analysis. |
| CH-EM002-7 | yes | corrected (minor) | HTTP 200. Em002-7 V2.0, recommendation, new document, released 9 Dec 2025 under Art. 40 DigiV. Chapter 1 (consumption not a procurement; OSS as condition permissible unless market excessively restricted), chapter 3 (open standards, disclosed interfaces, eCH), section 5.2 and the SaaS/pre-existing software warning confirmed. Corrected: the TCO statement is in chapter 4, not chapter 3. |
| CH-KBB-MB | yes | confirmed | HTTP 200 (served under /dam/en/ path, German text). KBB Merkblatt, Stand 11 June 2025. All quoted passages (no rule on licences of pre-existing software; OSS licence requirement normally permissible, restriction to proprietary hardly justifiable; broad software notion; tender-stage precautions; two narrow exceptions; effort and benefit irrelevant, removed by Parliament; milder measures; copyleft/permissive decision; security reports; contractual precautions) match. |
| CH-BOEB | yes | corrected (minor) | HTTP 200, Stand 1 Jan 2026, AS 2020 641, in force 1 Jan 2021. Arts. 14(1)-(3), 21(2)(c),(e), 21(4)-(5), 29(1), 30(2)-(3) match. Corrected: the preamble cites not only the GPA 2012 but also the 1999 CH-EC procurement agreement and the EFTA Convention; added to provision and analysis. |
| CH-VOEB | yes | confirmed (citation completed) | HTTP 200, Stand 1 Sep 2023, in force 1 Jan 2021 (Art. 32). Arts. 7, 10(1), 24(1)-(2) match. AS reference AS 2020 691 added to the citation. |
| CH-BGE-150-II-105 | yes | corrected | HTTP 200 (bger.ch, French judgment, German headnote). Headnote quote, E. 5.9, 5.9.3, 5.10 and E. 6 confirmed. Corrected: the case applied former Vaud law (aRLMP-VD); BöB/IVöB 2019 Art. 21(2)(c) are cited in the headnote and E. 5.10 but were not the law applied; the change of case law is partial; facts (Vaud, 2021, simap.ch) made specific. |
| CH-BGE-137-II-313 | yes | confirmed (nuanced) | HTTP 200. Headnote, facts (direct award of 23 Feb 2009 by the federal procurement office, licence extension for the standard federal workplace, 18 OSS suppliers) and E. 3.6 confirmed. Added: withdrawal of seven appellants, E. 3.5; the overruling by BGE 150 II 105 is partial (burden of proof only), wording adjusted in provision and analysis. |
| CH-HERMES-STUDY | yes | corrected (minor) | HTTP 200. Quotes on options (custom development vs market solution), procurement analysis, criteria and weighting, documented evaluation confirmed; no mention of open source or reuse confirmed. Removed as unverified: the statement that HERMES is described on its site as an open standard (not on the page opened). |
| CH-BR-DIGSOV-2025 | yes | confirmed | HTTP 200, report of 26 Nov 2025 on postulate 22.4411. Section 6.1.2 (OSS promotion, Art. 9 EMBAG, 2024 feasibility study on OSS office automation as fallback for sensitive data, hybrid multi-cloud strategy of 11 Dec 2020), example 3 'Vendor-Lock-in' and the finding that risks are 'bis anhin nicht systematisch und vollumfänglich erfasst' confirmed. |
| CH-EFK-25790 | yes | corrected | HTTP 200, EFK-25790, 23 May 2025. Keyword search repeated: no OSS, lock-in, direct-award or reuse hits confirmed. Corrected: the report is not silent on the topic: it criticises the lack of life-cycle cost focus in ICT procurement and reports reduced supplier dependence in one audited application; one 'Abhängigkeit' hit concerns a supplier. Provision and analysis updated. |
| CH-IVOEB-2019 | yes | confirmed (scope corrected) | HTTP 200 (BPUK copy, not an official cantonal collection). Arts. 14(1)-(3), 21(2)(c),(e), 30 match. Corrected: Art. 65(2) keeps the 2001 agreement for non-acceding cantons, so the analysis no longer says all cantons procure under IVöB 2019; the date 15 Nov 2019 is not in the PDF text (flagged). |
| CH-BE-DVG-26 | yes | confirmed (version note added) | HTTP 200 (BELEX JSON API of the official portal). Art. 26(1),(2),(4) and Art. 4 match; adopted 7 Mar 2022, in force 1 Mar 2023. Added: current version in force since 1 Sep 2026 (amendment of 3 Dec 2025, Arts. 27-30 repealed), Art. 26 unchanged per the official change table; open question updated. |
| CH-ZH-RRB-439-2026 | yes | confirmed | HTTP 200. RRB 439/2026 of 15 Apr 2026 (consultation authorisation) states that two new OSS provisions are to be added to the VOG RR (LS 172.11) and refers to motion KR-Nr. 391/2024; no wording given. The two VOG RR amendments of 21 Oct 2026 downloaded earlier contain no OSS provision (re-checked in the earlier local copies only, not re-downloaded). Status 'pending' and binding 'policy' appropriate. |
| CH2 (EMBAG from 2027) | yes | confirmed | HTTP 200. Diff against 2025 text: only Art. 17 repealed (BG of 20 March 2026, Entlastungspaket 2027, AS 2026 393), effective 1 Jan 2027; Art. 9 unchanged. |
| categories / analysis | n/a | confirmed with corrections | Categories D (EMBAG Arts. 9, 12), C (DigiV Arts. 9, 40; W012) and B (BöB Arts. 14(3), 21, 30; BGE 150 II 105) fit the en.json definitions; A not claimed, correctly, since no software-specific comparative or reuse duty was found (stated as a research gap). Every analysis sentence traced to an instrument; five analysis passages and the summary adjusted (see below). Confidence stays medium (W012 in French only, Em002-1 read in part). |

### Corrected claims

All 17 instruments and 18 new_sources URLs answered HTTP 200 on 28 December 2026; no item is unverifiable. No URL changed.

1. **CH-BGE-150-II-105**: the case was decided under the former Vaud procurement rules (Art. 8(1)(c) aRLMP-VD). Art. 21(2)(c) BöB / IVöB 2019 is cited in the headnote and E. 5.10 extends the rule to it, but it was not the law applied. The change of case law is partial ("partiellement"): the standing requirement stays. Facts made specific (Vaud, 2021, simap.ch). Summary reworded: the authority must prove the absence of an adequate alternative *when a direct award resting on that ground is challenged*, not "before" every direct software award.
2. **CH-BGE-137-II-313**: seven of the 18 appellants withdrew and the lower court declined to hear the other eleven. The headnote also says there was no unlawful reversal of the burden of proof (E. 3.5). "Overruled" changed to "partly abandoned" in the provision and the analysis.
3. **CH-EFK-25790**: the report is not silent on the topic. It names the lack of focus on life-cycle ICT costs in procurement as a cause of cost problems: suppliers offer only investment costs and recoup low prices through licence fees. It also reports reduced supplier dependence in one audited central application. The provision, `practice_and_evidence` and `oversight_and_enforcement` now say this. Still no passage on open source or Art. 9 EMBAG.
4. **CH-IVOEB-2019**: Art. 65(2) keeps the 2001 agreement for cantons that have not acceded, so `scope_and_addressees` and `regional_and_local_level` no longer say that all cantons procure under the IVöB 2019. The date 15 November 2019 is not in the PDF text: flagged, and added to the open questions.
5. **CH-BOEB**: the preamble implements the GPA 2012 Protocol, the 1999 Switzerland–EC procurement agreement and the EFTA Convention, not only the GPA. The provision and `interplay_with_procurement_law` were updated.
6. **CH-EM002-1**: the market-analysis passage is in chapter 7. It says the starting point should be a minimal list of requirements and, where appropriate, a market analysis. It does not say the search results serve as a market analysis. The KBB model documents are now named.
7. **CH-EM002-7**: the TCO statement is in chapter 4, not chapter 3; the eCH wording was made precise.
8. **CH-W012**: the body to be informed is called "conseil TNI" in the French text. Equating it with the DigiV *Digitalisierungsrat* is marked as unverified (open question added). The `oversight_and_enforcement` wording was changed to match.
9. **CH-HERMES-STUDY**: removed the unverified statement that the page describes HERMES as an open standard.
10. **CH-DIGIV**: Arts. 35-37 (key projects), which the analysis relies on, were added to the provision.
11. **CH-VOEB**: AS 2020 691 was added to the citation.
12. **CH-BE-DVG-26**: added the current version (in force since 1 September 2026; the amendment of 3 December 2025 repealed Arts. 27-30). Art. 26 is unchanged according to the official change table. The related open question was updated.

Confirmed without change: CH-EMBAG-9 and CH2, CH-KBB-MB, CH-EM002, CH-BR-DIGSOV-2025, CH-ZH-RRB-439-2026 (the two VOG RR amendments of 21 October 2026 were re-checked only in the earlier local copies). Categories D, C, B and confidence "medium" kept.
