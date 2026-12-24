# Round 2 verification: region east (HU BG SK CZ HR PL SI RO), 2026-12-24

Agent: Claude Opus 5.5 subagent. Read-only, at least 5 s between requests to the same host, no CAPTCHA solving, no logins, no forms submitted (only site keyword searches). Not yet reviewed by a person.

## Totals
- Gaps (14): 1 closed, 12 narrowed, 1 still open.
- Sources (12): 9 ok (all through the residential browser), 3 not_found (two old curteadeconturi.ro /uploads/ paths, one with a new address found; the NIK URL with an encoded comma, which has a working unencoded address).
- New case candidates: 4 (RO 1, SI 1, SK 2). The two SK items are ex-ante assessments by the Ministry of Finance's Value for Money Unit, an executive body and not an audit institution; their `body` field says so.

## Per gap
- **HU virtualisation/Microsoft (narrowed):** ÁSZ 25052 (2025, the original audit behind case 26040) covers VMware virtualisation licences at Szerencsejáték Zrt.: the estimate (net HUF 145.06 million) came from the manufacturer's quotation and its market research was not documented. There is no OSS or alternative comparison. A full-text search of 13 other ÁSZ IT-procurement reports from 2024-2026 found no OSS mention. The asz.hu site search returned no results.
- **HU whistleblowing (closed):** the current page (updated 2026-04-22) and the information note (22 Apr 2026) list the channels: in person, post, phone, e-mail, e-gateway, online form and the ajbh.hu protected system.
- **BG ICT/art. 58a (narrowed):** the ISUN follow-up (Decision 371, 15 Oct 2025) finds 2 recommendations implemented, 2 partially, 11 in progress, 8 not implemented and 1 not applicable. The recommendation on analysing "new system vs upgrade" was not implemented. No BNAO text on art. 58a was found.
- **SK cadastre (narrowed, no progress):** the full protocol of KA 018/2019 was still not found.
- **SK single big-tech licences (narrowed):** two Value for Money Unit assessments were read through Wayback because mfsr.sk timed out on both routes:
  - Interior, Sep 2024, EUR 43.6 million: the open-source office option was excluded before the economic analysis.
  - MIRRI central DNS, Jul 2024, ceiling EUR 149 million: the earlier OSS recommendations "remain relevant", LibreOffice was analysed in 2019-2020, and an OSS pilot was recommended.
  - The 2021 assessments on finance.gov.sk have no Wayback capture.
  - Nothing was found on how §15 is applied.
- **CZ OSS replacement (still open):** no NKÚ text found.
- **CZ territorial (narrowed):** not reached in this round.
- **HR (narrowed):** the 2019 SAO payroll-IS performance audit uses "source code acquired" as an audit criterion. It contains no product or OSS comparison.
- **PL Microsoft/OSS (narrowed):** the round-1 lead is now identified as NIK P/26/001, part 49, UZP (14 Apr 2026). It covers Microsoft subscriptions (PLN 572 thousand in 2025, found purposeful and economical) and a Windows Server 2025 Datacenter licence bought after an incident. There is no OSS mention.
- **PL RIO/ministries (narrowed):** all 16 NIK delegations were verified on the BIP page. P/22/082 is the same software-management audit. RIO was not searched in depth (one web search, no hit).
- **SI office/cloud (narrowed):** the state-cloud audit is now verified in the Court's 2021 Annual Report, section 7.13.4. Its findings include Microsoft licences bought through a non-compliant procedure, 26% of server blades unused and no net savings estimate. The full report PDF was not located.
- **SI team B5 (narrowed):** 133 staff at end-2021, with 6 audit departments and 90 audit staff. There is no IT-unit breakdown.
- **RO (narrowed):** 42 county chambers (organigram and Activity Report 2023), an IT-systems audit service, an IT audit methodology (2023), and 2 IT-auditor posts advertised. There is a national performance audit of the CNAS health IT platform (Oct 2025): over RON 1.1 billion spent, expired Oracle/HP support licences, and dependence on the provider. The keyword search found no other ICT performance audit.
- **BG territorial (narrowed):** not reached in this round.

## Access notes
- The residential tunnel was up throughout.
- curteadeconturi.ro, asz.hu and bip.nik.gov.pl all opened in the residential browser. The challenges passed automatically and nothing was clicked.
- mfsr.sk timed out on both routes, so Wayback captures of the official URLs were used. The capture URLs are in the locators.
- The Romanian CNAS report is a scanned PDF and was read by OCR (Tesseract, ita+eng). Figures should be re-checked by a person against the PDF, printed p.26.
- The NIK P/26/001 text layer is broken. The two relevant pages were OCRed.
- Downloads are kept in dl/. Personal names that appear in the sources (directors, authors, auditors) were not copied.

## Not reached
- CZ kraj/municipal auditors.
- BG territorial offices and anticorruption channel.
- RIO BIP sites.
- The rs-rs.si full report PDF for the state cloud.
- The finance.gov.sk 2021 Value for Money Unit assessments.
