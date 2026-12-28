#!/usr/bin/env python3
"""Checks the picture of the street fronts and packs it for handing in (playbook/front-picture.md).
  python3 check_front.py s198                  complete? then packs front_s198.zip
  python3 check_front.py s198 <other front/>   also: how far is it from another picture of the same section, every 5 m
It can't see whether the fronts fill their boxes. That takes eyes: /tmp/f_<section>/look/."""
import collections, glob, json, os, re, sys, zipfile
import cv2, numpy as np
from section_geo import Line, sec_id, xy
sid = sec_id(sys.argv[1]); D = f"data/{sid}/"; G = Line(sid); bad = 0
def say(k, *t):
    global bad; bad += k == "WRONG"; print(f"{k:6}", *t)
def load(folder, side):
    J = json.load(open(f"{folder}/{side}.json")); T = [cv2.imread(f"{folder}/{side}_{k}.webp") for k in range(-(-J["w"] // J["tile"]))]
    return J, (np.hstack(T) if all(t is not None for t in T) else None)
def by_metre(J, im): return im[:, ::-1] if J["flip"] else im                  # metres left to right on both sides, to compare
F = json.load(open(D + "outlines.geojson"))["features"]; CAM = json.load(open(D + "cameras.json")); real = {i[0] for p in CAM.values() for q in p.values() for i in q["photos"]}; PIN = json.load(open(D + "pins.json")) if os.path.exists(D + "pins.json") else {}
for side in ("left", "right"):
    if not os.path.exists(D + f"front/{side}.json"): say("WRONG", side, "no picture"); continue
    J, im = load(D + "front", side)
    if im is None or im.shape[:2] != (J["h"], J["w"]): say("WRONG", side, "tiles missing or of the wrong size"); continue
    if abs(J["w"] - G.L * J["px"]) > J["px"] or J["flip"] != (side == "right"): say("WRONG", side, "isn't the whole section, or runs the wrong way")
    fake = [p[2] for p in J["photos"] if p[2] not in real]
    if fake: say("WRONG", side, f"{len(fake)} photos in it don't belong to this section, such as {fake[0]}")
    M = by_metre(J, im); low = M[int(M.shape[0] - 8 * J["px"]):int(M.shape[0] - 3 * J["px"])]; empty = np.repeat((low.max(2) < 40).mean(0) > .9, 1); holes = []
    for f in F:                                            # nothing but black where a building stands
        if f["properties"]["side"] != side: continue
        s = [G.sc(xy(*p))[1] for p in f["geometry"]["coordinates"][0]]; a, b = max(0, min(s)), min(G.L, max(s)); e = empty[int(a * J["px"]):int(b * J["px"])] if b > a else empty[:0]          # a building past the ends of the section isn't in the picture
        if len(e) and e.mean() > .1: holes.append(f"{f['properties']['id']} ({e.mean():.0%})")
    told = open(D + "front_report.md", encoding="utf8").read() if os.path.exists(D + "front_report.md") else ""
    for h in holes: say("LOOK" if re.search(r"\b" + h.split()[0] + r"\b", told) else "WRONG", side, "no photo in front of", h, "- no photo of that spot? Then name the building in front_report.md, under weak places")
    P = sorted(PIN.get(side, []), key=lambda p: p[1])
    if any(a[0] >= b[0] for a, b in zip(P, P[1:])): say("WRONG", side, "the pins cross each other")
    for a, b in zip(P, P[1:]):
        if b[1] - a[1] < 6: say("LOOK", side, f"pins at {a[1]} and {b[1]} m stand very close: is one enough?")
        k = (b[1] - a[1]) / max(b[0] - a[0], .1)
        if not .85 < k < 1.18: say("LOOK", side, f"between {a[1]} and {b[1]} m the picture is stretched to {k:.0%}: is one of the two pins on the wrong wall?")
    print(f"ok     {side}: {G.L:.0f} m, {len(set(p[2] for p in J['photos']))} photos, {len(P)} pins, moved pieces: {({k: v for k, v in PIN.get('move', {}).items() if k[0] == side[0]}) or 'none'}")
    if len(sys.argv) > 2:                                  # the same place in both pictures: how far apart along the road?
        K, ref = load(sys.argv[2], side); g = lambda i: cv2.GaussianBlur(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY), (0, 0), 2).astype("f4")
        a, b = g(by_metre(J, im)), g(by_metre(K, ref)); h = min(a.shape[0], b.shape[0]); a, b = [cv2.resize(x[-h:], None, fx=1 / 3, fy=1 / 3, interpolation=cv2.INTER_AREA) for x in (a, b)]; q = J["px"] / 3; h = a.shape[0]; off = []
        for s in range(3, int(G.L) - 6, 5):
            x = int(s * q); t = b[int(h - 9 * q):int(h - 1.5 * q), x:x + int(6 * q)]; x0 = max(0, x - int(20 * q)); w = a[int(h - 9.5 * q):int(h - 1 * q), x0:x + int(26 * q)]
            if t.std() < 12: continue
            r = cv2.matchTemplate(w, t, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r); off.append((s, (x0 + p[0] - x) / q, v))
        ok = [o for o in off if o[2] > .6]; d = np.abs([o[1] for o in ok]); far = [f"{s} m: {o:+.1f}" for s, o, _ in ok if abs(o) > 1.5]
        print(f"       compared with {sys.argv[2]}: the same photo content found at {len(ok)} of {len(off)} places; middle {np.median(d):.1f} m apart, within 1 m at {np.mean(d < 1):.0%}, within 2 m at {np.mean(d < 2):.0%}"); far and print("       more than 1.5 m apart at", ", ".join(far))
rep = D + "front_report.md"; txt = open(rep, encoding="utf8").read() if os.path.exists(rep) else ""
if len(txt) < 300: say("WRONG", f"{rep} is missing or nearly empty (the playbook says what goes in)")
elif PIN:
    n = [f"{p[1]:g}" for s in ("left", "right") for p in PIN.get(s, []) if f"{p[1]:g}" not in txt] + [k for k in PIN.get("move", {}) if k not in txt]
    if n: say("WRONG", "the report doesn't say why these pins are there:", ", ".join(n))
if bad: sys.exit(f"RESULT: {bad} things to repair")
Z = f"front_{sid}.zip"
with zipfile.ZipFile(Z, "w", zipfile.ZIP_DEFLATED) as z: [z.write(p) for p in sorted(glob.glob(D + "front/*")) + [D + "front_left_check.jpg", D + "front_right_check.jpg", rep] + [D + "pins.json"] * os.path.exists(D + "pins.json")]
print(f"RESULT: complete. Hand in {Z} ({os.path.getsize(Z) / 1e6:.1f} MB). Now a person or another AI looks whether the fronts fill their boxes.")
