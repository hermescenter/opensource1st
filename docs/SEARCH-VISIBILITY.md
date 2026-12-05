# Search, social and LLM visibility

Goal: every page is found by public officers in all 24 EU languages, through every search engine and AI assistant, and previews well when shared. Updated 2026-12-05.

## What the build generates (automatic, `scripts/build.py`)

| Area | Detail |
|---|---|
| Language editions | 24 pages, each with `lang`, self-canonical, full `hreflang` set + `x-default` (root landing page), localised `<title>`/description/OG tags, `og:locale` + alternates |
| Country analyses | 28 English pages `/en/country/xx/` (27 states + EU institutions), own canonical, Article + Legislation JSON-LD (instruments with official URLs, legal force, in-force date) |
| JSON-LD | `@graph` per page: Organization (logo, sameAs), WebSite, WebPage/Article/CollectionPage, BreadcrumbList, Dataset (distribution = `data.json`, `api/countries.json`), Legislation |
| Sitemap | `sitemap.xml`: hreflang alternates, image entries, real `lastmod` |
| robots.txt | everything open; search and AI bots named explicitly; sitemap + llms.txt pointers |
| LLM files | `llms.txt` (llmstxt.org index with summaries), `llms-full.txt` (everything in Markdown), `index.md` twin for every page (`<link rel="alternate" type="text/markdown">`) |
| APIs | `data.json`, `api/countries.json`, `api/countries/<cc>.json` |
| Feeds | `changelog.atom` |
| Social | OG/Twitter large-image card (1200×630 JPEG, 77 KB), `theme-color`, apple-touch-icon |
| IndexNow | key file in site root; `.github/workflows/indexnow.yml` pings Bing, Yandex, Seznam, Naver, Yep after every successful deploy |

## One-time steps for the maintainers (need accounts)

1. **Google Search Console**: add property `https://hermescenter.github.io/opensource1st/` (URL-prefix), verify with the HTML tag: put the token in `site.json` → `verification.google`, push; then *Sitemaps* → `sitemap.xml`.
2. **Bing Webmaster Tools**: import from Search Console (or tag in `verification.bing`). IndexNow is already active.
3. **Yandex Webmaster** (`verification.yandex`), **Naver Search Advisor** (`verification.naver`), **Baidu** (`verification.baidu`, optional): same pattern, then submit the sitemap.
4. Once `opensource1st.hermescenter.org` is live: set `OS1ST_DOMAIN` in `pages.yml`, re-verify the new property, and file a *Change of address* in Search Console. `robots.txt` is only honoured at the domain root: on github.io project paths crawlers rely on the sitemap submitted in the consoles.
5. Optional: cookieless visitor stats (self-hosted GoatCounter) as on eu-china-commons.

## Known limits

- Country analyses exist in English only; each language edition links to them with `hreflang="en"`. Translating them is on the backlog (it multiplies the indexable surface 24×).
- GitHub Pages gives no access logs, so crawler and AI-bot traffic cannot be measured; use Search Console / Bing coverage reports.
- On the github.io host, other projects of the same user/org share the domain; a custom domain gives a cleaner entity for search engines.
