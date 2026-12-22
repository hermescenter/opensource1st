# Review layer

What this project checked after importing the knowledge base (#21). The imported data in `audit/import/` is never edited; these files sit next to it, are merged by `audit/build.py` under `os1st` and are checked by `audit/check.py`.

| File | Content |
|---|---|
| `resolutions.jsonl` | Conflicts with the legal analysis and how each was resolved (LU, IT, UK, FR) |
| `case_reviews.jsonl` | 79 cases read on the primary source: verdict, locator, period, sample, comparison criterion, typed amounts, action, administration's response, follow-up, corrections to the notes |
| `source_checks.jsonl` | 391 registered URLs: access, route, current address, actual title, date, issuer, relevance |
| `gap_findings.jsonl` | 72 findings against the gaps of the 32 jurisdictions (closed, narrowed, still open), with evidence |
| `new_case_candidates.jsonl` | 17 precedents found after the import, not part of the imported dataset |
| `reports/` | The four regional run reports |

## How it was done

Four agent runs on 2026-12-22 (Claude Opus 5.5 subagents, one per region: west, north, south, east), read-only, at least 5 seconds between requests to the same host, no logins, no CAPTCHA solving, no forms, no personal names. Sites blocking the datacenter address were retried once through a residential line. Belgian Court of Audit PDFs behind a CAPTCHA were read from Wayback Machine copies of the official files; the locator says so. Amounts are typed as the source presents them (gross spend, estimated cost, prospective ceiling, realised saving, other) and never added up across types.

**Not yet reviewed by a person.** Every record says so in `reviewed_by`.

## Results

- Cases: 44 confirmed, 24 partially confirmed, 11 not accessible (Lithuania and Romania behind Cloudflare, four Malta reports, two Italian rulings known only from the press, the Cyprus e-Justice letter), **none contradicted**. Many partial confirmations correct details of the notes (body, date, page, what the amount is).
- Open source in the primary texts: explicit comparison in 8 cases, adoption only in 7, not mentioned in 55. No audit text found anywhere compares the costs of US big-tech products with open-source alternatives on concrete cases.
- Sources: 301 reachable, 14 moved (current address recorded), 38 behind a CAPTCHA, 19 blocked, 9 not found, 9 timed out, 1 login.
- Gaps: 19 closed, 35 narrowed, 18 still open; 17 new precedents.

## Findings that matter most for pre-purchase evaluation

- Spain, Tribunal de Cuentas 664 (2005): the move back to Windows XP/Office 2003 after the Linux project was decided without any cost comparison; savings only conditional. Report 1502 (2022): councils bought platforms without first checking the national reuse directory (art. 157 Ley 40/2015).
- Iceland, Ríkisendurskoðun (2023): Microsoft agreement without needs analysis or a documented check on tendering; expected licence saving not realised.
- Switzerland, EFK-23740: option study for Microsoft 365 too narrow (no on-premises option).
- Germany, Bundesrechnungshof (2025): political directives do not exempt an authority from the § 7 BHO economic study showing all options.
- Poland, NIK (2025): PLN 15.6m system bought without needs, market or economic analysis; cheaper alternatives in the authority's own comparison; two criminal notifications.
- Czech Republic, NKÚ 24/26 (2025): supplier owns the source code; yearly support rose from CZK 1.16m to 15.35m, attributed to lock-in.
- Cyprus, Audit Office ΤΥΠ/01/2020: initial contracts ≈34 % of lifetime cost, ≈78 % of follow-on contracts to the incumbent.
- France, Cour des comptes (2026): ≈ EUR 100m office tools in 2025, EUR 30–65m a year as a prospective ceiling, not a saving; regional chamber on the Drôme département (2024): move from free software to Microsoft online decided without an opportunity analysis.
- Netherlands, Algemene Rekenkamer (2011): the savings figures were the organisations' own business cases, not checked by the Court — the imported notes overstated them.
