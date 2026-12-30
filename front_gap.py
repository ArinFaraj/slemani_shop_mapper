#!/usr/bin/env python3
"""Fills a stretch of the street picture that the solved drives don't show, from single photos (phone, one every 15 m or so), which COLMAP can't solve.
  python3 front_gap.py s291 right /tmp/prev       after front_picture.py; the photos come from the job "look up photos" with their numbers (branch "previews")
data/<id>/front_gap_<side>.json: per photo where it was taken (metres along, metres left (-) or right (+) of the line), how far it is turned from straight across, the horizon's row and the lens in
pixels of a 2048 px photo; "use": which photo shows which metres; "pins": [metres in these photos, metres on the map]. Found by fitting walls that show in several photos (scipy least_squares), see front_report.md."""
import json, math, os, sys
import cv2, numpy as np
from PIL import Image
from section_geo import Line, lonlat, xy
sid, side, PH = sys.argv[1:4]; D = f"data/{sid}/"; Q = json.load(open(D + f"front_gap_{side}.json")); J = json.load(open(D + f"front/{side}.json")); PX, n, h, TW = J["px"], J["w"], J["h"], J["tile"]; LOW, FE = -2.6, 12
im = np.concatenate([np.array(Image.open(D + f"front/{side}_{k}.webp").convert("RGB")) for k in range(math.ceil(n / TW))], 1); im = (im[:, ::-1] if J["flip"] else im).astype("f4"); H = (LOW + np.arange(h, 0, -1) / PX)[:, None]; S = np.arange(n) / PX
if (more := round(Q.get("to", 0) * PX) - n) > 0:           # the picture goes on to the end of the block
    im = np.concatenate([im, np.full((h, more, 3), 22, "f4")], 1); n += more; S = np.arange(n) / PX; J.update(w=n, line=[[round(v, 7) for v in lonlat(*Line(sid)._at(s)[:2])] for s in range(0, int(n / PX) + 2)])
a, b = np.array(Q["pins"], float).T; at = lambda s: np.interp(s, np.r_[b[0] - 500, b, b[-1] + 500], np.r_[a[0] - 500, a, a[-1] + 500]); back = lambda s: float(np.interp(s, a, b)) + (s - a[-1] if s > a[-1] else min(0, s - a[0]))
for id_, s0, s1 in Q["use"]:
    c = Q["photos"][id_]; lo, hi = max(0, round(back(s0) * PX) - FE), min(n, round(back(s1) * PX) + FE); x = np.arange(lo, hi); d = (at(S[x]) - c["s"]) * (-1 if side == "right" else 1); z = c.get("front", Q["front"]) - c["off"]; t = math.radians(c["turn"])
    X, Z = d * math.cos(t) - z * math.sin(t), d * math.sin(t) + z * math.cos(t); X, Z = np.broadcast_to(X, (h, len(x))), np.broadcast_to(Z, (h, len(x))); f, (cx, cy) = c["f"], c["mid"]; k1, k2 = c.get("k", (0, 0)); p = math.atan((c["horizon"] - cy) / f); Y = np.broadcast_to(-H, X.shape)
    y, zz = Y * math.cos(p) + Z * math.sin(p), Z * math.cos(p) - Y * math.sin(p); u, v = X / zz, y / zz; e = np.minimum(u * u + v * v, 2.2); r = 1 + k1 * e + k2 * e * e
    q = cv2.remap(np.array(Image.open(f"{PH}/{id_}.jpg").convert("RGB")), (f * u * r + cx).astype("f4"), (f * v * r + cy).astype("f4"), cv2.INTER_LINEAR, borderValue=(22, 24, 28)).astype("f4"); w = np.clip(np.minimum(x - lo + 1, FE * 2) / (FE * 2), 0, 1)[None, :, None]
    im[:, lo:hi] = q * w + im[:, lo:hi] * (1 - w)          # soft edge into what is there; the next photo does the same at the other end
im = im.clip(0, 255).astype("u1"); im = im[:, ::-1] if J["flip"] else im
for k, x in enumerate(range(0, n, TW)): Image.fromarray(im[:, x:x + TW]).save(D + f"front/{side}_{k}.webp", quality=72, method=6)
first = back(Q["use"][0][1]); J["photos"] = [[p0, min(p1, round(first, 1)), i] for p0, p1, i in J["photos"] if p0 < first and i not in Q["photos"]] + [[round(back(p0), 1), round(min(back(p1), n / PX), 1), i] for i, p0, p1 in Q["use"]]; json.dump(J, open(D + f"front/{side}.json", "w"))
chk = im.copy()
for g in json.load(open(D + "outlines.geojson"))["features"]:
    if g["properties"]["side"] != side: continue
    q = [Line(sid).sc(xy(*p)) for p in g["geometry"]["coordinates"][0]]; e = sorted(q[i][1] for i in np.argsort([v[2] for v in q[:-1]])[:2]); xs = sorted(int(n - 1 - v * PX if J["flip"] else v * PX) for v in e); cv2.rectangle(chk, (xs[0], 0), (xs[1], h - 1), (255, 220, 60), 2); cv2.putText(chk, g["properties"]["id"], (xs[0] + 8, 40), 0, 1.1, (255, 220, 60), 3)
Image.fromarray(chk).resize((n // 2, h // 2), Image.LANCZOS).save(D + f"front_{side}_check.jpg", quality=78); print(f"{side}: {first:.0f} to {n / PX:.0f} m from {len(Q['use'])} single photos")
