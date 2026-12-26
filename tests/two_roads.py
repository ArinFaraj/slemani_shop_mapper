"""Two roads on one site: a copy of the site with a pretend second road in roads/test/ (made in /tmp/site). Nothing is sent to OSM."""
import functools, http.server, threading
exec(open('/home/claude/slemani_shop_tools/tests/t270.py').read().split("\nwith sync_playwright()")[0])
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1', 8799), functools.partial(H, directory='/tmp/site')).serve_forever, daemon=True).start()
B = 'http://127.0.0.1:8799/'; seen = []
def mine(r): seen.append(r.request.url.replace(B, '')); r.continue_()
with sync_playwright() as p:
    b = p.chromium.launch()
    for vp in ({'width': 1194, 'height': 834}, {'width': 390, 'height': 844}):
        c = b.new_context(viewport=vp); c.route('**/*', route2); c.route('**/api.openstreetmap.org/**', o3); c.route(B + '**', mine); c.add_init_script("localStorage.setItem('ssm_osm_token','\"fake\"');localStorage.setItem('ssm_bhelp2','1')")
        g = c.new_page(); g.on('pageerror', lambda e: errs.append(str(e))); W = lambda n=2500: g.wait_for_timeout(n); n = 'pad' if vp['width'] > 500 else 'phone'
        g.goto(B); W(); print(n, 'opens', g.locator('#roadSel').input_value(), g.locator('#sideSel').inner_text().split('\n'), g.locator('#prog').inner_text() or '-')
        g.screenshot(path=f'/tmp/w/two_{n}.png'); seen.clear(); g.select_option('#roadSel', 'test'); W(3500); print('  second road', g.url, g.locator('#sideSel').inner_text().split('\n'), sorted({s.split('?')[0] for s in seen if 'json' in s}), [s for s in seen if 'strip/' in s][:1])
        g.goto(B + 'buildings.html'); W(4000); print('  buildings page', g.locator('#roadSel').input_value(), '|', (g.locator('h1').first.inner_text() if g.locator('h1').count() else ''), '|', sorted({s.split('?')[0] for s in seen if 'buildings.json' in s or 'fix.json' in s}), g.evaluate("[noteOf(D.b[1]), ourNote(noteOf(D.b[1])), ourNote('Building 1 between side streets 117-16 and 117-6, north side of Jamal Erfan street, counted from the west'), ourNote('a note by someone')]"))
        g.screenshot(path=f'/tmp/w/twob_{n}.png'); g.goto(B); W(1500); print('  comes back to', g.locator('#roadSel').input_value()); g.goto(B + '?road=road39'); W(1500); print('  link opens', g.locator('#roadSel').input_value())
    print('errors', errs)
