#!/usr/bin/env python3
"""Pictures of whole building fronts along one road section, so that somebody (or an AI) can describe the buildings: playbook/describe-buildings.md
  python3 front_photos.py 198        after shop_signs.py 198 -> data/s198/fronts/left_01.jpg ... and data/s198/fronts.json
Every 20 m on each side one row: a wide view from across the road, a nearer view of another day, and a view along the road for the upper floors.
Yellow numbers are the sign cut-outs of data/s198/signs.json, drawn where Mapillary saw them; thin white boxes are signs that were not read yet. Needs MLY_TOKEN, so it runs as the job "front photos"."""
import collections, datetime as dt, io, json, math, sys, time, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import LineString, Point, Polygon
from section_geo import sec_id
if sys.argv[2:3] in (["picture"], ["solve"]): exec(open("front_picture.py").read()); sys.exit()      # where each photo was taken, then the picture of the whole street front
if sys.argv[2:3] == ["drive"]: exec(open("drive_photos.py").read()); sys.exit()      # the photos themselves, for a picture of the whole street front
sys.argv = [sys.argv[0], sec_id(sys.argv[1])]; src = open("shop_signs.py").read(); exec(src[:src.index("# 1. every store sign")])     # get, many, the section and its line
exec("def outline" + src.split("def outline", 1)[1].split("many(outline", 1)[0])
J = json.load(open(D + "/signs.json"))["fronts"]; S = [dict(id=s, no=f["no"]) for f in J for s in f["signs"]]; many(outline, S); MARK = collections.defaultdict(list)
PH = {f["no"]: f["photo"] for f in J}; READ = {}                  # of the signs grouped under one number, only the largest in its cut-out was read
for n_ in PH:
    q = [((o[3] - o[1]) * (o[4] - o[2]), s["id"]) for s in S if s["no"] == n_ for o in s["o"] if o[0] == PH[n_]]
    if q: READ[n_] = max(q)[1]
for s in S:
    for i, *b in s["o"]: MARK[i].append((s["no"] if READ.get(s["no"]) == s["id"] else None, b))
def at(x, y):                                                     # metres along, metres to the left of the line, direction of the road there
    p = Point(x, y); a = line.project(p); q0, q1 = line.interpolate(max(0, a - 6)), line.interpolate(min(line.length, a + 6)); dx, dy = q1.x - q0.x, q1.y - q0.y; n = math.hypot(dx, dy); c = line.interpolate(a); return a, (dx * (p.y - c.y) - dy * (p.x - c.x)) / n, math.degrees(math.atan2(dx, dy)) % 360
# END OF AT (drive_photos.py runs the lines from "def at" to here; nothing in between may need the signs)
# a sign closer than 8 m to the line stands on the road: Mapillary's position is wrong (section 588: six of seven on the left, so every photo of that side was refused)
OFF = {k: [o for o in (abs(at(f["ll"][1] * K, f["ll"][0] * M)[1]) for f in J if f["side"] == k) if o >= 8] for k in ("left", "right")}
SL = {k: float(np.median(o)) if o else 40. for k, o in OFF.items()}; print("signs stand", {k: round(v) for k, v in SL.items()}, "m from the line")
P = {}
def box(s):
    c = line.interpolate(s); r = 50; o = []
    for k in (-1, 0, 1):
        b = ((c.x + k * 34 - 17) / K, (c.y - r) / M, (c.x + k * 34 + 17) / K, (c.y + r) / M); d = get("images", bbox=",".join(f"{v:.6f}" for v in b), fields="id,captured_at,compass_angle,computed_compass_angle,geometry,computed_geometry,quality_score,camera_type", limit=2000); o += d.get("data", [])
    return o
for L in many(box, np.arange(0, line.length + 30, 30), 8):
    for x in L: P[x["id"]] = x
V = []
for x in P.values():
    t = dt.datetime.fromtimestamp(x["captured_at"] / 1000, dt.UTC)
    ang = x.get("computed_compass_angle"); solved = ang is not None; ang = ang if solved else x.get("compass_angle")      # the camera's own angle is the car's, wrong for side windows
    if ang is None or x.get("camera_type") in ("spherical", "equirectangular") or not 5 <= t.hour <= 16 or (x.get("quality_score") or .5) < .25: continue
    where = (x.get("computed_geometry") or x.get("geometry") or {}).get("coordinates")
    if not where: continue
    lo, la = where; a, off, br = at(lo * K, la * M)
    if abs(off) < 48: V.append(dict(id=x["id"], a=a, off=off, look=(ang - br) % 360, solved=solved, day=str(t.date()), q=x.get("quality_score") or .5))
print(len(P), "photos around,", len(V), "usable in daylight"); new = (dt.date.today() - dt.timedelta(days=210)).isoformat(); ROW = []
rec = lambda d: max(0, 1 - (dt.date.today() - dt.date.fromisoformat(d)).days / 420)
for side, sg in (("left", 1), ("right", -1)):
    far = lambda v: SL[side] - sg * v["off"]; mid = 270 if side == "left" else 90; spots = np.arange(10, line.length, 20)
    sv = [v for v in V if v["solved"] and abs((v["look"] - mid + 180) % 360 - 180) < 28 and far(v) > 6]; days = collections.defaultdict(list); [days[v["day"]].append(v) for v in sv if v["day"] >= new]
    def score(L): return sum(max([min(far(v), 45) / 45 * .6 + v["q"] * .25 + rec(v["day"]) * .15 for v in L if abs(v["a"] - s) < 7] or [0]) for s in spots)
    best = max(days, key=lambda d: score(days[d])) if days else None; print(side, "wide view:", best, "| other days:", sorted(days))
    for s in spots:
        pick = lambda L, f: max(L, key=f, default=None); A = pick([v for v in days.get(best, []) if abs(v["a"] - s) < 8], lambda v: min(far(v), 45) / 45 + v["q"] * .3 - abs(v["a"] - s) / 20) or pick([v for v in sv if abs(v["a"] - s) < 8], lambda v: min(far(v), 45) / 45 + v["q"] * .3 + rec(v["day"]))
        B = pick([v for v in sv if A and v["day"] != A["day"] and abs(v["a"] - s) < 8], lambda v: (8 < far(v) < 30) * .8 + v["q"] * .5 + rec(v["day"]) * .8 - abs(v["a"] - s) / 20)
        O = pick([v for v in V if (((v["look"] < 30 or v["look"] > 330) and 22 < s - v["a"] < 42) or (abs(v["look"] - 180) < 30 and 22 < v["a"] - s < 42))], lambda v: v["q"] * .6 + rec(v["day"]) * .8 - abs(abs(s - v["a"]) - 30) / 40 + (abs(v["off"]) < 25) * .2)
        ROW.append(dict(side=side, s=float(s), v=[A, B, O]))
W, H, PER = 1120, 630, 3; import os; os.makedirs(D + "/fronts", exist_ok=True); font = ImageFont.load_default(24); small = ImageFont.load_default(22)
def photo(i):
    for k in range(4):
        try: return Image.open(io.BytesIO(urllib.request.urlopen(get(i, fields="thumb_2048_url")["thumb_2048_url"], timeout=90).read())).convert("RGB")
        except Exception: time.sleep(2 ** k)
ids = sorted({v["id"] for r in ROW for v in r["v"] if v}); PIC = dict(zip(ids, many(photo, ids, 8))); out = []
for side in ("left", "right"):
    R = [r for r in ROW if r["side"] == side]
    for n in range(0, len(R), PER):
        sh = Image.new("RGB", (3 * W + 24, PER * (H + 40)), (24, 27, 33)); dr = ImageDraw.Draw(sh)
        for j, r in enumerate(R[n:n + PER]):
            y = j * (H + 40); dr.text((10, y + 6), f"{side} side, around {r['s']:.0f} m", fill=(130, 255, 150), font=font)
            for k, (v, name) in enumerate(zip(r["v"], ("wide", "nearer, another day", "along the road"))):
                im = PIC.get(v["id"]) if v else None; x = k * (W + 12)
                if im is None: dr.text((x + 20, y + 80), "no photo", fill=(200, 200, 200), font=font); continue
                f = min(W / im.width, H / im.height); c = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS); d = ImageDraw.Draw(c)
                for no_, bx in MARK.get(v["id"], []):
                    q = [bx[0] * c.width, bx[1] * c.height, bx[2] * c.width, bx[3] * c.height]; d.rectangle(q, outline=(255, 220, 0) if no_ else (235, 235, 235), width=2 if no_ else 1)
                    if not no_: continue
                    w = d.textlength(str(no_), font=small); d.rectangle((q[0], q[1] - 25, q[0] + w + 8, q[1]), fill=(0, 0, 0)); d.text((q[0] + 4, q[1] - 25), str(no_), fill=(255, 220, 0), font=small)
                sh.paste(c, (x, y + 38)); dr.text((x + (430 if k == 0 else 10), y + 6), f"{name}, {v['day']}", fill=(190, 198, 210), font=font)
            out.append(dict(sheet=f"{side}_{n // PER + 1:02d}", side=side, at=r["s"], photos=[v and dict(id=v["id"], day=v["day"], signs=sorted({m[0] for m in MARK.get(v["id"], []) if m[0]})) for v in r["v"]]))
        sh.save(f"{D}/fronts/{side}_{n // PER + 1:02d}.jpg", quality=82)
# what OpenStreetMap has there already
E = json.load(urllib.request.urlopen(urllib.request.Request("https://api.openstreetmap.org/api/0.6/map.json?bbox=" + ",".join(f"{v:.6f}" for v in ((line.bounds[0] - 90) / K, (line.bounds[1] - 90) / M, (line.bounds[2] + 90) / K, (line.bounds[3] + 90) / M)), headers={"User-Agent": "slemani-shop-mapper (github.com/rawazrauf)"}), timeout=120))["elements"]
N = {e["id"]: (e["lon"] * K, e["lat"] * M) for e in E if e["type"] == "node"}; osm = []
for e in E:
    t = e.get("tags") or {}
    if e["type"] != "way" or not ("building" in t or t.get("highway") in ("residential", "tertiary", "secondary", "unclassified", "service")): continue
    q = [at(*N[n]) for n in e["nodes"] if n in N]; ins = [z for z in q if abs(z[1]) < 75]
    if not ins or max(z[0] for z in ins) < 2 or min(z[0] for z in ins) > line.length - 2 or min(abs(z[1]) for z in ins) > SL["left"] + 30: continue
    osm.append(dict(way=e["id"], what="building" if "building" in t else "street", name=t.get("name:en") or t.get("name", ""), side="left" if np.mean([z[1] for z in ins]) > 0 else "right", from_m=round(min(z[0] for z in ins)), to_m=round(max(z[0] for z in ins)), tags={k: v for k, v in t.items() if k.startswith("building")}))
osm = [o for o in osm if o["what"] == "building" or o["to_m"] - o["from_m"] < 60]
json.dump(dict(section=no, length=round(line.length), rows=out, in_osm=sorted(osm, key=lambda o: (o["side"], o["from_m"]))), open(D + "/fronts.json", "w"), ensure_ascii=False, indent=1)
print(len(out), "rows,", len({o["sheet"] for o in out}), "sheets | rows without a wide view:", sum(not r["v"][0] for r in ROW), "nearer:", sum(not r["v"][1] for r in ROW), "along:", sum(not r["v"][2] for r in ROW), "| in OSM:", collections.Counter(o["what"] for o in osm))
