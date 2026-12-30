"""python3 tests/photos.py: a new Mapillary photo for shops and buildings that are in OSM already, on all four pages, against a pretend OSM. Nothing reaches the real one.
Needs Leaflet 1.9.4 in /tmp/leaf/package (npm pack leaflet@1.9.4)."""
import json, os, re, threading, http.server, xml.etree.ElementTree as ET
from functools import partial
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(Q, directory=ROOT + "/shop_mapper")); threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f"http://127.0.0.1:{srv.server_port}/"
X, Y = "1111111111111111", "2222222222222222"; bad = []
def ok(n, c, d=""): print("ok  " if c else "FAIL", n, "" if c else d); c or bad.append(n)
class Osm:
    def __init__(s, els): s.E = {(e["type"], e["id"]): dict(e, version=e.get("version", 1)) for e in els}; s.up = []; s.fail = 0
    def handle(s, r):
        u, m = r.request.url.split("/0.6/")[1], r.request.method; H = {"access-control-allow-origin": "*", "access-control-allow-headers": "*", "access-control-allow-methods": "*"}
        J = lambda o: r.fulfill(json=o, headers=H); T = lambda t, c=200: r.fulfill(body=t, status=c, headers=H)
        if m == "OPTIONS": return T("")
        if u.startswith("map.json"): return J({"elements": [e for e in s.E.values() if e.get("visible", True)]})
        if u.startswith("permissions"): return J({"permissions": ["allow_write_api"]})
        q = re.match(r"(node|way)s\.json\?\w+=([\d,]+)", u) or re.match(r"(node|way)/(\d+)\.json", u)
        if q: return J({"elements": [s.E[q[1], int(i)] for i in q[2].split(",") if (q[1], int(i)) in s.E]})
        if "ways.json" in u: return J({"elements": []})
        if u == "changeset/create": return T("77")
        if u.endswith("/upload"):
            if s.fail: return T("version", 409)
            x = ET.fromstring(r.request.post_data); assert [c.tag for c in x] == ["modify"], "only modify"
            for e in x[0]:
                o = s.E[e.tag, int(e.get("id"))]; t = {k.get("k"): k.get("v") for k in e.findall("tag")}; assert int(e.get("version")) == o["version"]
                s.up.append((e.tag, o["id"], {k for k in {*t, *o["tags"]} if t.get(k) != o["tags"].get(k)}))
                if e.tag == "way": assert [int(n.get("ref")) for n in e.findall("nd")] == o["nodes"], "outline kept"
                else: assert float(e.get("lat")) == o["lat"] and float(e.get("lon")) == o["lon"], "place kept"
                o["tags"] = t; o["version"] += 1
            return T("<diffResult/>")
        return T("")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
    def page(osm, path, size=(1180, 820)):
        c = b.new_context(viewport=dict(width=size[0], height=size[1])); g = c.new_page(); g.errs = []; g.on("pageerror", lambda e: g.errs.append(str(e)))
        def route(r):
            u = r.request.url
            if u.startswith(BASE): return r.continue_()
            if "api.openstreetmap.org" in u: return osm.handle(r)
            if "leaflet" in u: return r.fulfill(path="/tmp/leaf/package/dist/" + u.split("/")[-1])
            return r.abort()
        c.route("**/*", route); c.add_init_script('try{localStorage.setItem("ssm_osm_token",JSON.stringify("pretend"))}catch(e){}'); g.goto(BASE + path); g.wait_for_timeout(2500); return g
    def send(g): g.click("#bPh"); g.wait_for_selector("#phDlg[open]"); g.click("#phDlg [data-ok]"); g.wait_for_timeout(900)
    bar = lambda g: g.inner_text("#bPh") if g.is_visible("#bPh") else ""
    # shops
    S = json.load(open(ROOT + "/shop_mapper/sections/s198/shops.json")); V = json.load(open(ROOT + "/shop_mapper/sections/s198/views.json")); s = next(x for x in S if len(x.get("views") or []) > 2)
    pt = {"type": "node", "id": 501, "lat": s["lat"], "lon": s["lon"], "tags": {"name": s["name"], "shop": "clothes", "check_date": "2020-01-01", "mapillary": s["mapillary"], "phone": "+964 1"}}
    for size in ((1180, 820), (390, 844)):
        o = Osm([json.loads(json.dumps(pt))]); g = page(o, "shops.html?s=s198", size); g.evaluate("id=>go(S.findIndex(s=>s.id===id))", s["id"]); g.wait_for_timeout(300)
        ok("the shop is in OSM", g.evaluate("state(S[i])") == "up"); ok("no button yet", bar(g) == "")
        w = g.evaluate("S[i].views.find(v=>v.p!==S[i].mapillary)"); g.click(f'.views [data-p="{w["p"]}"]'); ok("a view tapped is noted", bar(g) == "Put 1 new photo into OSM" and g.input_value("#fPic") == w["p"] and not o.up)
        g.click(f'.views [data-p="{s["mapillary"]}"]'); ok("back to OSM's photo", bar(g) == "")
        g.fill("#fPic", "rubbish"); g.press("#fPic", "Enter"); ok("rubbish refused", bar(g) == "" and g.input_value("#fPic") == s["mapillary"])
        g.click(f'.views [data-p="{w["p"]}"]'); g.reload(); g.wait_for_timeout(2500); ok("kept after a reload", bar(g).startswith("Put 1") and g.input_value("#fPic") == w["p"]); g.screenshot(path=f"/tmp/photos_shop_{size[0]}.png")
        o.fail = 1; send(g); ok("a refused upload keeps it", bar(g).startswith("Put 1") and not o.up); o.fail = 0
        send(g); ok("only photo and date change", o.up == [("node", 501, {"mapillary", "check_date"})] and o.E["node", 501]["tags"]["check_date"] == w["day"], o.up); ok("done", bar(g) == "" and g.input_value("#fPic") == w["p"] and g.evaluate("state(S[i])") == "up")
        g.fill("#fPic", f"https://www.mapillary.com/app/?pKey={X}&focus=photo"); g.press("#fPic", "Enter"); send(g); ok("pasted, day unknown", o.up[-1] == ("node", 501, {"mapillary"}) and o.E["node", 501]["tags"]["mapillary"] == X, o.up); ok("no errors, shops", not g.errs, g.errs)
        g.fill("#fPic", Y); g.press("#fPic", "Enter"); o.E["node", 501]["visible"] = False; g.click("#bPh"); g.wait_for_timeout(500); ok("a deleted shop is left alone", bar(g) == "" and len(o.up) == 2)
    # buildings of a section: R21 and its neighbour as OSM has them
    F = {f["properties"]["id"]: f for f in json.load(open(ROOT + "/shop_mapper/sections/s291.geojson"))["features"]}; els = []
    for k, i in enumerate(("R20", "R21")):
        ring = F[i]["geometry"]["coordinates"][0][:-1]; ids = [900 + 50 * k + n for n in range(len(ring))]; els += [{"type": "node", "id": n, "lon": q[0], "lat": q[1]} for n, q in zip(ids, ring)] + [{"type": "way", "id": 70 + k, "nodes": ids + ids[:1], "tags": {"building": "yes", "mapillary": "9" * 15}}]
    for e in els: e.setdefault("tags", {})
    for size in ((1180, 820), (390, 844)):
        o = Osm(json.loads(json.dumps(els))); g = page(o, "section.html?s=s291", size); R = "B.find(b=>b.id==='R21')"
        g.evaluate(f"select({R})"); g.wait_for_timeout(300); ok("found in OSM without having uploaded it here", g.input_value("#fPic") == "9" * 15 and "way 71" in g.inner_text("#card").lower())
        g.fill("#fPic", X); g.press("#fPic", "Enter"); ok("building noted", bar(g).startswith("Put 1") and g.input_value("#fPic") == X and g.inner_text("#card .pics .on") == "Yours")
        g.evaluate(f"{R}.st='up';{R}.way=71;save();card()"); ok("same card once it's ours", g.input_value("#fPic") == X and not g.query_selector("#kd")); g.locator("#fPic").scroll_into_view_if_needed(); g.screenshot(path=f"/tmp/photos_bld_{size[0]}.png")
        send(g); ok("only the building's photo changes", o.up == [("way", 71, {"mapillary"})] and o.E["way", 71]["tags"]["mapillary"] == X, o.up); ok("done, building", bar(g) == "" and g.input_value("#fPic") == X)
        g.evaluate("select(B.find(b=>b.id==='R25'))"); g.fill("#fPic", Y); g.press("#fPic", "Enter"); ok("a new building keeps its own way", bar(g) == "" and g.evaluate("tagsOf(B.find(b=>b.id==='R25')).mapillary") == Y); ok("no errors, buildings", not g.errs, g.errs)
    # Jamal Erfan: the card of a dot, and a building
    o = Osm([json.loads(json.dumps(pt))]); g = page(o, "road.html"); g.evaluate('OSMSHOP.open({id:501,tags:{name:"A",check_date:"2020-01-01",mapillary:"9"}}, $("dlg"))'); g.fill("#dlg [data-p]", X); g.press("#dlg [data-p]", "Tab"); g.click("#dlg [data-x]")
    ok("dot on Jamal Erfan", bar(g).startswith("Put 1")); send(g); ok("sent", o.up == [("node", 501, {"mapillary"})], o.up); ok("no errors, road", not g.errs, g.errs)
    o = Osm(json.loads(json.dumps(els))); g = page(o, "buildings.html"); g.evaluate("()=>{const b=D.b.find(b=>!b.osm);b.st='up';b.way=71;select(b);$('dlg').close()}"); g.wait_for_timeout(600); g.click("#ph", timeout=5000); g.fill("#fPh", X); g.click("#dlg [data-ok]"); ok("Jamal Erfan building", bar(g).startswith("Put 1")); send(g); ok("sent, building", o.up == [("way", 71, {"mapillary"})], o.up); ok("no errors, buildings page", not g.errs, g.errs)
print("RESULT:", f"{len(bad)} failed: {bad}" if bad else "all good")
