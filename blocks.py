#!/usr/bin/env python3
"""Lets a section reach whole blocks (Rawaz, 30 Dec 2026: a section that stops in the middle of a block can't be checked, because nobody can count the buildings from the side street).
  python3 blocks.py 205        prints how far section 205 has to go on at both ends
start_section.py uses it: the line in data/<id>/road.geojson goes on along the road to the next side street, on both sides of the road. The numbers and lines of the claim map stay as they are.
Streets come from data/city_road_tags.json."""
import functools, json, math, sys
from shapely.geometry import LineString, Point
from shapely.ops import substring
from section_geo import lonlat, sec_id, xy
FAR, WIDE_, MOST = 180, 45, 120                                       # look no further than FAR, add no more than MOST; a side street begins this close to the road's line (the other carriageway lies in between)
SIDE = {"residential", "unclassified", "tertiary", "secondary", "primary", "living_street", "tertiary_link", "secondary_link"}


@functools.cache
def roads(): return [(r["t"], LineString([xy(*p) for p in r["g"]]), r["id"]) for r in json.load(open("data/city_road_tags.json")) if "highway" in r["t"] and len(r["g"]) > 1]


def reach(g):
    """g: [[lon, lat], ...] -> (new line, metres added before, metres added after, what is there)"""
    l = LineString([xy(*p) for p in g]); R = roads()
    R = [r for r in R if r[1].distance(l) < FAR + 60]; own = [r for r in R if substring(r[1], 0, r[1].length).intersection(l.buffer(4)).length > min(30, .5 * r[1].length)]; names = {r[0].get("name") for r in own} - {None}; kind = {r[0]["highway"] for r in own}

    def on(end, back):                                     # the road beyond the end: the way that goes straight on there
        pts, at, seen = [end], end, set(); h = math.atan2(end[1] - back[1], end[0] - back[0]); left = FAR
        while left > 0:
            best = None
            for t, w, i in R:
                if i in seen or t["highway"].endswith("_link") or t["highway"] not in kind | ({t["highway"]} if t.get("name") in names else set()): continue
                s = w.project(Point(at))
                if w.distance(Point(at)) > 4: continue
                for part in (substring(w, s, w.length), substring(w, s, 0)):
                    if part.length < 3: continue
                    c = list(part.coords); q = part.interpolate(min(12, part.length)); turn = abs((math.atan2(q.y - c[0][1], q.x - c[0][0]) - h + math.pi) % (2 * math.pi) - math.pi)
                    if turn < .6 and (best is None or turn < best[0]): best = (turn, c, i)
            if not best: break
            seen.add(best[2]); c = best[1]; pts += c[1:]; left -= LineString(best[1]).length; at = c[-1]; k = max(0, len(c) - 2); h = math.atan2(at[1] - c[k][1], at[0] - c[k][0])
        return pts if len(pts) > 1 else [end, (end[0] + FAR * math.cos(h), end[1] + FAR * math.sin(h))]

    def streets(line):                                     # where side streets leave this line: metres along, side
        out = []
        for t, w, i in R:
            if t["highway"] not in SIDE: continue
            for e, n in ((w.coords[0], w.coords[1]), (w.coords[-1], w.coords[-2])):
                p = Point(e); s = line.project(p)
                if p.distance(line) > WIDE_ or not .5 < s < line.length - .5: continue
                a, b = line.interpolate(max(0, s - 5)), line.interpolate(min(line.length, s + 5)); u = (b.x - a.x, b.y - a.y); far = w.interpolate(min(40, w.length) if e == w.coords[0] else max(0, w.length - 40)); v = (far.x - e[0], far.y - e[1]); m = math.hypot(*u) * math.hypot(*v)
                if not m or abs((u[0] * v[0] + u[1] * v[1]) / m) > .75: continue      # runs along the road, not away from it
                q = line.interpolate(s); out.append((s, "left" if u[0] * (far.y - q.y) - u[1] * (far.x - q.x) > 0 else "right", t.get("name:en") or t.get("name") or str(i)))
        return sorted(out)
    c = list(l.coords); add = []; note = []
    here = streets(LineString([c[0], *c[1:]]))
    for end, back in ((c[0], c[1]), (c[-1], c[-2])):
        go = LineString(on(end, back)); S = streets(go); first = {}
        for s, side, n in S: first.setdefault(side, (s, n))
        near = lambda side: any((s < 12 if end == c[0] else s > l.length - 12) and (sd == side) for s, sd, _ in here)       # the section ends at a side street there already
        flip = {"left": "right", "right": "left"} if end == c[0] else {"left": "left", "right": "right"}      # looking back from the start, left is right
        need = {flip[k]: v for k, v in first.items() if not near(flip[k])}; d = max((v[0] for v in need.values() if v[0] <= MOST), default=0); add.append(substring(go, 0, d) if d > 3 else None); note.append({k: (round(v[0]), v[1]) for k, v in need.items()})
    p = (list(add[0].coords)[::-1][:-1] if add[0] else []) + c + (list(add[1].coords)[1:] if add[1] else []); return [[a, b] for a, b in ((g[0][0] + (x - c[0][0]) / K_[0], g[0][1] + (y - c[0][1]) / K_[1]) for x, y in p)], round(add[0].length) if add[0] else 0, round(add[1].length) if add[1] else 0, note


from section_geo import KX, KY
K_ = (KX, KY)
if __name__ == "__main__":
    S = json.load(open("shop_mapper/sections.json"))["sections"]; W = [s for s in S if sys.argv[1] == "all" or s["id"] == sec_id(sys.argv[1])[1:]]; T = []
    for s in W:
        g, a, b, n = reach([[x, y] for y, x in s["g"]]); T.append((a, b, s["m"]))
        if sys.argv[1] != "all": print(f"section {s['id']}, {s['m']} m: {a} m more before its start, {b} m more after its end | next side streets: start {n[0]}, end {n[1]}")
    if len(T) > 1: print(len(T), "sections;", sum(a + b > 0 for a, b, _ in T), "stop inside a block; metres added, middle:", sorted(a + b for a, b, _ in T if a + b)[sum(a + b > 0 for a, b, _ in T) // 2], "| longer than 700 m:", sum(a + b + m > 700 for a, b, m in T))
