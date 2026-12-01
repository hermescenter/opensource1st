# Open Source First

**Comparative policy research on pre-market software evaluation in European public procurement.**

An ongoing, agentic research project by Hermes Center. It maps, for all 27 EU member states and the EU institutions, what public buyers must do *before* procuring software: comparative assessment, reuse-first, open-source priority, preliminary market consultation, prior ICT approval and interoperability assessment. The site is written so that any public officer in any member state can read it in their own language.

- 🌐 Site: https://hermescenter.github.io/opensource1st/ (24 official EU languages; custom domain opensource1st.hermescenter.org planned)
- 📸 Current snapshot: 2026-11-27, v0.1.0 (seeded from the *EU Software Procurement — Preliminary Evaluation* report)

## Structure

| Path | Content |
|---|---|
| `data.json` | Language-neutral facts: countries, category codes A–E, source IDs and URLs, snapshot/version |
| `i18n/en.json` | **Reference text** (English). All prose and UI strings. |
| `i18n/<lang>.json` | Translations (bg cs da de el es et fi fr ga hr hu it lt lv mt nl pl pt ro sk sl sv). Same keys as `en.json`; missing keys fall back to English. |
| `scripts/build.py` | Static site generator → `_site/<lang>/index.html` |
| `scripts/check_i18n.py` | CI gate: key parity + ref markers/placeholders preserved in every translation |
| `scripts/check_links.py` | Weekly source-link check |
| `research/` | Agentic research protocol, backlog and changelog |
| `.github/workflows/` | Pages deploy on push to `main`; weekly link check |

## Build locally

```bash
python3 scripts/check_i18n.py && python3 scripts/build.py && python3 -m http.server -d _site 8000
```

## Contributing

Corrections and new sources are welcome as issues or pull requests. Always cite the primary legal text, its official URL and the date it was consulted. Change the English text first, then update translations (see `research/PROTOCOL.md`).

## Disclaimer

Preliminary legal mapping, not legal advice. “No equivalent identified” is a research gap, not proof of absence. Primary texts in their official languages prevail.

## License

Content CC BY 4.0 · Code EUPL-1.2 — see `LICENSE.md`.
