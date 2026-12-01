# HANDOFF — publish Open Source First from the server

**For a Claude Code instance running on `ubuntu@51.158.36.151`.** Paste this to it:

> Read `opensource1st/HANDOFF.md` on branch `claude/vibrant-heisenberg-kn3bep` of
> `fpietrosanti/selective-copy-trader` and execute it end to end.

## State (2026-12-01)

- The complete site lives in `opensource1st/` on branch `claude/vibrant-heisenberg-kn3bep` of
  `git@github.com:fpietrosanti/selective-copy-trader.git`. That folder **is** the root of the future repo.
- 24 EU languages done (`i18n/*.json`), `scripts/check_i18n.py` green, `scripts/build.py` builds all 24.
- Repo `hermescenter/opensource1st` does **not** exist yet (the cloud session lacked org-admin rights and SSH).
- **Do NOT touch the live trading bot** in `~/selective-copy-trader` (don't pull/switch branches there). Work in a temp dir.

## Steps

1. **Prerequisites**
   ```bash
   gh auth status            # must be logged in as an admin of org "hermescenter"
   # if not: gh auth login  (scopes: repo, workflow, admin:org) — ask the operator
   python3 --version         # 3.10+
   ```
2. **Create repo, push, enable Pages** (idempotent):
   ```bash
   cd /tmp && rm -rf os1st-src && git clone -q --depth 1 -b claude/vibrant-heisenberg-kn3bep \
     git@github.com:fpietrosanti/selective-copy-trader.git os1st-src
   bash os1st-src/opensource1st/scripts/bootstrap_on_server.sh
   ```
   It creates the **public** repo `hermescenter/opensource1st`, copies the site to `~/opensource1st`
   (its own git checkout, branch `main`), pushes, enables Pages (source: GitHub Actions) with
   custom domain `opensource1st.hermescenter.org`, and triggers `pages.yml`.
3. **Verify**
   ```bash
   gh run list -R hermescenter/opensource1st --limit 3      # pages workflow must succeed
   gh api repos/hermescenter/opensource1st/pages --jq '.html_url,.cname,.status'
   ```
   If `check_i18n.py` fails in CI, fix the reported JSON keys, commit in `~/opensource1st`, push.
4. **Operator actions (tell the user, can't be automated from here)**
   - DNS at the hermescenter.org provider: `opensource1st  CNAME  hermescenter.github.io.`
   - After DNS propagates: repo Settings → Pages → **Enforce HTTPS**.
   - Optionally: repo topics (`gh repo edit hermescenter/opensource1st --add-topic public-procurement,open-source,eu,policy-research`).
5. **Cleanup in the source repo** (optional, once the new repo is live): the `opensource1st/`
   folder can be removed from `selective-copy-trader` in a later commit; from now on
   `hermescenter/opensource1st` is the single source of truth.

## Ongoing agentic research (after go-live)

- Protocol: `research/PROTOCOL.md` (monitor → verify → deepen → human review PR → translate → publish).
- Backlog: `research/BACKLOG.md` (priority 1: EU institutions; 2: BE/CY/LU/SE open questions).
- Translation review queue: `research/TRANSLATION-REVIEW.md` (native-speaker legal check needed;
  the per-language banner claims "reviewed for terminology" — so far only agent-reviewed).
- Weekly link check: `.github/workflows/linkcheck.yml`.
- Suggested cadence: a monthly Claude Code session on the server (or a scheduled task) running the
  per-jurisdiction agent prompt in `PROTOCOL.md`, opening one PR per jurisdiction, never merging itself.
- Rule: edit `i18n/en.json` first, then propagate changed keys to the 23 translations; run
  `python3 scripts/check_i18n.py && python3 scripts/build.py` before every push.

## Update 2026-12-01 — live on github.io, custom domain parked

- Repo created, Pages live at **https://hermescenter.github.io/opensource1st/** (custom domain removed from Pages settings for now).
- `scripts/build.py` uses the github.io base URL unless `OS1ST_DOMAIN` is set.
- To switch to the custom domain later: add DNS `opensource1st CNAME hermescenter.github.io.`, set
  `env: { OS1ST_DOMAIN: opensource1st.hermescenter.org }` on the build step in `pages.yml`, run
  `gh api -X PUT repos/hermescenter/opensource1st/pages -f cname=opensource1st.hermescenter.org`,
  update README/homepage, then enable Enforce HTTPS.
- Push from the server via SSH alias `gh-opensource1st` (write deploy key); the gh token lacks the `workflow` scope.
