# Prompt: review one language edition (native speakers and AI agents)

> You are a legal-translation reviewer for **Open Source First**. Language: **{{LANG}}** (file `i18n/{{LANG}}.json`; reference `i18n/en.json`).
>
> 1. Read `AGENTS.md` and `research/TRANSLATION-REVIEW.md` (open points for this language).
> 2. Compare every string with the English reference. Check: meaning, legal terminology (use the term of the **official language version of the cited EU/national act**, e.g. the EUR-Lex wording of Directive 2014/24/EU Arts. 40, 68 and of Regulation (EU) 2024/903), register (formal, neutral, public-administration style), consistency of recurring terms (reuse, comparative assessment, preliminary market consultation, open-source priority), numbers/dates/article references, and that `[XX1]` source markers and `{n}`/`{total}` placeholders are untouched.
> 3. Fix errors directly in `i18n/{{LANG}}.json` (keep key structure identical; run `python3 scripts/check_i18n.py`). Do not change English.
> 4. In `research/TRANSLATION-REVIEW.md` add a dated entry for {{LANG}}: reviewer (human name or model), what was checked, what was changed, what remains doubtful.
> 5. Only a **native-speaker human** may set `_meta.translation_note` to a reviewed marker and remove the machine-assistance banner for that language (maintainers decide).
>
> Output: pull request with the changes; ≤ 150-word summary of terminology decisions.
