#!/usr/bin/env python3
"""YouTube 動画の情報とプレビュー一覧画像を作る。
使い方:
  yt.py search "<検索語>"            -> 上位の videoId / タイトル / チャンネル / 長さ / 公開日
  yt.py info <videoId>               -> タイトル・チャンネル・配信日時・長さ・ライブのアーカイブか・チャプター(JSON)
  yt.py sheet <videoId> <out.png> [開始秒] [終了秒]
                                     -> プレビュー画像を時刻つきで並べた一覧画像（その時刻に何が映っているか確かめる用）
"""
import sys,json,re,urllib.request,urllib.parse,io,os
UA={'User-Agent':'Mozilla/5.0','Accept-Language':'ja'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read()
def initial(html,name):
    m=re.search(name+r'\s*=\s*(\{.+?\});\s*(?:var |</script>)',html,re.S)
    return json.loads(m.group(1)) if m else {}
def search(q):
    h=get('https://www.youtube.com/results?hl=ja&search_query='+urllib.parse.quote(q)).decode()
    d=initial(h,'ytInitialData');out=[]
    def walk(o):
        if isinstance(o,dict):
            if 'videoRenderer' in o:
                v=o['videoRenderer']
                out.append({'id':v.get('videoId'),'title':''.join(r.get('text','') for r in v.get('title',{}).get('runs',[])),
                 'channel':''.join(r.get('text','') for r in v.get('ownerText',{}).get('runs',[])),
                 'length':v.get('lengthText',{}).get('simpleText'),'published':v.get('publishedTimeText',{}).get('simpleText'),
                 'views':v.get('viewCountText',{}).get('simpleText')})
            for x in o.values(): walk(x)
        elif isinstance(o,list):
            for x in o: walk(x)
    walk(d);return out
def player(vid):
    h=get('https://www.youtube.com/watch?hl=ja&v='+vid).decode()
    return initial(h,'ytInitialPlayerResponse'),h
def info(vid):
    p,h=player(vid);vd=p.get('videoDetails',{});mf=p.get('microformat',{}).get('playerMicroformatRenderer',{})
    lsd=mf.get('liveBroadcastDetails',{})
    ch=re.findall(r'"chapterRenderer":\{"title":\{"simpleText":"(.*?)"\},"timeRangeStartMillis":(\d+)',h)
    return {'id':vid,'title':vd.get('title'),'channel':vd.get('author'),'channelId':vd.get('channelId'),'lengthSec':int(vd.get('lengthSeconds') or 0),
     'isLiveNow':vd.get('isLive',False),'wasLive':bool(lsd),'start':lsd.get('startTimestamp'),'end':lsd.get('endTimestamp'),
     'published':mf.get('publishDate'),'views':vd.get('viewCount'),'playable':p.get('playabilityStatus',{}).get('status'),
     'chapters':[{'t':int(ms)//1000,'title':t} for t,ms in ch][:40],'description':(vd.get('shortDescription') or '')[:600]}
def sheet(vid,out,a=None,b=None):
    from PIL import Image,ImageDraw
    p,_=player(vid);spec=p.get('storyboards',{}).get('playerStoryboardSpecRenderer',{}).get('spec')
    if not spec: sys.exit('no storyboard')
    parts=spec.split('|');base=parts[0];L=parts[-1].split('#');lv=len(parts)-2
    w,hh,count,cols,rows,interval,name,sigh=L[0],L[1],L[2],L[3],L[4],L[5],L[6],L[7]
    w,hh,count,cols,rows,interval=int(w),int(hh),int(count),int(cols),int(rows),int(interval)
    if interval==0: interval=int(info(vid)['lengthSec']*1000/max(count,1))
    url=base.replace('$L',str(lv)).replace('$N',name)
    frames=[];per=cols*rows
    for page in range((count+per-1)//per):
        u=url.replace('$M',str(page))+('&sigh='+sigh if sigh else '')
        try: img=Image.open(io.BytesIO(get(u)))
        except Exception: break
        for k in range(per):
            i=page*per+k
            if i>=count: break
            t=i*interval/1000
            if (a is not None and t<a) or (b is not None and t>b): continue
            frames.append((t,img.crop(((k%cols)*w,(k//cols)*hh,(k%cols+1)*w,(k//cols+1)*hh))))
    if len(frames)>120: step=len(frames)/120; frames=[frames[int(i*step)] for i in range(120)]
    C=10;R=(len(frames)+C-1)//C;S=Image.new('RGB',(C*w,R*(hh+14)),'white');d=ImageDraw.Draw(S)
    for i,(t,f) in enumerate(frames):
        x=(i%C)*w;y=(i//C)*(hh+14);S.paste(f,(x,y+14));d.text((x+2,y),f'{int(t//3600)}:{int(t%3600//60):02d}:{int(t%60):02d}',fill='black')
    S.save(out);print(out,len(frames),'frames, interval',interval/1000,'s')
if __name__=='__main__':
    c=sys.argv[1]
    if c=='search': print(json.dumps(search(sys.argv[2])[:15],ensure_ascii=False,indent=1))
    elif c=='info': print(json.dumps(info(sys.argv[2]),ensure_ascii=False,indent=1))
    elif c=='sheet': sheet(sys.argv[2],sys.argv[3],*(float(x) for x in sys.argv[4:6]))
