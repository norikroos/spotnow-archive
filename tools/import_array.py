#!/usr/bin/env python3
"""配列形式の JSON（調査の結果）を data/events/<slug>.json に取り込む。既にある slug は clips を足す（同じ videoId+t は重複させない）。
使い方: import_array.py <file.json>..."""
import json,sys,os
D=os.path.join(os.path.dirname(__file__),'..','data','events')
for f in sys.argv[1:]:
    for e in json.load(open(f)):
        p=os.path.join(D,e['slug']+'.json')
        if os.path.exists(p):
            cur=json.load(open(p))
            near=lambda c:any(c['videoId']==d['videoId'] and abs((c.get('t') or 0)-(d.get('t') or 0))<180 for d in cur['clips'])
            cur['clips']+= [c for c in e.get('clips',[]) if not near(c)];e=cur
        json.dump(e,open(p,'w'),ensure_ascii=False,indent=1);print('+',e['slug'])
