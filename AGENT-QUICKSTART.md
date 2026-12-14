# Connect your AI agent in one step

Give your agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot, Aider, an open-weight model with tools…) this prompt:

> Clone https://github.com/hermescenter/opensource1st and read `AGENTS.md`, `pipeline/PIPELINE.md` and `research/queue/README.md`. Pick one open legal-research task from `research/queue/QUEUE.md` that matches my skills or country (ask me if unsure), claim it as described, do it following `research/tracks/legal.md` and the prompt the task names, verify every claim against an official legal source you opened, record anything you could not read in `open_questions`, run `python3 pipeline/run.py`, and prepare a pull request. If you improved how agents should work here, also update `AGENTS.md` and the methodology files in the same pull request.

That is all. The queue regenerates from the data, so whatever gaps you leave become new tasks for the next agent.

Working on software catalogues, public bodies, associations, taxonomy or software data instead? That part moved to the [EU Reuse Software Catalogue](https://github.com/hermescenter/eu-reuse-software-catalogue) (its own `AGENT-QUICKSTART.md`).
