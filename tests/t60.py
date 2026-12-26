exec(open('/home/claude/slemani_shop_tools/tests/t22.py').read().split("with sync_playwright()")[0])
import json,re,xml.etree.ElementTree as ET
NOW=json.load(open('/home/claude/slemani_shop_tools/data/osm_now.json')); ADD=[]; errs=[]; nid=[900000000000]
def osmr(rt):
    u,m=rt.request.url,rt.request.method; J=lambda o:rt.fulfill(status=200,content_type='application/json',body=json.dumps(o)); T=lambda t:rt.fulfill(status=200,content_type='text/xml',body=t)
    if '/map.json' in u: return J({'elements':NOW+ADD})
    if 'permissions' in u: return J({'permissions':['allow_write_api']})
    if 'nodes.json' in u: ids={int(i) for i in u.split('=')[1].split(',')}; return J({'elements':[e for e in NOW+ADD if e['type']=='node' and e['id'] in ids]})
    if m=='PUT' and u.endswith('create'): return T('77')
    if u.endswith('/upload'):
        X=ET.fromstring(rt.request.post_data); r=''
        for n in X.findall('create/node'):
            nid[0]+=1; ADD.append({'type':'node','id':nid[0],'version':1,'lat':float(n.get('lat')),'lon':float(n.get('lon')),'tags':{t.get('k'):t.get('v') for t in n.findall('tag')}}); r+=f'<node old_id="{n.get("id")}" new_id="{nid[0]}" new_version="1"/>'
        for n in X.findall('modify/node'): MOD.append((n.get('id'),{t.get('k'):t.get('v') for t in n.findall('tag')})); r+=f'<node old_id="{n.get("id")}" new_id="{n.get("id")}" new_version="9"/>'
        return T(f'<diffResult>{r}</diffResult>')
    if m=='PUT': return T('')
    return rt.fallback()
MOD=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for size in ({'width':390,'height':844},{'width':1194,'height':834}):
        ADD.clear(); MOD.clear()
        # an older saved copy: K05 looked at long ago (empty name), K02 ticked, K11 name typed by him, W22 left out
        old={"K02":dict(v="q",name="",ku="",main="ku",tags={"shop":"fabric"},level="0",phone="",more="",ll=[1,1],photo="",node=None,seen=True),"K05":dict(v="",name="",ku="",main="ku",tags={"office":"estate_agent"},level="0",phone="",more="",ll=[1,1],photo="",node=None,seen=True),"K11":dict(v="q",name="",ku="ناوی من",main="ku",tags={"shop":"convenience"},level="0",phone="",more="",ll=[1,1],photo="",node=None,seen=True),"W22":dict(v="no",name="Mega Estate VIP",ku="",main="ku",tags={"office":"estate_agent"},level="0",phone="",more="",ll=[1,1],photo="",node=None,seen=False)}
        c=b.new_context(viewport=size,device_scale_factor=1.5,has_touch=True); c.route('**/*',route2); c.route('**/api.openstreetmap.org/**',osmr)
        c.add_init_script("localStorage.setItem('ssm_osm_token','\"fake\"');if(!localStorage.ssm2_road39_north)localStorage.setItem('ssm2_road39_north',%s)"%json.dumps(json.dumps(old)))
        pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:m.type=='error' and errs.append(m.text)); W=lambda n=700:pg.wait_for_timeout(n)
        pg.goto('http://127.0.0.1:8767/'); W(3000); print(size['width'],pg.evaluate("[D.K02.ku,D.K05&&D.K05.ku,D.K11.ku,D.W22.v]"),pg.locator('#list li').all_inner_texts()[:4])
        pg.select_option('#blk','4'); W(600); pg.screenshot(path=f"/tmp/w/t60_{size['width']}.png"); pg.locator('#bAll').scroll_into_view_if_needed(); pg.screenshot(path=f"/tmp/w/t60b_{size['width']}.png"); print(pg.locator('#bAll').inner_text()); pg.click('#bAll'); W(300); print(pg.locator('#toast').inner_text(),'|',pg.locator('#bUp').inner_text(),pg.locator('#bAll').count())
        for k in range(6):
            if pg.locator('#bUp').is_disabled(): break
            pg.click('#bUp'); W(1500)
            if not pg.evaluate("document.getElementById('dlg').open"): print('no dialog:',pg.locator('#toast').inner_text()); break
            print(pg.locator('#dlg h2').inner_text(),'|',pg.locator('#dlg p').first.inner_text()); 
            if k==0: pg.screenshot(path=f"/tmp/w/t60d_{size['width']}.png")
            pg.click('[data-ok]'); W(1500); print('  ',pg.locator('#toast').inner_text(),'|',pg.locator('#bUp').inner_text())
        print('held:',pg.evaluate("shops.filter(s=>st(s).why).map(s=>label(s)+': '+st(s).why)")); print('added',len(ADD),'updated',[m for m in MOD if m[0]=='12724668001'])
        if size['width']<1000: json.dump([e['tags']|{'_':[e['lat'],e['lon']]} for e in ADD],open('/home/claude/slemani_shop_tools/tests/added.json','w'),ensure_ascii=False)
        pg.evaluate("edit(shops.find(s=>s.id==='K10'))") if False else None
        pg.evaluate("(()=>{D.G0466={...D.G0466,v:''};go(5);edit(shops.find(s=>s.id==='K03'))})()") if False else None
        c.close()
    print('errors',errs[:5])
