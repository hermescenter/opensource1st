# Editorial outreach: venues and article pipeline

Issue [#14](https://github.com/hermescenter/opensource1st/issues/14). Rules: [RULES.md](RULES.md) (binding). Complements the mailing plan in `docs/OUTREACH-PLAN.md`.

## Venue records (`venues/<group>.jsonl`, one JSON object per line)

Organisation level only: no personal names, no e-mail addresses (those go to `~/outreach-private/editorial/contacts.jsonl`).

| Field | Meaning |
|---|---|
| `id` | `cc-slug`, e.g. `it-federalismi` (`eu-` for EU-level / cross-border) |
| `country` | ISO code, `EU` for cross-border |
| `name`, `url` | venue name and home page |
| `publisher` | organisation (university, association, publisher, bar, public body) |
| `type` | `law-journal` (peer-reviewed), `law-review` (edited), `law-blog`, `practitioner-portal`, `news-portal`, `association-bulletin`, `public-body-portal`, `newsletter` |
| `languages` | languages it publishes in |
| `topics` | among `administrative-law`, `public-procurement`, `digital-law`, `e-government`, `eu-law`, `open-source`, `competition`, `public-finance` |
| `accepts_contributions` | `yes` (explicit guest/author page or call), `on-request` (pitch to editors), `invited-only`, `no`, `unclear` |
| `submission_route` | `form:<url>`, `email` (address in the private registry), `call:<url>`, `editor-pitch`, `platform:<url>` (e.g. OJS) |
| `guidelines_url` | author guidelines page, if any |
| `review` | `peer-review`, `editorial`, `none`, `unknown` |
| `format` | typical length and form (e.g. "op-ed 800–1,200 words", "article 6,000–10,000 words with footnotes") |
| `ai_policy` | what the venue says about AI-assisted writing (quote or `none-found`) |
| `exclusivity` | `exclusive`, `non-exclusive`, `unknown` |
| `open_access` | `yes`, `no`, `partial` |
| `audience` | who reads it (lawyers, procurement officers, academics, IT managers in public administration…) |
| `reach` | evidence of reach if public (frequency, indexing in national legal databases, social following, ranking lists) |
| `fit` | 1–5: how well an article on pre-market software evaluation / open-source in procurement fits |
| `angle` | the article idea that would fit this venue (one sentence) |
| `evidence` | URLs opened to establish the above |
| `checked` | date |
| `notes` | anything else (paywall, fees, language constraints, access blocked) |

## Pipeline

1. **Scouting** (agents, by country group) → `venues/*.jsonl`.
2. **Shortlist** per country: `VENUES.md` (generated), best 2–5 venues by fit and reach.
3. **Pitch** (query letter, venue language) — Fabio approves → sent through the venue's route; status in the private tracker.
4. **Draft** in `~/outreach-private/editorial/<id>/` following RULES.md; figures built from repo data (`outreach/editorial/figures/`).
5. **Fact-check** against `countries/XX.json`, `data.json` and the primary texts.
6. **Review**: native speaker, then a lawyer of the jurisdiction when available.
7. **Fabio's OK** → submit.
8. **Publish** → `PUBLISHED.md` and the site's coverage list; feedback into the country analysis.
