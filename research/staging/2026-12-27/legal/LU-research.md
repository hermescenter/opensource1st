# LU — legal research report, 27 December 2026

Task: L-LU-national and L-LU-subnational (session issue #24). Agent: Claude (Claude Code subagent). File changed: `countries/LU.json`. Nothing else was touched; no checks or builds were run (JSON syntax validated only).

## Bottom line

The previous file said that no software-specific pre-procurement duty was identified and that the CTIE's role in State IT purchases "was not established". The first statement stands. The second is now answered on the official text:

1. **Loi du 20 avril 2009 (CTIE), Art. 6** (binding, State administrations only, in force 1 May 2009): every project of a State administration to acquire IT equipment or to use external IT services or experts needs the authorisation of the minister in charge of State IT, after the opinion of the CTIE. Art. 7 gives an interministerial committee the power to authorise automation projects; Art. 8 lets the Government make CTIE solutions mandatory. The law gives no criteria (no comparison, reuse or open-source test) and does not name software separately.
2. **Cadre d'interopérabilité national (NIF)**, adopted by the Conseil de gouvernement on 1 March 2019 (soft law; State, communes, public-law bodies): recommendation 2 asks for fair conditions for open-source software and active consideration of it "en tenant compte du coût total de possession"; a reuse principle; a list of cases where closed software may be used.
3. **Stratégie Gouvernement numérique 2026-2030**, adopted 17 December 2025 (policy): prefer CTIE services over own solutions; European and open-source solutions "actively favoured"; "Open by default" as far as possible; open, portable standards when using public cloud.

No rule requires a comparative assessment, a reuse check or a published justification. Confidence goes from **low** to **medium**: the statutes, the regulation, the NIF and the strategy were read in the primary text, but the practice of Art. 6, the consolidated regulation and the case-law database were not.

## What changed in `countries/LU.json` and why

| Field | Change | Why |
|---|---|---|
| `last_verified` | 2026-12-27 | all instruments reopened today |
| `summary` | rewritten | CTIE law Art. 6, NIF and strategy content added |
| `existing_entry_check` | `confirmed` → `corrected`, with `proposed_text` (55 words) | the row can now name the binding gate and the soft-law texts; a human decides |
| `instruments` | 3 → 11 | list below |
| `analysis` | all eight fields rewritten | new evidence in each |
| `open_questions` | 5 old items resolved or rewritten; 10 current items | below |
| `confidence` | low → medium | primary texts read; gaps listed |
| `new_sources` | LU1-LU3 kept, LU4-LU16 added | |
| `categories` | not changed (B, E) | human decision |

Corrections to existing claims (5):

1. Procurement law citation said the text was read "in a university-hosted copy" because Legilux did not render. It is now read in the official Legilux data store (see method note).
2. `in_force_from` of the procurement law was null: Legilux metadata gives 20 April 2018 (published 16 April 2018).
3. The strategy's adoption date was "not verified": the ministry's page states 17 December 2025.
4. "Whether CTIE has to be consulted or approve State IT purchases was not established": established (Art. 6).
5. "The implementing règlement grand-ducal (brand-neutrality rule) was not read": read; Art. 16(4) and Art. 14(2) contain the "ou équivalent" rule, Art. 16(1) the option to require transfer of intellectual property rights.

Article numbers already in the file (Arts. 26, 27, 36, 135 of the law) were confirmed word for word.

Instruments added (8): CTIE law 2009; procurement regulation 2018; NIF 2019; interoperability product catalogue 2023; parliamentary answers n° 2345 and n° 2843 (2025); Cour des comptes special reports 2009 (E-go) and 2005 (eGovernment). The procurement law entry was extended with Arts. 20 and 159 (mandatory prior opinion of the Commission des soumissions before a negotiated procedure above the indexed threshold).

## Old open questions

| Old item | Result |
|---|---|
| Read the 2018 law and the implementing regulation on Legilux | Done for the original Official Journal texts. Consolidated regulation not read (amendments of 2019, 2020, 2024, 2026 identified). |
| Check the 2019 NIF, "Gouvernance électronique 2021-2025", coalition agreement 2023-2028 | NIF read: soft law with open-source and reuse recommendations. Coalition agreement searched by keyword: no open-source commitment; it promises to analyse the procurement law's effectiveness. The 2021-2025 strategy has expired and its PDF address returns 404. |
| CTIE's legal role, mandatory consultation or approval; Cour des comptes or Médiateur reports | Art. 6 found. Cour des comptes: two historic reports read (2005, 2009), nothing recent found. Médiateur not searched. |
| Adoption date of the 2026-2030 strategy; read its sections | 17 December 2025. Sections 4.2-4.3 read in full. |
| Planned OSPO and 2025-2026 bills (bill 7394) | OSPO: no official confirmation found. "Bill 7394" could not be matched. Three pending bills touching the procurement law identified, not read. Budget law of 18 December 2026 adds a paragraph to Art. 46 from 1 January 2027. |

## Sources opened today

| URL | What was confirmed |
|---|---|
| https://legilux.public.lu/eli/etat/leg/loi/2018/04/08/a243/jo | resolves (HTTP 200) but is a JavaScript application; text read at the official data store address below |
| https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2018/04/08/a243/jo/fr/html/eli-etat-leg-loi-2018-04-08-a243-jo-fr-html.html | Loi du 8 avril 2018: Arts. 20, 26, 27, 36, 135, 159; metadata: in force 20 April 2018, status in force, transposes Directives 2014/24/EU and 2014/25/EU |
| https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2018/04/08/a244/jo/fr/html/eli-etat-leg-rgd-2018-04-08-a244-jo-fr-html.html | Règlement grand-ducal du 8 avril 2018: Arts. 14(2), 16, 207; in force 20 April 2018 |
| https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2009/04/20/n2/consolide/20190701/fr/html/eli-etat-leg-loi-2009-04-20-n2-consolide-20190701-fr-html.html | CTIE law, consolidated at 1 July 2019: Arts. 1-8; metadata of the base act: published 27 April 2009, in force 1 May 2009, status in force |
| https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2009/05/07/n3/jo/fr/html/eli-etat-leg-rgd-2009-05-07-n3-jo-fr-html.html | Règlement grand-ducal du 7 mai 2009 on CTIE organisation: status "no longer in force" in Legilux; not used |
| https://data.legilux.public.lu/sparqlendpoint | amendment chains of the 2018 law, the 2018 regulation and the CTIE law; pending bills; search of act titles for CTIE, interoperability, software |
| https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2026/12/18/a673/jo/fr/html/eli-etat-leg-loi-2026-12-18-a673-jo-fr-html.html | budget law 2027, Art. 17: new paragraph in Art. 46 of the procurement law; in force 1 January 2027 |
| https://mindigital.gouvernement.lu/dam-assets/publications/document-de-reference/strategie-gouvernement-numerique-2026-2030/strategie-gouvernement-numrique-2026-2030-.pdf | strategy text, sections 4.2-4.3 (49 pages, PDF created 28 January 2026) |
| https://mindigital.gouvernement.lu/fr/actualites/dossiers/2025/strategie-gouvernement-numerique-2026-2030.html | adoption by the Conseil de gouvernement on 17 December 2025 |
| https://interoperabilite.public.lu/dam-assets/documents/docs-permanents/nif-2019.pdf | NIF full text: scope, principles, recommendations 1-32 |
| https://mindigital.gouvernement.lu/fr/actualites/dossiers/2019/NIF-2019.html | adoption on 1 March 2019; governance (national committee, sector committee, competence centre); catalogues and action plans |
| https://interoperabilite.public.lu/fr/publications/cadre-national-d-interoperabilite.html | the published NIF is still the 2019 file (page modified 30 April 2024) |
| https://mindigital.gouvernement.lu/dam-assets/dossiers/nif/catalogue-des-produits-iop-du-cni.pdf | catalogue of interoperability products, update 28 February 2023 |
| https://wdocs-pub.chd.lu/docs/exped/2025/05/QP_58890_1747802913732.pdf | parliamentary question n° 2345 (20 May 2025) |
| https://wdocs-pub.chd.lu/docs/exped/2025/06/QP_59204_1750322127581.pdf | answer n° 2345 (19 June 2025): open-source practice, "Open by default" |
| https://wdocs-pub.chd.lu/docs/exped/2025/10/QP_60576_1760431585514.pdf | answer n° 2843 (13 October 2025): no dedicated open-source strategy named, no figures, cloud use outside CTIE not identifiable |
| https://cour-des-comptes.public.lu/dam-assets/fr/rapports/rapports-speciaux/2009/e-go.pdf | special report E-go: direct award criticised, no feasibility study |
| https://cour-des-comptes.public.lu/dam-assets/fr/rapports/rapports-speciaux/2005/egovernment.pdf | special report eGovernment (keyword read; second attempt, the first timed out) |
| https://gouvernement.lu/dam-assets/documents/dossier/formation-gouvernement-2023/accord-coalition.pdf | coalition agreement 2023-2028, keyword search |
| https://gouvernement.lu/dam-assets/images-documents/actualites/2025/05/16-strategies-ai-donnees-quantum/2024115332-ministere-etat-strategie-nationale-des-donnees-fr-bat-acc-ua.pdf | national data strategy, keyword search: nothing on software purchasing |
| https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/osor-factsheet-lu-2025_0.pdf | OSOR factsheet (secondary), unchanged |
| https://ja.public.lu/50001-55000/54178C.pdf | Cour administrative, 9 July 2026: cites the procurement law, not about software |
| https://www.sigi.lu/ | intercommunal IT syndicate home page: no open-source or reuse rule mentioned |
| `audit/data/jurisdictions/LU.json` (repository) | audit-side file: Cour des comptes mandate; no technical-economic comparison of software coded there either |

## Could not be read

| URL or source | What happened |
|---|---|
| https://ja.public.lu/50001-55000/54680C.pdf and https://ja.public.lu/50001-55000/55042C.pdf | HTTP 404 (2026 Cour administrative decisions listed by Legilux as citing the procurement law) |
| https://marches.public.lu/fr/commission-soumissions.html | HTTP 404; Commission des soumissions opinions not located |
| https://mindigital.gouvernement.lu/dam-assets/publications/document-de-reference/strategie-gouvernance-electronique-2021-2025/Strategie-gouvernance-electronique-2021-2025.pdf | HTTP 404 (expired strategy) |
| https://joinup.ec.europa.eu/sites/default/files/inline-files/OSS%20Country%20Intelligence%20Report_LU.pdf | HTTP 404 (secondary source, 2020) |
| https://www.oecd.org/fr/publications/perspectives-de-l-administration-numerique-2026_1f4a646d-fr/luxembourg_3e7e5dae-fr | HTTP 403 (secondary source) |
| Administrative courts' full-text search, Commission des soumissions reports, statutes of the intercommunal IT syndicate, city council deliberations | not attempted beyond web search; may need a browser |
| Interim order on a tender limited to one software product | known only from a press report; no official copy found, not cited |

## Sub-national level (L-LU-subnational)

Luxembourg is a unitary State without regions. Communes are contracting authorities under the 2018 law and are addressed by the NIF's recommendations, but are outside the CTIE law. No commune or city instrument on open source, reuse or pre-purchase software evaluation was found, so no instrument with `level` was added. This is absence of evidence after one web search and one site visit, not a negative finding.

## Proposed matrix change (for the human reviewer)

Current `req`: "General procurement and central government IT governance (CTIE). No equivalent nationwide software comparison verified."

Proposed `req` (55 words): "CTIE law of 20 April 2009, Art. 6: State administrations need ministerial authorisation, after CTIE opinion, for IT equipment purchases and external IT services. 2019 interoperability framework (soft law): consider open source fairly on total cost of ownership; reuse existing solutions. 2026-2030 strategy favours CTIE services, European and open-source solutions. No mandatory software comparison found."

`force` could change from "Open research question" to "Central approval gate (binding, State administration) plus soft-law open-source and reuse recommendations". Categories B and E look consistent with these findings and were not touched. Caveat for the reviewer: Art. 6 speaks of "équipements informatiques" and external IT services, not of software by name, and its application was not verified.

## Method note (for the pipeline)

Legilux ELI pages are a JavaScript application and return an empty shell to curl. The official text is reachable without a browser at `https://data.legilux.public.lu/filestore/eli/<eli path>/fr/html/eli-<eli path with dashes>-fr-html.html`, and metadata (entry into force, in-force status, amending acts, pending bills, consolidated versions) through `https://data.legilux.public.lu/eli/<eli path>` with `Accept: application/rdf+xml` or the SPARQL endpoint `https://data.legilux.public.lu/sparqlendpoint`. This could become a track rule for LU in `research/tracks/legal.md`; that file was not edited in this session.

## Disclosure

Model: Claude (Claude Code subagent). Tools: curl, pdftotext, web search and fetch; no OCR, no browser. At least 5 seconds between requests to the same host. No conflict of interest. No personal names, e-mail addresses or phone numbers were recorded; companies named in the audit report and in the parliamentary answers are not named in the country file.
