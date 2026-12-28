# Review layer

What this project checked after importing the knowledge base (#21). The imported data in `audit/import/` is never edited; these files sit next to it, are merged by `audit/build.py` under `os1st` and are checked by `audit/check.py`.

| File | Content |
|---|---|
| `resolutions.jsonl` | Conflicts with the legal analysis and how each was resolved (LU, IT, UK, FR) |
| `case_reviews.jsonl` | 79 cases read on the primary source: verdict, locator, period, sample, comparison criterion, typed amounts, action, administration's response, follow-up, corrections to the notes |
| `source_checks.jsonl` | 391 registered URLs: access, route, current address, actual title, date, issuer, relevance |
| `gap_findings.jsonl` | 72 findings against the gaps of the 32 jurisdictions (closed, narrowed, still open), with evidence |
| `new_case_candidates.jsonl` | 32 precedents found after the import, accepted into the observatory on 2026-12-24; not part of the imported dataset |
| `pending_case_candidates.jsonl` | 162 findings from 15 German regional audit offices (2026-12-27), each checked against the report by a second agent (2026-12-28, field `verification`); **not accepted**, shown as awaiting the maintainer's decision and not counted among the precedents (#24) |
| `regional_bodies.jsonl` | The 15 German regional audit offices those findings come from: website, reports page, mandate, citizen channel |
| `reports/` | The regional run reports: round 1 (`west.md` …) and round 2 (`west-round2.md` …) |

## How it was done

Four agent runs on 2026-12-22 (Claude Opus 5.5 subagents, one per region: west, north, south, east), read-only, at least 5 seconds between requests to the same host, no logins, no CAPTCHA solving, no forms, no personal names. Sites blocking the datacenter address were retried once through a residential line. Belgian Court of Audit PDFs behind a CAPTCHA were read from Wayback Machine copies of the official files; the locator says so. Amounts are typed as the source presents them (gross spend, estimated cost, prospective ceiling, realised saving, other) and never added up across types.

Round 2 on 2026-12-24: the coordinator reopened the blocked Malta, Lithuania and Romania reports through a residential browser (a real Chrome on a home line; Cloudflare checks that passed on their own were waited for, none was clicked or solved) and the Internet Archive; four regional agents then worked through every gap still open or narrowed and every source not read in round 1, with the same rules. Each updated record keeps the round-1 version in `history`.

**Not yet reviewed by a person.** Every record says so in `reviewed_by`.

## Results

After round 2 (2026-12-24):

- Cases: 52 confirmed, 24 partially confirmed, 3 not accessible, **none contradicted**. The three left are the two Italian rulings known only from the press (no public full text; the Corte dei conti database needs credentials, not used) and the Cyprus e-Justice letter (not in the 550 Audit Office publications; press only). Round 1: 44 / 24 / 11.
- Open source in the primary texts: explicit comparison in 8 cases, adoption only in 9, not mentioned in 61. No audit text found compares the costs of US big-tech products with open-source alternatives on concrete cases; the closest are government value-for-money reviews in Slovakia (not an audit institution) and the Drôme and Toulouse regional-chamber reports in France.
- Sources: 343 reachable, 16 moved (current address recorded), 13 not found, 7 behind a CAPTCHA, 6 blocked, 6 timed out. Round 1: 301 reachable.
- Gaps: 28 closed, 38 narrowed, 6 still open (round 1: 19 / 35 / 18). New precedents: 32 (17 + 15), accepted by the project maintainer on 2026-12-24 on the strength of the agent verification (field `accepted`); they are shown as added precedents, not part of the imported dataset.

## Findings that matter most for pre-purchase evaluation

Added in round 2:

- Lithuania, NAO VAE-8 (2025): EUR 100m spent 2015-2024 on IT consolidation with no measure of savings. VAE-4 (2025): EUR 2.3m of Microsoft 365 A3 licences, 35 % of schools not using them.
- Latvia, State Audit Office cloud audit (2025): only 26 % of institutions did a full cost-benefit analysis before choosing a cloud service; exit clauses missing in contracts.
- Netherlands, Algemene Rekenkamer "Het Rijk in de cloud" (2025): central government almost wholly dependent on Microsoft 365; consider realistic EU alternatives with an exit strategy.
- Belgium, Cour des comptes i-Police (2026): off-the-shelf versus custom software weighed, vendor price risk; EUR 21.6m of EUR 30.8m paid licences without further use.
- France, Cour des comptes (2025) on information-system sovereignty: Gendarmerie move to a free operating system (savings of about EUR 50m estimated, not measured); CRC Occitanie (2023) on the Toulouse planning agency.
- Germany, Landesrechnungshof Schleswig-Holstein (2026): EUR 3.1m of open-source grants where comparable software already existed.
- Portugal, Tribunal de Contas Acórdãos 4/2015 and 15/2015: direct award of licence maintenance to the licence owner is illegal without real competition.
- Spain, Cámara de Cuentas de Andalucía (2026): in 9 of 14 assignments to the in-house ICT company no comparative study backed the efficiency claim.
- Malta, NAO: a 2020 recommendation produced a needs analysis for ICT purchases above EUR 10,000 (Planning Authority, 2026 follow-up).

Round 1:


- Spain, Tribunal de Cuentas 664 (2005): the move back to Windows XP/Office 2003 after the Linux project was decided without any cost comparison; savings only conditional. Report 1502 (2022): councils bought platforms without first checking the national reuse directory (art. 157 Ley 40/2015).
- Iceland, Ríkisendurskoðun (2023): Microsoft agreement without needs analysis or a documented check on tendering; expected licence saving not realised.
- Switzerland, EFK-23740: option study for Microsoft 365 too narrow (no on-premises option).
- Germany, Bundesrechnungshof (2025): political directives do not exempt an authority from the § 7 BHO economic study showing all options.
- Poland, NIK (2025): PLN 15.6m system bought without needs, market or economic analysis; cheaper alternatives in the authority's own comparison; two criminal notifications.
- Czech Republic, NKÚ 24/26 (2025): supplier owns the source code; yearly support rose from CZK 1.16m to 15.35m, attributed to lock-in.
- Cyprus, Audit Office ΤΥΠ/01/2020: initial contracts ≈34 % of lifetime cost, ≈78 % of follow-on contracts to the incumbent.
- France, Cour des comptes (2026): ≈ EUR 100m office tools in 2025, EUR 30–65m a year as a prospective ceiling, not a saving; regional chamber on the Drôme département (2024): move from free software to Microsoft online decided without an opportunity analysis.
- Netherlands, Algemene Rekenkamer (2011): the savings figures were the organisations' own business cases, not checked by the Court — the imported notes overstated them.

## Maintainer decisions (2026-12-24)

- The 32 new precedents are accepted into the observatory. Each record keeps `reviewed_by` (the agent run) and adds `accepted`; they were not individually re-read by a person.
- OCR readings re-checked against the page images: Romanian CNAS/PIAS report, printed p. 26 (RON 1.1 billion 2000-2024; 920,296,003 design and construction; 191,922,278 maintenance and licences, of which 50,538,229 Oracle licence maintenance) and NIK P/26/001, part 49 (PDF p. 6, Windows Server 2025 Datacenter licence after a cybersecurity incident; PDF p. 9, Microsoft subscriptions PLN 572 thousand). Both match.
- AgID Determinazione n. 260/2020 (Bolzano schools, FUSS to Windows, Art. 68 CAD) is added to the Italian legal analysis (`countries/IT.json`, instrument `IT-AGID-DCD-260-2020`, source IT7) as an administrative enforcement case; AgID is not an audit institution.

## German regional audit offices (2026-12-27/28, #24)

One research agent per Landesrechnungshof read the published annual and special reports for findings on IT projects, licences, in-house IT providers and reuse; a second agent then re-read every record against the report (118 confirmed, 44 corrected, none rejected). Thüringen is missing. 151 of the 162 texts do not mention open source, 6 compare it explicitly and 5 report its adoption. The records stay pending until the maintainer decides; the working files and the per-body reports are in `research/staging/2026-12-27/audit/`.
