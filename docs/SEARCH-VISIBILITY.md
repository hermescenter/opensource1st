# Search, social and LLM visibility (SEO and GEO)

Goal: public officers find the analysis in all 24 EU languages through every search engine and AI assistant, and assistants quote it with the right source (GEO, generative engine optimisation). Ticket: [#13](https://github.com/hermescenter/opensource1st/issues/13). Updated 2026-12-14.

Site: **https://opensource1st.eu/** (since 2026-12-14, HTTPS enforced). The old `https://hermescenter.github.io/opensource1st/…` addresses answer 301 to the same path on the domain (GitHub Pages does it by itself while the custom domain is set).

## What the build generates (automatic, `scripts/build.py`, checked by `scripts/check_seo.py`)

| Area | Detail |
|---|---|
| Language editions | 24 pages, each with `lang`, self-canonical, full `hreflang` set + `x-default` (root landing page), localised `<title>`/description/OG tags, `og:locale` + alternates |
| Country analyses | 28 English pages `/en/country/xx/` (27 states + EU institutions), own canonical, Article + Legislation JSON-LD (instruments with official URLs, legal force, in-force date) |
| JSON-LD | `@graph` per page: Organization (logo, sameAs GitHub/Hermes/Telegram), WebSite, WebPage/Article/CollectionPage, BreadcrumbList, Dataset (distributions `data.json`, `api/countries.json`, `llms-full.txt`; creditText, measurementTechnique, temporalCoverage), Legislation |
| Sitemap | `sitemap.xml`: hreflang alternates, image entries, real `lastmod` |
| robots.txt | everything open; search and AI bots named explicitly; sitemap + llms.txt pointers |
| LLM files | `llms.txt` (llmstxt.org index with summaries and *How to cite*), `llms-full.txt` (everything in Markdown), `index.md` twin for every page (`<link rel="alternate" type="text/markdown">`) |
| Citation | `CITATION.cff` (GitHub shows "Cite this repository"), `creditText` in the Dataset JSON-LD |
| APIs | `data.json`, `api/countries.json`, `api/countries/<cc>.json` |
| Feeds | `changelog.atom` |
| Social | OG/Twitter large-image card (1200×630), GitHub social preview, `theme-color`, apple-touch-icon |
| 404 | `404.html`, noindex, links to all languages and countries |
| IndexNow | key file in site root; `.github/workflows/indexnow.yml` pings Bing, Yandex, Seznam, Naver, Yep after every successful deploy (retries while the site is not reachable) |
| Regression check | `scripts/check_seo.py` (pipeline stage `seo-check`, also in the Pages workflow): JSON-LD parses, canonical on the domain, description, og:image, sitemap coverage, noindex on redirect pages and 404, no links to the old address |

## Maintainer steps (need accounts — Fabio)

| # | What | How | Status |
|---|---|---|---|
| 1 | **Google Search Console** | Add a *Domain* property `opensource1st.eu`; send the `google-site-verification=…` TXT value to the agent, who adds it to DNS (TopDNS via `~/domains.py`); then *Sitemaps* → `https://opensource1st.eu/sitemap.xml` | to do |
| 2 | **Bing Webmaster Tools** | *Import from Google Search Console* (after step 1). Bing also feeds DuckDuckGo, Yahoo, Ecosia, Qwant (partly), ChatGPT search and Copilot. IndexNow is already active | to do |
| 3 | **Yandex Webmaster** | Add site, verify by meta tag (`site.json` → `verification.yandex`) or DNS TXT; submit sitemap | optional |
| 4 | **Naver Search Advisor**, **Seznam Webmaster** | Same pattern (`verification.naver`); Seznam reads IndexNow | optional |
| 5 | **Zenodo DOI** | Log in to Zenodo with the Hermes GitHub account, enable `hermescenter/opensource1st` under *GitHub*; the agent then makes a release (v0.2.0) and Zenodo mints a DOI, which goes into `CITATION.cff`, the JSON-LD and llms.txt | to do |
| 6 | **Wikidata item** for the project (publisher Hermes Center, website, license, DOI) | Needs a Wikidata account; the agent can prepare the statements | optional, after 5 |

Not needed: Baidu (Chinese phone number, little relevance); a *Change of address* in Search Console (impossible for a github.io sub-path, and the 301s do the job); Apple, Brave, Perplexity, Mistral and Anthropic have no submission console — they crawl, and robots.txt lets them.

## Roadmap (GEO)

1. Country analyses translated into the 23 other languages (indexable surface ×24; `research/BACKLOG.md` item 4).
2. A short, answer-first summary at the top of each country page ("Does <country> require evaluating open-source before buying software? …") that assistants can quote verbatim, with the official source next to it.
3. Monthly GEO check: ask ChatGPT, Perplexity, Gemini, Claude and Mistral the same key questions (shared Chrome, logged in), log whether and how the site is cited in `research/geo-checks/`.
4. Backlinks from relevant public sources (OSOR/Joinup, FSFE, OpenForum Europe, national OSS offices) — only through the outreach plan, with Fabio's OK.
5. Cookieless visitor stats (optional, self-hosted GoatCounter as on eu-china-commons).

## Known limits

- Country analyses exist in English only; each language edition links to them with `hreflang="en"`.
- GitHub Pages gives no access logs, so crawler and AI-bot traffic cannot be measured; use the Search Console / Bing coverage reports.
