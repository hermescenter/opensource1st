#!/usr/bin/env python3
"""Build the outreach directory from open scholarly data (OpenAlex, ORCID public API).

Public output (repo):  outreach/directory.csv  = organisations only (no personal data, no e-mail addresses).
Private output (NOT in git): $OUTREACH_PRIVATE (default ~/outreach-private, chmod 700):
    people.jsonl   one record per researcher: name, ORCID, affiliations, relevant works, relevance score
    contacts.jsonl public contact data the person made public in ORCID (email, personal URLs), with provenance/date
Phases are resumable:  python3 outreach/build_directory.py works|orgs|orcid|all
No API key, no personal e-mail in requests; polite rate limits.
"""
import csv, json, os, sys, time, urllib.parse, urllib.request, concurrent.futures as cf
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRIV = Path(os.environ.get("OUTREACH_PRIVATE", Path.home() / "outreach-private"))
PRIV.mkdir(mode=0o700, exist_ok=True)
EU = "AT|BE|BG|HR|CY|CZ|DK|EE|FI|FR|DE|GR|HU|IE|IT|LV|LT|LU|MT|NL|PL|PT|RO|SK|SI|ES|SE|NO|IS|LI".split("|")
# (query, weight): specific queries weigh more in the relevance score
QUERIES = [('"public procurement" "open source"', 3), ('"procurement law" digital', 3), ('"vendor lock-in" "public sector"', 3),
           ('"software reuse" "public"', 2), ('"open source software" "public administration"', 2), ('"digital sovereignty"', 2),
           ('"public procurement" software', 1), ('"open source" "public sector"', 1), ('"free software" government', 1)]
UA = {"User-Agent": "opensource1st-research (open policy research)"}
TODAY = date.today().isoformat()


class Budget(Exception):
    """The free daily API budget is exhausted (HTTP 401/402/403/429 after retries)."""


def get(url, headers=None, tries=5):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={**UA, **(headers or {})}), timeout=60))
        except Exception as e:
            code = getattr(e, "code", 0)
            if code in (404, 400, 410):
                return None
            if code in (401, 402, 403, 429) and i >= 2 and "openalex" in url:
                raise Budget(f"HTTP {code} from OpenAlex")
            time.sleep(2 ** i)
    return None


def oa(path, **p):
    time.sleep(0.12)
    return get("https://api.openalex.org/" + path + "?" + urllib.parse.urlencode(p))


def phase_works(max_per_query=2500):
    people, orgs = {}, {}
    seen_work = {}
    stop = False
    for q, w in QUERIES:
        for page in range(1, 11):          # OpenAlex basic paging: at most 10,000 results per query
            try:
                r = oa("works", search=q, per_page=200, page=page, select="id,title,publication_year,authorships",
                       filter=f"authorships.institutions.country_code:{'|'.join(EU)},from_publication_date:2012-01-01")
            except Budget as e:
                print("  STOP:", e, "- partial results saved; resume after the daily reset or with an OpenAlex key", flush=True)
                stop = True
                break
            if not r or not r.get("results"):
                break
            for wk in r["results"]:
                wid = wk["id"]
                if seen_work.get(wid, 0) >= w:
                    continue
                seen_work[wid] = w
                for a in wk["authorships"]:
                    au = a.get("author") or {}
                    insts = [i for i in a.get("institutions", []) if i.get("country_code") in EU]
                    if not au.get("id") or not insts:
                        continue
                    p = people.setdefault(au["id"], {"id": au["id"], "name": au.get("display_name"), "orcid": au.get("orcid"),
                                                     "affiliations": {}, "works": {}, "corresponding": 0})
                    p["works"][wid] = max(p["works"].get(wid, 0), w)
                    p["corresponding"] += 1 if a.get("is_corresponding") else 0
                    for i in insts:
                        p["affiliations"][i["id"]] = [i.get("display_name"), i.get("country_code")]
                        o = orgs.setdefault(i["id"], {"id": i["id"], "name": i.get("display_name"), "country": i.get("country_code"),
                                                      "type": i.get("type"), "ror": i.get("ror"), "works": {}, "authors": set()})
                        o["works"][wid] = max(o["works"].get(wid, 0), w)
                        o["authors"].add(au["id"])
            print(f"  {q} p{page}: {len(people)} people, {len(orgs)} orgs", flush=True)
            if len(r["results"]) < 200:
                break
        if stop:
            break
    with open(PRIV / "people.jsonl", "w") as f:
        for p in sorted(people.values(), key=lambda p: -sum(p["works"].values())):
            p["relevance"] = sum(p["works"].values()); p["n_works"] = len(p["works"]); p["works"] = list(p["works"])[:5]
            f.write(json.dumps(p, ensure_ascii=False) + "\n")
    json.dump([{**o, "relevance": sum(o["works"].values()), "n_works": len(o["works"]), "n_authors": len(o["authors"]), "works": None, "authors": None}
               for o in orgs.values()], open(PRIV / "orgs_raw.json", "w"), ensure_ascii=False)
    print("works phase done:", len(people), "people,", len(orgs), "orgs")


def phase_orgs():
    orgs = json.load(open(PRIV / "orgs_raw.json"))
    ids = [o["id"].rsplit("/", 1)[-1] for o in orgs]
    site, extra = {}, {}
    for i in range(0, len(ids), 50):
        try:
            r = oa("institutions", filter="openalex:" + "|".join(ids[i:i + 50]), per_page=50, select="id,homepage_url,type,country_code,ror")
        except Budget:
            print("  institutions: budget exhausted, websites missing for the rest", flush=True)
            break
        for x in (r or {}).get("results", []):
            site[x["id"]] = x.get("homepage_url"); extra[x["id"]] = x
        if i % 500 == 0:
            print(f"  institutions {i}/{len(ids)}", flush=True)
    rows = []
    for o in orgs:
        x = extra.get(o["id"], {})
        rows.append({"name": o["name"], "country": o["country"], "type": x.get("type") or o["type"], "website": site.get(o["id"]) or "",
                     "ror": o.get("ror") or x.get("ror") or "", "openalex_id": o["id"], "relevant_works": o["n_works"], "relevant_authors": o["n_authors"],
                     "relevance": o["relevance"], "source": "OpenAlex (publications on public procurement / open source / digital sovereignty, 2012-)", "collected": TODAY})
    rows.sort(key=lambda r: -r["relevance"])
    with open(ROOT / "outreach" / "directory.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("orgs written:", len(rows))


def orcid_one(orcid):
    oid = orcid.rsplit("/", 1)[-1]
    time.sleep(0.05)
    r = get(f"https://pub.orcid.org/v3.0/{oid}/person", {"Accept": "application/json"})
    if not r:
        return None
    emails = [e["email"] for e in (r.get("emails") or {}).get("email", []) if e.get("email")]
    urls = [{"name": u.get("url-name"), "url": u["url"]["value"]} for u in (r.get("researcher-urls") or {}).get("researcher-url", []) if u.get("url")]
    return {"orcid": oid, "emails": emails, "urls": urls}


def phase_orcid(limit=None):
    done = set()
    cf_path = PRIV / "contacts.jsonl"
    if cf_path.exists():
        done = {json.loads(l)["orcid"] for l in open(cf_path)}
    people = [json.loads(l) for l in open(PRIV / "people.jsonl")]
    todo = [p for p in people if p.get("orcid") and p["orcid"].rsplit("/", 1)[-1] not in done][:limit]
    print("orcid lookups:", len(todo), flush=True)
    with open(cf_path, "a") as out, cf.ThreadPoolExecutor(6) as ex:
        for n, (p, r) in enumerate(zip(todo, ex.map(orcid_one, [p["orcid"] for p in todo])), 1):
            if r is not None:
                r.update(openalex_id=p["id"], name=p["name"], source="ORCID public record (data the owner made public)", collected=TODAY)
                out.write(json.dumps(r, ensure_ascii=False) + "\n"); out.flush()
            if n % 500 == 0:
                print(f"  orcid {n}/{len(todo)}", flush=True)


WD_CLASSES = {"Q1865205": "bar association", "Q4857984": "bar association", "Q6503534": "law society", "Q43306178": "supreme audit institution",
              "Q155271": "think tank", "Q1328899": "standards organisation"}


def phase_wikidata():
    """Non-academic organisations with an official website in EU/EEA countries (Wikidata, CC0). Appended to directory.csv."""
    rows = list(csv.DictReader(open(ROOT / "outreach" / "directory.csv")))
    have = {urllib.parse.urlparse(r["website"]).netloc.lower().removeprefix("www.") for r in rows if r["website"]}
    cc = ",".join(f'"{c}"' for c in EU)
    added = 0
    for qid, label in WD_CLASSES.items():
        q = f"""SELECT ?item ?itemLabel ?cc ?site WHERE {{ ?item wdt:P31/wdt:P279* wd:{qid}; wdt:P17 ?c; wdt:P856 ?site. ?c wdt:P297 ?cc.
          FILTER(?cc IN ({cc})) SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en,fr,de,it,es,nl,pl,pt". }} }} LIMIT 6000"""
        time.sleep(5)
        r = get("https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q))
        for b in (r or {}).get("results", {}).get("bindings", []):
            site = b["site"]["value"]
            dom = urllib.parse.urlparse(site).netloc.lower().removeprefix("www.")
            name = b["itemLabel"]["value"]
            if dom in have or name.startswith("Q") and name[1:].isdigit():
                continue
            have.add(dom)
            rows.append({"name": name, "country": b["cc"]["value"], "type": label, "website": site, "ror": "", "openalex_id": "",
                         "relevant_works": 0, "relevant_authors": 0, "relevance": 0, "source": f"Wikidata ({label})", "collected": TODAY})
            added += 1
        print(f"  wikidata {label} ({qid}): total added {added}", flush=True)
    with open(ROOT / "outreach" / "directory.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("directory rows:", len(rows))


if __name__ == "__main__":
    ph = sys.argv[1] if len(sys.argv) > 1 else "all"
    if ph in ("works", "all"): phase_works()
    if ph in ("orgs", "all"): phase_orgs()
    if ph in ("orcid", "all"): phase_orcid()
    if ph == "wikidata": phase_wikidata()
