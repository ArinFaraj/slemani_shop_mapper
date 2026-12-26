#!/usr/bin/env python3
"""Is a road filmed well enough on Mapillary? Run before anything else is done for it.
  python3 qualify_road.py <city_images.json> <name> <line.json> [today]      line.json: [[lon, lat], ...] along the road
city_images.json is made by the job "whole city" (city_scan.py): lon, lat, creator, time, compass, sequence, quality.
Every 10 m it counts on how many different days a photo looks at the left side, at the right side, and along the road, in daylight.
A day counts once: two passes on one day meet the same parked cars, and Mapillary splits one pass into many sequences."""
import datetime as dt, json, math, sys
import numpy as np
K, M, STEP = 111320 * math.cos(math.radians(35.56)), 110950, 10
def coverage(I, line, today, wide=35):
    P = np.array(line, float) * [K, M]; seg = np.hypot(*np.diff(P, axis=0).T); S = np.r_[0, np.cumsum(seg)]
    lo, hi = P.min(0) - 60, P.max(0) + 60; I = [r for r in I if lo[0] < r[0] * K < hi[0] and lo[1] < r[1] * M < hi[1] and r[4] is not None and r[3]]
    X = np.array([[r[0] * K, r[1] * M] for r in I]); best = np.full(len(X), 1e9); A = np.zeros(len(X)); B = np.zeros(len(X))
    for i in range(len(seg)):
        if seg[i] < .1: continue
        d = (P[i + 1] - P[i]) / seg[i]; t = np.clip((X - P[i]) @ d, 0, seg[i]); r = np.hypot(*(X - P[i] - t[:, None] * d).T); w = r < best
        best[w] = r[w]; A[w] = S[i] + t[w]; B[w] = math.degrees(math.atan2(d[0], d[1]))
    T = [dt.datetime.fromtimestamp(r[3] / 1000, dt.UTC) for r in I]; look = (np.array([r[4] for r in I]) - B) % 360   # dashcam clocks are local time stored as UTC
    ok = (best < wide) & np.array([5 <= t.hour <= 16 for t in T]); day = np.array([str(t.date()) for t in T]); spots = np.arange(STEP / 2, S[-1], STEP)
    new = str(dt.date.fromisoformat(today) - dt.timedelta(days=183)); out = {}
    for name, m in (("left side", abs(look - 270) < 40), ("right side", abs(look - 90) < 40), ("front view", (look < 35) | (look > 325) | (abs(look - 180) < 35))):
        n = np.zeros(len(spots), int); n6 = n.copy()
        for d in np.unique(day[ok & m]):
            a = A[ok & m & (day == d)]; hit = np.array([np.any(abs(a - s) <= 7) for s in spots]); n += hit; n6 += hit & (d >= new)
        out[name] = (n, n6)
    return spots, out
def gaps(m):
    r, st = [], None
    for i, x in enumerate(list(m) + [False]):
        if x and st is None: st = i
        if not x and st is not None: r.append(f"{st * STEP} to {i * STEP} m"); st = None
    return r
def report(name, spots, out):
    print(f"{name}: {len(spots) * STEP} m"); worst = 2
    for k, (n, n6) in out.items():
        two, one, fresh = (n >= 2).mean(), (n >= 1).mean(), (n6 >= 1).mean(); g = 2 if two >= .95 and fresh >= .95 else 1 if one >= .95 else 0; worst = min(worst, g)
        print(f"  {k:10} two or more days {two:4.0%} | at least one {one:4.0%} | in the last 6 months {fresh:4.0%} | typical {int(np.median(n))} days", "| only one day at " + ", ".join(gaps(n == 1)[:5]) if (n == 1).any() else "", "| NOTHING at " + ", ".join(gaps(n == 0)[:5]) if (n == 0).any() else "")
    print("  ->", ("NOT ENOUGH: film the stretches above first", "USABLE, with thin spots: film them if you can", "READY")[worst]); return worst
if __name__ == "__main__":
    I = json.load(open(sys.argv[1])); report(sys.argv[2], *coverage(I, json.load(open(sys.argv[3])), sys.argv[4] if len(sys.argv) > 4 else str(dt.date.today())))
