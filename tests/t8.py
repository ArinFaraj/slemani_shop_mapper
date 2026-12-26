import json,threading,http.server,re
from playwright.sync_api import sync_playwright
R='/home/claude/slemani_shop_tools/'
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=R+'shop_mapper',**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8767),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
osm=[e for e in json.load(open(R+'data/osm_area.json'))['elements'] if e['type']=='node']
for e in osm: e['version']=3; e['visible']=True
osm.append({'type':'node','id':555,'lat':35.57048,'lon':45.39475,'version':1,'tags':{'shop':'tobacco','name':'Hookah Slemani'}})
sent=[]
def route(r):
    u=r.request.url;m=r.request.method; hd={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
    if 'jsdelivr' in u: return r.fulfill(path='/tmp/lf/package/dist/'+u.split('/dist/')[1])
    if 'api.openstreetmap.org' in u:
        if m=='OPTIONS': return r.fulfill(status=200,headers=hd)
        if 'permissions' in u: return r.fulfill(json={'permissions':['allow_write_api']},headers=hd)
        if 'map.json' in u: return r.fulfill(json={'elements':osm},headers=hd)
        if 'nodes.json' in u: ids=[int(x) for x in u.split('nodes=')[1].split(',')]; return r.fulfill(json={'elements':[e for e in osm if e['id'] in ids]},headers=hd)
        if 'create' in u: sent.append(r.request.post_data); return r.fulfill(body='999',headers=hd)
        if 'upload' in u:
            x=r.request.post_data; sent.append(x); ids=re.findall(r'<node id="(-?\d+)"',x); return r.fulfill(body='<diffResult>'+''.join(f'<node old_id="{i}" new_id="{i if int(i)>0 else 7000-int(i)}" new_version="1"/>' for i in ids)+'</diffResult>',headers=hd)
        return r.fulfill(body='',headers=hd)
    if '127.0.0.1' in u: return r.continue_()
    return r.fulfill(status=200,content_type='image/svg+xml',body='<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256"><rect width="256" height="256" fill="#6b6a5c" stroke="#777"/></svg>')
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    c=b.new_context(viewport={'width':1194,'height':834},device_scale_factor=1.5,has_touch=True); c.route('**/*',route); c.add_init_script("localStorage.getItem('ssm_osm_token')||localStorage.setItem('ssm_osm_token','\"fake\"')")
    pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:m.type=='error' and errs.append(m.text)); g=lambda s:pg.locator(s).inner_text()
    pg.goto('http://127.0.0.1:8767/index.html'); pg.wait_for_timeout(1500); pg.select_option('#blk','4'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('#strip').scrollLeft=3300"); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/w/n1.png')
    print(g('#bOk'),'|',g('#prog')); before=pg.evaluate("st(shops.find(s=>s.id==='K03')).ll")
    pg.click('#mv'); pin=pg.locator('.pin').nth(10).bounding_box(); pg.mouse.move(pin['x']+13,pin['y']+13); pg.mouse.down(); pg.mouse.move(pin['x']+40,pin['y']+20,steps=5); pg.mouse.up(); print('moved with block',before,pg.evaluate("st(shops.find(s=>s.id==='K03')).ll")); pg.click('#mv')
    pg.click('#bOk'); print(g('#toast'),'|',g('#bOk'),'|',g('#bUp')); pg.click('#bOk'); pg.wait_for_timeout(700); pg.screenshot(path='/tmp/w/n2.png'); print('editor for',pg.input_value('#fName')); pg.click('#eNo')
    for i in range(15): pg.select_option('#blk',str(i)); t=g('#bOk'); ('tick' in t) and pg.click('#bOk')
    pg.select_option('#blk','4'); pg.locator('#list li',has_text='Kurdish sign').first.locator('button').click(); pg.click('#eOk'); print('kurdish guard:',g('#toast')); pg.fill('#fKu','تێست'); pg.click('#eOk'); print(g('#bUp'))
    pg.click('#bAdd'); bb=pg.locator('#strip').bounding_box(); pg.mouse.click(bb['x']+600,bb['y']+bb['height']-14); pg.wait_for_timeout(300); pg.fill('#fName','Missed one'); pg.select_option('#fType',label='Gifts'); pg.click('#eOk'); print('added',g('#bUp'))
    pg.click('#bUp'); pg.wait_for_timeout(900); print(g('#dlg h2'),'|',pg.locator('#dlg p').first.inner_text()); pg.screenshot(path='/tmp/w/n3.png'); pg.click('[data-ok]'); pg.wait_for_timeout(1500); print(g('#toast'),'|',g('#bUp'),'|',g('#prog'))
    x=sent[1]; print(sent[0][:420]); print(x.count('<node id="-'),'created'); print('\n'.join(re.findall(r'<modify>.*',x)[0].replace('<node','\n<node').split('\n')[1:]) if '<modify>' in x else 'no mods')
    print('missing type:',[n for n in re.findall(r'<node.*?</node>',x) if not re.search(r'k="(shop|amenity|office|leisure|craft)"',n)])
    print(pg.evaluate("shops.filter(s=>st(s).why).map(s=>s.name+': '+st(s).why)")); pg.reload(); pg.wait_for_timeout(1200); print('reload',g('#prog'),pg.input_value('#blk'))
    q=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); q.route('**/*',route); z=q.new_page(); z.on('pageerror',lambda e:errs.append(str(e))); z.goto('http://127.0.0.1:8767/index.html'); z.wait_for_timeout(1200); z.select_option('#blk','4'); z.wait_for_timeout(500); z.evaluate("document.querySelector('#strip').scrollLeft=700"); z.wait_for_timeout(300); z.screenshot(path='/tmp/w/n4.png'); print('phone width',z.evaluate('document.documentElement.scrollWidth')); print('errors',errs); b.close()
