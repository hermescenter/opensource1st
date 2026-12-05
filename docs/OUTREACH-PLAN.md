# Outreach plan: organisations, researchers and lawyers (draft, to refine before execution)

Goal: invite European organisations, research units, lawyers and public-sector open-source offices to **use, verify and extend** the comparative analysis (`countries/*.json`, translations, new jurisdictions), in support of EU-wide coherence on open source and digital sovereignty. Target: thousands of organisations and units, tracked as contacts with a record of when and how each was approached.

## 1. Two separate stores (privacy by design)

| Store | Content | Where | Public? |
|---|---|---|---|
| **Directory of organisations** | name, country, type, official website, topic fit, why relevant, source URL | `outreach/directory.csv` in this repo | **Yes** (organisations only, no personal data, no e-mail addresses) |
| **Contact registry** | e-mail addresses, contact person (only if publicly listed professional role), status (`found`, `queued`, `sent`, `bounced`, `replied`, `unsubscribed`), dates, legal basis | outside the repo, on the server, owner-only permissions (`chmod 600`), encrypted backup | **Never** |

Addresses never enter git, the site, logs of PRs, or LLM prompts.

## 2. Who to find (categories, with the kind of source)

1. **Open-source and public-sector software bodies:** national OSPOs and digital agencies (e.g. AgID/Developers Italia, ZenDiS, DINUM, ARTE, Digg), Interoperable Europe / OSOR community, OSPO Alliance, Digital Public Goods Alliance. Source: official sites, OSOR country pages.
2. **Civil society and foundations:** FSFE (Public Money Public Code), OpenForum Europe, NLnet, OW2, Eclipse Foundation Europe, Linux Foundation Europe, EDRi, COMMUNIA, Wikimedia Europe. Source: their public contact/press pages.
3. **Procurement law research:** university chairs and centres on public procurement and digital law; editors and authors of procurement-law journals; networks such as SIGMA. Source: faculty pages, journal masthead, ORCID/OpenAlex affiliations (institutional contact, not private mail).
4. **Lawyers:** bars and law-society technology committees, procurement and IT-law practice groups (organisation-level contacts).
5. **Public buyers and audit bodies:** central purchasing bodies, national audit courts, ombudsmen, standardisation bodies. Source: official directories.
6. **EU level:** Commission DG DIGIT / CNECT units, Parliament and Council secretariats' IT units, EU agencies, EU institutional networks.

Per country: at least 10 organisations in each of the 27 states (directory first, contacts second).

## 3. Legal frame (to confirm with Hermes Center's data-protection adviser before any sending)

- Sender is an Italian association: GDPR + Italian *Codice Privacy* + Garante rules apply to everyone we write to; recipients' national ePrivacy rules apply too.
- Unsolicited e-mail rules differ sharply by country. **Germany and Austria** require prior consent even for most B2B e-mail; **Italy** requires consent for natural persons; France, the Netherlands, Belgium, Nordics allow professional addresses with an easy opt-out. A single EU-wide cold mailing to thousands is therefore **not safe as one blast**.
- Safer design: (a) organisation-level role addresses and publicly listed professional contacts only; (b) per-country rules (DE/AT: no mass e-mail, use contact forms, LinkedIn, partner networks, events); (c) every message identifies the sender, states the source of the address, links a privacy notice and has a one-click unsubscribe; (d) a suppression list honoured forever; (e) data kept minimal and deleted after the campaign window unless the person engages.
- We state in the message that we are **recording that we contacted them** (as requested) and why; recipients can ask for erasure.
- Publish a short privacy notice page on the site before the first message.

## 4. Technical sending (deliverability)

- Do **not** send thousands from a personal or the main mailbox: one spam burst can blacklist `hermescenter.org` for everything else. Use a dedicated sender subdomain (e.g. `research.hermescenter.org`) or a transactional/mailing provider in the EU, with SPF, DKIM, DMARC and `List-Unsubscribe` one-click headers.
- Warm up: start with 50 to 100 a day, grow gradually; watch bounces and complaints; stop at >2% bounces.
- Access model: I do **not** need your mailbox. Give me, at most, **send-only credentials** (SMTP/API key for the dedicated sender) kept on the server outside the repo. Replies go to a shared inbox that you or a human reads; I can summarise them if you forward them.
- Each batch is approved by you before it goes out (draft, 5 test recipients, then wave 1).

## 5. Message (to write once the above is confirmed)

Short, in the recipient's language where possible (24 versions of one template, human-reviewed): who we are, what the project is (link in their language), the specific ask (check your country's page, add sources, translate, co-author a jurisdiction), how to contribute (GitHub, Telegram, e-mail reply), how to opt out.

## 6. Work plan (token-aware: weekly budget is limited)

1. This week: nothing heavy. Decisions below.
2. Week 1 (weekend): privacy notice + opt-out page, directory schema, first 300 organisations for 5 pilot countries, template in 3 languages, deliverability setup.
3. Weeks 2 to 4: grow the directory country by country (in batches, agents in parallel), pilot send, measure replies, refine.
4. Then waves by country, respecting the country rules above.

## Decisions needed from Hermes Center

1. Confirm the legal approach per country (or involve the DPO/lawyer) before any message.
2. Sender identity and address (suggest `research@` on a dedicated subdomain), who reads replies.
3. Mailing tool: self-hosted (e.g. Listmonk on the server) or an EU provider.
4. Whether to also use LinkedIn and newsletters of partner networks (recommended for DE/AT).
