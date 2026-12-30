"""python3 tests/sign_views.py: several views of each sign on the shops page, section 291, against a fake OSM. Needs Leaflet as tests/shops_page.py does. Pictures go to /tmp."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,re,subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(["python3","-m","http.server","8770","-d",ROOT+"/shop_mapper"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1); errs=[]; missing=[]
ok=lambda n,c:print('ok  ' if c else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch()
    for sid in ('s291',):   # 198 is finished, its cut-outs are in the release
        els=json.load(open(ROOT+f'/data/{sid}/osm_now.json')); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
        c.route(re.compile(r'https://api\.openstreetmap\.org/.*'),lambda r:r.fulfill(json={'elements':els},headers={'access-control-allow-origin':'*'}))
        c.route(re.compile(r'.*leaflet\.(js|css)$'),lambda r:r.fulfill(path='/tmp/leaf/package/dist/'+r.request.url.split('/')[-1]))
        c.route(re.compile(r'.*(mapillary|virtualearth)\.(com|net)/.*'),lambda r:r.abort())
        g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.on('response',lambda r:r.status>=400 and missing.append(r.url))
        g.goto(f'http://localhost:8770/shops.html?s={sid}'); g.wait_for_timeout(1500); print(sid)
        n=g.evaluate("S.findIndex(s=>state(s)!='up'&&s.signs.every(n=>typeof n=='number')&&s.views.length>5&&s.views[0].p===s.mapillary)"); g.evaluate(f"set(S[{n}],{{v:'q',name:'KEEP'}});go({n})"); g.wait_for_timeout(300); g.screenshot(path=f'/tmp/{sid}_1.png')
        B='#pics .views button'; ok('Claude\'s choice is marked and used',g.inner_text(B+'.on b')=="✓ Used · Claude's")
        k=g.evaluate(f"S[{n}].views.length-1"); q=g.evaluate(f"S[{n}].views[{k}]"); was=g.evaluate(f"cur(S[{n}]).check_date"); g.click(f'{B} >> nth={k}'); g.wait_for_timeout(300); g.screenshot(path=f'/tmp/{sid}_2.png')
        ok('tapped photo is the tag',f"mapillary={q['p']}" in g.inner_text('#pre') and g.get_attribute(B+'.on','data-p')==q['p'] and q['p'] in g.get_attribute('#pics > img','src'))
        ok('last seen never goes back',g.evaluate(f"cur(S[{n}]).check_date")==max(was,q['day'])); ok('name stays, tick has to be given again',g.evaluate(f"cur(S[{n}]).name")=='KEEP' and g.evaluate(f"state(S[{n}])")!='q')
        g.reload(); g.wait_for_timeout(1200); ok('kept after a reload',g.get_attribute(B+'.on','data-p')==q['p']); g.click(f'{B} >> nth=0'); ok('back to Claude\'s',g.evaluate(f"cur(S[{n}]).mapillary===S[{n}].mapillary"))
        g.evaluate(f"set(S[{n}],{{v:'up'}});go({n})"); g.click(f'{B} >> nth=2'); ok('in OSM: only shown larger',g.evaluate(f"cur(S[{n}]).mapillary===S[{n}].mapillary") and g.evaluate(f"state(S[{n}])")=='up' and g.evaluate(f"S[{n}].views[2].p") in g.get_attribute('#pics > img','src'))
        for m in range(g.evaluate('S.length')): g.evaluate(f'go({m})'); g.wait_for_timeout(60)
        ok('every shop shows a picture',g.evaluate("S.every(s=>{photos(s);return !!$('pics').querySelector('img,iframe')})")); ok('no wider than the phone',g.evaluate('document.documentElement.scrollWidth')==390)
        m=g.evaluate("S.findIndex(s=>s.views.length&&!s.views.some(v=>v.p===s.mapillary))"); g.evaluate(f'go({m})'); g.wait_for_timeout(300); g.screenshot(path=f'/tmp/{sid}_3.png'); m=g.evaluate("S.findIndex(s=>!s.views.length)"); g.evaluate(f'go({m})'); ok('no sign found: as before',not g.query_selector('#pics .views') and bool(g.query_selector('#pics iframe')))
    # a finished section has no cut-outs on the site (finish_section.py): the whole photo, and another one can still be chosen
    c=b.new_context(viewport={'width':390,'height':844}); els=json.load(open(ROOT+'/data/s198/osm_now.json')); asked=[]
    c.route(re.compile(r'https://api\.openstreetmap\.org/.*'),lambda r:r.fulfill(json={'elements':els},headers={'access-control-allow-origin':'*'})); c.route(re.compile(r'.*leaflet\.(js|css)$'),lambda r:r.fulfill(path='/tmp/leaf/package/dist/'+r.request.url.split('/')[-1])); c.route(re.compile(r'.*(mapillary|virtualearth)\.(com|net)/.*'),lambda r:r.abort())
    g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.on('request',lambda r:asked.append(r.url)); g.on('response',lambda r:r.status>=400 and missing.append(r.url)); g.goto('http://localhost:8770/shops.html?s=s198'); g.wait_for_timeout(1500); print('s198, finished')
    ok('every shop shows its Mapillary photo',g.evaluate("S.length===68&&S.every((s,n)=>{go(n);const f=$('pics').querySelector('iframe');return f&&f.src.includes('image_key='+used(s))&&!$('pics').querySelector('img')})")); ok('no cut-out is asked for',not any('/signs/' in u or '/sign_views/' in u for u in asked))
    g.click('text=Other photos'); g.wait_for_timeout(400); ok('other photos still open','No other photos' not in g.inner_text('body') and bool(g.query_selector('#pics iframe'))); X='987654321098765'; g.fill('#fPic',X); g.press('#fPic','Enter'); g.wait_for_timeout(300); ok('another photo can be chosen','Put 1 new photo into OSM' in g.inner_text('header'))
print('errors',errs,'missing',missing[:5]); srv.kill()
