#!/usr/bin/env python3
"""Cut the shop signs of one road section out of Mapillary, ready to be read. First step for the shops of every road (playbook/3-signs.md, part A).
  python3 shop_signs.py 198          a section number of the claim map -> data/s198/signs.json and data/s198/signs/sheet_01.jpg ...
  python3 shop_signs.py 198 views    only the several views of each sign, for a section that has its signs.json already. The numbers stay as they are
Both end with up to 6 views of every sign (other days, other angles): data/s198/sign_views.json and data/s198/sign_views/<number>_<photo>.webp.
Each sign point on the map knows the photos it was seen in. For each front the newest photo with a large, complete outline is chosen and cut from the
full-size picture: the sign close up, and below it the front around it. Nothing is read. Needs MLY_TOKEN, so it runs as the job "shop signs"."""
import base64, collections, concurrent.futures as cf, datetime as dt, io, json, math, os, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
import mapbox_vector_tile as mvt, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.cluster.hierarchy import fcluster, linkage
from shapely.geometry import LineString, Point
from section_geo import sec_id
T = os.environ["MLY_TOKEN"]; API = "https://graph.mapillary.com/"; K, M = 111320 * math.cos(math.radians(35.56)), 110950; SIDE, PER, W, H = 70, 12, 640, 560
def get(path, **q):
    u = API + path + "?" + urllib.parse.urlencode(q); m = ""
    for k in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"Authorization": "OAuth " + T}), timeout=60))
        except urllib.error.HTTPError as e:
            m = f"{e.code} {e.read().decode()[:160]}".replace(T, "***")
            if e.code in (400, 403, 404): return {"error": m}
        except Exception as e: m = type(e).__name__
        time.sleep(2 ** k)
    return {"error": m}
def many(f, L, n=24):
    with cf.ThreadPoolExecutor(n) as x: return list(x.map(f, L))
sid = sec_id(sys.argv[1]); no = sid[1:]; subprocess.run("git fetch -q --depth 1 origin main", shell=True, check=True)
sec = next(s for s in json.loads(subprocess.run("git show FETCH_HEAD:sections.json", shell=True, capture_output=True, check=True).stdout)["sections"] if s["id"] == no)
ONLY = sys.argv[2:] == ["views"]
D = f"data/{sid}"; line = LineString([(x * K, y * M) for x, y in json.load(open(D + "/road.geojson"))["features"][0]["geometry"]["coordinates"]] if os.path.exists(D + "/road.geojson") else [(x * K, y * M) for y, x in sec["g"]]); os.makedirs(D + "/signs", exist_ok=True); print(f"Section {no}: {sec['en'] or sec['n'] or 'no name'}, {line.length:.0f} m, {sec['signs']} sign points on the claim map")      # start_section.py has made it reach whole blocks
# 1. every store sign on both sides
F = {}
if ONLY:                                                       # the signs and their numbers as they were found the first time
    OLD = json.load(open(D + "/signs.json"))["fronts"]; S = [dict(id=i) for f in OLD for i in f["signs"]]; print(len(OLD), "fronts,", len(S), "signs")
else:
    for s in np.arange(0, line.length + 60, 60):
        p = line.interpolate(min(s, line.length)); r = SIDE + 35; b = ((p.x - r) / K, (p.y - r) / M, (p.x + r) / K, (p.y + r) / M)
        d = get("map_features", object_values="object--sign--store", bbox=",".join(f"{v:.6f}" for v in b), fields="id,geometry,first_seen_at,last_seen_at,images", limit=2000)
        if "error" in d: sys.exit("map_features: " + d["error"])
        for f in d["data"]: F[f["id"]] = f
    # now and then Mapillary leaves out a sign's position (section 468, 30 Dec 2026): ask for that sign alone, else go on without it
    bare = [i for i, f in F.items() if not (f.get("geometry") or {}).get("coordinates")]
    for i in bare:
        f = get(i, fields="id,geometry,first_seen_at,last_seen_at,images")
        if (f.get("geometry") or {}).get("coordinates"): F[i] = f
        else: del F[i]
    if bare: print(len(bare), "signs came without a position,", sum(i not in F for i in bare), "of them left out")
    S = []
    for f in F.values():
        lo, la = f["geometry"]["coordinates"]; p = Point(lo * K, la * M); a = line.project(p); q0, q1 = line.interpolate(max(0, a - 3)), line.interpolate(min(line.length, a + 3)); off = (q1.x - q0.x) * (p.y - q0.y) - (q1.y - q0.y) * (p.x - q0.x)
        if p.distance(line) < SIDE and 0 < a < line.length: S.append(dict(id=f["id"], ll=[round(la, 7), round(lo, 7)], xy=(p.x, p.y), a=a, side="left" if off > 0 else "right", first=str(f.get("first_seen_at"))[:10], last=str(f.get("last_seen_at"))[:10], im=[i["id"] for i in (f.get("images") or {}).get("data", [])]))
    print(len(F), "signs around,", len(S), "along the section")
# 2. their outlines, straight from the sign
def outline(s):
    d = get(s["id"] + "/detections", fields="id,geometry,image", limit=1000); s["err"] = d.get("error"); s["o"] = []
    for x in d.get("data", []):
        try: lay = next(iter(mvt.decode(base64.b64decode(x["geometry"]), default_options={"y_coord_down": True}).values()))
        except Exception: continue
        c = [q for f in lay["features"] for r in f["geometry"]["coordinates"] for q in (r if isinstance(r[0][0], (int, float)) else r[0])]
        if c and x.get("image"): c = np.array(c, float) / lay["extent"]; s["o"].append((x["image"]["id"], *c.min(0), *c.max(0)))
many(outline, S); print("outlines:", sum(len(s["o"]) for s in S), "| signs without any:", sum(not s["o"] for s in S), "| errors:", next((s["err"] for s in S if s["err"]), None))
# 3. the photos: size, day, hour
ids = sorted({o[0] for s in S for o in s["o"]}); I = {}
def info(L):
    d = get("images", image_ids=",".join(L), fields="id,captured_at,width,height,quality_score,camera_type,make,computed_geometry,geometry,computed_compass_angle,compass_angle")
    for x in d.get("data", []): I[x["id"]] = x
    return d.get("error")
print("photos:", len(ids), next((e for e in many(info, [ids[i:i + 50] for i in range(0, len(ids), 50)], 8) if e), ""), "| known:", len(I))
# the photos, cut out
def photo(i):
    for k in range(4):
        d = get(i, fields="thumb_original_url")
        try: return Image.open(io.BytesIO(urllib.request.urlopen(d["thumb_original_url"], timeout=90).read())).convert("RGB")
        except Exception: time.sleep(2 ** k)
def cut(im, b, w, h):
    x0, y0, x1, y1 = b; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; bw, bh = max(x1 - x0, (y1 - y0) * w / h), max(y1 - y0, (x1 - x0) * h / w); c = im.crop([round(q) for q in (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2)]); return c.resize((w, h), Image.LANCZOS)
# 6. several views of each sign (Rawaz's idea, 29 Dec 2026): the mapper picks the photo that becomes the shop's mapillary tag
def several(fronts, most=6):
    by = {s["id"]: s for s in S}; force = collections.defaultdict(set); jobs = collections.defaultdict(list); out = {}
    try:                                                       # the photo a shop is linked to is always among its views, if the sign was found in it
        for x in json.loads(subprocess.run(["git", "show", f"FETCH_HEAD:sections/{sid}/shops.json"], capture_output=True, check=True).stdout):
            for n in x["signs"]: force[n].add(x["mapillary"])
    except Exception: pass
    for f in fronts:
        g = [by[i] for i in f["signs"]]; A = lambda o: (o[3] - o[1]) * (o[4] - o[2]); here = [(A(o), s["id"]) for s in g for o in s["o"] if o[0] == f["photo"]]
        if not here: continue
        main = by[max(here)[1]]; C = {}                         # the sign that was cut out and read. Only photos Mapillary ties to this very sign: points close by, tried on 30 Dec 2026, were a neighbour's sign 5 times out of 6
        for s in g:
            for i, x0, y0, x1, y1 in s["o"]:
                m = I.get(i)
                if not m or m.get("camera_type") in ("spherical", "equirectangular"): continue
                w, h = (x1 - x0) * m["width"], (y1 - y0) * m["height"]; t = dt.datetime.fromtimestamp(m["captured_at"] / 1000, dt.UTC); must = i == f["photo"] or i in force[f["no"]]
                if s is not main and i not in force[f["no"]]: continue
                if not must and (h < 24 or w < 40 or not 4 <= t.hour <= 17): continue
                whole = bool(min(x0, y0, 1 - x1, 1 - y1) >= .004); sc = math.sqrt(min(w * h, 250000)) * (1 if whole else .4) * ((m.get("quality_score") or .5) * .5 + .5)
                c = ((m.get("computed_geometry") or m.get("geometry") or {}).get("coordinates")) or [0, 0]
                v = dict(photo=i, day=str(t.date()), px=int(round(h)), whole=whole, score=round(float(sc), 1), main=s is main, must=must, b=(x0, y0, x1, y1), at=(c[0] * K, c[1] * M), to=m.get("computed_compass_angle") or m.get("compass_angle") or 0)
                if i not in C or (v["main"], sc) > (C[i]["main"], C[i]["score"]): C[i] = v
        if not C: continue
        V = [v for v in C.values() if v["must"]]; top = max(v["score"] for v in C.values()); rest = [v for v in C.values() if not v["must"] and v["score"] > .25 * top]
        def worth(v):                                          # less for a photo that shows nearly the same as one that's in already
            k = 1
            for u in V:
                near = math.dist(u["at"], v["at"]) < 4 and abs((u["to"] - v["to"] + 180) % 360 - 180) < 20
                k = min(k, .25 if near and u["day"] == v["day"] else .6 if near or u["day"] == v["day"] else 1)
            return v["score"] * k
        while rest and len(V) < most: best = max(rest, key=worth); V.append(best); rest.remove(best)
        out[f["no"]] = V
        for v in V: jobs[v["photo"]].append((f["no"], v))
    os.makedirs(D + "/sign_views", exist_ok=True); done = set()
    for x in os.listdir(D + "/sign_views"): os.remove(f"{D}/sign_views/{x}")
    def save(i):
        im = photo(i)
        if im is None: return
        for n, v in jobs[i]:
            x0, y0, x1, y1 = v["b"]; b = (x0 * im.width, y0 * im.height, x1 * im.width, y1 * im.height); w, h = b[2] - b[0], b[3] - b[1]; q = max(w, 420); c = Image.new("RGB", (W, H - 26), (20, 22, 27))
            c.paste(cut(im, (b[0] - w * .12, b[1] - h * .25, b[2] + w * .12, b[3] + h * .25), W, 220), (0, 0)); c.paste(cut(im, (b[0] - q * .45, b[1] - q * .35, b[2] + q * .45, b[3] + q * .75), W, H - 250), (0, 224)); c.save(f"{D}/sign_views/{n}_{i}.webp", quality=66); done.add((n, i))
    many(save, list(jobs), 6); keep = ("photo", "day", "px", "whole", "score", "main"); res = {n: [{k: v[k] for k in keep} for v in V if (n, v["photo"]) in done] for n, V in out.items()}
    json.dump(res, open(D + "/sign_views.json", "w"), indent=0); L = [len(v) for v in res.values()]
    print(f"several views: {sum(L)} pictures of {len(res)} of {len(fronts)} signs, from {len(jobs)} photos | views per sign: {dict(sorted(collections.Counter(L).items()))} | more than one day: {sum(len({v['day'] for v in V}) > 1 for V in res.values())} | couldn't be fetched: {sum(map(len, jobs.values())) - len(done)}")
if ONLY: several(OLD); sys.exit()
# 4. signs of the same front together, then the best view of each
def camera_side(s, line, images, hfov=75, min_lat=0.5):
    """Estimate left/right from non-spherical camera heading and box horizontal center; None if ambiguous."""
    q0, q1 = line.interpolate(max(0, s["a"] - 3)), line.interpolate(min(line.length, s["a"] + 3))
    tx, ty = q1.x - q0.x, q1.y - q0.y; mag = math.hypot(tx, ty)
    if not mag: return None
    lats = []
    for i, x0, _, x1, _ in s["o"]:
        m = images.get(i)
        if not m or m.get("camera_type") in ("spherical", "equirectangular"): continue
        ang = m.get("computed_compass_angle")
        if ang is None: ang = m.get("compass_angle")
        if ang is None: continue
        ray = math.radians(ang + ((x0 + x1) / 2 - 0.5) * hfov)
        lats.append((math.sin(ray) * (-ty) + math.cos(ray) * tx) / mag)
    if not lats: return None
    ml = sum(lats) / len(lats)
    return ("left" if ml > 0 else "right") if abs(ml) > min_lat else None
flipped = 0
for s in S:
    cs = camera_side(s, line, I)
    if cs and cs != s["side"]: s["side"] = cs; flipped += 1
if flipped: print(f"side flipped from camera ray: {flipped} of {len(S)}")
G = []
for sd in ("left", "right"):
    L = [s for s in S if s["side"] == sd and s["o"]]
    if not L: continue
    X = np.array([[s["a"]] for s in L]); lab = fcluster(linkage(X, "complete"), 6, "distance") if len(L) > 1 else [1]
    for k in set(lab): G.append([s for s, z in zip(L, lab) if z == k])
def views(g):
    P_ = {}
    for s in g:
        for i, x0, y0, x1, y1 in s["o"]:
            m = I.get(i)
            if not m or m.get("camera_type") in ("spherical", "equirectangular"): continue
            w, h = (x1 - x0) * m["width"], (y1 - y0) * m["height"]; t = dt.datetime.fromtimestamp(m["captured_at"] / 1000, dt.UTC)
            if h < 18 or not 4 <= t.hour <= 17: continue
            e = min(x0, y0, 1 - x1, 1 - y1) < .004; P_.setdefault(i, []).append((w * h * (.25 if e else 1), x0, y0, x1, y1, h, str(t.date()), s["id"]))
    V = [(sum(b[0] for b in B) * (m_ := (I[i].get("quality_score") or .5) * .5 + .5), i, B) for i, B in P_.items()]
    if not V: return []
    V.sort(reverse=True); days = sorted({v[2][0][6] for v in V}, reverse=True); top = V[0][0]; good = [v for v in V if v[0] > .3 * top]; new = max(v[2][0][6] for v in good); best = next(v for v in good if v[2][0][6] == new); return [best, next((v for v in V if v[2][0][6] != new), None), days]
R = []
for g in G:
    v = views(g)
    if v: R.append(dict(g=g, v=v[0], alt=v[1], days=v[2]))
R.sort(key=lambda r: (r["g"][0]["side"], np.median([s["a"] for s in r["g"]]))); print(len(G), "fronts with signs,", len(R), "with a usable view")
# 5. cut them out
need = sorted({r["v"][1] for r in R}); cells = {}
def work(i):
    im = photo(i)
    if im is None: return
    for r in [r for r in R if r["v"][1] == i]:
        B = [[b[1] * im.width, b[2] * im.height, b[3] * im.width, b[4] * im.height] for b in r["v"][2]]; big = max(B, key=lambda b: (b[2] - b[0]) * (b[3] - b[1])); u = [min(b[0] for b in B), min(b[1] for b in B), max(b[2] for b in B), max(b[3] for b in B)]
        pw, ph = (big[2] - big[0]) * .12, (big[3] - big[1]) * .25; c = Image.new("RGB", (W, H), (20, 22, 27)); c.paste(cut(im, (big[0] - pw, big[1] - ph, big[2] + pw, big[3] + ph), W, 220), (0, 26))
        q = max(u[2] - u[0], 420); c.paste(cut(im, (u[0] - q * .45, u[1] - q * .35, u[2] + q * .45, u[3] + q * .75), W, H - 250), (0, 250)); cells[id(r)] = c
many(work, need, 6); R = [r for r in R if id(r) in cells]; out = []; font = ImageFont.load_default(20)
for n in range(0, len(R), PER):
    sh = Image.new("RGB", (4 * W + 18, 3 * H + 12), (70, 76, 88))
    for j, r in enumerate(R[n:n + PER]):
        num = n + j + 1; c = cells[id(r)]; g = r["g"]; a = float(np.median([s["a"] for s in g])); m = I[r["v"][1]]; ImageDraw.Draw(c).text((8, 1), f"{num}   {g[0]['side']}, {a:.0f} m   {r['v'][2][0][6]}", fill=(120, 255, 140), font=font); sh.paste(c, ((j % 4) * (W + 6), (j // 4) * (H + 6)))
        big = max(g, key=lambda s: len(s["o"])); out.append(dict(no=num, sheet=n // PER + 1, side=g[0]["side"], along=round(a, 1), ll=[round(float(np.median([s["ll"][k] for s in g])), 7) for k in (0, 1)], signs=[s["id"] for s in g], photo=r["v"][1], date=r["v"][2][0][6], height_px=round(max(b[5] for b in r["v"][2])), other_photo=r["alt"][1] if r["alt"] else None, first=min(s["first"] for s in g), last=max(s["last"] for s in g), days=r["days"][:8]))
    sh.save(f"{D}/signs/sheet_{n // PER + 1:02d}.jpg", quality=84)
json.dump(dict(section=no, name=sec["n"], name_en=sec["en"], length=round(line.length), made=str(dt.date.today()), signs_found=len(S), fronts=out), open(D + "/signs.json", "w"), ensure_ascii=False, indent=1)
print(len(out), "cut-outs on", math.ceil(len(out) / PER), "sheets | dates", min(r["date"] for r in out), "to", max(r["date"] for r in out), "| sign height px, middle:", int(np.median([r["height_px"] for r in out])))
several(out)
