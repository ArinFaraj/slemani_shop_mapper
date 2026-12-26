exec(open('/home/claude/slemani_shop_tools/tests/t60.py').read().split("\nwith sync_playwright()")[0])
import json, xml.dom.minidom as M
RAW=[]; _o=osmr
def o2(rt):
    if '/ways.json' in rt.request.url: return rt.fulfill(status=200,content_type='application/json',body='{"elements":[]}')
    if rt.request.url.endswith('/upload'): RAW.append(rt.request.post_data)
    return _o(rt)
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in ((1194,834),):
        RAW.clear(); c=b.new_context(viewport={'width':w,'height':h}); c.route('**/*',route2); c.route('**/api.openstreetmap.org/**',o2); c.add_init_script("localStorage.setItem('ssm_osm_token','\"fake\"');localStorage.setItem('ssm_side','\"south\"')"); pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('http://127.0.0.1:8767/'); pg.wait_for_timeout(3000)
        print(pg.locator('#prog').inner_text()); pg.locator('button',has_text='Tick all').first.click(); pg.wait_for_timeout(900)
        if pg.locator('#dlg[open]').count(): print(pg.locator('#dlg').inner_text()[:300]); pg.locator('#dlg [data-ok]').click(); pg.wait_for_timeout(900)
        print(pg.locator('#bUp').inner_text(),pg.locator('#toast').inner_text()); pg.click('#bUp'); pg.wait_for_timeout(1500); print(pg.locator('#dlg').inner_text()[:500].replace('\n',' | ')); pg.screenshot(path=f'/tmp/w/t240u_{w}.png'); pg.keyboard.press('Escape'); pg.wait_for_timeout(500); print(pg.locator('#toast').inner_text())
        if RAW:
            d=M.parseString(RAW[0]); print({t:len([n for q in d.getElementsByTagName(t) for n in q.getElementsByTagName('node')]) for t in ('create','modify','delete')})
            for n in [n for q in d.getElementsByTagName('modify') for n in q.getElementsByTagName('node')]: print(n.getAttribute('id'),{x.getAttribute('k'):x.getAttribute('v') for x in n.getElementsByTagName('tag')})
        if pg.locator('#bFix').is_visible():
            pg.click('#bFix'); pg.wait_for_timeout(1200); print(pg.locator('#dlg').inner_text()[:900]); pg.screenshot(path=f'/tmp/w/t240f_{w}.png'); pg.keyboard.press('Escape')
        pg.wait_for_timeout(500); pg.evaluate("(()=>{const s=document.querySelector('#blk')||[...document.querySelectorAll('select')].find(q=>/Block/.test(q.textContent)); s.value=s.options[11].value; s.dispatchEvent(new Event('change',{bubbles:true}))})()"); pg.wait_for_timeout(2500); pg.screenshot(path=f'/tmp/w/t240b_{w}.png'); c.close()
    print(errs)
