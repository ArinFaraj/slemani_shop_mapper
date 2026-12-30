#!/usr/bin/env python3
"""The side-facing photos of one road section with Mapillary's camera positions, for a picture of the whole street front (playbook/front-picture.md).
  python3 front_photos.py 198 drive [day ...]      runs as the job "front photos" with "198 drive"; needs MLY_TOKEN
Writes photos/<id>.jpg (2048 px) and photos/views.json. The job saves them on the branch "photos". Without a day: for each side the day that shows most of it, and another one if that has a gap."""
import collections, datetime as dt, json, os, sys, time, urllib.request
import numpy as np
from shapely.geometry import Point
from section_geo import sec_id
days_wanted = sys.argv[3:]; sys.argv = [sys.argv[0], sec_id(sys.argv[1])]; src = open("shop_signs.py").read(); exec(src[:src.index("# 1. every store sign")])     # get, many, the section and its line
src = open("front_photos.py").read(); exec("def at" + src.split("def at", 1)[1].split("# END OF AT", 1)[0])
FIELDS = "id,captured_at,sequence,compass_angle,computed_compass_angle,geometry,computed_geometry,computed_altitude,computed_rotation,camera_parameters,camera_type,width,height,quality_score,atomic_scale,merge_cc,sfm_cluster,exif_orientation"
P = {}
def box(s):
    c = line.interpolate(s); r = 50; o = []
    for k in (-1, 0, 1): o += get("images", bbox=",".join(f"{v:.6f}" for v in ((c.x + k * 34 - 17) / K, (c.y - r) / M, (c.x + k * 34 + 17) / K, (c.y + r) / M)), fields="id,captured_at,computed_compass_angle,geometry,computed_geometry,camera_type", limit=2000).get("data", [])
    return o
for L in many(box, np.arange(-30, line.length + 60, 30), 8):
    for x in L: P[x["id"]] = x
V = []
for x in P.values():
    if x.get("computed_compass_angle") is None or not x.get("computed_geometry") or x.get("camera_type") in ("spherical", "equirectangular"): continue
    lo, la = x["computed_geometry"]["coordinates"]; a, off, br = at(lo * K, la * M); look = (x["computed_compass_angle"] - br) % 360; side = "left" if abs(look - 270) < 40 else "right" if abs(look - 90) < 40 else None
    if side and abs(off) < 48: V.append(dict(id=x["id"], side=side, s=round(a, 1), off=round(off, 1), day=str(dt.datetime.fromtimestamp(x["captured_at"] / 1000, dt.UTC).date())))
C = collections.Counter(); 
for side in ("left", "right"):
    for d in {v["day"] for v in V}: C[side, d] = len({int(v["s"] // 10) for v in V if v["side"] == side and v["day"] == d})
print("10 m stretches seen, of", int(line.length // 10) + 1); [print("  ", k, n) for k, n in C.most_common(14)]
def pick(side):                                            # the day that shows most, and up to two more if each fills at least 30 m that are still missing
    seen, days, have = {}, [], set(); [seen.setdefault(v["day"], set()).add(int(v["s"] // 10)) for v in V if v["side"] == side and 0 <= v["s"] <= line.length]
    while seen and len(days) < 3:
        n, d = max((len(q - have), d) for d, q in seen.items())
        if days and n < 3: break
        days.append(d); have |= seen.pop(d)
    return days
take = {side: days_wanted or pick(side) for side in ("left", "right")}; V = [v for v in V if v["day"] in take[v["side"]]]; print("taken:", take, len(V), "photos")
os.makedirs("photos", exist_ok=True)
def one(v):
    for k in range(5):
        try:
            x = get(v["id"], fields=FIELDS + ",thumb_2048_url"); open(f"photos/{v['id']}.jpg", "wb").write(urllib.request.urlopen(x.pop("thumb_2048_url"), timeout=90).read()); return dict(v, **{k: q for k, q in x.items() if k not in ("id", "sfm_cluster")}, cluster=(x.get("sfm_cluster") or {}).get("id"))
        except Exception as e: err = e; time.sleep(2 ** k)
    print("missing", v["id"], err)
R = [r for r in many(one, V, 8) if r]; json.dump(dict(section=no, made=str(dt.date.today()), photos=sorted(R, key=lambda r: (r["side"], r["captured_at"]))), open("photos/views.json", "w"), indent=0)
print(len(R), "photos,", sum(os.path.getsize(f"photos/{f}") for f in os.listdir("photos")) // 10 ** 6, "MB, clusters:", collections.Counter((r["side"], r["cluster"]) for r in R).most_common(8))
