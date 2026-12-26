exec(open('/home/claude/slemani_shop_tools/tests/t220.py').read().split("\nwith sync_playwright()")[0])
LN=json.load(open('/home/claude/slemani_shop_tools/data/osm_lines.json')); have={(e['type'],e['id']) for e in NOW}; NOW+=[e for e in LN if (e['type'],e['id']) not in have]
F=json.load(open('/home/claude/slemani_shop_mapper/fix.json'))
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':396,'height':800},device_scale_factor=2,has_touch=True); c.route('**/*',route2); c.route('**/api.openstreetmap.org/**',osmw); c.add_init_script("localStorage.setItem('ssm_osm_token','\"fake\"');localStorage.setItem('ssm_bhelp2','1')"); pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('http://127.0.0.1:8767/buildings.html'); pg.wait_for_timeout(4000)
    B4={e['id']:json.loads(json.dumps(e)) for e in NOW if e['type']=='node'}
    for k in (0,1):
        print(pg.locator('#card').inner_text()[:420].replace('\n',' / ')); pg.click('#fix'); pg.wait_for_timeout(1500); pg.screenshot(path=f'/tmp/w/fy{k}.png'); print(pg.locator('#dlg').inner_text()[:900]); SENT.clear(); pg.click('#dlg [data-ok]'); pg.wait_for_timeout(4500); print(pg.locator('#toast').inner_text()); x=next(s for s in SENT if 'osmChange' in s); d=M.parseString(x); nn=[n for n in d.getElementsByTagName('node')]; print('nodes',len(nn),'ways',len(d.getElementsByTagName('way')),'deletes',len(d.getElementsByTagName('delete')))
        for n in nn:
            i=int(n.getAttribute('id')); t={q.getAttribute('k'):q.getAttribute('v') for q in n.getElementsByTagName('tag')}; assert t==(B4[i].get('tags') or {}),i; assert [float(n.getAttribute('lat')),float(n.getAttribute('lon'))]==F[k]['nodes'][str(i)]
    print('left:',pg.locator('#fix').count(),errs)
