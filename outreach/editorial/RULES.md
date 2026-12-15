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

Requirements: follow the house style in `figures/STYLE.md`: figures must not look like ChatGPT/Claude output or chart-tool defaults. They are built from the project data (script or SVG in the repo, reproducible), caption with source and date, CC BY 4.0, alt text, colour-blind-safe palette, legible in print and at phone width, in the venue's language, in the format the venue asks for (PNG/SVG/PDF, resolution).

## 4. Byline, AI disclosure, language and review (decided by Fabio, 2026-12-15)

- **Byline:** always *Fabio Pietrosanti*, affiliation *Hermes Center for Transparency and Digital Human Rights* (bio in `bio.md`, adapted to the venue's word limit).
- **AI disclosure at the end of every article**, adapted to the venue's policy (`ai_policy`) and language. Reference text: "AI systems were used in the research for comparative evaluation and analysis (collection and cross-checking of sources across the Member States); the legal analysis, the argument and the text are the author's responsibility." Venues marked *human text only* in `VENUES.md` (AI-written text refused): submit there only a text written by the author himself, or skip them.
- **Language:** written in the venue's language from the start (not translated from English), or in English for international venues.
- **Review before anything goes out:**
  1. anti-slop pass against section 2;
  2. fact-check against `countries/XX.json`, `data.json` and the primary texts;
  3. for every text **not in English**: cross-review by at least two *other* AI systems (e.g. ChatGPT, DeepSeek, Gemini, Mistral in the shared browser) asked for naturalness, national legal terminology, errors of law and machine-sounding passages; fixes applied, and the reviews kept with the draft;
  4. **style pass on a separate model** (e.g. an open-weight Qwen model run on our own infrastructure, or Qwen/DeepSeek in the browser):
     - a semantic check that meaning, citations and legal terms are unchanged;
     - a rewrite of passages that read as machine-written (rhythm, stock phrases, symmetry, over-hedging);
     - a before/after reading with an AI-writing detector, used as a style indicator only.

     This pass improves the writing. It never replaces the AI disclosure, and it is never used to place a text with a venue that refuses AI-assisted writing (*human text only*).
  5. a native-speaking lawyer of that jurisdiction when available.

## 5. What every article must contain

1. **The collaborative frame:** a research project open to review and contribution, not a finished verdict. Invite readers (lawyers, officials, academics) to check and complete their country's analysis.
2. **Both projects:** *Open Source First* (the comparative legal analysis, https://opensource1st.eu) and the *EU Reuse Software Catalogue* (more than 35,000 public-sector software records across 50+ catalogues, the practical tool for the evaluation the law asks for). **No article goes out before the catalogue has its definitive domain.**
3. **Digital sovereignty, concretely:** how a pre-purchase evaluation system should work to be effective (evidence, publication, review, reuse catalogues with legal effect, exit/lock-in), not slogans.
4. **Policy advice:** the refinement lines for the venue's country, taken from `research/policy-advice/<CC>.md`, and each one tied to a mechanism already in force in another Member State. Example: what France could take from Italy's binding comparative assessment, or what Italy could take from Portugal's binding prior opinion. Add the EU line from `research/policy-advice/EU.md` and the pending EU procurement reform.
5. **The call for contributions:** the country page URL, the GitHub repository, the Telegram group.

## 6. Cadence, sending and ethics

- **Cadence:** at least two articles proposed or published every week, staggered across countries and venue types. Do not send a burst to every mapped venue in one week; quality and one-venue-one-angle come first.
- **Sending:** done by the agent in Fabio's name. Fabio gave the instruction on 2026-12-15 ("devi fare tutto tu"). E-mail goes from the hermescenter.org mailbox through the API access Fabio provides; web forms and journal platforms (OJS etc.) are filled by the agent, with author accounts in Fabio's name. The first weekly batch is shown to Fabio before sending; afterwards the weekly plan is reported in the project chat.
- **Drafts stay private** (`~/outreach-private/editorial/`) until published: a public draft can count as prior publication.
- **One pitch at a time per venue.** Respect exclusivity periods; do not pitch the same article to two venues at once unless both accept non-exclusive submissions.
- **Contact only through the route the venue publishes** (submission form, editorial address, call for papers). Do not scrape personal addresses. Addresses live only in the private registry.
- **After publication:** link the article from the site's coverage list, record it in `outreach/editorial/PUBLISHED.md`, and update the country analysis if readers' feedback brings new sources.
