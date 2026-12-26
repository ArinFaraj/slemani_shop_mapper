"""The claim map on phone and iPad, with made-up claims from GitHub. Nothing is sent."""
exec(open('/home/claude/slemani_shop_tools/tests/t270.py').read().split("\nwith sync_playwright()")[0])
D = json.load(open('/home/claude/slemani_shop_mapper/sections.json'))['sections']; free = [s['id'] for s in D if s['e'] == 'ready' and not s.get('state')]
def iss(n, i, state='open', reason=None, lb=()): return {'title': f'Section {i}: x', 'state': state, 'state_reason': reason, 'labels': [{'name': x} for x in ('claim', *lb)], 'user': {'login': f'helper{n}'}, 'html_url': f'https://github.com/rawazrauf/slemani_shop_mapper/issues/{n}'}
ISS = [iss(1, free[0]), iss(2, free[1], lb=['approved']), iss(3, free[2], lb=['approved', 'prepared']), iss(4, free[3], 'closed', 'completed'), iss(5, free[4], 'closed', 'not_planned'), {**iss(6, '999'), 'title': '<img src=x onerror=alert(1)>'}]
with sync_playwright() as p:
    b = p.chromium.launch()
    for vp in ({'width': 390, 'height': 844}, {'width': 1194, 'height': 834}):
        c = b.new_context(viewport=vp, device_scale_factor=2, has_touch=True); c.route('**/*', route2); c.route('https://api.github.com/**', lambda r: r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(ISS)))
        g = c.new_page(); g.on('pageerror', lambda e: errs.append(str(e))); W = lambda n=900: g.wait_for_timeout(n); n = vp['width']
        g.goto('http://127.0.0.1:8767/claim.html'); W(2500); print(n, g.locator('#chips').inner_text().replace('\n', ' '), '|', g.evaluate("[document.documentElement.scrollWidth, innerWidth]")); g.screenshot(path=f'/tmp/w/cl_{n}_a.png')
        for i in free[:5]: g.evaluate(f"pick(by.get('{i}'))"); W(150); print('  ', i, g.locator('#card .st').inner_text(), '|', g.locator('#card p').nth(-1 if i != free[4] else 1).inner_text()[:80])
        g.goto(f'http://127.0.0.1:8767/claim.html?preview=1&s={free[5]}'); W(2500); g.screenshot(path=f'/tmp/w/cl_{n}_b.png'); print('  ', [a.get_attribute('href')[:420] for a in g.locator('.go a').all()][:1 if n > 400 else 2])
        g.fill('#no', next(s['id'] for s in D if s['e'] == 'film' and s['signs'] > 100)); g.keyboard.press('Enter'); W(900); print('  ', g.locator('#card').inner_text().replace('\n', ' | ')[:230])
    print('errors', errs)
