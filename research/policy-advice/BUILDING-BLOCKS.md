# Building blocks: legal mechanisms for pre-market software evaluation in force in the EU

Status: agent draft, 2026-12-15. Not reviewed by a lawyer. Not legal advice.
Source base: the 28 files in `countries/` (all `agent-draft`, `last_verified` 2026-12-05) and, for Directive 2014/24/EU, the articles listed at the end of this file.

This catalogue lists the concrete legal mechanisms found across the 28 analyses (27 Member States and the EU institutions). It is the shared reference for the country files in this folder: every refinement proposal there points to one block here (`BB-01` … `BB-13`).

How to read it:

- **Where it exists** lists the instrument, the article and the official URL exactly as recorded in the country file (`instruments[].url`). A URL marked *(secondary)* points to a Commission or OSOR report, not to the legal text.
- **Legal force** uses the country-file vocabulary: *binding*, *binding-central-only*, *soft-law*, *policy*.
- **Lacks it** means "not identified in the country file". It is a research gap, never proof of absence (AGENTS.md rule 5). Countries whose file has `confidence: low` are marked with `(low)`.
- A block describes the *character* of a mechanism. Several blocks can sit in one instrument (Slovakia's §15 holds four).

## Summary

| ID | Block | Strongest examples in force | Binding somewhere? |
|---|---|---|---|
| BB-01 | Comparative assessment of solution types, with reasons before a proprietary licence | IT CAD art. 68; LV MK 581 pts 35–39; SK §15(2)(f) | yes |
| BB-02 | Reuse-first search with a recorded non-reuse justification | ES L 40/2015 art. 157(3) + RD 203/2021 art. 64(5); HU 314/2018 §§14, 16; LV MK 581 pts 38–39 | yes |
| BB-03 | Open-source priority clause | DE EGovG §16a; IT CAD art. 68(1-ter); PT DL 107/2012 arts. 4-A, 4-B; EU Reg. 2024/903 art. 4(6) | yes (qualified) |
| BB-04 | Prior opinion or approval gate by a central digital authority | PT DL 107/2012 art. 6; HU 301/2018 §5(6)–(7); SK §15(2)(i); FR Décret 2019-1088 arts. 3, 3 bis; CZ 365/2000 §5(2); PL informatyzacja art. 17b; LV MK 581 pt 49 | yes |
| BB-05 | Mandatory market analysis or consultation above thresholds | FI 1397/2016 §65(3); HR ZJN art. 198; HU 63/2022 §1; LT VPĮ art. 27; PL Pzp art. 83 | yes |
| BB-06 | Regulated pre-procurement testing of IT systems | PT CCP art. 35-C (DL 177/2026) | yes (optional tool) |
| BB-07 | Mandatory licence, IP and source-code terms in contracts | SK §15(2)(g); BG ZEU art. 58a; GR L 4727/2020 art. 88(2); IT CAD art. 69(2); ES RD 4/2010 art. 16 (as rewritten) | yes |
| BB-08 | Duty or power to publish and share publicly funded code | IT CAD art. 69(1); ES L 40/2015 art. 157(1)–(2); LV MK 581 Annex 1 pt 2; EE Riigivaraseadus (2021) | yes |
| BB-09 | Reuse catalogue or register with legal effect | ES CTT (RD 203/2021 art. 17 ENI); HU Állami Alkalmazás-katalógus (314/2018 §11(3), §14); IT Developers Italia (CAD art. 69(2-bis)) | yes |
| BB-10 | Lifecycle cost, exit and lock-in rules | IT CAD art. 68(1-bis); LV MK 581 pts 20, 37, 39; SK §15(2)(g); PT DL 107/2012 art. 4-B | yes |
| BB-11 | Open standards and interoperability tests (comply-or-explain) | NL *pas toe of leg uit*; EU Reg. 2024/903 arts. 3–4; PL KRI; RO L 242/2022 art. 5 | mixed |
| BB-12 | Transparency of the evaluation (publication of reasons, opinions, reports) | SK §15(2)(f); PT DL 107/2012 art. 9; HU 63/2022 §1; HR Pravilnik NN 86/2026 art. 15; FI §124(1)(12) | yes |
| BB-13 | Sanctions and legal consequences of skipping the evaluation | PT nullity (DL 107/2012 art. 8); HU void contract (301/2018 §5(7)); SK fines to EUR 250,000 (§29); CZ budgetary-discipline breach (§5c(3)); BG fines (art. 63) | yes |

---

## BB-01 — Comparative assessment of solution types, with reasons before a proprietary licence

**What it is.** Before buying, the authority compares defined solution types (own development, reuse of public software, open source, cloud, proprietary licence, combinations) on stated criteria and records why the chosen one wins. In the strongest form a proprietary licence is allowed only if the comparison shows, with reasons, that no adequate public or open-source solution exists.

**Where it exists**

| Country | Instrument, article | Legal force | Scope | URL |
|---|---|---|---|---|
| IT | CAD (D.Lgs. 82/2005) art. 68(1), (1-bis), (1-ter); AgID *Linee guida su acquisizione e riuso di software* | statute binding; guidelines soft-law (weight under art. 71 CAD not verified) | all *pubbliche amministrazioni*, no value threshold | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68 ; https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/valutazione-comparativa.html |
| LV | Cabinet Regulation No. 581/2026, pts 35–39 and Annex 2 (*lietderības un investīciju pamatojums*: alternatives incl. do-nothing, COTS / open source, extension, new development, ≥7-year analysis) | binding regulation | ICT activities above EUR 140,000 (levels 2–3), state and derived public persons | https://www.vestnesis.lv/op/2026/189.20 |
| SK | Act 95/2019 Z. z. §15(2)(f): justify the chosen solution against possible alternatives and the procurement approach on *hodnota za peniaze*, and publish it | binding statute, fines | *veľké projekty* above EUR 1m (Decree 401/2023) | https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html |
| PT | DL 107/2012 arts. 4-A, 4-B (as amended by DL 33/2026): free/open-source and total-cost evaluation for software licences inside the ARTE opinion | binding-central-only | State administration, at or above the CCP direct-award threshold | https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf |
| PL | Pzp art. 83: *analiza potrzeb i wymagań* (own resources, alternative means, variants, costs, risks) | binding statute | classical procurement at or above EU thresholds; not software-specific | https://eli.gov.pl/api/acts/DU/2026/793/text/T/D20260793L.pdf |
| FI | Act 1397/2016 §65(3) (inserted by 519/2026): market survey *or* assessment of implementation alternatives | binding statute | any procurement above EUR 10m excl. VAT; not software-specific | https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2026/519 |
| CZ | Act 365/2000 §5(2)(k): *hodnocení ekonomické výhodnosti* before acquiring or changing a system | binding statute | all public-administration systems; economic only | https://www.zakonyprolidi.cz/cs/2000-365 (unofficial consolidation) |
| DK | State IT Project Model v2.1 §2.1, §3.4 (business case; reuse principle) | binding-central-only (by its scope rule and Circular 10064/2025) | state projects ≥ DKK 50m | https://oes.dk/media/wphbrlnb/vejledning-til-statens-it-projektmodel-version-21.pdf |
| MT | MITA GMICT P 0097 v3.0 (OSS consideration, cost-effectiveness) | policy; PDF not read | Public Administration | https://mita.gov.mt/wp-content/uploads/2025/10/GMICT_P_0097_Open_Source_Software.pdf |

**Evidence required.** IT: a documented *valutazione comparativa tecnico-economica* following the AgID three-phase path (needs; reuse search, then OSS search, ending in an *accertamento impossibilità*; then proprietary/new development on TCO). LV: the Annex 2 utility and investment case in VIRSIS. SK: a published justification and the project intent with alternatives and, for large projects, a cost-benefit analysis. PL: the written *analiza*. FI: a market survey or alternatives assessment, described in the procurement report (§124(1)(12)).

**Known weaknesses (from `open_questions`).** IT: no published assessments, no audits or case law on art. 68 found; binding weight of AgID guidelines and the reach of art. 18-bis CAD sanctions unverified; art. 68(1-bis) still cites the repealed D.Lgs. 50/2016. SK: no published justifications or central register located; decree numbering mismatch (§15(4) vs §15(2)(i)). LV: in force only since October 2026; whether the repealed open-source-first rule of Regulation 367/2023 survives is unverified. PL/FI: generic, not software-specific; FI is an either/or duty and the government press release still calls market surveys voluntary. CZ: purely economic, no open-source or reuse criterion found.

**Lacks it.** AT, BE (low), BG, CY (low), DE, EE (low), ES (reuse only, see BB-02), FR, GR, HR, HU (reuse only), IE (low), LT (low), LU (low), NL, RO (low), SE, SI (low); EU institutions (policy only, Commission Digital Strategy C(2022) 4388).

---

## BB-02 — Reuse-first search with a recorded non-reuse justification

**What it is.** Before acquiring, developing or maintaining software the authority must search for existing public-sector solutions and either reuse one or justify why not, with the result recorded.

**Where it exists**

| Country | Instrument, article | Legal force | URL |
|---|---|---|---|
| ES | Ley 40/2015 art. 157(3); RD 203/2021 art. 64(5): consult the AGE general directory (CTT) before acquiring, developing or maintaining an application; use a full or partial reusable solution unless non-reuse is justified in efficiency terms (art. 7 LO 2/2012); conclusions recorded in the *expediente de contratación* | binding statute + regulation; all administrations; no threshold | https://www.boe.es/eli/es/l/2015/10/01/40 ; https://www.boe.es/eli/es/rd/2021/03/30/203 |
| HU | Government Decree 314/2018 §14, §16: check the *Állami Alkalmazás-katalógus* first; reasoned declaration that no suitable state application exists or that an existing open- or closed-source state product will be extended; expert opinion and supportive decision; precondition for the DKÜ submission (301/2018 §5(12)) | binding decree; application development by state bodies; off-the-shelf software excluded | https://njt.jog.gov.hu/jogszabaly/2018-314-20-22 |
| LV | MK 581 pt 38–39: assess shared state/EU resources, another institution's resource, reusable public software and shared services; refusing a comparable shared resource needs materially higher utility or lower lifecycle cost | binding regulation; above EUR 140,000 | https://www.vestnesis.lv/op/2026/189.20 |
| IT | AgID guidelines, phase 2: search Developers Italia for public-sector reuse before open source and before proprietary | soft-law implementing a binding statute | https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/valutazione-comparativa.html |
| SK | Act 95/2019 §15(6)(b): evaluate use of existing IT or IT for shared use | binding statute | https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html |
| DK | State IT Project Model §2.1: *allerede indkøbte eller udviklede løsninger skal genbruges i videst mulige omfang*; consider extending another agency's functionality before building | binding-central-only, ≥ DKK 50m | https://oes.dk/media/wphbrlnb/vejledning-til-statens-it-projektmodel-version-21.pdf |
| FR | Décret 2019-1088 art. 3: the DINUM review takes reuse of existing services and pooling into account (exact wording to be re-read) | binding-central-only | https://www.legifrance.gouv.fr/loda/id/JORFTEXT000039281619/ |
| IE | Circular 02/16 para. 5: use build-to-share applications and central frameworks unless exempted (status after Circular 14/2021 unconfirmed) | binding-central-only (circular) | https://circulars.gov.ie/pdf/circular/per/2016/02.pdf |
| RO | Law 242/2022 art. 5(1)(a): reuse principle | binding statute, principle only | https://legislatie.just.ro/Public/DetaliiDocumentAfis/257856 |
| EU inst. | Commission Digital Strategy C(2022) 4388 §2.4: reuse existing solutions before market products; custom development last | policy (Commission internal) | https://commission.europa.eu/system/files/2022-06/c_2022_4388_1_de_act.pdf |
| SE | Digg *Riktlinje för öppen programvara* (2026): reuse of open software before new development, documented justification | soft-law, binds Digg only | https://www.digg.se/download/18.7069295d19e7ac21c04747/1780485362831/Riktlinje%20f%C3%B6r%20%C3%B6ppen%20programvara.pdf |

**Evidence required.** ES: catalogue-search conclusions in the contracting file, stating where relevant that no reusable solution exists, and an efficiency justification if one exists but is not used. HU: the reasoned prior declaration plus the service-design centre's expert opinion. LV: the alternatives section of Annex 2.

**Known weaknesses.** ES: format and depth of the efficiency justification not defined in any guidance found; no usage statistics for the CTT; no audit or case law found; reuse is limited to public-sector software, with no open-source search step. HU: the ÁAK is a closed register (outside verification impossible); off-the-shelf products excluded. DK: no template or exemption procedure; state only. IE: circular text not read.

**Lacks it.** AT, BE (low), BG, CY (low), CZ (low), DE, EE (low), FI, GR, HR, LT (low), LU (low), MT (low; reuse clause in the matrix row is unverified), NL, PL, PT, SI (low).

---

## BB-03 — Open-source priority clause

**What it is.** A rule that tells the buyer to prefer open-source software (or software without restrictive licences), with a strength ranging from "encourage" to "only if no adequate OSS exists".

**Where it exists (strongest first)**

| Country | Instrument, article | Wording / force | URL |
|---|---|---|---|
| IT | CAD art. 68(1-ter) | proprietary licence allowed only if the comparison shows *motivatamente* that no adequate public or free/open-source solution exists; binding statute | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68 |
| PT | DL 107/2012 art. 4-A, 4-B (DL 33/2026) | OSS and total-cost evaluation for software licences inside the ARTE opinion; may be dispensed with if the purchase is competed on total cost of use; binding-central-only | https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf |
| DE | EGovG §16a | federal authorities *sollen* procure OSS *vorrangig* for newly acquired software and use open standards; binding-central-only, no procedure, no sanction | https://www.gesetze-im-internet.de/egovg/__16a.html |
| EU | Reg. (EU) 2024/903 art. 4(6) | Union entities and public sector bodies "shall give priority" to interoperability solutions without restrictive licensing, e.g. open source, if equivalent in functionality, total cost, user-centricity, cybersecurity or other objective criteria; limited to interoperability solutions for trans-European digital public services | https://eur-lex.europa.eu/eli/reg/2024/903/oj |
| BG | ZEU art. 58a(1)(a) | where the subject includes developing or upgrading programs, the specification must require that they meet open-source criteria; binding, fines (art. 63); a specification rule, not a comparison | https://www.lex.bg/laws/ldoc/2135555445 |
| FR | Loi 2016-1321 art. 16 | administrations *encouragent* free software and open formats; hortatory | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033205068 |
| MT | GMICT P 0097 v3.0 | actively consider and pursue cost-effective, non-disruptive OSS; policy; PDF not read | https://mita.gov.mt/wp-content/uploads/2025/10/GMICT_P_0097_Open_Source_Software.pdf |
| SE | Digg *Riktlinje* (2026) | *prioriterat alternativ* with documented justification; binds Digg only | see BB-02 |
| LT | SDSA lifecycle methodology (2024) | reportedly prioritises OSS; *secondary* only, legal form unknown | https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/OSOR%20Lithuania%20factsheet_0.pdf *(secondary)* |
| LV | Regulation 367/2023 (repealed by MK 581) | reportedly OSS-first with justification; *secondary*; survival in MK 581 unverified | *(secondary, OSOR)* |
| AT | Ministerrat 30/13 (Nov 2025), measure 9 | proposal to examine a BVergG preference for European (open-source) solutions of equal quality; not enacted as far as verified | https://www.bundeskanzleramt.gv.at/dam/jcr:25e542d4-887a-44f9-8076-63a6e524e83b/30_13_mrv.pdf |
| SI, FI, LU | strategy or soft law (SI Strategija 2030; FI JHS 169 *secondary*; LU interoperability framework *secondary*) | policy | see country files |

**Evidence required.** Only IT and PT tie the priority to a documented evaluation. DE prescribes no report (EVB-IT 2025 templates make OSS the default for new development contracts, soft-law). EU art. 4(6) requires an equivalence comparison but no template.

**Known weaknesses.** DE: *soll* reading not verified in case law; no oversight; the Bundestag research service (WD 7 – 3000 – 010/26) concludes that a blanket OSS requirement is regularly a product-related restriction under §31(6) VgV, admissible only with documented objective grounds and normally *oder gleichwertig*. PT: OSS is one criterion among several and can be bypassed by a total-cost competition. FR: no comparison mechanism. BG: covers development only; purchase of existing products outside it.

**Lacks it.** BE (low), CY (low), CZ (low), DK (Digst 2025: "no central rules"), EE (low), ES (no OSS-first; open-source declaration is permissive), GR, HR, HU, IE (low), NL (open standards only), PL, RO (low), SK (licence terms instead, BB-07).

**Directive note.** Art. 42(4) of Directive 2014/24/EU bars references to a make, source or trade mark unless justified, with "or equivalent". A priority expressed as functional licence requirements (right to use, study, modify, redistribute; source access) is how DE's research service and SE's Upphandlingsmyndigheten frame lawful practice; it is not settled case law in any file.

---

## BB-04 — Prior opinion or approval gate by a central digital authority

**What it is.** The project or purchase may not start (or be financed) until a central body has reviewed it. The legal question for this project is whether the gate's criteria include reuse, open source or lifecycle cost; most do not.

**Where it exists**

| Country | Body and instrument | Trigger | Effect | Reuse/OSS criterion in the gate? | URL |
|---|---|---|---|---|---|
| PT | ARTE *parecer prévio*, DL 107/2012 arts. 3–6, 8 | State ICT procurement ≥ CCP direct-award threshold | binding, may be conditioned; contract null without it | **yes**: OSS/total-cost for licences (arts. 4-A, 4-B) | https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf |
| LV | VARAM joint opinion, MK 581 pts 40–49 | ICT activities > EUR 140,000 | procurement may not start before approval | **yes**: shared resources, reuse, COTS/open source alternative | https://www.vestnesis.lv/op/2026/189.20 |
| HU | Minister via DKÜ/DMÜ/NHIT, Decree 301/2018 §§4–11; linked to 314/2018 | state IT development and procurement | contract void if circumvented (§5(7)) | **partly**: ÁAK reuse check for application development | https://njt.jog.gov.hu/jogszabaly/2018-301-20-22 |
| SK | MIRRI (*orgán vedenia*), Act 95/2019 §15(2)(i) | large projects > EUR 1m | start only after approval; fines | **partly**: alternatives, reuse (§15(6)(b)), contract terms | https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html |
| FR | DINUM *avis conforme*, Décret 2019-1088 arts. 3, 3 bis (Décret 2026-193) | State projects above cost criteria (arrêté not located); collaboration suites and SaaS on private cloud | binding opinion; silence 30 days = go | **partly**: reuse and pooling; no OSS comparison | https://www.legifrance.gouv.fr/loda/id/JORFTEXT000039281619/ |
| CZ | DIA statement, Act 365/2000 §§3–5, 5c | designated systems (reference interface or ≥5,000 users/yr) | proceed only after favourable statement or Government decision; breach of budgetary discipline | no (architecture, economics) | https://www.zakonyprolidi.cz/cs/2000-365 |
| PL | Komitet do spraw Cyfryzacji, informatyzacja act arts. 17a–17c | > PLN 5m, any value if EU-funded; PLN 15m infrastructure | positive opinion is a condition for carrying out and public financing | no (strategy, architecture, KRI) | https://api.sejm.gov.pl/eli/acts/DU/2026/1241/text/T/D20261241L.pdf |
| DK | Statens It-råd risk assessment, Circular 10064/2025 | state projects ≥ DKK 50m; acquisitions ≥ DKK 70m | no implementation spending before assessment; Finance Committee *aktstykke* ≥ DKK 70m | indirectly (Project Model reuse principle) | https://www.retsinformation.dk/eli/retsinfo/2025/10064/pdf |
| RO | CTE *aviz* at ADR (HG 941/2013 as amended, not read) | IT component > 5m lei excl. VAT | before procurement; binding per ADR practice (unverified) | no (security, interoperability, "neutrality matrix" unread) | https://www.adr.gov.ro/cte |
| GR | *Βεβαίωση συνάφειας* and technical-sheet pre-approval, L 4727/2020 art. 6 | all ICT projects | deemed approval after 20/30 working days | no (alignment with the Digital Transformation Bible) | https://aped.gov.gr/wp-content/uploads/N.4727.pdf |
| IE | DGOU review, Circular 14/2021 | Civil and Public Service digital initiatives | approval before procurement (circular) | unknown (circular not read) | https://www.gov.ie/en/department-of-public-expenditure-infrastructure-public-service-reform-and-digitalisation/circulars/142021-arrangements-for-oversight-of-digital-and-ict-related-initiatives-in-the-civil-and-public-service/ |
| SI | Svet IT *predhodno mnenje*, ministerial decision of 2 Feb 2026 | state administration, ≥ ZJN-3 art. 21 threshold (EUR 40,000) | binding effect not stated | unknown | https://www.gov.si/assets/ministrstva/MDP/DRDRPE/DI/Svet-IT/MDP-Nova-delovna-skupina/Sklep_DS_svetIT.pdf |
| BG | Minister: ex-ante control (ZEU art. 7g) and certification of art. 58a specifications (art. 58b) | above ZOP threshold; in-house and exempted projects | certification of conformity | yes, for development (art. 58a open-source criteria) | https://www.lex.bg/laws/ldoc/2135555445 |
| FI | Ministry of Finance statement, Act 906/2019 §9 (thresholds in Decree 1301/2019) | state agencies, EUR 1m/5m | statement (not approval) | no | https://www.finlex.fi/fi/lainsaadanto/2019/906 |
| HR | Prior consent on register design, ZDII art. 22; ProDII registration art. 12 | state registers and projects | fines from 1 Jan 2027 | no | https://narodne-novine.nn.hr/clanci/sluzbeni/2025_04_72_934.html |
| EE | RIA coordination and RIHA registration | X-Road databases | conditional approval, supervision | not read (RIHA Regulation §5 principles) | https://www.ria.ee/sites/default/files/documents/2022-11/RIHAs-kooskolastamise-ja-registreerimise-kord.pdf |

**Evidence required.** A project file (PT, FR, LV, HU, SK, CZ, PL, DK); in PT, LV and HU it must contain the reuse or OSS reasoning.

**Known weaknesses.** Gate criteria rarely mention reuse or open source; published opinions were not inspected for any country; deemed-approval clauses (GR, FR) weaken the gate; most gates are central-State only (PT, FR, DK, IE, SI, HU), leaving regions and municipalities outside; thresholds sit in implementing acts that were sometimes not located (FR arrêté).

**Lacks it.** AT, BE (low), CY (low), DE (no gate tied to §16a), ES (none identified for general software), IT (no ex-ante body), LT (low), LU (low), MT (low), NL, SE; EU institutions (governance bodies not public).

---

## BB-05 — Mandatory market analysis or consultation above thresholds

**What it is.** Directive 2014/24/EU art. 40 makes preliminary market consultation optional. Some Member States make a market analysis or consultation compulsory, which is the natural place to surface existing, reusable and open-source options.

| Country | Instrument | Duty | URL |
|---|---|---|---|
| FI | 1397/2016 §65(3) (Act 519/2026, from 18 June 2026) | above EUR 10m: market survey *or* assessment of implementation alternatives; procurement report describes preparation (§124(1)(12)); no duty to cancel a single-bid tender if a §65 survey was done (§125(1)) | https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2026/519 |
| HR | ZJN 2016 art. 198 (NN 48/2026); Pravilnik NN 86/2026 arts. 8–15 | market analysis *obvezno* for every procurement; ≥7-day public consultation on draft specifications, criteria and bill of quantities for open/restricted works and high-value supply/service procedures; report on accepted/rejected comments | https://narodne-novine.nn.hr/clanci/sluzbeni/2026_05_48_584.html ; https://narodne-novine.nn.hr/clanci/sluzbeni/full/2026_08_86_1074.html |
| HU | Kbt. 28. §(4)–(6); Gov. Decree 63/2022 §1 | consultation mandatory before open, restricted, negotiated procedures and competitive dialogue; drafts published in EKR ≥14 days before the notice; published summary of comments and reasoned responses | https://njt.jog.gov.hu/jogszabaly/2022-63-20-22 |
| LT | VPĮ art. 27(1)(1) (from 2022) | mandatory if the last comparable purchase in 12 months had zero or one suitable tender; *read via infolex.lt, official text blocked* | https://www.infolex.lt/ta/40606:str27 |
| PL | Pzp art. 83(2)(2) | *rozeznanie rynku* on alternative means and variants as part of the needs analysis (above EU thresholds) | https://eli.gov.pl/api/acts/DU/2026/793/text/T/D20260793L.pdf |
| LV | PIL §18(2.1), §41(12) | voluntary, but a qualifying consultation (≥10 working days, report) avoids mandatory suspension of single-tender procedures | https://likumi.lv/ta/en/en/id/287760 |
| ES | LCSP art. 115 | optional, but if used: prior notice, published reasoned report, and the tender must take results into account or say why not | https://www.boe.es/eli/es/l/2017/11/08/9 |

**Evidence required.** A market-analysis report (HR via EOJN RH module), published consultation and responses (HR, HU, LV), procurement report (FI).

**Known weaknesses.** None of these is software-specific; none requires that open-source or public reusable solutions be within the scope of the survey. FI is new (no case law); HR's consequence of omission before the Državna komisija is unknown; LT text not read on the official register.

**Lacks a duty (optional only, or not read).** Optional: CZ (§33), DE (§28 VgV), DK (§39), IE (Reg. 40), LU (art. 26), SI (art. 64), PT (CCP art. 35-A), MT (secondary), EU institutions (FR 2024/2509 art. 169). Not read: AT, BE, BG, CY, EE, FR, GR, IT, NL, RO, SK. Not located: SE.

---

## BB-06 — Regulated pre-procurement testing of IT systems

**Where it exists.** PT, Código dos Contratos Públicos art. 35-C (DL 177/2026, in force 1 Oct 2026): the buyer may promote or accept free, temporary availability of IT systems for technical, functional, interoperability, security and needs-fit testing; the test is published on the public contracts portal (object, providers, duration up to 30 days, extendable once to 90, environment, data protection, reversibility, no obligation to contract); no consideration to providers, including no use of data for training; a single-operator test needs reasons and reinforced competition safeguards; the test cannot justify a less competitive procedure. Binding (optional tool). https://files.diariodarepublica.pt/gratuitos/1s/2026/09/17200.pdf

**Why it matters here.** It gives open-source and reusable solutions (which can be installed without a contract) and proprietary ones a common, published proof-of-concept stage before specifications are written.

**Known weaknesses.** Interaction with the ARTE opinion is unknown; no practice yet.

**Lacks it.** All other files (not identified). The methodology module "technical testing" in `i18n/en.json` cites only Portugal.

---

## BB-07 — Mandatory licence, IP and source-code terms in contracts

| Country | Instrument | Content | Force | URL |
|---|---|---|---|---|
| SK | Act 95/2019 §15(2)(g) | contract terms accepted only if use of the system, documentation and source code is not limited; competitive choice of a support supplier from an open circle; licensing to any other public body; *správca* exercises copyright; third-party software only with consent; data belong to the *správca*; supplier cooperates on change of supplier | binding; fines EUR 1,000–150,000 (§29(2)) | https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html |
| BG | ZEU art. 58a(1)(a)–(c) | developed/upgraded programs meet open-source criteria; all rights, source code, interface and database design to the authority; development in the state repository | binding; fines (art. 63); certification (art. 58b) | https://www.lex.bg/laws/ldoc/2135555445 |
| GR | L 4727/2020 art. 88(2) | software-development contracts deliver source code and documentation (entered in the registry) with rights to study, adapt, improve and publish | binding; derogations for mission, state secrets, IP | https://aped.gov.gr/wp-content/uploads/N.4727.pdf |
| IT | CAD art. 69(2) | tender documents provide that the administration holds all rights in software developed for it, unless excessively burdensome | binding | https://docs.italia.it/italia/piano-triennale-ict/codice-amministrazione-digitale-docs/it/stabile/_rst/capo_VI-articolo_69.html |
| ES | RD 4/2010 (ENI) art. 16 as rewritten by RD 203/2021 | licensing without consideration by default; open licences with the four freedoms; EUPL sought; specifications for new applications secure full IP and reusability | binding regulation | https://www.boe.es/eli/es/rd/2021/03/30/203 |
| LV | MK 581 Annex 1 pt 2; Annex 2 §4 | custom-developed software published in a code repository; licence (MIT, EUPL, GPL, other) or justification for not publishing | binding regulation | https://www.vestnesis.lv/op/2026/189.20 |
| DE | EVB-IT (2025 revision, 8 contract types) | OSS as standard for new development contracts; publication on OpenCoDE and SBOM as options | soft-law (model contracts) | https://www.it-planungsrat.de/fileadmin/beschluesse/2025/Beschluss_2025_48_EVB-IT_%C3%9Cbersicht_Anpassungen.pdf |
| FI | JIT 2015 open-source special terms | source published within 30 days of delivery (*secondary*) | soft-law | *(secondary, OSOR)* |
| SI | MJU *Smernice* 2017 §2.5 | buyer owns source code of own development; open standards | soft-law | https://www.gov.si/assets/ministrstva/MDP/DI/Smernice_JN_IT-v2.pdf.pdf |

**Directive note.** Art. 42(1) of Directive 2014/24/EU allows technical specifications to state whether transfer of intellectual property rights is required; SI (ZJN-3 art. 68(2)), DE (§31(4) VgV) and IE (Reg. 42(3)) transpose it. These blocks turn that option into a default.

**Known weaknesses.** No file reports enforcement data; BG's rule bites only on development; GR's registry operation unverified.

**Lacks it (no mandatory terms identified).** AT, BE (low), CY (low), CZ (low; explicitly "no rule on software ownership" found), DK, EE (low), FI (soft only), FR, HR, HU (not traced), IE (low), LT (low), LU (low), MT (low), NL, PL, PT, RO (low), SE, EU institutions.

---

## BB-08 — Duty or power to publish and share publicly funded code

| Country | Instrument | Force | URL |
|---|---|---|---|
| IT | CAD art. 69(1), (2-bis): source code and documentation of software built to public specifications published under an open licence on platforms set by AgID; exceptions for public order, security, defence, elections | binding duty | https://docs.italia.it/italia/piano-triennale-ict/codice-amministrazione-digitale-docs/it/stabile/_rst/capo_VI-articolo_69.html |
| LV | MK 581 Annex 1 pt 2, pts 56, 58 | binding duty, justified exceptions | https://www.vestnesis.lv/op/2026/189.20 |
| BG | ZEU art. 58a(1)(c), art. 7e(2) register | binding | https://www.lex.bg/laws/ldoc/2135555445 |
| ES | L 40/2015 art. 157(1)–(2): share on request with other administrations; *may* declare open source | binding sharing on request; permissive OSS | https://www.boe.es/eli/es/l/2015/10/01/40 |
| EE | Riigivaraseadus amendment (in force 1 June 2021) | not read; "may or must" open | https://www.riigiteataja.ee/akt/122052021002 |
| EU | Reg. 2024/903 art. 4(1) (share interoperability solutions on request), art. 8(4) (EUPL on portals); Commission Decision C(2021) 8759 (Commission *may* release, EUPL) | binding (IEA, scope-limited); discretionary (Decision) | https://eur-lex.europa.eu/eli/reg/2024/903/oj ; https://www.boe.es/doue/2021/495/Y00001-00005.pdf |
| LT, MT, NL | SDSA methodology (*secondary*); GMICT P 0097 EUPL (*unread*); *open, tenzij* (Kamerbrief 2020, not read) | policy | see country files |

**Weakness.** Outbound publication only helps pre-market evaluation if catalogues are searched (BB-02, BB-09).

---

## BB-09 — Reuse catalogue or register with legal effect

| Country | Catalogue | Legal effect | URL |
|---|---|---|---|
| ES | AGE general directory, Centro de Transferencia de Tecnología (RD 203/2021, art. 17 ENI as rewritten; art. 64) | consultation mandatory before acquiring, developing or maintaining; entries include licence conditions and reuse costs | https://www.boe.es/eli/es/rd/2021/03/30/203 |
| HU | Állami Alkalmazás-katalógus (314/2018) | consultation mandatory (§14); applications not in the ÁAK may not be installed on state infrastructure (§11(3)); closed register | https://njt.jog.gov.hu/jogszabaly/2018-314-20-22 |
| IT | Developers Italia (CAD art. 69(2-bis); AgID guidelines; replaces the repealed art. 70 catalogue) | search platform of the art. 68 path; publication platform of art. 69 | https://docs.italia.it/italia/developers-italia/lg-acquisizione-e-riuso-software-per-pa-docs/it/stabile/acquisizione-software/valutazione-comparativa.html |
| LV | VIRSIS (MK 581) | registration before implementation; repository and version recorded | https://www.vestnesis.lv/op/2026/189.20 |
| GR | Registry of public-sector ICT and software (L 4727/2020 art. 88(1)) | source code of contracted software entered; operation unverified | https://aped.gov.gr/wp-content/uploads/N.4727.pdf |
| BG | Register of information resources (ZEU art. 7e(2)) | Art. 58a projects registered within one month of deployment | https://www.lex.bg/laws/ldoc/2135555445 |
| HR | ProDII (ZDII art. 12) | all state information-infrastructure projects registered within 30 days; public overview | https://narodne-novine.nn.hr/clanci/sluzbeni/2025_04_72_934.html |
| EE | RIHA (AvTS, Gov. Reg. 58/2008); Koodivaramu (practice) | registration and coordination of databases | https://www.ria.ee/sites/default/files/documents/2022-11/RIHAs-kooskolastamise-ja-registreerimise-kord.pdf |

**Weakness.** Only ES and HU make *consulting* the catalogue a legal precondition; elsewhere the register records projects but does not oblige anyone to look before buying. The software catalogue side (coverage, federation) is studied by the EU Reuse Software Catalogue project, not here.

---

## BB-10 — Lifecycle cost, exit and lock-in rules

| Country | Instrument | Content | URL |
|---|---|---|---|
| IT | CAD art. 68(1-bis); AgID guidelines | total cost (purchase, implementation, maintenance, support); TCO over an adequate window including migration cost; open formats and interfaces | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art68 |
| LV | MK 581 pts 20, 37, 39 | ≥7-year fact-based analysis; refusal of a shared resource only for materially higher utility or lower lifecycle cost; principle of reducing supplier dependence | https://www.vestnesis.lv/op/2026/189.20 |
| SK | Act 95/2019 §15(2)(g), (h) | open-circle support supplier, supplier cooperation on change of supplier, data ownership; delivery in increments | https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html |
| PT | DL 107/2012 art. 4-B; CCP art. 35-C | competition on total cost of use; reversibility in test periods | https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf |
| EU / all | Directive 2014/24/EU arts. 67(2), 68 (transposed, e.g. IE S.I. 284/2016 Regs. 67–68) | life-cycle costing available as award method; optional | https://www.irishstatutebook.ie/eli/2016/si/284/made/en/print |
| SI, AT | MJU *Smernice* 2017 §2.5 (lock-in, soft); Ministerrat 2025 measure 9 (sovereignty criterion, proposal) | soft / proposal | see country files |

**Weakness.** Lifecycle cost appears mostly at award stage (Directive art. 68), after the solution type has been chosen; only IT, LV and PT apply it to the choice between solution types. Exit costs are explicit only in IT (migration) and SK (change of supplier).

**Lacks it at pre-market stage.** All others.

---

## BB-11 — Open standards and interoperability tests

| Country | Instrument | Content and force | URL |
|---|---|---|---|
| NL | Forum Standaardisatie list; *Instructie Rijksdienst* (central government), *bestuursafspraken* (municipalities, provinces, water boards) | relevant listed open standards for ICT purchases from EUR 50,000, deviation explained in the annual report (*pas toe of leg uit*); no sanctions; annual Monitor | https://www.forumstandaardisatie.nl/publicaties/lijst-verplichte-open-standaarden |
| EU | Reg. 2024/903 art. 3 | interoperability assessment, published report, before new binding requirements affecting trans-European digital public services (from 12 Jan 2025) | https://eur-lex.europa.eu/eli/reg/2024/903/oj |
| PL | KRI (Dz.U. 2024 poz. 773) §§3–4; informatyzacja art. 12n (from 23 Feb 2027, noted) | technological neutrality; national interoperability assessment before changes to systems or registries | https://eli.gov.pl/api/acts/DU/2024/773/text.html |
| RO | Law 242/2022 arts. 5, 15(3), 22 | reuse and no-imposed-technology principles; interoperability framework binds central and local bodies; fines | https://legislatie.just.ro/Public/DetaliiDocumentAfis/257856 |
| FI | Act 906/2019 §5(3), §9 | impact assessment of information-management changes; Ministry of Finance statement for state agencies | https://www.finlex.fi/fi/lainsaadanto/2019/906 |
| DE, IT, BG | EGovG §16a (open standards); CAD art. 68(1-bis) (open formats/interfaces); ZEU art. 58a(2) (open interfaces) | binding | see BB-03 |

**Weakness.** Open standards are distinct from open source (the NL Handreiking itself says so); a standards test does not by itself bring reuse or OSS options into the comparison.

---

## BB-12 — Transparency of the evaluation

| Country | What is published | URL |
|---|---|---|
| SK | the justification against alternatives and of the procurement approach (§15(2)(f)) | https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html |
| PT | ARTE opinions and evaluation methodologies (DL 107/2012 art. 9); test periods on the procurement portal (CCP art. 35-C) | https://files.diariodarepublica.pt/1s/2026/02/02900/0000200006.pdf |
| HU | consultation drafts and a summary of comments with reasons for rejection (63/2022 §1) | https://njt.jog.gov.hu/jogszabaly/2022-63-20-22 |
| HR | consultation report on accepted/rejected comments (ZJN art. 198(4); Pravilnik art. 15); ProDII project overview | https://narodne-novine.nn.hr/clanci/sluzbeni/full/2026_08_86_1074.html |
| ES | reasoned market-consultation report (LCSP art. 115); reuse-search conclusions in the contracting file (RD 203/2021 art. 64(5); file, not necessarily published) | https://www.boe.es/eli/es/l/2017/11/08/9 |
| FI | procurement report describing preparation (§124(1)(12)) | https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2026/519 |
| SI | register of Svet IT opinions (spreadsheet, not opened) | https://www.gov.si/zbirke/delovna-telesa/svet-za-razvoj-informatike/ |
| DK | Statens It-råd status reports (not opened) | https://www.retsinformation.dk/eli/retsinfo/2025/10064/pdf |
| NL | deviations in the annual report; Monitor Open Standaarden | https://www.forumstandaardisatie.nl/publicaties/handreiking-inkoop-2021 |
| EU | interoperability-assessment reports (IEA art. 3(2)) | https://eur-lex.europa.eu/eli/reg/2024/903/oj |

**Weakness.** The *content* of the software choice is published only in SK (and, indirectly, PT opinions). IT's art. 68 assessment, ES's non-reuse justification and DE's §16a reasoning have no publication duty identified. No file located a published assessment in practice.

---

## BB-13 — Sanctions and legal consequences

| Country | Consequence | URL |
|---|---|---|
| PT | contract null without notification or positive opinion; liability of deciding officials (DL 107/2012 art. 8, original text; preserved per DL 33/2026 preamble) | https://files.diariodarepublica.pt/gratuitos/1s/2012/05/09700.pdf |
| HU | contract void (*semmis*) if 301/2018 is circumvented (§5(7)) | https://njt.jog.gov.hu/jogszabaly/2018-301-20-22 |
| SK | fines EUR 10,000–250,000 for starting without approval; EUR 1,000–150,000 for breaching justification and contract-term duties (§29(2)) | https://static.slov-lex.sk/static/SK/ZZ/2019/95/20260430.print.html |
| CZ | breach of budgetary discipline (§5c(3)); remedial measures, fines | https://www.zakonyprolidi.cz/cs/2000-365 |
| PL | no implementation and no public financing without positive opinion (art. 17b(1)) | https://api.sejm.gov.pl/eli/acts/DU/2026/1241/text/T/D20261241L.pdf |
| LV | procurement may not start (pt 49); VARAM checks and corrective actions (pts 52–54) | https://www.vestnesis.lv/op/2026/189.20 |
| BG | administrative fines for breaching art. 58a (art. 63) | https://www.lex.bg/laws/ldoc/2135555445 |
| HR | fines EUR 500–3,000 for not registering projects or not obtaining consent (ZDII art. 33, from 2027) | https://narodne-novine.nn.hr/clanci/sluzbeni/2025_04_72_934.html |
| RO | fines under Law 242/2022 art. 22; CTE may refuse approvals | https://legislatie.just.ro/Public/DetaliiDocumentAfis/257856 |
| DK | no implementation spending before risk assessment (Circular §4(2)) | https://www.retsinformation.dk/eli/retsinfo/2025/10064/pdf |

**Weakness.** The strongest sanctions attach to *gates* (BB-04), not to the substance of a reuse or OSS assessment. The two most developed substantive duties (IT art. 68, ES art. 157) have no specific sanction identified, and no case law or audit was found for either.

**No specific consequence identified.** AT, BE, CY, DE, EE, ES, FI (general remedies), FR (sanction for ignoring the *avis* not identified), GR (deemed approval), IE, IT (art. 18-bis CAD unread), LT, LU, MT, NL (explicitly no enforcement), SE, SI.

---

## Directive 2014/24/EU: compatibility screen used in all country files

Every proposal in this folder is screened against these provisions. Text consulted on 2026-12-15 in the legislation.gov.uk reproduction of the Official Journal text (https://www.legislation.gov.uk/eudr/2014/24/contents), because EUR-Lex (data.json `EU1`, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02014L0024-20240101) returned an empty page to automated access, as recorded in `countries/EU.json`. Re-check against EUR-Lex before publication.

| Article | Relevance | Screen applied |
|---|---|---|
| 12(1), 12(4) | in-house awards (control similar to own departments, >80 % of activities for the controlling authority, no direct private capital) and cooperation between contracting authorities (shared public-service objectives, solely public-interest, <20 % on the open market) fall outside the Directive | reuse of another administration's software through a cooperation agreement can fall under art. 12(4) if its conditions are met; a reuse-first rule must not be used to award to an in-house company that fails art. 12(1) |
| 40, 41 | preliminary market consultation optional; measures against distortion when a candidate was involved | making consultation mandatory nationally is compatible (FI, HR, HU, LT do it); its output must not be a specification fitting one consulted supplier (ES LCSP art. 115 wording) |
| 42(1) | specifications may cover the life-cycle and may state whether transfer of IP rights is required | contract-term blocks (BB-07) and lifecycle blocks (BB-10) rest here |
| 42(2)–(4) | equal access; performance/functional requirements or standards; no make, source, trade mark or patent unless justified, with "or equivalent" | OSS priority must be expressed as functional licence and source-access requirements, justified and documented, not as a named product; working assumption, not supported by case law in any file: the choice of solution type *before* the tender (an internal decision, e.g. to reuse or develop in-house) is not itself a technical specification, but the specification that follows must stay neutral |
| 67(2), 68 | MEAT via cost-effectiveness such as life-cycle costing | exit and migration costs can enter award criteria if linked to the subject matter |

Interoperable Europe Act (Reg. (EU) 2024/903) links, from `countries/EU.json`: art. 3 (interoperability assessment, from 12 Jan 2025), art. 4(1) (sharing of interoperability solutions on request), art. 4(6) (priority to non-restrictively-licensed interoperability solutions where equivalent), art. 8(4) (EUPL on portals hosting open-source solutions).
