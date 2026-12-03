#!/usr/bin/env python3
"""data/events/*.json を点検し、data/index.json（一覧）を作り直す。
- 必須項目、slug とファイル名の一致、時刻つき URL の形
- --online なら各動画が今も再生できるかも確かめる（再生できなくなったら clip に "gone": true を付ける）"""
import json,glob,os,sys,re
sys.path.insert(0,os.path.dirname(__file__))
online='--online' in sys.argv
REQ=['slug','date','title','category','summary','clips']
errs=[];idx=[]
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__),'..','data','events','*.json'))):
    e=json.load(open(f));n=os.path.basename(f)[:-5]
    for k in REQ:
        if not e.get(k): errs.append(f'{n}: {k} が無い')
    if e.get('slug')!=n: errs.append(f'{n}: slug とファイル名が違う')
    for c in e.get('clips',[]):
        if not re.match(r'^https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}(&t=\d+s)?$',c.get('url','')): errs.append(f'{n}: url の形 {c.get("url")}')
        if online:
            import yt
            try: ok=yt.info(c['videoId']).get('playable')=='OK'
            except Exception: ok=False
            if not ok: c['gone']=True
    if online: json.dump(e,open(f,'w'),ensure_ascii=False,indent=1)
    idx.append({k:e.get(k) for k in ('slug','date','title','category','share')}|{'clips':len(e.get('clips',[]))})
idx.sort(key=lambda x:x['date'],reverse=True)
json.dump({'count':len(idx),'events':idx},open(os.path.join(os.path.dirname(__file__),'..','data','index.json'),'w'),ensure_ascii=False,indent=1)
print(len(idx),'events');[print('!',x) for x in errs];sys.exit(1 if errs else 0)
