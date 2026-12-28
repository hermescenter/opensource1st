# Italy (IT) — legal research, 27 December 2026

Task `legal-IT` (L-IT-national, roadmap items 6-8, issue #17 corrections). Session issue #24.
Model: Claude (Fable 5.2), agent run. No conflict of interest. Sub-national rules were not researched (other tasks).

Files changed: `countries/IT.json`, `analyses/cad-476/index.html` (minimal corrections), this report.
Nothing was committed. `i18n`, `data.json` and `categories` were not touched.

## Result in short

- The matrix row for Italy is **confirmed**. No change to the row is proposed.
- The country file said there was no ex-ante check by a central body. That was wrong in part: Art. 14-bis(2)(f) CAD provides a mandatory, non-binding AgID opinion. Corrected.
- The adoption act of the AgID guidelines is now confirmed: Determinazione n. 115/2019 of 9 May 2019, Gazzetta Ufficiale n. 119 of 23 May 2019.
- Art. 69 is now verified on Normattiva (it was read only on docs.italia).
- A.G. 476 is recorded as a pending instrument, with the state of the parliamentary procedure on 27 December 2026: no opinion given yet.
- Instruments: 5 before, 23 now (18 added). New sources: IT8 to IT41.
- Confidence stays **medium**: the case-law search could not use the official court databases, and the Consiglio di Stato opinion on the binding force of guidelines was not read.

## Issue #17, item by item

| Item | Verified on | Outcome |
|---|---|---|
| Art. 14-bis(2)(f) CAD: mandatory, non-binding AgID opinion, central administrations, above EUR 1M (negotiated) / EUR 2M (open or restricted), on technical-economic adequacy | Normattiva, Art. 14-bis, text in force since 17 July 2020; AgID Circolare n. 2/2022 | Confirmed. Added as `IT-CAD-14BIS`; summary and `oversight_and_enforcement` rewritten. The opinion does not cover the Art. 68 comparison, but Annex A point 3.2 of the circular asks the administration to say how solutions were chosen, "for example through the comparative assessment under Art. 68 CAD", and whether reuse solutions were checked. |
| AgID guidelines adopted by Determinazione n. 115 of 9 May 2019 | AgID transparency portal (record of the act), AgID page on the guidelines, Gazzetta Ufficiale notice 19A03233, A.G. 476 explanatory report | Confirmed. The portal notes that the number printed on the act as 115/2018 is a clerical error. |
| Dossier `analyses/cad-476`: said the opinion is already binding with a EUR 2M threshold | Normattiva and the A.G. 476 text, Art. 1(17)(c) | Corrected in the dossier (see below). In force: non-binding, EUR 1M / 2M. Draft: binding, EUR 10M / 20M. |
| A.G. 476 would require publication of the assessment on an AgID model and update the D.Lgs. 50/2016 reference; opinions due 11 January 2027 | A.G. 476 text, Art. 6(1); Art. 226(5) D.Lgs. 36/2023 on Normattiva; Camera record | Confirmed and recorded in `IT-AG476` and `IT-CCP-226`. |
| Binding force of the guidelines under Art. 71 CAD | Normattiva, Arts. 71, 68(1-ter), 18-bis(1); A.G. 476 report | Partly resolved. Art. 71 makes guidelines the vehicle for the Code's technical rules, effective on publication; Art. 18-bis(1) puts compliance with them under AgID supervision. The current statute does not say "binding" in terms. The Government's report says the Consiglio di Stato (opinion n. 2122 of 10 October 2017) qualified them as binding technical regulation; that opinion was not read. A.G. 476 would add an explicit Art. 71(1-quater). The instrument is now marked `binding` with this reasoning written out; a human reviewer should confirm that choice. |

## Corrections to `analyses/cad-476/index.html`

Six text replacements, no structural change:

1. Matrix row "Art. 14-bis, c. 2, lett. f": now says the opinion is today mandatory and non-binding above EUR 1M / 2M and would become mandatory and binding above EUR 10M / 20M.
2. Same row, effect column: adds that the opinion would be stronger above the new thresholds.
3. Section 8, "Pareri preventivi AgID": the sentence on the regime in force corrected; one sentence added that the opinion concerns technical-economic adequacy, not the Art. 68 comparison.
4. Threshold table: the row "Vigente, lett. f — oltre EUR 2 milioni" replaced by two rows (EUR 1M negotiated, EUR 2M open or restricted, non-binding); the multiplier for the negotiated procedure corrected from 5x to 10x.
5. Section 2: one sentence on the state of the procedure on 27 December 2026.
6. Footer: version 1.1 with the reason for the correction.

The verdict "Contrario" on that item was left as it was; it is an editorial judgement. A reviewer may want to reconsider it, since the draft both raises the thresholds and makes the opinion binding.

## State of A.G. 476 on 27 December 2026

Source: Camera record, "updated at 06:30 on 27/12/2026".

- Transmitted 27 November 2026; announced 1 December 2026; phase "in corso di esame".
- Committee I (Constitutional Affairs) and the Parliamentary Committee for Simplification: opinions due 11 January 2027. Committee I examined it on 9 December, held informal hearings on 15 December, continued and adjourned on 22 December.
- Committee V (Budget): remarks were due 20 December. It adjourned on 16 December and again on 22 December, because the Government was still preparing answers on the financial aspects (bulletin of 22 December, read).
- No opinion has been given by any committee.
- The Senate side was not checked.
- Delegation deadline: Art. 11 of L. 167/2025 gives twelve months from 29 November 2025. Art. 2(2) extends it by sixty days when the committees' deadline falls in the last thirty days or later. That applies on the face of the text. This is my reading; no document read states the resulting date.

## What changed in `countries/IT.json`

- `summary`, all eight `analysis` fields, `existing_entry_check.notes`, `open_questions` rewritten. `last_verified` 2026-12-27. `categories`, `status`, `confidence` unchanged.
- `IT-CAD-68`: URL put in the standard Normattiva form (`~art68!vig=`; the old form also resolves); `in_force_from` 2018-01-27, which is the date of the current wording on Normattiva. The duty itself is older; earlier versions were not re-read.
- `IT-CAD-69`: URL moved from docs.italia to Normattiva; text matches.
- `IT-AGID-LG`, `IT-AGID-ALL-E`: adoption act, Gazzetta notice and date added; Annex E now described from the text; `binding` changed from `soft-law` to `binding` (see above).
- `IT-AGID-DCD-260-2020`: re-opened; note added that the act is headed "260/2020" although it deals with a report received in February 2021.
- Added: `IT-CAD-14BIS`, `IT-AGID-CIRC-2-2022`, `IT-CAD-71`, `IT-CAD-17-18BIS`, `IT-CAD-2`, `IT-L208-2015-512`, `IT-CCP-77`, `IT-CCP-19-30`, `IT-CCP-226`, `IT-DL179-33SEPTIES`, `IT-ACN-CLOUD-2024`, `IT-L90-2024-14`, `IT-L132-2025-5`, `IT-PT-2024-2026-AGG2026`, `IT-ANAC-LG8`, `IT-AG476`, `IT-L167-2025-11`, `IT-CDC-REFERTO-2019`.

Open questions of the previous version:

| Previous open question | State |
|---|---|
| AgID adoption act and legal effect under Art. 71 | Act closed; legal effect partly closed (see above) |
| D.Lgs. 36/2023 on market consultation, technical specifications, the stale reference | Closed for Arts. 77, 76, 19, 30, 226(5). Annex II.5 not read |
| Art. 18-bis CAD and enforcement; case law | Art. 18-bis closed (Arts. 68-69 are not in the list for fines). Case law still open |
| Regional laws and published assessments | Regional: other tasks. Published assessments: none found, rewritten with what was searched |
| Art. 69 on Normattiva | Closed |
| Bolzano follow-up and other ombudsman decisions | Still open, rewritten with what was tried |

Four closed, two kept and rewritten, and new ones added (A.G. 476 follow-up, scope for controlled companies, unread texts).

## Sources opened on 27 December 2026

All with curl and a normal browser User-Agent, at least 5 seconds apart per host. PDFs read with pdftotext.

| Source | URL | What was confirmed |
|---|---|---|
| CAD Art. 68 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art68!vig= | Full text; in force since 27-1-2018; para. 1-bis still cites D.Lgs. 50/2016 |
| CAD Art. 69 | same, `~art69` | Paras. 1, 2, 2-bis; in force since 27-1-2018 |
| CAD Art. 70 | same, `~art70` | Repealed by D.Lgs. 217/2017 |
| CAD Art. 14-bis | same, `~art14bis` | Letter (f) non-binding, EUR 1M / 2M; letter (g) binding; in force since 17-7-2020 |
| CAD Art. 71 | same, `~art71` | Guidelines procedure; thirty-day consultation; effect on publication |
| CAD Art. 18-bis | same, `~art18bis` | Supervision, liability, closed list for fines; in force since 30-6-2022 |
| CAD Art. 17 | same, `~art17` | Digital-transition office, letter (j-bis); ombudsman; in force since 2-3-2024 |
| CAD Art. 2 | same, `~art2` | Scope and exclusions; in force since 30-1-2025 |
| D.Lgs. 36/2023 Arts. 77, 79, 76, 19, 30, 226 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art77!vig= (and `~art79`, `~art76`, `~art19`, `~art30`, `~art226`) | Market consultation optional; Art. 79 refers to Annex II.5; Art. 30(2) source code for automated procurement tools; Art. 226(5) redirect of references |
| DL 179/2012 Art. 33-septies | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2012-10-18;179~art33septies!vig= | *Autonomia tecnologica*, cloud regulation by ACN, sanction via Art. 18-bis |
| L. 208/2015 Art. 1(512)-(517) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2015-12-28;208~art1-com512!vig= (part "commi 501-600") | Centralised ICT purchasing; reasoned authorisation outside it; liability |
| L. 167/2025 Arts. 2, 11 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-11-10;167~art11!vig= | Delegation, twelve months, procedure, sixty-day extension |
| L. 90/2024 Art. 14 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-06-28;90~art14!vig= | Cybersecurity elements and reward criteria in ICT procurement |
| L. 132/2025 Art. 5 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-09-23;132~art5!vig= | Letter (d) on AI suppliers and national data localisation |
| A.G. 476, text | https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?file=0476.pdf&leg=XIX | Arts. 1(17), 1(23), 6, 7 |
| A.G. 476, reports | https://documenti.camera.it/apps/nuovoSito/attiGoverno/schedaLavori/getTesto.ashx?file=0476_F001.pdf&leg=XIX | Determinazione n. 115/2019; Consiglio di Stato n. 2122/2017 as cited by the Government |
| A.G. 476, record | https://www.camera.it/leg19/682?atto=476&tipoAtto=atto&idLegislatura=19&tab= | Assignments, deadlines, sittings |
| Committee V bulletin, 22 December 2026 | documenti.camera.it, link from the record | Adjournment and its reason |
| AgID Determinazione n. 115/2019, record | https://trasparenza.agid.gov.it/archivio28_provvedimenti-amministrativi_0_121962_725_1.html | Number, date, clerical-error note |
| Gazzetta Ufficiale notice | https://www.gazzettaufficiale.it/eli/id/2019/05/23/19A03233/sg | Title, issue n. 119 of 23-05-2019 (body of the notice not rendered) |
| AgID guidelines, PDF | https://www.agid.gov.it/sites/agid/files/2024-05/lg-acquisizione-e-riuso-software-per-pa-docs_pubblicata.pdf | Fase 2.7, addressees |
| AgID page on the guidelines | https://www.agid.gov.it/it/design-servizi/riuso-open-source/linee-guida-acquisizione-riuso-software-pa | Adoption act, Gazzetta reference, replaces Circolare 63/2013 |
| Docs Italia, IT1 to IT4 and Art. 69 copy | URLs in `data.json` and `countries/IT.json` | All five resolve (HTTP 200); Annex E read |
| AgID opinions page | https://www.agid.gov.it/it/ambiti-intervento/pareri | Thresholds; 21 and 5 opinions in 2023 |
| AgID Circolare n. 2/2022 | https://www.agid.gov.it/sites/agid/files/2024-05/Circolare%20n.%202%2009%20nov%202022%20pareri.pdf | Two opinion types; Annex A point 3.2 |
| AgID Determinazione n. 260/2020 | https://trasparenza.agid.gov.it/download/5343.html | Resolves (PDF); heading and subject |
| AgID Determinazione n. 292/2023 | https://trasparenza.agid.gov.it/download/6464.html | Recital on an Art. 68 comparison for AgID's own system |
| AgID ombudsman, concluded reports | https://www.agid.gov.it/it/agenzia/difensore-civico-il-digitale/segnalazioni-cad/segnalazioni-concluse | Data to 6 November 2023; no software category |
| ACN cloud regulation | https://www.acn.gov.it/portale/documents/d/guest/regolamentocloud and https://www.acn.gov.it/portale/cloud/regolamento-cloud-per-la-pa | Decree n. 21007/24 of 27 June 2024; applies from 1 August 2024; portability requirements |
| DPCM approving the 2026 plan update | https://www.agid.gov.it/sites/agid/files/2025-10/DPCM_di_approvazione_del_Piano_Triennale_2024-2026_Aggiornamento_2026.pdf | Art. 1; signed 4 September 2025 |
| Plan text | https://docs.italia.it/projects/pianotriennale-ict-doc/downloads/pdf/2024-2026-agg-2026 | RA3.2.1 figures; references to Arts. 68, 69, 71 |
| ANAC Guidelines n. 8 | https://www.anticorruzione.it/-/linee-guida-n.-8 (page and PDF of Delibera n. 950/2017) | Non-binding; lock-in; market consultation before declaring non-substitutability |
| Corte dei conti, 2019 report | https://www.corteconti.it/Download?id=64ba98bf-b6b5-4a67-b132-2cb87010ed36 | AgID opinions; reuse at 0.8 per cent among local administrations (older data) |

`audit/data/jurisdictions/IT.json` was read for context and is referred to, not copied.

## Could not be read

| Source | What was tried | Needs |
|---|---|---|
| Consiglio di Stato, special commission, opinion n. 2122 of 10 October 2017 | One request to a giustizia-amministrativa.it document URL: redirect, no content | A browser |
| Corte costituzionale n. 122/2010 (regional free-software law; a lead, not used) | https://www.cortecostituzionale.it returned a CAPTCHA page; web.archive.org returned "temporarily offline" | A browser, or the Archive later |
| AgID list of invitations to administrations | https://www.agid.gov.it/it/agenzia/difensore-civico-il-digitale/segnalazioni-cad/inviti-pa returned "403 Accesso negato" | A browser |
| Official case-law databases (administrative courts, Corte dei conti) | Not queried: the first needs a browser, the second credentials | A browser; credentials are out of scope |
| Gazzetta Ufficiale notice 19A03233, body | Page and detail URL return the title and issue only | A browser |
| Senate record of A.G. 476 | Not attempted (URL unknown) | A search on senato.it |
| Annex II.5 D.Lgs. 36/2023; decree implementing Art. 14 L. 90/2024; Gazzetta notice of the 2026 plan update | Not attempted for lack of time | Normal fetches |

## Case law and practice

- Case law: three web searches for administrative-court judgments and one for Corte dei conti decisions applying Art. 68 returned none. Because the official databases were not queried, this is a gap, not a finding of absence.
- Published comparative assessments: four web searches returned no assessment document published by an administration. The guidelines require the reasons to be kept on file, not published, so this is consistent with the rule. The only concrete trace found is a recital in an AgID decision about its own system.
- Bolzano: one more search; the outcome after the invitation is still unknown.

## Proposed matrix change

None. If A.G. 476 is adopted, the row should be reviewed: the comparison would have to be published on an AgID model.

## For the reviewer

1. Confirm or reverse the change of `IT-AGID-LG` and `IT-AGID-ALL-E` from `soft-law` to `binding`.
2. Decide whether the dossier verdict on Art. 14-bis(2)(f) should stay "Contrario".
3. `data.json` still lists only IT1 to IT4; IT5 to IT41 are in `new_sources`.
4. Checks not run in this session, as instructed: `pipeline/run.py`, build, link checker. `countries/IT.json` passes JSON parsing and the `check()` function of `scripts/check_countries.py` for this one file.
