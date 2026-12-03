#!/usr/bin/env python3
"""Bluesky に、本文＋YouTube のカード（時刻つき URL 可）で投稿する。
使い方: post_bsky.py "<本文>" <YouTube URL> "<カードの見出し>" "<カードの説明>"
"""
import json,subprocess,urllib.request,datetime,re,sys
text,yt,title,desc=sys.argv[1:5]
vid=re.search(r'v=([A-Za-z0-9_-]{11})',yt).group(1)
pw=subprocess.run(['security','find-generic-password','-s','bluesky spotnow app password','-w'],capture_output=True,text=True).stdout.strip()
H='https://bsky.social/xrpc/'
def call(m,body,tok=None,ct='application/json'):
    h={'Content-Type':ct}
    if tok:h['Authorization']='Bearer '+tok
    data=body if isinstance(body,bytes) else json.dumps(body).encode()
    return json.load(urllib.request.urlopen(urllib.request.Request(H+m,data=data,headers=h)))
s=call('com.atproto.server.createSession',{'identifier':'spotnow.bsky.social','password':pw});t=s['accessJwt'];did=s['did']
fs=[]
for m in re.finditer(r'#(\S+)',text):
    st=len(text[:m.start()].encode());fs.append({'index':{'byteStart':st,'byteEnd':st+len(m.group().encode())},'features':[{'$type':'app.bsky.richtext.facet#tag','tag':m.group(1)}]})
th=None
for q in ('maxresdefault','hqdefault'):
    try: th=urllib.request.urlopen(f'https://i.ytimg.com/vi/{vid}/{q}.jpg').read();break
    except Exception: pass
ext={'uri':yt,'title':title,'description':desc}
if th: ext['thumb']=call('com.atproto.repo.uploadBlob',th,t,'image/jpeg')['blob']
r=call('com.atproto.repo.createRecord',{'repo':did,'collection':'app.bsky.feed.post','record':{'$type':'app.bsky.feed.post','text':text,'facets':fs,'langs':['ja'],'createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00','Z'),'embed':{'$type':'app.bsky.embed.external','external':ext}}},t)
print('https://bsky.app/profile/spotnow.bsky.social/post/'+r['uri'].split('/')[-1])
