# Prompt: repair broken source links

> The weekly link check (`scripts/check_links.py`) reports broken or redirected sources. For each row marked ERROR or 3xx/4xx:
> 1. Open the source in a browser-like client. Some official portals block bots (HTTP 403) or need JavaScript: if the page loads normally, it is **not** broken; note it as “manual check OK”.
> 2. If the document moved, find the official new URL (official journal / government portal / EUR-Lex), confirm it is the same act and version, and update the URL in `data.json` (`refs`) or in the relevant `countries/XX.json` (`instruments[].url`, `new_sources[].url`) with `consulted` set to today.
> 3. If the act was repealed or replaced, do **not** silently swap: update the analysis, set the instrument `status`, and add a CHANGELOG line.
> 4. Run `python3 scripts/check_countries.py && python3 scripts/build.py`, open a PR, disclose the model used.
