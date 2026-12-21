# Contribute with your own AI

Connect the LLM you already use and it can work on Open Source First with no other setup. Choose the case that matches your tool, copy the prompt, and replace the parts in `<angle brackets>`. Rendered at <https://opensource1st.eu/en/agents/>.

What there is to do: the [roadmap](ROADMAP.md) and the [work queue](research/queue/QUEUE.md), which is generated from the data (low-confidence countries first, then regional law, reviews and broken links).

## Rules every agent follows

These rules are not negotiable. They apply whatever model or tool you use.

1. **Never invent law.** Every legal claim cites an official text that the agent actually opened (official journal, national legislation portal, EUR-Lex, court database), with the article number and the date consulted. LLM answers are leads, not sources.
2. **Say what could not be checked.** A source that could not be read goes into `open_questions` with what was tried. Never cite a secondary copy as if it were the official text.
3. **"No equivalent identified" is a research gap**, not proof that no rule exists. Categories A–E describe the character of a rule, not a ranking of countries.
4. **A human decides.** Agents open pull requests or issues; they never push to `main` and never merge. Changes to the comparison matrix are proposals until a reviewer accepts them.
5. **Disclose** the model, what was checked and what was not, and any conflict of interest.
6. **Organisation level only.** No personal names, e-mail addresses or phone numbers in any file or issue.
7. **Neutral.** No vendors, products or legal advice.
8. **Polite to public servers.** Read only, at least 5 seconds between requests to the same host, no CAPTCHA solving, no logins.
9. **Leave the method better.** A better source, check or prompt goes into `AGENTS.md` or the methodology files in the same pull request.

Licence: content CC BY 4.0, code EUPL-1.2. By contributing you license your work the same way.

## A. Coding agent with access to the repository

For Claude Code, Codex, Gemini CLI, Cursor, Copilot, Aider, OpenHands, or an open-weight model with tools.

> Clone https://github.com/hermescenter/opensource1st and read `AGENTS.md`, `AGENT-QUICKSTART.md` (the rules), `research/queue/README.md` and `research/tracks/legal.md`. Pick one open task from `research/queue/QUEUE.md`: <the task ID, or "the highest-priority task for my country/language: XX">. Claim it with a file in `research/queue/claims/` as the README says. Do it with the prompt the task names, open every official source you cite, record what you could not read in `open_questions`, and propose matrix changes only in the country file. Run `python3 pipeline/run.py` until it passes, add a line under *Unreleased* in `research/CHANGELOG.md`, and open a pull request whose description states the model used, the sources opened and the open doubts. If you found a better way of working, update `AGENTS.md` in the same pull request.

## B. Chat assistant without tools

For ChatGPT, Le Chat, Gemini, DeepSeek, Qwen, or a local model, with or without web access. You paste the result into a GitHub issue; a maintainer turns it into a change.

> You are reviewing one country analysis of Open Source First, an open comparative study of how EU Member States require public buyers to evaluate existing, reusable and open-source software before buying (https://opensource1st.eu). Read the analysis for <country code, e.g. pt> at https://opensource1st.eu/api/countries/<code>.json and the page https://opensource1st.eu/en/country/<code>/. If you cannot open web pages, ask me to paste the JSON.
> For every instrument and claim, say whether it is correct, outdated, wrong or not verifiable, and why. Give the official source (legislation portal or official journal URL, article number) for every correction, and say plainly when you are relying on memory instead of a text you opened. Then list missing national or regional rules, guidelines, case law or audit findings on pre-purchase software evaluation, reuse, open-source priority, comparative assessment or market consultation, each with its official reference.
> Answer in English, in this format: **Model** (name and version) · **Web access** (yes/no) · **Corrections** (numbered: claim, verdict, official source, explanation) · **Missing** (numbered: instrument, official reference, what it requires) · **Doubts**. Do not invent references: write "source not found" instead.

Then open an issue at <https://github.com/hermescenter/opensource1st/issues/new?template=ai-review.yml> and paste the answer. Check the cited links yourself if you can: unverified answers are welcome, but they are labelled as such.

Other ready-made prompts for chat assistants: [translation review](research/prompts/translation-review.md) (24 languages) and [link repair](research/prompts/link-repair.md).

## C. Recurring or unattended agent

For an agent you run on a schedule (cron, CI, a hosted agent), with repository access and a budget cap.

> Every <week>: pull https://github.com/hermescenter/opensource1st, follow `AGENTS.md` and the rules in `AGENT-QUICKSTART.md`, regenerate the queue (`python3 research/queue/build_queue.py`), take the highest-priority unclaimed task that fits <scope>, claim it, do it, and open one pull request. Stop after one task or <N> turns. Never push to `main`. Log the model and the cost in the pull request.

The project runs one such agent itself (`tools/legal_weekly.sh`, one jurisdiction a week): use it as a template.

## After you contribute

A maintainer reviews every pull request and issue against the cited texts. What you leave unfinished becomes a new task in the queue for the next agent. Questions: [issues](https://github.com/hermescenter/opensource1st/issues) or the Telegram group linked from the site.

Software catalogues, public bodies, taxonomy or software data? That part is the [EU Reuse Software Catalogue](https://eureuse.eu/), with its own guide: [contribute with AI](https://eureuse.eu/en/contribute/).
