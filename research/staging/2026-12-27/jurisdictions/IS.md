# Iceland (IS): first legal analysis, staging report

Task newj-IS, 27 December 2026 (issue #24). Status: agent-draft. Confidence: medium. Data file: `research/staging/2026-12-27/jurisdictions/IS.json`.

## Proposed matrix row (for human review; no row exists yet)

| Field | Proposed text |
|---|---|
| name | Iceland |
| cats | D, C |
| force | Government policy and central guidance; funding condition |
| req | 2008 government policy: free software gets the same opportunity as proprietary software in purchasing, with total cost of ownership and a reuse plan for publicly funded software; not enforced. Central purchasing handbook and legacy-renewal criteria add reuse check, technical assessment before purchase and lock-in analysis (funding condition above ISK 100m). |
| evidence | Technical assessment; buy/adapt/build analysis for funded renewals; exit plan (guidance) |

## Bottom line

- No statute requires a comparative software assessment, a reuse check or open-source priority.
- The 2008 policy on free and open-source software (cabinet policy, state institutions and publicly funded companies) is still formally valid according to the Minister of Finance's 2019 written answer to Parliament: indefinite scope, never repealed, never updated, no harmonised contract rules, no evaluation.
- Working layer today: the Fjársýslan (central purchasing body) software handbook; the Ministry of Finance / Digital Iceland technical criteria for renewing older state systems, with a funding gate (independent buy/adapt/build and lock-in analysis before implementation funding, core systems above ISK 100 million); the 2022 cloud policy (data ownership and portability at contract end).
- Procurement law: Act No. 120/2016 gives effect to Directive 2014/24/EU under the EEA Agreement. Art. 45 = optional preliminary market survey (Directive Art. 40), Art. 46 = prior involvement (Art. 41), Art. 49 = technical specifications (Art. 42), including the option to require transfer of intellectual property rights. Art. 24: comparison among as many undertakings as possible below national thresholds.
- Case law: Complaints Board cases 8/2021 and 6/2023 (health IT): further development of an existing proprietary core system accepted as exempt under Art. 39(1)(b); separable developments had to be tendered.
- Unitary state: no regional level. Municipal and city rules not read (see below).

## Sources opened (27 December 2026)

| Id | Source | How read |
|---|---|---|
| IS1 | Frjáls og opinn hugbúnaður - Stefna stjórnvalda (Dec 2007 / March 2008), stjornarradid.is PDF | direct, pdftotext |
| IS2 | Alþingi 150th session, document 239 (ministerial answer, 2019), https://www.althingi.is/altext/150/s/0239.html | Internet Archive capture of the official page (14 Oct 2019); althingi.is gave 403 |
| IS3 | Lög um opinber innkaup nr. 120/2016, Lagasafn 158a, https://www.althingi.is/lagas/nuna/2016120.html | Internet Archive capture of the official page (20 Nov 2026); althingi.is gave 403 |
| IS4 | Reglugerð nr. 895/2024 um fyrirkomulag innkaupa ríkisins (consolidated), island.is/reglugerdir | direct |
| IS5 | Hugbúnaðarrammi Fjársýslunnar, handbook chapters 1, 2, 3, 4, 4.1, 5, island.is/handbaekur | direct |
| IS6 | Tæknileg viðmið og meginreglur um endurnýjun eldri upplýsingakerfa ríkisins, island.is | direct |
| IS7 | Endurnýjun eldri upplýsingakerfa; Umsóknarleiðir; Gögn sem þurfa að fylgja umsóknum, island.is | direct |
| IS8 | Stefna um notkun skýjalausna (June 2022), stjornarradid.is PDF | direct, pdftotext |
| IS9 | Aðgerðaáætlun fyrir innleiðingu frjáls og opins hugbúnaðar (March 2011), stjornarradid.is PDF | direct, pdftotext |
| IS10 | Kærunefnd útboðsmála, mál nr. 6/2023 (21 Nov 2023), stjornarradid.is | direct |
| IS11 | Digital Iceland technical direction, docs.devland.is | automated page summary only; paraphrased |
| IS12 | Opinn hugbúnaður - Stefna stjórnvalda, draft 1.0 (Feb 2007), stjornarradid.is PDF | direct, pdftotext |
| IS13 | Stjórnarráðið, Upplýsingatæknimál ríkisins: Stefnumótun og samstarf | direct |

## Could not be read (recorded in open_questions)

- althingi.is directly: HTTP 403 bot challenge for curl and the fetch tool. The Act and the 2019 answer were read from Internet Archive captures of the same official pages; a human should re-read on the live site.
- Policy on digital public services (2021) and the newer policy on public services: island.is/s/stafraent-island/stafraen-stefna redirects to a stjornarradid.is page that returns only a script shell to curl; fetch tool got 403.
- Complaints Board ruling of 22 February 2022 in case 8/2021 (full text) and the related court outcome: not located; known only through the 2023 ruling.
- Ríkisendurskoðun, 2009 guidance booklet on free and open-source software: original address returns 404; site search gave nothing usable. No audit report on software purchasing found.
- City of Reykjavík digital policy 2026-2030 and 2023 council item on open-source software: fundur.reykjavik.is 403, no archive capture; reykjavik.is/stafraen-stefna 404. Search-result lead only, not recorded as an instrument.
- Regulations 360/2022 and 286/2024 (thresholds) and 906/2026 (amending 895/2024); Act 123/2015 on public finances; state procurement policy (innkaupastefna ríkisins): not read.
- EEA Joint Committee decision incorporating Directive 2014/24/EU: not opened (the Act's own header is the source for the EEA link).
- Government web handbook section 1.3 'Mat á valkostum' cited in the 2019 answer: 404.

## Notes for the reviewer

- Categories D and C are a judgement call: D for the 2008 policy and the open-standards / open-source guidance; C for the state IT renewal criteria and funding gate. B (general procurement analysis) would also be defensible for Arts. 24 and 45 of Act 120/2016.
- Legal basis and date of the renewal criteria are not stated on the page; "funding condition" is the safest description of their force.
- Product and company names appearing in the handbook and in the rulings were left out on purpose (neutrality rule).

## Verification

Task newjv-IS, 28 December 2026 (adversarial verifier, issue #24). Status: complete; every item has a verdict. All 13 URLs were requested live on 28 December 2026 (200, except althingi.is: 403 bot challenge); the two althingi.is texts were re-read from the Internet Archive captures cited, both confirmed available (200). Byte sizes of the live stjornarradid.is and island.is documents matched the drafter's same-day downloads, so those copies were re-read for the article-level checks; docs.devland.is was read directly.

| Id | Opened | Verdict | Note |
|---|---|---|---|
| IS-OSS-POLICY-2008 (IS1) | yes (live PDF, 200, same 35,574 bytes as the drafter's copy) | confirmed | Title, Dec 2007 date, five points, explanatory notes (TCO, fastbinding, reuse plan), scope 'allra ríkisstofnana og félaga sem rekin eru fyrir opinbert fé' and the reference to Acts 94/2001 and 65/1993 all match. March 2008 approval confirmed by the 2019 answer ('samþykktu í mars 2008'). |
| IS-ALTHINGI-239-150 (IS2) | live URL 403 (bot challenge, 28/12); Internet Archive capture of the official page read | confirmed | Quotes 'ótímabundið gildissvið ... hvorki verið felld úr gildi né uppfærð', no formal evaluation, unit could not intervene, no harmonised contract rules (state or Ríkiskaup), no standard tender requirements on code, no standard contract terms (Nordic terms looked at), clause 6.8 code ownership, 12% (2015) and ~80% figures, GitHub delivery for island.is all match. |
| IS-ACTION-PLAN-2011 (IS9) | yes (live PDF, 200, same 141,147 bytes) | confirmed | Title, March 2011 (colophon says February 2011), working-group origin, section 1.3 actions A.3.2/3/5/7/8 (OSOR mention), tilmæli B.2.1 and B.2.2 wording match. Correctly labelled as proposals. |
| IS-PPA-120-2016 (IS3) | live URL 403 (bot challenge, 28/12); Internet Archive capture 20261120215212 of the official page (edition 158a) read | confirmed | Header (20 Oct 2016, in force 29 Oct 2016, EEA Annex XVI directives, amending Acts 142/2018, 37/2019, 55/2019, 64/2024), Arts. 3, 23 (ISK 49m works; para. 3 excludes municipalities from lower thresholds), 24, 39(1)(b), 45, 46, 49 ('eða jafngildur', IP transfer sentence, no make/source), 50, 80, 99, 102, 103, 106 (20 days) match. No occurrence of 'hugbúnað' in the Act. |
| IS-REG-895-2024 (IS4) | yes (live, 200) | corrected (minor) | Arts. 1-5 match (A1/A2 scope, Fjársýslan as central purchasing body, disputes to ministry, four tendering licences, in force 1 Aug 2024, repeals 755/2019, legal basis Art. 99). Date fixed: signed 28 June 2024, published 24 July 2024 (page metadata), not 'issued 24 July'. Amendment 906/2026 of 22 Aug 2026 confirmed in page history. |
| IS-HUGBUNADARRAMMI (IS5) | yes (live, 200; chapter pages from the drafter's same-day copy re-read) | confirmed; one analysis sentence corrected | Leiðarvísir purpose, 'Er hægt að breyta ferlum innanhúss og sleppa því kaupum?', lock-in tests, exit plan ('útgöngu áætlun (exit strategy)'), 1.6 check of shared-service providers / other bodies / market and market survey via the central purchasing body (named by its old name Ríkiskaup), cost comparison with TCO, 'Krafa um opinn hugbúnað', FOSS requirement for custom builds with MIT / CC BY 4.0, GitHub code repository per Digital Iceland, code-ownership vs right-of-use routes all found. Handbook cites Arts. 46 and 49-50 of the Act but not Art. 45: interplay sentence corrected. |
| IS-VIDMID-ENDURNYJUN (IS6) | yes (live, 200, same size as drafter's copy) | confirmed | Introduction (Minister's coordinating role; reuse and security before new solutions), points 1, 2, 3, 5 ('Endurhanna skal viðskiptaferla...', 'Forðast skal lokaðar lausnir...'), 8, 12 (architecture board; technical assessment before development or purchase) match verbatim. No mention of open-source software (only open standards). No legal basis or date on the page. |
| IS-ENDURNYJUN-FUNDING (IS7) | yes (live overview page 200; Umsóknarleiðir and Gögn pages from same-day copy) | corrected (minor) | H1-H5, funding only at H2/H3, H2 buy/adapt/build, comparable solution or shared service, birgjalæsing, replaceability, H3 core system + over ISK 100m, no funding if implementation started / maintenance / analysis not fitting criteria: all confirmed. Corrected: the H3 source-code-control sentence is advice ('Mikilvægt er'), not a 'must'; added the 35% contribution cap; noted that the ISK 100m threshold applies to H3, not to H2. |
| IS-CLOUD-POLICY-2022 (IS8) | yes (live PDF, 200, same 1,491,923 bytes) | confirmed (attribution caveat) | Cover 'júní 2022', title, route 3 ('Almenna skýjaþjónustu skal nota nema annað sé sérstaklega rökstutt'), route 4 (data transfer and ownership at contract end), emphases 4-6 verbatim. The PDF text names no ministry; attribution to the Ministry of Finance rests on the FJR file name and its place on stjornarradid.is (noted in the JSON). |
| IS-SI-TECH-DIRECTION (IS11) | yes (live, 200; read directly, not through a summary) | corrected | Content confirmed and now quoted ('whenever possible', permissive licences, vendors release all rights, MIT / CC BY 4.0, single repository, open-source tools to avoid lock-in). Removed the unsupported claim that this is 'in practice a contractual requirement in Digital Iceland's framework tenders' (not on the page); binding_force sentence and open question adjusted. |
| IS-KNU-6-2023 (IS10) | yes (live, 200) | corrected | Ruling date is 17 November 2023 (signature line and headnote); 21 Nov 2023 is the web publication date: title and citation fixed. Claims on case 8/2021 confirmed (dismissal on licence agreements, rejection on the core system, order to tender three separable developments). Added: fine imposed in 8/2021; the 'extensive, complex, unique' source-code assessment is the complainant's summary of 8/2021; 6/2023 operative part (dismissal for pre-22 Feb 2022 purchases, no fine, ISK 750,000 costs, later purchases should have been advertised); court case number E-3742/2022. |
| IS12 (2007 draft policy) | yes (live PDF, 200, same 38,372 bytes) | confirmed | Title 'Opinn hugbúnaður - Stefna stjórnvalda', 'Drög 1,0', Forsætisráðuneytið, February 2007. Listed as a source only; no claim in analysis relies on it. |
| IS13 (Stjórnarráðið IT policy page) | yes (live, 200) | confirmed | Page (Fjármála- og efnahagsráðuneytið) states that the 2021 policy on digital public services was issued and that the Association of Local Authorities is a party to it on behalf of municipalities; Digital Iceland set up in 2018. Supports the regional_and_local_level sentence. |
| Categories / analysis | n/a | confirmed with corrections | Every analysis sentence traced to an instrument. D (2008 policy, open standards, FOSS for custom builds) and C (technical assessment before development or purchase, H2/H3 funding gate) fit the en.json definitions; A is arguable only through soft law (handbook reuse check, 2008 reuse plan) and B through Arts. 24 and 45, left to the reviewer. Absences are worded as research gaps. Confidence stays medium (Act 120/2016 and the 2019 answer read only through Internet Archive captures). |

### Corrected claims

1. **IS-KNU-6-2023**: ruling dated 17 November 2023 (21 November is the web publication date). The 'extensive, complex, unique' source-code finding is attributed to the complainant's summary of case 8/2021. Added the fine imposed in 8/2021, the 6/2023 operative part (dismissal for purchases before 22 Feb 2022, no fine, ISK 750,000 costs, later purchases should have been advertised but could not be declared ineffective) and district court case E-3742/2022.
2. **IS-SI-TECH-DIRECTION**: read directly and now quoted. Removed the unsupported statement that the rules are 'in practice a contractual requirement in Digital Iceland's own framework tenders'. In binding_force, 'binds its suppliers by contract' became 'vendors agree to release their rights; the contractual instrument was not read'. Open question updated.
3. **IS-ENDURNYJUN-FUNDING**: the H3 sentence on State control of data, documentation and source code is advice ('Mikilvægt er'), not a 'must'. Added the 35% cap on the ministry's contribution. The ISK 100m threshold applies to H3 implementation funding, not to H2.
4. **IS-REG-895-2024**: signed 28 June 2024 and published 24 July 2024, not 'issued 24 July 2024'.
5. **interplay_with_procurement_law**: the handbook cites Arts. 46 and 49-50 of Act 120/2016 but not Art. 45. It only recommends a market survey.
6. **IS-CLOUD-POLICY-2022**: the PDF names no issuing ministry. The attribution rests on the FJR file name and on where the file is published; this is now noted.
7. **IS-ACTION-PLAN-2011**: 'implementation stalled after 2012' became 'activity reported only for 2011-2012'.

Nothing was moved to open_questions: no claim was unverifiable beyond those the draft already listed. Confidence stays **medium**.

