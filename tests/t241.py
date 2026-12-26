exec(open('/home/claude/slemani_shop_tools/tests/t60.py').read().split("\nwith sync_playwright()")[0])
import json, re, xml.dom.minidom as M
E0={(e['type'],e['id']):e for e in json.load(open('/home/claude/slemani_shop_tools/data/osm_now.json'))}
RAW=[]; _o=osmr
def o2(rt):
    u=rt.request.url; m=re.search(r'/ways\.json\?ways=([\d,]+)',u)
    if m: return rt.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[E0[('way',int(i))] for i in m[1].split(',')]}))
    if u.endswith('/upload'): RAW.append(rt.request.post_data)
    return _o(rt)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':1194,'height':834}); c.route('**/*',route2); c.route('**/api.openstreetmap.org/**',o2); c.add_init_script("localStorage.setItem('ssm_osm_token','\"fake\"');localStorage.setItem('ssm_side','\"south\"')"); pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('http://127.0.0.1:8767/'); pg.wait_for_timeout(3000)
    pg.click('#bFix'); pg.wait_for_timeout(1500); pg.screenshot(path='/tmp/w/t241.png'); print(pg.locator('#dlg').inner_text())
    for x in pg.locator('#dlg input[type=checkbox]').all(): x.check()
    pg.click('#dlg [data-ok]'); pg.wait_for_timeout(1500); print(pg.locator('#toast').inner_text(),errs)
    for r in RAW:
        for w in M.parseString(r).getElementsByTagName('way'):
            o=E0[('way',int(w.getAttribute('id')))]; q={x.getAttribute('k'):x.getAttribute('v') for x in w.getElementsByTagName('tag')}; print(w.getAttribute('id'),w.parentNode.tagName,w.getAttribute('version'),'removed',{k:v for k,v in o['tags'].items() if k not in q},'nodes same',[int(x.getAttribute('ref')) for x in w.getElementsByTagName('nd')]==o['nodes'],'kept',q)
