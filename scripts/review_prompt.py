#!/usr/bin/env python3
"""Print a self-contained translation-review prompt for one language (paste it into any LLM chat).

Usage: python3 scripts/review_prompt.py it [--part all|1|2|3]
The model must answer with a JSON array of findings; see research/prompts/translation-review.md.
Parts split the file in three if a chat cannot take it in one message: 1 = site/hero/nav/summary/eu/cta,
2 = matrix, 3 = models/method/platform/research/refs.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAMES = {"bg": "Bulgarian", "cs": "Czech", "da": "Danish", "de": "German", "el": "Greek", "es": "Spanish", "et": "Estonian",
         "fi": "Finnish", "fr": "French", "ga": "Irish (Gaeilge)", "hr": "Croatian", "hu": "Hungarian", "it": "Italian",
         "lt": "Lithuanian", "lv": "Latvian", "mt": "Maltese", "nl": "Dutch", "pl": "Polish", "pt": "Portuguese (Portugal)",
         "ro": "Romanian", "sk": "Slovak", "sl": "Slovenian", "sv": "Swedish"}
PARTS = {"1": {"site", "hero", "nav", "summary", "eu", "cta"}, "2": {"matrix"}, "3": {"models", "method", "platform", "research", "refs"}}


def leaves(o, p=""):
    """Yield (path, string) for every string leaf."""
    if isinstance(o, dict):
        for k, v in o.items():
            yield from leaves(v, f"{p}.{k}" if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from leaves(v, f"{p}[{i}]")
    elif isinstance(o, str):
        yield p, o


def build(lang: str, part: str = "all") -> str:
    """Return the prompt text."""
    en = dict(leaves(json.loads((ROOT / "i18n/en.json").read_text("utf-8"))))
    tr = dict(leaves(json.loads((ROOT / f"i18n/{lang}.json").read_text("utf-8"))))
    keep = None if part == "all" else PARTS[part]
    lines = [f"{k}||{en[k].replace(chr(10), ' ')}||{tr.get(k, '').replace(chr(10), ' ')}" for k in en
             if not k.startswith("_meta") and (keep is None or k.split(".")[0].split("[")[0] in keep)]
    name = NAMES[lang]
    return f"""You are a senior legal translator and EU public-procurement terminologist, a native speaker of {name}.

Below are the strings of a research website about what public buyers must do before procuring software (comparative assessment, reuse, open-source priority, preliminary market consultation, prior ICT approval, interoperability). Each line is: KEY||ENGLISH (reference)||{name.upper()} (translation to review).

Review the {name} translation against the English:
1. mistranslation, omission or addition of meaning (including numbers, dates, article numbers);
2. wrong legal or procurement terminology: use the official wording of the {name} version of Directive 2014/24/EU and of the national acts mentioned; keep original-language legal terms (e.g. valutazione comparativa, parecer prévio) that are deliberately untranslated;
3. grammar, spelling, typography, agreement, wrong register (formal, neutral, public-administration style);
4. unnatural or machine-sounding phrasing that a native public officer would not use.
Do NOT flag mere stylistic preferences. Markers like [IT1], placeholders like {{n}} and {{total}}, and the tags <strong>, <em> must stay unchanged.

Answer with ONLY a JSON array (no prose, no markdown fences), at most 40 items, most important first. Each item:
{{"key": "<KEY>", "severity": "error" or "improve", "issue": "<one short sentence in English>", "suggested": "<the full corrected {name} string>"}}
Use severity "error" for wrong meaning, wrong legal term or grammatical mistakes; "improve" for naturalness. If there is nothing to fix, answer [].

STRINGS:
""" + "\n".join(lines) + "\n"


if __name__ == "__main__":
    lang = sys.argv[1]
    part = sys.argv[sys.argv.index("--part") + 1] if "--part" in sys.argv else "all"
    sys.stdout.write(build(lang, part))
