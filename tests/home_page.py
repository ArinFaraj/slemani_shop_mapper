"""python3 tests/home_page.py: The home page against a fake OSM and GitHub: what is waiting, things that drop off, the login for every page, road.html.
Needs Leaflet 1.9.4 in /tmp/leaf/package (npm pack leaflet@1.9.4). Pictures go to /tmp."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,re,subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(["python3","-m","http.server","8768","-d",ROOT+"/shop_mapper"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
E1=json.load(open(ROOT+'/data/s198/osm_now.json'));E2=json.load(open(ROOT+'/data/around_s291.json')); els=list({(e['type'],e['id']):e for e in E1+E2}.values()); I={(e['type'],e['id']):e for e in els}; moved=set(); errs=[]; calls=[]
def osm(r):
    u=r.request.url; calls.append(u); J=lambda o,s=200:r.fulfill(status=s,json=o,headers={'access-control-allow-origin':'*'})
    if 'map.json' in u: return J({'elements':els})
    m=re.search(r'/(way|node)/(\d+)',u)
    if not m: return J({'permissions':['allow_write_api'],'elements':[]})
    e=I.get((m[1],int(m[2])))
    if not e: return J({},410)
    L=[e]+[I[('node',n)] for n in e.get('nodes',[]) if ('node',n) in I]
    if int(m[2]) in moved: L[-1]=dict(L[-1],timestamp='2026-12-29T09:00:00Z')
    return J({'elements':L})
gh=[dict(number=9,title='Section 200: <img src=x onerror=alert(1)> (prepare)',labels=[dict(name='claim')],html_url='https://github.com/rawazrauf/slemani_shop_mapper/issues/9')]
B='http://localhost:8768/'
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
    c.route(re.compile(r'https://api\.openstreetmap\.org/.*'),osm); c.route(re.compile(r'https://api\.github\.com/.*'),lambda r:r.fulfill(json=gh,headers={'access-control-allow-origin':'*'}))
    c.route(re.compile(r'https://www\.openstreetmap\.org/oauth2/token'),lambda r:r.fulfill(json={'access_token':'fake'},headers={'access-control-allow-origin':'*'}))
    c.route(re.compile(r'.*leaflet\.(js|css)$'),lambda r:r.fulfill(path='/tmp/leaf/package/dist/'+r.request.url.split('/')[-1]))
    c.route(re.compile(r'.*(mapillary|virtualearth|arcgisonline|tile\.openstreetmap)\.(com|net|org)/.*'),lambda r:r.abort())
    g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.on('dialog',lambda d:(errs.append('dialog'),d.dismiss()))
    done=lambda: g.wait_for_function("!document.getElementById('sum').textContent.startsWith('Reading')")
    g.goto(B); done(); print(g.inner_text('#sum')); print(g.inner_text('#todo')); g.screenshot(path='/tmp/h.png',full_page=True); print('width',g.evaluate('document.documentElement.scrollWidth'),'calls',len(calls))
    moved|={302959884,302959886,455747373,1564081818,895224010}; g.click('#again'); g.wait_for_timeout(300); done(); g.click('.hide[data-k^="895224009"]'); g.wait_for_timeout(300); done(); print('after moving:',g.inner_text('#sum'),'|',g.locator('.card').nth(2).inner_text()[:220].replace('\n',' / '))
    for back in ('shops.html?s=s291','road.html','https://evil.example/',None):
        g.goto(B+'claim.html'); g.evaluate("b=>{sessionStorage.setItem('ssm_pkce',JSON.stringify({verifier:'v',state:'x'}));localStorage.removeItem('ssm_osm_token');b?sessionStorage.setItem('ssm_back',b):sessionStorage.removeItem('ssm_back')}",back); g.goto(B+'index.html?code=1&state=x'); g.wait_for_timeout(1200); print('login back to',back,'->',g.url,g.evaluate("localStorage.getItem('ssm_osm_token')"))
    g.goto(B+'road.html'); g.wait_for_timeout(2500); print('road page:',g.inner_text('#prog'),g.locator('#sideSel').inner_text().replace('\n','/'))
    g.goto(B+'road.html?side=south'); g.wait_for_timeout(2500); print('south:',g.inner_text('#prog'),g.eval_on_selector('#sideSel','e=>e.value'),g.url); g.screenshot(path='/tmp/s.png')
    g.goto(B+'?road=road39'); g.wait_for_timeout(1500); print('old link ->',g.url)
finally: srv.kill()
print('errors',errs)
