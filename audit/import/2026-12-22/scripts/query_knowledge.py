#!/usr/bin/env python3
"""Read-only lexical search: python scripts/query_knowledge.py 'Microsoft AND licenze' --country LT"""
import argparse,json,sqlite3
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('query',help='SQLite FTS5 query, e.g. "open source" OR TCO')
p.add_argument('--country',help='ISO code, e.g. FR; optional')
p.add_argument('--type',help='e.g. audit_case, country_technical, research')
p.add_argument('--limit',type=int,default=10)
args=p.parse_args()
db=Path(__file__).resolve().parents[1]/'knowledge_base'/'knowledge.sqlite'
con=sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True)
sql='SELECT c.metadata_json,bm25(search_fts) AS rank FROM search_fts JOIN chunks c ON c.id=search_fts.id WHERE search_fts MATCH ?'
params=[args.query]
if args.country:
    sql+=" AND (c.country_code=? OR ','||c.country_code||',' LIKE ?)";params.extend([args.country.upper(),'%,'+args.country.upper()+',%'])
if args.type:sql+=' AND c.type=?';params.append(args.type)
sql+=' ORDER BY rank LIMIT ?';params.append(max(1,min(1000,args.limit)))
for payload,rank in con.execute(sql,params):
    obj=json.loads(payload);obj['fts_rank']=rank
    print(json.dumps(obj,ensure_ascii=False))
