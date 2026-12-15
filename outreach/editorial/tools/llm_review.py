#!/usr/bin/env python3
"""Cross-review of an article draft by other AI systems in the shared browser (RULES.md §4, issue #14).

Sends the draft with a review prompt to each chat (ChatGPT, DeepSeek, Qwen, Gemini, Mistral...) open in the shared
Chrome (CDP 127.0.0.1:9223) and saves each answer next to the draft as review-<llm>.md. Read-only towards the venues;
stops at once on a login wall or an account warning. Chat client vendored from
eu-reuse-software-catalogue/mapping/llm-sweep (2026-12-15).

    python3 outreach/editorial/tools/llm_review.py --draft ~/outreach-private/editorial/<id>/articolo.md \
        --lang it --llm qwen deepseek chatgpt
"""
import argparse, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cdp

CFG = {
 "chatgpt": {"url": "https://chatgpt.com/", "input": "div.ProseMirror[contenteditable='true'], textarea#mobile-composer-prompt, textarea",
   "send": None, "busy": "button[data-testid='stop-button'], button[aria-label*='Stop']",
   "answer": "div[data-response-annotation-target], [data-message-author-role='assistant']"},
 "gemini": {"url": "https://gemini.google.com/app", "input": "rich-textarea div[contenteditable='true'], div.ql-editor[contenteditable='true']",
   "send": "button.send-button, button[aria-label*='Invia'], button[aria-label*='Send']", "busy": "button[aria-label*='Interrompi'], button[aria-label*='Stop'], button.stop",
   "answer": "message-content"},
 "deepseek": {"url": "https://chat.deepseek.com/", "input": "textarea", "send": None, "busy": "div.ds-icon-button--stop, [class*='stop']", "answer": "div.ds-markdown"},
 "mistral": {"url": "https://chat.mistral.ai/chat", "input": "div.ProseMirror[contenteditable='true'], textarea", "send": None,
   "busy": "button[aria-label*='Stop'], button[aria-label*='stop']", "answer": "[data-message-author-role='assistant'], .prose, [class*='markdown']"},
 "qwen": {"url": "https://chat.qwen.ai/", "input": "textarea", "send": None, "busy": "button[class*='stop'], [class*='stop-button']", "answer": ".response-message-content"},
 "kimi": {"url": "https://www.kimi.ai/", "input": "div.chat-input-editor[contenteditable='true'], .chat-input-editor", "send": None, "busy": "[class*='stop']", "answer": ".segment-assistant .markdown, .segment-assistant, [class*='markdown']"},
 "grok": {"url": "https://grok.com/", "input": "div.tiptap.ProseMirror[contenteditable='true'], textarea", "send": None, "busy": "button[aria-label*='Stop']", "answer": "[data-response-markdown]", "join": True},
 "zai": {"url": "https://chat.z.ai/", "input": "textarea", "send": None, "busy": "button[class*='stop'], [aria-label*='Stop']", "answer": ".chat-assistant"},
}
class Chat:
    def __init__(s, name):
        s.name, s.c = name, CFG[name]; t = cdp.new_tab("about:blank"); s.tid = t["id"]; s.tab = cdp.Tab(t)
    def close(s):
        try: s.tab.close()
        except Exception: pass
        try: cdp.close_tab(s.tid)
        except Exception: pass
    def wait(s, expr, timeout=60):
        end = time.time() + timeout
        while time.time() < end:
            if s.tab.js(expr): return True
            time.sleep(1)
        return False
    def ask(s, prompt, timeout=1200):
        t, c = s.tab, s.c
        t.call("Page.navigate", url=c["url"])
        ok = s.wait(f"!!document.querySelector({json.dumps(c['input'])})", 60)
        if re.search(r"sign[_-]?in|login|log-in|auth", t.js("location.href") or "", re.I):
            raise RuntimeError("LOGGED OUT: sign-in page, owner must log in again")  # stop at once, never hammer a login wall
        if re.search(r"suspended|violation of (user|usage) polic|account (has been )?(banned|restricted)", t.js("document.body.innerText") or "", re.I):
            raise RuntimeError("SUSPENDED: account warning on the page, stop and tell the owner")
        if not ok: raise RuntimeError("input not found")
        time.sleep(4)
        t.js("(()=>{const b=[...document.querySelectorAll('[role=dialog] button, dialog button')].find(x=>/^(continue|continua|ok|got it|accept|accetta)$/i.test(x.innerText.trim()));if(b)b.click()})()")
        time.sleep(2)
        t.js(f"document.querySelector({json.dumps(c['input'])}).focus()")
        t.call("Input.insertText", text=prompt); time.sleep(3)
        if c["send"]:
            if not s.wait(f"(()=>{{const b=document.querySelector({json.dumps(c['send'])});return !!b&&!b.disabled}})()", 30): raise RuntimeError("send not ready")
            t.js(f"document.querySelector({json.dumps(c['send'])}).click()")
        else:
            u0 = t.js("location.href")
            for attempt in range(3):
                for typ in ("keyDown", "keyUp"):
                    t.call("Input.dispatchKeyEvent", type=typ, key="Enter", code="Enter", windowsVirtualKeyCode=13, text="\r" if typ == "keyDown" else "")
                time.sleep(8)
                left = t.js(f"(()=>{{const e=document.querySelector({json.dumps(c['input'])});return e?((e.value||e.innerText||'').length):0}})()") or 0
                if left < 50 or t.js("location.href") != u0: break
                t.js("(()=>{const b=[...document.querySelectorAll('button')].find(x=>/send|submit|invia|发送/i.test((x.getAttribute('aria-label')||'')+' '+(x.id||'')+' '+(x.getAttribute('type')||'')+' '+(x.className||''))&&!x.disabled);if(b)b.click()})()")
                time.sleep(6)
                left = t.js(f"(()=>{{const e=document.querySelector({json.dumps(c['input'])});return e?((e.value||e.innerText||'').length):0}})()") or 0
                if left < 50 or t.js("location.href") != u0: break
                t.js(f"document.querySelector({json.dumps(c['input'])}).focus()")
            else:
                raise RuntimeError("could not send")
        time.sleep(10)
        ans = (f"(()=>{{const n=[...document.querySelectorAll({json.dumps(c['answer'])})];return n.map(x=>x.innerText).join('\\n')}})()" if c.get("join")
               else f"(()=>{{const n=document.querySelectorAll({json.dumps(c['answer'])});return n.length?n[n.length-1].innerText:''}})()")
        busy = f"!!document.querySelector({json.dumps(c['busy'])})"
        last, stable, end = "", 0, time.time() + timeout; s._stalled = 0
        while time.time() < end:
            time.sleep(6)
            txt, b = t.js(ans) or "", t.js(busy)
            complete = ('[' not in txt) or txt.rstrip().rstrip('`').rstrip().endswith(']')
            if txt and txt == last and not b and not complete and len(txt) <= 10:
                stalled = getattr(s, "_stalled", 0) + 1; s._stalled = stalled
                if stalled >= 10: s._stalled = 0; return txt  # answer stopped after a few chars (e.g. ChatGPT '['): let main retry
            if txt and txt == last and len(txt) > 10 and (not b or stable >= 5):
                stable += 1
                if (stable >= 3 and complete) or (stable >= 20 and len(txt) > 300): return txt
            elif txt and txt == last and b: stable += 1
            else: stable = 0
            last = txt
        if len(last) > 200: return last
        raise TimeoutError(f"no stable answer len={len(last)}")


PROMPT = {
"review": """You are a senior {langname} legal editor at a law journal. Review the article draft below, written for {venue}.
Report, in English, with numbered points and exact quotes:
1. Errors of law or misused legal terms of the jurisdiction (give the correct term of art in {langname}).
2. Passages that read as machine-written or translated: stock phrases, symmetric triads, empty hedging, generic openings or closings, unnatural rhythm, anglicisms. Quote each one and propose a natural rewrite in {langname}.
3. Places where the argument is vague, overstated or not supported by the cited source.
4. Overall: would a {langname}-speaking administrative lawyer find it credible and pleasant to read? What one change would improve it most?
Do not rewrite the whole text. Do not add new legal claims.

--- DRAFT ---
{text}""",
}
LANGS = {"it": "Italian", "en": "English", "fr": "French", "de": "German", "es": "Spanish", "pt": "Portuguese", "nl": "Dutch",
         "pl": "Polish", "cs": "Czech", "sk": "Slovak", "hu": "Hungarian", "sl": "Slovenian", "hr": "Croatian", "ro": "Romanian",
         "bg": "Bulgarian", "el": "Greek", "da": "Danish", "sv": "Swedish", "fi": "Finnish", "et": "Estonian", "lv": "Latvian",
         "lt": "Lithuanian", "mt": "Maltese", "ga": "Irish"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft", required=True)
    ap.add_argument("--lang", default="en")
    ap.add_argument("--venue", default="the venue")
    ap.add_argument("--llm", nargs="+", default=["qwen", "deepseek", "chatgpt"])
    a = ap.parse_args()
    text = open(os.path.expanduser(a.draft), encoding="utf-8").read()
    out_dir = os.path.dirname(os.path.expanduser(a.draft))
    prompt = PROMPT["review"].format(langname=LANGS.get(a.lang, a.lang), venue=a.venue, text=text)
    for name in a.llm:
        ch = Chat(name)
        try:
            ans = ch.ask(prompt, timeout=900)
            path = os.path.join(out_dir, f"review-{name}.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(f"# Review by {name} ({time.strftime('%Y-%m-%d %H:%M')})\n\n{ans}\n")
            print(name, "ok", len(ans), "chars ->", path)
        except Exception as exc:  # noqa: BLE001 - record and continue with the next system
            print(name, "FAILED:", exc)
        finally:
            ch.close()
        time.sleep(5)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
