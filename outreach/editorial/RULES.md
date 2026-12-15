# Editorial rules for articles about Open Source First

These rules are binding for every article, pitch and op-ed proposed to a third-party venue (issue [#14](https://github.com/hermescenter/opensource1st/issues/14)). The readers are lawyers, judges, public procurement officers and legal scholars: if a text would not survive the scrutiny of a careful administrative lawyer, it does not go out.

## 1. Written for a jurist

- **Substance before promotion.** Each article makes a legal argument or reports a finding a jurist can use: what the rule says, where it is (instrument, article, paragraph, ELI/ECLI or official-journal reference), how binding it is, how it compares with the other Member States, what remains unclear. The project is the source, not the subject; it is introduced in one or two sentences and in the closing note.
- **Primary sources, precisely cited.** Every legal statement links to the official text (official journal, national legislation portal, EUR-Lex, court database) with article numbers; secondary sources only as such. Follow the venue's citation style (footnotes, author-date, inline links).
- **National legal vocabulary.** Use the terms of art of the country's legal system and language (e.g. *valutazione comparativa*, *Wirtschaftlichkeitsuntersuchung*, *consultation préalable du marché*), not translations from English.
- **Honest about limits.** Say when an analysis is preliminary, agent-drafted or not yet reviewed by a national lawyer; "no equivalent identified" is a research gap, not proof of absence; categories A–E describe the character of a rule, not a ranking.
- **Neutral.** No vendors or products; no advocacy dressed as analysis. The name "Open Source First" is explained, not argued: the research question is whether and how buyers must evaluate existing, reusable and open-source options before buying.
- **Facts traceable.** Every fact comes from `countries/XX.json`, `data.json` or a source opened for the article, with its `last_verified` date checked; numbers are recomputed for the article, not copied from an older text.

## 2. Not a template ("no slop")

An article that reads like it was produced in bulk damages the project and the venue's trust. Each text is written for one venue and one readership.

- One venue, one angle: a different thesis, structure and examples for each venue. **Never** the same text, translated or reshuffled, in two venues (also because most venues require originality/exclusivity).
- Open with the legal problem or a concrete case (a ruling, an audit finding, a tender), not with generic context ("In today's digital world…", "Digital sovereignty is more important than ever…").
- Prose, not slides: paragraphs that argue; lists only where the content is a list (e.g. the steps an authority must document).
- Banned patterns: hype words (*crucial, pivotal, game-changer, landscape, delve, robust, seamless, unlock, leverage*), rhetorical triads, rhetorical questions as section openers, "not only… but also" chains, closing sermons, empty summaries of what was just said, overuse of em-dashes and bold.
- Length, register and structure follow the venue's guidelines and its published articles (read at least three before drafting).
- Read aloud test: a native-speaking lawyer must find nothing that sounds machine-written or translated.

## 3. Visuals (at least one, original, sourced)

Every article carries at least one original visual that adds information, not decoration:

- comparative map or matrix of the Member States (category, binding force), with the country of the venue highlighted;
- timeline of the national rule (adoption, amendments, guidelines, case law);
- flow diagram of what a contracting authority must do and document before buying software;
- table comparing the national rule with two or three neighbours or with EU law.

Requirements: built from the project data (script or SVG in the repo, reproducible), caption with source and date, CC BY 4.0, alt text, colour-blind-safe palette, legible in print and at phone width, in the venue's language, in the format the venue asks for (PNG/SVG/PDF, resolution).

## 4. Language and review

- Written in the venue's language from the start (not translated from English), or in English for international venues.
- **Human review is mandatory before any pitch or submission:** a native speaker for the language and, for the legal content, a lawyer of that jurisdiction when available (otherwise the text says the analysis is preliminary and invites review).
- Byline: human authors decided by Hermes Center. AI assistance is disclosed as each venue's AI policy requires (the venue record has `ai_policy`); where a venue forbids AI-assisted writing, we either do not submit there or the text is written by the human author.

## 5. Process and ethics

- **Nothing is sent to a venue without Fabio's explicit OK** (per pitch and per submission).
- Drafts stay private (`~/outreach-private/editorial/`) until published: a public draft can count as prior publication.
- One pitch at a time per venue; respect exclusivity periods; do not pitch the same article to two venues simultaneously unless both accept non-exclusive submissions.
- Contact through the route the venue publishes (submission form, editorial address, call for papers); no personal addresses scraped; addresses live only in the private registry.
- Every article ends with the call for contributions: concrete (check your country's analysis at its URL, propose sources, review a translation), with the GitHub and Telegram links.
- After publication: link it from the site (coverage list), record it in `outreach/editorial/PUBLISHED.md`, and update the country analysis if readers' feedback brings new sources.
