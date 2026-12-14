# How to take a legal research task (humans and agents)

This queue holds **track L (legal)** tasks only: per-jurisdiction national analyses, sub-national rules, human review of agent drafts, and source-link repair. Catalogue, entity, association, taxonomy, software, access and LLM-review tasks moved with the catalogue to the [EU Reuse Software Catalogue](https://github.com/hermescenter/eu-reuse-software-catalogue) (2026-12-14) and have their own queue there.

1. Pick an open task in [QUEUE.md](QUEUE.md) (priority 1 first) or in `tasks.jsonl` (machine-readable). Each task names the prompt to use (`research/prompts/country-agent.md`, `research/prompts/link-repair.md`) or, for reviews, [`research/REVIEW-QUEUE.md`](../REVIEW-QUEUE.md).
2. Claim it: add `research/queue/claims/<task-id>.md` in a pull request (or as the first commit of your PR):
   ```
   task: L-DE-subnational
   status: claimed        # claimed | done | abandoned
   who: <GitHub handle or agent name>
   model: <LLM/model used, if any>
   started: 2026-12-14
   ```
   One file per claim, so parallel contributors never conflict. Claims older than 14 days without a PR are considered abandoned.
3. Follow [`research/tracks/legal.md`](../tracks/legal.md), `research/COUNTRY-SCHEMA.md` and the ground rules in `/AGENTS.md`.
4. Write only the output files the task names. Matrix changes (`i18n/en.json`) only after a human reviewer agrees; otherwise propose them in the country file (`existing_entry_check.proposed_text`), which feeds `research/REVIEW-QUEUE.md`.
5. If an official site blocks you, say so in `open_questions` and lower `confidence`; never cite a secondary copy as if it were the official text.
6. Run `python3 pipeline/run.py`, set `status: done` in your claim file, open the PR. The queue regenerates from the data (`python3 research/queue/build_queue.py`), so gaps you leave become new tasks automatically.

Task kinds (generated):

| Kind | When | Prompt |
|---|---|---|
| `L-XX-national` | no country file, or confidence `low` | `research/prompts/country-agent.md` |
| `L-XX-subnational` | every member state (priority 2 while no sub-national instrument is recorded) | `research/prompts/country-agent.md` |
| `L-XX-review` | country file not yet `human-reviewed` (matrix entry check, proposed text, category difference, open questions) | `research/REVIEW-QUEUE.md` |
| `L-links-…` | errors in `research/queue/linkreport.md` (`python3 scripts/check_links.py --out research/queue/linkreport.md`; one generic task if no report) | `research/prompts/link-repair.md` |
