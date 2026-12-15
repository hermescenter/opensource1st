#!/usr/bin/env python3
"""Style pass on a separate open-weight model, run as a short burst on a Hugging Face Inference Endpoint (RULES.md §4.4, #14).

Model: huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF (Q8_0, 29 GB) served by llama.cpp on 1x L40S 48 GB ($1.80/h, billed
per minute). The endpoint is created, used for every draft in one go, then deleted.
Typical run: 10-15 min cold start + about 2-4 min per draft, so a few drafts cost about $1.

For each draft the model does three passes:
  1. analysis: sentences that read as machine-written (rhythm, stock phrases, symmetry, over-hedging, anglicisms),
     with the reason and a rewrite that keeps meaning, citations, numbers and terms of art;
  2. rewrite: the full text with those fixes;
  3. semantic check: original vs rewrite, flagging any change of meaning, citation, number, date, link or legal term.
Output goes next to the draft: style-qwen27b.json, <name>.styled.md, semantic-check-qwen27b.md, plus a cost line in
~/outreach-private/editorial/hf-runs.jsonl. Nothing is sent to a venue. The AI disclosure stays in every article.

Token: ~/.config/hf/token (chmod 600). It needs "Inference Endpoints" write permission on the namespace that pays.
    PY=~/.local/share/hf-burst/venv/bin/python
    $PY outreach/editorial/tools/hf_style.py --dry-run                          # print the endpoint spec, no cost
    $PY outreach/editorial/tools/hf_style.py --smoke                            # create, one short prompt, delete
    $PY outreach/editorial/tools/hf_style.py --lang it ~/outreach-private/editorial/it-agendadigitale/articolo.md ...
"""
from __future__ import annotations

import argparse, json, os, re, sys, time
from pathlib import Path

REPO = "huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF"
GGUF = "Huihui-Qwen3.8-27B-abliterated-Q8_0.gguf"
HW = dict(accelerator="gpu", instance_type="nvidia-l40s", instance_size="x1", vendor="aws", region="us-east-1")
PRICE_H = 1.80
CTX = 32768
LOG = Path.home() / "outreach-private/editorial/hf-runs.jsonl"
LANGS = {"it": "Italian", "en": "English", "fr": "French", "de": "German", "es": "Spanish", "pt": "Portuguese", "nl": "Dutch",
         "pl": "Polish", "cs": "Czech", "sk": "Slovak", "hu": "Hungarian", "sl": "Slovenian", "hr": "Croatian", "ro": "Romanian",
         "bg": "Bulgarian", "el": "Greek", "da": "Danish", "sv": "Swedish", "fi": "Finnish", "et": "Estonian", "lv": "Latvian",
         "lt": "Lithuanian", "mt": "Maltese", "ga": "Irish"}

ANALYSIS = """You are an experienced {lang} legal editor. The text below is an article for jurists. Find the sentences that a careful
reader would suspect were written by an AI system: stock phrases, symmetric triads, "not only... but also", rhetorical
questions, empty hedging, generic openings or closings, summary sentences that repeat what was said, uniform sentence
length, anglicisms or translated-sounding {lang}.
For each one give a rewrite in natural {lang} as a senior practitioner would write it. Keep exactly the same meaning,
every citation, article number, date, figure, link and legal term of art. Do not add claims. Leave good sentences alone.
Answer only with JSON: {{"items": [{{"quote": "<exact original sentence>", "why": "<short reason>", "rewrite": "<new sentence>"}}],
"overall": "<two sentences on the text's voice>"}}

TEXT:
{text}"""

REWRITE = """Apply these edits to the text and return the full text in Markdown, unchanged everywhere else (headings, links,
footnotes, figure references, the closing AI disclosure). Output only the text.

EDITS (JSON): {edits}

TEXT:
{text}"""

CHECK = """Compare ORIGINAL and REVISED, two versions of a legal article. List every difference that changes meaning or that
alters a citation, article or paragraph number, date, figure, link, name of an instrument or legal term of art, or that
drops a qualification ("in principle", "non-binding", "where available"...). Quote both versions for each. If there is
none, write "No substantive change." Write in English, numbered.

ORIGINAL:
{a}

REVISED:
{b}"""


def token() -> str:
    p = Path.home() / ".config/hf/token"
    t = os.environ.get("HF_TOKEN") or (p.read_text().strip() if p.exists() else "")
    if not t:
        sys.exit("no HF token: put it in ~/.config/hf/token (chmod 600)")
    return t


def spec(name: str, namespace: str | None) -> dict:
    return dict(name=name, repository=REPO, framework="llamacpp", task="text-generation", type="protected", namespace=namespace,
                min_replica=1, max_replica=1, scale_to_zero_timeout=15,  # safety net if the script dies before delete()
                custom_image={"llamacpp": {"url": "ghcr.io/ggml-org/llama.cpp:server-cuda", "healthRoute": "/health", "port": 80,
                                           "modelPath": f"/repository/{GGUF}", "ctxSize": CTX, "nParallel": 1, "threadsHttp": 2,
                                           "variant": "cuda"}},
                **HW)


def chat(url: str, tok: str, prompt: str, max_tokens: int = 8000) -> str:
    import requests
    r = requests.post(url.rstrip("/") + "/v1/chat/completions", timeout=1800, headers={"Authorization": f"Bearer {tok}"},
                      json={"messages": [{"role": "user", "content": prompt}], "temperature": 0.4, "max_tokens": max_tokens,
                            "chat_template_kwargs": {"enable_thinking": False}})
    r.raise_for_status()
    out = r.json()["choices"][0]["message"]["content"] or ""
    return re.sub(r"<think>.*?</think>", "", out, flags=re.S).strip()


def as_json(s: str) -> dict:
    m = re.search(r"\{.*\}", s, re.S)
    return json.loads(m.group(0)) if m else {"items": [], "overall": s[:500], "parse_error": True}


def style(url: str, tok: str, draft: Path, lang: str) -> dict:
    text = draft.read_text("utf-8")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S).strip()  # private notes never go to the model
    t0 = time.time()
    an = as_json(chat(url, tok, ANALYSIS.format(lang=LANGS.get(lang, lang), text=text), 6000))
    (draft.parent / "style-qwen27b.json").write_text(json.dumps(an, ensure_ascii=False, indent=1), "utf-8")
    styled = chat(url, tok, REWRITE.format(edits=json.dumps(an.get("items", []), ensure_ascii=False), text=text), 12000)
    out = draft.with_name(draft.stem + ".styled.md")
    out.write_text(styled + "\n", "utf-8")
    chk = chat(url, tok, CHECK.format(a=text, b=styled), 4000)
    (draft.parent / "semantic-check-qwen27b.md").write_text(f"# Semantic check: {draft.name} vs {out.name}\n\n{chk}\n", "utf-8")
    return {"draft": str(draft), "items": len(an.get("items", [])), "seconds": round(time.time() - t0)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("drafts", nargs="*", type=Path)
    ap.add_argument("--lang", default="en")
    ap.add_argument("--namespace", default=None, help="HF user or org that pays (default: the token's user)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--keep", action="store_true", help="pause instead of delete at the end")
    a = ap.parse_args()
    name = "os1st-style-" + time.strftime("%m%d%H%M")
    if a.dry_run:
        print(json.dumps(spec(name, a.namespace), indent=1)); return 0
    if not a.smoke and not a.drafts:
        ap.error("give drafts, --smoke or --dry-run")
    from huggingface_hub import HfApi
    tok = token(); api = HfApi(token=tok)
    t0, results, ep = time.time(), [], None
    try:
        ep = api.create_inference_endpoint(**spec(name, a.namespace))
        print(f"created {name}, waiting (cold start ~10-15 min)…", flush=True)
        ep.wait(timeout=2400, refresh_every=15)
        print(f"ready after {round((time.time() - t0) / 60, 1)} min: {ep.url}", flush=True)
        if a.smoke:
            print(chat(ep.url, tok, "In una frase, in italiano: che cos'è la valutazione comparativa dell'art. 68 CAD?", 200))
        for d in a.drafts:
            r = style(ep.url, tok, d.expanduser().resolve(), a.lang); results.append(r); print(r, flush=True)
    finally:
        if ep is not None:
            try:
                ep.pause() if a.keep else ep.delete()
            except Exception as e:  # never leave a running GPU behind silently
                print(f"!! could not {'pause' if a.keep else 'delete'} {name}: {e} — do it by hand at https://endpoints.huggingface.co", file=sys.stderr)
        mins = (time.time() - t0) / 60
        rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "endpoint": name, "model": f"{REPO}/{GGUF}", "hw": HW["instance_type"],
               "minutes": round(mins, 1), "est_cost_usd": round(mins / 60 * PRICE_H, 2), "results": results}
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"{round(mins, 1)} min, about ${rec['est_cost_usd']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
