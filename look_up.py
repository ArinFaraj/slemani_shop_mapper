"""Details and a 2048 px copy of single Mapillary photos: python3 look_up.py <photo id>... -> previews/<id>.jpg and previews/info.json. Needs MLY_TOKEN (never written out)."""
import datetime as dt, json, math, os, re, sys, time, urllib.parse, urllib.request
T = os.environ["MLY_TOKEN"]; out = []
if sys.argv[1:] and all(re.fullmatch(r"s\d{3}", a) for a in sys.argv[1:]):      # sections instead of photos: python3 look_up.py s198 s291 -> data/<section>/views.json, every photo within 45 m of its shops, for "other photos" on the shops page
    def get(box, n=0):
        q = urllib.parse.urlencode(dict(bbox=",".join(f"{v:.6f}" for v in box), fields="id,captured_at,camera_type,geometry,computed_geometry,compass_angle,computed_compass_angle", limit=2000, access_token=T)); D = None
        for k in range(5):
            try: D = json.load(urllib.request.urlopen("https://graph.mapillary.com/images?" + q, timeout=90))["data"]; break
            except Exception as e: err = type(e).__name__; time.sleep(2 ** k)
        if D is not None and len(D) < 2000: return D
        if n > 5: sys.exit(f"Mapillary doesn't answer: {'too many photos' if D else err}")
        a, b, c, d = box; x, y = (a + c) / 2, (b + d) / 2; return [r for t in ((a, b, x, y), (x, b, c, y), (a, y, x, d), (x, y, c, d)) for r in get(t, n + 1)]
    for sid in sys.argv[1:]:
        S = [(s["lon"], s["lat"]) for s in json.load(open(f"data/{sid}/shops_checked.json"))]; m = .0005; X, Y = zip(*S); R = {}
        for r in get((min(X) - m, min(Y) - m, max(X) + m, max(Y) + m)):
            g = (r.get("computed_geometry") or r["geometry"])["coordinates"]; a = r.get("computed_compass_angle", r.get("compass_angle"))
            if a is None or r.get("camera_type") in ("spherical", "equirectangular") or min(math.hypot((g[0] - x) * 90400, (g[1] - y) * 111000) for x, y in S) > 45: continue
            R[r["id"]] = (r["captured_at"], [r["id"], round(g[1], 6), round(g[0], 6), round(a % 360), str(dt.datetime.fromtimestamp(r["captured_at"] / 1000 + 3 * 3600, dt.timezone.utc).date())])      # Iraq is UTC+3
        L = [v for _, v in sorted(R.values())]; json.dump(L, open(f"data/{sid}/views.json", "w"), separators=(",", ":")); print(sid, len(L), "photos on", len({v[4] for v in L}), "days")
    sys.exit()
os.makedirs("previews", exist_ok=True)
F = "id,make,model,width,height,captured_at,camera_type,sequence,geometry,computed_geometry,computed_compass_angle,compass_angle,computed_rotation,computed_altitude,camera_parameters,creator,thumb_2048_url"
for i in sys.argv[1:]:
    try:
        r = json.load(urllib.request.urlopen(f"https://graph.mapillary.com/{int(i)}?" + urllib.parse.urlencode(dict(fields=F, access_token=T)), timeout=60)); u = r.pop("thumb_2048_url", None); out.append(r)
        if u: open(f"previews/{int(i)}.jpg", "wb").write(urllib.request.urlopen(u, timeout=60).read())
    except Exception as e: out.append({"id": i, "error": type(e).__name__})   # never print the address: it holds the token
json.dump(out, open("previews/info.json", "w"), indent=1); print(json.dumps(out))
