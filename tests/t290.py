exec(open('/home/claude/slemani_shop_tools/tests/t270.py').read().split("\nwith sync_playwright()")[0])
def o4(rt):
    u=rt.request.url
    if re.search(r'/node/\d+/ways\.json',u): return rt.fulfill(status=200,content_type='application/json',body='{"elements":[]}')
    return o3(rt)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); c.route('**/*',route2); c.route('**/api.openstreetmap.org/**',o4); c.add_init_script("localStorage.setItem('ssm_osm_token','\"fake\"');localStorage.setItem('ssm_side','\"south\"')"); pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('http://127.0.0.1:8767/'); pg.wait_for_timeout(3500); print(pg.locator('#bFix').inner_text()); pg.click('#bFix'); pg.wait_for_timeout(1500); pg.screenshot(path='/tmp/w/t290.png'); print(pg.locator('#dlg').inner_text()[:260].replace('\n',' | ')); print('ticked',pg.locator('#dlg input[type=checkbox]:checked').count(),'of',pg.locator('#dlg input[type=checkbox]').count(),'disabled',pg.locator('#dlg input[disabled]').count()); pg.click('#dlg [data-ok]'); pg.wait_for_timeout(1800); print(pg.locator('#toast').inner_text(),errs,'| button after:',pg.locator('#bFix').inner_text() if pg.locator('#bFix').is_visible() else 'gone')
    d=M.parseString(RAW[-1]); 
    for q in ('modify','delete'):
        for w in [n for e in d.getElementsByTagName(q) for n in e.getElementsByTagName('node')]: o=E0[('node',int(w.getAttribute('id')))]; t={x.getAttribute('k'):x.getAttribute('v') for x in w.getElementsByTagName('tag')}; print(q,w.getAttribute('id'),'v',w.getAttribute('version'),o['tags'].get('name') or o['tags'].get('name:en'),t if q=='modify' else '')
