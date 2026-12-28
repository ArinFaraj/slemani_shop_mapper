#!/usr/bin/env python3
"""The numbered road sections people can claim: every shop street of the city, both sides together, cut at side streets, 500 m or less.
  python3 sections.py [city_images.json[.gz]] [today]   -> shop_mapper/sections.json  (without a file, fetches the branch "city-images")
The numbers must never change, because people claim by number. So when sections.json exists, its sections are kept and only their coverage is counted again;
delete it only if nobody has claimed anything yet."""
import os
exec(open("eligibility_map.py").read())          # its spots every 10 m (sp, br, pi), what each side needs (need) and on how many days it was filmed (res)
OUT = "shop_mapper/sections.json"; RANK = {h: i for i, h in enumerate(("trunk", "primary", "secondary", "tertiary", "unclassified", "residential", "living_street"))}; MAX = 500
J = collections.defaultdict(set)                  # points where streets meet
for r in json.load(open("data/city_road_tags.json")):
    t = r["t"]; h = t.get("highway", "").replace("_link", "")
    if h in WIDE:
        for q in r["g"]: J[round(q[0], 6), round(q[1], 6)].add((t.get("name:en") or t.get("name", ""), r["id"]))
ang = lambda a, b: abs((a - b + 90) % 180 - 90)
def word(dx, dy): return ("east" if dx > 0 else "west") if abs(dx) > abs(dy) else ("north" if dy > 0 else "south")
def members(l, one_):                             # the spots that belong to a section: its own street, and parallel carriageways of a divided road
    c = l.interpolate(.5, normalized=True); near = np.array(tree_sp.query_ball_point((c.x, c.y), l.length / 2 + 70)); M_ = []
    if not len(near): return near, near
    xy_ = sp[near]; pr = np.array([l.project(Point(q)) for q in xy_]); d = np.array([l.distance(Point(q)) for q in xy_]); a = [l.interpolate(max(0, s - 6)) for s in pr]; b = [l.interpolate(min(l.length, s + 6)) for s in pr]
    B_ = np.array([math.degrees(math.atan2(q.x - p.x, q.y - p.y)) % 360 for p, q in zip(a, b)]); inside = (pr > 1) & (pr < l.length - 1); par = ang(br[near], B_) < 30
    own = inside & (d < 1.5) & par; side = inside & (d < 60) & par & one[near] & one_; return near[own | side], np.c_[near, B_][own | side]
from shapely.geometry import Point
tree_sp = cKDTree(sp)
if os.path.exists(OUT): SEC = [dict(s, l=LineString([(x * K, y * M) for y, x in s["g"]])) for s in json.load(open(OUT))["sections"]]
else:
    chains = []
    for i, p in enumerate(P):
        k = (p["h"], p["n"], p["en"], p["one"]); c = list(p["l"].coords)
        if chains and chains[-1][0] == k and math.dist(chains[-1][1][-1], c[0]) < .5: chains[-1][1] += c[1:]
        else: chains.append([k, c])
    chains = sorted(((k, LineString(c)) for k, c in chains if len(c) > 1), key=lambda t: (RANK[t[0][0]], -t[1].length)); taken = np.zeros(len(sp), bool); SEC = []
    for (h, n, en, o1), l in chains:
        pos = np.arange(STEP / 2, l.length, STEP); q = np.array([(p.x, p.y) for p in (l.interpolate(s) for s in pos)])
        if len(q) < 8: continue
        dd, ii = tree_sp.query(q, k=1); free_ = ~taken[ii]; runs, st = [], None
        for i, f in enumerate(list(free_) + [False]):
            if f and st is None: st = i
            if not f and st is not None: runs.append((st * STEP, min(i * STEP, l.length))); st = None
        cum = [0]; C = list(l.coords); [cum.append(cum[-1] + math.dist(a, b)) for a, b in zip(C, C[1:])]
        js = [(s, sorted(x[0] for x in J.get((round(c[0] / K, 6), round(c[1] / M, 6)), ()) if x[0] not in (n, en))) for s, c in zip(cum, C) if len(J.get((round(c[0] / K, 6), round(c[1] / M, 6)), ())) > 1]
        for a, z in runs:
            if z - a < 100: continue
            cut = [a]
            while z - cut[-1] > MAX:
                s0 = cut[-1]; left = z - s0; aim = left / math.ceil(left / MAX); w = [s for s, _ in js if s0 + 200 < s <= s0 + MAX and (z - s > 150)]; cut.append(min(w, key=lambda s: abs(s - s0 - max(aim, 380))) if w else s0 + aim)
            cut.append(z)
            for s0, s1 in zip(cut, cut[1:]):
                g = substring(l, s0, s1); nm = lambda s: next((x for d, L_ in sorted((abs(s - t), L_) for t, L_ in js if abs(s - t) < 30) for x in L_ if x), "")
                SEC.append(dict(l=g, h=h, n=n, en=en, one=o1, a=nm(s0), z=nm(s1))); m_, _ = members(g, o1); taken[m_] = True
S_ = np.array([s[:2] for s in json.load(open("data/city_store_signs.json"))]) * [K, M]; dS, jS = tree_sp.query(S_, distance_upper_bound=45); per = np.bincount(jS[dS < 45], minlength=len(sp)); rows = []
for s in SEC:
    l = s["l"]; m_, mb = members(l, s["one"]); sg = int(per[m_].sum()) if len(m_) else 0
    if "id" not in s and (l.length < 120 or sg * 100 < 3 * l.length): continue
    A_, B_ = [], []; F_ = []
    for i, b in mb:
        i = int(i); same = abs((br[i] - b + 180) % 360 - 180) < 90
        for side in (0, 1):
            if need[i, side]: (A_ if (side == 0) == same else B_).append(res[i, side])
        if l.distance(Point(sp[i])) < 1.5: F_.append(res[i, 2])
    p, q = l.interpolate(0), l.interpolate(1, normalized=True); dx, dy = q.x - p.x, q.y - p.y; cov = []; two, once, fresh = [], [], []
    for w, L_ in ((word(-dy, dx), A_), (word(dy, -dx), B_), ("front", F_)):
        if not L_: continue
        L_ = np.array(L_); f = lambda x: round(float(x.mean()), 2); cov.append([w, round(100 * f(L_[:, 0] >= 1)), round(100 * f(L_[:, 0] >= 2))]); once.append(f(L_[:, 0] >= 1)); two.append(f(L_[:, 0] >= 2)); fresh.append(f(L_[:, 1] >= 1))
    e = "ready" if min(two) >= .95 and min(fresh) >= .95 else "usable" if min(once) >= .95 else "film"
    rows.append(dict({k: s[k] for k in ("id", "state", "by") if k in s}, n=s["n"], en=s["en"], h=s["h"], one=s["one"], a=s["a"], z=s["z"], m=s.get("m") or round(l.length), signs=sg, e=e, cov=cov, g=s.get("g") or [[round(y / M, 6), round(x / K, 6)] for x, y in l.simplify(1).coords]))      # a section that has its number keeps its line: simplified again at every count it would drift
if "id" not in rows[0]:
    rows.sort(key=lambda r: (np.mean([g[1] for g in r["g"]]), r["g"][0])); [r.update(id=f"{i:03d}") for i, r in enumerate(rows, 1)]
    done = LineString([(x * K, y * M) for x, y, *_ in json.load(open("data/pilot_road_39.geojson"))["features"][0]["geometry"]["coordinates"]]).buffer(45); gal = LineString([(x * K, y * M) for x, y in json.load(open("next_road/options.json"))[1]["line"]]).buffer(45)
    for r in rows:
        l = LineString([(x * K, y * M) for y, x in r["g"]])
        for z, st, part in ((done, "done", .6), (gal, "taken", .4)):
            if l.intersection(z).length > part * l.length and (st != "done" or "عیرفان" in r["n"]): r.update(state=st, by="Rawaz")
json.dump(dict(photos_until=str(dt.date.fromordinal(int(day.max()))), counted=today, sections=rows), open(OUT, "w"), ensure_ascii=False, separators=(",", ":"))
c = collections.Counter(r["e"] for r in rows); print(len(rows), "sections", dict(c), "| km", round(sum(r["m"] for r in rows) / 1000), "| signs", sum(r["signs"] for r in rows), "| no name", sum(not (r["n"] or r["en"]) for r in rows), "| no name and no side street", sum(not (r["n"] or r["en"] or r["a"] or r["z"]) for r in rows), "|", os.path.getsize(OUT) // 1024, "KB")
