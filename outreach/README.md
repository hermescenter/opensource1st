# Outreach directory (organisations only)

`directory.csv`: organisations in EU/EEA countries relevant to comparative research on open source in public procurement (universities, research institutes, public bodies, think tanks, standards bodies, bar associations, audit institutions…). **No personal data and no e-mail addresses are published here.**

| Column | Meaning |
|---|---|
| name, country, type, website | as published by the source; `website` is the organisation's official site |
| ror, openalex_id | persistent identifiers where available |
| relevant_works / relevant_authors / relevance | how many publications (2012–) on public procurement + open source / software reuse / digital sovereignty / vendor lock-in involve the organisation; higher = more relevant |
| source, collected | provenance and date |

Sources: OpenAlex (CC0) and Wikidata (CC0). Rebuild: `python3 outreach/build_directory.py works|orgs|wikidata`.

## People (private, never in this repository)

The same script builds a **private** register of researchers who published on these topics (name, ORCID, affiliation, relevant works) and of contact data that the person **made public in their ORCID record** (e-mail, personal web pages). It lives outside the repository in a directory readable only by its owner, with provenance and collection date per record, to be used only for the one-off invitation described in `docs/OUTREACH-PLAN.md` (legal basis, opt-out, erasure on request, retention limits).

## Not yet covered (next sources)

EU Transparency Register (open data), public buyers (TED / national portals), open-source programme offices (OSPOs) and foundations, national bar associations (Wikidata coverage is thin), digital agencies, standardisation bodies per country.

## Additional source

`transparency_register.py` adds organisations from the EU Transparency Register open-data export (public bodies, NGOs, think tanks, associations, law firms; companies only if their stated goals mention software/digital/procurement). Organisations only, no personal data.
