exec(open('/home/claude/slemani_shop_tools/tests/t241.py').read().split("\nwith sync_playwright()")[0])
E=json.load(open('/home/claude/slemani_shop_tools/data/osm_now.json')); E0.update({(e['type'],e['id']):e for e in E})
def o3(rt):
    u=rt.request.url
    if '/map.json' in u: return rt.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':E}))
    m=re.search(r'/nodes\.json\?nodes=([\d,]+)',u)
    if m: return rt.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[E0[('node',int(i))] for i in m[1].split(',')]}))
    return o2(rt)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':1194,'height':834}); c.route('**/*',route2); c.route('**/api.openstreetmap.org/**',o3); c.add_init_script("localStorage.setItem('ssm_osm_token','\"fake\"');localStorage.setItem('ssm_side','\"south\"')"); pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('http://127.0.0.1:8767/'); pg.wait_for_timeout(3500)
    print(pg.locator('#prog').inner_text(),'|',pg.locator('#bFix').inner_text(),'|',pg.locator('#blk').inner_text().replace('\n',' / ')[:600])
    pg.evaluate("shops.filter(s=>!s.done).forEach(s=>{const d=D[s.id]={...st(s)};d.v='q'}); save()"); pg.reload(); pg.wait_for_timeout(3000); print(pg.locator('#bUp').inner_text()); pg.click('#bUp'); pg.wait_for_timeout(1500); print(pg.locator('#dlg').inner_text()[:200].replace('\n',' | '),'| held:',pg.evaluate("shops.filter(s=>D[s.id]&&D[s.id].why).map(s=>[s.name||s.kn,D[s.id].why])")); pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    pg.click('#bFix'); pg.wait_for_timeout(1500); pg.screenshot(path='/tmp/w/t270.png'); print(pg.locator('#dlg').inner_text()[:1800]); pg.click('#dlg [data-ok]'); pg.wait_for_timeout(1500); print(pg.locator('#toast').inner_text(),errs)
    for r in RAW:
        for t in ('node','way'):
            for w in M.parseString(r).getElementsByTagName(t): o=E0[(t,int(w.getAttribute('id')))]; q={x.getAttribute('k'):x.getAttribute('v') for x in w.getElementsByTagName('tag')}; print(t,w.getAttribute('id'),{k:(o['tags'].get(k),q.get(k)) for k in set(q)|set(o['tags']) if q.get(k)!=o['tags'].get(k)})
