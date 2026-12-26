"""One check after Rawaz uploads. Compares OSM now with the copy from before and prints only what needs a look.
  bash after_upload.sh                      fetches OSM fresh, then runs this
  python3 after_upload.py <old.json> [new.json]"""
import json, math, sys, collections
from shapely.geometry import Point, Polygon
from shapely.strtree import STRtree
K = 111320 * math.cos(math.radians(35.56)); M = 110950
load = lambda p: {(e["type"], e["id"]): e for e in json.load(open(p))}
A, B = load(sys.argv[1]), load(sys.argv[2] if len(sys.argv) > 2 else "data/osm_now.json")
KIND = ("shop", "amenity", "office", "craft", "healthcare", "leisure", "tourism"); T = lambda e: e.get("tags") or {}
xy = lambda e: (e["lon"] * K, e["lat"] * M); nm = lambda e: T(e).get("name") or T(e).get("name:en") or "no name"
N = {i: e for (t, i), e in B.items() if t == "node"}
bl = [(e, Polygon([xy(N[n]) for n in e["nodes"]])) for (t, i), e in B.items() if t == "way" and "building" in T(e) and len(e["nodes"]) > 3 and all(n in N for n in e["nodes"])]
tree = STRtree([p for _, p in bl]); gone = [A[k] for k in A if k not in B and T(A[k])]
diff = [(A.get(k), e) for k, e in B.items() if k not in A or A[k]["version"] != e["version"]]
print("changed or new, by changeset:", dict(collections.Counter(e.get("changeset") for _, e in diff)), "| tagged things gone:", len(gone))
for e in gone: print("  gone", e["type"], e["id"], nm(e), "|", ", ".join(f"{k}={T(e)[k]}" for k in KIND if k in T(e)) or "building" * ("building" in T(e)))
shops = [e for e in N.values() if any(k in T(e) for k in KIND)]; bad = 0; ok = 0
for a, e in diff:
    if e["type"] != "node" or not any(k in T(e) for k in KIND): continue
    t, p, w = T(e), Point(xy(e)), []
    w += ["no " + k for k in ("name", "check_date", "mapillary", "addr:street") if k not in t]
    inn = [bl[i] for i in tree.query(p) if bl[i][1].contains(p)]
    if len(inn) != 1: w.append(f"in {len(inn)} buildings")
    try:
        if inn and float(t.get("level", 0)) >= float(T(inn[0][0]).get("building:levels", 99)): w.append(f"floor {t['level']} but the building has {T(inn[0][0])['building:levels']}")
    except ValueError: pass
    w += [f"same name {round(math.dist(xy(e), xy(o)))} m away ({o['id']})" for o in shops if o["id"] != e["id"] and nm(o) == nm(e) != "no name" and math.dist(xy(e), xy(o)) < 60]
    if a and math.dist(xy(a), xy(e)) > 1: w.append(f"moved {math.dist(xy(a), xy(e)):.1f} m")
    lost = [k for k in T(a or {}) if k not in t]; w += ["lost " + ", ".join(lost)] if lost else []
    if w: bad += 1; print("  look", e["id"], nm(e), "|", "; ".join(w)) if bad <= 25 else None
    else: ok += 1
for a, e in diff:
    if e["type"] == "way" and a and T(a) != T(e): print("  tags changed on way", e["id"], nm(e), {k: (T(a).get(k), T(e).get(k)) for k in set(T(a)) | set(T(e)) if T(a).get(k) != T(e).get(k)})
print(f"shops fine: {ok}, to look at: {bad}. Buildings changed or new: {sum(e['type'] == 'way' and 'building' in T(e) for _, e in diff)} (then run check_upload.py <changeset>)")
