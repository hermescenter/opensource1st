# Changelog

Newest first. Rendered at `/en/changelog/` and as an Atom feed (`/changelog.atom`). Add a line under **Unreleased** with every pull request.

## Unreleased
- **Machine-translation banner removed** from the 23 language editions (maintainers' decision after the two-LLM cross-check). Native-speaker review is still open (`research/TRANSLATION-REVIEW.md`); the scope note and the English-reference caveat remain in the text.
- **Call to action lists what help is needed:** legal research, case law and audit findings, language review and legal translation, real procurement practice, dissemination, and anything else that helps open source spread in public procurement (24 languages, machine-translated, to be reviewed).
- **Translations cross-checked by two independent LLMs** (ChatGPT and Gemini) for all 23 languages; 12 double-confirmed corrections applied (bg, et, fr, hu, it, lv, mt, pl, pt, sk); ~1,200 further findings recorded in `research/review-2026-12/` and summarised in `research/TRANSLATION-REVIEW.md` for native-speaker review. The “reviewed for terminology” banner is unchanged: only a human native speaker may upgrade a language.
- Call to action now says explicitly that changes are proposed through pull requests or issues on GitHub (24 languages).
- Telegram community channel linked from every page (call to action) and from the Organization `sameAs` in JSON-LD.

## v0.2.0 — snapshot 2026-12-05
- **Country legal analyses (new):** 28 files in `countries/` (27 member states + EU institutions), each with legal instruments (official URLs, binding force, in-force dates), an eight-part analysis, open questions and a confidence level. Rendered at `/en/country/xx/`, exposed as `/api/countries/xx.json`. Status of all files: *agent-draft*, awaiting human review.
- **Review of the v0.1.0 matrix against primary texts:** 12 rows flagged *corrected* (AT, CZ, DE, DK, FI, GR, HR, HU, LV, PL, SI, SK), 5 *uncertain* or missing (BE, CY, EU, MT, RO), 11 confirmed. Proposed replacement texts are shown on each country page and listed in `research/REVIEW-QUEUE.md`; the matrix text itself is **unchanged** until a human reviewer adopts them (translations follow).
- **Notable new findings:** Latvia — Cabinet Regulation No. 581 of 22.09.2026 (VARAM opinion above EUR 140,000, alternatives assessment incl. COTS/open source, public repository for custom code); Slovakia — approval by the managing body for projects above EUR 1m, mandatory licence/source-code terms (§15(2)(g)), reuse check; Czechia — DIA opinion under Act 365/2000; Poland — ICT-project opinion of the Committee for Digitalisation (Arts. 17a–17c); Slovenia — Svet IT prior opinion; Hungary — Decree 314/2018 state-application catalogue check; Denmark — State IT Project Model reuse-first principle and 2025 circular; Greece — Art. 88(2) Law 4727/2020 source-code delivery; Germany — § 16a EGovG binds federal authorities only; EU — Reg. 2024/903 Art. 4(6) as the only binding open-source priority found at EU level.
- **Portugal:** the DL 177/2026 software test mechanism stated in v0.1.0 is **confirmed** (Art. 35-C CCP, test period up to 30 days, extendable to 90); an automated pass had wrongly denied it.
- **Call to action** on every page (GitHub, AGENTS.md for AI agents, Telegram when configured, changelog) in all 24 languages; "Contribute" navigation entry; country names in the matrix link to the analysis.
- **For contributors and AI agents:** `AGENTS.md`, `CONTRIBUTING.md`, ready-made prompts in `research/prompts/` (country research, translation review, link repair), issue and PR templates, `research/COUNTRY-SCHEMA.md`, `scripts/check_countries.py`, `scripts/review_queue.py`.
- **Discoverability:** JSON-LD `@graph` (Organization, WebSite, WebPage/Article, BreadcrumbList, Dataset, Legislation), Markdown twin `index.md` of every page, `llms.txt` / `llms-full.txt`, `/api/*.json`, Atom changelog feed, sitemap with hreflang + images, robots.txt naming search and AI bots, IndexNow workflow, search-engine verification slots in `site.json`, new brand logo and 1200×630 preview (see `docs/SEARCH-VISIBILITY.md`).
- **Translations:** new interface strings (call to action, "Contribute", analysis link) machine-translated into the 23 languages; flagged in `research/TRANSLATION-REVIEW.md`.

## v0.1.0 — snapshot 2026-11-27
- Initial publication, seeded from the *EU Software Procurement — Preliminary Evaluation* research report: EU framework, EU-27 matrix (categories A–E), detailed models (IT, ES, PT, DE, MT, PL, SK, HR, FI, FR, LV/LT), common evaluation methodology, platform concept, 52 sources.
- English reference text; machine-assisted translations into the 23 other official EU languages.
