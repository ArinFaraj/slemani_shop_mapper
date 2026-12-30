"""What the section page says is in OSM, for somebody who never uploaded anything: python3 tests/section_in_osm.py. The real OSM copy (data/around_<id>.json) answers; nothing reaches the real OSM.
Needs Leaflet 1.9.4 in /tmp/leaf/package (npm pack leaflet@1.9.4)."""
import http.server, json, os, threading
from functools import partial
from playwright.sync_api import sync_playwright
SITE = os.path.abspath("shop_mapper"); OUT = os.environ.get("SHOTS", "")
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(Q, directory=SITE)); threading.Thread(target=srv.serve_forever, daemon=True).start()
bad = []; ok = lambda n, c, d="": (print("ok  " if c else "FAIL", n, d), bad.append(n) if not c else None)
def box(E, u):   # as OSM answers: the points in the box, the ways that have one there, and all points of those ways
    w, so, e, n = map(float, u.split("bbox=")[1].split(",")); I = {x["id"] for x in E if x["type"] == "node" and so <= x["lat"] <= n and w <= x["lon"] <= e}; L = [x for x in E if x["type"] == "way" and I & set(x["nodes"])]; I |= {i for x in L for i in x["nodes"]}
    return [x for x in E if x["type"] == "node" and x["id"] in I] + L
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome") or None, args=["--no-sandbox"])
    def page(sid, E, saved=None, status=200, size=(390, 844)):
        c = b.new_context(viewport={"width": size[0], "height": size[1]}, has_touch=True, device_scale_factor=2)
        def route(r):
            u = r.request.url; h = u.split("/")[2]
            if h.startswith("127.0.0.1"): return r.continue_()
            if h == "api.openstreetmap.org": assert r.request.method == "GET"; return r.fulfill(status=status, json={"elements": box(E, u)})
            if "leaflet@1.9.4" in u: return r.fulfill(path="/tmp/leaf/package/dist/" + u.split("/dist/")[1])
            return r.abort()
        c.route("**/*", route); g = c.new_page(); g.errs = []; g.on("pageerror", lambda e: g.errs.append(str(e)))
        if saved: c.add_init_script("try { if (!localStorage.ssm_section_%s) localStorage.setItem('ssm_section_%s', %s) } catch (e) {}" % (sid, sid, json.dumps(json.dumps({"v": 1, "b": saved}))))
        g.goto(f"http://127.0.0.1:{srv.server_port}/section.html?s={sid}"); g.wait_for_function("B.length>0 && asked!=='wait'"); g.wait_for_timeout(700); return g
    load = lambda sid: json.load(open(f"data/around_{sid}.json")); D = {s: json.load(open(f"{SITE}/sections/{s}.geojson"))["features"] for s in ("s198", "s291")}; st = "Object.fromEntries(B.map(b=>[b.id,b.st]))"
    X = load("s198"); g = page("s198", X); t = g.inner_text("#card"); ok("a visitor sees 198 finished", "Finished" in t and "in OpenStreetMap, mapped by Rawaz" in t and "to check" not in t, t[:110].replace("\n", " | "))
    ok("its list says so", "finished, 37 buildings" in g.inner_text("#selBld option >> nth=0")); ok("no upload", g.is_disabled("#bUp")); ok("the street picture is there", g.evaluate("document.querySelectorAll('#long img').length") > 2 and g.evaluate("document.querySelectorAll('.fb').length") > 5)
    W = {e["id"]: e for e in X if e["type"] == "way"}; N = {e["id"]: e for e in X if e["type"] == "node"}
    r2 = g.evaluate("(()=>{const b=B.find(b=>b.id==='R2');return [b.way,b.pts,b.nm,String(b.lv)]})()"); w = W[r2[0]]; ok("R2 has the shape and tags of OSM", r2[1] == [[N[n]["lat"], N[n]["lon"]] for n in w["nodes"][:-1]] and r2[2] == w["tags"].get("name", "") and r2[3] == w["tags"].get("building:levels", ""), str(r2[0]))
    ok("the release can be downloaded", g.evaluate("(document.querySelector('#fin a[href*=\"/releases/tag/section-198\"]')||{}).textContent") == "Download the data and photos")
    if OUT: g.screenshot(path=OUT + "/finished.png")
    g.evaluate("select(B.find(b=>b.id==='L4'))"); g.wait_for_timeout(500); t = g.inner_text("#card"); ok("a building's card", "Already in OSM" in t and "Next to check" not in t and "Looks right" not in t); ok("its photo can still be changed", g.query_selector("#fPic") is not None)
    if OUT: g.screenshot(path=OUT + "/card.png")
    g.evaluate("save()"); k = json.loads(g.evaluate("localStorage.ssm_section_s198"))["b"]; ok("nothing is claimed as uploaded from here", all(v["st"] == "" and not v["way"] for v in k.values())); ok("no errors", not g.errs, str(g.errs)); g.context.close()
    g = page("s198", X, size=(1180, 820)); ok("on an iPad", "Finished" in g.inner_text("#card")); g.screenshot(path=OUT + "/ipad.png") if OUT else None; g.context.close()
    # the shops, and the building each stands in
    g = page("s198", X); from shapely.geometry import Point, Polygon; G = {i: Polygon([(N[n]["lon"], N[n]["lat"]) for n in w["nodes"]]) for i, w in W.items() if "building" in (w.get("tags") or {}) and len(w["nodes"]) > 3}
    H = {str(a): b for a, b in g.evaluate("SH.map(s=>[s.e.id,s.o?s.o.id:0])")}; want = {i: next((w for w, q in G.items() if q.contains(Point(N[int(i)]["lon"], N[int(i)]["lat"]))), 0) for i in H}
    ok("68 shops, each in the building shapely finds", len(H) == 68 and H == want, f"{len(H)}, {sum(H[i] != want[i] for i in H)} differ, {sum(not v for v in H.values())} outside"); t = g.inner_text("#card"); ok("counted and listed", "37 buildings and 68 shops" in t and g.evaluate("document.querySelectorAll('#card [data-shop]').length") == 68)
    ok("every shop is on the picture of its side", g.evaluate("(()=>{let n=0;for(const k of ['left','right']){fside=k;drawFront();n+=document.querySelectorAll('.tg').length}fside='left';drawFront();return n})()") == 68)
    ok("names don't cover each other", g.evaluate("(()=>{let bad=0;for(const k of ['left','right']){fside=k;drawFront();const r=[...document.querySelectorAll('.tg')].map(e=>e.getBoundingClientRect());r.forEach((a,i)=>r.forEach((b,j)=>{if(j>i&&a.left<b.right&&b.left<a.right&&a.top<b.bottom&&b.top<a.bottom)bad++}))}fside='left';drawFront();return bad})()") == 0)
    g.click("#card [data-shop] >> nth=9"); g.wait_for_timeout(700); t = g.inner_text("#card"); ok("a shop names its building", "In building" in t and g.evaluate("picked.b===sel"), t[:90].replace("\n", " | ")); g.screenshot(path=OUT + "/shop.png") if OUT else None
    href, nm = g.evaluate("[document.querySelector('#card a[href^=\"shops.html\"]').getAttribute('href'),picked.t.name]"); h = g.context.new_page(); h.goto(f"http://127.0.0.1:{srv.server_port}/{href}"); h.wait_for_timeout(1500); ok("Shop page opens that shop", h.evaluate("S[i].name") == nm or nm in h.inner_text("#pick option:checked"), nm); h.close()
    if g.query_selector("#toB"): g.click("#toB"); g.wait_for_timeout(500); ok("a building lists its shops", "Shops in this building" in g.inner_text("#card"))
    g.click("#back"); ok("back to all", "Finished" in g.inner_text("#card")); ok("no errors, shops", not g.errs, str(g.errs)); g.context.close()
    few = [e for e in X if not (e["type"] == "node" and (e.get("tags") or {}).get("name") == "HOTEL RAWAND")]; g = page("s198", few); t = g.inner_text("#card"); ok("a shop still missing: not finished", "Finished" not in t and "All 37 buildings are in OpenStreetMap" in t and "67 of 68 shops" in t, t[:120].replace("\n", " | ")); g.context.close()
    # one taken out of OSM; one of ours that was deleted there; one left out here
    gone = g_id = next(e["id"] for e in X if e["type"] == "way" and (e.get("tags") or {}).get("name") == "HOTEL RAWAND"); Y = [e for e in X if e["id"] != gone]; F = {f["properties"]["id"]: f for f in D["s198"]}; src = lambda i: json.dumps([[la, lo] for lo, la in F[i]["geometry"]["coordinates"][0][:-1]], separators=(",", ":"))
    g = page("s198", Y, {"L4": {"src": src("L4"), "st": "up", "way": gone, "cs": "1"}, "L5": {"src": src("L5"), "st": "no"}}); s = g.evaluate(st); ok("deleted in OSM: to check again", s["L4"] == "" and "1 building to check" in g.inner_text("#card")); ok("left out stays left out", s["L5"] == "no"); ok("the others are in", sum(v == "up" for v in s.values()) == 35); g.context.close()
    # OSM doesn't answer
    g = page("s198", [], status=503); t = g.inner_text("#card"); ok("OSM doesn't answer: it says so", "Couldn't read OpenStreetMap" in t and "Finished" not in t and "37 buildings to check" in t); g.context.close()
    # the section that's half way
    g = page("s291", load("s291")); s = g.evaluate(st); t = g.inner_text("#card"); ok("291: R1 and R2 are left", sorted(i for i, v in s.items() if v != "up") == ["R1", "R2"] and "2 buildings to check" in t and "Finished" not in t, str([i for i, v in s.items() if v != "up"])); g.screenshot(path=OUT + "/s291.png") if OUT else None; ok("no errors", not g.errs, str(g.errs)); g.context.close()
print("RESULT:", f"{len(bad)} failed: {bad}" if bad else "all good")
