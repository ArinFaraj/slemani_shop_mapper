"""The section page (section.html on main) against a pretend OSM: python3 tests/section_page.py [s198]. Nothing reaches the real OSM: every other address is blocked.
Needs Leaflet 1.9.4 in /tmp/leaf/package (npm pack leaflet@1.9.4)."""
import http.server, json, math, os, random, sys, threading, xml.etree.ElementTree as ET
from functools import partial
from playwright.sync_api import sync_playwright
from shapely.geometry import Polygon
sys.path.insert(0, os.path.abspath(".")); from section_geo import sec_id
SITE = os.path.abspath("shop_mapper"); SID = sec_id(sys.argv[1]) if len(sys.argv) > 1 else "s198"
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(Q, directory=SITE)); threading.Thread(target=srv.serve_forever, daemon=True).start(); URL = f"http://127.0.0.1:{srv.server_port}/section.html?s={SID}"
DATA = json.load(open(f"{SITE}/sections/{SID}.geojson")); F = {f["properties"]["id"]: f for f in DATA["features"]}
class Osm:
    def __init__(s): s.n, s.w, s.next, s.log, s.token, s.mode = {}, {}, 9000, [], set(), ""
    def add(s, ring, tags): ids = []; [(s.n.__setitem__(s.next, p), ids.append(s.next), setattr(s, "next", s.next + 1)) for p in ring]; s.w[s.next] = (ids + ids[:1], tags); s.next += 1
    def handle(s, r):
        q = r.request; u = q.url; a = q.headers.get("authorization", ""); s.log.append((q.method, u.split("/0.6/")[1][:30]))
        if q.method == "GET":
            assert not a, "reading needs no token"
            return r.fulfill(json={"elements": [{"type": "node", "id": i, "lat": p[1], "lon": p[0], "version": 1} for i, p in s.n.items()] + [{"type": "way", "id": i, "version": 1, "nodes": n, "tags": t} for i, (n, t) in s.w.items()]})
        assert a == "Bearer pretend"; s.token.add(u.split("/")[2])
        if s.mode == "401": return r.fulfill(status=401, body="no")
        if u.endswith("changeset/create"): s.cs = q.post_data; return r.fulfill(body="77")
        if u.endswith("/upload"):
            if s.mode == "drop": return r.abort()
            x = ET.fromstring(q.post_data); s.body = q.post_data; assert [c.tag for c in x] == ["create"], "only create"
            new = {}; res = ""
            for e in x[0].findall("node"): assert float(e.get("lat")) and e.get("id") not in new; new[e.get("id")] = s.next; s.n[s.next] = [float(e.get("lon")), float(e.get("lat"))]; res += f'<node old_id="{e.get("id")}" new_id="{s.next}" new_version="1"/>'; s.next += 1
            for e in x[0].findall("way"):
                ids = [new.get(n.get("ref"), n.get("ref")) for n in e.findall("nd")]; ids = [int(i) for i in ids]; assert all(i in s.n for i in ids) and ids[0] == ids[-1] and len(ids) >= 4 and len(set(ids)) == len(ids) - 1
                s.w[s.next] = (ids, {t.get("k"): t.get("v") for t in e.findall("tag")}); res += f'<way old_id="{e.get("id")}" new_id="{s.next}" new_version="1"/>'; s.next += 1
            return r.fulfill(body=f"<diffResult>{res}</diffResult>", content_type="text/xml")
        return r.fulfill(body="")
ok = lambda n, c, d="": (print("ok  " if c else "FAIL", n, d), bad.append(n) if not c else None); bad = []; outside = set()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome") or None, args=["--no-sandbox"])
    def page(osm, token=True, size=(1180, 820), mobile=False):
        c = b.new_context(viewport={"width": size[0], "height": size[1]}, has_touch=True, is_mobile=mobile)
        def route(r):
            u = r.request.url; h = u.split("/")[2]
            if h.startswith("127.0.0.1"): return r.continue_()
            if h == "api.openstreetmap.org": return osm.handle(r)
            if "leaflet@1.9.4" in u: return r.fulfill(path="/tmp/leaf/package/dist/" + u.split("/dist/")[1])
            outside.add(h); assert "pretend" not in u + str(r.request.headers), "the token left"; return r.abort()
        c.route("**/*", route); g = c.new_page(); g.errs = []; g.on("pageerror", lambda e: g.errs.append(str(e)))
        if token: c.add_init_script('try { localStorage.setItem("ssm_osm_token", JSON.stringify("pretend")) } catch (e) {}')   # the photo's frame has no storage
        g.goto(URL); g.wait_for_function("B.length>0"); g.wait_for_timeout(300); return g
    ready = lambda g, ids: g.evaluate("ids=>{for(const b of B)b.st=ids.includes(b.id)?'q':b.st;save();draw()}", ids)
    def send(g): g.click("#bUp"); g.wait_for_selector("#dlg[open]"); t = g.inner_text("#dlg"); g.click("[data-ok]") if g.query_selector("[data-ok]") else None; g.wait_for_timeout(500); return t
    o = Osm(); g = page(o); n = g.evaluate("B.length"); amber = g.evaluate("B.filter(b=>cls(b)==='look').map(b=>b.id)"); want = [i for i, f in F.items() if f["properties"]["guess"] or not f["properties"]["levels_sure"]]
    ok("all buildings, the right ones amber", n == len(F) and amber == want, f"{n}, {len(amber)} amber")
    # overlap areas against shapely
    worst = 0; random.seed(1)
    for _ in range(150):
        P = []
        for _ in range(2): x, y = random.uniform(-6, 6), random.uniform(-6, 6); k = random.randint(3, 7); a = sorted(random.uniform(0, 2 * math.pi) for _ in range(k)); P.append([(x + r * math.cos(t), y + r * math.sin(t)) for t in a for r in [random.uniform(4, 12)]])
        A, B_ = map(Polygon, P)
        if not (A.is_valid and B_.is_valid): continue
        v = g.evaluate("([a,b])=>{const u=(q)=>[refLat+q[1]/MLAT,refLon+q[0]/mlon()];return overlapAreaM2(a.map(u),b.map(u))}", P); worst = max(worst, abs(v - A.intersection(B_).area))
    ok("overlap area as shapely has it", worst < .01, f"worst {worst:.4f} m2")
    # a real drag with the mouse
    g.evaluate("select(B.find(b=>b.id==='L5'))"); g.wait_for_timeout(700); before = g.evaluate("JSON.stringify(B.map(b=>b.pts))")
    h = g.query_selector_all(".h:not(.mid)")[1].bounding_box(); x, y = h["x"] + 22, h["y"] + 22; g.mouse.move(x, y); g.mouse.down(); g.mouse.move(x + 15, y + 10, steps=4); g.mouse.move(x + 30, y + 14, steps=4); g.mouse.up(); g.wait_for_timeout(200)
    mv = g.evaluate("(old)=>{old=JSON.parse(old);return B.flatMap((b,i)=>b.pts.flatMap((p,j)=>p[0]!==old[i][j][0]?[[b.id,p[0],p[1]]]:[]))}", before)
    ok("dragging a shared corner moves both", len(mv) == 2 and {m[0] for m in mv} == {"L5", "L6"} and mv[0][1:] == mv[1][1:], str([m[0] for m in mv])); z = g.evaluate("roofs=true,B.filter(b=>[\"L4\",\"L5\",\"L6\",\"L7\",\"L8\"].includes(b.id)).map(b=>displayRing(b)).flat().map(p=>p.map(v=>v.toFixed(7)).join()).filter((p,i,a)=>a.indexOf(p)===i).length"); ok("on the roofs neighbours stay joined", z == 12, f"{z} corners"); # the street fronts
    f = g.evaluate("(()=>{const o={};for(const b of B)o[b.id]=frontOf(b);return o})()"); import subprocess; sys.path.insert(0, "."); from section_geo import Line, xy as XY; G = Line(SID); w = 0
    for i, e in f.items():
        if i in ("L5", "L6"): continue
        q = [G.sc(XY(*p))[1:] for p in F[i]["geometry"]["coordinates"][0][:-1]]; m = min(((a, z) for a, z in zip(q, q[1:] + q[:1]) if abs(a[0] - z[0]) > 4), key=lambda e: e[0][1] + e[1][1]); w = max(w, abs(min(m)[0] - e[0]), abs(max(m)[0] - e[1]))
    ok("fronts stand where section_geo.py has them", len(f) == len(F) and w < .3, f"worst {w:.2f} m"); ok("moving a corner moves its box", abs(f["L5"][1] - f.get("L6", (f["L5"][1],))[0]) < .05)
    g.click("#undo"); ok("undo", g.evaluate("JSON.stringify(B.map(b=>b.pts))") == before)
    # upload five attached buildings
    five = ["L4", "L5", "L6", "L7", "L8"]; ready(g, five); t = send(g); x = ET.fromstring(o.body)[0]
    ok("five attached: 12 corners, 5 ways", len(x.findall("node")) == 12 and len(x.findall("way")) == 5, f"{len(x.findall('node'))} nodes"); T = {k for w in x.findall("way") for k in (q.get("k") for q in w.findall("tag"))}
    ok("tags", T <= {"building", "building:levels", "building:colour", "mapillary", "name", "note"} and "note" in T, str(sorted(T))); lv = [("building:levels" in [q.get("k") for q in w.findall("tag")]) for w in x.findall("way")]; ok("unsure floors stay out", lv == [bool(F[i]["properties"]["levels_sure"]) for i in five], str(lv))
    ok("changeset", "Malik Mahmud Ring Road" in o.cs and SID not in o.cs and "s198" not in o.cs, ET.fromstring(o.cs)[0][1].get("v")[:70]); ok("recorded", g.evaluate("B.filter(b=>b.st==='up'&&b.way>0).length") == 5)
    g.reload(); g.wait_for_function("B.length>0"); g.wait_for_timeout(300); ok("after a reload nothing is offered twice", g.evaluate("B.filter(b=>b.st==='up').length") == 5 and g.is_disabled("#bUp"))
    # its neighbours in a second round: joined to what is in OSM
    o.w.clear(); o.n.clear(); L = [q for q in F["R6"]["geometry"]["coordinates"][0][:-1]]; o.add(L, {"building": "yes"}); ready(g, ["R5", "R6", "R7"]); t = send(g); x = ET.fromstring(o.body)[0]
    ok("one that OSM has already is held back and named", "Held back" in t and "R6" in t and len(x.findall("way")) == 2); ok("neighbours join its corners", len(x.findall("node")) == 4, f"{len(x.findall('node'))} new corners"); g.context.close()
    # somebody maps it while the summary is open
    o = Osm(); g = page(o); ready(g, ["R5"]); g.click("#bUp"); g.wait_for_selector("#dlg[open]"); o.add(F["R5"]["geometry"]["coordinates"][0][:-1], {"building": "yes"}); g.click("[data-ok]"); g.wait_for_timeout(500); ok("mapped by somebody else meanwhile: nothing sent", not any(m != "GET" for m, _ in o.log), g.inner_text("#toast")[:60]); g.context.close()
    # bad shapes
    o = Osm(); g = page(o); g.evaluate("(()=>{const b=B.find(b=>b.id==='L18');[b.pts[1],b.pts[2]]=[b.pts[2],b.pts[1]];const c=B.find(b=>b.id==='L13');c.pts=c.pts.map(()=>c.pts[0])})()"); ready(g, ["L18", "L13"]); g.click("#bUp"); g.wait_for_selector("#dlg[open]"); t = g.inner_text("#dlg"); ok("crossed and tiny outlines are stopped", "crosses itself" in t and "tiny" in t and not any(m != "GET" for m, _ in o.log)); g.context.close()
    for mode, words in (("401", "Log in to OpenStreetMap"), ("drop", "Look at your OSM history first")):
        o = Osm(); o.mode = mode; g = page(o); ready(g, ["R5"]); send(g); ok(f"{mode}", words in g.inner_text("body") and g.evaluate("B.find(b=>b.id==='R5').st") == "q"); g.context.close()
    o = Osm(); g = page(o, token=False); ready(g, ["R5"]); k = len(o.log); g.click("#bUp"); g.wait_for_timeout(200); ok("no token: no request", len(o.log) == k and "Log in to OpenStreetMap" in g.inner_text("#dlg")); g.context.close()
    # a corrected file replaces what the browser kept, except for buildings that are in OSM
    o = Osm(); g = page(o); g.evaluate("(()=>{const k='ssm_section_'+sid,s=()=>{save();const d=JSON.parse(localStorage[k]);d.b.L4.src='old';d.b.L4.st='q';d.b.L5.src='old';d.b.L5.st='up';localStorage[k]=JSON.stringify(d)};s()})()"); g.reload(); g.wait_for_function("B.length>0"); ok("corrected outlines come through", g.evaluate("[B.find(b=>b.id==='L4').st,B.find(b=>b.id==='L5').st].join()") == ",up")
    g.evaluate("select(B.find(b=>b.id==='R20'))"); g.wait_for_timeout(500); g.click("[data-pi='1']"); ok("the photo shown is the one for OSM", g.evaluate("B.find(b=>b.id==='R20').ph") == F["R20"]["properties"]["photos"][1]); g.click('#turn [data-s="left"]'); g.wait_for_timeout(300); ok("the other side", g.evaluate("fside") == "left" and g.evaluate("[...document.querySelectorAll('#long img')].length") >= 7); g.evaluate("document.querySelector('#roll').scrollLeft=fx(145)-300"); g.wait_for_timeout(600); g.click(".fb[aria-label='Building L6']"); g.wait_for_timeout(900); ok("tapping a front selects the building", g.evaluate("sel.id") == "L6" and g.evaluate("[...document.querySelectorAll('#long img')].filter(i=>i.naturalWidth).length") >= 2); e1 = g.errs; g.screenshot(path="/tmp/s198/page_ipad.png"); g.context.close()
    o = Osm(); g = page(o, size=(390, 844)); ok("the first view shows them all", g.evaluate("B.every(b=>displayRing(b).every(p=>map.getBounds().contains(p)))")); w = g.evaluate("document.documentElement.scrollWidth"); g.evaluate("select(B.find(b=>b.id==='R20'))"); g.wait_for_timeout(600); m = g.query_selector("#map").bounding_box(); ok("phone width", w <= 390 and g.evaluate("document.documentElement.scrollWidth") <= 390 and m["height"] > 150, f"map {m['height']:.0f} px high"); g.screenshot(path="/tmp/s198/page_phone.png"); ok("no errors on the page", not (e1 + g.errs), str((e1 + g.errs)[:2]))
    # Batch 1: header link, section.html OAuth login, index.html ssm_back guard, and changeset imagery tags
    PNG1 = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82"
    cs_tags = lambda xml: {e.get("k"): e.get("v") for e in ET.fromstring(xml)[0].findall("tag")}
    # 1) Header link -> claim.html ("Sections") and login button starts OAuth PKCE with ssm_back=section.html?s=s198
    o = Osm(); g = page(o, token=False); nav = []
    ok("header links to the home page", g.locator("header a.b").get_attribute("href") == "./" and g.locator("header a.b").inner_text().strip() == "Home")
    g.context.route("https://www.openstreetmap.org/oauth2/authorize*", lambda r: (nav.append(r.request.url), r.fulfill(status=200, body="ok")))
    g.evaluate("seenBg.add('Mapbox')"); g.click("#login"); g.wait_for_timeout(300)
    ok("section.html starts OAuth PKCE login", bool(nav) and "client_id=bfCqNr48E8APgZhYCj-9O3NfYHIovJUkEqurj-LnWso" in nav[0] and "code_challenge_method=S256" in nav[0], nav[0][:80] if nav else "none")
    g.goto(URL); g.wait_for_function("B.length>0")
    back_set = g.evaluate("sessionStorage.getItem('ssm_back')")
    pk_set = g.evaluate("sessionStorage.getItem('ssm_pkce')")
    ok("what was seen before the login still counts", g.evaluate("seenBg.has('Mapbox')") and g.evaluate("sessionStorage.getItem('ssm_seen')") is None)
    ok("ssm_back and ssm_pkce saved for section", back_set == f"section.html?s={SID}" and bool(pk_set), str(back_set))
    # 2) index.html finishes login and returns to valid ssm_back, rejects foreign/bad ssm_back
    c2 = b.new_context(viewport={"width": 1180, "height": 820})
    def route_idx(r):
        u = r.request.url; h = u.split("/")[2]
        if h.startswith("127.0.0.1"): return r.continue_()
        if "leaflet@1.9.4" in u: return r.fulfill(path="/tmp/leaf/package/dist/" + u.split("/dist/")[1])
        if u == "https://www.openstreetmap.org/oauth2/token": return r.fulfill(json={"access_token": "tok_new"})
        if h == "api.openstreetmap.org": return r.fulfill(json={"elements": [], "permissions": ["allow_write_api"]})
        return r.abort()
    c2.route("**/*", route_idx); g2 = c2.new_page()
    g2.goto(f"http://127.0.0.1:{srv.server_port}/index.html"); g2.wait_for_timeout(200)
    g2.evaluate(f"sessionStorage.setItem('ssm_pkce', JSON.stringify({{verifier:'v',state:'st1'}})); sessionStorage.setItem('ssm_back', 'section.html?s={SID}');")
    g2.goto(f"http://127.0.0.1:{srv.server_port}/index.html?code=c1&state=st1"); g2.wait_for_url(f"**/section.html?s={SID}", timeout=5000)
    ok("index.html returns to valid section ssm_back", g2.url.endswith(f"/section.html?s={SID}") and g2.evaluate("JSON.parse(localStorage.getItem('ssm_osm_token'))") == "tok_new")
    bad_backs = ["https://evil.example/", "//evil.example/x", "section.html?s=s198&x=1", "section.html?s=../evil"]
    bad_ok = True
    for bb in bad_backs:
        g2.goto(f"http://127.0.0.1:{srv.server_port}/index.html"); g2.wait_for_timeout(150)
        g2.evaluate("([bb])=>{sessionStorage.setItem('ssm_pkce',JSON.stringify({verifier:'v',state:'st2'}));sessionStorage.setItem('ssm_back',bb)}", [bb])
        g2.goto(f"http://127.0.0.1:{srv.server_port}/index.html?code=c2&state=st2"); g2.wait_for_timeout(300)
        if not g2.url.endswith("/index.html"): bad_ok = False
    ok("index.html rejects foreign or bad ssm_back", bad_ok)
    c2.close(); g.context.close()
    # 3) Changeset imagery tags: Bing only, Mapbox only, both, and Mapbox-fallback-to-Bing
    o = Osm(); g = page(o); ready(g, ["R5"]); send(g); tg = cs_tags(o.cs)
    ok("imagery tags: Bing only", tg["source"] == "Mapillary;Mapbox Satellite;Bing Maps Aerial" and tg["imagery_used"] == "Bing Maps Aerial;Mapillary Images", f"{tg['source']} | {tg['imagery_used']}")
    g.context.close()
    def page_mbx(osm, serve_tiles=True):
        c = b.new_context(viewport={"width": 1180, "height": 820})
        def route_m(r):
            u = r.request.url; h = u.split("/")[2]
            if h.startswith("127.0.0.1"): return r.continue_()
            if h == "api.openstreetmap.org": return osm.handle(r)
            if "leaflet@1.9.4" in u: return r.fulfill(path="/tmp/leaf/package/dist/" + u.split("/dist/")[1])
            if h == "api.mapbox.com" and serve_tiles: return r.fulfill(status=200, content_type="image/png", body=PNG1)
            return r.abort()
        c.route("**/*", route_m); pg = c.new_page()
        c.add_init_script('try{localStorage.setItem("ssm_osm_token",JSON.stringify("pretend"));localStorage.setItem("ssm_mapbox",JSON.stringify("pk.test.tok"));localStorage.setItem("ssm_bbg",JSON.stringify("Mapbox"))}catch(e){}')
        pg.goto(URL); pg.wait_for_function("B.length>0"); pg.wait_for_timeout(400); return pg
    o = Osm(); g = page_mbx(o, serve_tiles=True); ready(g, ["R5"]); send(g); tg = cs_tags(o.cs)
    ok("imagery tags: Mapbox only", tg["source"] == "Mapillary;Mapbox Satellite" and tg["imagery_used"] == "Mapbox Satellite;Mapillary Images", f"{tg['source']} | {tg['imagery_used']}")
    g.context.close()
    o = Osm(); g = page_mbx(o, serve_tiles=True); g.click("#bB"); g.wait_for_timeout(200); ready(g, ["R5"]); send(g); tg = cs_tags(o.cs)
    ok("imagery tags: Mapbox and Bing", tg["source"] == "Mapillary;Mapbox Satellite;Bing Maps Aerial" and tg["imagery_used"] == "Mapbox Satellite;Bing Maps Aerial;Mapillary Images", f"{tg['source']} | {tg['imagery_used']}")
    g.context.close()
    o = Osm(); g = page_mbx(o, serve_tiles=False); g.wait_for_timeout(500); ready(g, ["R5"]); send(g); tg = cs_tags(o.cs)
    ok("imagery tags: Mapbox fallback credits Bing only", tg["source"] == "Mapillary;Mapbox Satellite;Bing Maps Aerial" and tg["imagery_used"] == "Bing Maps Aerial;Mapillary Images", f"{tg['source']} | {tg['imagery_used']}")
    g.context.close()
    # every building is filled with the colour of its front, the edge says what is left to do
    g = page(Osm()); c = g.evaluate("Object.fromEntries(B.map(b=>[b.id,[polys.get(b).options.fillColor,polys.get(b).options.fillOpacity,polys.get(b).options.color===COL[cls(b)]]]))")
    ok("filled with the colour of the front", all(c[i][0] == F[i]["properties"]["building:colour"] and c[i][1] > .4 and c[i][2] for i in F), str(c["L8"]))
    g.evaluate("(()=>{const b=B.find(b=>b.id==='L8');b.c='brown';draw()})()"); w = g.evaluate("[polys.get(B.find(b=>b.id==='L8')).options.fillColor,COLOURS.brown||null]"); g.evaluate("(()=>{const b=B.find(b=>b.id==='L8');b.c='constructor';draw()})()")
    ok("colour words too, nothing else", w[0] == (w[1] or "#5b9bff") and g.evaluate("paint(B.find(b=>b.id==='L8'))") == "" and not g.errs, str(w)); g.context.close()
    # 4) Roof lean belongs to the section: Mapbox uses fc.lean; Bing has no value so draws on ground with a message
    g = page_mbx(Osm(), serve_tiles=True)
    m_lean = g.evaluate("({lean, hidden: $('leanNote').hidden, dis: $('vR').disabled, shift: floorShiftLL(35.579, 4, 'commercial')})")
    dx_m = m_lean["shift"][1] * 111320 * math.cos(math.radians(35.579))
    ok("roof lean: Mapbox uses section lean from geojson", m_lean["hidden"] and not m_lean["dis"] and abs(m_lean["shift"][0]) < 1e-9 and abs(dx_m + 4 * 0.42) < 1e-4, str(m_lean))
    g.click("#bB"); g.wait_for_timeout(200)
    b_lean = g.evaluate("({hidden: $('leanNote').hidden, note: $('leanNote').textContent, dis: $('vR').disabled, onG: $('vG').classList.contains('on'), same: JSON.stringify(displayRing(B[0])) === JSON.stringify(B[0].pts)})")
    ok("roof lean: Bing without lean draws on ground and says so", (not b_lean["hidden"]) and "Bing" in b_lean["note"] and "ground" in b_lean["note"] and b_lean["dis"] and b_lean["onG"] and b_lean["same"], str(b_lean))
    g.context.close()
    b.close()
    # boxes and picture to the same scale, also where a scrollbar takes room (desktop); phones and tablets lay it over the picture
    SC = "(()=>{const F=FR[fside],i=document.querySelectorAll('#long img')[3];return [$('roll').offsetHeight-$('roll').clientHeight,(parseFloat(i.style.left)/(3*F.tile*fscale())-1)*F.w/F.px]})()"
    for name, kw, size, mob in (("desktop", {"ignore_default_args": ["--hide-scrollbars"]}, (1180, 820), False), ("iPad size", {}, (1180, 820), True), ("iPhone size", {}, (390, 844), True)):
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome") or None, args=["--no-sandbox"], **kw); g = page(Osm(), size=size, mobile=mob); bar, off = g.evaluate(SC); ok(f"boxes on their fronts, {name}", abs(off) < .5, f"scrollbar {bar:.0f} px, {off:.1f} m off at the far end"); g.screenshot(path=f"/tmp/s198/front_{name[:4]}.png"); b.close()
print("addresses asked besides OSM:", sorted(outside)); print("RESULT:", f"{len(bad)} failed: {bad}" if bad else "all good")
