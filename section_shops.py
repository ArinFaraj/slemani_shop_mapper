#!/usr/bin/env python3
"""The shop list of a section (playbook/prepare-shops.md): data/<id>/shops_checked.json, which shop_page.py turns into the Shops page.
  python3 section_shops.py draft s205      makes it from read.json, buildings_read.json and the outlines. Never overwrites a list that's there
  python3 section_shops.py check s205      complete? inside a building, on a floor that exists, no double, no shop forgotten. It can't see whether a name is right"""
import collections, datetime as dt, json, math, os, re, sys
from shapely.geometry import Point, Polygon
from section_geo import Line, lonlat, sec_id, xy
if len(sys.argv) != 3 or sys.argv[1] not in ("draft", "check"): sys.exit(__doc__)
sid = sec_id(sys.argv[2]); D = f"data/{sid}/"; OUT = D + "shops_checked.json"; J = lambda n: json.load(open(D + n, encoding="utf-8")); G = Line(sid)
SG = J("signs.json"); sign = {f["no"]: f for f in SG["fronts"]}; READ = {r["no"]: r for r in J("read.json")}; LIST = J("buildings_read.json"); FR = J("fronts.json")["rows"]
MAIN = ("shop", "amenity", "office", "tourism", "leisure", "healthcare", "craft"); NOT = ("place_of_worship", "parking", "bench", "waste_basket", "toilets", "fountain", "atm")
E = J("osm_now.json"); N = {e["id"]: e for e in E if e["type"] == "node"}
POI = [dict(id=e["id"], xy=xy(e["lon"], e["lat"]), t=e["tags"]) for e in N.values() if any(k in e.get("tags", {}) for k in MAIN) and e["tags"].get("amenity") not in NOT]
OSM = {w["id"]: (Polygon([xy(N[n]["lon"], N[n]["lat"]) for n in w["nodes"]]).buffer(0), w["tags"].get("building:levels")) for w in E if w["type"] == "way" and "building" in w.get("tags", {}) and len(w["nodes"]) > 3 and all(n in N for n in w["nodes"])}
DRAWN = {f["properties"]["id"]: (Polygon([xy(*p) for p in f["geometry"]["coordinates"][0]]).buffer(0), f["properties"]["building:levels"]) for f in J("outlines.geojson")["features"]}
NOFLOOR = "Which floor? The photos didn't show it."
norm = lambda s: re.sub(r"[\W_]+", "", str(s or "").lower().translate(str.maketrans("يىكةۀ", "ییکەە")))
names = lambda t: {norm(t.get(k)) for k in ("name", "name:ckb", "name:ar", "name:en")} - {""}
alike = lambda a, b: any(x == y or (min(len(x), len(y)) > 3 and (x in y or y in x)) for x in names(a) for y in names(b))
AR, KU, LA = re.compile(r"[\u0600-\u06ff]"), re.compile("[ێۆەڕڵڤگچپژ]"), re.compile("[A-Za-z]")


def draft():
    if os.path.exists(OUT): sys.exit(OUT + " is there already; go on with it, or delete it to start again")
    shops, taken = [], []
    def place(b, along):                                   # the same share of the way along the front as in the list, 2 m inside; the next one on the same spot goes further in
        home = DRAWN.get(f"{b['side'][0].upper()}{b['order']}") or OSM.get(b["osm_way"]); f = min(.92, max(.08, (along - b["from_m"]) / (b["to_m"] - b["from_m"])))
        if home:
            c = [G.sc(p)[1:] for p in list(home[0].exterior.coords)[:-1]]; front = min(((p, q) for p, q in zip(c, c[1:] + c[:1]) if abs(p[0] - q[0]) > 3), key=lambda e: e[0][1] + e[1][1], default=(min(c), max(c))); a, z = sorted((front[0][0], front[1][0]))      # its edge at the road: a slanting building reaches further along at the back
            if a < 0 or z > G.L: a, z = max(a, b["from_m"] - 5), min(z, b["to_m"] + 5)           # a long building that goes on past the section
            s = a + f * (z - a) if z > a else (front[0][0] + front[1][0]) / 2; inside = [q / 2 for q in range(0, 240) if home[0].contains(Point(G.out(b["side"], s, q / 2)))]
            p = [G.out(b["side"], s, q) for q in inside if q >= inside[0] + 2 and home[0].buffer(-.5).contains(Point(G.out(b["side"], s, q)))]
            p = next((q for q in p if all(math.dist(q, t) > 1.8 for t in taken)), None) or home[0].representative_point().coords[0]
        else: p = G.out(b["side"], along, 25)
        taken.append(p); return p, home
    def add(b, along, x, signs, photo, day, note):
        p, home = place(b, along); lon, lat = lonlat(*p); tag = x["tag"] or "shop=yes"; ask = []
        if not home: ask.append("Its building isn't drawn, so the point is only roughly right.")
        if not x["floor"]: ask.append(NOFLOOR)
        note = re.sub(r"\s*(\| )?MISSED:.*", "", note, flags=re.S)
        t = {"name": x["name"], "name:ckb": x["ku"], "name:ar": x["ar"], "name:en": x["en"]}
        old = sorted((math.dist(p, o["xy"]), o["id"]) for o in POI if math.dist(p, o["xy"]) < 25 and alike(o["t"], t))
        shops.append((b["side"], along, {"id": "", "side": b["side"], "lat": lat, "lon": lon, "existing_node": old[0][1] if old else None, **t, "tag": tag, "level": x["floor"], "phone": x["phone"], "mapillary": str(photo), "check_date": day,
            "addr:street": SG.get("name") or "", "addr:street:en": SG.get("name_en") or "", "addr:city": "سلێمانی", "addr:postcode": "46001", "sure": bool(x["sure"] and x["tag"]), "signs": signs, "ask": " ".join(ask), "note": note}))
    for b in LIST:
        if b["what"] != "building" and not b["shops"] and not b["extra"]: continue
        for n in b["shops"]:
            all_ = [n] + sorted(m for m, r in READ.items() if r["same_as"] == n); day = max(d for m in all_ for d in (sign[m]["days"] or [sign[m]["date"]]))
            along = sign[n]["along"] if sign[n]["side"] == b["side"] else (b["from_m"] + b["to_m"]) / 2; r = READ[n]
            add(b, along, r, all_, sign[n]["photo"], day, " | ".join(filter(None, ["Signs " + ", ".join(f"#{m}" for m in all_), r["note"]])))
        for k, x in enumerate(b["extra"]):
            along = b["from_m"] + (b["to_m"] - b["from_m"]) * (k + 1) / (len(b["extra"]) + 1); row = min((r for r in FR if r["side"] == b["side"]), key=lambda r: abs(r["at"] - along)); ph = next((v for v in (row["photos"][1], row["photos"][0]) if v), None) or {"id": "", "day": ""}
            nm = x["name"]; full = dict(name=nm, ku=nm if KU.search(nm) else "", ar=nm if AR.search(nm) and not KU.search(nm) else "", en=nm if LA.search(nm) and not AR.search(nm) else "", tag=x["tag"], floor=x["floor"], phone="", sure=False)
            add(b, along, full, [], ph["id"], ph["day"], f"Seen in {row['sheet']} at {row['at']:.0f} m, no cut-out of its sign")
    shops.sort(key=lambda s: (s[0], s[1])); c = collections.Counter()
    for side, _, s in shops: c[side] += 1; s["id"] = f"{sid}_{side[0].upper()}{c[side]:02d}"
    json.dump([s for _, _, s in shops], open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(f"{OUT}: {len(shops)} shops, {sum(bool(s['existing_node']) for _, _, s in shops)} of them update an older OSM point. Now steps 2 to 4 of playbook/prepare-shops.md.")


def check():
    S = J("shops_checked.json"); bad, look = [], []; KEYS = {"id", "side", "lat", "lon", "existing_node", "name", "name:ckb", "name:ar", "name:en", "tag", "level", "phone", "mapillary", "check_date", "addr:street", "addr:street:en", "addr:city", "addr:postcode", "sure", "note"}
    TEXT = [k for k in KEYS if k not in ("lat", "lon", "existing_node", "sure")]; today = dt.date.today().isoformat(); P = {}
    for k in ("id", "existing_node"): bad += [f"{k} {v} is there {c} times" for v, c in collections.Counter(s.get(k) for s in S).items() if v and c > 1]
    for s in S:
        t = f"{s.get('id')} {s.get('name', '')}".strip(); b = lambda x: bad.append(f"{t}: {x}"); l = lambda x: look.append(f"{t}: {x}")
        if KEYS - set(s): b(f"missing: {sorted(KEYS - set(s))}"); continue
        if any(not isinstance(s[k], str) for k in TEXT) or not all(isinstance(s[k], (int, float)) for k in ("lat", "lon")): b("texts must be text (empty if unknown), lat and lon numbers"); continue
        if not re.fullmatch(re.escape(sid) + r"_[LR]\d{2,3}", s["id"]): b(f"id must look like {sid}_L01")
        p = P[s["id"]] = xy(s["lon"], s["lat"]); homes = [h for h in (*DRAWN.values(), *OSM.values()) if h[0].buffer(.3).contains(Point(p))]
        if not homes: (l if s.get("ask") else b)("stands in no building, drawn or in OSM")
        if not re.fullmatch(r"(shop|amenity|office|craft|healthcare|leisure|tourism)=[a-z_]+(; [a-z:_]+=[^=;]+)*", s["tag"]): b(f"tag {s['tag']!r}")
        elif s["tag"] == "shop=yes": l("what kind of shop? shop=yes only if neither sign nor window tells")
        if s["name"] and s["name"] not in (s["name:ckb"], s["name:ar"], s["name:en"]): b("name must be the same as name:ckb, name:ar or name:en")
        if s["sure"] and not s["name"]: b("sure, but no name")
        if s["name:ar"] and KU.search(s["name:ar"]): l(f"letters that Arabic doesn't have, is it Kurdish? {s['name:ar']}")
        if any(x and not AR.search(x) for x in (s["name:ckb"], s["name:ar"])) or (s["name:en"] and AR.search(s["name:en"])): b("a name is in the field of another script")
        if not s["level"]: (l if "floor" in s.get("ask", "").lower() else b)("no floor. Look for its entrance and its windows in the photos. Still not clear? Leave level empty and ask in ask: \"Which floor?\" Never guess 0")
        elif not re.fullmatch(r"-?\d", s["level"]): b("level is a number, street level is 0")
        elif "Which floor?" in s.get("ask", ""): b("has a floor now, so take the question \"Which floor?\" out of ask")
        elif homes and str(homes[0][1] or "").isdigit() and int(s["level"]) >= int(homes[0][1]): b(f"floor {s['level']}, but its building has {homes[0][1]} floors, counted from 0")
        if not re.fullmatch(r"\d+", s["mapillary"]): b("mapillary has to be the number of a photo that shows the shop")
        if not re.fullmatch(r"20\d\d-\d\d-\d\d", s["check_date"]) or s["check_date"] > today: b("check_date is the day of the newest photo that shows the shop")
        elif s["check_date"] < (dt.date.today() - dt.timedelta(days=210)).isoformat(): l(f"last seen {s['check_date']}. Is it still there in the newest photo?")
        for q in filter(None, (q.strip() for q in s["phone"].split(";"))):
            if not re.fullmatch(r"0\d{3} \d{3} \d{4}|0\d{2} \d{3} \d{4}|\d{4}", q): l(f"unusual phone number {q}")
        if s["existing_node"] and not any(o["id"] == s["existing_node"] for o in POI): l(f"the older point {s['existing_node']} isn't in OSM any more")
        for w in E:                                        # shops that OSM has on a building outline
            u = w.get("tags", {})
            if w["type"] == "way" and w["id"] in OSM and any(k in u for k in MAIN) and str(w["id"]) not in s.get("ask", "") and OSM[w["id"]][0].distance(Point(p)) < 25 and (OSM[w["id"]][0].contains(Point(p)) or alike(u, s)): b(f"OSM has {u.get('name', 'a place')} ({' '.join(k + '=' + u[k] for k in MAIN if k in u)}) on the outline way {w['id']}. The same place? Ask the mapper in ask, with that number")
        near = [o for o in POI if o["id"] != s["existing_node"] and not any(q.get("existing_node") == o["id"] for q in S) and math.dist(o["xy"], p) < 25 and (math.dist(o["xy"], p) < 8 or alike(o["t"], s))]
        for o in near: l(f"OSM has {o['t'].get('name') or o['t'].get('name:en') or 'a place without a name'} ({' '.join(k + '=' + o['t'][k] for k in MAIN if k in o['t'])}, point {o['id']}) {math.dist(o['xy'], p):.0f} m away. The same place? Then put its number in existing_node")
    V = [s for s in S if s.get("id") in P]
    for i, a in enumerate(V):
        for c in V[i + 1:]:
            d = math.dist(P[a["id"]], P[c["id"]])
            if d < .3: bad.append(f"{a['id']} and {c['id']} stand on the same spot")
            if d < 40 and alike(a, c): look.append(f"{a['id']} and {c['id']}: nearly the same name, {d:.0f} m apart. One shop?")
    said = " ".join(s.get("note", "") for s in S); used = {n for s in S for n in s.get("signs", [])} | {int(n) for n in re.findall(r"#(\d+)", said)}
    for a, z in re.findall(r"#(\d+)\s*–\s*#(\d+)", said): used |= set(range(int(a), int(z) + 1))
    R = open(D + "shops_report.md", encoding="utf-8").read() if os.path.exists(D + "shops_report.md") else ""
    for n, r in READ.items():
        if r["shop"] and r["same_as"] is None and n not in used and f"#{n}" not in R: bad.append(f"sign #{n} {r['name']} is a shop in read.json, but in no shop here. Left out on purpose? Say why in shops_report.md, with #{n}")
    miss = [k for k in sorted({r["sheet"] for r in FR}) if k not in R]
    if miss: bad.append("shops_report.md doesn't say yet that you looked for missed shops in: " + ", ".join(miss))
    print(f"{len(S)} shops: {sum(bool(s.get('sure')) for s in S)} sure, {sum(not s.get('sure') for s in S)} not; {sum(bool(s.get('existing_node')) for s in S)} update an older point")
    print("\n".join(["LOOK  " + x for x in look[:40]] + ["WRONG " + x for x in bad[:40]]) or "Nothing odd."); print("RESULT:", "not finished" if bad else "the list is complete. Now a person has to compare every shop with its photo."); sys.exit(bool(bad))
draft() if sys.argv[1] == "draft" else check()
