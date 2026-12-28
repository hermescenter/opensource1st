# Bremen Rechnungshof - findings

(Original agent findings missing; created by verifier 2026-12-28.)

## Verification

- cand-9ad7da363df9 (2026): corrected - Doc and Tz. 367-401 exist, amounts (7m, 50k, 120k, 180k) match; no OSS mention. Corrected closing sentence: the undertaking agreed only on the assessment, it disputed the procurement findings (Tz. 392).
- cand-b13921074681 (2025): confirmed - D21S0507 Tz. 146-188 checked against text (Tz. 165-169, 175-186); no OSS mention; no amounts. Summary omits BSI-Grundschutz findings but says nothing untrue.
- cand-34984debe083 (2025): confirmed - D21L1127 Tz. 590-601 (PDF p.149ff) checked: BEIREFA, Hamburg/SH 2019, Bremen end 2021, July 2022, Feb 2024, Tz. 594, 599, 600 all match; no OSS mention; no amounts.
- cand-7c07b1b1c5ef (2023): confirmed - D20L1804 Tz. 414-444 checked: 113/51 cooperations, 3.5m and 2.6m (Tz. 415), counts 39/5/14/16/15/21/32/31/13, 2-25 months, 25/20/5, 19, one third, one office, checklist all match; no OSS mention. Last interpretive sentence (shared development/reuse) is the verifier-neutral framing, not a text claim.
- cand-6429c064fe1d (2022): corrected - jb2022.pdf (235 pp, Tz. 260 ff. at PDF p.205ff) checked; amounts 900k/90k/630k/17k/65k/128k match. Corrected 'the office agreed': it contradicted the court's findings and agreed only to a strategy and to cancel test/training systems. No OSS mention. 403/archive note not re-tested.
- cand-09c943b6b061 (2019): corrected - jb2019.pdf Tz. 373-418 (PDF p.111ff) checked; 1.7m, 17 FTE, 15 procedures, 11k/20k (ministry), 39k vs 10k threshold, Nov 2016, rejection by provider all match. Corrected wording: restricted tender lacked a Teilnahmewettbewerb, not 'prior competition'. No OSS mention.
- cand-f8450b216f81 (2017): corrected - D19L0974 Tz. 430-468 (PDF p.128ff) checked; 8m, 8.6m, 6.1m, 890k, 87,100/56,300 h, 2.2m, 1.5m, 40k all match. Corrected: 890k time-sheet wording (nachweise not matching, not absent) and added ministry's Tz. 468 reply that the 1.5m was offset. No OSS mention.
- cand-eb21827719be (2016): corrected - jb2016L.pdf Tz. 335-363 (PDF p.101ff) checked; >1m, 400k, April 2014, 9 EUR/workplace, 5.88%, 30k, no written contract (Tz. 357) match. Corrected 'telecom provider' (text only says Brekom GmbH). No OSS mention.
- cand-819eede7a601 (2015): confirmed - D18L1825 Tz. 418-429 (PDF p.123ff) checked: 2009 EA, end 2012/2013, Oct 2012 calc 860k vs 230k, 630k avoidable, >6,000 workstations, Dataport-EA with HH/SH from 2014, Tz. 423/427 all match; no OSS mention.
- cand-37131e726acb (2013): corrected - jb2013L.pdf (PDF p.51ff) checked: 105->226 (>40%), 150/12/52 products, 4 of 10 applications, 11.5 -> 5 FTE planned / 2 saved, 25 h/yr all match; no OSS mention. Corrected: summary said no euro amounts but Tz. 149 states EUR 1.7m expected 2012 savings not realised (added as amount); chapter runs Tz. 135-154, not 135-148 (title fixed).
- cand-f9414dde7074 (2012): corrected - jb2012L.pdf Tz. 428 ff. (PDF p.153ff) checked: 6,989/1,048 workplaces, +3.9m vs -22.7m, 23m, >=16m negative, 2.7m, 10m, 10m all match; no OSS mention. Corrected: the December 2011 contract covers only the pilot areas (Migration Phase I).

### Notes on checks

- body.json: rechnungshof.bremen.de returns HTTP 403 to this datacentre address (same for all three URLs), so body URLs are unverifiable from here; the PDFs under rechnungshof.bremen.de were read from earlier web.archive.org downloads (CDX list confirms the five file paths exist as application/pdf). Bürgerschaft Drucksache URLs resolve (302 then PDF).
- No personal names found in any record; no duplicate of audit/data/audit_cases.jsonl or audit/review/new_case_candidates.jsonl (no Bremen entries there).
- All 11 records: oss_comparison_in_text 'none' is right (no mention of open source in any chapter).
- Not re-tested: the 'HTTP 403 / Internet Archive snapshot' sentences appended to five summaries (snapshot timestamps taken from the earlier agent's CDX list).
