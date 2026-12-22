#!/usr/bin/env python3
"""Verify package integrity, write verification backlog and manifest. Run after rebuilding."""
from pathlib import Path
import json, hashlib, csv, sqlite3, collections
ROOT=Path(__file__).resolve().parents[1]
KB=ROOT/'knowledge_base'
D=json.loads((ROOT/'site/data/dataset.json').read_text())
S=json.loads((KB/'source_registry.json').read_text())
def jsonlines(p):return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]
C=jsonlines(KB/'corpus.jsonl')
I=jsonlines(KB/'source_index_corpus.jsonl')
R=jsonlines(KB/'rag_corpus_complete.jsonl')
L=jsonlines(KB/'source_links.jsonl')
T=json.loads((KB/'stats.json').read_text())
urls={r['url'] for r in S}; skeys={r['source_key'] for r in S}; ckeys={r['id'] for r in C}
assert len(urls)==len(S)==len(skeys)==T['unique_source_urls']
assert len(C)==len(ckeys)==T['knowledge_chunks']
assert R==C+I
assert len({r['id'] for r in R})==len(R)==T['rag_total_records']
assert len(L)==len({(r['chunk_id'],r['source_key'],r['relation']) for r in L})
assert all(r['chunk_id'] in ckeys and r['source_key'] in skeys for r in L)
assert all(r['url'] in urls for r in D['sources']+D['audit_cases']+D['research'])
cc={r['code'] for r in D['countries']}
assert all(r.get('country_code') in cc for r in D['institutions']+D['audit_cases']+D['sources'])
assert {c['record_id'] for c in C if c['type']=='audit_case'}=={a['id'] for a in D['audit_cases']}
assert {c['record_id'] for c in C if c['type']=='institution'}=={a['id'] for a in D['institutions']}
assert {c['record_id'] for c in C if c['type']=='research'}=={a['id'] for a in D['research']}
assert all(not s['full_text_archived'] for s in S)
for db in (ROOT/'site/data/audit_observatory.sqlite',KB/'knowledge.sqlite'):
    con=sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True)
    assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    assert not con.execute('PRAGMA foreign_key_check').fetchall()
    con.close()
try:
    import jsonschema
    jsonschema.validate(D,json.loads((ROOT/'site/data/schema.json').read_text()))
    schema_status='validated'
except ImportError:
    schema_status='jsonschema dependency not installed'
queue=[]
for s in S:
    kinds=' '.join(s['kinds']).lower(); statuses=s['reported_statuses']
    if 'lead_or_secondary' in statuses:priority='P1';reason='Verify original audit/decision, secondary or incomplete evidence'
    elif any(k in kinds for k in ('audit','procurement','norma','law','ricerca','manuale','research','peer review','capacità tecnica')):
        priority='P1';reason='Relevant to primary audit, legal rule, research, process, or technical audit capability'
    elif any(k in kinds for k in ('contact','contatti','directory','institution','istituzione')):
        priority='P2';reason='Check authority, site, contact channel, territorial coverage and date'
    else:priority='P3';reason='Assess bibliography/context and enrich substantiated claims'
    queue.append({'source_key':s['source_key'],'url':s['url'],'priority':priority,'reason':reason,'country_codes':s['country_codes'],'reported_statuses':statuses,'verification_status':s['verification_status'],
        'next_step':'Read original source in scope; verify reuse terms; record original title/date/page, direct evidence, access result, and follow-up. Never treat an inventory URL as verified text.'})
queue.sort(key=lambda r:(r['priority'],r['url']))
(KB/'retrieval_plan.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in queue))
files=[]
for p in sorted(ROOT.rglob('*')):
    if p.is_file() and p.name!='MANIFEST.json' and '__pycache__' not in p.parts:
        data=p.read_bytes()
        files.append({'path':p.relative_to(ROOT).as_posix(),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
out={'package':'OpenSource1st European Public Audit Knowledge Base','version':'1.0.0-handoff','snapshot':D['as_of'],'counts':T,'validation':{'record_links':'passed','unique_ids':'passed','all_original_registered_sources_in_inventory':'passed','sqlite_integrity':'passed','sqlite_foreign_keys':'passed','dataset_schema':schema_status,'external_full_text':'not archived','manifest_self_hash':'excluded'},'files':files}
(ROOT/'MANIFEST.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(f"Verified {len(files)} files; {len(R)} RAG rows; {len(S)} unique URLs; schema: {schema_status}")
