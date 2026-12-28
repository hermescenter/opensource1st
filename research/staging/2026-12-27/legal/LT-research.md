# Lithuania (LT) — legal research, 27 December 2026

Task `legal-LT` (L-LT-national, L-LT-subnational, roadmap items 6-8, issue #24). Agent: Claude (Fable 5.2), unreviewed by a person. File changed: `countries/LT.json`. Nothing else was touched; no pipeline, build or link check was run (only the `check()` function of `scripts/check_countries.py` on LT.json, which returned no errors).

## Bottom line

- The matrix row on Art. 27 of the Procurement Law is **confirmed word for word at the official source** (e-seimas.lrs.lt). The 5 December reading had relied on a commercial database.
- The main new finding is a **software-specific statute that the file had listed as "not read"**: the State Information Resources Management Law (VIIVĮ, new wording from 1 January 2024). It contains a duty to assess open-source options, a ban on duplicating existing systems and shared IT solutions, and a statutory source-code / change-of-supplier clause.
- Government Resolution No 349 (2024) adds a centrally agreed need application before any state information system is set up, and a feasibility study with alternatives from EUR 1 million.
- Confidence raised from **low to medium**. It is not high: the VPT guidance was read only in a 2023 Internet Archive capture, the ministerial methodology and all audit and case-law sources were unreachable, and one commencement date rests on a secondary source.
- **A matrix change is proposed** (addition, not contradiction). A human decides.

## What changed in `countries/LT.json` and why

| Field | Change | Reason |
|---|---|---|
| `last_verified` | 2026-12-05 → 2026-12-27 | Primary texts read today |
| `summary` | Rewritten | Two binding layers now read at the official source |
| `existing_entry_check` | `confirmed` → `corrected`, with `proposed_text` | Row accurate but omits the software regime; see below |
| `LT-VPI-27` | URL moved from infolex.lt to e-seimas.lrs.lt; citation and provision rewritten | Official consolidated text read; Art. 27 compared across three editions |
| `LT-VIIV` | Rewritten from "not read" to a full reading; URL moved from the 2011 English translation to the Lithuanian consolidated record; `in_force_from` corrected | The old entry gave 2011-12-15 (adoption date). The law entered into force 2012-01-01 and was re-enacted in a new wording from 2024-01-01 |
| `LT-NUT-349` | **New** | Government Resolution No 349, implementing procedure |
| `LT-VPI-TECH` | **New** | Procurement Law Arts. 4(3), 37, 56, 71, 82 |
| `LT-VPT-GUIDE` | Rewritten | Content now read (archive capture), not inferred from a blog |
| `LT-SDSA-METH` | Kept as secondary, text updated | Legal hook identified; primary text still not found |
| `LT-LSA-ESAV-2010` | **New**, `level: city` | Only municipal-level text found; recommendatory, 2010 |
| `analysis.*` | All eight fields rewritten | Evidence changed in every field |
| `open_questions` | 5 → 9, each with what was tried | Three of the five old items closed in whole or in their main part, one narrowed, one still open |
| `confidence` | low → medium | See above |
| `sources` | `[]` → `["LT1","LT2"]` | These data.json ids are the row's sources; LT1 is flagged unread |
| `new_sources` | LT6-LT14 added; LT5 re-consulted | LT3 and LT4 (secondary) were not reopened and keep their 5 December date |

`categories` was not changed. `i18n` was not edited.

### Old open questions

1. *Open the official VPĮ and confirm Art. 27(1)(1)* — **closed** for the wording. The commencement date of Law No XIV-545 stays open (see below).
2. *Read the VPT help articles* — **narrowed**: LT2 read in a 2023 archive capture; LT1 and the related answers not readable.
3. *Legal basis of the SDSA methodology and the Government resolution on state information systems* — **closed** for the resolution (No 349); **open** for the methodology text.
4. *Read Law No XI-1807 and the 2023-2026 revisions; IVPK successor* — **closed** for the law; **open** for the designation of the authorised institution.
5. *State Audit Office reports and CVP IS statistics* — **open**, with URLs and errors recorded.

## Sources opened today

| URL | Result | What was confirmed |
|---|---|---|
| https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.30614/asr (text: `/rs/actualedition/TAIS.30614/NeYChhIXni/`) | 200 | VPĮ consolidated edition 2026-11-01 to 2026-12-31. Art. 27 in full, with amendment notes (XIII-2158, XIV-545, XIII-3258, XIV-954). Arts. 4(3), 37, 56, 71, 82 |
| https://e-seimas.lrs.lt/portal/legalActEditions/lt/TAD/TAIS.30614 | 200 | Editions list. Future editions from 2027-01-01 (Law XV-1131, 07.07.2026) and 2027-07-01 (Law XV-1315, 03.12.2026). Both texts fetched; **Art. 27 is byte-identical in all three** |
| https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.415499/asr (text: `/rs/actualedition/TAIS.415499/cEBYPfaXTw/`) | 200 | VIIVĮ consolidated from 2026-01-01; new wording from 2024-01-01 (XIV-2436); amended by XIV-2908 and XV-565. Arts. 1, 2, 5, 10-13, 18-24, 36-41, 44-45, 47 read |
| https://e-seimas.lrs.lt/rs/legalact/TAD/TAIS.432270/ | 200 | This is the English translation of the **original 2011** text, not the current law. Kept only as a historical source (LT11) |
| https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/bc9f5b01137b11ef8e4be9fad87afa59/asr (text: `/rs/actualedition/bc9f5b01137b11ef8e4be9fad87afa59/nqihWOzcbJ/`) | 200 | Resolution No 349, in force 2024-05-17, new wording by No 907 from 2024-11-01, consolidated 2025-08-01 to 2029-12-31. Operative part and the information-systems annex read in full |
| https://e-seimas.lrs.lt/rs/actualedition/efd79902833911eaa51db668f0092944/kZXJFEICwT/ | 200 | Ministerial order No 4-241 (catalogue of centrally provided IT services), new wording 2025-02-21. Preamble only |
| https://web.archive.org/web/20230926192837/https://klausk.vpt.lt/hc/lt/articles/4426834638226 | 200 | Archive capture of the official VPT answer on counting the 12 months (first published 17.02.2022, updated 11.09.2023) |
| https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/OSOR%20Lithuania%20factsheet_0.pdf | 200 | Secondary. Wording on the 2024 methodology re-read; no title, number or link to the primary text |
| https://www.lsa.lt/failai/itprojektas/IT_GS_e.Strategija.pdf | 200 | Association of Local Authorities, 2010 e-municipality strategy outline, chapter 11 |
| https://github.com/vilnius | 200 | Organisation page titled "Vilnius city municipality", linking to vilnius.lt. Contents not reviewed |
| https://cvpp.eviesiejipirkimai.lt/ | 200 | Portal reachable; results are rendered client-side, nothing usable read |

Other e-seimas records opened while searching and found irrelevant: orders No 4-70 (2025), No 4-610 (2023), No 4-609 (2024), Auditor General order VE-61 (2024), Resolution No 400 (2019), one Government cover letter of May 2024.

## Key provisions found (for the reviewer)

**VIIVĮ Art. 5(2)(7), atvirumo principas:** „subjektai turi įvertinti atvirų formatų ir standartų, atvirojo kodo programinės įrangos panaudojimo galimybes, juos taikyti ir naudoti, kurdami ir plėtodami informacines sistemas, IT platformas ar pasirinkdami IT priemones“.

**VIIVĮ Art. 5(2)(4), nedubliavimo principas:** subjects „negali pakartotinai kurti kitų subjektų jau sukurtų informacinių sistemų, jų komponentų ar IT platformų“.

**VIIVĮ Art. 36(4):** „Subjektams draudžiama ... pakartotinai kurti ir naudoti naujas IT priemones ar bendrojo naudojimo IT sprendinius, kurie yra analogiški jau sukurtiems ... ar įsigyti pačias IT paslaugas, jeigu jos jau yra sukurtos ir pateiktos bendram naudojimui.“ Art. 37(4) is parallel.

**VIIVĮ Art. 21(3)-(5):** transfer by contract of the economic rights in commissioned software, including use and change of the source code, and no restriction on handing maintenance or development to another supplier.

**Resolution No 349, annex, points 5-9 and 22-23:** need application agreed with the ministry and the authorised institution; feasibility study with „informacinės sistemos kūrimo alternatyvos“ from EUR 1 million; technical requirements ready „prieš pradedant viešojo pirkimo ... procedūras“ and agreed with the authorised institution.

**What the texts do not say:** no priority for open source (only a duty to assess and use the possibilities), no prescribed form for that assessment, no duty to publish it, no specific sanction. The "open source is prioritised" statement comes only from OSOR.

## What could not be read

| Source | What was tried | Result |
|---|---|---|
| e-tar.lt (official register) | curl with browser User-Agent | 403, bot challenge. Not needed for the statutes, since e-seimas carries the same consolidated texts |
| e-seimas.lrs.lt search form | One POST of the public search form | "Unauthorized Request Blocked". Not retried. Documents can be fetched only when the identifier is known |
| klausk.vpt.lt (live) | curl, WebFetch | Connection refused / 403 |
| klausk.vpt.lt article 360016426779 (data.json LT1) | Internet Archive | 404, no capture |
| Other VPT answers ("panašus pirkimas", exceptions, DPS) | Internet Archive | 503 "temporarily offline" on four attempts spread over the session |
| vssa.lrv.lt, eimin.lrv.lt, vpt.lrv.lt, lrv.lt/media | curl, WebFetch | 403; Internet Archive 503 |
| Minister-approved "Metodika" and the VSSA 2024 lifecycle methodology | Four web searches by title | Not found |
| Order No T-29 (2014 lifecycle methodology) | e-seimas by identifier; e-tar via Internet Archive | Not on e-seimas; 503 |
| valstybeskontrole.lt (report VAE-8, 13.06.2025; press item 18378) | curl, WebFetch, Internet Archive | 403 / 403 / 503 |
| lat.lt (Supreme Court) | curl on three document URLs returned by search | 403 |
| vilnius.lt | curl | 403 |
| VPT 2025 activity report on lrv.lt | WebFetch | 403 |
| api.github.com | curl | 403 (rate limit); the HTML page was used instead |

All of these are recorded in `open_questions` with URLs. Most need a browser session, as the audit observatory used for valstybeskontrole.lt and vpt.lrv.lt.

## Points to treat with care

- **Commencement of the mandatory consultation (2022-01-01).** The official consolidated text names the amending law (XIV-545, 30.09.2021, TAR 2021-21632) but not its commencement. The date comes from a commercial database and is consistent with the VPT guidance of February 2022. Recorded as such in the instrument and in `open_questions`.
- **Authorised institution.** The statute says "ministro įgaliota institucija". VSSA is the likely holder (Resolution No 349 gives it the centralisation tasks; OSOR names it), but the designating act was not opened. The file says "presumed".
- **Naming mismatch.** VIIVĮ Art. 10(8), as amended from 2026-01-01, refers to a "valstybės informacinių išteklių valdymo ir tvarkymo tvarkos aprašas", while the consolidated Resolution No 349 still carries the annex under its earlier title. A replacement resolution may exist or be pending; none was found.
- **VPT guidance** is cited from a capture dated 2023-09-26. Later edits are not covered.
- **Audit and case law.** Nothing was read. The VAE-8 report and the audit-side material in `audit/data/jurisdictions/LT.json` are mentioned as leads only; nothing was copied from the audit file.
- **Sub-national.** Lithuania is unitary. The finding is "no municipal rule identified after a limited search", with vilnius.lt unreachable. The LSA document is an association recommendation from 2010, entered with `level: city` because the schema offers only `region` or `city`; its provision text says so.

## Proposed matrix change (for `research/REVIEW-QUEUE.md`; a human decides)

Current `matrix.countries.LT.req`:

> Art. 27: mandatory consultation for an advertised non-low-value purchase when the last comparable advertised non-low-value purchase in previous 12 months received no or only one suitable response.

Proposed (`existing_entry_check.proposed_text`, 53 words):

> Procurement Law Art. 27: market consultation mandatory for an advertised non-low-value purchase when the last comparable one in 12 months drew no or one suitable response. State Information Resources Law Arts. 5, 36: bodies must assess open-source options, may not duplicate existing shared IT solutions; new systems need a centrally agreed need application.

Questions for the reviewer:

1. Is the Art. 5(2)(7) duty ("turi įvertinti ... taikyti ir naudoti") strong enough to be stated in the row as an obligation, given that it is framed as a principle without procedure or sanction?
2. Should `force` ("Mandatory when triggered") and `evidence` ("Published consultation / results") be split or qualified? They describe the Art. 27 limb only; no publication duty was found for the software assessment.
3. `categories` are B, C, D in the country file but only B in `data.json`. Not changed here; the new findings (open-source assessment, reuse ban, central coordination) may bear on that choice.
