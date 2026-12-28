#!/usr/bin/env python3
"""Which streets are filmed well enough on Mapillary to be mapped? The rule of qualify_road.py, run over every road of the city.
  python3 eligibility_map.py [city_images.json[.gz]] [today]   -> data/eligibility.json, then eligibility_draw.py makes the picture
Without a file, reads /tmp/city_images.json or fetches city_images.json.gz from the branch "city-images" (made by the job "whole city").
Stricter than qualify_road.py in two ways, because side streets and parallel streets are close together: a photo counts for a road only if the
car was driving along it, and only from as far away as the road is wide. A side that faces another carriageway of the same road needs no photo."""
import collections, datetime as dt, gzip, json, math, os, subprocess, sys
import numpy as np
from scipy.spatial import cKDTree
from shapely.geometry import LineString, MultiLineString
from shapely.ops import linemerge, substring
K, M, STEP, PIECE = 111320 * math.cos(math.radians(35.56)), 110950, 10, 500
today = sys.argv[2] if len(sys.argv) > 2 else str(dt.date.today()); new = (dt.date.fromisoformat(today) - dt.timedelta(days=183)).toordinal()
WIDE = {"trunk": 35, "primary": 35, "secondary": 35, "tertiary": 20, "residential": 12, "unclassified": 12, "living_street": 12}
G = collections.defaultdict(list)
for r in json.load(open("data/city_road_tags.json")):
    t = r["t"]; h = t.get("highway", "").replace("_link", "")
    if h in WIDE and len(r["g"]) > 1 and t.get("tunnel") != "yes" and not t["highway"].endswith("_link"):
        g = r["g"][::-1] if t.get("oneway") == "-1" else r["g"]; G[h, t.get("name", ""), t.get("oneway") in ("yes", "-1"), t.get("name:en", "")].append([(x * K, y * M) for x, y in g])
P = []
for (h, n, one, en), L in G.items():
    m = linemerge(MultiLineString(L), directed=one) if len(L) > 1 else LineString(L[0])
    for l in getattr(m, "geoms", [m]):
        k = max(1, math.ceil(l.length / PIECE))
        for i in range(k):
            s = substring(l, l.length * i / k, l.length * (i + 1) / k)
            if s.length >= 25: P.append(dict(h=h, n=n, en=en, one=one, l=s))
sp, br, pi = [], [], []
for i, p in enumerate(P):
    for d in np.arange(STEP / 2, p["l"].length, STEP):
        a, b = p["l"].interpolate(max(0, d - 4)), p["l"].interpolate(min(p["l"].length, d + 4)); q = p["l"].interpolate(d); sp.append((q.x, q.y)); br.append(math.degrees(math.atan2(b.x - a.x, b.y - a.y)) % 360); pi.append(i)
sp, br, pi = np.array(sp), np.array(br), np.array(pi); print(len(P), "pieces,", len(sp), "spots")
one = np.array([P[i]["one"] for i in pi]); wide = np.array([WIDE[P[i]["h"]] for i in pi]); u = np.c_[np.sin(np.radians(br)), np.cos(np.radians(br))]
need = np.ones((len(sp), 2), bool); T1 = cKDTree(sp[one]); O = np.nonzero(one)[0]          # left, right
for i, near in zip(O, T1.query_ball_point(sp[O], 46)):
    j = O[near]; v = sp[j] - sp[i]; al, la = v @ u[i], v[:, 0] * u[i][1] - v[:, 1] * u[i][0]; par = abs(((br[j] - br[i] + 90) % 180) - 90) < 25; w = par & (abs(al) < 15)
    need[i] = [not np.any(w & (la < -5)), not np.any(w & (la > 5))]
src = sys.argv[1] if len(sys.argv) > 1 else ("/tmp/city_images.json" if os.path.exists("/tmp/city_images.json") else "/tmp/city-images/city_images.json.gz")
if src == "/tmp/city-images/city_images.json.gz" and not os.path.exists(src): subprocess.run('rm -rf /tmp/city-images; git clone -q --depth 1 -b city-images "$(git remote get-url origin)" /tmp/city-images', shell=True, check=True)
I = json.load(gzip.open(src, "rt") if src.endswith(".gz") else open(src)); X = np.array([[r[0] * K, r[1] * M] for r in I]); t = np.array([r[3] or 0 for r in I], float); look = np.array([r[4] if r[4] is not None else np.nan for r in I], float); sq = np.unique([r[5] or "" for r in I], return_inverse=True)[1]
o = np.lexsort((t, sq)); Xo, so = X[o], sq[o]; a, b = np.arange(len(o)) - 2, np.arange(len(o)) + 2
def far(k, step):                                                  # a neighbour in the same drive
    k = np.clip(k, 0, len(o) - 1); bad = so[k] != so; k[bad] = np.arange(len(o))[bad]; return k
v = Xo[far(b, 1)] - Xo[far(a, 1)]; hd = np.degrees(np.arctan2(v[:, 0], v[:, 1])); hd[np.hypot(*v.T) < 1.5] = np.nan; head = np.empty(len(o)); head[o] = hd
hour = (t / 3.6e6) % 24; ok = (t > 0) & (hour >= 5) & (hour < 17) & ~np.isnan(look) & ~np.isnan(head); X, day, look, head = X[ok], (t[ok] // 8.64e7).astype(int) + 719163, look[ok], head[ok]; print(ok.sum(), "daylight photos of", len(ok))
tree = cKDTree(X); res = np.zeros((len(sp), 3, 2), int)            # left, right, front: days, and seen in the last 6 months
for s in range(0, len(sp), 4000):
    Q = tree.query_ball_point(sp[s:s + 4000], np.hypot(wide[s:s + 4000], 7), workers=2)
    for i, q in enumerate(Q, s):
        if not q: continue
        q = np.array(q); w = X[q] - sp[i]; al, la = w @ u[i], w[:, 0] * u[i][1] - w[:, 1] * u[i][0]; q = q[(abs(al) <= 7) & (abs(la) <= wide[i]) & (abs(((head[q] - br[i] + 90) % 180) - 90) < 35)]
        if not len(q): continue
        k = (look[q] - br[i]) % 360
        for c, m in enumerate((abs(k - 270) < 40, abs(k - 90) < 40, (k < 35) | (k > 325) | (abs(k - 180) < 35))):
            d = np.unique(day[q[m]]); res[i, c] = len(d), int(len(d) and d[-1] >= new)
free = np.c_[~need, np.zeros(len(sp), bool)]
S = np.array([s[:2] for s in json.load(open("data/city_store_signs.json"))]) * [K, M]; d, j = cKDTree(sp).query(S, distance_upper_bound=45); signs = np.bincount(pi[j[d < 45]], minlength=len(P)); out = []
for i, p in enumerate(P):
    w = pi == i if False else slice(*np.searchsorted(pi, [i, i + 1])); r, f = res[w], free[w]
    two = ((r[:, :, 0] >= 2) | f).mean(0).min(); once = ((r[:, :, 0] >= 1) | f).mean(0).min(); fresh = ((r[:, :, 1] >= 1) | f).mean(0).min()
    two, once, fresh = (round(float(x), 2) for x in (two, once, fresh))
    e = "ready" if two >= .95 and fresh >= .95 else "usable" if once >= .95 else "not enough" if (r[:, 2, 0] >= 1).mean() >= .5 or (r[:, :2, 0] >= 1).any(1).mean() >= .5 else "not filmed"
    if f[:, 0].mean() > .6 and f[:, 1].mean() > .6: e = "no shop side"    # the middle carriageway between two frontage roads
    out.append(dict(h=p["h"], n=p["n"], en=p["en"], m=round(p["l"].length), why=[[round(float(((r[:, c, 0] >= k) | f[:, c]).mean()), 2) for k in (1, 2)] for c in range(3)], signs=int(signs[i]), e=e, g=[[round(x / K, 6), round(y / M, 6)] for x, y in p["l"].coords]))
json.dump(dict(photos_until=str(dt.date.fromordinal(int(day.max()))), today=today, pieces=out), open("data/eligibility.json", "w"), ensure_ascii=False, separators=(",", ":"))
for nm, F in (("all streets", lambda p: True), ("shop streets", lambda p: p["signs"] * 100 >= 3 * p["m"])):
    c = collections.Counter(); s = collections.Counter()
    for p in out:
        if F(p): c[p["e"]] += p["m"] / 1000; s[p["e"]] += p["signs"]
    print(nm, {k: f"{c[k]:.0f} km, {s[k]} signs" for k in ("ready", "usable", "not enough", "not filmed", "no shop side")})
