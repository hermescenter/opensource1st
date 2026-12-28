# CZ — legal research report, 27 December 2026

Task: L-CZ-national and L-CZ-subnational (session issue #24). Agent: Claude (Claude Code subagent). File changed: `countries/CZ.json`. Nothing else was touched; no checks or builds were run (JSON syntax validated only).

## Bottom line

The previous file said that Czechia has an ICT approval gate and "no rule on software ownership, source code or open-source priority". The gate is confirmed on the official text. The second statement was wrong. Three layers were found:

1. **Decree 360/2023 Sb.** (binding on every public-administration body, in force 1 July 2024): TCO-based economic assessment (§§28-30), comparison of solution variants including existing systems (§17), evaluation of reusable components with "otevřený zdrojový kód eGovernmentu" (§7(f)), publication of source code created in a project (§18(2)(c)), supplier-dependence consideration (§29(2)).
2. **Information Concept of the Czech Republic** (binding on bodies governed by Government resolutions): rule Z16 is an open-source comply-or-explain rule; Z17 requires source code, documentation and licence rights; principles "Otevřená řešení", "Standardizace" (assess the catalogue or prove the need for custom development) and "Datová suverenita a nezávislost".
3. **Government Resolution 589/2026 of 14 September 2026** (central bodies): register and prioritise every ICT and AI intent; every ICT contract goes to the RVIS Presidium before tendering, no general threshold; Government decides above CZK 30 million or where single-supplier dependence exceeds 8 years.

Layers 2 and 3 were read on DIA's official pages, not in the resolution texts: odok.gov.cz was under planned maintenance all day (back on 28 December). Confidence is therefore **medium**, up from low.

## What changed in `countries/CZ.json` and why

| Field | Change | Why |
|---|---|---|
| `last_verified` | 2026-12-27 | all instruments reopened today |
| `summary` | rewritten | decree, Information Concept and Resolution 589/2026 added |
| `existing_entry_check` | still `corrected`; new notes and `proposed_text` (53 words) | the matrix row omits the sanction, the decree and the central-government layer |
| `instruments` | 2 → 14 | see list below |
| `analysis` | all eight fields rewritten | new evidence in each |
| `open_questions` | 5 old items resolved or rewritten; 9 current items | see below |
| `confidence` | low → medium | statutes and decree read in the official text; resolutions through DIA pages |
| `new_sources` | CZ3-CZ4 kept, CZ5-CZ27 added | |
| `categories` | not changed (B, C) | human decision |

Corrections to existing claims (4): (1) "no rule on source code or open source" was wrong; (2) the Act 365/2000 citation pointed to an unofficial copy, now the official e-Sbírka text; (3) Resolution 810/2025 was described as a concept "Digitální ekonomika a společnost", while DIA says it approved the current Information Concept (to confirm on odok); (4) "§5(2)(i) exemption" and the fines reference were tidied (§4(2)(e) refers to offences under §7). Article numbers of Act 365/2000 (§§2-5c) and Act 134/2016 (§§33, 36, 89, 90) were otherwise confirmed.

Instruments added (12): Decree 360/2023; Information Concept (2025 update); Resolution 589/2026; Resolution 86/2020; software rules (Resolution 867/2022); Act 12/2020 §2a; NSS 8 As 314/2021 (2025); NSS 1 As 256/2015 (2016); NKÚ audits 24/26 and 23/05; NKÚ second summary report on digitalisation; DIA vendor lock-in guidance.

## Old open questions

| Old item | Result |
|---|---|
| Open the official e-Sbírka text of Act 365/2000 | Done. Version in force from 1 November 2026 (last amendment 197/2026 Sb., which only deletes the last sentence of §3a(1)). All cited sections confirmed. |
| Reopen CZ1 and CZ2; planned 1 July 2025 amendment | Both resolve (HTTP 200) and say what the file says. Acts 218/2025 and 265/2025 are in the amendment chain; only the consolidated text was read. DIA mentions a further amendment in preparation. |
| Read Resolution 629/2018, the Information Concept, Resolution 810/2025 | Information Concept read on archi.gov.cz. Primary resolutions not readable today. |
| Rules on source code and licence terms | Found: Z16, Z17, principles, Decree §18(2)(c), Resolution 867/2022, DIA guidance, NSS case law, NKÚ audits. |
| §§6k-6q on cloud | Read. No cloud-first rule in the Act; cloud only from the state provider or the DIA catalogue (§6l), economic assessment with a catalogue demand (§6o(4)); Decree §30: use the cloud variant if the TCO comparison favours it. |

## Sources opened today

| URL | What was confirmed |
|---|---|
| https://e-sbirka.gov.cz/sb/2000/365/2026-11-01 | Act 365/2000, §§1-5c, 6k-6q; version and amendment chain (read through the site's public JSON interface) |
| https://e-sbirka.gov.cz/sb/2023/360/2024-07-01 | Decree 360/2023, full text; in force 1 July 2024; no amendments |
| https://e-sbirka.gov.cz/sb/2016/134/2025-04-03 | Act 134/2016, §§33, 36, 63, 89, 90; version valid to 31 December 2026 |
| https://e-sbirka.gov.cz/sb/2016/134/2027-01-01 | future version (amendments 469/2024, 215/2026); the five sections are identical |
| https://e-sbirka.gov.cz/sb/2020/12/2026-11-01 | Act 12/2020 §2a, DIA as central authority |
| https://e-sbirka.gov.cz/sb/2026/197 and /sb/2026/215 | what the 2026 amendments change |
| https://www.zakonyprolidi.cz/cs/2000-365 | unofficial copy, "verze 41" from 1 November 2026, consistent with e-Sbírka |
| https://archi.gov.cz/znalostni_baze:postaveni_oha_v_oblasti_isvs (CZ2) | OHA is the DIA section performing the statutory statements; IROP condition; exceptions practice |
| https://portal.gov.cz/en/sluzby-vs/…-S49681 (CZ1) | service description of the DIA assessment; appeal route to the Government |
| https://archi.gov.cz/ikcr | Information Concept: Z9, Z11, Z16, Z17, principles; binding scope |
| https://archi.gov.cz/znalostni_baze:uv589 | DIA explanation of Resolution 589/2026 |
| https://archi.gov.cz/uvod_schvalovani | who must ask OHA; Resolution 86/2020 as amended by 947/2024 |
| https://archi.gov.cz/_media/dokumenty:usneseni_2020_86_konsolidovane.docx | consolidated operative part of Resolution 86/2020 (annex not included) |
| https://web.archive.org/web/20250118181712/https://odok.cz/portal/zvlady/usneseni/2020/86/ | odok record: amends 889/2015; amended by 1139/2020, 831/2022, 231/2023, 947/2024 |
| https://archi.gov.cz/znalostni_baze:sprava_programovych_prostredku | text of the annex to Resolution 867/2022 as reproduced by DIA |
| https://archi.gov.cz/znalostni_baze:vendorlock | DIA checklist of lock-in clauses, exit strategy |
| https://archi.gov.cz/znalostni_baze:otevreny_zdrojovy_kod | DIA definition of eGovernment open source code; security recommendation |
| https://sbirka.nssoud.cz/…p5031.html | NSS 8 As 314/2021-123, headnote and facts |
| https://sbirka.nssoud.cz/…p3412.html | NSS 1 As 256/2015-95, headnote and facts |
| https://www.nku.cz/assets/kon-zavery/k24026.pdf | audit 24/26, points 4.14-4.15, 4.19-4.20 |
| https://www.nku.cz/assets/kon-zavery/K23005.pdf | audit 23/05, point 1.5 |
| https://www.nku.cz/…/souhrnna-zprava-digitalizace-verejne-spravy-2026.pdf | passage on the limits of DIA's influence; lock-in examples |
| https://code.gov.cz/ and its public API | Portál otevřeného kódu, pilot; 32 public projects |
| https://olomouc.eu/…/informacni-koncepce-smol.pdf | city concept restates the national open-software principle only |
| https://kraj-lbc.cz/getFile/id:509016/… | regional office concept of 2011, outdated, no open-source content |
| OSOR country report Czechia 2026 (secondary) | leads only: code.gov.cz, Otevřená města, no standalone national open-source strategy |

## Could not be read

- **odok.gov.cz / odok.cz / apps.odok.cz**: planned maintenance page for every request. Affects the primary texts of Government Resolutions 589/2026 (and annex), 810/2025, 83/2025, 86/2020 annex, 947/2024, 867/2022, 208/2017. Internet Archive has no copy of 589/2026. No OCR or browser needed, only a retry after 28 December.
- **www.e-sbirka.cz**: connection reset (curl 35) from this server; the same database was read at e-sbirka.gov.cz.
- **eba.praha.eu** (Prague digital strategy theses): host did not resolve, two attempts.
- **vlada.gov.cz** copy of the 2024 Information Concept PDF: HTTP 404.
- Not attempted: ISDŘ (login), ÚOHS decision PDFs, NKÚ audits 18/07 and 23/23, cloud decrees, Metody řízení ICT.

## Practice and compliance

No published comparative assessment, reuse evaluation, TCO assessment or Z16 explanation by a named body was found. The state repository code.gov.cz is in pilot with 32 public projects. NKÚ documents continuing lock-in and one project (CZK 116.4 million) carried out without the required OHA opinion, and says DIA cannot stop projects that drift from the principles during realisation.

## Sub-national

Unitary state. No region or city instrument with its own rule was identified, so no `level` instruments were added. Regions and municipalities are bound by the Act and the Decree; the Government-resolution layer does not bind them. Prague and Prague 3 practice is known only from secondary sources and stays in `open_questions`.

## Proposed matrix change (for the human reviewer; i18n not edited)

Current `req`: "DIA / Chief Architect of eGovernment (OHA) evaluates designated public information systems and covered ICT projects; scope and notification thresholds vary."

Proposed `req`: "Act 365/2000 §5(2): designated IT systems need a favourable DIA (Chief Architect) statement or Government decision before programmes, investment intents and projects proceed. Decree 360/2023: TCO-based economic assessment, check of reusable eGovernment open-source components, publication of project source code. Central bodies: Information Concept open-source comply-or-explain (Z16); Resolution 589/2026 pre-tender review of ICT contracts."

Also for the reviewer: `data.json` lists categories `["C"]` for CZ, the country file `["B","C"]`. The Z16 rule and the Decree's reuse evaluation may justify adding a category; I did not change either. The last clause of the proposal should wait until Resolutions 810/2025 and 589/2026 have been read on odok.

## Method note

The official e-Sbírka is a JavaScript application, but its public JSON interface (`/sbr-cache/dokumenty-sbirky/<encoded path>` and `…/fragmenty?cisloStranky=0`) returns the consolidated text with version dates and the list of amending acts, with plain curl. This removes the need for unofficial copies for Czech law and could become a rule in `research/tracks/legal.md` (not edited here: outside this task's files).
