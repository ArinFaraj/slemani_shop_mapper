"""python3 tests/corners.py: adding, moving and removing corners of a building on the section page, against a pretend OSM.
Needs Leaflet 1.9.4 in /tmp/leaf/package (npm pack leaflet@1.9.4)."""
import json, os, threading, http.server, xml.etree.ElementTree as ET
from functools import partial
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); bad = []; up = []
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(Q, directory=ROOT + "/shop_mapper")); threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f"http://127.0.0.1:{srv.server_port}/"
def ok(n, c, d=""): print("ok  " if c else "FAIL", n, "" if c else d); c or bad.append(n)
def route(r):
    u = r.request.url; H = {"access-control-allow-origin": "*", "access-control-allow-headers": "*", "access-control-allow-methods": "*"}
    if u.startswith(BASE): return r.continue_()
    if "leaflet" in u: return r.fulfill(path="/tmp/leaf/package/dist/" + u.split("/")[-1])
    if "api.openstreetmap.org" not in u: return r.abort()
    if "map.json" in u: return r.fulfill(json={"elements": []}, headers=H)
    if u.endswith("/upload"): up.append(r.request.post_data); return r.fulfill(body="<diffResult/>", headers=H)
    return r.fulfill(body="77", headers=H)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
    for size in ((1180, 820), (390, 844)):
        up.clear(); c = b.new_context(viewport=dict(width=size[0], height=size[1])); c.route("**/*", route); c.add_init_script('try{localStorage.setItem("ssm_osm_token",JSON.stringify("pretend"))}catch(e){}')
        g = c.new_page(); errs = []; g.on("pageerror", lambda e: errs.append(str(e))); g.goto(BASE + "section.html?s=s291"); g.wait_for_timeout(1500)
        pick = lambda i: (g.evaluate(f"select(B.find(b=>b.id==='{i}'))"), g.wait_for_timeout(900)); N = lambda i: g.evaluate(f"B.find(b=>b.id==='{i}').pts.length"); P = lambda i: g.evaluate(f"B.find(b=>b.id==='{i}').pts")
        def spot(sel, n): q = g.locator(sel).nth(n).bounding_box(); return q["x"] + q["width"] / 2, q["y"] + q["height"] / 2
        def drag(sel, n, dx, dy): x, y = spot(sel, n); g.mouse.move(x, y); g.mouse.down(); g.mouse.move(x + dx / 2, y + dy / 2, steps=4); g.mouse.move(x + dx, y + dy, steps=4); g.mouse.up(); g.wait_for_timeout(200)
        MID, DOT = ".h.mid", ".h:not(.mid)"; pick("L14"); g.evaluate("B.find(b=>b.id==='L14').st='q'"); was = P("L14"); area = "polyArea(sel.pts.map(xy))"
        ok("four corners, a white dot on each wall", N("L14") == 4 and g.locator(MID).count() == (4 if size[0] > 500 else 3), g.locator(MID).count()); a0 = g.evaluate(area); f0 = g.evaluate("frontOf(sel)")
        g.evaluate("()=>{const v=addCorner(sel,sel.pts.length-1);sel.pts[v][0]+=2e-5;save();draw()}")
        far = g.evaluate("sel.pts.map((p,i)=>i).map(i=>{const b={...sel,pts:JSON.parse(sel.src)};const v=(i%4)+1;const p=b.pts[i%4],q=b.pts[(i+1)%4];b.pts.splice(v,0,[(p[0]+q[0])/2+1e-5,(p[1]+q[1])/2]);return frontOf(b)}).slice(0,4)"); ok("a bent wall doesn't shrink the front", all(f[1] - f[0] > f0[1] - f0[0] - 2 for f in far), (f0, far)); g.click("#undo")
        x, y = spot(MID, 0); drag(MID, 0, 14, 22); x2, y2 = spot(DOT, 1); ok("drag a white dot: a new corner where it was let go", N("L14") == 5 and abs(x2 - x - 14) < 2 and abs(y2 - y - 22) < 2, (N("L14"), x2 - x, y2 - y)); ok("shape changed, tick off", abs(g.evaluate(area) - a0) > 1 and g.evaluate("sel.st") == "")
        g.screenshot(path=f"/tmp/corners_{size[0]}.png"); g.reload(); g.wait_for_timeout(1500); ok("kept after a reload", N("L14") == 5); pick("L14")
        x, y = spot(DOT, 1); g.mouse.click(x, y); g.click("#rmPt"); ok("tap a yellow dot: removed", N("L14") == 4 and P("L14") == was); g.click("#undo"); ok("undo brings it back", N("L14") == 5)
        x, y = spot(MID, 1); g.mouse.click(x, y); g.wait_for_timeout(200); ok("tap a white dot adds one too", N("L14") == 6)
        for _ in range(5):
            if N("L14") <= 3: break
            x, y = spot(DOT, 0); g.mouse.click(x, y); g.click("#rmPt"); g.wait_for_timeout(100)
        x, y = spot(DOT, 0); g.mouse.click(x, y); g.click("#rmPt"); ok("never under three", N("L14") == 3)
        # a wall between two buildings: R21 and R20 share both its ends
        pick("R21"); w = g.evaluate("""()=>{const n=sel.pts.length;for(let i=0;i<n;i++){const m=wallMates(sel,sel.pts[i],sel.pts[(i+1)%n]);if(m.length)return [i,m[0][0].id,m[0][1]]}return null}"""); ok("a shared wall found", bool(w), w); i, mate, k = w; n0, m0 = N("R21"), N(mate); before = P("R21"), P(mate)
        g.evaluate(f"()=>{{const v=addCorner(sel,{i});for(const[o,j]of sharedCorners(sel,v))o.pts[j]=[o.pts[j][0]+1e-5,o.pts[j][1]+1e-5];save();draw()}}"); ok("the neighbour gets the corner too", N("R21") == n0 + 1 and N(mate) == m0 + 1 and P("R21")[i + 1] in P(mate)); ok("no overlap or gap", g.evaluate(f"overlapAreaM2(sel.pts,B.find(b=>b.id==='{mate}').pts)") < .01)
        g.evaluate(f"removeCorner(sel,{i + 1})"); ok("removed in both", (P("R21"), P(mate)) == before)
        g.evaluate(f"()=>{{B.find(b=>b.id==='{mate}').st='up';draw()}}"); r = g.evaluate(f"addCorner(sel,{i})"); ok("not on an uploaded neighbour's wall", r == -1 and N("R21") == n0); g.evaluate(f"()=>{{B.find(b=>b.id==='{mate}').st='';draw()}}")
        # upload of a building with more corners
        g.evaluate("()=>{const b=B.find(b=>b.id==='L14');b.pts=JSON.parse(b.src);select(b);addCorner(b,0);addCorner(b,3);for(const x of B)x.st='';b.st='q';save();draw()}"); g.click("#bUp"); g.wait_for_selector("#dlg[open]"); g.click("#dlg [data-ok]"); g.wait_for_timeout(700)
        t = ET.fromstring(up[0]); ok("all six corners go up, outline closed", len(t.findall(".//node")) == 6 and len(t.findall(".//nd")) == 7, up[0][:300]); ok("no errors", not errs, errs); c.close()
print("RESULT:", f"{len(bad)} failed: {bad}" if bad else "all good")
