"""26 Dec 2026, after Rawaz saw in the 3D editor that corner buildings stand in the side streets. Two causes, told apart with the street picture (width of every opening) and Mapbox (where the asphalt is):
1. Four blocks stand about 3 m too far west along Jamal Erfan. Their outlines were fitted to the Mapbox roofs with one lean for every floor, but the shops' tall ground floors make the roofs lean further. Block and shops move together.
2. 117-16, 111-46 and 111-48 are drawn beside their asphalt (Bing 2013): the first stretch of the line moves, the buildings stay. On 113-22 and 113-2 only the end moves about 1 m; 113-22 can't go further, because the outline of Bakhtyari Mosque is in the way.
Writes shop_mapper/fix.json for the buildings page, and data/road_shift.json for shops_into_buildings.py."""
import json, math
from shapely.geometry import LineString, Point, Polygon
A = json.load(open("data/osm_now.json")); L = json.load(open("data/osm_lines.json")); MLAT, mlon = 110950, 111320 * math.cos(math.radians(35.56))
N = {e["id"]: e for e in A + L if e["type"] == "node"}; W = {e["id"]: e for e in A + L if e["type"] == "way"}; EX, EY = .9515, -.3076   # along Jamal Erfan, eastwards
BL = {"between side streets 113-14 and 113-12, north": 3.0, "between side streets 113-12 and 113-8, north": 3.0, "between side streets 113-8 and 113-6, north": 3.0, "between Ahmad Mukhtar Jaff street and side street 111-36, south": 2.5}
ST = {224096014: ("117-16", {9491590097: 2.3, 2329295401: 2.0}), 224100134: ("113-22", {4952481584: 1.4}), 224100146: ("111-46", {4952481587: -4.2, 2329328914: -3.1}), 462554522: ("111-48", {4952481589: -3.3, 2329328911: -2.7}), 224090876: ("113-2", {10614460445: .8})}
def xy(i, m={}): a = m.get(i) or (N[i]["lat"], N[i]["lon"]); return a[1] * mlon, a[0] * MLAT
def go(i, d): return [round(N[i]["lat"] + EY * d / MLAT, 7), round(N[i]["lon"] + EX * d / mlon, 7)]
note = lambda w: (w.get("tags") or {}).get("note", ""); isb = lambda w: "building" in (w.get("tags") or {}) and len(w["nodes"]) > 3 and all(i in N for i in w["nodes"])
def width(t):   # as OSM Simple 3D Editor draws it (roadWidth in src/render/road-geometry.ts)
    h = t["highway"]; return float(t["width"]) if t.get("width") else float(t["lanes"]) * 3.5 + 1 if t.get("lanes") else {"trunk": 11, "primary": 9, "secondary": 8, "tertiary": 7, "service": 4, "track": 4}.get(h, 5 if h.endswith("_link") else 6)
ROAD = [w for w in W.values() if (w.get("tags") or {}).get("highway") in ("trunk", "primary", "secondary", "tertiary", "residential", "unclassified", "living_street", "service", "secondary_link", "primary_link") and all(i in N for i in w["nodes"])]
def poly(w, m={}): return Polygon([xy(i, m) for i in w["nodes"]])
def gap(b, m={}): return min((LineString([xy(i, m) for i in r["nodes"]]).distance(poly(b, m)) - width(r["tags"]) / 2, r["tags"].get("name:en") or r["tags"].get("name") or "?") for r in ROAD)
if __name__ == "__main__":
    mv, blds, shops = {}, [], []; allb = [w for w in W.values() if isb(w)]
    for s, d in BL.items():
        B = [w for w in allb if s in note(w)]; assert B, s; blds += B; P = [poly(w) for w in B]
        for i in {i for w in B for i in w["nodes"]}: assert {w["id"] for w in W.values() if i in w["nodes"]} <= {w["id"] for w in B} and not N[i].get("tags"), i; mv[i] = go(i, d)
        for n in A:
            if n["type"] == "node" and n.get("tags") and n["id"] not in mv and any(p.contains(Point(xy(n["id"]))) for p in P): assert not any(n["id"] in w["nodes"] for w in W.values()), n["id"]; mv[n["id"]] = go(n["id"], d); shops.append(n["id"])
    st = {i: go(i, d) for _, q in ST.values() for i, d in q.items()}; both = {**mv, **st}
    for w in blds:
        p = poly(w, mv); assert p.is_valid and abs(p.area - poly(w).area) < .5
        for q in allb:
            if q["id"] != w["id"]: assert p.intersection(poly(q, mv)).area < max(.3, poly(w).intersection(poly(q)).area + .1), (w["id"], q["id"])
    for i in st:   # a street point may only be shared with other streets, never with a boundary or an area
        for w in W.values(): assert i not in w["nodes"] or "highway" in (w.get("tags") or {}), (i, w["id"], w.get("tags"))
        print("street point", i, "with", [(w["tags"].get("name:en") or w["tags"].get("name")) for w in W.values() if i in w["nodes"]], "kink of Jamal Erfan", [round(LineString([xy(j) for j in w["nodes"]]).distance(Point(xy(i, st))), 2) for w in W.values() if i in w["nodes"] and w["id"] in (462555096, 1138708424)])
    near = [w for w in allb if "of Jamal Erfan street" in note(w)]
    print("buildings", len(blds), "shops", len(shops), "corners", len(mv) - len(shops)); 
    for w in sorted(near, key=lambda w: gap(w)):
        a, b = gap(w), gap(w, both)
        if a[0] < 1 or b[0] < 1: print(f"{a[0]:5.1f} -> {b[0]:5.1f} m from the drawn road ({b[1]})", note(w)[:70])
    print("closest after:", sorted(round(gap(w, both)[0], 1) for w in near)[:8])
    for w in allb:   # no building may end up in a road, or deeper in one, because of this
        a, b = gap(w), gap(w, both); assert b[0] > min(0, a[0]) - .01, (w["id"], a, b)
    v = lambda ways, nodes: {"way": {i: W[i]["version"] for i in ways}, "node": {i: N[i]["version"] for i in nodes}}
    OUT = [{"id": "side-blocks", "title": "the position of four blocks", "button": "Move the four blocks", "short": "18 buildings stand about 3 m too far west, so the corner ones are in the side streets 113-14, 113-12, 113-8 and 111-36.",
            "text": f"This moves 18 buildings (17 on the north side, 1 on the south side) about 3 m east along Jamal Erfan, together with the {len(shops)} shops in them. Shapes, sizes and tags stay the same. In the picture, the top row is what the street-level photos show, then OSM now, then OSM after this.", "comment": "Jamal Erfan street (39), Slemani: move 18 buildings and their shops 3 m east, out of the side streets, as street-level photos show", "v": v([w["id"] for w in blds], mv), "nodes": mv, "ways": {}, "gone": {"way": [], "node": []}, "img": "south/fix_blocks.webp"},
           {"id": "side-streets", "title": "the line of five side streets", "button": "Move the street lines", "short": "Here the buildings are right, but the lines of 117-16, 113-22, 111-46, 111-48 and 113-2 run too close to them.",
            "text": "This moves the first stretch of 117-16, 111-46 and 111-48 sideways by 2 to 4 m, onto the asphalt in the Mapbox picture, and the ends of 113-22 and 113-2 by about 1 m. No building moves. Jamal Erfan itself keeps its shape.", "comment": "Slemani: put the first stretch of 117-16, 113-22, 111-46, 111-48 and 113-2 on the asphalt at Jamal Erfan street (39)", "v": v(ST, st), "nodes": st, "ways": {}, "gone": {"way": [], "node": []}, "img": "south/fix_streets.webp"}]
    json.dump(OUT, open("shop_mapper/fix.json", "w"), separators=(",", ":"), ensure_ascii=False)
    json.dump({"south": {"Italian + Nemat": 2.5}}, open("data/road_shift.json", "w"))
