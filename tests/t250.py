exec(open('/home/claude/slemani_shop_tools/tests/t60.py').read().split("\nwith sync_playwright()")[0])
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':1194,'height':834}); c.route('**/*',route2); pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('http://127.0.0.1:8767/buildings.html'); pg.wait_for_timeout(4000); print([x for x in pg.locator('button:visible').all_inner_texts()][:30],errs); pg.screenshot(path='/tmp/w/t250.png')
