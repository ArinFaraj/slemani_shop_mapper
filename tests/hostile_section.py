"""Can a hostile map file from a pull request run code in section.html, which holds OSM logins? python3 tests/hostile_section.py
The check .github/check_road.py only stops "<"; quote marks have to be stopped by the page itself. Every text of the section gets an attribute smuggled in, and none may arrive."""
import sys
failed = []
src=open("tests/section_page.py",encoding="utf8").read(); i=src.index('    ready = lambda'); body=src[:i]+'''    import json as J, copy
    X = '" autofocus onfocus="window.PWN=1" onerror="window.PWN=2" onmouseover="window.PWN=3" x="'
    G0 = J.load(open("shop_mapper/sections/s198.geojson")); S0 = J.load(open("shop_mapper/sections/s198/left.json"))
    def spoil(v, k=""):
        if isinstance(v, str): return v if k in ("type",) else v + X
        if isinstance(v, dict): return {a: (b if a in ("geometry", "id", "side", "line", "lean") else spoil(b, a)) for a, b in v.items()}
        if isinstance(v, list): return [spoil(q, k) for q in v]
        return v
    bads = {"every text": spoil(G0), "numbers as text": None, "id": None, "lean": None}
    n = copy.deepcopy(G0)
    for f in n["features"]: f["properties"].update({"building:levels": "3" + X, "order": "1" + X, "guess": X, "levels_sure": X, "photos": [X, "1" + X]})
    bads["numbers as text"] = n
    n = copy.deepcopy(G0)
    for k, f in enumerate(n["features"]): f["properties"]["id"] = f["properties"]["id"] + X
    bads["id"] = n
    n = copy.deepcopy(G0); n["lean"] = {"Mapbox": [X, X], "Bing" + X: [1, 1]}; n["sides"] = {"left": X, "right": X}; bads["lean"] = n
    side = dict(S0, photos=[[0, 9, X]], side="left" + X, flip=X)
    for name, geo in bads.items():
        c = b.new_context(viewport={"width": 1000, "height": 800}); osm = Osm()
        def route(r):
            u = r.request.url; h = u.split("/")[2]
            if u.split("?")[0].endswith("sections/s198.geojson"): return r.fulfill(json=geo)
            if u.split("?")[0].endswith("s198/left.json"): return r.fulfill(json=side)
            if h.startswith("127.0.0.1"): return r.continue_()
            if h == "api.openstreetmap.org": return osm.handle(r)
            if "leaflet@1.9.4" in u: return r.fulfill(path="/tmp/leaf/package/dist/" + u.split("/dist/")[1])
            return r.abort()
        c.route("**/*", route); q = c.new_page(); er = []; q.on("pageerror", lambda e: er.append(str(e)[:90])); q.goto(URL)
        try: q.wait_for_function("typeof B!=='undefined'&&B.length>0", timeout=8000)
        except Exception: pass
        q.wait_for_timeout(500); hits = set(); N = q.evaluate("B.length")
        for k in range(min(N, 6)):
            try:
                q.evaluate(f"select(B[{k}])"); q.wait_for_timeout(120)
                for e in q.evaluate("[...document.querySelectorAll('*')].filter(e=>[...e.attributes].some(a=>/^on/i.test(a.name))).map(e=>e.tagName+'#'+(e.id||e.className))"): hits.add(e)
            except Exception as e: er.append(str(e)[:90])
        good = N > 30 and not hits and not q.evaluate('window.PWN||false'); good or failed.append(name); print('ok  ' if good else 'FAIL', end=' ')
        print(f"{name:16} buildings {N}, attributes smuggled in: {sorted(hits) or 'none'}, code ran: {q.evaluate('window.PWN||false')}, errors: {sorted(set(er))[:3]}"); c.close()
    b.close()
'''
exec(compile(body,'hostile','exec'))
print("RESULT:", f"{len(failed)} failed: {failed}" if failed else "all good"); sys.exit(bool(failed))
