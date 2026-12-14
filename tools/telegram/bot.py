"""Open Source First Telegram bot (same pattern as the other Hermes/MxMap projects).
Secrets outside git: ~/.config/opensource1st-bot/token and ~/.config/opensource1st-bot/env (CHAT_ID=..., optional
STATE file). Posts are in English, Telegram HTML (<b>, <i>, <a>, <code>), never costs/IPs/tokens/personal data.
    python3 tools/telegram/bot.py chats            # list chats seen by the bot (to find CHAT_ID)
    python3 tools/telegram/bot.py setup            # group title/description/photo + invite link (prints it)
    python3 tools/telegram/bot.py pin              # post or update (edit) the pinned welcome post
    python3 tools/telegram/bot.py weekly [--dry]   # weekly project update; skipped when there is no real activity
Cron (Monday 09:10): 10 9 * * 1 /usr/bin/python3 /home/ubuntu/progetti/opensource-1st/tools/telegram/bot.py weekly >> /home/ubuntu/progetti/opensource-1st/pipeline/telegram.log 2>&1"""
import datetime as dt, html, json, os, re, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CFG = Path.home() / ".config" / "opensource1st-bot"
TOKEN = (CFG / "token").read_text().strip()
ENV = dict(l.split("=", 1) for l in (CFG / "env").read_text().splitlines() if "=" in l) if (CFG / "env").exists() else {}
STATE = CFG / "state.json"
SITE = "https://hermescenter.github.io/opensource1st/"
REPO = "https://github.com/hermescenter/opensource1st"
CAT = "https://hermescenter.github.io/eu-reuse-software-catalogue/"
NOISE = re.compile(r"^(SNAPSHOTS:|access index regenerated|Merge |indexes regenerated)", re.I)

def api(method, data=None, files=None):
    if files:
        args = ["curl", "-s", f"https://api.telegram.org/bot{TOKEN}/{method}"]
        for k, v in (data or {}).items(): args += ["-F", f"{k}={v}"]
        for k, v in files.items(): args += ["-F", f"{k}=@{v}"]
        return json.loads(subprocess.run(args, capture_output=True, text=True).stdout)
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/{method}", data=json.dumps(data or {}).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))

def state(): return json.loads(STATE.read_text()) if STATE.exists() else {}
def save(s): STATE.write_text(json.dumps(s, indent=1)); os.chmod(STATE, 0o600)
def chat(): return ENV.get("CHAT_ID") or sys.exit("set CHAT_ID in ~/.config/opensource1st-bot/env (use: bot.py chats)")

WELCOME = f"""⚖️ <b>Open Source First</b> — comparative analysis of pre-market software evaluation in EU public procurement

What must a public body do <i>before</i> buying software? Comparative assessment, reuse, open-source priority, market consultation, ICT approval: 27 member states + EU institutions, 24 languages, every claim with an official source. A Hermes Center research project.

🌐 <a href="{SITE}">Website</a> · 📊 <a href="{SITE}en/#matrix">Comparison matrix</a> · 📝 <a href="{SITE}en/changelog/">Changelog</a>
🤝 <a href="{REPO}/blob/main/AGENTS.md">Contribute</a> (legal research, case law, translations, your own AI agent: <a href="{REPO}/blob/main/AGENT-QUICKSTART.md">one prompt</a>)
🗂️ Companion project: <a href="{CAT}">EU Reuse Software Catalogue</a>

This group: questions, sources, corrections, coordination. Weekly updates are posted here by the bot."""

def cmd_chats():
    for u in api("getUpdates", {"allowed_updates": ["message", "my_chat_member", "channel_post"]}).get("result", []):
        for k in ("message", "my_chat_member", "channel_post"):
            if u.get(k): c = u[k]["chat"]; print(c["id"], c["type"], c.get("title"))

def cmd_setup():
    c = chat()
    print(api("setChatDescription", {"chat_id": c, "description": "Open Source First (Hermes Center): comparative analysis of pre-market software evaluation in EU public procurement. Site: " + SITE}))
    print(api("setChatPhoto", {"chat_id": c}, {"photo": str(ROOT / "brand" / "telegram-logo-512.png")}))
    r = api("createChatInviteLink", {"chat_id": c, "name": "website"}); print("invite:", r.get("result", {}).get("invite_link"))

def cmd_pin():
    c, s = chat(), state()
    if s.get("pinned_id"):
        r = api("editMessageText", {"chat_id": c, "message_id": s["pinned_id"], "text": WELCOME, "parse_mode": "HTML", "disable_web_page_preview": True})
        if r.get("ok") or "not modified" in str(r): print("pinned post updated"); return
    r = api("sendMessage", {"chat_id": c, "text": WELCOME, "parse_mode": "HTML", "disable_web_page_preview": True})
    mid = r["result"]["message_id"]; api("pinChatMessage", {"chat_id": c, "message_id": mid, "disable_notification": True})
    s["pinned_id"] = mid; save(s); print("pinned", mid)

def git(*a): return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout

def cmd_weekly(dry=False):
    git("pull", "-q", "--rebase", "--autostash")
    since = (dt.date.today() - dt.timedelta(days=7)).isoformat()
    log = [l.split("\t", 1) for l in git("log", f"--since={since}", "--pretty=%h\t%s", "--no-merges").splitlines() if "\t" in l]
    log = [(h, s) for h, s in log if not NOISE.search(s)]
    if not log:
        print(dt.datetime.now().isoformat(timespec="minutes"), "no activity: not posting"); return
    cl = (ROOT / "research" / "CHANGELOG.md").read_text("utf-8")
    m = re.search(r"## Unreleased\n(.*?)(\n## |\Z)", cl, re.S)
    items = [l[2:].strip() for l in (m.group(1) if m else "").splitlines() if l.startswith("- ")][:8]
    today = dt.date.today(); start = today - dt.timedelta(days=7)
    out = [f"🗓️ <b>Open Source First — week {start:%d %b} – {today:%d %b %Y}</b>", ""]
    if items:
        out.append("⚖️ <b>What changed</b>")
        def fmt(i):
            i = re.sub(r"`", "", i)
            m2 = re.match(r"\*\*(.+?)\*\*\s*(.*)", i)
            head, rest = (m2.group(1), m2.group(2)) if m2 else ("", i)
            rest = re.sub(r"\s*\([^)]*\)", "", rest, count=1).strip(" :.")
            rest = rest.split(". ")[0][:220]
            return f"• <b>{html.escape(head)}</b> — {html.escape(rest)}" if head else f"• {html.escape(rest)}"
        out += [fmt(i) for i in items]
        out.append("")
    out.append(f"🔧 {len(log)} commits: " + " · ".join(f'<a href="{REPO}/commit/{h}">{html.escape(s[:60])}</a>' for h, s in log[:5]))
    out += ["", f"📝 <a href=\"{SITE}en/changelog/\">Changelog</a> · 🤝 <a href=\"{REPO}/blob/main/AGENTS.md\">Contribute</a>"]
    text = "\n".join(out)
    if dry: print(text); return
    print(api("sendMessage", {"chat_id": chat(), "text": text, "parse_mode": "HTML", "disable_web_page_preview": True}).get("ok"))

if __name__ == "__main__":
    a = sys.argv[1:] or ["chats"]
    {"chats": cmd_chats, "setup": cmd_setup, "pin": cmd_pin}.get(a[0], lambda: cmd_weekly("--dry" in a))()
