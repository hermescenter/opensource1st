# Hessischer Rechnungshof (DE, Hessen) – audit-observatory research, 2026-12-27

Task `audit-DE-landesrechnungshof-hessen`, issue #23 (follow-up of #21). Agent run, not reviewed by a person.

## The body and how its publications can be searched

- **Hessischer Rechnungshof**, Darmstadt: independent supreme Land authority auditing the budget and financial management of the Land Hessen, its enterprises and institutions (central IT service provider HZD, universities, university hospital) and the public broadcaster. Its President also heads the **Überörtliche Prüfung kommunaler Körperschaften** (supra-local audit of municipalities), which publishes the yearly *Kommunalbericht*. Already in `audit/data/institutions.jsonl` as `inst-32fa8462ec8c` with the old address `rechnungshof-hessen.de`; the current site is <https://rechnungshof.hessen.de/>.
- Publications: <https://rechnungshof.hessen.de/veroeffentlichungen> – Bemerkungen (annual report; since the 2024 edition titled "Hessen360"), Kommunalberichte, Rundfunkberichte, Schuldenberichte.
- **Site search**: <https://rechnungshof.hessen.de/suche/seite?search_api_fulltext=KEYWORD&search_form_action=site_search>. It indexes web pages and press releases only, **not the PDF reports**: "Open Source" 2 hits (both a working-group page on audit innovation), "Lizenzen" 0, "Software" 8 (press releases, imprint), "HZD" 8 (imprint, easy-language pages), "Wirtschaftlichkeitsuntersuchung" 3 (unrelated pages), "Cloud" 1. The search is therefore useless for this purpose; the reports have to be downloaded and searched as text.
- **Only the last five Bemerkungen (2021–2025) and Kommunalberichte 2021–2026 are on the site**; the page says earlier years are available "on request". The older ones are Landtag printed papers and are openly retrievable from the Landtag document server:
  - Bemerkungen: `https://starweb.hessen.de/cache/haushalt/haushaltsrechnung/rechnungshofbemerkungen_haushaltsrechnung<YEAR>.pdf` (worked for 2011, 2012, 2013, 2014, 2016) and `https://starweb.hessen.de/cache/DRS/<WP>/<n>/<number>.pdf` (2018 = 20/1136, 2019 = 20/3822, 2020 = 20/7796); 2015 and 2017 are still on the audit office's own server under `/files/2022-01/` although not linked from the page.
  - Kommunalberichte: `https://starweb.hessen.de/cache/haushalt/<NN>-bericht-upkk.pdf` (NN = running number of the report; 34 = Kommunalbericht 2020, 33 = 2019, 31 = 2018; 24–31 and 33 retrieved, 32 returns 404).
- Citizen channel: <https://rechnungshof.hessen.de/service/anregungen-und-pruefungshinweise> ("Anregungen und Prüfungshinweise": suggestions and audit hints from citizens, companies, organisations, via the contact form; no individual feedback on results, §§ 96 ff. LHO).

## What was read (all with pdftotext, full text, no OCR needed)

| Series | Editions read | Result |
|---|---|---|
| Bemerkungen (annual report) | 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (all 14 in the window; 2011 also fetched, outside the window) | 11 candidates |
| Kommunalbericht (Zusammenfassende Berichte) | reports no. 24–31, 33 and 34 from the Landtag server (2013–2020; no. 32 not retrievable) and 2021–2026 from the body's site | 1 candidate (2020) |
| Rundfunkberichte | 2018, 2019, 2021, 2022, 2023, 2024, 2025, 2026 | nothing relevant |
| Leitsätze für die Zentralen Dienstleister des Landes (2023) | read | organisational guidance, nothing on software choice |

Keywords searched in every text (case-insensitive): `Open Source`, `Open-Source`, `quelloffen`, `Freie Software`, `Linux`, `Lizenz`, `Software`, `HZD` / `Hessische Zentrale für Datenverarbeitung`, `ekom21`, `Cloud`, `Herstellerabhängig`, `Abhängigkeit von`, `Lock-in`, `digitale Souveränität`, `Wirtschaftlichkeitsuntersuchung`, `IT-Dienstleister`, `Fachverfahren`, `IT-Projekt`, `IT-Verfahren`, `Inhouse` / `In-House`, `Rechenzentr`. The tables of contents of the Bemerkungen 2020–2025 were also read title by title; for 2012–2019 the contributions were located through the keyword hits per page. Two web searches were used only to locate the older Landtag URLs.

## What was found (12 candidates, primary text read for each)

1. **2026 – Bemerkungen 2025, Nr. 18, university hospital**: external IT suppliers from EUR 4.2m (2020) to over EUR 17m (2025), more than 120 suppliers a year, supplier dependence, make-or-buy strategy and exit strategies demanded; SAP consolidation plan from EUR 12.8m to EUR 19.2m.
2. **2026 – Bemerkungen 2024, Nr. 15, own warning app**: own development although the federal app is available and used by the other 15 Länder; decision on insufficient cost information (NPV from -347,100 to -4,430,854 EUR within a year); evaluation including reuse of the federal system recommended.
3. **2023 – Bemerkungen 2022, Nr. 8, land-register database**: 20 years of joint development by 14 Länder, software judged not further developable; alternatives including leaving the consortium to be examined; migration personnel costs (about EUR 70m) never calculated.
4. **2022 – Bemerkungen 2021, Nr. 11, electronic inheritance-certificate procedure**: IT project without analysis of the starting position and without economic assessment.
5. **2022 – Bemerkungen 2020, Nr. 5, medical-aid application**: economic assessment fixed one technology in advance without alternatives; "the Land makes itself dependent on the developer in the long term"; list of what an assessment must contain.
6. **2022 – Bemerkungen 2020, Nr. 4, ticket system**: second ticket system bought (EUR 431,000 a year) on a utility analysis of the one favoured product, no NPV calculation; shared use of the central IT provider's system recommended.
7. **2020 – Kommunalbericht 2020, 219th audit, municipal in-house IT provider**: direct awards under the in-house privilege not legally secure before 2016 (15–18 % non-member turnover) and not for non-members; price structure to be reviewed; data centre 60 % Linux / 40 % Windows with the remark that Linux carries no licence costs and similar support costs. **The only text of this body in which open-source software appears at all**; it is an observation, not a comparison (`adoption_only`).
8. **2019 – Bemerkungen 2018, Nr. 14, university (Kassel)**: no licence management; spending on unused licences cannot be excluded.
9. **2018 – Bemerkungen 2017, Nr. 19, university (Marburg)**: same finding; under- and over-licensing likely.
10. **2017 – Bemerkungen 2016, Nr. 18.2.3, police fleet software**: software reused free of charge from another Land's police, welcomed, but without any written agreement.
11. **2016 – Bemerkungen 2015, Nr. 21, central IT provider**: EUR 15m framework tender without needs analysis or economic assessment; EUR 220,000 of service contracts awarded to the producer alone on a "unique position" the provider itself had solicited.
12. **2014 – Bemerkungen 2013, Nr. 6, document management system**: 4,312 users against 24,230 planned workplaces according to licence records; EUR 17.22m reported to parliament against more than EUR 38m booked.

`year` in the records is the year the report was delivered to the Landtag (printed on the cover page), not the budget year in the title.

## What was not found

- **No explicit comparison of open-source and proprietary software** in any of the 14 Bemerkungen, the Kommunalberichte or the Rundfunkberichte read. `Open Source`, `quelloffen`, `Freie Software` return zero hits in all Bemerkungen 2011–2025; `Linux` appears only in the Kommunalbericht 2020 (candidate 7).
- No audit of an open-source adoption or of a return to proprietary software.
- Nothing on cloud strategy or digital sovereignty ("Cloud" occurs a handful of times, incidentally; "digitale Souveränität", "Lock-in" and "Herstellerabhängigkeit" return zero hits in all texts read).
- No audit of Land-wide licence contracts or of licence costs of the central administration as such; licences appear only for the two universities and the document management system.
- No dedicated audit of the Land's central IT provider as an in-house supplier (direct awards, pricing). The Bemerkungen 2013 (Nr. 20) report that an audit of the central network was broken off because the provider's files were insufficient.

## Seen and deliberately not recorded as candidates

- Bemerkungen 2017, Nr. 6 (standard PC workplace project, extra costs of at least EUR 1.7m): project governance, not software choice.
- Bemerkungen 2015, Nr. 6 (multiple personnel numbers in the standard HR software): the producer declines a change to standard software; a dependency symptom, but the Court draws no procurement conclusion.
- Bemerkungen 2021, Nr. 5 (Online Access Act implementation): schedule and governance only.
- Bemerkungen 2023, Nr. 9 (bailiffs' self-run IT): security, recommendation to use the Land standard PC.
- Bemerkungen 2024, Nr. 26 (forest-road funding software of the development bank) and Nr. 35 (inheritance-tax IT of the federal-Länder tax consortium): faulty or missing software, no pre-purchase assessment finding. Nr. 14 (disaster control): uniform staff software not procured for lack of funds.
- Kommunalbericht 2017 (IT security II) and 2025 (IT security III): software inventory and licence overview as a security control only; Kommunalbericht 2022 (digitalisation of counties) and 2026: descriptive mentions of software.

## What could not be read and why

- Zusammenfassender Bericht no. 32 of the supra-local audit (between the 2018 and 2019 Kommunalberichte; its subject was not established): `https://starweb.hessen.de/cache/haushalt/32-bericht-upkk.pdf` returns 404; no other address tried. Open.
- The individual final reports of the supra-local audits (e.g. the full final report of the 219th audit) are not published; only the summary in the Kommunalbericht is.
- No scanned PDFs were met; nothing needs OCR. No CAPTCHA, login or block on either host.
- Kommunalbericht 2026 (50 MB) was deleted after text extraction, as required.

## Open item of #23 (regional audit bodies)

For Hessen the item can be **closed as documented**: the complete series of annual reports 2012–2025 and the municipal reports were read. The body has usable precedents on missing or defective economic assessments before buying or building software (2, 4, 5, 6, 11), supplier dependence (1, 5, 11), reuse between administrations (2, 3, 10), in-house direct awards (7) and unused licences (8, 9, 12), but **no text that compares open-source and proprietary options**. What stays open is only the unretrieved report no. 32 of the supra-local audit and the fact that reports before the last five years are not offered on the body's own site (they must be taken from the Landtag server; a link check should use those addresses).

## Notes for the importer

- Amounts are as printed, with PDF page and printed page; none were added up.
- Candidates 5 and 6 come from the same PDF (different `#page=`), so their ids differ.
- Candidate 7's `body` is the supra-local audit unit (headed by the President of the Hessischer Rechnungshof), which is a distinct publisher within the same institution.
- `institutions.jsonl` lists the outdated website `https://www.rechnungshof-hessen.de/`; current: `https://rechnungshof.hessen.de/` (see `body.json`).


## Verification

Verifier run 2026-12-28 (task auditv-DE-landesrechnungshof-hessen). One line per record.

- cand-0c61bb1a343f | confirmed | Bemerkungen 2025 (Hessen360), Beitrag 18 – Universitätsklinikum Frankf | Read bemerkungen_2025 pdftotext pp.166-171: all amounts, 120 suppliers, S/4HANA, tender, recommendations match; no open-source mention (grep). URL download from body site (earlier download reused).
- cand-ac974c5766dd | confirmed | Bemerkungen 2024 (Hessen360), Beitrag 15 – Eine "hessenWARN-App" – wir | Read hessen360 pp.140-145: NINA exclusion, 107k+50k, 1.23m, 110-175k, three NPVs, ministry reply match; no open-source/Linux mention (grep).
- cand-7bb880ba5c5f | confirmed | Bemerkungen 2022, Beitrag 8 – Datenbankgrundbuch – ohne Zukunft? (Land | Read bemerkungen_2022 pp.88-91: 14 Laender, 2001, roll-out 2015, contract terminated early 2022, expert opinion, 3.7m/2.8m/70m/65 posts all match; no OSS mention. Note: text says contract 'beiderseitig gekuendigt' (terminated by both sides); summary says terminated - acceptable.
- cand-6b419a599851 | confirmed | Bemerkungen 2021, Beitrag 11 – Elektronisches Erbscheinverfahren – von | Read bemerkungen_2021 pp.109-114: Feb 2018 project, 3 phases, Sept 2019 -> end 2022, 92 % not using form, no Wirtschaftlichkeitsuntersuchung, no amounts, no OSS mention: all match.
- cand-2a7cf19dfa31 | confirmed | Bemerkungen 2020, Beitrag 5 – BEIREFA – Modernisierung des Beihilfeabr | Read drs20/7796 pp.110-113 and statement p.114: ministry of interior saw no failings; technology fixed without alternatives, 'macht sich das Land langfristig von dem Entwickler abhaengig', list of EWU contents incl. waiver of exploitation rights, all match; no OSS mention (grep). No project cost printed.
- cand-2b0fb3798f81 | confirmed | Bemerkungen 2020, Beitrag 4 – IT-Sicherheit – Optimierungspotenziale n | Read drs20/7796 pp.104-108: 431,000/yr, 270,000 one-off, 4 years, utility analysis only, BSI argument, ministry would apply NPV in future and kept own system (shared use not accepted): all match; no OSS mention.
- cand-12b627e6bd4d | confirmed | Kommunalbericht 2020 (Vierunddreißigster Zusammenfassender Bericht), T | Read Kommunalbericht 2020 (upkk_34) pp.201-228: 90m->137m, 15-18 %, 9.33/9.05 %, 60/40 Linux/Windows, footnote 386 (no licence cost, similar support), 2008 Windows plan all match. adoption_only kept: only an observation on OS mix, no comparison or recommendation. Source URL on starweb returns HTTP 200.
- cand-e88715bf7025 | confirmed | Bemerkungen 2018, Beitrag 14 – Informationssicherheit an der Universit | Read Bemerkungen 2018 (Drucksache 20/1136, issued 29.11.2019) pp.176-181: 14.2.3 wording, 1,000 of 6,300 workstations, audit of all Hessian universities, university accepted; no amounts, no OSS mention (grep).
- cand-56692f3ccd0c | confirmed | Bemerkungen 2017, Beitrag 19 – IT-Organisation der Philipps-Universitä | Read Bemerkungen 2017 (Drucksache 19/6694) pp.199-201: 19.2.3 wording (under- and over-licensing likely), IT statute overdue 17 years, no IT overall strategy match; no amounts; no OSS mention (grep).
- cand-b0340e95298b | confirmed | Bemerkungen 2016, Beitrag 18 – Polizeiliches Fuhrparkmanagement verbes | Read Bemerkungen 2016 (Drucksache 19/5036) PDF p.249-251: AdCo from Hamburg police free of charge since Oct 2007, no written contract, 7,500 double entries/yr, ~11,000 EUR (footnote 10,816) match; no OSS mention.
- cand-e361b4f0b59a | confirmed | Bemerkungen 2015, Beitrag 21 – Vergabeverfahren für Mobilfunkleistunge | Read Bemerkungen 2015 (Drucksache 19/3328) PDF pp.255-260: 15m / 26,000 users, no EWU, 1,000 devices, 'Alleinstellungsmerkmal', 55k+55k+110k = ~220k net prepaid, incomplete files all match; no OSS mention.
- cand-eadcbb372abf | confirmed | Bemerkungen 2013, Beitrag 6 – Einführung des Dokumentenmanagementsyste | Read Bemerkungen 2013 (Drucksache 19/370) PDF pp.173-179: 50,000 -> 23,600 workplaces, 4,312 of 24,230 (18 %), 17.22m + 0.75m, >38m booked incl. operating costs, ~7,700 accounts, no project plan after 2 years: all match. Licence-based usage counting noted. No OSS mention.

All 12 URLs (pages and PDFs) and the 4 body.json URLs resolve (HTTP 200/206, checked 2026-12-28). No duplicates against audit/data/audit_cases.jsonl or audit/review/new_case_candidates.jsonl (no Hessen URL or title there). No personal names found. Result: 12 confirmed, 0 corrected, 0 rejected.
