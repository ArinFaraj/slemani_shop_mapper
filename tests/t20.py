import sys; s=open('/home/claude/slemani_shop_tools/tests/t8.py').read().split("with sync_playwright()")[0]; exec(s)
sys.path.insert(0,'/tmp/w'); import stack as st,cv2,numpy as np,math
B_=json.load(open(R+'data/osm_buildings.json'))['elements']; k0=st.Z
seen={}
for w in B_:
    if w['type']!='way': continue
    ids=w.get('nodes') or []
    for i,p in zip(ids,w['geometry']): seen[i]={'type':'node','id':i,'lat':p['lat'],'lon':p['lon'],'version':2}
    osm.append({'type':'way','id':w['id'],'version':w['version'],'nodes':ids,'tags':w['tags']})
have={e['id'] for e in osm}; osm+= [n for i,n in seen.items() if i not in have]; print('ways',sum(e['type']=='way' for e in osm),'nodes',len(seen))
cache={}
def tile(q):
    if q in cache: return cache[q]
    z=len(q); x=y=0
    for ch in q: d=int(ch); x=2*x+(d&1); y=2*y+(d>>1)
    f=2**(st.Z-z); X,Y=np.meshgrid((np.arange(256)+.5+x*256)*f,(np.arange(256)+.5+y*256)*f); out=np.full((256,256,3),70,'u1'); best=np.full((256,256),-1.)
    for im,(cx,cy) in st.AE:
        k=im.shape[1]/1920; u=(X-cx)*k+im.shape[1]/2; v=(Y-cy)*k+im.shape[0]/2; ed=np.minimum(np.minimum(u,im.shape[1]-1-u),np.minimum(v,im.shape[0]-14-v)); m=(ed>best)&(ed>1)
        if m.any(): w=cv2.remap(im,u.astype('f4'),v.astype('f4'),cv2.INTER_LINEAR); out[m]=w[m]; best[m]=ed[m]
    cache[q]=cv2.imencode('.jpg',out)[1].tobytes(); return cache[q]
def route2(r):
    u=r.request.url
    if 'virtualearth' in u: return r.fulfill(status=200,content_type='image/jpeg',body=tile(re.search(r'/a(\d+)\.jpeg',u)[1]))
    if 'upload' in u and r.request.method=='POST':
        x=r.request.post_data; sent.append(x); hd={'access-control-allow-origin':'*'}; n=re.findall(r'<(node|way) id="(-?\d+)"',x.split('<delete')[0]); return r.fulfill(body='<diffResult>'+''.join(f'<{t} old_id="{i}" new_id="{i if int(i)>0 else 7000-int(i)}" new_version="1"/>' for t,i in n)+'</diffResult>',headers=hd)
    return route(r)
