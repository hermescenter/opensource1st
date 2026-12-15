# Proposed patch for countries/EU.json (not applied)

Reason: the 2026 procurement reform and the CADA proposal are pending EU legislation directly relevant to the EU file. This closes open question 4 ("Read the CADA proposal … and any proposal to revise the public procurement directives"). Sources read 2026-12-15 (see `sources.json`).

## 1. Add two instruments (status "pending")

```json
{
  "id": "EU-PPA-2026-590",
  "title": "Proposal for a Public Procurement Act (Regulation on public contracts and concessions), Arts. 1, 30, 31, 47, 59, 61-64, 66, 73-74, 80-82, 88-89, 98-99, 106, 131-132",
  "citation": "COM(2026) 590 final, 2026/0265(COD), Brussels, 9.9.2026",
  "type": "regulation",
  "binding": "binding",
  "status": "pending",
  "in_force_from": null,
  "url": "https://single-market-economy.ec.europa.eu/document/download/59557310-3af0-426d-b6b6-0357b650065f_en?filename=Proposal+for+a+Regulation+-+Public+Procurement+Act.pdf",
  "official_language": "en",
  "consulted": "2026-12-15",
  "provision": "Proposed directly applicable regulation repealing Directives 2014/23, 2014/24 and 2014/25 (Art. 146); applies two years after entry into force (Art. 149). Market consultation optional but must be announced; taking part is not 'preparation' (Arts. 30, 95(1)). Specifications functional by default, brand-neutral, duty to consider variants (Arts. 88(3)-(6), 89); no express reference to ICT technical specifications under Reg. 1025/2012 Arts. 13-14 (contrast Dir. 2014/24 Annex VII point 4). Open source only as an optional innovation objective and technique ('consider the purchase of open-source solutions', Arts. 59(b), 61(1)(b)) and for the Commission eProcurement platform (Art. 132(2)). Default non-exclusive licence limited to the buyer's continued use, including third-party maintenance (Art. 63); supplier keeps pre-existing IP 'including software components' (Art. 64(1)) and, in the innovation procedure, foreground IP unless overriding public interest such as preventing technological lock-in (Art. 64(4)). Direct award for technical exclusivity barred where attributable to the design of a prior procurement (Art. 47(a)(ii)). Optional EU-preference tools based on origin (Arts. 70-77); security risk factors include ownership/control and exposure to third-country law (Art. 66(3)(b)); eProcurement providers must be EEA-owned and store data in the EEA (Art. 131(4)). Preserves internal organisation and budgetary control (Art. 1(3)) and in-house and public-public cooperation (Arts. 80-82; Art. 80(5) allows stricter national rules). Not addressed to EU institutions, which stay under the Financial Regulation; Art. 9(6) lets national buyers use EU bodies as central purchasing bodies. EUR-Lex blocked on 2026-12-15; annexes not read."
},
{
  "id": "EU-CADA-2026-502",
  "title": "Proposal for a Cloud and AI Development Act, Arts. 29-30, 32, 37-44",
  "citation": "COM(2026) 502 final, 2026/0138(COD), Brussels, 3.6.2026",
  "type": "regulation",
  "binding": "binding",
  "status": "pending",
  "in_force_from": null,
  "url": "https://ec.europa.eu/newsroom/dae/redirection/document/129111",
  "official_language": "en",
  "consulted": "2026-12-15",
  "provision": "Union entities and Member States carry out risk assessments of public-sector cloud use and procure cloud services with the matching Union assurance level, migrating within 12 months where required and considering multi-vendor strategies (Arts. 29-30). Mandatory, ancillary 'Union added value' non-price criteria for innovative cloud and AI (Art. 32). Art. 41 'open source first': the Union and Member States 'shall take the necessary measures to encourage' Union entities and public sector bodies to use and reuse open standards and open-source components, taking into account functionality, security, total cost and other duly justified objective criteria. Art. 42: software released by Union entities or public bodies under an open-source licence must go through a catalogue connected to the EU OSS Catalogue (Art. 43, hosted on the Interoperable Europe portal); Art. 44 OSPO Network. Commission procurement activities (Arts. 37-40). Refers to Dir. 2014/24/EU, which COM(2026) 590 would repeal. EP: ITRE/IMCO joint, awaiting committee decision (OEIL, 2026-12-15)."
}
```

## 2. Replace the last two sentences of `analysis.interplay_with_procurement_law` with

> "COM(2026) 503 links its tender guidelines to 'the upcoming review of the public procurement rules'. That review is the Public Procurement Act proposal COM(2026) 590 (9.9.2026, 2026/0265(COD), pending). It would replace Directive 2014/24 with a regulation but contains no open-source priority or reuse-first duty. Open source appears only as an optional innovation technique (Arts. 59(b), 61(1)(b)), and the default IPR rules (Arts. 63-64) limit what buyers can later share. The binding open-source priority at EU level therefore remains Interoperable Europe Act Art. 4(6), plus, if adopted, CADA Art. 41 (COM(2026) 502), which the PPA does not cross-reference. See analyses/eu-procurement-reform-2026/analysis.md."

## 3. Replace open question 4 with

> "Follow 2026/0265(COD) (Public Procurement Act) and 2026/0138(COD) (CADA): read the PPA annexes and impact assessment SWD(2026) 590/591; confirm on EUR-Lex (blocked 2026-12-15); track amendments to Arts. 59, 61, 63-64, 88 and 99 and any cross-reference to Interoperable Europe Act Art. 4(6); verify the Council outcome of 3.12.2026."

## 4. Append to `summary`

> "A Public Procurement Act proposal (COM(2026) 590, pending) would replace the procurement directives with a regulation but adds no open-source priority, so the CADA proposal (COM(2026) 502, Art. 41) is the pending EU-level 'open source first' instrument."

## 5. Add to `new_sources`

```json
{"id": "EU11", "type": "Legislation", "title": "Proposal for a Public Procurement Act, COM(2026) 590 final, 2026/0265(COD)", "url": "https://single-market-economy.ec.europa.eu/document/download/59557310-3af0-426d-b6b6-0357b650065f_en?filename=Proposal+for+a+Regulation+-+Public+Procurement+Act.pdf", "consulted": "2026-12-15"},
{"id": "EU12", "type": "Legislation", "title": "Proposal for a Cloud and AI Development Act, COM(2026) 502 final, 2026/0138(COD)", "url": "https://ec.europa.eu/newsroom/dae/redirection/document/129111", "consulted": "2026-12-15"},
{"id": "EU13", "type": "Other", "title": "EP Legislative Observatory, procedure 2026/0265(COD)", "url": "https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026/0265(COD)", "consulted": "2026-12-15"}
```

Leave `last_verified` and `confidence` unchanged until a human reviewer accepts the patch. Run `python3 scripts/check_countries.py` to confirm that "pending" status and `in_force_from: null` pass the schema.
