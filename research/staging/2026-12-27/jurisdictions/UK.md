# United Kingdom (UK): first legal analysis, staging report

Task `newj-UK`, 27 December 2026 (issue #24, roadmap item 11: benchmark countries). Status: agent-draft. Confidence: medium. Data file: `research/staging/2026-12-27/jurisdictions/UK.json`. No matrix row exists yet; nothing in `countries/`, `data.json` or `i18n/` was touched.

## Proposed matrix row (for the human reviewer)

| Field | Proposed text |
|---|---|
| name | United Kingdom |
| categories | A, C, D (policy-level software evaluation and reuse check; ICT assurance and Treasury approval; open standards and open code) |
| force | Government policy (comply-or-explain); no statutory software duty |
| req | Technology Code of Practice and DDaT Playbook (central government, comply-or-explain): plans must show equal consideration of open source, a reuse check, cloud first and a build-or-buy decision; open standards unless justified; new code open by default. Central spend controls ended 1 April 2026 (departmental assurance; pipeline from GBP 5m). Procurement Act 2023 ss. 16-17: optional market engagement, notice or reasons. |
| evidence | Purchasing strategy / delivery model assessment and Should Cost Model; pipeline entry; preliminary market engagement notice |

## Bottom line

- No statute on comparative software assessment, reuse-first or open-source priority. The open-source rule is neutrality plus consideration ("Give equal consideration to open source software"), not priority. The strong default concerns code government commissions itself ("open-source by default", Service Standard point 12).
- The main enforcement lever was removed in 2026. The Digital Assurance Playbook (1 April 2026) states that "digital and technology spend controls are removed"; departments run their own assurance, initiatives above GBP 5 million whole-life cost go into a central pipeline, and HM Treasury approves only above delegated limits or for novel, contentious or repercussive spend. The Technology Code of Practice landing page (October 2026) now says to "follow as many points as are practical", while points 3, 4 and 11 still refer to the abolished spend-control process.
- Procurement law is post-Brexit: the Procurement Act 2023 (in force 24 February 2025) replaced the Public Contracts Regulations 2015 (former transposition of Directive 2014/24/EU Arts. 40-42) outside Scotland. Section 16 keeps market engagement optional; section 17 adds a notice-or-reasons duty; section 56(2) bars reference to "a particular licensing model" where functional requirements would do. The last point matters for any tender that would require an open-source licence as such; its effect is untested in the sources found (author's inference, flagged in the JSON).
- Scotland keeps a near-verbatim transposition (S.S.I. 2015/446 reg. 41, read) and has its own service standard with "make new source code open". Wales and Northern Ireland are only partly covered.
- The National Audit Office (January 2025) found that government has no sourcing strategy for digital procurement; GDS wrote in May 2026 that no formal cross-government process exists for evaluating open-source products.

## Sources opened (27 December 2026)

GOV.UK pages were read through the official GOV.UK content API (`https://www.gov.uk/api/content/<same path>`), which returns the same official text as the page URL cited.

| Id | Source | URL |
|---|---|---|
| UK1 | Technology Code of Practice (landing page) | https://www.gov.uk/guidance/the-technology-code-of-practice |
| UK2 | TCoP point 3, Be open and use open source | https://www.gov.uk/guidance/be-open-and-use-open-source |
| UK3 | TCoP point 8, Share, reuse and collaborate | https://www.gov.uk/guidance/share-and-reuse-technology |
| UK4 | TCoP point 11, Define your purchasing strategy | https://www.gov.uk/guidance/define-your-purchasing-strategy |
| UK5 | TCoP point 5, Use cloud first | https://www.gov.uk/guidance/use-cloud-first |
| UK6 | TCoP point 4, Make use of open standards | https://www.gov.uk/guidance/make-use-of-open-standards |
| UK7 | Digital Assurance Playbook (full text) | https://www.gov.uk/government/publications/digital-assurance-playbook/digital-assurance-playbook |
| UK8 | Cabinet Office Controls collection | https://www.gov.uk/government/collections/cabinet-office-controls |
| UK9 | GovS 005 Digital (HTML, full text) | https://www.gov.uk/government/publications/government-functional-standard-govs-005-digital/government-functional-standard-govs-005-digital-html |
| UK10 | Open Standards Principles | https://www.gov.uk/government/publications/open-standards-principles/open-standards-principles |
| UK11 | Service Standard point 12 | https://www.gov.uk/service-manual/service-standard/point-12-make-new-source-code-open |
| UK12 | Government Cloud First policy | https://www.gov.uk/guidance/government-cloud-first-policy |
| UK13 | Managing technical lock-in in the cloud | https://www.gov.uk/guidance/managing-technical-lock-in-in-the-cloud |
| UK14 | Digital, Data and Technology Playbook (HTML; key passages) | https://www.gov.uk/government/publications/the-digital-data-and-technology-playbook/the-digital-data-and-technology-playbook-html |
| UK15 | Procurement Act 2023, Part 3 Chapter 1 (ss. 15-18) | https://www.legislation.gov.uk/ukpga/2023/54/part/3/chapter/1 |
| UK16 | Procurement Act 2023, s. 56 | https://www.legislation.gov.uk/ukpga/2023/54/section/56 |
| UK17 | Guidance: Preliminary Market Engagement | https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-preliminary-market-engagement-html |
| UK18 | Guidance: Technical Specifications | https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-technical-specifications-html |
| UK19 | National Procurement Policy Statement (publication page only) | https://www.gov.uk/government/publications/national-procurement-policy-statement |
| UK20, UK21 | Public Contracts Regulations 2015 regs. 40 and 42 (shown as revoked) | https://www.legislation.gov.uk/uksi/2015/102/regulation/40 |
| UK22 | NAO, Government's approach to technology suppliers (PDF, pdftotext) | https://www.nao.org.uk/wp-content/uploads/2025/01/governments-approach-to-technology-suppliers-addressing-the-challenges.pdf |
| UK23 | Public Contracts (Scotland) Regulations 2015 reg. 41 | https://www.legislation.gov.uk/ssi/2015/446/regulation/41 |
| UK24 | Digital Scotland Service Standard | https://servicemanual.gov.scot/service-standard |
| UK25 | Digital Service Standard for Wales (overview only) | https://digitalpublicservices.gov.wales/guidance-and-standards/digital-service-standard-wales |
| UK26 | Local Digital Declaration | https://www.localdigital.gov.uk/about-the-declaration/declaration/ |
| UK27 | GDS blog, Adopting open-source in local government (27 May 2026) | https://technology.blog.gov.uk/2026/05/27/adopting-open-source-in-local-government/ |

## What could not be read, or was not read

- House of Commons Library, briefing on digital sovereignty: `https://commonslibrary.parliament.uk/?s=digital+sovereignty` returned HTTP 403 to curl. The statement that the UK has no overarching digital-sovereignty policy comes from press reports only and is not used as a finding.
- Digital Service Standard for Wales, individual points: `.../digital-service-standard-wales/use-scalable-technology` returned "Page not found" (site relaunched); only the overview was read.
- National Procurement Policy Statement: only the publication page; the PDF text was not opened.
- Controls Report (Office for Value for Money, Budget 2025) and HM Treasury delegated authority limits: not located through GOV.UK search; described only through the Digital Assurance Playbook.
- Not opened in this pass: Procurement Act 2023 s. 2 and devolved-authority provisions; S.I. 2024/716 regs. 5-6 (savings); Public Contracts Regulations 2015 reg. 41; Scottish regs. 42-43 and the Procurement Reform (Scotland) Act 2014; Wales Procurement Policy Statement; Northern Ireland policy; GovS 008 Commercial; Sourcing Playbook; delivery model assessment and IPR guidance notes; Model Services Contract; Service Manual pages on open code.
- Case law: no official case-law database was searched; none is cited.
- The older guidance URL `https://www.gov.uk/guidance/digital-and-technology-spend-controls-version-7` returned 404 (guessed URL; the Playbook says version 6 was the last).

## Points for the reviewer

1. Category choice: A is included because the Technology Code of Practice requires plans to show open-source consideration, a reuse check and a build-or-buy decision; this is policy, weaker than a statutory comparative duty. A reviewer may prefer C, D only.
2. Several central documents (TCoP points 3, 4, 11; Open Standards Principles; Cloud First page; DDaT Playbook) still rely on the spend-control process removed on 1 April 2026. The row wording reflects the current state; re-check when GDS reissues them.
3. The reading of s. 56(2) "licensing model" is an inference from the statutory text and needs a lawyer's view.

## Verification

Adversarial verification, task `newjv-UK`, 28 December 2026. Sources were fetched for this verification task on 27 December 2026 (GOV.UK content API, official PDFs; legislation.gov.uk returned HTTP 202 with empty bodies, so its pages were read through web.archive.org captures) and the texts were checked on 28 December 2026. Status of each item:

| Id | Opened | Verdict | Note |
|---|---|---|---|
| UK-TCOP | yes | confirmed, corrected | Landing page (updated 29.10.2026), points 3, 4, 5, 8, 11 read via GOV.UK content API; quotes and update dates match. Corrected: point 5 says a non-cloud decision 'should' (not 'must') be documented in the business case. |
| UK-DAP | yes | confirmed | Published 1.4.2026 (GOV.UK API). Quotes of s. 2, 5.1, 6.1, 7.1/7.9, 8.3, 8.4, 8.7, 8.8, 12 match; the licensing-approach example is in glossary 11.9 (NCR). No 'open source' or 'reuse' test in the text (0 hits), as stated. |
| UK-GOVS005 | yes | confirmed | HTML read via GOV.UK API; publication page updated 1.10.2026, PDF GovS005_Digital_v2.2_2026. Quotes of ss. 1, 4.3, 4.4 (GovS 008 and GovS 010 'shall be complied with'), 5, 6.1, 6.2 match. |
| UK-OSP | yes | confirmed | GOV.UK API: page first published 20.10.2016, updated 5.4.2018. Principles 2 and 4, framework duty, equivalence (reg. 42 para. 11 PCR 2015), Directive Art. 42 reference, exemption with economic appraisal before the Open Standards Board: all in the text. |
| UK-SS12 | yes | confirmed | Updated 30.5.2022. Quotes match; the exception examples on the page are secret keys and credentials and unannounced sensitive policy (fraud-protection code is in the linked Service Manual page 'making source code open and reusable', also read). |
| UK-CLOUD-FIRST | yes | confirmed | First published 3.2.2017, updated 19.6.2023. All quotes match. |
| UK-LOCKIN | yes | confirmed | First published 17.12.2019, updated 3.9.2026. Quotes match. |
| UK-DDAT-PLAYBOOK | yes | confirmed | First published 28.3.2022, updated 20.6.2023. Comply-or-explain mandate, 11 key policies, market assessment, DMA (incl. 'risk of vendor lock-in'), Should Cost Model, migration costs, 'open-source by default' with OSI licence, TCoP assured 'through the Cabinet Office spend control process': all in the text. |
| UK-PA2023-16-17 | yes (archive) | confirmed | legislation.gov.uk returned HTTP 202 with empty body; read via web.archive.org 2026 capture of the same URL. Ss. 16(1)-(5), 17(1), 17(3), 18 match; commencement 24.2.2025 by S.I. 2024/716 as amended by S.I. 2024/959 confirmed in the annotations. |
| UK-PA2023-56 | yes (archive) | confirmed | legislation.gov.uk returned HTTP 202 with empty body; read via web.archive.org 2026 capture of the same URL. S. 56(1)-(8) quoted correctly; 'no associated Explanatory Notes' shown; in force 24.2.2025. |
| UK-PA2023-GUIDANCE | yes | confirmed | Define-phase collection updated 13.7.2026. PME guidance paras 8, 10, 12, 19, 22, 35 and Technical Specifications guidance paras 13, 14, 27 match; the only examples for para. 14 are a vehicle component and a paint colour, no software example. |
| UK-NPPS | yes | confirmed, completed | Publication page (first published 12.2.2025, updated 4.3.2025): 'must have regard' and s. 13(10) exceptions match. Verification also read the PDF full text: no software, open-source or open-standards priority, only a pointer to the DDaT Playbook; provision and open question updated. |
| UK-PCR2015 | yes (archive) | confirmed | legislation.gov.uk returned HTTP 202 with empty body; read via web.archive.org 2026 capture of the same URL. Regs. 40 and 42 show 'no longer has effect' and the revocation annotation (s. 127(2), Sch. 11 para. 5; S.I. 2024/716 with regs. 5, 6) exactly as cited. Savings regs. not opened (already an open question). |
| UK-NAO-2025 | yes | confirmed, minor fix | PDF read (pdftotext): HC 543, 16.1.2025; GBP 14bn, paras 1.13, 14, 15, 3.21, recommendation 23(b) match; 0 hits for 'open source'. Added HC number and completed the para. 14 quote. |
| UK-SCT-PCSR2015 | yes (archive) | confirmed | legislation.gov.uk returned HTTP 202 with empty body; read via web.archive.org 2026 capture of the same URL. Reg. 41(1)-(3) quoted correctly; no repeal annotation. |
| UK-SCT-DSSS | yes | confirmed | servicemanual.gov.scot page read: '12 criteria ... should work towards'; criteria 8, 9 (title: shared digital practices, processes, components, standards, patterns and platforms) and 10 quoted correctly; no 'mandatory' wording on the page. |
| UK-WLS-DSS | yes | confirmed, completed | Overview quotes match. Verification also read the category page .../use-right-technology: point 10 asks to 'Use cloud-based, open source technologies', avoid hard-to-change contracts and include the standards when buying; provision and open question updated. |
| UK-LOCAL-DECLARATION | yes | confirmed | localdigital.gov.uk page read: co-published with 45 organisations on 4.7.2018; all three quotes match. |
| UK-GDS-BLOG-2026 | yes | confirmed | Post dated 27.5.2026 on technology.blog.gov.uk; all quotes match ('buy, borrow, build', no formal or standardised process, 'far less often considered'). |
| UK1 | yes | confirmed | See UK-TCOP (landing page, updated 29.10.2026). |
| UK2 | yes | confirmed | See UK-TCOP point 3. |
| UK3 | yes | confirmed | See UK-TCOP point 8. |
| UK4 | yes | confirmed | See UK-TCOP point 11. |
| UK5 | yes | confirmed, corrected | See UK-TCOP point 5 ('should document', not 'must'). |
| UK6 | yes | confirmed | See UK-TCOP point 4. |
| UK7 | yes | confirmed | See UK-DAP. |
| UK8 | yes | confirmed | Collection updated 8.9.2026: 'Most Cabinet Office spend controls ceased as a requirement from 1 April 2026'; the advertising, marketing and communications control remains. |
| UK9 | yes | confirmed | See UK-GOVS005. |
| UK10 | yes | confirmed | See UK-OSP. |
| UK11 | yes | confirmed | See UK-SS12. |
| UK12 | yes | confirmed | See UK-CLOUD-FIRST. |
| UK13 | yes | confirmed | See UK-LOCKIN. |
| UK14 | yes | confirmed | See UK-DDAT-PLAYBOOK. |
| UK15 | yes (archive) | confirmed | See UK-PA2023-16-17 (title says ss. 15-18; chapter 1 read). |
| UK16 | yes (archive) | confirmed | See UK-PA2023-56. |
| UK17 | yes | confirmed | See UK-PA2023-GUIDANCE. |
| UK18 | yes | confirmed | See UK-PA2023-GUIDANCE (Technical Specifications guidance). |
| UK19 | yes | confirmed | See UK-NPPS. |
| UK20 | yes (archive) | confirmed | See UK-PCR2015 (reg. 40 revoked 24.2.2025). |
| UK21 | yes (archive) | confirmed | See UK-PCR2015 (reg. 42 revoked 24.2.2025). |
| UK22 | yes | confirmed | See UK-NAO-2025. |
| UK23 | yes (archive) | confirmed | See UK-SCT-PCSR2015. |
| UK24 | yes | confirmed | See UK-SCT-DSSS. |
| UK25 | yes | confirmed | See UK-WLS-DSS. |
| UK26 | yes | confirmed | See UK-LOCAL-DECLARATION. |
| UK27 | yes | confirmed | See UK-GDS-BLOG-2026. |


### Corrected claims (written into UK.json)

1. **UK-TCOP, point 5.** The draft said a decision against public cloud "must be documented in the business case". The page says "you should document your decision within your business case", and for the wider public sector the public-cloud default "is not mandatory". Corrected to "should".
2. **UK-NPPS.** The draft read only the publication page. In verification the full PDF (13 February 2025, in effect 24 February 2025) was read. It says nothing about software, open source or open standards; its only digital content is a pointer to the Commercial Playbooks, including the DDaT Playbook. The provision now says this, and the open question is narrowed to the Wales Procurement Policy Statement.
3. **UK-WLS-DSS.** The draft read only the overview page. Verification read the category page `.../digital-service-standard-wales/use-right-technology`. Point 10 says to "Use cloud-based, open source technologies and reduce reliance on inflexible and expensive systems", to avoid contracts that make it hard to change technology later, and to include the standards when buying. This is guidance ("should aim to meet"), not a binding priority. The provision and the open question are updated.
4. **UK-NAO-2025.** Added the report number to the citation (HC 543, 16 January 2025) and completed the para. 14 quote ("... for major business change").
5. **analysis.practice_and_evidence.**
   - The draft said the NAO report "indicates" that open source bought in from outside is not evaluated systematically. The report never mentions open source (0 hits), so only the GDS blog supports this point. Corrected.
   - "There is no national catalogue of reusable public-sector software" is now worded as a research gap ("none identified in this pass").
   - "Government services publish code openly" is an empirical claim that no source read supports. It now refers only to what the policies say.

### Checks with no change needed

- **Categories A, C, D** are consistent with the legend in `i18n/en.json`:
  - A (software-specific evaluation / reuse): TCoP points 3, 8 and 11.
  - C (ICT governance / approval): Digital Assurance Playbook, GovS 005, HM Treasury approval above the delegated limits.
  - D (open source, standards, interoperability): Open Standards Principles, Service Standard point 12.
  - Reviewer point: B (general procurement analysis) could be argued from the DDaT Playbook's market assessment and delivery model assessment. They are specific to DDaT, though, and are already covered by A. Preliminary market engagement under the Procurement Act 2023 is optional. B was not added.
- **Every sentence of `analysis`** was traced to an instrument or source read: Digital Assurance Playbook ss. 5.1, 7, 7.9 (CDIO accountable for the pipeline), "more divergent" processes; Cloud First on SECRET and TOP SECRET; Service Manual on fraud-protection code; the Procurement (Wales) Regulations 2024 amendment to s. 17 (PME guidance para. 9). The statements that rules are absent are already worded as research gaps, apart from the fixes above.
- **Not verified independently:** how the Procurement Act 2023 applies in Scotland (s. 2 not read; the analysis already says so); the savings in S.I. 2024/716 regs. 5-6; the House of Commons Library briefing (not relied on). All three remain in `open_questions`.
- **Confidence** stays "medium": the primary text was read for every instrument, but several practical-force questions after April 2026 remain open.
- **Method note:** legislation.gov.uk answered HTTP 202 with empty bodies to curl. All five legislation URLs were read through web.archive.org captures of the same URLs, and the author's own live copy of S.S.I. 2015/446 reg. 41 (27 December 2026) agrees.
