exec(open('/home/claude/slemani_shop_tools/tests/t200.py').read().split("\nwith sync_playwright()")[0].replace("NOW and","NOW and"))
_o=osmw
def osmw(route):
    q=route.request; NM={e['id']:e for e in NOW if e['type']=='node'}
    if 'nodes.json' in q.url: return route.fulfill(content_type='application/json',body=json.dumps({'elements':[NM[int(i)] for i in q.url.split('=')[1].split(',') if int(i) in NM]}))
    if q.url.endswith('/upload'):
        d=M.parseString(q.post_data)
        for n in d.getElementsByTagName('modify')[0].getElementsByTagName('node'): e=NM[int(n.getAttribute('id'))]; assert int(n.getAttribute('version'))==e['version']; e.update(version=e['version']+1,lat=float(n.getAttribute('lat')),lon=float(n.getAttribute('lon')))
    return _o(route)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':396,'height':800},device_scale_factor=2,has_touch=True); c.route('**/*',route2); c.route('**/api.openstreetmap.org/**',osmw); c.add_init_script("localStorage.setItem('ssm_osm_token','\"fake\"');localStorage.setItem('ssm_bhelp2','1')"); pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('http://127.0.0.1:8767/buildings.html'); pg.wait_for_timeout(4000)
    print(pg.locator('#card').inner_text()[:420].replace('\n',' / ')); pg.click('#fix'); pg.wait_for_timeout(1200); pg.screenshot(path='/tmp/w/fx1.png'); SENT.clear(); pg.click('[data-ok]'); pg.wait_for_timeout(4000); x=next(s for s in SENT if 'osmChange' in s); print(x[:700]); print(pg.locator('#toast').inner_text()); print('then:',pg.locator('#card').inner_text()[:330].replace('\n',' / ')); pg.click('#fix'); pg.wait_for_timeout(1000); pg.screenshot(path='/tmp/w/fx2.png'); print(pg.locator('#dlg').inner_text()[:600]); pg.click('#fixNo'); pg.wait_for_timeout(1200); print('left alone:',pg.locator('#fix').count()); print(errs)
