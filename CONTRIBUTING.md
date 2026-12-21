# Contributing to Open Source First

Thank you! This is a living research project; every correction makes it more useful to public officers across Europe.

## Ways to help

| You are… | You can… |
|---|---|
| A public officer, lawyer or procurement expert | Check the analysis of **your country** (`countries/XX.json`, rendered at `/en/country/xx/`), tell us what is wrong, outdated or missing; add sources in your official language. |
| A native speaker / legal translator | Review your language edition (`i18n/<lang>.json`) — see `research/prompts/translation-review.md`; record findings in `research/TRANSLATION-REVIEW.md`. |
| A researcher | Pick an item from the **[roadmap](ROADMAP.md)** or `research/BACKLOG.md`: regional law, case law, audit reports, practice and compliance. |
| A developer | Improve the build (`scripts/`), accessibility, SEO/LLM files, tests. |
| Using an AI (any LLM or coding agent) | Copy a ready-made prompt from **[AGENT-QUICKSTART.md](AGENT-QUICKSTART.md)** (also at https://opensource1st.eu/en/agents/): with repository access you get a pull request, with a plain chat assistant you get an issue. Disclose the model. |
| Just curious | Open an issue; join the community channel linked on the site. |

## Rules of the road

1. Cite the **primary legal text** with an official URL and the date you consulted it. No source, no claim.
2. English first (`i18n/en.json`, `countries/*.json`); translations follow.
3. One pull request per jurisdiction or topic. Agents never merge their own PRs; a human reviewer checks each claim against the cited text.
4. “No equivalent identified” is a research gap, not proof of absence. Categories A–E describe the *character* of a rule, not a ranking of countries.
5. No vendor endorsement; disclose conflicts of interest.
6. Run before pushing: `python3 scripts/check_i18n.py && python3 scripts/check_countries.py && python3 scripts/build.py`.
7. Add a line under *Unreleased* in `research/CHANGELOG.md`.

## Licences

Content CC BY 4.0, code EUPL-1.2 (see `LICENSE.md`). By contributing you agree to license your contribution likewise.
