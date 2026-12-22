#!/usr/bin/env python3
"""Build a provenance-aware retrieval corpus from the existing observation and research notes."""
from pathlib import Path
from collections import defaultdict, Counter
from urllib.parse import urlsplit
import json, csv, hashlib, re, sqlite3
ROOT=Path(__file__).resolve().parents[1]
KB=ROOT/'knowledge_base'
KB.mkdir(exist_ok=True)
D=json.loads((ROOT/'site/data/dataset.json').read_text())
raw_files=sorted((ROOT/'research_notes').glob('*.json'))
raw={p.name:json.loads(p.read_text()) for p in raw_files}
DATE=D['as_of']
def write_json(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def write_jsonl(p,rows):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
def write_csv(p,rows,keys=None):
    if keys is None:keys=list(dict.fromkeys(k for r in rows for k in r))
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader()
        w.writerows({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in r.items()} for r in rows)
def write_md(path,text):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(text.rstrip()+'\n',encoding='utf-8')
def uid(*x):return hashlib.sha256('|'.join(map(str,x)).encode()).hexdigest()[:16]
def pretty(v):
    if v is None or v=="":return "Non verificato / non specificato."
    if v is True:return "Sì"
    if v is False:return "No"
    if isinstance(v,list):return '; '.join(pretty(z) for z in v)
    if isinstance(v,dict):return '; '.join(f'{k}: {pretty(z)}' for k,z in v.items())
    return str(v)
def url_ok(u):
    try:return urlsplit(u).scheme in ('http','https') and bool(urlsplit(u).netloc)
    except ValueError:return False
def urls_in(v):
    if not isinstance(v,str):return []
    if v.startswith(('http://','https://')) and not any(x.isspace() for x in v) and url_ok(v):return [v]
    out=[]
    for m in re.finditer(r'https?://[^\s<>"\']+',v):
        u=m.group().rstrip('.,;]')
        # Preserve internal balanced parentheses (e.g. DOI suffix (2022)).
        while u.endswith(')') and u.count(')')>u.count('('):u=u[:-1]
        if url_ok(u):out.append(u)
    return list(dict.fromkeys(out))
registry={}
def register(u,title=None,country=None,kind=None,origin=None,record=None,status=None):
    if not u or not url_ok(u):return None
    if u not in registry:
        parsed=urlsplit(u)
        registry[u]={"source_key":'web-'+uid(u),"url":u,"host":parsed.netloc.lower(),"scheme":parsed.scheme,"path":parsed.path,
         "fragment":parsed.fragment or None,"titles":set(),"country_codes":set(),"kinds":set(),"origins":set(),"record_ids":set(),"reported_statuses":set(),"direct_evidence_chunk_ids":set(),"context_chunk_ids":set()}
    s=registry[u]
    for key,val in [('titles',title),('country_codes',country),('kinds',kind),('origins',origin),('record_ids',record),('reported_statuses',status)]:
        if val:s[key].add(str(val))
    return s['source_key']
for s in D['sources']:
    register(s['url'],s['title'],s['country_code'],s['kind'],'site/data/dataset.json:sources',s['id'])
for a in D['audit_cases']:
    register(a['url'],a['title'],a['country_code'],'audit_case','site/data/dataset.json:audit_cases',a['id'],a.get('source_status'))
for t in D['research']:
    register(t['url'],t['title'],None,t['kind'],'site/data/dataset.json:research',t['id'])
for i in D['institutions']:
    for f in ('website','contact_url','source_url'):
        if i.get(f): register(i[f],i['name']+' – '+f,i['country_code'],'institution_'+f,'site/data/dataset.json:institutions',i['id'],i.get('source_status'))
def extract(x,path,context_country=None,context_id=None):
    if isinstance(x,dict):
        cc=x.get('country_code') or x.get('code') or context_country
        id_=x.get('id') or context_id
        for k,v in x.items():extract(v,path+'.'+k,cc,id_)
    elif isinstance(x,list):
        for j,v in enumerate(x):extract(v,path+f'[{j}]',context_country,context_id)
    elif isinstance(x,str):
        for u in urls_in(x):register(u,country=context_country,origin=path,record=context_id)
extract(D,'site/data/dataset.json')
for fn,x in raw.items():extract(x,'research_notes/'+fn)
# Bases for country-specific contextual references (context is not claim-level proof).
bycountry=defaultdict(list)
for s in D['sources']:bycountry[s['country_code']].append(s)
country_index={c['code']:c for c in D['countries']}
chunks=[]; bindings=[]
def add_chunk(type_,title,body,record_id,country=None,tags=None,direct=(),context=(),status=None,data_path='site/data/dataset.json',note=None):
    cid='kb-'+uid(type_,record_id)
    assert cid not in {x['id'] for x in chunks},(type_,record_id)
    du=list(dict.fromkeys(u for u in direct if u and url_ok(u)))
    cu=list(dict.fromkeys(u for u in context if u and url_ok(u) and u not in du))
    text=title+'\n\n'+body
    row={"id":cid,"type":type_,"title":title,"country_code":country,"record_id":record_id,"text":text,"tags":tags or [],"evidence_status":status or 'distilled_research', "source_urls_direct":du,"source_urls_context":cu, "source_keys_direct":[],"source_keys_context":[],"origin":data_path,"as_of":DATE,
         "qualification":note or "Sintesi di ricerca, non trascrizione. Verificare fonti primarie e data prima dell'uso operativo."}
    for role,links in [("direct",du),("context",cu)]:
        for u in links:
            key=register(u,country=country,origin=data_path,record=record_id)
            row['source_keys_'+role].append(key)
            registry[u]['direct_evidence_chunk_ids' if role=='direct' else 'context_chunk_ids'].add(cid)
            bindings.append({'chunk_id':cid,'source_key':key,'relation':role,'url':u})
    chunks.append(row)
    return row
def render_chunk(c):
    parts=[f"<!-- {c['id']} | {c['type']} | {c['record_id']} -->",'### '+c['title'],c['text'].split('\n\n',1)[1],
           f"**Stato:** {c['evidence_status']}. {c['qualification']}"]
    if c['source_urls_direct']:parts.extend(["Fonti collegate direttamente:",*['- '+v for v in c['source_urls_direct']]])
    if c['source_urls_context']:parts.extend(["Riferimenti di contesto (da verificare a livello della singola affermazione):",*['- '+v for v in c['source_urls_context']]])
    return '\n\n'.join(parts)
def vals(obj,fields):return '\n\n'.join(f'**{label}:** {pretty(obj.get(k))}' for k,label in fields)
def matched_sources(code,keywords):
    return [s['url'] for s in bycountry[code] if any(w in (s['title']+' '+s['kind']).lower() for w in keywords)]
country_docs=defaultdict(list)
groups=[
 ('identity','Identità, territori e contatti',[('institution','Istituzione superiore di controllo'),('website','Sito'),('contact_url','Contatti'),('contact_details','Recapiti'),('citizen_route','Canale di iniziativa cittadina'),('territorial','Articolazione territoriale'),('directory_url','Directory')],['contact','contatt','directory','instituz','istituz','organigram','website']),
 ('mandate','Mandato, poteri e azioni',[('model_label','Modello'),('jurisdictional_function','Funzione giurisdizionale'),('ex_ante_audit','Controllo ex ante'),('parliamentary_oversight_structure','Struttura di supervisione parlamentare'),('national_sai_central','Livello centrale'),('national_sai_regional','Livello regionale'),('national_sai_local','Livello locale'),('national_sai_municipalities','Livello municipale'),('territorial_matrix_note','Nota ai flag'),('mandate','Mandato'),('intervention','Azioni e follow-up')],['law','norma','constitution','constitutional','legal','mandat','act','follow','audit act','court of audit','parliament','rapport']),
 ('procurement','Procurement e valutazione comparativa preventiva',[('procurement','Mandato e rapporto con procurement'),('premarket_type','Tipo sintetico'),('premarket_legal','Disciplina pre-market e policy')],['procure','appalt','pre-market','opensource1st','law','norma','contrat','market','acquisition','linee guida','legge','directive','directiv','financial regulation']),
 ('technical','Capacità conoscitiva e tecnica',[('technical_capabilities','Competenze strutturali'),('technical_observed','Attività osservata'),('technical_capacity_status','Stato sintetico'),('technical_capacity_status_note','Qualificazione'),('itwg_member','Appartenenza ITWG'),('itwg_note','Nota rete')],['technical','tecnic','digital','ict','it audit','itwg','recruit','organisation','organiz','organigram','annual','peer review','strateg','itasa']),
 ('gaps','Lacune di ricerca e verifiche necessarie',[('data_gaps','Lacune')],[])
]
for c in D['countries']:
    code=c['code']
    for group,label,fields,kw in groups:
        direct=[]
        if group=='identity':direct=[c.get('website'),c.get('contact_url'),c.get('directory_url')]
        elif group=='mandate':direct=[c.get('mandate_matrix_source')]
        elif group=='procurement':
            direct=[s['url'] for s in bycountry[code] if s['kind']=='contesto normativo comparato']
        elif group=='technical':direct=[s['url'] for s in bycountry[code] if s['kind']=='directory tecnica']
        direct.extend(u for k,l in fields for u in urls_in(c.get(k)))
        context=matched_sources(code,kw)
        # For country narrative, direct link is identity/governing reference; not per individual legal assertion.
        x=add_chunk('country_'+group,f"{c['country']} — {label}",vals(c,fields),code+'-'+group,code,[group,c['scope']],direct,context,
             status='country_profile_distilled',note="Le fonti di contesto sono associate alla materia della scheda, non a ogni singola affermazione. I flag sono quelli della matrice ECA 2024, con perimetro e deroghe qualificati.")
        country_docs[code].append(x)
    for i in D['institutions']:
        if i['country_code']!=code:continue
        x=add_chunk('institution',i['name'],vals(i,[('level','Livello'),('territory','Territorio'),('website','Sito'),('contact_url','Contatti'),('citizen_route','Accesso civico'),('mandate_note','Mandato'),('source_status','Stato della fonte')]),i['id'],code,['territoriality',i['level']],[i.get('website'),i.get('contact_url'),i.get('source_url')],[],i.get('source_status'))
        country_docs[code].append(x)
    for a in D['audit_cases']:
        if a['country_code']!=code:continue
        body=vals(a,[('year','Anno'),('body','Organismo'),('summary','Sintesi'),('oss_evidence','Evidenza OSS'),('local_provider_comparison_status','Confronto fornitori locali'),('specific_vendor_names','Fornitori menzionati'),('premarket_evidence','Evidenza pre-market'),('premarket_status','Stato pre-market'),('oss_comparison_status','Stato confronto OSS'),('categories','Categorie'),('source_status','Tipo di fonte'),('evidence_note','Nota evidenza')])
        x=add_chunk('audit_case',a['title'],body,a['id'],code,a.get('categories',[])+a.get('tags',[]),[a['url']],[],a['source_status'],note="Riferimento puntuale al documento o alla pista registrata. Non implica lettura o validazione integrale del rapporto, né accertamento di illecito.")
        country_docs[code].append(x)
        write_md(KB/'dossiers'/'audits'/(a['id']+'.md'),render_chunk(x))
    # Country-wide manifest: links all country bibliography without pretending claim-level attribution.
    refs=bycountry[code]
    inventory_body="Fonti registrate durante la ricognizione nazionale. Collegamento bibliografico di paese, non dimostrazione di singole affermazioni.\n\n"+'\n'.join(f"- {r['title']} [{r['kind']}] — {r['url']} | {r['id']}" for r in refs)
    country_docs[code].append(add_chunk('country_source_inventory',f"{c['country']} — inventario dei riferimenti",inventory_body,code+'-sources',code,['source_inventory'],[],[r['url'] for r in refs],status='bibliographic_context',note="Elenco dei riferimenti associati alla scheda nazionale. Non tutti i documenti sono stati letti integralmente."))
    write_md(KB/'dossiers'/'countries'/(code+'.md'),'# '+c['country']+' — dossier di ricerca\n\n'+f"Codice: {code} | Snapshot: {DATE}\n\n"+'\n\n---\n\n'.join(render_chunk(v) for v in country_docs[code])+'\n\n## Registro fonti del paese\n\n'+'\n'.join(f"- {s['title']} ({s['kind']}) — {s['url']} | {s['id']}" for s in bycountry[code]))
for r in D['research']:
    x=add_chunk('research',r['title'],vals(r,[('year','Anno'),('kind','Tipo'),('summary','Sintesi')]),r['id'],None,[r['kind']],direct=[r['url']],status='bibliographic_note',note="Scheda bibliografica o metodologica; non è il testo integrale dell'articolo o un giudizio di revisione sistematica.")
    write_md(KB/'dossiers'/'research'/(r['id']+'.md'),render_chunk(x))
method_chunks=[]
for group in ('sections','technical_checklist'):
    for idx,s in enumerate(D['methodology'][group]):
        body=pretty(s['text'])+('\n\n'+'\n'.join('- '+i for i in s['items']) if 'items' in s else '')
        method_chunks.append(add_chunk('methodology',s['title'],body,group+'-'+str(idx+1),None,['methodology',group],status='analytical_framework',note="Metodologia elaborata per il progetto, non asserzione normativa autonoma."))
write_md(KB/'dossiers'/'methodology.md','# Metodo, checklist e azioni\n\n'+'\n\n---\n\n'.join(render_chunk(x) for x in method_chunks))
rechecks=[]
for r in raw['verified_core_sources.json']:
    cc='FR' if 'ccomptes.fr' in r['url'] else 'LT' if 'valstybeskontrole.lt' in r['url'] else None
    registry[r['url']]['reported_statuses'].add('official_page_rechecked_excerpt')
    rechecks.append(add_chunk('source_recheck',r['title'],vals(r,[('issuer','Editore'),('retrieval_date','Data di verifica'),('locator','Localizzatore'),('evidence','Evidenza distillata'),('qualification','Qualificazione')]),'recheck-'+uid(r['url']),cc,['core_source','rechecked'],[r['url']],[],status='official_page_rechecked_excerpt',data_path='research_notes/verified_core_sources.json',note="Fonte ufficiale riaperta; contenuto sintetizzato, non testo integrale."))
write_md(KB/'dossiers'/'verified_core_sources.md','# Evidenze integrative dalle fonti principali\n\n'+'\n\n---\n\n'.join(render_chunk(x) for x in rechecks))
# Make a source note for each URL, even links not previously normalized (e.g. territorial websites).
# Link precise evidence separately from country-level thematic context.
source_rows=[]
for u,s in sorted(registry.items(),key=lambda x:x[0]):
    titles=sorted(s['titles'])
    metadata={k:sorted(v) if isinstance(v,set) else v for k,v in s.items()}
    direct=metadata['direct_evidence_chunk_ids']
    context=metadata['context_chunk_ids']
    rechecked='official_page_rechecked_excerpt' in metadata['reported_statuses']
    # source inventory records carry provenance; do not imply actual source retrieval for embedded or directory-derived addresses.
    metadata['verification_status']='official_page_rechecked_excerpt' if rechecked else ('registered_research_reference' if titles else 'url_extracted_from_notes')
    metadata['full_text_archived']=False
    metadata['rights_status']='not_assessed_individually; no site mirroring'
    metadata['retrieval_note']='Fonte registrata e collegata alle note disponibili; non tutti gli URL sono stati aperti o letti integralmente. Verificare testo originale e riutilizzabilità.'
    metadata['knowledge_note']='Evidenza diretta e contesto presenti nel corpus.' if direct or context else 'Riferimento bibliografico o indirizzo istituzionale conservato; nessun estratto puntuale attribuito.'
    source_rows.append(metadata)
# User-visible source directory and individual source index; this keeps original wording as title only.
byhost=defaultdict(list)
for r in source_rows:byhost[r['host']].append(r)
for host,rs in sorted(byhost.items()):
    blocks=[]
    for r in rs:
        blocks.append('### '+(r['titles'][0] if r['titles'] else r['url'])+'\n\n'+
         f"- ID fonte: `{r['source_key']}`\n- URL: {r['url']}\n- Paesi: {pretty(r['country_codes'])}\n- Tipi: {pretty(r['kinds'])}\n- Stato: {r['verification_status']}\n"+
         '- Evidenze collegate direttamente: '+pretty(r['direct_evidence_chunk_ids'])+'\n- Contesto: '+pretty(r['context_chunk_ids'])+'\n- Note: '+r['knowledge_note'])
    fn=re.sub(r'[^a-zA-Z0-9._-]','_',host)+'-'+uid(host)[:6]+'.md'
    write_md(KB/'dossiers'/'sources_by_host'/fn,'# '+host+' — registro delle fonti\n\n'+'\n\n---\n\n'.join(blocks))
site_rows=[]
for host,rs in sorted(byhost.items()):
    site_rows.append({'host':host,'source_count':len(rs),'country_codes':sorted(set(cc for r in rs for cc in r['country_codes'])),'source_keys':[r['source_key'] for r in rs],'urls':[r['url'] for r in rs]})
write_json(KB/'source_registry.json',source_rows)
write_jsonl(KB/'source_registry.jsonl',source_rows)
write_csv(KB/'source_registry.csv',source_rows)
write_csv(KB/'source_sites.csv',site_rows)
write_json(KB/'source_sites.json',site_rows)
write_md(KB/'source_urls.txt','\n'.join(r['url'] for r in source_rows))
write_jsonl(KB/'source_links.jsonl',bindings)
write_csv(KB/'source_links.csv',bindings)
write_jsonl(KB/'corpus.jsonl',chunks)
write_csv(KB/'corpus_index.csv',[{k:v for k,v in c.items() if k not in ('text','source_urls_direct','source_urls_context')} for c in chunks])
# Each source URL represented as a retrieval record, explicitly not a substantive source excerpt.
source_index_chunks=[]
for r in source_rows:
    source_index_chunks.append({
      'id':'source-note-'+r['source_key'][4:],'type':'source_index','title':r['titles'][0] if r['titles'] else r['host'],
      'country_codes':r['country_codes'],'record_id':r['source_key'],'text':f"Fonte registrata: {r['url']}\nTitoli: {pretty(r['titles'])}\nAmbiti: {pretty(r['kinds'])}\n{r['knowledge_note']}\nEvidenze: {pretty(r['direct_evidence_chunk_ids'])}\nContesto: {pretty(r['context_chunk_ids'])}",
      'source_urls_direct':[r['url']],'evidence_status':r['verification_status'],'qualification':r['retrieval_note'],'as_of':DATE
    })
write_jsonl(KB/'source_index_corpus.jsonl',source_index_chunks)
# All factual chunks plus provenance records. Consumer can choose one corpus or both streams.
write_jsonl(KB/'rag_corpus_complete.jsonl',chunks+source_index_chunks)
# CSL-like bibliographic handoff: title, URL, known year, category (not guessed author).
write_json(KB/'bibliography.json',[{'id':r['id'],'type':'document','title':r['title'],'URL':r['url'],'issued':{'date-parts':[[r['year']]]} if isinstance(r['year'],int) else None,'genre':r['kind'],'abstract':r['summary']} for r in D['research']])
# Full-text search with original relational keys.
db=KB/'knowledge.sqlite';db.unlink(missing_ok=True)
con=sqlite3.connect(db)
con.execute('CREATE TABLE chunks(id TEXT PRIMARY KEY, type TEXT, title TEXT, country_code TEXT, record_id TEXT, text TEXT, evidence_status TEXT, metadata_json TEXT)')
con.execute('CREATE TABLE sources(source_key TEXT PRIMARY KEY, url TEXT UNIQUE, host TEXT, verification_status TEXT, metadata_json TEXT)')
con.execute('CREATE TABLE source_links(chunk_id TEXT REFERENCES chunks(id), source_key TEXT REFERENCES sources(source_key), relation TEXT, PRIMARY KEY(chunk_id,source_key,relation))')
con.executemany('INSERT INTO chunks VALUES (?,?,?,?,?,?,?,?)',[(c['id'],c['type'],c['title'],c.get('country_code') or ','.join(c.get('country_codes',[])),c['record_id'],c['text'],c['evidence_status'],json.dumps(c,ensure_ascii=False)) for c in chunks+source_index_chunks])
con.executemany('INSERT INTO sources VALUES (?,?,?,?,?)',[(s['source_key'],s['url'],s['host'],s['verification_status'],json.dumps(s,ensure_ascii=False)) for s in source_rows])
con.executemany('INSERT INTO source_links VALUES (?,?,?)',[(r['chunk_id'],r['source_key'],r['relation']) for r in bindings]+[(c['id'],c['record_id'],'registry') for c in source_index_chunks])
con.execute("CREATE VIRTUAL TABLE search_fts USING fts5(id UNINDEXED,title,text, country_code, type, tokenize='unicode61 remove_diacritics 2')")
con.execute('INSERT INTO search_fts SELECT id,title,text,country_code,type FROM chunks')
con.execute('CREATE INDEX idx_sources_host ON sources(host)');con.execute('CREATE INDEX idx_chunks_country ON chunks(country_code)');con.execute('CREATE INDEX idx_links_source ON source_links(source_key)')
con.commit()
assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
assert not con.execute('PRAGMA foreign_key_check').fetchall()
assert con.execute("SELECT COUNT(*) FROM search_fts WHERE search_fts MATCH ?",('Microsoft',)).fetchone()[0]>0
con.close()
stats={'snapshot':DATE,'country_count':len(D['countries']),'institution_count':len(D['institutions']),'audit_case_count':len(D['audit_cases']),
       'original_country_source_records':len(D['sources']),'research_count':len(D['research']),'unique_source_urls':len(source_rows),'distinct_hosts':len(site_rows),
       'knowledge_chunks':len(chunks),'source_index_chunks':len(source_index_chunks),'rag_total_records':len(chunks)+len(source_index_chunks),
       'direct_context_source_links':len(bindings),'sources_with_direct_evidence':sum(bool(s['direct_evidence_chunk_ids']) for s in source_rows),
       'sources_with_context':sum(bool(s['context_chunk_ids']) for s in source_rows),'sources_reopened_core':len(rechecks),'sources_fulltext_archived':0,
       'audit_source_status_counts':dict(Counter(a['source_status'] for a in D['audit_cases'])),'chunk_type_counts':dict(Counter(c['type'] for c in chunks))}
write_json(KB/'stats.json',stats)
print(json.dumps(stats,ensure_ascii=False,indent=2))
